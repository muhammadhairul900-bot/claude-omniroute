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
             ("Stamp", f"your Rainforest Passport on page 44 after every animal.")]
    rows = "".join(f'<div style="display:flex;gap:14pt;align-items:center;flex:1"><div class="num" style="width:30pt;height:30pt;font-size:16pt">{i}</div>'
                   f'<div style="font-size:17pt"><b style="font-family:\'Baloo 2\';color:{FOREST}">{a}</b> {b}</div></div>'
                   for i, (a, b) in enumerate(steps, 1))
    grown = """<ul style="list-style:none;font-size:11.2pt;line-height:1.4">
<li>• <b>Printing:</b> use the A4 file for A4 paper or the US Letter file for Letter paper. Print at 100% / "Actual size", not "Fit". Pages 1 and 50 are covers: skip them to save ink.</li>
<li>• <b>Wildlife safety:</b> the Kind Explorer Tips teach children to watch wild animals from a distance and never touch or feed them.</li>
<li>• <b>Home and class:</b> try one animal a day. Pages 35–47 are activities, with answers on page 48.</li>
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
def foot_svg(kind):
    k = dict(fill="#fff", stroke=INK, **{"stroke-width": "3"})
    a = " ".join(f'{x}="{y}"' for x, y in k.items())
    shapes = {
        "malayan_tiger": f'<path d="M30 72 Q50 50 70 72 Q78 86 64 90 Q50 84 36 90 Q22 86 30 72Z" {a}/>'
                         + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="9" {a}/>' for x, y in [(24, 48), (40, 36), (60, 36), (76, 48)]),
        "sun_bear": f'<path d="M24 60 Q50 46 76 60 Q80 80 64 86 Q50 82 36 86 Q20 80 24 60Z" {a}/>'
                    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="7" {a}/><path d="M{x} {y - 8} l0 -9" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
                              for x, y in [(20, 46), (34, 38), (50, 35), (66, 38), (80, 46)]),
        "asian_elephant": f'<ellipse cx="50" cy="56" rx="34" ry="32" {a}/>'
                          + "".join(f'<path d="M{x - 6} {y} q6 -9 12 0" {a}/>' for x, y in [(30, 30), (44, 25), (58, 25), (72, 30)]),
        "malayan_tapir": f'<path d="M34 64 Q50 56 66 64 Q70 80 50 84 Q30 80 34 64Z" {a}/>'
                         + "".join(f'<path d="M{x} {y} q-8 -6 -6 -18 q8 -6 14 2 q2 10 -8 16Z" {a}/>' for x, y in [(30, 58), (50, 46), (72, 58)]),
        "rhinoceros_hornbill": f'<path d="M50 62 L50 18 M50 62 L24 32 M50 62 L76 32 M50 62 L50 90" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                               f'<circle cx="50" cy="62" r="7" {a}/>',
        "lesser_mouse_deer": f'<path d="M48 86 Q34 70 38 40 Q44 30 48 40 Z" {a}/><path d="M52 86 Q66 70 62 40 Q56 30 52 40 Z" {a}/>',
    }
    return f'<svg viewBox="0 0 100 100" width="100%" height="100%">{shapes[kind]}</svg>'


def match_page(title, sub, left, right_label, pno, seed, left_html):
    rnd = random.Random(seed)
    right = left[:]
    rnd.shuffle(right)
    letters = "ABCDEFGH"
    key = {s: letters[right.index(s)] for s in left}
    rows = ""
    for i, s in enumerate(left):
        rows += (f'<div style="display:flex;align-items:center;min-height:0">'
                 f'<div class="num">{i + 1}</div>{left_html(s)}'
                 f'<div style="width:12pt;height:12pt;border-radius:50%;border:2px solid {INK};margin-left:6pt;background:#fff"></div><div style="flex:1"></div>'
                 f'<div style="width:12pt;height:12pt;border-radius:50%;border:2px solid {INK};margin-right:8pt;background:#fff"></div>'
                 f'<div style="width:64mm;font-family:\'Baloo 2\';font-weight:700;font-size:16pt;line-height:1.05"><span style="color:{FOREST}">{letters[i]}.</span> '
                 f'{E(right_label(right[i]))}</div></div>')
    body = f'<div style="flex:1;min-height:0;display:grid;grid-template-rows:repeat({len(left)},minmax(0,1fr));gap:6pt">{rows}</div>'
    return page(title, sub, body, pno), key


FEET = ["malayan_tiger", "asian_elephant", "rhinoceros_hornbill", "malayan_tapir", "lesser_mouse_deer", "sun_bear"]


def p35():
    return match_page("Whose Footprint Is This?", "Draw a line from each footprint to the animal that made it.", FEET,
                      lambda s: BY_SLUG[s]["en"], 35, 4,
                      lambda s: f'<div style="width:34mm;height:100%;margin-left:8pt">{foot_svg(s)}</div>')


COLOUR6 = ["malayan_tiger", "rhinoceros_hornbill", "blue_crowned_hanging_parrot", "rajah_brookes_birdwing", "sun_bear", "wallaces_flying_frog"]


def p36():
    cells = ""
    for s in COLOUR6:
        a = BY_SLUG[s]
        dots = "".join(f'<span class="dotsm" style="background:{h}"></span>' for _, h in a["colours"])
        cells += (f'<div class="box" style="padding:7pt;display:flex;flex-direction:column;background:#fff;min-height:0;overflow:hidden">'
                  f'{pic(s, "flex:1 1 0;min-height:0;width:100%")}'
                  f'<div style="display:flex;align-items:center;gap:5pt;margin-top:5pt"><b style="font-family:\'Baloo 2\';font-size:12.5pt;flex:1;line-height:1">{E(a["en"])}</b>'
                  f'{dots}<div class="tick"></div></div></div>')
    body = f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,minmax(0,1fr));gap:11pt">{cells}</div>'
    return page("Animal Colour Challenge", "Colour each animal with its <b>Real Colours</b>, then tick the box.", body, 36)


COUNTS = [("atlas_moth", 5), ("wallaces_flying_frog", 7), ("lesser_mouse_deer", 4), ("orchid_mantis", 6), ("large_flying_fox", 8)]


def p37():
    rows = ""
    for s, k in COUNTS:
        imgs = "".join(pic(s, f"width:{min(27, 128 / k - 1.5):.1f}mm;height:26mm;flex:none;background:#fff") for _ in range(k))
        rows += (f'<div style="display:flex;align-items:center;gap:6pt;flex:1;border-bottom:1.5px dashed #BDBDBD">'
                 f'<b style="font-family:\'Baloo 2\';font-size:13pt;width:30mm;line-height:1.05">{E(BY_SLUG[s]["en"])}</b>'
                 f'<div style="flex:1;display:flex;flex-wrap:nowrap;gap:3pt;padding:4pt 0">{imgs}</div><div class="wb"></div></div>')
    bonus = (f'<div class="box" style="padding:14pt 14pt 10pt;margin-top:12pt;display:flex;align-items:center;gap:10pt;background:#fff">'
             f'<div class="tab">Bonus</div><div style="font-size:13.5pt;flex:1">How many legs do all the mouse-deer have together?</div><div class="wb"></div></div>')
    return page("Count the Rainforest Animals", "Count the pictures in each row. Write the number in the box.",
                f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>{bonus}', 37)


HIDDEN = ["colugo", "western_tarsier", "flying_dragon", "orchid_mantis", "reticulated_python",
          "sunda_slow_loris", "binturong", "great_argus", "malayan_porcupine", "sunda_pangolin"]


def hidden_scene(w=540, h=520, marked=False, seed=9):
    rnd = random.Random(seed)
    spots, out = [], []
    cells = [(c, r) for r in range(3) for c in range(4)]
    rnd.shuffle(cells)
    for s, (c, r) in zip(HIDDEN, cells):
        cw, ch = w / 4, h / 3
        z = rnd.uniform(0.6, 0.8) * min(cw, ch)
        x = c * cw + rnd.uniform(0.05, 0.95) * (cw - z)
        y = r * ch + rnd.uniform(0.05, 0.95) * (ch - z)
        spots.append((x + z / 2, y + z / 2, z))
        u = art(s)
        out.append(f'<image style="mix-blend-mode:multiply" href="{u}" x="{x:.0f}" y="{y:.0f}" width="{z:.0f}" height="{z:.0f}"/>' if u else
                   f'<rect x="{x:.0f}" y="{y:.0f}" width="{z:.0f}" height="{z:.0f}" rx="8" fill="none" stroke="#B9B9B9" stroke-dasharray="5 4"/>'
                   f'<text x="{x + z / 2:.0f}" y="{y + z / 2:.0f}" font-size="11" fill="#9A9A9A" text-anchor="middle" font-family="Andika">{E(BY_SLUG[s]["en"])}</text>')
    leaves, tries = [], 0
    while len(leaves) < 75 and tries < 5000:
        tries += 1
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if any(math.hypot(x - sx, y - sy) < z * 0.45 for sx, sy, z in spots):
            continue
        L, ang = rnd.uniform(28, 54), rnd.uniform(0, 360)
        leaves.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f})">'
                      f'<path d="M0 0 C{L * .3:.0f} {-L * .32:.0f} {L * .75:.0f} {-L * .3:.0f} {L:.0f} 0 C{L * .75:.0f} {L * .3:.0f} {L * .3:.0f} {L * .32:.0f} 0 0z" '
                      f'fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M2 0 L{L - 4:.0f} 0" stroke="{INK}" stroke-width="1.2"/></g>')
    marks = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{z * 0.55:.0f}" fill="none" stroke="#D3302F" stroke-width="6"/>'
                    for x, y, z in spots) if marked else ""
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
            f'{"".join(out)}{"".join(leaves)}{marks}</svg>')


# Food chains (3.1, replaces the old hidden-animals page). Every link is from a source listed on page 49.
CHAINS = [("Fruit", ["rhinoceros_hornbill"]),
          ("Insects", ["sunda_slow_loris", "clouded_leopard"]),
          ("Ants & termites", ["sunda_pangolin"]),
          ("Rats", ["reticulated_python"]),
          ("Insects on flowers", ["orchid_mantis"])]


def food_box(text):
    return (f'<div style="width:34mm;height:24mm;border:2px solid {INK};border-radius:12pt;display:flex;align-items:center;'
            f'justify-content:center;text-align:center;font-family:\'Baloo 2\';font-weight:700;font-size:15pt;line-height:1.05;'
            f'color:{FOREST};background:#fff;flex:none">{E(text)}</div>')


def gap(solved):
    if solved:
        return (f'<svg viewBox="0 0 40 20" style="width:13mm;flex:none"><path d="M3 10 H33 M25 3 L34 10 L25 17" fill="none" '
                f'stroke="#D3302F" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return f'<div style="width:22mm;flex:none;border-bottom:2px dashed #BDBDBD;align-self:center"></div>'


def chain_row(food, animals, solved=False, h="100%"):
    cells = [food_box(food)]
    for s_ in animals:
        cells += [gap(solved), pic(s_, f"width:46mm;height:36mm;flex:none")]
    return f'<div style="display:flex;align-items:center;gap:5pt;min-height:0">{"".join(cells)}</div>'


def p38():
    rows = "".join(f'<div style="display:flex;align-items:center;gap:8pt;min-height:0;border-bottom:1.5px dashed #BDBDBD;padding:4pt 0">'
                   f'<div class="num">{i}</div>{chain_row(f, a)}</div>' for i, (f, a) in enumerate(CHAINS, 1))
    body = (f'<p class="txt">Every animal needs food. A <b>food chain</b> shows who eats what. '
            f'Draw an arrow <b>→</b> on each dotted line. The arrow means <b>"is eaten by"</b>.</p>'
            f'<div style="flex:1;min-height:0;display:grid;grid-template-rows:repeat({len(CHAINS)},minmax(0,1fr))">{rows}</div>'
            + tapi_says("Fruit → hornbill means the fruit is eaten by the hornbill. Then colour the animals!"))
    return page("Rainforest Food Chains", "Who eats what? Draw the arrows.", body, 38)


WORDS = ["TIGER", "TAPIR", "ORANGUTAN", "HORNBILL", "ELEPHANT", "SIAMANG", "PANGOLIN", "KANCIL", "TARSIER", "PYTHON", "COLUGO", "BINTURONG"]
N = 12


def make_grid(seed=21):
    rnd = random.Random(seed)
    while True:
        g, placed, ok = [[None] * N for _ in range(N)], {}, True
        for i, wd in enumerate(sorted(WORDS, key=len, reverse=True)):
            for _ in range(500):
                d = "AD"[i % 2]  # 3.1: half the words go across, half go down
                r, c = (rnd.randrange(N), rnd.randrange(N - len(wd) + 1)) if d == "A" else (rnd.randrange(N - len(wd) + 1), rnd.randrange(N))
                cells = [(r, c + i) if d == "A" else (r + i, c) for i in range(len(wd))]
                if all(g[y][x] in (None, ch) for (y, x), ch in zip(cells, wd)):
                    for (y, x), ch in zip(cells, wd):
                        g[y][x] = ch
                    placed[wd] = cells
                    break
            else:
                ok = False
                break
        if ok:
            for y in range(N):
                for x in range(N):
                    g[y][x] = g[y][x] or rnd.choice("ABCDEGHIKLMNOPRSTUW")
            return g, placed


GRID, PLACED = make_grid()


def grid_svg(size, solved=False):
    cell = size / N
    hl = ""
    if solved:
        for cells in PLACED.values():
            (y0, x0), (y1, x1) = cells[0], cells[-1]
            hl += (f'<rect x="{x0 * cell + 3:.1f}" y="{y0 * cell + 3:.1f}" width="{(x1 - x0 + 1) * cell - 6:.1f}" height="{(y1 - y0 + 1) * cell - 6:.1f}" '
                   f'rx="{cell / 2 - 3:.1f}" fill="none" stroke="#D3302F" stroke-width="{cell * .09:.1f}"/>')
    txt = "".join(f'<text x="{(x + .5) * cell:.1f}" y="{(y + .5) * cell:.1f}" dy=".36em" text-anchor="middle" font-family="Andika" '
                  f'font-weight="700" font-size="{cell * .58:.1f}">{GRID[y][x]}</text>' for y in range(N) for x in range(N))
    return (f'<svg viewBox="0 0 {size} {size}" width="100%" height="100%" style="display:block">'
            f'<rect x="1" y="1" width="{size - 2}" height="{size - 2}" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/>{txt}{hl}</svg>')


def p39():
    words = "".join(f'<div style="display:flex;align-items:center;gap:6pt;font-size:12.5pt;width:25%;margin-bottom:5pt">'
                    f'<div class="tick" style="width:15pt;height:15pt"></div>{w}</div>' for w in WORDS)
    body = (f'<div style="flex:1;min-height:0;display:flex;justify-content:center;align-items:center">'
            f'<div style="height:100%;max-height:160mm;aspect-ratio:1">{grid_svg(600)}</div></div>'
            f'<div style="display:flex;flex-wrap:wrap;margin-top:10pt">{words}</div>')
    return page("Rainforest Word Search", "Find the 12 animal names. They go <b>across →</b> or <b>down ↓</b>.", body, 39)


M40 = ["bornean_orangutan", "sun_bear", "asian_elephant", "sunda_pangolin", "lesser_mouse_deer", "large_flying_fox", "rhinoceros_hornbill"]


def p40():
    return match_page("Match the Malay Names", "Draw a line from each animal to its <b>Malay name</b>.", M40,
                      lambda s: BY_SLUG[s]["ms"].split(" /")[0], 40, 8,
                      lambda s: pic(s, "width:44mm;height:100%;margin-left:6pt"))


WHERE41 = ["proboscis_monkey", "malayan_tiger", "sun_bear", "bornean_orangutan", "siamang", "western_tarsier",
           "reticulated_python", "dusky_leaf_monkey", "rajah_brookes_birdwing", "gaur"]


def p41():
    hdr = "".join(f'<div style="width:27mm;text-align:center;display:flex;flex-direction:column;align-items:center">'
                  f'<div style="width:27mm;height:17.5mm;flex:none">{map_svg(r)}</div>'
                  f'<div style="font-size:9.5pt;line-height:1.05;height:2.2em">{w}</div></div>'
                  for r, w in [("peninsula", "Peninsula only"), ("borneo", "Sabah & Sarawak only"), ("both", "Both")])
    rows = "".join(f'<div style="display:flex;align-items:center;flex:1;border-bottom:1.5px dashed #BDBDBD">'
                   f'<div style="flex:1;font-size:14pt"><b style="font-family:\'Baloo 2\'">{E(BY_SLUG[s]["en"])}</b></div>'
                   + "".join('<div style="width:27mm;display:flex;justify-content:center"><div class="tick" style="width:22pt;height:22pt"></div></div>' for _ in range(3))
                   + "</div>" for s in WHERE41)
    body = (f'<div style="display:flex;align-items:flex-end;margin-bottom:4pt"><div style="flex:1"></div>{hdr}</div>'
            f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>'
            + tapi_says("Stuck? Look at the Where I live map on each animal's page."))
    return page("Where Do I Live?", "Tick one box for each animal: where does it live in Malaysia?", body, 41)


# --- Creative ----------------------------------------------------------------
def p42():
    qs = ["My favourite rainforest animal is", "It lives in", "It eats", "Its colours are", "I like it because"]
    lines = "".join(f'<div class="line"><b>{E(q)}:</b></div>' for q in qs)
    return page("My Favourite Rainforest Animal", "",
                f'<div class="box" style="flex:1;background:#fff;margin-top:12pt"><div class="tab">{BRUSH} Draw your favourite animal</div></div><div style="margin-top:6pt">{lines}</div>', 42)


def p43():
    layers = [("EMERGENT LAYER", "The tallest trees poke out above the rest.", 70),
              ("CANOPY", "A thick roof of leaves, full of fruit and flowers.", 220),
              ("UNDERSTOREY", "Shady and quiet, with young trees and vines.", 380),
              ("FOREST FLOOR", "Dark and damp, covered in fallen leaves.", 520)]
    lab = "".join(f'<text x="14" y="{y}" font-family="\'Baloo 2\'" font-weight="800" font-size="19" fill="{FOREST}">{t}</text>'
                  f'<text x="14" y="{y + 22}" font-family="Andika" font-size="15" fill="{INK}">{E(d)}</text>' for t, d, y in layers)
    seps = "".join(f'<path d="M10 {y} H590" stroke="{FOREST}" stroke-width="1.5" stroke-dasharray="7 6"/>' for y in (150, 315, 470))
    tree = lambda x, top, w: (f'<path d="M{x} 600 V{top}" stroke="{INK}" stroke-width="3"/>'
                              f'<path d="M{x - w} {top} q{w} -{w * .8:.0f} {2 * w} 0 q-{w} {w * .5:.0f} -{2 * w} 0z" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    trees = (tree(510, 70, 70) + tree(400, 210, 55) + tree(540, 230, 35) + tree(455, 400, 30)
             + f'<path d="M10 600 Q150 585 300 598 T590 594" fill="none" stroke="{INK}" stroke-width="3"/>')
    svg = (f'<svg viewBox="0 0 600 610" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">'
           f'<rect x="1" y="1" width="598" height="608" rx="16" fill="#fff" stroke="{INK}" stroke-width="2.5"/>{seps}{trees}{lab}</svg>')
    body = (f'<p class="txt">A rainforest has <b>layers</b>, like a tall building. Draw at least <b>5 animals</b> from this book where they like to be. '
            f'Who climbs high? Who stays on the ground?</p><div style="flex:1;min-height:0">{svg}</div>')
    return page("Design Your Own Rainforest", "", body, 43)


def p44():
    cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-start;text-align:center;padding-top:2pt">'
                    f'<div style="width:20mm;height:20mm;border-radius:50%;border:2px dashed {FOREST};background:#fff"></div>'
                    f'<div style="font-family:\'Baloo 2\';font-weight:700;font-size:9.5pt;margin-top:2pt;line-height:1;height:2em;display:flex;align-items:flex-start">{E(a["en"])}</div>'
                    f'<div style="font-size:8pt;color:{SOFT}">page {a["n"] + 4}</div></div>' for a in ANIMALS)
    body = f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(6,1fr);gap:3pt">{cells}</div>'
    return page("My Rainforest Passport", "Finished an animal page? Draw a stamp or a tick in its circle!", body, 44)


MISSION = ["Visit a park, zoo or nature centre with a grown-up.", "Listen outside and name 3 animal sounds.",
           "Find an animal footprint or track.", "Spot a bird and draw it.", "Find a lizard, frog or insect. Look, don't touch!",
           "Help a grown-up pick up rubbish outdoors.", "Plant a seed or water a plant.", "Switch off lights you are not using.",
           "Teach a friend one Wild Fact.", "Complete your Rainforest Passport."]


def p45():
    rows = "".join(f'<div style="display:flex;align-items:center;gap:12pt;flex:1;border-bottom:1.5px dashed #BDBDBD">'
                   f'<div class="num">{i}</div><div style="font-size:14.5pt;flex:1">{E(m)}</div><div class="tick" style="width:24pt;height:24pt"></div></div>'
                   for i, m in enumerate(MISSION, 1))
    return page("Junior Ranger Mission", "Finish all 10 missions to become a Junior Rainforest Ranger!",
                f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>', 45)


def p46():
    corners = [("rhinoceros_hornbill", 30, 30), ("malayan_tapir", 646, 30), ("sun_bear", 30, 806), ("proboscis_monkey", 646, 806)]
    border = "".join(f'<image style="mix-blend-mode:multiply" href="{art(s)}" x="{x}" y="{y}" width="124" height="124"/>' for s, x, y in corners if art(s))
    paws = "".join(f'<g transform="translate({x} {y}) scale(2.2)">{PAW[PAW.index(">") + 1:-6]}</g>' for x, y in [(330, 600), (382, 612), (434, 600)])
    svg = f"""<svg viewBox="0 0 800 960" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">
