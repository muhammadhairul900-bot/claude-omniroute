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
    order = [i for i in np.argsort(-sizes) if i and i not in border and sizes[i] >= 3]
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
    for x0, y0, x1, y1, cname in assign.get("boxes", []):   # unlisted regions centred in a box take its colour
        for r in ids:
            if r not in col and r not in skip:
                ys, xs = np.nonzero(lab == r)
                if x0 <= xs.mean() <= x1 and y0 <= ys.mean() <= y1:
                    col[r] = palette.get(cname) or EXTRA[cname]
    # spread colours to unassigned regions through shared borders (lines are 1-3 px thick)
    rest = [r for r in ids if r not in col and r not in skip]
    if spread:
        want = {palette.get(c) or EXTRA[c] for c in spread}
        far = assign.get("spread_far", 0)      # only regions at least this far from the outside may take a spread colour
        dist_out = ndi.distance_transform_edt(~np.isin(lab, list(border))) if far else None
        for _ in range(3):
            for r in list(rest):
                if far and dist_out[lab == r].min() < far:
                    continue
                ring = ndi.binary_dilation(lab == r, iterations=4) & ~(lab == r)
                nb = lab[ring]; nb = nb[nb > 0]
                if np.isin(nb, list(border)).any():   # edge bits (spines on a rind) keep the "*" colour
                    continue
                if nb.size:
                    cs = [col.get(int(v)) for v in nb]
                    best = max(want, key=cs.count)
                    if cs.count(best) >= 0.6 * len(cs):
                        col[r] = best; rest.remove(r)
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
    if "pockets" in assign:                    # open-ended shapes (cut branches): background that closes off at k px
        k, cname, *more = assign["pockets"]           # walls: image sides the drawing runs off ("l","t","r","b")
        walls = more[0] if more else ""
        wall = ndi.binary_dilation(ink, iterations=k) if k else ink.copy()
        for x0, y0, x1, y1 in (more[1] if len(more) > 1 else []):   # extra straight walls to close a cut-off shape
            for t in np.linspace(0, 1, 400):
                wall[int(y0 + (y1 - y0) * t), int(x0 + (x1 - x0) * t)] = True
        for side, sl in (("l", np.s_[:, 0]), ("r", np.s_[:, -1]), ("t", np.s_[0]), ("b", np.s_[-1])):
            if side in walls:
                wall[sl] = True
        lab2, _ = ndi.label(~wall)
        edges = [lab2[sl] for side, sl in (("t", np.s_[0]), ("b", np.s_[-1]), ("l", np.s_[:, 0]), ("r", np.s_[:, -1])) if side not in walls]
        outside = set(np.unique(np.concatenate(edges))) - {0}
        pocket = ndi.binary_dilation((lab2 > 0) & ~np.isin(lab2, list(outside)), iterations=max(k, 1)) & np.isin(lab, list(border)) & ~ink
        rgb[pocket] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
    for r, c in col.items():
        rgb[lab == r] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    if "leftfill" in assign:                   # a trunk cut off by the left edge: background left of the drawing, row by row
        cname, ymax, xmax = assign["leftfill"]
        c = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
        filled = np.isin(lab, list(col))
        for y in range(min(ymax, lab.shape[0])):
            xs = np.nonzero(filled[y])[0]
            x1 = min(xs[0] if xs.size else xmax, xmax)
            row = np.isin(lab[y, :x1], list(border)) & ~ink[y, :x1]
            rgb[y, :x1][row] = c
    for k, w, cname in assign.get("rim", []):      # e.g. soursop: rind and flesh are one region; colour the outer band
        reg = lab == num[k]
        shape = ndi.binary_fill_holes(ndi.binary_dilation(reg, iterations=3))
        band = reg & (ndi.distance_transform_edt(shape) <= w + 3)
        rgb[band] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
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
