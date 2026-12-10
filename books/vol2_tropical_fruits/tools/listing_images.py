"""Etsy listing images for Vol. 2 (3000x2250, same set and order as Vol. 1).
usage: python3 tools/listing_images.py [1..8]   (needs build/hi/p*.png from the hi-res render)"""
import sys, math
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, str(Path(__file__).parent.parent / "data"))
from fruits import FRUITS

ROOT = Path(__file__).parent.parent
OUT = ROOT.parent.parent / "marketing/etsy_listing_vol2"
OUT.mkdir(exist_ok=True)
FONT = ROOT / "fonts"
W, H, K = 3000, 2250, 2

IVORY, SAGE, FOREST = (247, 242, 229), (220, 232, 210), (49, 91, 60)
MANGO, PEACH, SAND = (232, 189, 84), (233, 161, 126), (231, 224, 206)
PAPER, INK, MUTED, DEEP = (255, 252, 245), (52, 52, 46), (110, 108, 98), (196, 72, 8)

HEAD, HEAD_X = FONT / "Baloo2-Bold.ttf", FONT / "Baloo2-ExtraBold.ttf"
BODY, BODY_B, BODY_I = FONT / "Andika-Regular.ttf", FONT / "Andika-Bold.ttf", FONT / "Andika-Italic.ttf"


def F(f, s):
    return ImageFont.truetype(str(f), int(s * K))


def slug(name):
    return name.lower().replace(" ", "_")


_cut = {}


def fruit(name):
    """Coloured fruit picture with the white background made transparent (inner whites kept)."""
    if name not in _cut:
        im = Image.open(ROOT / "art/colour" / f"{slug(name)}.png").convert("RGB")
        a = np.asarray(im).astype(int)
        white = (a.min(axis=2) > 236)
        lab, _ = ndi.label(white)
        edge = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
        bg = np.isin(lab, list(edge))
        alpha = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
        out = im.convert("RGBA"); out.putalpha(alpha)
        _cut[name] = out.crop(out.getbbox())
    return _cut[name]


def page(i):
    return Image.open(ROOT / "build/hi" / f"p{i}.png").convert("RGB") if i not in (1, 50) else \
        Image.open(ROOT / "art" / ("cover.png" if i == 1 else "back_cover.png")).convert("RGB")


