"""Tropical Fruits of Malaysia - 15 s vertical ad (1080x1920, 30 fps), built only from the book's own files.

    python3 marketing/video_vol2/make_ad.py          -> out/Tropical-Fruits-Ad-15s-9x16.mp4
    python3 marketing/video_vol2/make_ad.py stills   -> out/stills/*.png (one frame per scene)
Needs the hi-res page renders in books/vol2_tropical_fruits/build/hi (see listing images).
"""
import math, os, sys, subprocess
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
BOOK = HERE.parent.parent / "books/vol2_tropical_fruits"
OUT = HERE / "out"
W, H, FPS, DUR = 1080, 1920, 30, 15.0

# brand colours from the brief
GREEN, CREAM, ORANGE = (49, 92, 72), (255, 248, 234), (244, 166, 77)
MINT, YELLOW, PINK = (117, 185, 160), (242, 214, 109), (233, 137, 145)
INK = (52, 52, 46)
HEAD = str(BOOK / "fonts/Baloo2-ExtraBold.ttf")
HEAD_B = str(BOOK / "fonts/Baloo2-Bold.ttf")
BODY_I = str(BOOK / "fonts/Andika-Italic.ttf")
BODY_B = str(BOOK / "fonts/Andika-Bold.ttf")


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def e_out(x): return 1 - (1 - x) ** 3
def e_io(x): return 0.5 - 0.5 * math.cos(math.pi * x)
def e_back(x, s=1.5): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
def lerp(a, b, x): return a + (b - a) * x


# ------------------------------------------------------------------ assets
@lru_cache(None)
def page(i):
    p = {1: BOOK / "art/cover.png", 50: BOOK / "art/back_cover.png"}.get(i, BOOK / f"build/hi/p{i}.png")
    return Image.open(p).convert("RGB")


@lru_cache(None)
def page_h(i, h):
    im = page(i)
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


