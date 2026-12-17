"""Etsy listing images for Vol. 3 (3000x2250, same order as Vol. 1 and Vol. 2).
usage: pdftoppm -r 150 -png output/..._A4.pdf build/hi/p ; python3 tools/listing_images.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parents[1] / "marketing/etsy_listing_vol3"
OUT.mkdir(parents=True, exist_ok=True)
FONT = ROOT / "fonts"
W, H = 3000, 2250
CREAM, FOREST, LEAF, GOLD, INK, MUTED = (250, 244, 226), (27, 77, 48), (214, 232, 200), (233, 170, 40), (40, 44, 38), (95, 100, 90)
HEAD, BODY, BODY_B = FONT / "Baloo2-ExtraBold.ttf", FONT / "Andika-Regular.ttf", FONT / "Andika-Bold.ttf"


def F(f, s): return ImageFont.truetype(str(f), s)
def page(n): return Image.open(ROOT / f"build/hi/p-{n:02d}.png").convert("RGB")
def colour(slug):
    p = ROOT / "art/colour_ai" / f"{slug}.png"
    return Image.open(p if p.exists() else ROOT / "art/colour" / f"{slug}.png").convert("RGB")


class C:
    def __init__(self, bg=CREAM):
        self.im = Image.new("RGB", (W, H), bg)
        self.d = ImageDraw.Draw(self.im)

    def text(self, xy, s, f, size, fill=INK, anchor="la"):
        self.d.text(xy, s, font=F(f, size), fill=fill, anchor=anchor)

    def para(self, x, y, s, f, size, fill, maxw, lh=1.35):
        words, line = s.split(), ""
        for w in words:
            t = (line + " " + w).strip()
            if F(f, size).getlength(t) > maxw and line:
                self.text((x, y), line, f, size, fill); y += size * lh; line = w
            else:
                line = t
        self.text((x, y), line, f, size, fill)
        return y + size * lh

    def paste(self, img, x, y, h=None, w=None, border=0, shadow=True, angle=0):
        if h: img = img.resize((round(img.width * h / img.height), h), Image.LANCZOS)
        if w: img = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        if border:
            b = Image.new("RGB", (img.width + 2 * border, img.height + 2 * border), (255, 255, 255))
            b.paste(img, (border, border)); img = b
        mask = Image.new("L", img.size, 255)
        if angle:
            img = img.rotate(angle, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0))
            mask = mask.rotate(angle, expand=True)
        if shadow:
            sh = Image.new("L", self.im.size, 0)
            sh.paste(mask, (x + 14, y + 22))
            sh = sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: v * 0.35)
            self.im.paste((60, 50, 30), (0, 0), sh)
        self.im.paste(img, (x, y), mask)
        return img.size

    def cut(self, img, x, y, h):
        """Coloured animal on white -> pasted without its white background."""
        img = img.resize((round(img.width * h / img.height), h), Image.LANCZOS)
        g = img.convert("L").point(lambda v: 0 if v > 242 else 255).filter(ImageFilter.MaxFilter(3))
        self.im.paste(img, (x, y), g)
        return img.size

    def badge(self, img, cx, cy, r, ring=None):
        """Coloured animal inside a white circle: its white paper blends in, so no cut-out halo."""
        ring = ring or GOLD
        self.d.ellipse((cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), fill=ring)
        self.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255))
        box = int(r * 1.62)
        img = img.copy(); img.thumbnail((box, box), Image.LANCZOS)
        x0, y0 = cx - img.width // 2, cy - img.height // 2
        m = Image.new("L", img.size, 0)
        ImageDraw.Draw(m).ellipse((cx - r - x0, cy - r - y0, cx + r - x0, cy + r - y0), fill=255)
        self.im.paste(img, (x0, y0), m)

    def chip(self, x, y, s, fill=FOREST, fg=(255, 255, 255), size=52):
        w = F(HEAD, size).getlength(s) + 90
        self.d.rounded_rectangle((x, y, x + w, y + size * 2), size, fill=fill)
        self.text((x + w / 2, y + size + 4), s, HEAD, size, fg, "mm")
        return w

    def save(self, name):
        self.im.save(OUT / name, quality=92)
        print(name)


def frame(c, eyebrow, title, n):
    c.d.rectangle((0, 0, W, 34), fill=FOREST); c.d.rectangle((0, H - 34, W, H), fill=FOREST)
    c.text((150, 150), title, HEAD, 120, FOREST)
    c.text((W - 150, 118), eyebrow, HEAD, 46, GOLD, "rs")
    c.text((W - 150, H - 90), f"Little Blooms by Legacy · Rainforest Animals of Malaysia · Vol. 3   {n}/8", BODY_B, 38, MUTED, "rs")


def img01():
    c = C(FOREST)
    front = Image.open(ROOT / "art/cover_ai/front.png").convert("RGB")
    c.paste(front, 1660, 120, h=2010, border=0, angle=-3)
    c.text((140, 260), "RAINFOREST", HEAD, 190, (255, 255, 255))
    c.text((140, 460), "ANIMALS", HEAD, 190, (255, 255, 255))
    c.text((140, 660), "COLORING BOOK", HEAD, 120, GOLD)
    y = c.para(145, 860, "30 real animals from Malaysia's rainforests, with true facts, maps and puzzles.", BODY, 62, (235, 240, 230), 1400)
    x = 145
    for s in ("Ages 4–8", "50 pages", "A4 + US Letter"):
        x += c.chip(x, y + 60, s, GOLD, FOREST) + 30
    for k, (s, name) in enumerate((("malayan_tiger", "Malayan Tiger"), ("bornean_orangutan", "Orangutan"),
                                    ("rhinoceros_hornbill", "Hornbill"))):
        cx = 360 + k * 480
        c.badge(colour(s), cx, 1640, 200)
        c.text((cx, 1900), name, HEAD, 54, (255, 255, 255), "ma")
    c.save("01_cover.jpg")


def img02():
    c = C(); frame(c, "COLOUR & LEARN", "Colour it. Then meet the real one.", 2)
    c.paste(page(5), 170, 360, h=1720, border=6)
    c.cut(colour("malayan_tiger"), 1500, 520, 700)
    c.text((1520, 1330), "Real Colours on every page", HEAD, 80, FOREST)
    c.para(1520, 1460, "Each big line drawing comes with a small coloured picture of the real animal, so children "
           "can choose true colours or their own.", BODY, 56, INK, 1320)
    c.save("02_colour_and_learn.jpg")


def img03():
    c = C(); frame(c, "WHAT'S INSIDE", "30 real Malaysian animals", 3)
    for k, n in enumerate((7, 8, 9, 16, 17, 20, 25, 33)):
        c.paste(page(n), 170 + (k % 4) * 680, 380 + (k // 4) * 900, h=820, border=4)
    c.save("03_whats_inside.jpg")


def img04():
    c = C(); frame(c, "INSIDE EVERY ANIMAL PAGE", "Learn as they colour", 4)
    c.paste(page(6), 170, 360, h=1740, border=6)
    pts = [("English, Malay & scientific names", "Malayan Tapir · Tapir · Tapirus indicus"),
           ("Where I Live map", "Peninsular Malaysia, Borneo or both"),
           ("3 Wild Facts", "True facts, each with a source code"),
           ("Real Colours", "A coloured picture of the real animal"),
           ("Kind Explorer Tip", "How to care for wildlife"),
           ("Trace the name", "Early writing practice")]
    for k, (t, s) in enumerate(pts):
        y = 400 + k * 285
        c.d.ellipse((1490, y, 1580, y + 90), fill=GOLD)
        c.text((1535, y + 47), str(k + 1), HEAD, 56, FOREST, "mm")
        c.text((1620, y - 4), t, HEAD, 64, FOREST)
        c.text((1620, y + 92), s, BODY, 50, INK)
    c.save("04_interior_preview.jpg")


def img05():
    c = C(); frame(c, "ACTIVITIES & PUZZLES", "Tapi's Ranger Trail: 11 activity stops", 5)
    for k, (n, t) in enumerate(((36, "Count at the Fig Tree"), (38, "Who eats what?"), (42, "Find everyone a home"), (43, "Name hunt"))):
        x = 170 + k * 680
        c.paste(page(n), x, 380, h=820, border=4)
        c.text((x + 290, 1260), t, HEAD, 46, FOREST, "ma")
    for k, (n, t) in enumerate(((37, "Maze"), (40, "Dot-to-dot"), (46, "Ranger Passport"), (47, "Certificate"))):
        x = 170 + k * 680
        c.paste(page(n), x + 80, 1340, h=580, border=4)
        c.text((x + 80 + 580 * 0.707 / 2, 1950), t, HEAD, 44, FOREST, "ma")
    c.save("05_puzzles_activities.jpg")


def img06():
    c = C(); frame(c, "WHAT CHILDREN LEARN", "More than a coloring book", 6)
    items = [("Real wildlife knowledge", "30 animals that live in Malaysia, from tigers to tiny tarsiers."),
             ("Where animals live", "Maps for Peninsular Malaysia, Sabah and Sarawak."),
             ("Food chains & habitats", "Who eats what, and which forest layer each animal calls home."),
             ("Early reading & writing", "Name tracing, word search and Malay animal names."),
             ("Care for nature", "A Kind Explorer Tip on every page."),
             ("Calm, screen-free focus", "Colouring, mazes and dot-to-dot for fine motor skills.")]
    for k, (t, s) in enumerate(items):
        x, y = 170 + (k % 2) * 1000, 420 + (k // 2) * 520
        c.d.rounded_rectangle((x, y, x + 930, y + 440), 40, fill=(255, 255, 255))
        c.text((x + 50, y + 50), t, HEAD, 64, FOREST)
        c.para(x + 50, y + 180, s, BODY, 50, INK, 830)
    for k, s in enumerate(("sunda_slow_loris", "wallaces_flying_frog", "western_tarsier")):
        c.cut(colour(s), 2230, 420 + k * 560, 480)
    c.save("06_educational_benefits.jpg")


def img07():
    c = C(); frame(c, "PRODUCT DETAILS", "What you get", 7)
    rows = [("Files", "2 PDFs: A4 and US Letter"), ("Pages", "50 pages each, covers included"),
            ("Animal pages", "30, one animal per page"), ("Activity pages", "11 + passport + certificate"),
            ("Answers", "Ranger's Notebook answer key"), ("Sources", "Glossary + every fact's source listed"),
            ("Ages", "4–8 (younger ones with a grown-up)"), ("Licence", "Your family or one classroom")]
    for k, (a, b) in enumerate(rows):
        y = 400 + k * 200
        c.d.line((170, y + 170, 1750, y + 170), fill=(220, 210, 180), width=4)
        c.text((170, y + 50), a, HEAD, 64, FOREST)
        c.text((820, y + 62), b, BODY, 56, INK)
    for k, (n, t) in enumerate(((1, "Front cover"), (50, "Back cover"))):
        x = 1820 + k * 545
        c.paste(page(n), x, 560, h=740, border=4)
        c.text((x + 740 * 0.707 / 2, 1350), t, HEAD, 50, FOREST, "ma")
    c.save("07_product_details.jpg")


def img08():
    c = C(FOREST)
    c.text((W / 2, 300), "INSTANT DOWNLOAD", HEAD, 150, GOLD, "mm")
    c.text((W / 2, 470), "Ready to print in minutes", HEAD, 90, (255, 255, 255), "mm")
    steps = [("1", "Buy", "Etsy sends the files to your account."), ("2", "Download", "Get the A4 and US Letter PDFs."),
             ("3", "Print", "At 100% / Actual size, at home or a print shop."), ("4", "Explore!", "Print favourite pages again for siblings.")]
    for k, (n, t, s) in enumerate(steps):
        x = 170 + k * 680
        c.d.rounded_rectangle((x, 660, x + 620, 1300), 50, fill=CREAM)
        c.d.ellipse((x + 230, 720, x + 390, 880), fill=GOLD)
        c.text((x + 310, 802), n, HEAD, 100, FOREST, "mm")
        c.text((x + 310, 970), t, HEAD, 80, FOREST, "mm")
        c.para(x + 60, 1060, s, BODY, 50, INK, 500)
    for k, s in enumerate(("malayan_tapir", "sun_bear", "sunda_pangolin", "rhinoceros_hornbill")):
        c.badge(colour(s), 480 + k * 680, 1540, 150)
    c.text((W / 2, 1830), "Digital product: nothing will be shipped.", BODY_B, 60, (235, 240, 230), "mm")
    c.text((W / 2, 2050), "Little Blooms by Legacy  ·  Colour · Learn · Explore", HEAD, 64, GOLD, "mm")
    c.save("08_digital_download.jpg")


for f in (img01, img02, img03, img04, img05, img06, img07, img08):
    f()
