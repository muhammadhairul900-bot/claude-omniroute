"""Vol. 3 non-animal pages: opening (2-4), activities (35-41), creative (42-46), quiz/key (47-48),
reference (49) and back cover (50). Page 1 (full-colour cover) is built once its colour art exists.

Pages that show animal pictures use art/canva/*<slug>.png when it exists. Until then they show a
dashed "art pending" box, so a preview never passes for a finished page.
"""
import html
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "data")]
from layout import CSS, INK, FOREST, GOLD, TEAL, LEAF, SAND, SOFT, PAPER, LENS, BRUSH, PAW, trail_svg, map_svg  # noqa: E402
from layout import MAP_W, MAP_H, MY_PEN, MY_BOR, OTHER  # noqa: E402
from animals import ANIMALS, BY_SLUG  # noqa: E402

E = html.escape
PAGE_OF = {a["slug"]: a["n"] + 4 for a in ANIMALS}


def art(slug):
    hits = sorted((ROOT / "art" / "canva").glob(f"*{slug}.png"))
    return hits[0].as_uri() if hits else None


def pic(slug, style=""):
    u = art(slug)
    if u:
        return f'<div class="thumb" style="{style}"><img src="{u}" alt=""></div>'
    return (f'<div class="thumb pending" style="{style}"><span>{E(BY_SLUG[slug]["en"] if slug in BY_SLUG else slug)}<br>'
            f'<small>art pending</small></span></div>')


EXTRA_CSS = f"""
.ptitle {{ color:{FOREST}; font-family:'Baloo 2'; font-weight:800; font-size:32pt; line-height:1; }}
.psub {{ font-size:12.5pt; margin-top:4pt; }}
.psub b {{ color:{FOREST}; }}
.body {{ flex:1 1 auto; min-height:0; display:flex; flex-direction:column; margin-top:8pt; }}
.box {{ border:1.6px solid {FOREST}; border-radius:16px; position:relative; }}
.box .tab {{ position:absolute; top:-11pt; left:14pt; background:{PAPER}; border:1.6px solid {FOREST}; border-radius:10pt; padding:0 8pt;
            font-family:'Baloo 2'; font-weight:700; font-size:12.5pt; color:{FOREST}; display:flex; gap:4pt; align-items:center; }}
.line {{ border-bottom:1.6px solid {INK}; height:29pt; display:flex; align-items:flex-end; gap:8pt; font-size:13pt; padding-bottom:3pt; }}
.line b {{ font-family:'Baloo 2'; color:{FOREST}; font-size:14pt; white-space:nowrap; }}
.thumb {{ display:flex; align-items:center; justify-content:center; min-height:0; }}
.thumb img {{ max-width:100%; max-height:100%; object-fit:contain; mix-blend-mode:multiply; }}
.thumb.pending {{ border:1.5px dashed #B9B9B9; border-radius:10px; color:#9A9A9A; font-size:9pt; text-align:center; line-height:1.15; }}
.num {{ width:23pt; height:23pt; border-radius:50%; border:2px solid {FOREST}; background:{GOLD}; color:{FOREST}; display:flex; align-items:center;
        justify-content:center; font-family:'Baloo 2'; font-weight:800; font-size:12.5pt; flex:none; }}
.tick {{ width:19pt; height:19pt; border:2px solid {INK}; border-radius:5pt; flex:none; background:#fff; }}
.wb {{ width:42pt; height:32pt; border:2px solid {INK}; border-radius:8pt; flex:none; background:#fff; }}
.dotsm {{ width:13pt; height:13pt; border-radius:50%; border:1.5px solid {INK}; display:inline-block; }}
p.txt {{ font-size:13pt; line-height:1.45; margin-bottom:8pt; }}
"""


def page(title, sub, body, pno):
    head = (f'<div class="ptitle">{title}</div>' + (f'<div class="psub">{sub}</div>' if sub else "") + trail_svg()) if title else ""
    foot = (f'<div class="foot"><div>Colour · Learn · Explore</div>'
            f'<div>Little Blooms by Legacy · Rainforest Animals of Malaysia · Vol. 3 &nbsp; <span class="pno">{pno}</span></div></div>')
    return f'<section class="page">{head}<div class="body">{body}</div>{foot}</section>'


