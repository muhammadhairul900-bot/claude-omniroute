import fitz, math, glob, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

S = '/tmp/claude-0/-home-user-claude-omniroute/fa8dbf36-01fc-5205-be78-f47aa07e8b78/scratchpad'
PF = S + '/pf/'
OUT = '/home/user/claude-omniroute/marketing/etsy_listing/'
PDF = '/home/user/claude-omniroute/books/Flowers_Coloring_Book_Vol1_Edition3.0_FINAL.pdf'

K = 2                      # supersampling
W, H = 3000, 2250
SERIF = PF + 'Fraunces-normal-600.ttf'
SERIF_B = PF + 'Fraunces-normal-700.ttf'
ITAL = PF + 'Fraunces-italic-500.ttf'
SANS = PF + 'Nunito-normal-700.ttf'
SANS_M = PF + 'Nunito-normal-500.ttf'
SANS_X = PF + 'Nunito-normal-800.ttf'

# ---- palette
CREAM = (251, 246, 238)
IVORY = (255, 253, 248)
BLUSH = (246, 218, 226)
BLUSH_D = (232, 178, 196)
SAGE = (220, 233, 219)
SAGE_D = (150, 186, 152)
LAV = (233, 225, 243)
LAV_D = (184, 165, 214)
GREEN = (47, 84, 60)       # headline
ROSE = (196, 82, 122)      # accent
GOLD = (196, 160, 98)
INK = (78, 68, 76)
MUTED = (132, 120, 128)

doc = fitz.open(PDF)
_cache = {}