<rect x="6" y="6" width="788" height="948" rx="26" fill="#fff" stroke="{FOREST}" stroke-width="5"/>
<rect x="22" y="22" width="756" height="916" rx="18" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 7"/>
{border}
<text x="400" y="230" text-anchor="middle" font-family="'Baloo 2'" font-weight="800" font-size="66" fill="{FOREST}">CERTIFICATE</text>
<text x="400" y="282" text-anchor="middle" font-family="'Baloo 2'" font-weight="700" font-size="32" fill="{INK}">Junior Rainforest Ranger</text>
<text x="400" y="370" text-anchor="middle" font-family="Andika" font-size="26">This certifies that</text>
<line x1="150" y1="450" x2="650" y2="450" stroke="{INK}" stroke-width="2.5"/>
<text x="400" y="510" text-anchor="middle" font-family="Andika" font-size="25">has met all 30 rainforest animals of Malaysia</text>
<text x="400" y="546" text-anchor="middle" font-family="Andika" font-size="25">and promises to be a kind explorer!</text>
{paws}
<line x1="110" y1="720" x2="350" y2="720" stroke="{INK}" stroke-width="2"/><text x="230" y="752" text-anchor="middle" font-family="Andika" font-size="20">Date</text>
<line x1="450" y1="720" x2="690" y2="720" stroke="{INK}" stroke-width="2"/><text x="570" y="752" text-anchor="middle" font-family="Andika" font-size="20">Parent / teacher</text>
</svg>"""
    return page("", "", f'<div style="flex:1;min-height:0">{svg}</div>', 46)


QUIZ = [("Which baby animal is born with stripes and spots, like a little watermelon?", "Malayan tapir", "malayan_tapir"),
        ("Where in Malaysia do proboscis monkeys live?", "Sabah and Sarawak", "proboscis_monkey"),
        ("Which bird sleeps hanging upside down, like a bat?", "blue-crowned hanging parrot", "blue_crowned_hanging_parrot"),
        ("Which animal smells like buttered popcorn?", "binturong", "binturong"),
        ("Pangolin scales are made of the same stuff as your …?", "fingernails (keratin)", "sunda_pangolin"),
        ("What is the smallest bear in the world?", "sun bear", "sun_bear"),
        ("What is Malaysia's national butterfly?", "Rajah Brooke's birdwing", "rajah_brookes_birdwing"),
        ("Which gibbon is the biggest?", "siamang", "siamang"),
        ("What colour are baby dusky leaf monkeys when they are born?", "bright orange", "dusky_leaf_monkey"),
        ("Which is the longest snake in the world?", "reticulated python", "reticulated_python")]


def p47():
    rows = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
                   f'<div style="display:flex;gap:10pt;align-items:center"><div class="num">{i}</div><div style="font-size:13pt">{E(q)}</div></div>'
                   f'<div style="border-bottom:1.6px solid {INK};margin:12pt 0 0 33pt"></div></div>' for i, (q, _, _) in enumerate(QUIZ, 1))
    return page("Rainforest Quiz", "Ten questions for a Junior Ranger.",
                f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>' + tapi_says("Every answer is on an animal page. Look back if you need help!"), 47)


def p48(key35, key40):
    def block(t, inner, extra=""):
        return f'<div class="box" style="padding:15pt 10pt 7pt;background:#fff;{extra}"><div class="tab">{t}</div>{inner}</div>'
    small = "font-size:10.3pt;line-height:1.35"
    k35 = " · ".join(f"{i}–{key35[s]}" for i, s in enumerate(FEET, 1))
    k40 = " · ".join(f"{i}–{key40[s]}" for i, s in enumerate(M40, 1))
    cnt = " · ".join(f"{BY_SLUG[s]['en']} {k}" for s, k in COUNTS) + f" · Bonus: {4 * 4} legs"
    where = {"peninsula": "Peninsula", "borneo": "Sabah & Sarawak", "both": "Both"}
    k41 = " · ".join(f"{BY_SLUG[s]['en']}: {where[BY_SLUG[s]['range']]}" for s in WHERE41)
    quiz = "".join(f"<div>{i}. {E(a)} (page {PAGE_OF[s]})</div>" for i, (_, a, s) in enumerate(QUIZ, 1))
    body = f"""