# --- Mascot: Tapi the tapir calf (Canva line art, optional) -------------------
def tapi(h="1.6in"):
    u = art("tapi_mascot")
    return f'<div class="thumb" style="height:{h};width:{h}"><img src="{u}" alt=""></div>' if u else ""


def tapi_says(text, h="0.95in"):
    icon = tapi(h) or f'<div style="transform:scale(2.6);margin:0 14pt">{PAW}</div>'
    return (f'<div style="display:flex;align-items:center;gap:8pt;flex:none">{icon}'
            f'<div style="border:2px solid {FOREST};border-radius:14px;padding:6pt 11pt;font-size:12pt;background:#fff">'
            f'<b style="font-family:\'Baloo 2\';color:{FOREST}">Tapi says:</b> {text}</div></div>')


# --- Opening pages -----------------------------------------------------------
def p2():
    body = f"""
<div style="display:flex;gap:16pt;align-items:center">
  <div style="flex:1"><div class="line"><b>Name:</b></div><div class="line"><b>Age:</b></div><div class="line"><b>Date started:</b></div></div>
  {tapi("1.7in")}
</div>
<div class="box" style="flex:1;margin-top:22pt;background:#fff"><div class="tab">{BRUSH} Draw yourself as a rainforest explorer!</div></div>"""
    return page("This Book Belongs To", "", body, 2)


def p3():
    steps = [("Colour", "the big picture with any colours you like."),
             ("Read", "the <b>Wild Facts</b> to learn true things about each animal."),
             ("Look", "at <b>Real Colours</b> for colours to try."),
             ("Find", "the <b>Where I live</b> map to see where the animal lives in Malaysia."),
             ("Trace", "the animal's name on the dotted letters."),
             ("Stamp", f"your Ranger Passport on page 46 after every animal.")]
    rows = "".join(f'<div style="display:flex;gap:14pt;align-items:center;flex:1"><div class="num" style="width:30pt;height:30pt;font-size:16pt">{i}</div>'
                   f'<div style="font-size:17pt"><b style="font-family:\'Baloo 2\';color:{FOREST}">{a}</b> {b}</div></div>'
                   for i, (a, b) in enumerate(steps, 1))
    grown = """<ul style="list-style:none;font-size:11.2pt;line-height:1.4">
<li>• <b>Printing:</b> use the A4 file for A4 paper or the US Letter file for Letter paper. Print at 100% / "Actual size", not "Fit". Pages 1 and 50 are covers: skip them to save ink.</li>
<li>• <b>Wildlife safety:</b> the Kind Explorer Tips teach children to watch wild animals from a distance and never touch or feed them.</li>
<li>• <b>Activities:</b> pages 35–45 are the 11 stops of <b>Tapi's Ranger Trail</b>. Leaves show three trails: 1 leaf <b>Sprout</b> (about ages 4–6), 2 leaves <b>Explorer</b> (6–8), 3 leaves <b>Ranger</b> (8–10). Let children choose any trail. Each page ends with a Grown-up tip. On food pages, an arrow → means "is food for". Passport page 46, certificate page 47, answers page 48.</li>
<li>• <b>Facts:</b> every Wild Fact has a numbered source (for example 5a = page 5, fact a). The list is on page 49.</li>
<li>• <b>Licence:</b> print as many copies as you need for your own family or one classroom.</li></ul>"""
    body = (f'<div style="flex:1;display:flex;flex-direction:column;padding:8pt 0 18pt">{rows}</div>'
            f'<div class="box" style="padding:17pt 15pt 11pt;background:{LEAF}"><div class="tab">For grown-ups</div>{grown}</div>')
    return page("How To Use This Book", "", body, 3)


