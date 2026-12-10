"""Clean AI line art: pure black on white, then trace to vector SVG (sharp at any print size).

usage: python3 tools/clean_art.py CODE [CODE ...]     (reads art/raw/CODE.png, writes art/clean/CODE.svg + CODE_clean.png)
"""
import sys, pathlib, time
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
import potrace

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "art/raw", ROOT / "art/clean"
OUT.mkdir(parents=True, exist_ok=True)


# per-image settings: H01 v2 has fine grey hatching on the calf that turns solid black at 165
OVERRIDES = {"H01_forest_floor": dict(thresh=130)}


def clean(code, up=2, thresh=None, min_speck=6, thick=None):
    thresh = OVERRIDES.get(code, {}).get("thresh", 165) if thresh is None else thresh
    thick = (3 if code.startswith('C') else 1) if thick is None else thick
    im = Image.open(RAW / f"{code}.png").convert("L")
    w, h = im.size
    # trim a 4px border (generator edge artefacts)
    im = im.crop((4, 4, w - 4, h - 4))
    im = im.resize((im.width * up, im.height * up), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    a = np.asarray(im) < thresh                       # True = ink
    lab, n = ndimage.label(a)
    sizes = ndimage.sum(a, lab, range(1, n + 1))
    keep = np.isin(lab, np.nonzero(sizes >= min_speck * up * up)[0] + 1)
    if thick:
        keep = ndimage.binary_dilation(keep, structure=ndimage.generate_binary_structure(2, 1), iterations=thick)
    bmp = potrace.Bitmap(~keep)   # potracer inverts bool input, so pass ink as False
    path = bmp.trace(turdsize=4, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY, alphamax=1.0,
                     opticurve=True, opttolerance=0.3)
    parts = []
    for curve in path:
        sp = curve.start_point
        d = [f"M{sp.x:.1f},{sp.y:.1f}"]
        for seg in curve.segments:
            if seg.is_corner:
                d.append(f"L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}")
            else:
                d.append(f"C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} {seg.end_point.x:.1f},{seg.end_point.y:.1f}")
        parts.append("".join(d) + "Z")
    W, H = keep.shape[1], keep.shape[0]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
           f'<path fill="#000" fill-rule="evenodd" d="{"".join(parts)}"/></svg>')
    (OUT / f"{code}.svg").write_text(svg)
    Image.fromarray(np.where(keep, 0, 255).astype("uint8")).save(OUT / f"{code}_clean.png")
    return W, H, len(svg)


if __name__ == "__main__":
    for code in sys.argv[1:]:
        t = time.time()
        print(code, *clean(code), f"{time.time()-t:.0f}s", flush=True)
