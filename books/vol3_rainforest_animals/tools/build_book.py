"""Full Vol. 3 book (50 pages) -> build/book.html."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "data")]
from layout import animal_page
from animals import ANIMALS
from extra_pages import build, styles, art
from cover import cover


def colour(slug):
    hits = sorted((ROOT / "art" / "colour").glob(f"*{slug}.png"))
    return hits[0].as_uri() if hits else None


pages = build()
pages[1] = cover()
for a in ANIMALS:
    pages[a["n"] + 4] = animal_page(a, a["n"] + 4, art(a["slug"]), colour(a["slug"]))
assert sorted(pages) == list(range(1, 51)), sorted(set(range(1, 51)) - set(pages))
html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{styles()}</style></head><body>'
        + "".join(pages[k] for k in sorted(pages)) + "</body></html>")
# Chromium re-encodes PNGs as RGB (3x the size) but passes JPEGs through, so embed grey JPEG copies.
from PIL import Image
THIN = {"flying_dragon", "dusky_leaf_monkey", "large_flying_fox", "black_panther"}
jdir = ROOT / "build" / "jpg"
jdir.mkdir(parents=True, exist_ok=True)
for kind in ("canva", "colour"):
    for png in (ROOT / "art" / kind).glob("*.png"):
        im = Image.open(png)
        jpg = jdir / f"{kind}_{png.stem}.jpg"
        if im.mode in ("L", "1"):
            im = im.convert("L")
            if png.stem in THIN:  # 3.1: these four were drawn with ~0.35 mm lines; thicken to match the rest
                from PIL import ImageFilter
                im = im.filter(ImageFilter.MinFilter(5))
            im.save(jpg, quality=90, dpi=(300, 300))
        elif kind == "colour":
            im.convert("RGB").save(jpg, quality=88, dpi=(300, 300))
        else:
            continue
        html = html.replace(png.as_uri(), jpg.as_uri())
(ROOT / "build" / "book.html").write_text(html)
print("ok", len(pages), "pending boxes:", html.count("thumb pending"))
