"""Build the pilot animal pages (tapir, proboscis monkey) -> build/pilot.html."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "data")]
from layout import animal_page, document
from animals import BY_SLUG

def asset(kind, slug):
    hits = sorted((ROOT / "art" / kind).glob(f"*{slug}.png"))  # accepts 02_malayan_tapir.png or malayan_tapir.png
    return hits[0].as_uri() if hits else None

pages = []
for slug in ["malayan_tapir", "proboscis_monkey"]:
    a = BY_SLUG[slug]
    pno = a["n"] + 4  # animals run p5-34
    pages.append(animal_page(a, pno, asset("canva", slug), asset("colour", slug)))
(ROOT / "build").mkdir(exist_ok=True)
(ROOT / "build" / "pilot.html").write_text(document(pages))
print("ok", len(pages))