def page(i, h):
    """Render PDF page i (1-based) to pixel height h (in final px, scaled by K)."""
    hh = h * K
    key = (i, hh)
    if key not in _cache:
        zoom = hh / 792
        pm = doc[i - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
        _cache[key] = Image.frombytes('RGB', (pm.width, pm.height), pm.samples)
    return _cache[key]


CUTS = [Image.open(f) for f in sorted(glob.glob(S + '/l2/ct*.png'))]


def F(f, s):
    return ImageFont.truetype(f, int(s * K))


class Canvas:
    def __init__(self, bg=CREAM):
        self.im = Image.new('RGB', (W * K, H * K), bg)
        self.d = ImageDraw.Draw(self.im)

    # coordinates are given in final px
    def text(self, xy, s, font, size, fill, anchor='la', spacing=0):
        x, y = xy
        if spacing:
            f = F(font, size)
            total = sum(f.getlength(c) for c in s) + spacing * K * (len(s) - 1)
            if anchor[0] == 'm':
                x0 = x * K - total / 2
            elif anchor[0] == 'r':
                x0 = x * K - total
            else:
                x0 = x * K
            for c in s:
                self.d.text((x0, y * K), c, font=f, fill=fill, anchor='l' + anchor[1])
                x0 += f.getlength(c) + spacing * K
            return
        self.d.text((x * K, y * K), s, font=F(font, size), fill=fill, anchor=anchor)

    def width(self, s, font, size):
        return F(font, size).getlength(s) / K

    def fit(self, xy, s, font, size, fill, maxw, anchor='la'):
        while self.width(s, font, size) > maxw:
            size -= 1
        self.text(xy, s, font, size, fill, anchor)
        return size

    def rrect(self, box, r, fill=None, outline=None, w=0):
        self.d.rounded_rectangle([v * K for v in box], radius=r * K, fill=fill, outline=outline, width=int(w * K))

    def ellipse(self, box, fill=None, outline=None, w=0):
        self.d.ellipse([v * K for v in box], fill=fill, outline=outline, width=int(w * K))

    def line(self, pts, fill, w):
        self.d.line([(x * K, y * K) for x, y in pts], fill=fill, width=int(w * K), joint='curve')

    def paste(self, img, x, y, shadow=True, blur=30, off=(0, 24), alpha=70, angle=0):
        img = img.convert('RGBA')
        if angle:
            img = img.rotate(angle, expand=True, resample=Image.BICUBIC)
        X, Y = int(x * K), int(y * K)
        if shadow:
            pad = blur * K * 3
            sh = Image.new('RGBA', (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
            a = img.split()[3].point(lambda v: alpha * v // 255)
            sh.paste((60, 40, 50, 255), (pad, pad), a)
            sh = sh.filter(ImageFilter.GaussianBlur(blur * K))
            self.im.paste(sh, (X - pad + off[0] * K, Y - pad + off[1] * K), sh)
        self.im.paste(img, (X, Y), img)

    def sticker(self, idx, x, y, h, angle=0, shadow=True):
        c = CUTS[idx]
        c = c.resize((round(c.width * h * K / c.height), h * K), Image.LANCZOS)
        self.paste(c, x, y, shadow=shadow, blur=8, off=(0, 8), alpha=45, angle=angle)
        return c.width / K

    def blob(self, box, fill, alpha=255):
        L = Image.new('RGBA', self.im.size, (0, 0, 0, 0))
        ImageDraw.Draw(L).ellipse([v * K for v in box], fill=fill + (alpha,))
        self.im.paste(L, (0, 0), L)

    def save(self, name):
        out = self.im.resize((W, H), Image.LANCZOS)
        out.save(OUT + name, quality=93, subsampling=0)
        import os; os.makedirs(OUT + 'png', exist_ok=True)
        out.save(OUT + 'png/' + name.replace('.jpg', '.png'), optimize=True)
        return out


# ---- shared brand furniture
def frame(c, eyebrow, n):
    c.text((150, 118), 'LITTLE BLOOMS BY LEGACY', SANS_X, 30, SAGE_D, 'ls', spacing=7)
    c.text((W - 150, 118), eyebrow, SANS_X, 30, BLUSH_D, 'rs', spacing=7)
    c.line([(150, 150), (W - 150, 150)], (232, 222, 210), 3)
    # footer
    c.line([(150, H - 120), (W - 150, H - 120)], (232, 222, 210), 3)
    c.text((150, H - 70), 'Flowers Coloring Book  •  Vol. 1', SANS_M, 32, MUTED, 'ls')
    c.text((W - 150, H - 70), f'{n:02d} / 08', SANS_M, 32, MUTED, 'rs')


def headline(c, y, main, accent=None, size=118, x=W // 2, anchor='ms', asize=None):
    c.text((x, y), main, SERIF, size, GREEN, anchor)
    if accent:
        c.text((x, y + (asize or size) * 1.12), accent, ITAL, asize or size, ROSE, anchor)


def leaf_bullet(c, x, y, s=28, col=SAGE_D):
    # small leaf shape
    L = Image.new('RGBA', (s * 2 * K, s * 2 * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.ellipse((0, s * K * 0.55, s * 2 * K, s * K * 1.45), fill=col + (255,))
    L = L.rotate(35, resample=Image.BICUBIC)
    c.im.paste(L, (int((x - s) * K), int((y - s) * K)), L)


def chip(c, x, y, txt, fill, col, size=40, padx=44, h=96):
    w = c.width(txt, SANS_X, size) + 2 * padx
    c.rrect((x, y, x + w, y + h), h // 2, fill=fill)
    c.text((x + w / 2, y + h / 2), txt, SANS_X, size, col, 'mm')
    return w


# ---- line icons (drawn at final coordinates, stroke in final px)
def icon(c, kind, cx, cy, r, col=GREEN, bg=None):
    if bg:
        c.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    s = r * 0.5
    w = max(6, r * 0.075)
    L = lambda pts: c.line(pts, col, w)
    if kind == 'flower':
        for k in range(5):
            a = k * 2 * math.pi / 5 - math.pi / 2
            px, py = cx + math.cos(a) * s * 0.55, cy - s * 0.15 + math.sin(a) * s * 0.55
            c.ellipse((px - s * 0.38, py - s * 0.38, px + s * 0.38, py + s * 0.38), outline=col, w=w)
        c.ellipse((cx - s * 0.2, cy - s * 0.35, cx + s * 0.2, cy + s * 0.05), fill=col)
        L([(cx, cy + s * 0.45), (cx, cy + s * 1.05)])
    elif kind == 'puzzle':
        g = s * 0.62
        for i in range(3):
            for j in range(3):
                x0, y0 = cx - g * 1.5 + i * g, cy - g * 1.5 + j * g
                if (i + j) % 2 == 0:
                    c.rrect((x0 + 4, y0 + 4, x0 + g - 4, y0 + g - 4), 6, fill=col)
                else:
                    c.rrect((x0 + 4, y0 + 4, x0 + g - 4, y0 + g - 4), 6, outline=col, w=w * 0.7)
    elif kind == 'palette':
        c.ellipse((cx - s, cy - s * 0.85, cx + s, cy + s * 0.85), outline=col, w=w)
        for (dx, dy) in [(-0.45, -0.3), (0, -0.5), (0.45, -0.3), (-0.5, 0.2)]:
            c.ellipse((cx + dx * s - s * 0.15, cy + dy * s - s * 0.15, cx + dx * s + s * 0.15, cy + dy * s + s * 0.15), fill=col)
        c.ellipse((cx + s * 0.15, cy + s * 0.1, cx + s * 0.55, cy + s * 0.5), fill=bg or IVORY, outline=col, w=w)
    elif kind == 'leaf':
        a = math.radians(-45); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
        Ln = s * 2.0; bx0, by0 = cx - ux * Ln / 2, cy - uy * Ln / 2
        up, dn = [], []
        for k in range(31):
            t = k / 30; wd = math.sin(math.pi * t) ** 0.9 * s * 0.55
            px, py = bx0 + ux * Ln * t, by0 + uy * Ln * t
            up.append((px + vx * wd, py + vy * wd)); dn.append((px - vx * wd, py - vy * wd))
        L(up + dn[::-1] + [up[0]])
        L([(bx0 - ux * s * 0.3, by0 - uy * s * 0.3), (bx0 + ux * Ln * 0.85, by0 + uy * Ln * 0.85)])
    elif kind == 'pencil':
        a = math.radians(-45)
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        Lh, hw = s * 1.9, s * 0.28
        p0x, p0y = cx - ux * Lh / 2, cy - uy * Lh / 2
        tip = (p0x - ux * s * 0.45, p0y - uy * s * 0.45)
        q = [(p0x + vx * hw, p0y + vy * hw), (p0x + ux * Lh + vx * hw, p0y + uy * Lh + vy * hw),
             (p0x + ux * Lh - vx * hw, p0y + uy * Lh - vy * hw), (p0x - vx * hw, p0y - vy * hw)]
        L(q + [q[0]])
        L([q[0], tip, q[3]])
        L([(p0x + ux * Lh * 0.82 + vx * hw, p0y + uy * Lh * 0.82 + vy * hw), (p0x + ux * Lh * 0.82 - vx * hw, p0y + uy * Lh * 0.82 - vy * hw)])
    elif kind == 'bubble':
        c.rrect((cx - s, cy - s * 0.8, cx + s, cy + s * 0.55), s * 0.35, outline=col, w=w)
        L([(cx - s * 0.35, cy + s * 0.55), (cx - s * 0.6, cy + s * 0.95), (cx - s * 0.05, cy + s * 0.55)])
        c.text((cx, cy - s * 0.12), 'BM·EN', SANS_X, s * 0.42, col, 'mm')
    elif kind == 'search':
        c.ellipse((cx - s * 0.75, cy - s * 0.75, cx + s * 0.35, cy + s * 0.35), outline=col, w=w)
        L([(cx + s * 0.25, cy + s * 0.25), (cx + s * 0.85, cy + s * 0.85)])
    elif kind == 'medal':
        L([(cx - s * 0.45, cy - s * 1.0), (cx - s * 0.1, cy - s * 0.15)])
        L([(cx + s * 0.45, cy - s * 1.0), (cx + s * 0.1, cy - s * 0.15)])
        c.ellipse((cx - s * 0.6, cy - s * 0.3, cx + s * 0.6, cy + s * 0.9), outline=col, w=w)
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rr = s * 0.32 if k % 2 == 0 else s * 0.14
            pts.append((cx + math.cos(a) * rr, cy + s * 0.3 + math.sin(a) * rr))
        c.d.polygon([(x * K, y * K) for x, y in pts], fill=col)
    elif kind == 'download':
        L([(cx, cy - s * 0.9), (cx, cy + s * 0.25)])
        L([(cx - s * 0.45, cy - s * 0.2), (cx, cy + s * 0.25), (cx + s * 0.45, cy - s * 0.2)])
        L([(cx - s * 0.85, cy + s * 0.35), (cx - s * 0.85, cy + s * 0.8), (cx + s * 0.85, cy + s * 0.8), (cx + s * 0.85, cy + s * 0.35)])
    elif kind == 'printer':
        c.rrect((cx - s, cy - s * 0.3, cx + s, cy + s * 0.5), s * 0.15, outline=col, w=w)
        L([(cx - s * 0.55, cy - s * 0.3), (cx - s * 0.55, cy - s * 0.9), (cx + s * 0.55, cy - s * 0.9), (cx + s * 0.55, cy - s * 0.3)])
        c.rrect((cx - s * 0.55, cy + s * 0.2, cx + s * 0.55, cy + s * 0.95), 4, fill=bg or IVORY, outline=col, w=w)
    elif kind == 'heart':
        pts = []
        for k in range(60):
            t = 2 * math.pi * k / 60
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append((cx + x * s / 17, cy - y * s / 17))
        L(pts + [pts[0]])
    elif kind == 'file':
        c.rrect((cx - s * 0.7, cy - s * 0.95, cx + s * 0.7, cy + s * 0.95), s * 0.12, outline=col, w=w)
        c.text((cx, cy + s * 0.15), 'PDF', SANS_X, s * 0.5, col, 'mm')
    elif kind == 'star':
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rr = s if k % 2 == 0 else s * 0.45
            pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
        L(pts + [pts[0]])


def arrow(c, x0, y0, x1, y1, col=GOLD, w=8, bend=-120):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    pts = []
    for k in range(41):
        t = k / 40
        pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1))
    c.line(pts, col, w)
    ang = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0])
    for da in (2.6, -2.6):
        c.line([(x1, y1), (x1 + 50 * math.cos(ang + da), y1 + 50 * math.sin(ang + da))], col, w)


def page_card(c, i, x, y, h, angle=0, border=0):
    p = page(i, h)
    if border:
        b = Image.new('RGB', (p.width + 2 * border * K, p.height + 2 * border * K), 'white')
        b.paste(p, (border * K, border * K))
        p = b
    c.paste(p, x, y, blur=26, off=(0, 22), alpha=55, angle=angle)
    return p.width / K, p.height / K


# =================================================================== 01 HERO
def img01():
    c = Canvas(CREAM)
    c.blob((-300, 900, 1500, 2700), BLUSH, 255)
    c.blob((2300, -500, 3500, 700), SAGE, 255)
    # arch behind cover
    c.rrect((230, 250, 1450, 2140), 600, fill=BLUSH_D)
    c.rrect((260, 280, 1420, 2140), 580, fill=(240, 200, 213))
    cv = page(1, 1500)
    c.paste(cv, 265, 400, blur=40, off=(10, 40), alpha=110)
    c.sticker(0, 1180, 1500, 520, angle=6)
    # copy
    x = 1640
    c.text((x, 470), 'FLOWERS COLORING BOOK', SANS_X, 40, SAGE_D, 'ls', spacing=8)
    c.text((x, 680), 'Colour & Learn', SERIF, 150, GREEN, 'ls')
    c.text((x, 900), '30 Real Flowers', SERIF_B, 168, ROSE, 'ls')
    c.text((x + 4, 1020), 'of Malaysia & around the world', ITAL, 66, INK, 'ls')
    c.line([(x, 1100), (x + 240, 1100)], GOLD, 5)
    items = ['A fun fact & real colours on every page', 'Puzzles, activities & a flower hunt', 'Flower Passport & Expert Certificate']
    for k, s in enumerate(items):
        y = 1220 + k * 110
        leaf_bullet(c, x + 22, y - 16, 22)
        c.text((x + 70, y), s, SANS, 52, INK, 'ls')
    w = chip(c, x, 1580, '50-PAGE PRINTABLE PDF', GREEN, IVORY, 40)
    chip(c, x + w + 24, 1580, 'AGES 6–8', ROSE, IVORY, 40)
    c.text((x, 1790), 'Instant download  •  US Letter & A4', SANS_M, 44, MUTED, 'ls')
    c.text((150, 118), 'LITTLE BLOOMS BY LEGACY', SANS_X, 30, SAGE_D, 'ls', spacing=7)
    return c.save('01_cover.jpg')


# =================================================================== 02 BEFORE AFTER
def img02():
    c = Canvas(CREAM)
    c.blob((1000, 750, 2000, 1750), LAV, 255)
    frame(c, 'BEFORE & AFTER', 2)
    headline(c, 330, 'Watch every page', 'come to life', size=104)
    ph = 1200
    before = page(12, ph)
    after = before.copy()
    col = Image.open(S + '/color/heli_full.png').convert('RGB')
    sc = after.height / 792
    r = (102.57, 144.29, 509.43, 502.82)
    bw, bh = round((r[2] - r[0]) * sc), round((r[3] - r[1]) * sc)
    col.thumbnail((bw, bh), Image.LANCZOS)
    after.paste(col, (round(r[0] * sc) + (bw - col.width) // 2, round(r[1] * sc) + (bh - col.height) // 2))
    pw = before.width / K
    xl, xr, y = 280, W - 280 - pw, 560
    c.paste(before, xl, y, blur=26, off=(0, 22), alpha=55)
    c.paste(after, xr, y, blur=26, off=(0, 22), alpha=55)
    arrow(c, xl + pw + 90, y + 560, xr - 90, y + 560, GOLD, 9, bend=-150)
    c.text((xl + pw / 2, y + ph + 95), 'Before', ITAL, 70, MUTED, 'ms')
    c.text((xr + pw / 2, y + ph + 95), 'After', ITAL, 70, ROSE, 'ms')
    c.text((W // 2, 1250), 'Heliconia', SERIF, 62, GREEN, 'ms')
    c.text((W // 2, 1320), 'page 12', SANS_M, 42, MUTED, 'ms')
    c.text((W // 2, H - 185), 'Colour sample shown. Children choose their own colours.', SANS_M, 46, MUTED, 'ms')
    return c.save('02_before_after.jpg')


# =================================================================== 03 WHAT'S INSIDE
def img03():
    c = Canvas(CREAM)
    frame(c, "WHAT'S INSIDE", 3)
    headline(c, 340, "What's inside", None, size=130)
    c.text((W // 2, 440), 'One 50-page book, three ways to learn', ITAL, 62, ROSE, 'ms')
    cols = [(BLUSH, ROSE, 'flower', '30', 'Real Flowers', 'Colouring pages with a fun fact,', 'real colours & name tracing'),
            (SAGE, GREEN, 'palette', '6', 'Activities', 'Petal Detective, Rainbow Garden,', 'Flower Hunt & more'),
            (LAV, (112, 86, 160), 'puzzle', '3', 'Puzzles', 'Two word searches', '& a flower crossword')]
    for k, (bg, fg, ic, num, t, l1, l2) in enumerate(cols):
        x = 210 + k * 880
        c.rrect((x, 580, x + 820, 1640), 60, fill=IVORY)
        c.rrect((x, 580, x + 820, 1640), 60, outline=bg, w=6)
        icon(c, ic, x + 410, 790, 130, fg, bg)
        c.text((x + 410, 1160), num, SERIF_B, 300, fg, 'ms')
        c.text((x + 410, 1290), t, SERIF, 92, GREEN, 'ms')
        c.line([(x + 330, 1350), (x + 490, 1350)], GOLD, 4)
        c.text((x + 410, 1450), l1, SANS_M, 50, INK, 'ms')
        c.text((x + 410, 1520), l2, SANS_M, 50, INK, 'ms')
    c.text((W // 2, 1840), 'Plus: Flower Passport  •  Expert Certificate  •  Bookmarks  •  Postcards  •  Answer key', SANS, 46, MUTED, 'ms')
    return c.save('03_whats_inside.jpg')


# =================================================================== 04 INTERIOR PREVIEW
def img04():
    c = Canvas(CREAM)
    c.blob((500, 700, 2500, 2400), SAGE, 160)
    frame(c, 'A PEEK INSIDE', 4)
    headline(c, 300, 'A peek inside', None, size=110)
    c.text((W // 2, 390), 'Every flower page has a fun fact, a real-colours guide & name tracing', SANS_M, 48, INK, 'ms')
    ph = 1340
    L = page(5, ph); R = page(17, ph)
    pw, phk = L.width, L.height
    g = 0
    spread = Image.new('RGB', (pw * 2, phk), 'white')
    spread.paste(L, (0, 0)); spread.paste(R, (pw, 0))
    # gutter shading
    sh = Image.new('L', spread.size, 0)
    sd = ImageDraw.Draw(sh)
    gw = int(120 * K)
    for i in range(gw):
        v = int(70 * (1 - i / gw) ** 2.2)
        sd.line([(pw - 1 - i, 0), (pw - 1 - i, phk)], fill=v)
        sd.line([(pw + i, 0), (pw + i, phk)], fill=v)
    for i in range(int(40 * K)):
        v = int(25 * (1 - i / (40 * K)))
        sd.line([(i, 0), (i, phk)], fill=v); sd.line([(spread.width - 1 - i, 0), (spread.width - 1 - i, phk)], fill=v)
    dark = Image.new('RGB', spread.size, (70, 55, 60))
    spread = Image.composite(dark, spread, sh)
    # page stack (book block)
    bx = (W - spread.width / K) / 2
    by = 510
    sw, shh = spread.width / K, spread.height / K
    for k in range(5, 0, -1):
        c.rrect((bx - k * 4, by + k * 5, bx + sw + k * 4, by + shh + k * 7), 8, fill=(236, 230, 222) if k % 2 else (248, 244, 238))
    c.rrect((bx - 34, by + 20, bx + sw + 34, by + shh + 46), 18, fill=(150, 186, 152))
    for k in range(5, 0, -1):
        c.rrect((bx - k * 4, by + k * 5, bx + sw + k * 4, by + shh + k * 7), 6, fill=(240, 234, 226) if k % 2 else (252, 249, 244))
    c.paste(spread, bx, by, blur=30, off=(0, 30), alpha=60)
    c.text((bx + sw / 4, by + shh + 140), 'Hibiscus  •  page 5', ITAL, 52, MUTED, 'ms')
    c.text((bx + sw * 3 / 4, by + shh + 140), 'Torch Ginger  •  page 17', ITAL, 52, MUTED, 'ms')
    return c.save('04_interior_preview.jpg')


# =================================================================== 05 PUZZLES & ACTIVITIES
def img05():
    c = Canvas(CREAM)
    frame(c, 'PUZZLES & ACTIVITIES', 5)
    headline(c, 300, 'Puzzles & activities', None, size=110)
    c.text((W // 2, 390), 'that turn colouring time into learning time', ITAL, 58, ROSE, 'ms')
    items = [(36, 'Garden Word Search', 'Easy level', BLUSH), (37, 'Flower Word Search', 'Challenge level', BLUSH),
             (38, 'Flower Crossword', 'Clues from the fun facts', BLUSH),
             (35, 'Petal Detective', 'Learn the parts of a flower', SAGE), (39, "Who's Who in the Garden?", 'Match flowers to names', SAGE),
             (40, 'Rainbow Garden', 'Match flowers to colours', SAGE)]
    cw, ch = 800, 770
    for k, (p, t, sub, bg) in enumerate(items):
        col, row = k % 3, k // 3
        x = 230 + col * (cw + 70)
        y = 470 + row * (ch + 50)
        c.rrect((x, y, x + cw, y + ch), 44, fill=IVORY)
        c.rrect((x, y, x + cw, y + 420), 44, fill=bg)
        c.d.rectangle([x * K, (y + 360) * K, (x + cw) * K, (y + 420) * K], fill=bg)
        pg = page(p, 530)
        pgw = pg.width / K
        c.paste(pg, x + (cw - pgw) / 2, y + 36, blur=14, off=(0, 10), alpha=50)
        ty = y + 36 + 530 + 90
        c.fit((x + cw / 2, ty), t, SERIF, 56, GREEN, cw - 60, 'ms')
        c.text((x + cw / 2, ty + 62), sub, SANS_M, 46, MUTED, 'ms')
    return c.save('05_puzzles_activities.jpg')


# =================================================================== helpers
def wrap(c, s, font, size, maxw):
    words, lines, cur = s.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if c.width(t, font, size) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    lines.append(cur)
    return lines


# =================================================================== 06 EDUCATIONAL BENEFITS
def img06():
    c = Canvas(CREAM)
    c.blob((-500, 1500, 700, 2700), BLUSH, 255)
    c.blob((2400, 1600, 3500, 2700), LAV, 255)
    frame(c, 'WHY PARENTS LOVE IT', 6)
    headline(c, 300, 'More than colouring', None, size=120)
    c.text((W // 2, 395), 'Gentle learning built into every page', ITAL, 64, ROSE, 'ms')
    items = [('leaf', 'Discover nature', 'Learn fun, fact-checked facts about 30 real flowers.', SAGE, GREEN),
             ('pencil', 'Early writing', 'Practise writing by tracing every flower’s name.', BLUSH, ROSE),
             ('bubble', 'Two languages', 'See each flower’s English, Malay and scientific names.', LAV, (112, 86, 160)),
             ('palette', 'Creativity', 'Use real-colour guides or invent your own colours.', BLUSH, ROSE),
             ('search', 'Curiosity outdoors', 'Find real flowers on a Flower Hunt Mission.', LAV, (112, 86, 160)),
             ('medal', 'Pride & reward', 'Collect 30 passport stamps and earn a certificate.', SAGE, GREEN)]
    cw, ch = 800, 680
    for k, (ic, t, body, bg, fg) in enumerate(items):
        col, row = k % 3, k // 3
        x = 230 + col * (cw + 70); y = 510 + row * (ch + 80)
        c.rrect((x, y, x + cw, y + ch), 50, fill=IVORY)
        icon(c, ic, x + cw / 2, y + 165, 105, fg, bg)
        c.text((x + cw / 2, y + 375), t, SERIF, 80, GREEN, 'ms')
        for j, ln in enumerate(wrap(c, body, SANS, 54, cw - 110)):
            c.text((x + cw / 2, y + 475 + j * 72), ln, SANS, 54, INK, 'ms')
    return c.save('06_educational_benefits.jpg')


# =================================================================== 07 PRODUCT DETAILS
def img07():
    c = Canvas(CREAM)
    c.blob((-250, 400, 1350, 2000), SAGE, 255)
    frame(c, 'PRODUCT DETAILS', 7)
    page_card(c, 45, 280, 640, 1100, angle=8)
    page_card(c, 5, 250, 560, 1150, angle=-5)
    cv = page(1, 1260)
    c.paste(cv, 300, 490, blur=36, off=(10, 34), alpha=100)
    x = 1420
    c.text((x, 320), 'Product details', SERIF, 116, GREEN, 'ls')
    c.line([(x, 380), (x + 240, 380)], GOLD, 5)
    rows = [('file', 'Format', 'Printable PDF (digital download)'),
            ('star', 'Pages', '50 pages, including covers'),
            ('flower', 'Flowers', '30 colouring pages with fun facts'),
            ('puzzle', 'Activities', '6 activities and 3 puzzles'),
            ('medal', 'Bonus', 'Flower Passport, certificate, bookmarks, postcards and answer key'),
            ('printer', 'Paper', 'US Letter size; print on US Letter or A4'),
            ('bubble', 'Language', 'English, with Malay and scientific names'),
            ('heart', 'Age', 'Ages 6–8'),
            ('download', 'File size', '17 MB (one PDF file)')]
    y = 480
    vx, vw, fs, lh = x + 470, W - 150 - (x + 470), 52, 66
    for ic, k_, v in rows:
        icon(c, ic, x + 52, y - 16, 52, GREEN, SAGE)
        c.text((x + 135, y), k_, SANS_X, 52, GREEN, 'ls')
        lines = wrap(c, v, SANS_M, fs, vw)
        for j, ln in enumerate(lines):
            c.text((vx, y + j * lh), ln, SANS_M, fs, INK, 'ls')
        y += 104 + (len(lines) - 1) * lh + 40
    c.text((x, H - 180), 'Digital download only; nothing is shipped. For personal and family use.', SANS_M, 40, MUTED, 'ls')
    return c.save('07_product_details.jpg')


# =================================================================== 08 FINAL
def img08():
    c = Canvas(CREAM)
    frame(c, 'READY IN MINUTES', 8)
    c.rrect((560, 1300, W - 560, 2040), 70, fill=IVORY, outline=BLUSH, w=5)
    headline(c, 320, 'Download. Print. Colour.', None, size=128)
    c.text((W // 2, 420), 'A creative learning activity you can start today', ITAL, 62, ROSE, 'ms')
    steps = [('download', 'Download', 'Once payment is confirmed, get the PDF from your Etsy Purchases.'),
             ('printer', 'Print', 'Print at Actual size (100%) on A4 or US Letter, 80–120 gsm.'),
             ('palette', 'Colour & learn', 'Use pencils, crayons or markers. For watercolours, print on card stock.')]
    for k, (ic, t, body) in enumerate(steps):
        cx = 600 + k * 900
        icon(c, ic, cx, 690, 140, GREEN, [SAGE, BLUSH, LAV][k])
        c.text((cx, 945), t, SERIF, 84, GREEN, 'ms')
        for j, ln in enumerate(wrap(c, body, SANS, 50, 720)):
            c.text((cx, 1030 + j * 66), ln, SANS, 50, INK, 'ms')
        if k < 2:
            for dx in range(0, 160, 34):
                c.ellipse((cx + 260 + dx, 685, cx + 272 + dx, 697), fill=GOLD)
    badges = [('Instant Digital Download', GREEN), ('Printable PDF', ROSE), ('Creative Learning Activity', (112, 86, 160)), ('Fun Educational Experience', GREEN)]
    gap = 40
    y = 1380
    for row in [badges[:2], badges[2:]]:
        ws = [c.width(b, SANS_X, 46) + 110 for b, _ in row]
        x = W / 2 - (sum(ws) + gap * (len(row) - 1)) / 2
        for (b, col), w in zip(row, ws):
            c.rrect((x, y, x + w, y + 124), 62, fill=IVORY, outline=col, w=5)
            c.text((x + w / 2, y + 62), b, SANS_X, 46, col, 'mm')
            x += w + gap
        y += 164
    c.sticker(0, 300, 1480, 520, angle=-8)
    c.sticker(28, 2400, 1520, 470, angle=6)
    c.text((W // 2, 1860), 'With love from Malaysia', ITAL, 68, ROSE, 'ms')
    c.text((W // 2, 1950), 'Little Blooms by Legacy', SERIF, 62, GREEN, 'ms')
    return c.save('08_digital_download.jpg')


fns = {'1': img01, '2': img02, '3': img03, '4': img04, '5': img05, '6': img06, '7': img07, '8': img08}
for a in (sys.argv[1:] or list(fns)):
    fns[a]()
    print('done', a)
