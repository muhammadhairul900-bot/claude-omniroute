"""Colour the line art for the small 'Real Colours' reference picture on each fruit page.

How it works: the cleaned line art is split into enclosed white regions. A human-checked map
(data/colour_map.py) gives a colour to the larger regions by number; every other region
takes the colour of the coloured neighbour it touches most. Black lines stay black.

  python3 tools/colourize.py overlay Durian   -> build/overlay/durian.png (numbered regions to label)
  python3 tools/colourize.py all              -> art/colour/<name>.png for every fruit in colour_map
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
W = 700          # working width (the reference picture prints about 1 inch wide)
TOP = 45         # how many regions get numbers on the overlay
EXTRA = {"leaf": "#4F8A3C", "leaf2": "#6FA34A", "stem": "#7A5230", "bark": "#8A6A4A", "white": "#FBFAF5"}


def slug(name):
    return name.lower().replace(" ", "_")


CLOSE = {"Rambutan": 3, "Ambarella": 1}   # fruits whose open strokes need closing before regions are found


def regions(name):
    im = Image.open(ROOT / f"art/canva/{slug(name)}.png").convert("L")
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    ink = np.asarray(im) < 150
    wall = ndi.binary_dilation(ink, iterations=CLOSE[name]) if name in CLOSE else ink
    lab, n = ndi.label(~wall)
    # the background is every region touching the border
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    sizes = ndi.sum(np.ones_like(lab), lab, index=np.arange(n + 1))
    order = [i for i in np.argsort(-sizes) if i and i not in border and sizes[i] >= 25]
    ids = {int(r): k + 1 for k, r in enumerate(order)}          # stable numbering: biggest first
    return ink, lab, border, ids


def overlay(name):
    ink, lab, border, ids = regions(name)
    rgb = np.full(ink.shape + (3,), 255, np.uint8)
    rng = np.random.default_rng(1)
    for r, k in ids.items():
        if k <= TOP:
            rgb[lab == r] = rng.integers(120, 245, 3)
    rgb[ink] = 0
    img = Image.fromarray(rgb)
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=15)
    for r, k in ids.items():
        if k <= TOP:
            ys, xs = np.nonzero(lab == r)
            i = np.argmin((ys - ys.mean()) ** 2 + (xs - xs.mean()) ** 2)   # a point inside the region
            d.text((xs[i], ys[i]), str(k), fill=(0, 0, 0), font=font, anchor="mm", stroke_width=2, stroke_fill=(255, 255, 255))
    out = ROOT / f"build/overlay/{slug(name)}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def colourize(name, assign, palette):
    ink, lab, border, ids = regions(name)
    num = {k: r for r, k in ids.items()}
    col = {}
    skip = set()
    spread = assign.get("spread", ())          # colours that may flow into unlisted neighbours before "*" applies
    for k, cname in assign.items():
        if k not in num:
            continue
        if cname == "-":                       # enclosed background: stays white
            skip.add(num[k])
        else:
            col[num[k]] = palette.get(cname) or EXTRA[cname]
    # spread colours to unassigned regions through shared borders (lines are 1-3 px thick)
    rest = [r for r in ids if r not in col and r not in skip]
    if spread:
        want = {palette.get(c) or EXTRA[c] for c in spread}
        for _ in range(3):
            for r in list(rest):
                ring = ndi.binary_dilation(lab == r, iterations=4) & ~(lab == r)
                nb = lab[ring]; nb = nb[nb > 0]
                if nb.size:
                    top = np.bincount(nb).argmax()
                    if col.get(top) in want:
                        col[r] = col[top]; rest.remove(r)
    if "*" in assign:                          # one colour for every region not listed
        c = palette.get(assign["*"]) or EXTRA[assign["*"]]
        col.update({r: c for r in rest}); rest = []
    grown = ndi.grey_dilation(lab, size=7)
    for _ in range(4):
        left = []
        for r in rest:
            ring = ndi.binary_dilation(lab == r, iterations=4) & ~(lab == r)
            nb = lab[ring]
            nb = nb[np.isin(nb, list(col))]
            if nb.size:
                col[r] = col[np.bincount(nb).argmax()]
            else:
                left.append(r)
        rest = left
    rgb = np.full(ink.shape + (3,), 255, np.uint8)
    for r, c in col.items():
        rgb[lab == r] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    filled = np.isin(lab, list(col))
    if name in CLOSE:
        gap = (lab == 0) & ~ink
        _, (iy, ix) = ndi.distance_transform_edt(~filled, return_indices=True)
        near = gap & (ndi.distance_transform_edt(~filled) <= CLOSE[name] + 1)
        rgb[near] = rgb[iy[near], ix[near]]
    rgb[ink] = (27, 27, 27)
    img = Image.fromarray(rgb)
    bbox = Image.fromarray(~(np.all(rgb == 255, axis=2)) * np.uint8(255)).getbbox()
    out = ROOT / f"art/colour/{slug(name)}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.crop(bbox).save(out)
    return out


if __name__ == "__main__":
    if sys.argv[1] == "overlay":
        for n in sys.argv[2:]:
            print(overlay(n))
    else:
        from fruits import FRUITS
        from colour_map import COLOUR_MAP
        for f in FRUITS:
            if f["en"] in COLOUR_MAP:
                print(colourize(f["en"], COLOUR_MAP[f["en"]], dict(f["colours"])))
