"""Little Blooms by Legacy - promo video renderer.

Renders the product video frame by frame from the book's own artwork (cover and pages
rendered from the PDF, line art and coloured examples made from that same line art) and
encodes it with ffmpeg.

    python make_promo.py full   -> out/Little-Blooms-Promo-30s.mp4   (social / ads, 30 s)
    python make_promo.py etsy   -> out/Little-Blooms-Etsy-15s.mp4    (Etsy listing, 15 s)
    python make_promo.py stills -> out/storyboard/*.png               (key frames)
"""
import math, os, sys, subprocess
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
W, H, FPS = 1440, 1080, 30

# brand palette (same as the Etsy listing images)
CREAM = (251, 246, 238); IVORY = (255, 253, 248); GREEN = (47, 84, 60); ROSE = (196, 82, 122)
GOLD = (196, 160, 98); INK = (78, 68, 76); SAGE_D = (150, 186, 152); MUTED = (132, 120, 128)

SERIF = os.path.join(A, 'fonts', 'Fraunces-normal-700.ttf')
ITAL = os.path.join(A, 'fonts', 'Fraunces-italic-500.ttf')
SANS = os.path.join(A, 'fonts', 'Nunito-normal-700.ttf')
SANSX = os.path.join(A, 'fonts', 'Nunito-normal-800.ttf')

TIMINGS = {
    'full': dict(S1=4.0, S2=5.0, S3=6.0, S4=6.0, S5=9.0),   # 30 s, follows the brief
    'etsy': dict(S1=2.5, S2=3.5, S3=3.5, S4=2.5, S5=3.0),   # 15 s, Etsy's maximum
}
XFADE = 0.45  # seconds of cross-dissolve between scenes

# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, t0, t1): return clamp((t - t0) / (t1 - t0)) if t1 > t0 else float(t >= t1)
def e_out(x): return 1 - (1 - x) ** 3
def e_io(x): return 0.5 - 0.5 * math.cos(math.pi * x)
def e_back(x, s=1.4): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
def lerp(a, b, x): return a + (b - a) * x

# ---------------------------------------------------------------- assets
@lru_cache(None)
def img(name, h=None):
    im = Image.open(os.path.join(A, name)).convert('RGB')
    if h: im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im

@lru_cache(None)
def font(path, size): return ImageFont.truetype(path, size)

@lru_cache(None)
def text_img(s, path, size, color, track=0):
    f = font(path, size)
    if track:
        ws = [f.getlength(c) for c in s]; tw = int(sum(ws) + track * (len(s) - 1)) + 8
    else:
        tw = int(f.getlength(s)) + 8
    asc, desc = f.getmetrics(); th = asc + desc + 8
    im = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track:
        x = 4
        for c, w_ in zip(s, ws): d.text((x, 4), c, font=f, fill=color); x += w_ + track
    else:
        d.text((4, 4), s, font=f, fill=color)
    return im

def put_text(cv, s, path, size, color, x, y, alpha=1.0, anchor='l', track=0, dy=0):
    if alpha <= 0.01: return
    t = text_img(s, path, size, color, track)
    if anchor == 'c': x -= t.width / 2
    elif anchor == 'r': x -= t.width
    if alpha < 1:
        t = t.copy(); a = np.array(t.getchannel('A'), np.float32) * alpha
        t.putalpha(Image.fromarray(a.astype(np.uint8)))
    cv.paste(t, (round(x), round(y + dy)), t)