@lru_cache(None)
def fruit(name, h):
    """Coloured fruit picture from the book, white surround made transparent."""
    im = Image.open(BOOK / "art/colour" / f"{name.lower().replace(' ', '_')}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    lab, _ = ndi.label(a.min(axis=2) > 236)
    edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    alpha = Image.fromarray((~np.isin(lab, list(edge)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert("RGBA"); out.putalpha(alpha)
    out = out.crop(out.getbbox())
    return out.resize((round(out.width * h / out.height), h), Image.LANCZOS)


@lru_cache(None)
def durian_pair(w):
    """Coloured durian and a line-only copy made from the same pixels, so they line up exactly."""
    col = Image.open(BOOK / "art/colour/durian.png").convert("RGB")
    a = np.asarray(col).astype(int)
    lines = (a.mean(axis=2) < 90)
    bw = Image.fromarray(np.where(lines[..., None], 30, 255).astype(np.uint8).repeat(3, 2))
    s = w / col.width
    size = (w, round(col.height * s))
    return col.resize(size, Image.LANCZOS), bw.resize(size, Image.LANCZOS)


@lru_cache(None)
def manggi(h):
    """Manggi, the mangosteen mascot, cut from the back cover inside a soft oval."""
    im = Image.open(BOOK / "art/back_cover_original.png").convert("RGB").crop((40, 238, 292, 580))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((6, 6, im.width - 6, im.height - 6), fill=255)
    im = im.convert("RGBA"); im.putalpha(m.filter(ImageFilter.GaussianBlur(6)))
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


@lru_cache(None)
def leaf(length, col, vein):
    """A tropical leaf drawn as a pointed oval with a midrib and side veins (RGBA, base at left middle)."""
    L, Wd, k = length, int(length * 0.42), 2
    im = Image.new("RGBA", (L * k, Wd * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    for i in range(61):
        x = i / 60
        hw = math.sin(math.pi * x) ** 0.8 * (1 - 0.35 * x)
        pts.append((x * L * k, (0.5 - 0.48 * hw) * Wd * k))
    pts += [(x, Wd * k - y) for x, y in reversed(pts)]
    d.polygon(pts, fill=col + (255,))
    d.line([(0, Wd * k / 2), (L * k * 0.97, Wd * k / 2)], fill=vein + (255,), width=4 * k)
    for i in range(1, 9):
        x0 = L * k * i / 10
        for sgn in (-1, 1):
            d.line([(x0, Wd * k / 2), (x0 + L * k * 0.08, Wd * k / 2 + sgn * Wd * k * 0.36 * math.sin(math.pi * i / 10))],
                   fill=vein + (200,), width=3 * k)
    return im.resize((L, Wd), Image.LANCZOS)


def font(p, s): return ImageFont.truetype(p, s)


# ------------------------------------------------------------------ drawing helpers
def paste(cv, im, x, y, alpha=1.0, shadow=0):
    im = im if im.mode == "RGBA" else im.convert("RGBA")
    if alpha < 1:
        im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    if shadow:
        sh = Image.new("RGBA", (im.width + 4 * shadow, im.height + 4 * shadow), (0, 0, 0, 0))
        sh.paste((30, 45, 35, int(110 * alpha)), (2 * shadow, 2 * shadow), im.split()[3])
        sh = sh.filter(ImageFilter.GaussianBlur(shadow))
        cv.alpha_composite(sh, (int(x - 2 * shadow + shadow * 0.4), int(y - 2 * shadow + shadow * 0.9)))
    cv.alpha_composite(im, (int(x), int(y)))


def center(cv, im, cx, cy, alpha=1.0, shadow=0, scale=1.0, angle=0.0):
    if scale != 1.0:
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.BICUBIC)
    if angle:
        im = im.convert("RGBA").rotate(angle, expand=True, resample=Image.BICUBIC)
    paste(cv, im, cx - im.width / 2, cy - im.height / 2, alpha, shadow)


def text(cv, s, f, size, col, cx, y, alpha=1.0, rise=0.0):
    fnt = font(f, size)
    layer = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((cx, y + rise), s, font=fnt, fill=col + (int(255 * alpha),), anchor="ms")
    cv.alpha_composite(layer)


def caption(cv, lines, t, t0, t1, y=300, cx=None):
    """Lines rise and fade in one after another, then fade out before the scene ends."""
    out = 1 - seg(t, t1 - 0.3, t1)
    for k, (s, f, size, col) in enumerate(lines):
        a = e_out(seg(t, t0 + k * 0.18, t0 + k * 0.18 + 0.45)) * out
        if a > 0:
            text(cv, s, f, size, col, W / 2 if cx is None else cx, y, a, rise=(1 - a) * 30)
        y += size * 1.12


def pill_caption(cv, s, t, t0, t1, y, size=64, fill=GREEN, col=CREAM, cx=None):
    a = e_out(seg(t, t0, t0 + 0.4)) * (1 - seg(t, t1 - 0.3, t1))
    if a <= 0:
        return
    cx = W / 2 if cx is None else cx
    fnt = font(HEAD, size)
    w = fnt.getlength(s) + 90
    layer = Image.new("RGBA", cv.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sc = lerp(0.85, 1.0, e_back(seg(t, t0, t0 + 0.4)))
    hh = size * 1.6 * sc
    d.rounded_rectangle((cx - w * sc / 2, y - hh / 2, cx + w * sc / 2, y + hh / 2), radius=hh / 2, fill=fill + (int(240 * a),))
    d.text((cx, y + size * 0.08), s, font=font(HEAD, int(size * sc)), fill=col + (int(255 * a),), anchor="mm")
    cv.alpha_composite(layer)


def book(cv, cx, cy, h, alpha=1.0, tilt=0.0, sheen=None, thick=26):
    """Cover with a page block on the right and a soft shadow, so it reads as a real book."""
    cov = page_h(1, h).convert("RGBA")
    w = cov.width
    blk = Image.new("RGBA", (w + thick, h + thick // 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(blk)
    d.rectangle((thick, thick // 2, w + thick - 1, h + thick // 2 - 1), fill=(236, 228, 210, 255))
    for i in range(0, thick, 4):
        d.line([(w + i, thick // 2 + 4), (w + i, h + thick // 2 - 4)], fill=(214, 204, 184, 255), width=1)
    c = cov.copy()
    if sheen is not None:
        L = Image.new("L", c.size, 0)
        x = lerp(-0.4, 1.4, sheen) * w
        ImageDraw.Draw(L).polygon([(x - 90, 0), (x + 30, 0), (x - 90 + 160, h), (x - 210 + 160, h)], fill=70)
        L = L.filter(ImageFilter.GaussianBlur(30))
        white = Image.new("RGBA", c.size, (255, 255, 255, 255)); white.putalpha(L)
        c.alpha_composite(white)
    blk.alpha_composite(c, (0, 0))
    center(cv, blk, cx, cy, alpha, shadow=34, angle=tilt)


def background(t, warm=1.0):
    cv = Image.new("RGBA", (W, H), CREAM + (255,))
    # sunbeams
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k, (x0, wd) in enumerate([(120, 160), (420, 110), (760, 200)]):
        a = int((26 + 14 * math.sin(t * 1.3 + k)) * warm)
        d.polygon([(x0, -50), (x0 + wd, -50), (x0 + wd + 520, H), (x0 + 520, H)], fill=(255, 226, 150, a))
    cv.alpha_composite(layer.filter(ImageFilter.GaussianBlur(40)))
    return cv


LEAVES = [  # (base x, base y, angle, length, colour, vein, sway phase)
    (-60, 90, -25, 470, GREEN, MINT, 0.0), (-40, 620, 15, 480, (66, 122, 92), (150, 205, 170), 1.3),
    (W + 60, 120, 200, 450, (66, 122, 92), (150, 205, 170), 0.7), (W + 40, 1700, 160, 560, GREEN, MINT, 2.1),
    (-50, 1780, -10, 540, MINT, (190, 225, 205), 2.8), (W + 70, 980, 185, 420, MINT, (190, 225, 205), 1.9),
]


def leaves(cv, t, push=0.0, alpha=1.0):
    """Leaves at the edges sway in a breeze; push > 0 moves them off screen (camera moving through)."""
    for bx, by, ang, ln, col, vein, ph in globals()["LEAVES"]:
        lf = leaf(ln, col, vein)
        a = ang + 5 * math.sin(t * 1.6 + ph)
        rot = lf.rotate(-a, expand=True, resample=Image.BICUBIC)
        dx = -1 if bx < W / 2 else 1
        x = bx + dx * push * 420 - rot.width / 2 + math.cos(math.radians(a)) * ln / 2
        y = by - rot.height / 2 + math.sin(math.radians(a)) * ln / 2
        paste(cv, rot, x, y, alpha)


def turn(cv, a_img, b_img, cx, cy, p):
    """Page turn about the left edge: page A folds away to the left, revealing page B under it."""
    w, h = a_img.size
    x0, y0 = cx - w / 2, cy - h / 2
    paste(cv, b_img, x0, y0, shadow=26)
    if p < 1:
        k = math.cos(p * math.pi / 2)
        ww = max(1, round(w * k))
        fold = a_img.resize((ww, h), Image.BICUBIC).convert("RGBA")
        dark = Image.new("RGBA", fold.size, (20, 30, 20, int(120 * (1 - k))))
        fold.alpha_composite(dark)
        paste(cv, fold, x0, y0, shadow=int(10 + 20 * (1 - k)))


# ------------------------------------------------------------------ scenes (absolute time)
def scene1(t):  # 0-3  first impression
    cv = background(t)
    p = e_io(seg(t, 0, 3.2))
    for name, x, y, h, ph in [("Durian", 230, 1460, 300, 0), ("Rambutan", 860, 1500, 230, 1),
                              ("Mangosteen", 820, 1240, 200, 2), ("Langsat", 200, 1200, 260, 3),
                              ("Pineapple", 560, 1640, 330, 4)]:
        a = e_out(seg(t, 0.15 * ph, 0.15 * ph + 0.8))
        center(cv, fruit(name, h), x, y + (1 - a) * 80 + 6 * math.sin(t * 2 + ph), a, shadow=14)
    up = e_back(seg(t, 0.05, 1.05), 1.1)
    book(cv, W / 2, lerp(1500, 1010, up), int(lerp(760, 860, p)), alpha=clamp(up * 1.3), tilt=lerp(-6, -2, p))
    leaves(cv, t, push=0.25 * p)
    caption(cv, [("Discover the", HEAD_B, 70, GREEN), ("Tropical Treasures", HEAD, 98, GREEN),
                 ("of Malaysia", HEAD, 98, ORANGE)], t, 0.1, 3.0, y=250)
    return cv


def scene2(t):  # 3-6  product reveal, push-in, cover opens
    cv = background(t)
    leaves(cv, t, push=0.25 + 0.5 * e_io(seg(t, 3, 4.2)))
    u = t - 3
    zoom = e_io(seg(u, 0, 2.0))
    h = int(lerp(880, 1180, zoom))
    cy = lerp(1000, 1060, zoom)
    if u < 2.0:
        book(cv, W / 2, cy, h, tilt=lerp(-2, 0, zoom), sheen=seg(u, 0.3, 1.6))
    else:
        pg = page_h(5, h).convert("RGBA")
        cov = page_h(1, h).convert("RGBA")
        turn(cv, cov, pg, W / 2, cy, e_io(seg(u, 2.0, 2.8)))
    pill_caption(cv, "30 Amazing Tropical Fruits", t, 3.25, 6.0, 300, size=62)
    return cv


ZOOMS = [  # page, start t, end t, crop box at start (fraction of page) -> crop box at end
    (5, 6.0, 6.7, (0, 0, 1, 1), (0.03, 0.09, 0.97, 0.69)),                # line art
    (5, 6.7, 7.4, (0.03, 0.09, 0.97, 0.69), (0.03, 0.70, 0.71, 0.90)),    # Did You Know?
    (5, 7.4, 8.0, (0.03, 0.70, 0.71, 0.90), (0.68, 0.685, 0.97, 0.875)),   # Real Colours
    (5, 8.0, 8.6, (0.68, 0.685, 0.97, 0.875), (0.03, 0.86, 0.80, 0.97)),   # Trace the name
]


def crop_view(i, box, w, h):
    im = page(i)
    x0, y0, x1, y1 = box
    c = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
    s = min(w / c.width, h / c.height)
    return c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)


def scene3(t):  # 6-10 inside the book
    cv = background(t, 0.6)
    VW, VH = 960, 1180
    if t < 8.6:
        for i, a, b, b0, b1 in ZOOMS:
            if a <= t < b:
                x = e_io(seg(t, a + 0.1, b))
                box = tuple(lerp(p, q, x) for p, q in zip(b0, b1))
                v = crop_view(i, box, VW, VH)
                paste(cv, v.convert("RGBA"), W / 2 - v.width / 2, 1060 - v.height / 2, shadow=24)
        for lab, a, b in [("Big pictures to colour", 6.0, 6.7), ("Fun facts", 6.7, 7.4),
                          ("Real Colours", 7.4, 8.0), ("Trace the name", 8.0, 8.6)]:
            if a <= t < b:
                pill_caption(cv, lab, t, a + 0.05, b, 1760, size=46, fill=ORANGE, col=INK)
    else:
        h = 1180
        a, b = page_h(5, h), page_h(43, h)
        c = page_h(39, h)
        if t < 9.3:
            turn(cv, a.convert("RGBA"), b.convert("RGBA"), W / 2, 1060, e_io(seg(t, 8.6, 9.0)))
            pill_caption(cv, "Fruit Passport", t, 8.75, 9.3, 1760, size=46, fill=ORANGE, col=INK)
        else:
            turn(cv, b.convert("RGBA"), c.convert("RGBA"), W / 2, 1060, e_io(seg(t, 9.3, 9.7)))
            pill_caption(cv, "Puzzles & word search", t, 9.45, 10.0, 1760, size=46, fill=ORANGE, col=INK)
    caption(cv, [("Colour • Learn • Explore", HEAD, 86, GREEN)], t, 6.0, 10.0, y=300)
    return cv


def scene4(t):  # 10-13 learning adventure
    cv = background(t)
    u = t - 10
    col, bw = durian_pair(740)
    cx, cy = W / 2, 900
    card = Image.new("RGBA", (col.width + 80, col.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 50, fill=(255, 255, 255, 255))
    pop = e_back(seg(u, 0, 0.45))
    center(cv, card, cx, cy, clamp(pop * 1.5), shadow=30, scale=lerp(0.8, 1.0, pop))
    if pop >= 0.99:
        x0, y0 = cx - col.width / 2, cy - col.height / 2
        paste(cv, bw.convert("RGBA"), x0, y0)
        r = e_io(seg(u, 0.5, 2.2))  # colour fills in with a diagonal crayon wipe
        m = Image.new("L", col.size, 0)
        edge = r * (col.width + col.height)
        ImageDraw.Draw(m).polygon([(0, 0), (edge, 0), (edge - col.height, col.height), (0, col.height)], fill=255)
        c = col.convert("RGBA"); c.putalpha(m.filter(ImageFilter.GaussianBlur(14)))
        paste(cv, c, x0, y0)
    for name, x, y, h, ph in [("Rambutan", 160, 1790, 200, 0), ("Mangosteen", 360, 1800, 170, 1), ("Starfruit", 930, 500, 190, 2)]:
        a = e_out(seg(u, 0.2 + 0.15 * ph, 0.9 + 0.15 * ph))
        center(cv, fruit(name, h), x, y + 8 * math.sin(t * 2.2 + ph), a, shadow=12)
    mp = e_back(seg(u, 0.6, 1.2))
    if mp > 0:
        center(cv, manggi(430), 840 + (1 - mp) * 300, 1590, clamp(mp * 1.4), shadow=16, angle=4 * math.sin(t * 4))
        b = e_out(seg(u, 1.0, 1.4)) * (1 - seg(t, 12.7, 13))
        if b > 0:
            text(cv, "Hi! I'm Manggi!", HEAD, 56, GREEN, 400, 1560, b)
    leaves(cv, t, push=0.35)
    pill_caption(cv, "Learning Made Fun!", t, 10.15, 13.0, 300, size=74, fill=GREEN, col=CREAM)
    return cv


def scene5(t):  # 13-15 brand shot
    cv = background(t)
    u = t - 13
    a = e_out(seg(u, 0, 0.6))
    book(cv, W / 2, 960, int(lerp(820, 900, a)), tilt=-2, sheen=seg(u, 0.3, 1.6))
    leaves(cv, t, push=0.1)
    caption(cv, [("Little Books.", HEAD, 84, GREEN), ("Big Discoveries.", HEAD, 84, ORANGE)], t, 13.1, 15.4, y=200)
    caption(cv, [("Little Blooms by Legacy", HEAD, 72, GREEN),
                 ("Explore. Colour. Discover.", BODY_I, 52, ORANGE)], t, 13.5, 15.4, y=1560)
    return cv


SCENES = [(0, 3, scene1), (3, 6, scene2), (6, 10, scene3), (10, 13, scene4), (13, 15, scene5)]
XF = 0.3


def frame(t):
    for k, (a, b, fn) in enumerate(SCENES):
        if a <= t < b or (k == len(SCENES) - 1 and t >= b - 1e-6):
            cur = fn(min(t, b - 1e-3))
            if k + 1 < len(SCENES) and k != 1 and t > b - XF:  # dissolve into the next scene (scene 2 hands its page straight to scene 3)
                nxt = SCENES[k + 1][2](b)
                cur = Image.blend(cur, nxt, (t - (b - XF)) / XF)
            return cur.convert("RGB")


def render(i):
    return np.asarray(frame(i / FPS)).tobytes()


def main():
    OUT.mkdir(exist_ok=True)
    if sys.argv[1:] == ["stills"]:
        (OUT / "stills").mkdir(exist_ok=True)
        for t in [1.8, 4.6, 5.8, 7.4, 8.3, 9.8, 12.4, 14.6]:
            frame(t).save(OUT / "stills" / f"t{t:05.2f}.png")
        return
    n = int(DUR * FPS)
    out = OUT / "Tropical-Fruits-Ad-15s-9x16.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for buf in pool.imap(render, range(n), chunksize=4):
            ff.stdin.write(buf)
    ff.stdin.close(); ff.wait()
    print(out)


if __name__ == "__main__":
    main()
