"""Activity-section art (Vol. 3, Edition 3.2), cut from the 30 Canva line drawings in art/canva.

  art/act/iso_<slug>.jpg   the animal alone, background leaves removed (only for drawings where this works)
  art/act/sil_<slug>.jpg   a light-grey shadow with a black outline, made from the same mask
  art/act/med_<slug>.jpg   a square crop around the head / upper body, shown in a round frame
  art/act/zoom_<name>.jpg  a tight close-up for the "Close-ups" puzzle

Run: python3 tools/act_art.py   (writes art/act and a contact sheet build/act_sheet.png)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "art" / "canva", ROOT / "art" / "act"
WORK = 1200  # isolate at this width, then save at this size (enough for ~10 cm at 300 dpi)

# slug: (opening iterations that cut thin stems, erase boxes as fractions x0,y0,x1,y1, seed point x,y)
ISOLATE = {
    "atlas_moth": (6, [], (.5, .4)),
    "rajah_brookes_birdwing": (6, [], (.5, .4)),
    "colugo": (6, [], (.52, .4)),
    "sunda_pangolin": (6, [(.69, .2, 1, 1)], (.45, .5)),
    "large_flying_fox": (5, [(0, 0, 1, .2)], (.48, .55)),
}
# slug: (centre x, centre y, side) as fractions of the drawing's width / height / width
MED = {
    "malayan_tiger": (.64, .34, .32), "malayan_tapir": (.33, .36, .50), "bornean_orangutan": (.55, .42, .70),
    "rhinoceros_hornbill": (.62, .24, .42), "sun_bear": (.48, .30, .58), "asian_elephant": (.55, .48, .62),
    "gaur": (.62, .48, .62), "siamang": (.56, .40, .55), "white_handed_gibbon": (.55, .40, .45),
    "sunda_slow_loris": (.57, .30, .46), "western_tarsier": (.42, .24, .58), "colugo": (.52, .30, .45),
    "sunda_pangolin": (.52, .42, .60), "lesser_mouse_deer": (.55, .46, .62), "blue_crowned_hanging_parrot": (.52, .60, .42),
    "reticulated_python": (.55, .46, .62), "atlas_moth": (.5, .45, .62), "flying_dragon": (.45, .45, .55),
    "water_monitor": (.55, .45, .62), "large_flying_fox": (.47, .62, .80), "malayan_porcupine": (.62, .48, .62),
    "clouded_leopard": (.60, .35, .50), "orchid_mantis": (.42, .30, .46), "black_panther": (.34, .30, .46), "proboscis_monkey": (.55, .28, .42),
}
ZOOM = {"tiger_face": ("malayan_tiger", .66, .27, .18), "pangolin_scales": ("sunda_pangolin", .47, .56, .15),
        "tarsier_eyes": ("western_tarsier", .43, .19, .36), "hornbill_casque": ("rhinoceros_hornbill", .69, .12, .24)}


def load(slug):
    im = Image.open(SRC / f"{slug}.png").convert("L")
    return im.resize((WORK, round(WORK * im.height / im.width)), Image.LANCZOS)


def isolate(slug):
    it, erase, (sx, sy) = ISOLATE[slug]
    im = load(slug)
    a = np.array(im)
    ink = a < 140
    H, W = ink.shape
    for x0, y0, x1, y1 in erase:
        ink[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = False
    f = ndi.binary_fill_holes(ndi.binary_closing(ink, iterations=3))
    f = ndi.binary_opening(f, iterations=it)
    lab, n = ndi.label(f)
    k = lab[int(sy * H), int(sx * W)] or (np.argmax(ndi.sum(f, lab, range(1, n + 1))) + 1)
    m = lab == k
    share = m.sum() / max(f.sum(), 1)
    m = ndi.binary_dilation(m, iterations=4)
    for x0, y0, x1, y1 in erase:
        m[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = False
    iso = np.where(m, a, 255).astype("uint8")
    ys, xs = np.where(m)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    return Image.fromarray(iso).crop(box), Image.fromarray(m[box[1]:box[3], box[0]:box[2]]), share


def silhouette(mask):
    m = np.array(mask)
    edge = m & ~ndi.binary_erosion(m, iterations=7)
    out = np.full(m.shape, 255, "uint8")
    out[m] = 205          # light grey fill saves toner
    out[edge] = 0         # solid outline
    return Image.fromarray(out)


def square(slug, cx, cy, side, size=900):
    im = load(slug)
    W, H = im.size
    s = min(side * W, W, H)
    x0 = min(max(cx * W - s / 2, 0), W - s)
    y0 = min(max(cy * H - s / 2, 0), H - s)
    return im.crop((int(x0), int(y0), int(x0 + s), int(y0 + s))).resize((size, size), Image.LANCZOS)


def half(slug):
    """Left half of the isolated insect (cut on the body line) for "Draw the other half"."""
    iso = Image.open(OUT / f"iso_{slug}.jpg")
    w, h = iso.size
    iso.crop((0, 0, w // 2, h)).save(OUT / f"half_{slug}.jpg", quality=90, dpi=(300, 300))


def dots(slug, n):
    """Evenly spaced dots round the outline (json) + the inside lines in pale grey (jpg) for a dot-to-dot."""
    import json
    from skimage import measure
    _, mask, _ = isolate(slug)
    iso = np.array(Image.open(OUT / f"iso_{slug}.jpg"))
    m = np.array(mask).astype(bool)
    c = max(measure.find_contours(np.pad(m, 2).astype(float), 0.5), key=len) - 2
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    t = np.linspace(0, seg[-1], n + 1)[:-1]
    pts = np.c_[np.interp(t, seg, c[:, 1]), np.interp(t, seg, c[:, 0])]  # x, y
    start = int(np.argmin(pts[:, 0] + pts[:, 1]))  # dot 1 = the top-left wing tip
    pts = np.roll(pts, -start, axis=0)
    H, W = m.shape
    inner = ndi.binary_erosion(m, iterations=45)
    pale = np.where(inner & (iso < 150), 175, 255).astype("uint8")
    Image.fromarray(pale).save(OUT / f"dotin_{slug}.jpg", quality=90, dpi=(300, 300))
    (OUT / f"dots_{slug}.json").write_text(json.dumps({"w": W, "h": H, "pts": [[round(x, 1), round(y, 1)] for x, y in pts]}))


def save(im, name):
    im.convert("L").save(OUT / name, quality=90, dpi=(300, 300))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tiles = []
    for slug in ISOLATE:
        iso, mask, share = isolate(slug)
        print(f"{slug:26s} main shape share {share:.2f}")
        save(iso, f"iso_{slug}.jpg")
        save(silhouette(mask), f"sil_{slug}.jpg")
        tiles += [iso, silhouette(mask)]
    half("atlas_moth")
    half("rajah_brookes_birdwing")
    dots("rajah_brookes_birdwing", 30)
    for slug, v in MED.items():
        im = square(slug, *v)
        save(im, f"med_{slug}.jpg")
        tiles.append(im)
    for name, (slug, *v) in ZOOM.items():
        im = square(slug, *v)
        save(im, f"zoom_{name}.jpg")
        tiles.append(im)
    T = 260
    sheet = Image.new("L", (8 * (T + 6), ((len(tiles) + 7) // 8) * (T + 6)), 150)
    for i, t in enumerate(tiles):
        t = t.copy()
        t.thumbnail((T, T))
        sheet.paste(t, ((i % 8) * (T + 6), (i // 8) * (T + 6)))
    (ROOT / "build").mkdir(exist_ok=True)
    sheet.save(ROOT / "build" / "act_sheet.png")


if __name__ == "__main__":
    main()