def big_map():
    return (f'<svg viewBox="0 0 {MAP_W} {MAP_H}" width="100%" style="display:block">'
            f'<defs><clipPath id="bigc"><rect x="0.5" y="0.5" width="{MAP_W - 1}" height="{MAP_H - 1}" rx="5"/></clipPath></defs>'
            f'<rect x="0.5" y="0.5" width="{MAP_W - 1}" height="{MAP_H - 1}" rx="5" fill="#EAF3F2"/>'
            f'<g clip-path="url(#bigc)"><path d="{OTHER}" fill="#E6E2D6" stroke="#C9C3B3" stroke-width="0.3"/>'
            f'<path d="{MY_PEN}" fill="#fff" stroke="{FOREST}" stroke-width="0.7" stroke-linejoin="round"/>'
            f'<path d="{MY_BOR}" fill="#fff" stroke="{FOREST}" stroke-width="0.7" stroke-linejoin="round"/></g>'
            f'<rect x="0.5" y="0.5" width="{MAP_W - 1}" height="{MAP_H - 1}" rx="5" fill="none" stroke="{FOREST}" stroke-width="0.6"/>'
            f'<g font-family="\'Baloo 2\'" font-weight="700" fill="{FOREST}" font-size="3.2" text-anchor="middle">'
            f'<text x="34" y="14">PENINSULAR</text><text x="34" y="17.6">MALAYSIA</text>'
            f'<text x="78" y="31">SARAWAK</text><text x="101.5" y="14" font-size="2.8">SABAH</text></g>'
            f'<g font-family="Andika" font-style="italic" font-size="2.6" text-anchor="middle">'
            f'<text x="58" y="9" fill="{TEAL}" font-size="3">South China Sea</text>'
            f'<text x="84" y="52" fill="{SOFT}">Kalimantan (Indonesia)</text>'
            f'<text x="26" y="5.5" fill="{SOFT}">Thailand</text>'
            f'<text x="16" y="50" fill="{SOFT}">Sumatra</text>'
            f'<text x="82" y="15.5" fill="{SOFT}" font-size="2.2">Brunei ↘</text></g></svg>')


def p4():
    n = {k: sum(a["range"] == k for a in ANIMALS) for k in ("peninsula", "borneo", "both")}
    txt = ("Malaysia is a land of warm, rainy rainforests, full of amazing animals. "
           "Our country has two parts. <b>Peninsular Malaysia</b> is joined to mainland Asia. "
           "<b>Sabah and Sarawak</b> are across the sea, on the big island of Borneo.")
    n_ps = sum(a["range"] == "pen_sabah" for a in ANIMALS)
    counts = (f"In this book, {n['both'] + n_ps} animals live in both parts (in Borneo, the elephant lives only in Sabah), "
              f"{n['peninsula']} live only in Peninsular Malaysia "
              f"and {n['borneo']} live only in Sabah and Sarawak. Many of them live in other countries too.")
    key = (f'<div style="display:flex;gap:16pt;align-items:center;justify-content:center;margin-top:6pt;font-size:11.5pt">'
           + "".join(f'<div style="text-align:center;width:30mm">{map_svg(r)}<div>{w}</div></div>'
                     for r, w in [("peninsula", "Peninsula only"), ("borneo", "Sabah & Sarawak only"), ("both", "Both parts")]) + "</div>")
    body = (f'<p class="txt" style="font-size:14pt">{txt}</p>'
            f'<div class="box" style="padding:10pt;background:#fff">{big_map()}</div>'
            f'<p class="txt" style="margin-top:10pt">{counts}</p>'
            f'<div class="box" style="padding:15pt 10pt 8pt;margin-top:6pt"><div class="tab">How to read the Where I live map</div>{key}</div>'
            f'<div style="flex:1"></div>'
            + tapi_says("Hello! I am Tapi, a baby Malayan tapir. My stripes and spots will fade as I grow up. Let's explore!"))
    return page("Hello From Malaysia!", "", body, 4)


