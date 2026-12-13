"""Build every animal page whose line art exists -> build/animals.html (preview of p5-34)."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "data")]
from layout import animal_page, document
from animals import ANIMALS


def asset(kind, slug):
    hits = sorted((ROOT / "art" / kind).glob(f"*{slug}.png"))
    return hits[0].as_uri() if hits else None


pages, missing = [], []
for a in ANIMALS:
    art = asset("canva", a["slug"])
    if not art:
        missing.append(a["slug"])
        continue
    pages.append(animal_page(a, a["n"] + 4, art, asset("colour", a["slug"])))
(ROOT / "build").mkdir(exist_ok=True)
(ROOT / "build" / "animals.html").write_text(document(pages))
print("pages", len(pages), "missing", missing)
