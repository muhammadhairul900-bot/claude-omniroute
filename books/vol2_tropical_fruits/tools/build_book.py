"""Assemble the full 50-page Vol. 2 book: build/book.html -> render with tools/render.js.

Page 1 uses art/cover.png when it exists, otherwise a placeholder.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "data"))
import extra_pages as X  # noqa: E402
from layout import fruit_page  # noqa: E402
from fruits import FRUITS  # noqa: E402


def cover():
    if (ROOT / "art/cover.png").exists():
        return '<section class="page" style="padding:0"><img src="../art/cover.png" style="width:100%;height:100%;object-fit:cover"></section>'
    return ('<section class="page" style="align-items:center;justify-content:center;text-align:center">'
            '<div class="ptitle">TROPICAL FRUITS<br>OF MALAYSIA</div><div class="psub">30 Amazing Malaysian Fruits – Colour, Learn &amp; Explore!</div>'
            '<div style="margin-top:20pt;color:#999">[ full-colour cover art goes here ]</div></section>')


pages = {1: cover(), **X.build()}
if (ROOT / "art/back_cover.png").exists():   # designed back cover replaces the built one
    pages[50] = '<section class="page" style="padding:0"><img src="../art/back_cover.png" style="width:100%;height:100%;object-fit:cover"></section>'
for i, f in enumerate(FRUITS):
    pages[5 + i] = fruit_page(f, 5 + i, art=X.art(f["en"]), mini=X.art(f["en"]).replace("art/canva/", "art/colour/"))
assert sorted(pages) == list(range(1, 51)), sorted(set(range(1, 51)) - set(pages))
(ROOT / "build").mkdir(exist_ok=True)
(ROOT / "build/book.html").write_text(
    f'<!doctype html><html><head><meta charset="utf-8"><style>{X.styles()}</style></head><body>{"".join(pages[k] for k in range(1, 51))}</body></html>')
print("build/book.html: 50 pages")
