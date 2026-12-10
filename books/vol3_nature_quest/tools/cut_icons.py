"""Cut user-supplied icon PNGs out of their white background.

Only near-white pixels connected to the image border become transparent, so white parts
inside the outline (tapir saddle, hornbill tail, tiger cheeks) stay white.
usage: python3 tools/cut_icons.py   (art/icons_raw/*.png -> art/icons/*.png, max 700 px)
"""
import pathlib
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "art/icons_raw", ROOT / "art/icons"
OUT.mkdir(parents=True, exist_ok=True)

for f in sorted(RAW.glob("*.png")):
    im = Image.open(f).convert("RGB")
    a = np.asarray(im).astype(int)
    white = (a.min(axis=2) > 228)
    lab, _ = ndimage.label(white)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, edge[edge > 0])
    alpha = Image.fromarray(np.where(bg, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.copy(); rgba.putalpha(alpha)
    box = alpha.point(lambda v: 255 if v > 8 else 0).getbbox()
    rgba = rgba.crop(box)
    lim = 2200 if f.name.startswith("P") else 700   # panorama spans the full 210 mm page width
    rgba.thumbnail((lim, lim), Image.LANCZOS)   # 700 px = 300 dpi at 59 mm, larger than any use
    rgba.quantize(256, method=Image.Quantize.FASTOCTREE).save(OUT / f.name, optimize=True)  # small PDF
    print(f.name, rgba.size)