def pill(cv, x, y, w, h, fill, alpha=1.0, outline=None):
    if alpha <= 0.01: return
    lay = Image.new('RGBA', (int(w) + 4, int(h) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    S = 3; big = Image.new('RGBA', (lay.width * S, lay.height * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
    bd.rounded_rectangle((2 * S, 2 * S, (w + 2) * S, (h + 2) * S), radius=h * S / 2, fill=fill + (int(255 * alpha),),
                         outline=(outline + (int(255 * alpha),)) if outline else None, width=3 * S if outline else 0)
    lay = big.resize(lay.size, Image.LANCZOS)
    cv.paste(lay, (round(x - 2), round(y - 2)), lay)

# ---------------------------------------------------------------- background: cream linen in soft window light
@lru_cache(None)
def background():
    rng = np.random.default_rng(7)
    base = np.ones((H, W, 3), np.float32) * np.array([246, 240, 230], np.float32)
    # linen weave: fine horizontal and vertical fibres
    fx = rng.normal(0, 1, (1, W)).repeat(H, 0); fy = rng.normal(0, 1, (H, 1)).repeat(W, 1)
    fib = (np.array(Image.fromarray(((fx + fy) * 20 + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))) - 128) / 128.0
    grain = rng.normal(0, 1, (H, W)) * 0.6
    base += (fib * 1.3 + grain)[..., None]
    # natural light from the upper left, gentle falloff and vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot((xx - W * 0.22) / W, (yy - H * 0.05) / H)
    light = 1.07 - 0.16 * d ** 1.6
    vig = 1 - 0.11 * (np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) ** 3).clip(0, 1.4)
    base *= (light * vig)[..., None]
    return base.clip(0, 255)

@lru_cache(None)
def dapple():
    """Soft out-of-focus leaf shadows, as if from a plant by the window (no drawn shapes, just light)."""
    rng = np.random.default_rng(3); Wd, Hd = W // 4 + 120, H // 4 + 80
    m = Image.new('L', (Wd, Hd), 0); d = ImageDraw.Draw(m)
    for _ in range(26):
        cx, cy = rng.uniform(Wd * 0.45, Wd * 1.05), rng.uniform(-10, Hd * 0.7)
        rx, ry = rng.uniform(14, 40), rng.uniform(6, 16); ang = rng.uniform(0, math.pi)
        pts = [(cx + rx * math.cos(a) * math.cos(ang) - ry * math.sin(a) * math.sin(ang),
                cy + rx * math.cos(a) * math.sin(ang) + ry * math.sin(a) * math.cos(ang)) for a in np.linspace(0, 2 * math.pi, 24)]
        d.polygon(pts, fill=int(rng.uniform(120, 200)))
    m = m.filter(ImageFilter.GaussianBlur(9))
    return np.array(m.resize((Wd * 4, Hd * 4), Image.BICUBIC), np.float32) / 255.0

def bg_frame(t):
    b = background().copy()
    dp = dapple(); ox = int(40 + 30 * math.sin(t * 0.35)); oy = int(30 + 18 * math.cos(t * 0.27))
    sh = dp[oy:oy + H, ox:ox + W]
    b *= (1 - 0.075 * sh)[..., None]
    return Image.fromarray(b.astype(np.uint8))

# ---------------------------------------------------------------- geometry
def coeffs(dst, src):
    """Perspective coefficients mapping output (dst) points to input (src) points for PIL."""
    M = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        M.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        M.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(M, float), np.array(B, float)).tolist()

@lru_cache(None)
def padded(key):
    im = TEX[key]() if callable(TEX.get(key)) else TEX[key]
    im = im.convert('RGBA'); p = 3
    out = Image.new('RGBA', (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0)); out.paste(im, (p, p))
    return out, p

def warp(cv, tex, quad, key=None, alpha=1.0, shade=1.0):
    """Draw texture onto quad (TL, TR, BR, BL) with anti-aliased edges."""
    if key is not None: t, p = padded(key)
    else:
        p = 3; t = Image.new('RGBA', (tex.width + 6, tex.height + 6), (0, 0, 0, 0)); t.paste(tex.convert('RGBA'), (3, 3))
    q = np.array(quad, float)
    x0, y0 = np.floor(q.min(0)).astype(int) - 2; x1, y1 = np.ceil(q.max(0)).astype(int) + 2
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return
    w, h = t.width - 2 * p, t.height - 2 * p
    src = [(p, p), (p + w, p), (p + w, p + h), (p, p + h)]
    c = coeffs([(x - x0, y - y0) for x, y in q], src)
    out = t.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, c, Image.BILINEAR)
    if shade != 1.0 or alpha != 1.0:
        a = np.array(out, np.float32)
        a[..., :3] *= shade; a[..., 3] *= alpha
        out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    cv.paste(out.convert('RGB'), (x0, y0), out)

def shadow(cv, quad, off=(18, 26), blur=22, op=0.32, grow=0):
    q = np.array(quad, float) + np.array(off, float)
    if grow:
        c = q.mean(0); q = c + (q - c) * (1 + grow)
    S = 4; pad = int(blur * 3)
    x0, y0 = (int(v) - pad for v in np.floor(q.min(0))); x1, y1 = (int(v) + pad for v in np.ceil(q.max(0)))
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return
    m = Image.new('L', ((x1 - x0) // S + 2, (y1 - y0) // S + 2), 0)
    ImageDraw.Draw(m).polygon([((x - x0) / S, (y - y0) / S) for x, y in q], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(blur / S)).resize((x1 - x0, y1 - y0), Image.BILINEAR)
    reg = np.array(cv.crop((x0, y0, x1, y1)), np.float32)
    k = 1 - op * np.array(m, np.float32)[..., None] / 255.0 * np.array([1.0, 1.04, 1.07])  # warm, soft shadow (tint only where the shadow is)
    reg *= k
    cv.paste(Image.fromarray(reg.clip(0, 255).astype(np.uint8)), (x0, y0))

class Cam:
    """Simple pin-hole camera; scene objects live in px units, z away from viewer."""
    def __init__(self, f=1700, cx=W / 2, cy=H / 2, zoom=1.0, tx=0, ty=0):
        self.f, self.cx, self.cy, self.zoom, self.tx, self.ty = f, cx, cy, zoom, tx, ty
    def p(self, X, Y, Z):
        s = self.f / (self.f + Z) * self.zoom
        return (self.cx + (X + self.tx) * s, self.cy + (Y + self.ty) * s)

def rot_y(x, y, z, a): return x * math.cos(a) + z * math.sin(a), y, -x * math.sin(a) + z * math.cos(a)
def rot_x(x, y, z, a): return x, y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)

def area(q):
    return 0.5 * sum(q[i][0] * q[(i + 1) % 4][1] - q[(i + 1) % 4][0] * q[i][1] for i in range(4))

# ---------------------------------------------------------------- textures
def page_tex(name, side=None, h=1000):
    im = img(name, h)
    if side:  # gutter shading toward the spine
        a = np.array(im, np.float32); w = a.shape[1]
        g = np.linspace(0, 1, w)
        if side == 'R': g = g[::-1]
        dark = 1 - 0.22 * np.clip((g - 0.90) / 0.10, 0, 1) ** 2 - 0.05 * np.clip((g - 0.6) / 0.4, 0, 1)
        a *= dark[None, :, None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im

def edge_tex():
    a = np.ones((60, 400, 3), np.float32) * 244
    rng = np.random.default_rng(2)
    for i in range(0, 60, 2): a[i] -= rng.uniform(6, 16)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def plain_tex(col, w=700, h=906):
    a = np.ones((h, w, 3), np.float32) * np.array(col, np.float32)
    a += np.random.default_rng(5).normal(0, 1.2, (h, w, 1)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))

TEX = {
    'cover': lambda: img('page01.jpg', 1000),
    'edge': edge_tex,
    'inside': lambda: page_tex_plain_left(),
    'p05R': lambda: page_tex('page05.jpg', 'R'), 'p09L': lambda: page_tex('page09.jpg', 'L'),
    'p12R': lambda: page_tex('page12.jpg', 'R'), 'p25L': lambda: page_tex('page25.jpg', 'L'),
    'p33R': lambda: page_tex('page33.jpg', 'R'),
    'p05': lambda: img('page05.jpg', 900), 'p12': lambda: img('page12.jpg', 900), 'p33': lambda: img('page33.jpg', 900),
    'p36': lambda: img('page36.jpg', 900), 'p43': lambda: img('page43.jpg', 900), 'p45': lambda: img('page45.jpg', 700),
    'board': lambda: plain_tex(GREEN),
}

def page_tex_plain_left():
    im = plain_tex(IVORY, 773, 1000)
    a = np.array(im, np.float32); g = np.linspace(0, 1, a.shape[1])
    a *= (1 - 0.22 * np.clip((g - 0.9) / 0.1, 0, 1) ** 2)[None, :, None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    t = text_img('LITTLE BLOOMS BY LEGACY', SANSX, 26, SAGE_D, 6); im.paste(t, ((im.width - t.width) // 2, 470), t)
    return im

def cover_with_sheen(pos):
    c = np.array(img('page01.jpg', 1000), np.float32)
    if -0.3 < pos < 1.3:
        hh, ww = c.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        u = xx / ww + yy / hh * 0.55
        band = np.exp(-((u - pos * 1.55) / 0.09) ** 2) * 0.28
        c = c + (255 - c) * band[..., None]
    return Image.fromarray(c.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- 3D closed book (cover mockup)
def draw_book(cv, cam, cx, cy, bw, yaw, pitch=0.0, alpha=1.0, sheen=None, lift=0.0):
    bh = bw * 11 / 8.5; T = 16
    def P(x, y, z):
        x, y, z = rot_y(x, y, z, yaw); x, y, z = rot_x(x, y, z, pitch)
        return cam.p(x + cx, y + cy - lift, z)
    hx, hy = bw / 2, bh / 2
    F = [P(-hx, -hy, 0), P(hx, -hy, 0), P(hx, hy, 0), P(-hx, hy, 0)]
    Bk = [P(-hx, -hy, T), P(hx, -hy, T), P(hx, hy, T), P(-hx, hy, T)]
    shadow(cv, [Bk[0], Bk[1], Bk[2], Bk[3]], off=(26 + lift * 0.1, 34 + lift * 0.25), blur=30 + lift * 0.1, op=0.30 * alpha, grow=0.02)
    shadow(cv, F, off=(6, 8), blur=8, op=0.22 * alpha)
    # side faces: right (page block), left (spine), top, bottom
    sides = [([F[1], Bk[1], Bk[2], F[2]], 'edge', 1.0), ([Bk[0], F[0], F[3], Bk[3]], 'board', 0.9),
             ([Bk[0], Bk[1], F[1], F[0]], 'edge', 1.06), ([F[3], F[2], Bk[2], Bk[3]], 'edge', 0.86)]
    for q, k, sh in sides:
        if area(q) > 0: warp(cv, None, q, key=k, alpha=alpha, shade=sh)
    tex = cover_with_sheen(sheen) if sheen is not None else None
    if tex is not None: warp(cv, tex, F, alpha=alpha)
    else: warp(cv, None, F, key='cover', alpha=alpha)
    return F

# ---------------------------------------------------------------- open book lying on the table
PW, PH = 440, 440 * 11 / 8.5
def table_pt(cam, x, y, h, tilt, ox, oy):
    # table coordinates -> camera: x right, y toward the far edge (negative = far), h up from the table
    Y = y * math.cos(tilt) - h * math.sin(tilt)
    Z = -y * math.sin(tilt) - h * math.cos(tilt)   # far edge recedes, lifted points come closer
    return cam.p(x + ox, Y + oy, Z)

def flat_quad(cam, x0, x1, tilt, ox, oy, h=0.0):
    return [table_pt(cam, x0, -PH / 2, h, tilt, ox, oy), table_pt(cam, x1, -PH / 2, h, tilt, ox, oy),
            table_pt(cam, x1, PH / 2, h, tilt, ox, oy), table_pt(cam, x0, PH / 2, h, tilt, ox, oy)]

def flip_quad(cam, phi, tilt, ox, oy, back=False):
    # page hinged at the spine (x=0), rotated phi from lying right (0) to lying left (pi)
    def P(x, y):
        return table_pt(cam, x * math.cos(phi), y, x * math.sin(phi) + 1.5, tilt, ox, oy)
    q = [P(0, -PH / 2), P(PW, -PH / 2), P(PW, PH / 2), P(0, PH / 2)]
    if back: q = [q[1], q[0], q[3], q[2]]
    return q

def draw_open_book(cv, cam, tilt, ox, oy, left, right, flip=None, cover_open=None):
    """left/right: texture keys (None = no page). flip=(phi, frontkey, backkey)."""
    has_left = left is not None or (cover_open is not None and cover_open > 0.5)
    # boards (cover) under the pages, and page-block thickness
    xl = -PW - 10 if has_left else -6
    board = flat_quad(cam, xl, PW + 10, tilt, ox, oy, h=0)
    bq = [(board[0][0], board[0][1] - 8), (board[1][0], board[1][1] - 8), (board[2][0], board[2][1] + 10), (board[3][0], board[3][1] + 10)]
    shadow(cv, bq, off=(16, 26), blur=26, op=0.30)
    warp(cv, None, bq, key='board', shade=0.95)
    for x0, x1, k in ((-PW, 0, left), (0, PW, right)):
        if k is None: continue
        blk = flat_quad(cam, x0, x1, tilt, ox, oy, h=0)
        warp(cv, None, [blk[0], blk[1], (blk[2][0], blk[2][1] + 7), (blk[3][0], blk[3][1] + 7)], key='edge', shade=0.97)
        warp(cv, None, flat_quad(cam, x0, x1, tilt, ox, oy, h=6), key=k)
    if flip is not None:
        phi, fk, bk = flip
        lift = math.sin(phi)
        # shadow cast by the lifted page onto the page below
        if 0.02 < phi < math.pi - 0.02:
            fq = flip_quad(cam, phi, tilt, ox, oy)
            xa, xb = sorted((0.0, PW * math.cos(phi)))          # footprint of the lifted page on the table
            under = flat_quad(cam, xa - 6, xb + 6, tilt, ox, oy, h=6)
            shadow(cv, under, off=(10, 10), blur=22, op=0.20 * lift)
        if phi < math.pi / 2:
            warp(cv, None, flip_quad(cam, phi, tilt, ox, oy), key=fk, shade=1 - 0.18 * lift + 0.06 * lift)
        else:
            warp(cv, None, flip_quad(cam, phi, tilt, ox, oy, back=True), key=bk, shade=1 - 0.12 * lift)

# ---------------------------------------------------------------- scenes
def caption(cv, lines, t, t0, cx=W / 2, y=930, dur_in=0.5, fade=1.0):
    yy = y
    for i, (s, path, size, col, track) in enumerate(lines):
        ai = e_out(seg(t, t0 + i * 0.18, t0 + i * 0.18 + dur_in)) * fade
        put_text(cv, s, path, size, col, cx, yy, alpha=ai, anchor='c', track=track, dy=(1 - ai) * 18)
        yy += size * 1.32 + 6

def scene1(t, D):
    """Cover reveal: 3D mockup turns into view, light sweeps across, title builds beside it."""
    cv = bg_frame(t); k = D / 4.0; u = lambda s: s * k
    a = e_out(seg(t, 0, u(1.6)))
    cam = Cam(zoom=lerp(0.96, 1.02, e_io(seg(t, 0, D))))
    yaw = lerp(-0.62, -0.26, e_out(seg(t, 0, u(2.2))))
    draw_book(cv, cam, -250, 15, 470, yaw, pitch=0.04, alpha=a, sheen=lerp(-0.3, 1.3, seg(t, u(1.3), u(2.6))), lift=(1 - a) * 80)
    x = 790
    put_text(cv, 'LITTLE BLOOMS BY LEGACY', SANSX, 24, SAGE_D, x, 330, alpha=e_out(seg(t, u(0.6), u(1.2))), track=7)
    for i, (s, size, col, path) in enumerate((('Flowers', 104, GREEN, SERIF), ('Coloring Book', 86, ROSE, ITAL))):
        ai = e_out(seg(t, u(0.9 + i * 0.35), u(1.7 + i * 0.35)))
        put_text(cv, s, path, size, col, x, 380 + i * 112, alpha=ai, dy=(1 - ai) * 40)
    al = e_out(seg(t, u(1.9), u(2.6)))
    ImageDraw.Draw(cv).line((x + 6, 620, x + 6 + 120 * al, 620), fill=GOLD, width=4)
    for i, s in enumerate(('30 Beautiful Flowers of', 'Malaysia & the World')):
        ai = e_out(seg(t, u(2.2 + i * 0.2), u(2.9 + i * 0.2)))
        put_text(cv, s, SANS, 40, INK, x, 650 + i * 54, alpha=ai, dy=(1 - ai) * 20)
    return cv

def scene2(t, D):
    """The book lies open on the table; the cover opens and pages turn."""
    cv = bg_frame(t + 4); u = t / D
    tilt = 0.55; ox, oy = 0, 10
    z_end = e_io(seg(u, 0.84, 1.0))
    cam = Cam(f=1500, zoom=lerp(0.98, 1.06, e_io(u)) * lerp(1, 1.55, z_end), tx=lerp(0, -PW * 0.5, z_end), ty=lerp(0, 40, z_end))
    c_open = e_io(seg(u, 0.06, 0.30)); f1 = e_io(seg(u, 0.40, 0.58)); f2 = e_io(seg(u, 0.64, 0.82))
    if c_open < 1:
        draw_open_book(cv, cam, tilt, ox, oy, None if c_open < 0.5 else 'inside', 'p05R', flip=(c_open * math.pi, 'cover', 'inside'), cover_open=c_open)
    elif f1 < 1:
        draw_open_book(cv, cam, tilt, ox, oy, 'inside', 'p12R' if f1 > 0 else 'p05R',
                       flip=(f1 * math.pi, 'p05R', 'p09L') if f1 > 0 else None)
    elif f2 < 1:
        draw_open_book(cv, cam, tilt, ox, oy, 'p09L', 'p33R' if f2 > 0 else 'p12R',
                       flip=(f2 * math.pi, 'p12R', 'p25L') if f2 > 0 else None)
    else:
        draw_open_book(cv, cam, tilt, ox, oy, 'p25L', 'p33R')
    ca = 1 - e_io(seg(u, 0.80, 0.88))
    if ca > 0:
        caption(cv, [('30 real flowers to colour', SERIF, 58, GREEN, 0),
                     ('FUN FACTS ON EVERY FLOWER PAGE', SANSX, 24, ROSE, 5)], t, 0.25 * D, y=878, fade=ca)
    return cv

FLOWERS = [('lotus', 'Sacred Lotus'), ('heli', 'Heliconia'), ('moss', 'Moss Rose')]

def card(cv, key, name, t, T, x, rot, reveal):
    bw_, col = img(f'{key}_bw.png'), img(f'{key}_col.png')
    maxw, maxh = 820, 640
    s = min(maxw / bw_.width, maxh / bw_.height); w, h = int(bw_.width * s), int(bw_.height * s)
    pad = 34; cw, ch = max(w + 2 * pad, 600), h + 2 * pad + 56
    tex = Image.new('RGB', (cw, ch), IVORY); ax = (cw - w) // 2
    b = bw_.resize((w, h), Image.LANCZOS); c = col.resize((w, h), Image.LANCZOS)
    cut = int(w * reveal)
    art = b.copy()
    if cut > 0: art.paste(c.crop((0, 0, cut, h)), (0, 0))
    tex.paste(art, (ax, pad))
    d = ImageDraw.Draw(tex)
    if 0 < reveal < 1:  # the before/after divider with a small handle
        X = ax + cut
        d.line((X, pad, X, pad + h), fill=(255, 255, 255), width=8)
        d.line((X, pad, X, pad + h), fill=GOLD, width=3)
        d.ellipse((X - 20, pad + h / 2 - 20, X + 20, pad + h / 2 + 20), fill=IVORY, outline=GOLD, width=3)
        d.polygon([(X - 11, pad + h / 2), (X - 4, pad + h / 2 - 7), (X - 4, pad + h / 2 + 7)], fill=GOLD)
        d.polygon([(X + 11, pad + h / 2), (X + 4, pad + h / 2 - 7), (X + 4, pad + h / 2 + 7)], fill=GOLD)
    nm = text_img(name, ITAL, 34, GREEN); tex.paste(nm, ((cw - nm.width) // 2, ch - 62), nm)
    lab_b = text_img('LINE ART', SANSX, 18, MUTED, 4); lab_c = text_img('COLOURED', SANSX, 18, ROSE, 4)
    if reveal < 0.97: tex.paste(lab_b, (cw - pad - lab_b.width, ch - 52), lab_b)
    if reveal > 0.03: tex.paste(lab_c, (pad, ch - 52), lab_c)
    ca, sa = math.cos(rot), math.sin(rot); cx, cy = x, 575
    q = [(cx + (-cw / 2) * ca - (-ch / 2) * sa, cy + (-cw / 2) * sa + (-ch / 2) * ca),
         (cx + (cw / 2) * ca - (-ch / 2) * sa, cy + (cw / 2) * sa + (-ch / 2) * ca),
         (cx + (cw / 2) * ca - (ch / 2) * sa, cy + (cw / 2) * sa + (ch / 2) * ca),
         (cx + (-cw / 2) * ca - (ch / 2) * sa, cy + (-cw / 2) * sa + (ch / 2) * ca)]
    shadow(cv, q, off=(14, 22), blur=24, op=0.28)
    warp(cv, tex, q)

def scene3(t, D):
    """Before and after: the line art from the book next to a coloured example, revealed with a slider."""
    cv = bg_frame(t + 9); n = 3 if D >= 5 else 2; slot = D / n
    caption(cv, [('From line art to living colour', SERIF, 58, GREEN, 0),
                 ('COLOUR EVERY PETAL YOUR WAY', SANSX, 24, ROSE, 5)], t, 0.0, y=52)
    i = min(int(t / slot), n - 1); lt = t - i * slot
    for j in (i - 1, i, i + 1):
        if not 0 <= j < n: continue
        ljt = t - j * slot
        enter = e_out(seg(ljt, -0.05 * slot, 0.22 * slot)); leave = e_io(seg(ljt, 0.86 * slot, 1.08 * slot))
        if enter <= 0 or leave >= 1: continue
        x = W / 2 + (1 - enter) * 900 - leave * 900
        rot = (1 - enter) * 0.10 - leave * 0.08 + (0.012 if j % 2 else -0.012)
        reveal = e_io(seg(ljt, 0.22 * slot, 0.72 * slot))
        key, name = FLOWERS[j]
        card(cv, key, name, t, slot, x, rot, reveal)
    return cv

SHEETS = [('p12', -330, 20, -0.20), ('p43', -120, -20, -0.07), ('p33', 110, 10, 0.06), ('p36', 330, -5, 0.18), ('p45', 40, 150, -0.03)]

def scene4(t, D):
    """Printable: printed sheets slide onto the table and settle into a fan."""
    cv = bg_frame(t + 15); k = D / 6.0
    cam_z = lerp(1.0, 1.05, e_io(seg(t, 0, D)))
    for i, (key, dx, dy, rot) in enumerate(SHEETS):
        t0 = (0.15 + i * 0.32) * k; x = e_back(seg(t, t0, t0 + 0.75 * k), 1.1)
        if x <= 0: continue
        im = TEX[key]() if key not in _sheet_cache else _sheet_cache[key]
        _sheet_cache[key] = im
        hh = 330 if key == 'p45' else 470; ww = hh * im.width / im.height
        cx = W / 2 + (dx * cam_z) + (1 - x) * (260 if i % 2 else -260); cy = 600 + dy * cam_z + (1 - x) * 820
        r = rot + (1 - x) * (0.5 if i % 2 else -0.5)
        ww *= cam_z; hh *= cam_z
        ca, sa = math.cos(r), math.sin(r)
        q = [(cx + px * ca - py * sa, cy + px * sa + py * ca) for px, py in ((-ww / 2, -hh / 2), (ww / 2, -hh / 2), (ww / 2, hh / 2), (-ww / 2, hh / 2))]
        shadow(cv, q, off=(10, 16), blur=18, op=0.26)
        warp(cv, None, q, key=key)
    caption(cv, [('Printable at home', SERIF, 60, GREEN, 0),
                 ('A4 & US LETTER PDF  •  PRINT ANY PAGE YOU LIKE', SANSX, 24, ROSE, 4)], t, 1.9 * k, y=52)
    return cv
_sheet_cache = {}

def scene5(t, D):
    """Closing: the cover again with the message and the call to buy."""
    cv = bg_frame(t + 21); k = D / 9.0; u = lambda s: s * k
    a = e_out(seg(t, 0, u(1.0)))
    cam = Cam(zoom=lerp(0.98, 1.03, e_io(seg(t, 0, D))))
    yaw = lerp(-0.45, -0.22, e_out(seg(t, 0, u(2.0)))) + 0.015 * math.sin(t * 0.9)
    draw_book(cv, cam, -275, 25, 470, yaw, pitch=0.04, alpha=a, sheen=lerp(-0.3, 1.3, seg(t, u(4.6), u(6.0))), lift=(1 - a) * 60)
    x = 760
    lines = (('Bring Nature', SERIF, 80, GREEN), ('to Life', SERIF, 80, GREEN), ('Through Colors', ITAL, 80, ROSE))
    for i, (s, p, size, col) in enumerate(lines):
        ai = e_out(seg(t, u(0.5 + i * 0.35), u(1.3 + i * 0.35)))
        put_text(cv, s, p, size, col, x, 250 + i * 96, alpha=ai, dy=(1 - ai) * 34)
    al = e_out(seg(t, u(1.9), u(2.5)))
    ImageDraw.Draw(cv).line((x + 6, 560, x + 6 + 130 * al, 560), fill=GOLD, width=4)
    # instant download line with a small download icon
    ai = e_out(seg(t, u(2.4), u(3.1)))
    if ai > 0:
        lay = Image.new('RGBA', (60, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse((2, 2, 58, 58), outline=SAGE_D + (int(255 * ai),), width=4)
        d.line((30, 15, 30, 38), fill=GREEN + (int(255 * ai),), width=5)
        d.polygon([(19, 30), (41, 30), (30, 43)], fill=GREEN + (int(255 * ai),)); d.line((18, 47, 42, 47), fill=GREEN + (int(255 * ai),), width=4)
        cv.paste(lay, (x + 4, round(598 + (1 - ai) * 16)), lay)
        put_text(cv, 'Instant Digital Download', SANS, 44, INK, x + 80, 597, alpha=ai, dy=(1 - ai) * 16)
    # call to action button, gentle pulse once it has landed
    ab = e_out(seg(t, u(3.3), u(4.0)))
    if ab > 0:
        pulse = 1 + 0.025 * math.sin(max(0, t - u(4.2)) * 3.2) * (t > u(4.2))
        bw_, bh_ = 470 * pulse, 92 * pulse; bx, by = x + 4 + (470 - bw_) / 2, 700 + (92 - bh_) / 2 + (1 - ab) * 24
        shadow(cv, [(bx, by), (bx + bw_, by), (bx + bw_, by + bh_), (bx, by + bh_)], off=(0, 10), blur=16, op=0.25 * ab)
        pill(cv, bx, by, bw_, bh_, ROSE, alpha=ab)
        put_text(cv, 'Get Your Copy Today', SANSX, 40, (255, 255, 255), bx + bw_ / 2, by + bh_ / 2 - 30, alpha=ab, anchor='c')
    put_text(cv, 'LITTLE BLOOMS BY LEGACY', SANSX, 22, SAGE_D, x + 6, 840, alpha=e_out(seg(t, u(4.2), u(4.9))), track=7)
    return cv

SCENES = [('S1', scene1), ('S2', scene2), ('S3', scene3), ('S4', scene4), ('S5', scene5)]

def frame_at(T, cut):
    tm = TIMINGS[cut]; starts = []; acc = 0.0
    for name, _ in SCENES: starts.append(acc); acc += tm[name]
    i = max(j for j, s in enumerate(starts) if T >= s - 1e-9)
    name, fn = SCENES[i]; t = T - starts[i]
    cur = fn(t, tm[name])
    if i > 0 and t < XFADE:  # cross-dissolve from the previous scene's continuing motion
        pn, pf = SCENES[i - 1]; prev = pf(tm[pn] + t, tm[pn])
        cur = Image.blend(prev, cur, e_io(t / XFADE))
    if i == 0 and T < 0.35:  # fade up from cream
        cur = Image.blend(Image.new('RGB', (W, H), CREAM), cur, e_io(T / 0.35))
    return cur

def total(cut): return sum(TIMINGS[cut].values())

def _render(args):
    n, cut = args
    return frame_at(n / FPS, cut).tobytes()

def encode(cut, out):
    from multiprocessing import Pool
    N = int(round(total(cut) * FPS))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p',
                           '-profile:v', 'high', '-movflags', '+faststart', '-metadata', 'title=Little Blooms by Legacy - Flowers Coloring Book', out],
                          stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, b in enumerate(pool.imap(_render, [(n, cut) for n in range(N)], chunksize=4)):
            ff.stdin.write(b)
            if k % 60 == 0: print(f'{cut}: frame {k}/{N}', flush=True)
    ff.stdin.close(); ff.wait()
    print('wrote', out)

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'full'
    if mode == 'stills':
        os.makedirs(os.path.join(HERE, 'out', 'storyboard'), exist_ok=True)
        for T in [float(x) for x in sys.argv[2:]] or [2.6, 5.2, 7.2, 8.6, 11.2, 13.4, 18.6, 27.0]:
            frame_at(T, 'full').save(os.path.join(HERE, 'out', 'storyboard', f'frame_{T:05.1f}s.png'))
    elif mode == 'frame':
        frame_at(float(sys.argv[3]), sys.argv[2]).save(sys.argv[4])
    else:
        name = {'full': 'Little-Blooms-Promo-30s.mp4', 'etsy': 'Little-Blooms-Etsy-15s.mp4'}[mode]
        encode(mode, os.path.join(HERE, 'out', name))
