"""Colour the line art for the small 'Real Colours' reference picture on each animal page (adapted from Vol. 2).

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
TOP = 60         # how many regions get numbers on the overlay
EXTRA = {"eye": "#C9952E", "pink": "#E3A3A3", "grey": "#9A9A9A", "dark": "#2A2A2A", "black": "#3C3A38", "rafflesia": "#B4442E", "sky": "#9CC8E0", "wood": "#8A6A4A", "leaf": "#4F8A3C", "leaf2": "#6FA34A", "stem": "#7A5230", "bark": "#8A6A4A", "white": "#FBFAF5"}


def slug(name):
    return name


CLOSE = {}   # fruits whose open strokes need closing before regions are found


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
    if "small" in assign:                      # e.g. eye-spots: unlisted regions under a size take one colour
        mx, cname, *box = assign["small"]
        for r in list(rest):
            ys, xs = np.nonzero(lab == r)
            if len(xs) < mx and (not box or (box[0][0] <= xs.mean() <= box[0][2] and box[0][1] <= ys.mean() <= box[0][3])):
                col[r] = palette.get(cname) or EXTRA[cname]; rest.remove(r)
    star = palette.get(assign.get("*")) or EXTRA.get(assign.get("*"))
    if assign.get("auto", True) and star:      # small holes inside the animal (eyes, nostrils, claws) follow the animal, not "*"
        animal = {c for c in col.values() if c != star}
        sizes = {r: int((lab == r).sum()) for r in rest}
        for _ in range(3):
            for r in list(rest):
                for it in (3, 9, 15):
                    ring = ndi.binary_dilation(lab == r, iterations=it) & ~(lab == r)
                    nb = lab[ring]; nb = nb[np.isin(nb, list(col) + list(border))]
                    if nb.size:
                        break
                if not nb.size or np.isin(nb, list(border)).mean() > 0.3:
                    continue
                cs = [col.get(int(v)) for v in nb]
                best = max(animal or {None}, key=cs.count)
                if best and sizes[r] < 1800 and cs.count(best) >= 0.75 * len(cs):
                    col[r] = EXTRA["dark"] if sizes[r] < 120 and best not in (EXTRA["dark"], EXTRA["black"]) else best
                    rest.remove(r)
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
    yy, xx = np.mgrid[:lab.shape[0], :lab.shape[1]]
    bg = np.isin(lab, list(border))
    for x, y, cname, k in assign.get("seed", []):   # fill the part of the open background that a k-px seal closes around (x, y)
        wall = ndi.binary_dilation(ink, iterations=k)
        lab4, _ = ndi.label(~wall)
        part = ndi.binary_dilation(lab4 == lab4[y, x], iterations=k + 1) if lab4[y, x] else np.zeros_like(ink)
        rgb[np.isin(lab, list(border)) & part & ~ink] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
    for pts, cname, k in assign.get("grow", []):   # grow from a drawn path through open background, at most k px
        free = np.isin(lab, list(border)) & ~ink
        m = np.zeros_like(ink)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for t in np.linspace(0, 1, 200):
                m[int(ya + (yb - ya) * t), int(xa + (xb - xa) * t)] = True
        m &= free
        m = ndi.binary_dilation(m, iterations=k, mask=free)
        rgb[m] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
    for x0, y0, x1, y1, cname in assign.get("paint_raw", []):   # like paint, without the sealed-outline check
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
        inside = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
        rgb[bg & inside & ~ink] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
    if "paint" in assign:                      # only background that a sealed outline encloses (not the paper outside)
        wall = ndi.binary_dilation(ink, iterations=assign.get("seal", 4))
        lab3, _ = ndi.label(~wall)
        out3 = set(np.unique(np.concatenate([lab3[0], lab3[-1], lab3[:, 0], lab3[:, -1]]))) - {0}
        bg = bg & ~ndi.binary_dilation(np.isin(lab3, list(out3)), iterations=assign.get("seal", 4) + 1)
    for x0, y0, x1, y1, cname in assign.get("paint", []):   # paint part of the open background (a face joined to the outside)
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
        inside = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
        rgb[bg & inside & ~ink] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
    for r, c in col.items():
        rgb[lab == r] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    for x0, y0, x1, y1, cname, ks in assign.get("over", []):   # a face inside one big region: paint that part of the region
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
        inside = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
        reg = np.isin(lab, [num[k] for k in ks if k in num])
        rgb[reg & inside] = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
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
    for cname, (x0, y0, x1, y1), keepout in assign.get("fill_in", []):   # 3.8: white gaps inside an animal part (a head open at the neck)
        c = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
        sub = rgb[y0:y1, x0:x1]
        m = np.all(sub == c, axis=2) | ink[y0:y1, x0:x1]
        holes = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=2)) & ~ink[y0:y1, x0:x1] & np.all(sub >= 250, axis=2)
        for a0, b0, a1, b1 in keepout:
            holes[max(b0 - y0, 0):max(b1 - y0, 0), max(a0 - x0, 0):max(a1 - x0, 0)] = False
        sub[holes] = c
    if assign.get("animal_only", True):        # 3.7: keep the animal only; plants, branches and rocks go
        hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
        drop = {"leaf", "leaf2", "wood", "rafflesia", "stem", "bark"} | set(assign.get("drop", ()))
        dropc = [hx(palette.get(c) or EXTRA[c]) for c in drop if (palette.get(c) or EXTRA.get(c))]
        white = np.all(rgb >= 250, axis=2)
        plant = np.zeros_like(ink)
        for c in dropc:
            plant |= np.all(rgb == c, axis=2)
        fill = ~white & ~ink & ~plant
        fill = ndi.binary_opening(fill, iterations=1)
        lab5, n5 = ndi.label(fill)
        if n5:                                     # small loose bits (berries, petals) are not the animal
            sz = ndi.sum(np.ones_like(lab5), lab5, index=np.arange(1, n5 + 1))
            fill = np.isin(lab5, 1 + np.nonzero(sz >= assign.get("min_part", 60))[0])
        body = ndi.binary_fill_holes(ndi.binary_closing(fill, iterations=assign.get("close", 6)))
        yy2, xx2 = np.mgrid[:ink.shape[0], :ink.shape[1]]
        for x0, y0, x1, y1 in assign.get("add", []):    # white parts of the animal open to the paper (a white face)
            cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
            body |= (((xx2 - cx) / rx) ** 2 + ((yy2 - cy) / ry) ** 2 <= 1) & ~plant
        for x0, y0, x1, y1 in assign.get("erase", []):  # scenery left over in a box
            body[max(y0, 0):y1, max(x0, 0):x1] = False
        for x0, y0, x1, y1 in assign.get("keep", []):   # thin parts drawn only in ink (antennae, whiskers, tail)
            body[y0:y1, x0:x1] |= ink[y0:y1, x0:x1]
        near = ndi.binary_dilation(body, iterations=4)
        keepi = ink & near
        for x0, y0, x1, y1 in assign.get("erase", []):
            keepi[max(y0, 0):y1, max(x0, 0):x1] = False
        out = np.full_like(rgb, 255)
        sel = body & ~plant
        out[sel] = rgb[sel]
        out[keepi] = (27, 27, 27)
        rgb = out
    img = Image.fromarray(rgb)
    bbox = Image.fromarray(~(np.all(rgb == 255, axis=2)) * np.uint8(255)).getbbox()
    out = ROOT / f"art/colour/{slug(name)}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img = img.crop(bbox)
    if assign.get("animal_only", True):        # drop small loose bits left from the scenery
        a = np.array(img)
        nw = ~np.all(a >= 250, axis=2)
        labc, nc = ndi.label(nw, structure=np.ones((3, 3)))
        if nc > 1:
            sz = ndi.sum(np.ones_like(labc), labc, index=np.arange(1, nc + 1))
            small = 1 + np.nonzero(sz < assign.get("bits", 0.02) * sz.sum())[0]
            a[np.isin(labc, small)] = 255
            img = Image.fromarray(a)
            img = img.crop(Image.fromarray(~(np.all(a >= 250, axis=2)) * np.uint8(255)).getbbox())
    if assign.get("erase_out") or assign.get("patch_out"):   # boxes / polygons in the cropped picture's own pixels
        a = np.array(img)
        for x0, y0, x1, y1 in assign.get("erase_out", []):
            a[y0:y1, x0:x1] = 255
        for pts, cname, *edges in assign.get("patch_out", []):   # 3.8: close a gap left where a branch crossed (paper pixels only)
            c = tuple(int((palette.get(cname) or EXTRA[cname])[i:i + 2], 16) for i in (1, 3, 5))
            mk = Image.new("L", img.size, 0)
            ImageDraw.Draw(mk).polygon(pts, fill=255)
            sel = (np.array(mk) > 0) & np.all(a >= 250, axis=2)
            a[sel] = c
            if edges:                              # outline the new edges in ink
                im2 = Image.fromarray(a)
                for e in edges[0]:
                    ImageDraw.Draw(im2).line(e, fill=(27, 27, 27), width=5, joint="curve")
                a = np.array(im2)
        img = Image.fromarray(a)
        bb = Image.fromarray(~(np.all(a == 255, axis=2)) * np.uint8(255)).getbbox()
        img = img.crop(bb)
    img.save(out)
    return out


if __name__ == "__main__":
    if sys.argv[1] == "overlay":
        for n in sys.argv[2:]:
            print(overlay(n))
    else:
        from animals import ANIMALS
        from colour_map import COLOUR_MAP
        only = sys.argv[2:]
        for a in ANIMALS:
            if (ROOT / f"art/colour_ai/{a['slug']}.png").exists():   # 3.9: a hand-picked Gemini picture wins
                continue
            if a["slug"] in COLOUR_MAP and (not only or a["slug"] in only):
                print(colourize(a["slug"], COLOUR_MAP[a["slug"]], dict(a["colours"])))
