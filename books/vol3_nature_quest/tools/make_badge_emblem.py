"""Zone 1 badge emblem from the user's Canva hornbill icon: a colour head crop and a
line-art version (colour edges -> black lines) for the colour-in badge.

usage: python3 tools/make_badge_emblem.py   -> art/icons/E01_hornbill_badge(.png|_line.png)
"""
import pathlib
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parents[1]
src = Image.open(ROOT / "art/icons_raw/I03_hornbill_perched.png").convert("RGB")
a = np.asarray(src).astype(int)
# background = near-white connected to the border of the FULL icon (keeps the white chest)
white = a.min(axis=2) > 228
lab, _ = ndimage.label(white)
edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
bg = np.isin(lab, edge[edge > 0])
box = (0, 0, 740, 740)                                   # head, casque, bill and upper chest
# (the branch leaf in the bottom-left corner falls outside the badge disc clip)
rgba = src.copy(); rgba.putalpha(Image.fromarray(np.where(bg, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1)))
head = rgba.crop(box)
head.resize((600, 600), Image.LANCZOS).save(ROOT / "art/icons/E01_hornbill_badge.png", optimize=True)

# line art: strong colour edges + silhouette edge, thickened, black on transparent
g = np.asarray(src.crop(box).convert("L").filter(ImageFilter.GaussianBlur(2))).astype(float)
gx, gy = ndimage.sobel(g, 1), ndimage.sobel(g, 0)
mag = np.hypot(gx, gy)
ink = mag > 90
sil = bg[:740, :740]
ink |= ndimage.binary_dilation(sil, iterations=2) & ~sil
lab2, n = ndimage.label(ink)
sizes = ndimage.sum(ink, lab2, range(1, n + 1))
ink = np.isin(lab2, np.nonzero(sizes >= 60)[0] + 1)
ink = ndimage.binary_dilation(ink, iterations=2)
inside = ~sil
line = np.zeros((740, 740, 4), "uint8")
line[..., :3] = 255; line[..., 3] = np.where(inside, 255, 0)
line[ink] = (0, 0, 0, 255)
Image.fromarray(line).resize((600, 600), Image.LANCZOS).save(ROOT / "art/icons/E01_hornbill_badge_line.png", optimize=True)
# erase the branch leaf in the bottom-left corner (left of the chest outline)
for f in ("E01_hornbill_badge.png", "E01_hornbill_badge_line.png"):
    im = Image.open(ROOT / "art/icons" / f).convert("RGBA")
    px = np.asarray(im).copy()
    px[int(600 * .70):, :int(600 * .48), 3] = 0
    Image.fromarray(px).save(ROOT / "art/icons" / f, optimize=True)

# zones 3-5: the user's round badge art (already cut by cut_icons.py) -> line version for colour-in badges
def to_line(rgba):
    rgba = rgba.convert("RGBA")
    rgb = np.asarray(rgba.convert("RGB").convert("L").filter(ImageFilter.GaussianBlur(2))).astype(float)
    al = np.asarray(rgba)[..., 3] > 128
    m = np.hypot(ndimage.sobel(rgb, 1), ndimage.sobel(rgb, 0)) > 90
    m |= ndimage.binary_dilation(~al, iterations=2) & al
    lab, n = ndimage.label(m)
    sz = ndimage.sum(m, lab, range(1, n + 1))
    m = ndimage.binary_dilation(np.isin(lab, np.nonzero(sz >= 60)[0] + 1), iterations=1)
    out = np.zeros(al.shape + (4,), "uint8"); out[..., :3] = 255; out[..., 3] = np.where(al, 255, 0)
    out[m & al] = (0, 0, 0, 255)
    return Image.fromarray(out)

for code in ("E02_mountain_badge", "E03_river_badge", "E04_mangrove_badge", "E05_ocean_badge"):
    f = ROOT / "art/icons" / f"{code}.png"
    if f.exists():
        to_line(Image.open(f)).save(ROOT / "art/icons" / f"{code}_line.png", optimize=True)
print("ok")