<div style="display:grid;grid-template-columns:1fr 1fr;gap:13pt 12pt;flex:none">
  {block("Page 35 · Footprints", f'<div style="{small}">{k35}</div>')}
  {block("Page 40 · Malay names", f'<div style="{small}">{k40}</div>')}
  {block("Page 37 · Count", f'<div style="{small}">{cnt}</div>', "grid-column:1/3")}
  {block("Page 41 · Where do I live?", f'<div style="{small}">{k41}</div>', "grid-column:1/3")}
</div>
<div style="display:flex;gap:12pt;flex:1;min-height:0;margin-top:13pt">
  {block("Page 38 · Food chains", f'<div style="{small}">' + "".join(f"<div>{i}. {E(f)} → " + " → ".join(E(BY_SLUG[x]['en']) for x in a) + "</div>" for i, (f, a) in enumerate(CHAINS, 1)) + '<div style="margin-top:5pt">Each arrow means "is eaten by".</div></div>', "flex:1")}
  {block("Page 39 · Word search", f'<div style="height:82mm;display:flex;justify-content:center"><div style="height:100%;aspect-ratio:1">{grid_svg(600, solved=True)}</div></div>', "flex:1")}
</div>
{block("Page 47 · Quiz", f'<div style="{small};columns:2;column-gap:14pt">{quiz}</div>', "margin-top:13pt")}"""
    return page("Answer Key", "", body, 48)


GLOSSARY = [("Habitat", "The natural home of an animal."), ("Rainforest", "A thick forest where it is warm and rains a lot."),
            ("Canopy", "The 'roof' of leaves at the top of the forest."), ("Nocturnal", "Awake at night and asleep in the day."),
            ("Mammal", "An animal with hair or fur that feeds its babies milk."), ("Primate", "Monkeys, apes, lorises and tarsiers."),
            ("Reptile", "An animal with scaly skin, like snakes and lizards."), ("Venom", "A harmful juice some animals use to protect themselves."),
            ("Glide", "To float through the air without flapping."), ("Endangered", "At risk of disappearing from the wild forever.")]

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
             ("rhinoceros_hornbill", "Puzzles & food chains", "Footprints, word search, counting, quiz"),
             ("sun_bear", "Passport & missions", "Stamp 30 animals, finish 10 ranger missions"),
             ("bornean_orangutan", "Certificate", "Become a Junior Rainforest Ranger")]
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
<b style="font-family:'Baloo 2';font-size:14pt;color:{FOREST}">50 printable pages · Ages 4–8 · Instant PDF download · A4 + US Letter</b>
<div style="font-size:10.5pt;margin-top:2pt">Print at home or in class, as many times as your family or one classroom needs.</div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:10pt;flex:none">
<div style="font-size:10.5pt;line-height:1.35"><b style="color:{FOREST}">Also in the series:</b><br>Vol. 1 Flowers Coloring Book · Vol. 2 Tropical Fruits of Malaysia</div>
<div style="text-align:right"><div style="font-family:'Baloo 2';font-weight:800;font-size:17pt;color:{FOREST};line-height:1">Little Blooms by Legacy</div>
<div style="font-size:10pt;color:{SOFT}">Vol. 3 · Nurture · Inspire · Grow</div></div></div>"""
    return f'<section class="page" style="padding:12mm 13mm">{body}</section>'


def build():
    s35, key35 = p35()
    s40, key40 = p40()
    return {2: p2(), 3: p3(), 4: p4(), 35: s35, 36: p36(), 37: p37(), 38: p38(), 39: p39(), 40: s40, 41: p41(),
            42: p42(), 43: p43(), 44: p44(), 45: p45(), 46: p46(), 47: p47(), 48: p48(key35, key40), 49: p49(), 50: p50()}


def styles():
    return CSS + EXTRA_CSS


if __name__ == "__main__":
    pages = build()
    out = ROOT / "build" / "extra.html"
    out.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{styles()}</style></head><body>'
                   + "".join(pages[k] for k in sorted(pages)) + "</body></html>")
    print("ok", sorted(pages))