class C:
    def __init__(self, bg=IVORY):
        self.im = Image.new("RGB", (W * K, H * K), bg)
        self.d = ImageDraw.Draw(self.im)

    def text(self, xy, s, font, size, fill, anchor="la"):
        self.d.text((xy[0] * K, xy[1] * K), s, font=F(font, size), fill=fill, anchor=anchor)

    def width(self, s, font, size):
        return F(font, size).getlength(s) / K

    def wrap(self, s, font, size, maxw):
        out, cur = [], ""
        for w in s.split():
            t = (cur + " " + w).strip()
            if self.width(t, font, size) > maxw and cur:
                out.append(cur); cur = w
            else:
                cur = t
        return out + [cur]

    def para(self, x, y, s, font, size, fill, maxw, lh=1.35, anchor="la"):
        for j, ln in enumerate(self.wrap(s, font, size, maxw)):
            self.text((x, y + j * size * lh), ln, font, size, fill, anchor)
        return y + (j + 1) * size * lh

    def rrect(self, box, r, fill=None, outline=None, w=0):
        self.d.rounded_rectangle([v * K for v in box], radius=r * K, fill=fill, outline=outline, width=int(w * K))

    def ellipse(self, box, fill=None, outline=None, w=0):
        self.d.ellipse([v * K for v in box], fill=fill, outline=outline, width=int(w * K))

    def line(self, pts, fill, w):
        self.d.line([(x * K, y * K) for x, y in pts], fill=fill, width=int(w * K), joint="curve")

    def blob(self, box, fill):
        self.d.ellipse([v * K for v in box], fill=fill)

    def paste(self, img, x, y, h=None, w=None, angle=0, shadow=True, blur=28, off=(0, 22), alpha=80, border=0):
        img = img.convert("RGBA")
        if h or w:
            s = (h * K / img.height) if h else (w * K / img.width)
            img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
        if border:
            b = int(border * K)
            fr = Image.new("RGBA", (img.width + 2 * b, img.height + 2 * b), (255, 255, 255, 255))
            fr.paste(img, (b, b), img); img = fr
        if angle:
            img = img.rotate(angle, expand=True, resample=Image.BICUBIC)
        X, Y = int(x * K), int(y * K)
        if shadow:
            pad = blur * K * 3
            sh = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
            sh.paste((40, 50, 35, 255), (pad, pad), img.split()[3].point(lambda v: alpha * v // 255))
            sh = sh.filter(ImageFilter.GaussianBlur(blur * K))
            self.im.paste(sh, (X - pad + off[0] * K, Y - pad + off[1] * K), sh)
        self.im.paste(img, (X, Y), img)
        return img.width / K, img.height / K

    def sticker(self, name, cx, cy, h, angle=0):
        f = fruit(name)
        s = h / f.height * K
        f = f.resize((round(f.width * s), round(f.height * s)), Image.LANCZOS)
        if angle:
            f = f.rotate(angle, expand=True, resample=Image.BICUBIC)
        self.paste(f, cx - f.width / K / 2, cy - f.height / K / 2, blur=10, off=(0, 10), alpha=55)

    def chip(self, x, y, s, fill, fg, size=44, h=100, outline=None):
        w = self.width(s, HEAD, size) + 90
        self.rrect((x, y, x + w, y + h), h / 2, fill=fill, outline=outline, w=5 if outline else 0)
        self.text((x + w / 2, y + h / 2 + 4), s, HEAD, size, fg, "mm")
        return w

    def save(self, name):
        out = self.im.resize((W, H), Image.LANCZOS)
        out.save(OUT / name, quality=92, subsampling=0)
        return out


def frame(c, eyebrow, n):
    c.text((150, 118), "LITTLE BLOOMS BY LEGACY", HEAD_X, 34, FOREST, "ls")
    c.text((W - 150, 118), eyebrow, HEAD_X, 34, PEACH, "rs")
    c.line([(150, 148), (W - 150, 148)], SAND, 4)
    c.line([(150, H - 120), (W - 150, H - 120)], SAND, 4)
    c.text((150, H - 70), "Tropical Fruits of Malaysia  •  Vol. 2", BODY, 34, MUTED, "ls")
    c.text((W - 150, H - 70), f"{n:02d} / 08", BODY, 34, MUTED, "rs")


def title(c, y, main, sub=None, size=124, x=W // 2, anchor="ms"):
    c.text((x, y), main, HEAD_X, size, FOREST, anchor)
    if sub:
        c.text((x, y + size * 0.78), sub, BODY_I, size * 0.5, DEEP, anchor)


# ------------------------------------------------------------------ 01 HERO
def img01():
    c = C()
    c.blob((-300, 250, 1700, 2350), SAGE)
    c.blob((2350, -300, 3400, 700), (240, 226, 196))
    c.paste(page(6), 560, 420, h=1500, angle=9, border=0)
    c.paste(page(5), 330, 380, h=1520, angle=-6)
    c.paste(page(1), 180, 300, h=1700, blur=40, off=(12, 36), alpha=110)
    x = 1640
    c.text((x, 470), "Printable colouring & learning book", BODY_B, 52, DEEP, "ls")
    c.text((x, 640), "Tropical Fruits", HEAD_X, 168, FOREST, "ls")
    c.text((x, 800), "of Malaysia", HEAD_X, 168, FOREST, "ls")
    c.line([(x, 860), (x + 320, 860)], MANGO, 10)
    c.para(x, 960, "30 real fruits to colour, with fun facts, Malay and scientific names, and tracing practice.",
           BODY, 54, INK, 1200)
    y = 1250
    for row in (["50 pages", "Ages 4–8"], ["Instant PDF", "US Letter & A4"]):
        xx = x
        for s in row:
            xx += c.chip(xx, y, s, PAPER, FOREST, outline=FOREST) + 30
        y += 130
    for name, cx, cy, h, a in [("Durian", 1900, 1840, 330, -8), ("Rambutan", 2270, 1880, 250, 6),
                               ("Mangosteen", 2600, 1850, 250, -4), ("Dragon Fruit", 2780, 1600, 230, 10)]:
        c.sticker(name, cx, cy, h, a)
    return c.save("01_cover.jpg")


# ------------------------------------------------------------------ 02 COLOUR IT, LEARN IT
def img02():
    c = C()
    frame(c, "COLOUR & LEARN", 2)
    title(c, 330, "Colour it. Learn it.", "Every fruit page shows the real colours to aim for")
    c.paste(page(5), 280, 500, h=1420, angle=-3)
    c.rrect((1500, 600, 2780, 1900), 70, fill=PAPER)
    f = fruit("Durian")
    fw = 900; fh = f.height * fw / f.width
    c.paste(f, 2140 - fw / 2, 660, w=fw, shadow=False)
    c.text((2140, 660 + fh + 110), "Real Colours: durian", HEAD, 60, FOREST, "ms")
    c.text((2140, 660 + fh + 185), "spiky green-gold rind, creamy yellow flesh", BODY, 44, MUTED, "ms")
    # arrow
    c.line([(1290, 1080), (1380, 1060), (1470, 1080)], MANGO, 14)
    c.line([(1440, 1040), (1480, 1082), (1432, 1118)], MANGO, 14)
    c.text((W // 2, 2075), "Line art to colour on the left; a coloured guide in each page's Real Colours box.", BODY, 44, INK, "ms")
    return c.save("02_colour_and_learn.jpg")


# ------------------------------------------------------------------ 03 WHAT'S INSIDE: ALL 30 FRUITS
def img03():
    c = C()
    frame(c, "WHAT'S INSIDE", 3)
    title(c, 300, "30 fruits of Malaysia", "From durian and rambutan to dabai, tarap and bambangan", size=118)
    cols, rows, cw, ch = 10, 3, 262, 520
    x0, y0 = (W - cols * cw) / 2, 470
    for k, f in enumerate(FRUITS):
        col, row = k % cols, k // cols
        cx, top = x0 + col * cw + cw / 2, y0 + row * ch
        c.rrect((cx - 118, top, cx + 118, top + ch - 40), 36, fill=PAPER)
        im = fruit(f["en"])
        s = min(200 / im.width, 300 / im.height)
        c.paste(im, cx - im.width * s / 2, top + 30 + (300 - im.height * s) / 2, w=im.width * s, shadow=False)
        c.text((cx, top + 390), f["en"], HEAD, 40 if len(f["en"]) < 12 else 34, FOREST, "ms")
        ms = f["ms"].split(" / ")[0]
        c.text((cx, top + 440), ms, BODY_I, 32, MUTED, "ms")
    return c.save("03_whats_inside.jpg")


# ------------------------------------------------------------------ 04 INSIDE A FRUIT PAGE
def img04():
    c = C()
    frame(c, "INSIDE EVERY FRUIT PAGE", 4)
    c.blob((-200, 600, 1300, 2300), SAGE)
    c.paste(page(9), 200, 300, h=1650, blur=36, alpha=100)
    x = 1600
    c.text((x, 380), "One fruit, one page", HEAD_X, 112, FOREST, "ls")
    c.line([(x, 430), (x + 280, 430)], MANGO, 10)
    items = [("Big colouring picture", "Whole fruit and cut fruit, with leaves, drawn with clean black lines."),
             ("Names in three ways", "English, Malay and the scientific name."),
             ("Native or Traveller badge", "Did it grow here first, or travel from another land?"),
             ("Did You Know?", "Short facts in simple English, with sources listed at the back."),
             ("Real Colours", "Colour dots and a coloured picture of the fruit."),
             ("Trace the name", "Handwriting practice on every fruit page.")]
    y = 560
    for k, (t, b) in enumerate(items):
        c.ellipse((x, y - 46, x + 76, y + 30), fill=[MANGO, PEACH, SAGE][k % 3])
        c.text((x + 38, y - 4), str(k + 1), HEAD_X, 48, FOREST, "mm")
        c.text((x + 120, y + 10), t, HEAD, 60, FOREST, "ls")
        y = c.para(x + 120, y + 80, b, BODY, 44, INK, W - 150 - x - 120, anchor="ls") + 50
    return c.save("04_interior_preview.jpg")


# ------------------------------------------------------------------ 05 ACTIVITIES
def img05():
    c = C()
    frame(c, "ACTIVITIES & PUZZLES", 5)
    title(c, 300, "Puzzles, games & a passport", "Activity pages that use what children learned", size=112)
    picks = [(35, "Match the fruits"), (37, "Count the fruits"), (38, "Hidden fruits"), (39, "Word search"),
             (43, "Fruit passport"), (44, "Explorer mission"), (46, "Fruit quiz"), (45, "Certificate")]
    pw, gap = 590, 70
    x0 = (W - 4 * pw - 3 * gap) / 2
    for k, (p, lab) in enumerate(picks):
        col, row = k % 4, k // 4
        x, y = x0 + col * (pw + gap), 470 + row * 870
        ph = pw * 1056 / 816
        c.paste(page(p), x, y, w=pw, h=None, angle=0, blur=18, alpha=70)
        cy = y + min(ph, 700) + 60
        c.rrect((x + 40, y + 640, x + pw - 40, y + 730), 45, fill=FOREST)
        c.text((x + pw / 2, y + 690), lab, HEAD, 46, PAPER, "mm")
    return c.save("05_puzzles_activities.jpg")


# ------------------------------------------------------------------ 06 WHAT CHILDREN LEARN
def img06():
    c = C()
    frame(c, "WHAT CHILDREN LEARN", 6)
    title(c, 300, "Learning while they colour", size=118)
    items = [("Banana", "Fruit science", "How fruits grow, what is inside them, and how seeds travel."),
             ("Dabai", "Malaysian heritage", "Heritage facts about local fruits such as dabai, tarap and bambangan."),
             ("Pineapple", "Writing practice", "Tracing the name of every fruit builds handwriting confidence."),
             ("Starfruit", "New words", "A simple glossary explains words like seed, pulp and rind."),
             ("Coconut", "World map thinking", "Native or Traveller badges show where each fruit first came from."),
             ("Mangosteen", "Pride and reward", "Fill the 30-stamp passport and earn a certificate.")]
    cw, ch = 820, 700
    x0 = (W - 3 * cw - 2 * 70) / 2
    for k, (fn, t, b) in enumerate(items):
        col, row = k % 3, k // 3
        x, y = x0 + col * (cw + 70), 450 + row * (ch + 70)
        c.rrect((x, y, x + cw, y + ch), 50, fill=PAPER, outline=SAND, w=4)
        c.ellipse((x + cw / 2 - 150, y + 50, x + cw / 2 + 150, y + 350), fill=[SAGE, (246, 226, 214), (246, 234, 200)][k % 3])
        c.sticker(fn, x + cw / 2, y + 200, 230)
        c.text((x + cw / 2, y + 450), t, HEAD_X, 68, FOREST, "ms")
        lines = c.wrap(b, BODY, 44, cw - 120)
        for j, ln in enumerate(lines):
            c.text((x + cw / 2, y + 530 + j * 60), ln, BODY, 44, INK, "ms")
    return c.save("06_educational_benefits.jpg")


# ------------------------------------------------------------------ 07 PRODUCT DETAILS
def img07():
    c = C()
    c.blob((-250, 400, 1350, 2000), SAGE)
    frame(c, "PRODUCT DETAILS", 7)
    c.paste(page(50), 300, 600, h=1250, angle=7)
    c.paste(page(1), 240, 470, h=1320, blur=36, alpha=100)
    x = 1420
    c.text((x, 330), "Product details", HEAD_X, 116, FOREST, "ls")
    c.line([(x, 380), (x + 260, 380)], MANGO, 10)
    rows = [("Format", "Printable PDF (digital download)"),
            ("Pages", "50 pages, including covers"),
            ("Fruits", "30 colouring pages with facts and tracing"),
            ("Activities", "Matching, counting, hidden fruits, word search, quiz and answer key"),
            ("Bonus", "30-stamp Fruit Passport, Explorer Mission and certificate"),
            ("Paper", "US Letter and A4 files"),
            ("Language", "English, with Malay and scientific names"),
            ("Age", "Ages 4–8; younger children may need help reading the facts")]
    y, vx = 500, x + 400
    for k_, v in rows:
        c.ellipse((x, y - 34, x + 30, y - 4), fill=MANGO)
        c.text((x + 60, y), k_, HEAD, 54, FOREST, "ls")
        lines = c.wrap(v, BODY, 48, W - 150 - vx)
        for j, ln in enumerate(lines):
            c.text((vx, y + j * 64), ln, BODY, 48, INK, "ls")
        y += 110 + (len(lines) - 1) * 64 + 20
    c.text((x, H - 180), "Digital download only; nothing is shipped. For personal use or one classroom.", BODY, 40, MUTED, "ls")
    return c.save("07_product_details.jpg")


# ------------------------------------------------------------------ 08 DOWNLOAD PRINT COLOUR
def img08():
    c = C()
    frame(c, "READY IN MINUTES", 8)
    title(c, 330, "Download. Print. Colour.", "A fruit adventure you can start today", size=128)
    steps = [("Download", "After payment, get the PDF from your Etsy Purchases page."),
             ("Print", "Print at Actual size (100%) on US Letter or A4 paper."),
             ("Colour & learn", "Use pencils, crayons or markers. Print again any time for your family.")]
    for k, (t, b) in enumerate(steps):
        cx = 600 + k * 900
        c.ellipse((cx - 150, 560, cx + 150, 860), fill=[SAGE, (246, 226, 214), (246, 234, 200)][k])
        c.text((cx, 718), str(k + 1), HEAD_X, 170, FOREST, "mm")
        c.text((cx, 990), t, HEAD_X, 80, FOREST, "ms")
        for j, ln in enumerate(c.wrap(b, BODY, 48, 720)):
            c.text((cx, 1075 + j * 64), ln, BODY, 48, INK, "ms")
        if k < 2:
            for dx in range(0, 170, 36):
                c.ellipse((cx + 260 + dx, 704, cx + 274 + dx, 718), fill=MANGO)
    c.rrect((560, 1380, W - 560, 2030), 70, fill=PAPER, outline=SAND, w=5)
    y = 1450
    for row in (["Instant download", "Printable PDF"], ["US Letter & A4", "Print again and again"]):
        ws = [c.width(s, HEAD, 46) + 90 for s in row]
        xx = W / 2 - (sum(ws) + 40) / 2
        for s in row:
            xx += c.chip(xx, y, s, IVORY, FOREST, size=46, h=110, outline=FOREST) + 40
        y += 145
    c.sticker("Pineapple", 380, 1660, 520, -8)
    c.sticker("Watermelon", 2640, 1720, 360, 6)
    c.text((W // 2, 1840), "With love from Malaysia", BODY_I, 64, DEEP, "ms")
    c.text((W // 2, 1935), "Little Blooms by Legacy", HEAD_X, 66, FOREST, "ms")
    return c.save("08_digital_download.jpg")


fns = {str(i): f for i, f in enumerate([img01, img02, img03, img04, img05, img06, img07, img08], 1)}
for a in (sys.argv[1:] or list(fns)):
    fns[a](); print("done", a)