# --- Activities --------------------------------------------------------------
# --- Ranger Trail rewards: passport (46) and certificate (47). Activities 35-45 + key 48 are in activities.py.
def passport():
    perf = "".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff" stroke="{FOREST}" stroke-width="1.4"/>'
                   for x in range(6, 100, 11) for y in (4, 96))
    perf += "".join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff" stroke="{FOREST}" stroke-width="1.4"/>'
                    for y in range(15, 90, 11) for x in (4, 96))
    stamp = (f'<svg viewBox="0 0 100 100" style="width:21mm;height:21mm;display:block"><rect x="4" y="4" width="92" height="92" fill="#fff" '
             f'stroke="{FOREST}" stroke-width="2"/>{perf}<rect x="14" y="14" width="72" height="72" fill="none" stroke="#BDBDBD" '
             f'stroke-width="1.5" stroke-dasharray="4 4"/></svg>')
    cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;padding-top:2pt">'
                    f'{stamp}<div style="font-family:\'Baloo 2\';font-weight:700;font-size:9.5pt;margin-top:2pt;line-height:1;height:2em;'
                    f'display:flex;align-items:flex-start">{E(a["en"])}</div>'
                    f'<div style="font-size:8pt;color:{SOFT}">page {a["n"] + 4}</div></div>' for a in ANIMALS)
    cover = (f'<div style="display:flex;align-items:center;justify-content:space-between;border:2px solid {FOREST};border-radius:12pt;'
             f'padding:4pt 12pt;margin-bottom:6pt;flex:none">'
             f'<div><div style="font-family:\'Baloo 2\';font-weight:800;font-size:15pt;color:{FOREST};line-height:1">RANGER PASSPORT</div>'
             f'<div style="font-size:10pt">Republic of the Rainforest</div></div>'
             f'<div style="display:flex;align-items:flex-end;gap:6pt;font-size:11pt">Ranger name:'
             f'<div style="width:58mm;border-bottom:1.6px solid {INK};height:16pt"></div></div></div>')
    body = cover + f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(6,1fr);gap:3pt">{cells}</div>'
    return page("My Ranger Passport", "Visited an animal page? Draw a little stamp of that animal in its frame, in any order you like!", body, 46)


PROMISES = ["I will never buy anything made from wild animals.", "I will never feed wild animals or monkeys.",
            "I will watch wild animals quietly, from far away."]


