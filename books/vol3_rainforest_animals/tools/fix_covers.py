"""Fix the AI-made front/back covers (art/cover_ai/*_original.png) -> art/cover_ai/front.png, back.png.
Removes the fake barcode, wrong claims and gibberish thumbnails; recolours the hornbill wings black."""
import sys, colorsys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
F = ROOT / "fonts"
def font(name, size): return ImageFont.truetype(str(F / name), size)
BOLD, XB, REG = "Baloo2-Bold.ttf", "Baloo2-ExtraBold.ttf", "Andika-Bold.ttf"
GREEN, DGREEN, CREAM, PANEL = (10, 66, 28), (30, 70, 35), (253, 246, 228), (243, 210, 137)
pages = Path(sys.argv[1])          # folder with act-38.png ... act-43.png (pdftoppm output)

def centred(d, box, lines, fill):
    x0, y0, x1, y1 = box
    hs = [f.getbbox(t)[3] - f.getbbox(t)[1] + gap for t, f, gap in lines]
    y = y0 + (y1 - y0 - sum(hs)) / 2
    for (t, f, gap), h in zip(lines, hs):
        w = d.textlength(t, font=f)
        d.text(((x0 + x1 - w) / 2, y - f.getbbox(t)[1]), t, font=f, fill=fill)
        y += h

def wings_black(im, box, keep=None, soft=False):
    """Yellow feathers -> black, keeping shading; `keep` box (beak and casque) is left alone."""
    a = np.asarray(im).astype(float) / 255
    x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1]
    r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]
    mx, mn = sub.max(2), sub.min(2)
    sat = (mx - mn) / np.maximum(mx, 1e-6)
    yellow = (r > 0.55) & (g > 0.4) & (b < 0.4) & (sat > 0.68) & (g / np.maximum(r, 1e-6) > 0.55)
    if soft:                                    # pale cream-yellow feather edges too, only touching the black bird
        from scipy import ndimage as ndi
        lum0 = 0.3 * r + 0.59 * g + 0.11 * b
        body = ndi.binary_opening(lum0 < 0.2, iterations=2)
        cand = (r > 0.55) & (r >= g * 0.95) & (g > 0.45) & (b < 0.85) & (sat > 0.15)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        cand &= (xx - 928) ** 2 + (yy - 147) ** 2 > 84 ** 2      # not the VOL. 3 badge
        cand &= ~((xx < 948) & (yy < 300))                       # sunlit leaves left of the wing
        near = ndi.binary_dilation(body, iterations=40)
        yellow = ndi.binary_propagation(body, mask=(body | cand) & near) & cand
        yellow |= ndi.binary_dilation(yellow, iterations=1) & cand     # close the orange fringe
    lab, n = __import__("scipy.ndimage", fromlist=["x"]).label(yellow)
    if n:                                       # only big feather patches, not specks in the scenery
        sz = np.bincount(lab.ravel())
        yellow = np.isin(lab, [i for i in range(1, n + 1) if sz[i] > 40])
    if keep:
        kx0, ky0, kx1, ky1 = keep
        yellow[ky0 - y0:ky1 - y0, kx0 - x0:kx1 - x0] = False
    lum = (0.3 * r + 0.59 * g + 0.11 * b)
    dark = 0.08 + 0.22 * (lum - lum[yellow].min() if yellow.any() else 0)
    for c in range(3):
        sub[..., c] = np.where(yellow, dark, sub[..., c])
    a[y0:y1, x0:x1] = sub
    return Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))

def patch(im, box):
    """Fill a box with the median colour of the ring just outside it (blends with the panel)."""
    a = np.asarray(im)
    x0, y0, x1, y1 = box
    ring = np.concatenate([a[y0 - 3:y0, x0:x1].reshape(-1, 3), a[y1:y1 + 3, x0:x1].reshape(-1, 3),
                           a[y0:y1, x0 - 3:x0].reshape(-1, 3), a[y0:y1, x1:x1 + 3].reshape(-1, 3)])
    ImageDraw.Draw(im).rectangle(box, fill=tuple(int(v) for v in np.median(ring, 0)))

def page_card(n, w, h):
    p = Image.open(next(pages.glob(f"act-{n}.png"))).convert("RGB")
    p = p.crop((0, 0, p.width, int(p.width * h / w)))      # top part of the page, same aspect as the card
    p = p.resize((w - 8, h - 8), Image.LANCZOS)
    card = Image.new("RGB", (w, h), (255, 255, 255))
    card.paste(p, (4, 4))
    ImageDraw.Draw(card).rectangle((0, 0, w - 1, h - 1), outline=(120, 95, 55), width=2)
    return card

# ---------- back ----------
im = Image.open(ROOT / "art/cover_ai/back_original.png").convert("RGB")
im = wings_black(im, (830, 80, 915, 340), keep=(815, 205, 870, 240))
d = ImageDraw.Draw(im)

# fake barcode -> plain product info
d.rounded_rectangle((772, 1245, 1022, 1386), 10, fill=(255, 255, 255))
centred(d, (772, 1245, 1022, 1386), [("INSTANT DOWNLOAD", font(XB, 24), 12), ("50 pages", font(BOLD, 21), 10),
                                     ("A4 + US Letter PDF", font(BOLD, 21), 2)], GREEN)

# benefit 4: was "healthy eating" (copied from the fruit book)
patch(im, (418, 1298, 722, 1342))
d.text((422, 1300), "Encourages love and care for", font=font(REG, 15), fill=(255, 255, 255))
d.text((422, 1320), "Malaysian wildlife", font=font(REG, 15), fill=(255, 255, 255))

# badge: was "native & traveller animals" (not in the book)
d.ellipse((834, 470, 1042, 682), fill=(10, 67, 30))
d.rectangle((852, 640, 1024, 676), fill=(10, 67, 30))
centred(d, (850, 485, 1026, 667), [("WHERE DO", font(XB, 26), 4), ("I LIVE?", font(XB, 26), 10),
                                   ("Peninsular Malaysia,", font(REG, 15), 6), ("Borneo or both?", font(REG, 15), 6),
                                   ("Find out for", font(REG, 15), 6), ("every animal!", font(REG, 15), 0)], (255, 255, 255))

# fun facts subtitle: the book calls them Wild Facts
patch(im, (258, 818, 452, 868))
centred(d, (258, 818, 452, 868), [("3 Wild Facts", font(REG, 15), 7), ("about every animal.", font(REG, 15), 0)], (40, 40, 40))

patch(im, (244, 1008, 264, 1042))
# activity thumbnails: real pages instead of AI gibberish
for (x0, y0, x1, y1), n, title, sub in [
        ((70, 935, 250, 1150), 42, "FIND A HOME", "Who lives where?"),
        ((270, 935, 440, 1150), 43, "NAME HUNT", "Word search with pictures"),
        ((640, 935, 780, 1150), 38, "LUNCHTIME MATCH", "Who eats what?")]:
    patch(im, (x0, y0, x1, y1))
    cw, ch = 108, 140
    im.paste(page_card(n, cw, ch), ((x0 + x1 - cw) // 2, y0 + 4))
    d = ImageDraw.Draw(im)
    centred(d, (x0, 1088, x1, 1150), [(title, font(XB, 17), 8), (sub, font(REG, 14), 0)], (40, 40, 40))
im.save(ROOT / "art/cover_ai/back.png")

# ---------- front ----------
fr = Image.open(ROOT / "art/cover_ai/front_original.png").convert("RGB")
fr = wings_black(fr, (880, 185, 1054, 452), keep=(780, 300, 905, 400), soft=True)
fr.save(ROOT / "art/cover_ai/front.png")
print("ok")