def certificate():
    corners = [("rhinoceros_hornbill", 30, 30), ("malayan_tapir", 646, 30), ("sun_bear", 30, 806), ("proboscis_monkey", 646, 806)]
    border = "".join(f'<image style="mix-blend-mode:multiply" href="{art(s)}" x="{x}" y="{y}" width="124" height="124"/>' for s, x, y in corners if art(s))
    leaf = ('<path d="M-13 12 C-13 -4 -3 -12 13 -12 C13 4 3 12 -13 12Z" fill="#fff" stroke="{c}" stroke-width="2.4"/>'
            '<path d="M-13 12 L5 -6" stroke="{c}" stroke-width="2"/>').format(c=FOREST)
    trail = "".join(f'<g transform="translate({185 + i * 43} 655)">{leaf}</g>'
                    f'<text x="{185 + i * 43}" y="690" text-anchor="middle" font-family="Andika" font-size="15">{35 + i}</text>' for i in range(11))
    prom = "".join(f'<rect x="150" y="{518 + i * 34}" width="20" height="20" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                   f'<text x="182" y="{535 + i * 34}" font-family="Andika" font-size="21">{E(t)}</text>' for i, t in enumerate(PROMISES))
    svg = f"""<svg viewBox="0 0 800 960" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">
<rect x="6" y="6" width="788" height="948" rx="26" fill="#fff" stroke="{FOREST}" stroke-width="5"/>
<rect x="22" y="22" width="756" height="916" rx="18" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 7"/>
{border}
<text x="400" y="215" text-anchor="middle" font-family="'Baloo 2'" font-weight="800" font-size="66" fill="{FOREST}">CERTIFICATE</text>
<text x="400" y="265" text-anchor="middle" font-family="'Baloo 2'" font-weight="700" font-size="32" fill="{INK}">Junior Rainforest Ranger</text>
<text x="400" y="330" text-anchor="middle" font-family="Andika" font-size="25">This certifies that</text>
<line x1="150" y1="400" x2="650" y2="400" stroke="{INK}" stroke-width="2.5"/>
<text x="400" y="445" text-anchor="middle" font-family="Andika" font-size="23">for exploring the rainforest and meeting its 30 animals,</text>
<text x="400" y="477" text-anchor="middle" font-family="Andika" font-size="23">for walking Tapi's Ranger Trail, and for these promises:</text>
{prom}
<text x="400" y="628" text-anchor="middle" font-family="'Baloo 2'" font-weight="700" font-size="19" fill="{FOREST}">Ranger Trail: colour a leaf for each stop you visited</text>
{trail}
<line x1="180" y1="790" x2="380" y2="790" stroke="{INK}" stroke-width="2"/><text x="280" y="820" text-anchor="middle" font-family="Andika" font-size="20">Date</text>
<line x1="420" y1="790" x2="620" y2="790" stroke="{INK}" stroke-width="2"/><text x="520" y="820" text-anchor="middle" font-family="Andika" font-size="20">Parent / teacher</text>
</svg>"""
    return page("", "", f'<div style="flex:1;min-height:0">{svg}</div>', 47)


GLOSSARY = [("Habitat", "The natural home of an animal."), ("Rainforest", "A thick forest where it is warm and rains a lot."),
            ("Canopy", "The 'roof' of leaves at the top of the forest."), ("Understorey", "The shady layer of young trees under the canopy."), ("Nocturnal", "Awake at night and asleep in the day."),
            ("Mammal", "An animal with hair or fur that feeds its babies milk."), ("Primate", "Monkeys, apes, lorises and tarsiers."),
            ("Reptile", "An animal with scaly skin, like snakes and lizards."), ("Venom", "A harmful juice some animals use to protect themselves."),
            ("Glide", "To float through the air without flapping."), ("Food chain", "Who is food for whom, starting with a plant."), ("Endangered", "At risk of disappearing from the wild forever.")]

def p49():
    from sources import name_of
    g = "".join(f'<div style="padding:2pt 0;border-bottom:1.2px dashed #BDBDBD;font-size:10pt;line-height:1.25;break-inside:avoid">'
                f'<b style="font-family:\'Baloo 2\';font-size:11pt;color:{FOREST}">{E(w)}:</b> {E(d)}</div>' for w, d in GLOSSARY)
    rows = "".join(f'<div style="break-inside:avoid;padding:1.2pt 0"><b style="color:{FOREST}">p{a["n"] + 4}</b> '
                   + " · ".join(f'<b>{"abc"[i]}</b> {E(name_of(u))}' for i, (_, u) in enumerate(a["facts"])) + "</div>"
                   for a in ANIMALS)
    notes = ("Each Wild Fact has a code, like <b>5a</b> (page 5, fact a). The full web address of every source is in the file "
             "<b>Sources and Links</b> that comes with this book. Facts were checked in December 2026; some sources were read from "
             "search summaries, and the links file says which. The Where I live maps show where each animal lives <b>in Malaysia</b>. "
             "Real Colours are suggestions: real animals vary.")
    pub = ("© 2026 Little Blooms by Legacy. All rights reserved. You may print copies for your own family or one classroom. "
           "Please do not resell or share the file. Original line art made with the help of digital tools.")
    body = (f'<div class="box" style="padding:12pt 11pt 5pt;background:#fff"><div class="tab">Glossary: big words made easy</div>'
            f'<div style="columns:2;column-gap:14pt">{g}</div></div>'
            f'<div class="box" style="padding:12pt 11pt 6pt;margin-top:12pt;background:#fff;flex:1;min-height:0"><div class="tab">Where our facts come from</div>'
            f'<div style="columns:2;column-gap:12pt;font-size:8.3pt;line-height:1.22">{rows}</div>'
            f'<div style="margin-top:5pt;font-size:9pt;line-height:1.3">{notes}</div></div>'
            f'<div style="margin-top:8pt;font-size:8.5pt;line-height:1.3;color:{SOFT}">{pub}</div>')
    return page("Glossary & Sources", "", body, 49)


def p50():
    feats = [("malayan_tiger", "30 colouring pages", "Big line art of real Malaysian animals"),
             ("western_tarsier", "Wild Facts", "3 true facts on every page, with sources"),
             ("asian_elephant", "Where I live maps", "Peninsula, Sabah or Sarawak?"),
             ("rhinoceros_hornbill", "Puzzles", "Mazes, dot-to-dot, word search, count & I-spy"),
             ("sun_bear", "Science sorts", "Who eats what, day or night, forest layers, records"),
             ("bornean_orangutan", "Passport & certificate", "Stamp 30 animals, become a Junior Ranger")]
    cards = "".join(f'<div class="box" style="padding:7pt;display:flex;gap:7pt;align-items:center;background:#fff;min-height:0">'
                    f'{pic(sl, "width:20mm;height:20mm;flex:none")}<div><b style="font-family:\'Baloo 2\';font-size:13pt;color:{FOREST};line-height:1">{E(t)}</b>'
                    f'<div style="font-size:10.5pt;line-height:1.25">{E(d)}</div></div></div>' for sl, t, d in feats)
    blurb = ("Meet 30 amazing animals from Malaysia's rainforests, from the Malayan tiger and the orangutan to the tiny tarsier "
             "and the popcorn-smelling binturong. Colour each animal, read true Wild Facts and find where it lives on the map.")
    body = f"""<div style="background:{FOREST};border-radius:18px;color:#fff;padding:14pt 18pt;text-align:center;flex:none">
<div style="font-family:'Baloo 2';font-weight:700;font-size:12pt;letter-spacing:2pt;color:{GOLD}">COLOUR · LEARN · EXPLORE</div>
<div style="font-family:'Baloo 2';font-weight:800;font-size:30pt;line-height:1">Rainforest Animals of Malaysia</div></div>
<p class="txt" style="font-size:13.5pt;text-align:center;margin:12pt 6mm 10pt">{E(blurb)}</p>
<div style="font-family:'Baloo 2';font-weight:800;font-size:17pt;color:{FOREST};text-align:center;margin-bottom:8pt">What's inside?</div>
<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,minmax(0,1fr));gap:10pt">{cards}</div>
<div class="box" style="padding:9pt 12pt;margin-top:12pt;text-align:center;background:#fff;flex:none">
<b style="font-family:'Baloo 2';font-size:14pt;color:{FOREST}">50 printable pages · Ages 4–8 · Answer key · A4 + US Letter</b>
<div style="font-size:10.5pt;margin-top:2pt">Print at home or in class, as many times as your family or one classroom needs.</div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:10pt;flex:none">
<div style="font-size:10.5pt;line-height:1.35"><b style="color:{FOREST}">Also in the series:</b><br>Vol. 1 Flowers Coloring Book · Vol. 2 Tropical Fruits of Malaysia</div>
<div style="text-align:right"><div style="font-family:'Baloo 2';font-weight:800;font-size:17pt;color:{FOREST};line-height:1">Little Blooms by Legacy</div>
<div style="font-size:10pt;color:{SOFT}">Vol. 3 · Nurture · Inspire · Grow</div></div></div>"""
    return f'<section class="page" style="padding:12mm 13mm">{body}</section>'


def build():
    import activities
    pages = {2: p2(), 3: p3(), 4: p4(), 49: p49(), 50: p50()}
    pages.update(activities.build(passport(), certificate()))
    return pages


def styles():
    return CSS + EXTRA_CSS


if __name__ == "__main__":
    pages = build()
    out = ROOT / "build" / "extra.html"
    out.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{styles()}</style></head><body>'
                   + "".join(pages[k] for k in sorted(pages)) + "</body></html>")
    print("ok", sorted(pages))
