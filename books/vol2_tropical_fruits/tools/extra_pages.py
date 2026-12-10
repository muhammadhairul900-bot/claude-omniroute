"""Vol. 2 non-fruit pages: opening (2-4), activities (35-40), creative (41-45), quiz (46-47), reference (48-50).

Uses the fruit line art in art/canva/ and the shared design system in layout.py.
Page 1 (full-colour cover) is built separately once its colour art exists.
"""
import html
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data"))
from layout import CSS, INK, JUNGLE, MANGO, SOFT, IVORY, SAGE, SAND, PEACH, LENS, BRUSH, LEAF, vine_svg, guide_svg  # noqa: E402
from fruits import FRUITS  # noqa: E402

E = html.escape
BY = {f["en"]: f for f in FRUITS}
PAGE_OF = {f["en"]: 5 + i for i, f in enumerate(FRUITS)}


def art(name):
    return f"../art/canva/{name.lower().replace(' ', '_')}.png"


EXTRA_CSS = f"""
.ptitle {{ color:{JUNGLE}; font-family:'Baloo 2'; font-weight:800; font-size:34pt; line-height:1; }}
.psub {{ font-size:13pt; margin-top:4pt; color:{INK}; }}
.psub b {{ color:{JUNGLE}; }}
.body {{ flex:1 1 auto; min-height:0; display:flex; flex-direction:column; margin-top:8pt; }}
.box {{ border:1.6px solid {JUNGLE}; border-radius:16px; position:relative; }}
.box .tab {{ position:absolute; top:-11pt; left:14pt; background:{IVORY}; border:1.6px solid {JUNGLE}; border-radius:10pt; padding:0 8pt; font-family:'Baloo 2';
            font-weight:700; font-size:13pt; color:{JUNGLE}; display:flex; gap:4pt; align-items:center; }}
.line {{ border-bottom:1.6px solid {INK}; height:30pt; display:flex; align-items:flex-end; gap:8pt; font-size:13pt; padding-bottom:3pt; }}
.line b {{ font-family:'Baloo 2'; color:{JUNGLE}; font-size:14pt; white-space:nowrap; }}
.thumb {{ display:flex; align-items:center; justify-content:center; }}
.thumb img {{ max-width:100%; max-height:100%; object-fit:contain; mix-blend-mode:multiply; }}
.num {{ width:24pt; height:24pt; border-radius:50%; border:2px solid {INK}; display:flex; align-items:center; justify-content:center;
        font-family:'Baloo 2'; font-weight:800; font-size:13pt; flex:none; }}
.dotsm {{ width:14pt; height:14pt; border-radius:50%; border:1.5px solid {INK}; display:inline-block; }}
.tick {{ width:20pt; height:20pt; border:2px solid {INK}; border-radius:5pt; flex:none; }}
.wb {{ width:44pt; height:34pt; border:2px solid {INK}; border-radius:8pt; flex:none; }}
p.txt {{ font-size:13pt; line-height:1.45; margin-bottom:8pt; }}
"""


def page(title, sub, body, pno, foot=True):
    footer = (f'<div class="foot"><div>Colour · Learn · Explore</div>'
              f'<div>Little Blooms by Legacy · Tropical Fruits of Malaysia · Vol. 2 &nbsp; <span class="pno">{pno}</span></div></div>'
              if foot else "")
    head = (f'<div class="ptitle">{title}</div>' + (f'<div class="psub">{sub}</div>' if sub else "") + vine_svg()) if title else ""
    return f'<section class="page">{head}<div class="body">{body}</div>{footer}</section>'


# --- Mascot: Manggi the mangosteen (original, outline only) -----------------
def manggi(size_in=1.6, glass=True):
    g = ('<circle cx="150" cy="128" r="17" fill="#F7F2E5" stroke="#1B1B1B" stroke-width="4"/>'
         '<path d="M138 140 L118 162" stroke="#1B1B1B" stroke-width="7" stroke-linecap="round"/>'
         '<path d="M112 120 Q122 134 132 138" fill="none" stroke="#1B1B1B" stroke-width="4" stroke-linecap="round"/>') if glass else ""
    return f"""<svg width="{size_in}in" height="{size_in}in" viewBox="0 0 180 180">
  <circle cx="86" cy="104" r="58" fill="{IVORY}" stroke="#1B1B1B" stroke-width="4"/>
  <path d="M60 58 Q86 30 112 58 Q100 50 86 54 Q72 50 60 58z" fill="{IVORY}" stroke="#1B1B1B" stroke-width="3.5"/>
  <path d="M86 52c-22-14-40-6-46 6 16 4 32 2 46-6zM86 52c22-14 40-6 46 6-16 4-32 2-46-6z" fill="{IVORY}" stroke="#1B1B1B" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M86 52c-8-16-2-30 10-36 2 14-2 26-10 36z" fill="{IVORY}" stroke="#1B1B1B" stroke-width="3.5"/>
  <path d="M30 60 Q86 20 142 60" fill="none" stroke="#1B1B1B" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="68" cy="98" rx="6" ry="8" fill="#1B1B1B"/><ellipse cx="104" cy="98" rx="6" ry="8" fill="#1B1B1B"/>
  <circle cx="70" cy="95" r="2" fill="{IVORY}"/><circle cx="106" cy="95" r="2" fill="{IVORY}"/>
  <path d="M70 118 Q86 132 102 118" fill="none" stroke="#1B1B1B" stroke-width="4" stroke-linecap="round"/>
  <ellipse cx="56" cy="114" rx="7" ry="4" fill="none" stroke="#1B1B1B" stroke-width="2"/>
  <ellipse cx="116" cy="114" rx="7" ry="4" fill="none" stroke="#1B1B1B" stroke-width="2"/>
  <path d="M30 112 Q16 122 22 136" fill="none" stroke="#1B1B1B" stroke-width="4" stroke-linecap="round"/>
  <path d="M70 160 l-6 14 M102 160 l6 14" stroke="#1B1B1B" stroke-width="4" stroke-linecap="round"/>
  {g}
</svg>"""


def manggi_says(text, size_in=1.05):
    """Recurring mascot moment: Manggi with a short speech bubble."""
    return (f'<div style="display:flex;align-items:center;gap:8pt;flex:none">{manggi(size_in, glass=False)}'
            f'<div style="border:2px solid {INK};border-radius:14px;padding:6pt 11pt;font-size:12pt;position:relative;max-width:5.2in">'
            f'<b style="font-family:\'Baloo 2\';color:{JUNGLE}">Manggi says:</b> {text}</div></div>')


# --- Opening pages -----------------------------------------------------------
def p2():
    body = f"""
<div style="display:flex;gap:16pt;align-items:center">
  <div style="flex:1">
    <div class="line"><b>Name:</b></div><div class="line"><b>Age:</b></div><div class="line"><b>Date started:</b></div>
  </div>
  <div style="text-align:center">{manggi(1.9)}<div style="font-family:'Baloo 2';font-weight:700;font-size:12pt;color:{JUNGLE}">Hi! I'm Manggi.</div></div>
</div>
<div class="box" style="flex:1;margin-top:22pt"><div class="tab">{BRUSH} Draw yourself as a fruit explorer!</div></div>"""
    return page("This Book Belongs To", "", body, 2)


def p3():
    steps = [("Colour", "the big picture with any colours you like."),
             ("Read", "“Did You Know?” to learn amazing facts."),
             ("Look", "at “Real Colours” for colours to try. Real fruits can vary!"),
             ("Trace", "the fruit's name on the dotted letters."),
             ("Stamp", "your Fruit Passport on page 43 after every fruit.")]
    rows = "".join(f'<div style="display:flex;gap:12pt;align-items:center;margin-bottom:22pt"><div class="num">{i}</div>'
                   f'<div style="font-size:16pt"><b style="font-family:\'Baloo 2\';color:{JUNGLE};font-size:16pt">{a}</b> {E(b)}</div></div>'
                   for i, (a, b) in enumerate(steps, 1))
    grown = """<ul style="list-style:none;font-size:11.5pt;line-height:1.4">
<li>• <b>Printing:</b> print one page at a time at 100% scale (actual size) on plain white paper.</li>
<li>• <b>Safety:</b> some seeds and saps in this book are not safe to eat. Always taste new fruit with a grown-up.</li>
<li>• <b>Home and class:</b> try one fruit a day as a 30-day challenge. Pages 35–47 are activities with an answer key on page 47.</li>
<li>• <b>Facts:</b> our sources are listed on page 49. Green <b>Malaysian Heritage Facts</b> share local food and names.</li>
<li>• <b>Licence:</b> print as many copies as you need for your own family or one classroom.</li></ul>"""
    body = f"""
<div style="display:flex;gap:10pt;align-items:center;margin-top:18pt;flex:1">
  <div style="flex:1">{rows}</div>{manggi(2.2)}
</div>
<div class="box" style="padding:18pt 16pt 12pt;background:{SAGE}"><div class="tab">For grown-ups</div>{grown}</div>
<div style="margin-top:12pt;font-size:11pt;color:{SOFT}">Look for the badge on each fruit page: <b style="color:{INK}">NATIVE</b> fruits first grew wild in Malaysia (Peninsular Malaysia or Borneo).
<b style="color:{INK}">TRAVELLER</b> fruits first grew somewhere else and now grow in Malaysia.</div>"""
    return page("How To Use This Book", "", body, 3)


def p4():
    native = sum(f["status"].startswith("Native") for f in FRUITS)
    txt = (f"Malaysia is warm and rainy all year, so many delicious fruits grow here. "
           f"Some fruits grew in our forests first. Others travelled from faraway places like America and Africa, "
           f"and now they grow here too. In this book, {native} fruits are <b>Native</b> and {30 - native} are <b>Travellers</b>. "
           f"Look for the badge on each page!")
    pics = "".join(f'<div class="thumb" style="flex:1;height:100%">'
                   f'<img src="{art(n)}"></div>' for n in ("Coconut", "Durian", "Banana"))
    body = f"""<p class="txt" style="font-size:14.5pt">{txt}</p>
{manggi_says("Hi! I am Manggi the mangosteen. I will be your guide in this book.")}
<div class="box" style="flex:1;display:flex;gap:6pt;padding:14pt 10pt;margin-top:8pt"><div class="tab">{BRUSH} Colour the fruit trees</div>{pics}</div>"""
    return page("Hello From Malaysia!", "", body, 4)


# --- Activities --------------------------------------------------------------
def match_page(title, sub, names, label, pno, seed):
    rnd = random.Random(seed)
    right = names[:]
    rnd.shuffle(right)
    letters = "ABCDEFGH"
    key = {n: letters[right.index(n)] for n in names}
    rows = ""
    for i, n in enumerate(names):
        rows += (f'<div style="display:flex;align-items:center;min-height:0">'
                 f'<div class="num">{i + 1}</div><div class="thumb" style="width:1.35in;height:100%;margin-left:6pt"><img src="{art(n)}"></div>'
                 f'<div style="width:12pt;height:12pt;border-radius:50%;border:2px solid {INK};margin-left:6pt"></div>'
                 f'<div style="flex:1"></div>'
                 f'<div style="width:12pt;height:12pt;border-radius:50%;border:2px solid {INK};margin-right:8pt"></div>'
                 f'<div style="width:2.3in;font-family:\'Baloo 2\';font-weight:700;font-size:17pt"><span style="color:{JUNGLE}">{letters[i]}.</span> {E(label(right[i]))}</div></div>')
    body = f'<div style="flex:1;min-height:0;display:grid;grid-template-rows:repeat(8,minmax(0,1fr));gap:4pt">{rows}</div>'
    return page(title, sub, body, pno), key


def p36():
    names = ["Rambutan", "Pineapple", "Watermelon", "Banana", "Mangosteen", "Snake Fruit"]
    cells = ""
    for n in names:
        dots = "".join(f'<span class="dotsm" style="background:{h}" title="{E(c)}"></span>' for c, h in BY[n]["colours"])
        cells += (f'<div class="box" style="padding:8pt;display:flex;flex-direction:column;align-items:center">'
                  f'<div class="thumb" style="height:2.05in;width:100%"><img src="{art(n)}"></div>'
                  f'<div style="display:flex;align-items:center;gap:6pt;margin-top:6pt;width:100%">'
                  f'<b style="font-family:\'Baloo 2\';font-size:14pt;flex:1">{E(n)}</b>{dots}<div class="tick"></div></div></div>')
    body = f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:12pt">{cells}</div>'
    return page("Fruit Colour Challenge", "Colour each fruit with its <b>Real Colours</b>, then tick the box ✓", body, 36)


COUNTS = [("Rambutan", 6), ("Starfruit", 4), ("Mangosteen", 5), ("Banana", 8), ("Dabai", 9)]


def p37():
    rows = ""
    for n, k in COUNTS:
        imgs = "".join(f'<div class="thumb" style="width:0.56in;height:0.56in"><img src="{art(n)}"></div>' for _ in range(k))
        rows += (f'<div style="display:flex;align-items:center;gap:6pt;flex:1;border-bottom:1.5px dashed #BDBDBD">'
                 f'<b style="font-family:\'Baloo 2\';font-size:14pt;width:1.15in">{E(n)}</b>'
                 f'<div style="flex:1;display:flex;flex-wrap:wrap;gap:2pt">{imgs}</div><div class="wb"></div></div>')
    bonus = (f'<div class="box" style="padding:14pt 14pt 10pt;margin-top:12pt;display:flex;align-items:center;gap:10pt">'
             f'<div class="tab">Bonus</div><div style="font-size:14pt;flex:1">How many points does a starfruit slice have?</div><div class="wb"></div></div>')
    body = f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>{bonus}'
    return page("Count the Fruits", "Count the pictures (not the fruits inside them) in each row. Write the number in the box.", body, 37)


HIDDEN = ["Durian", "Rambutan", "Mangosteen", "Banana", "Papaya", "Pineapple", "Coconut", "Starfruit", "Ciku", "Snake Fruit"]


def hidden_scene(w=540, h=500, marked=False, seed=7):
    rnd = random.Random(seed)
    spots, out = [], []
    cols, rows = 4, 3
    cells = [(c, r) for r in range(rows) for c in range(cols)]
    rnd.shuffle(cells)
    for n, (c, r) in zip(HIDDEN, cells):
        cw, ch = w / cols, h / rows
        s = rnd.uniform(0.55, 0.75) * min(cw, ch)
        x = c * cw + rnd.uniform(0.05, 0.95) * (cw - s)
        y = r * ch + rnd.uniform(0.05, 0.95) * (ch - s)
        a = rnd.choice([-25, -12, 0, 12, 25])
        spots.append((x + s / 2, y + s / 2, s))
        out.append(f'<image style="mix-blend-mode:multiply" href="{art(n)}" x="{x:.0f}" y="{y:.0f}" width="{s:.0f}" height="{s:.0f}" '
                   f'transform="rotate({a} {x + s / 2:.0f} {y + s / 2:.0f})"/>')
    leaves = []
    tries = 0
    while len(leaves) < 70 and tries < 4000:
        tries += 1
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if any(math.hypot(x - sx, y - sy) < s * 0.42 for sx, sy, s in spots):
            continue
        L = rnd.uniform(28, 52)
        a = rnd.uniform(0, 360)
        leaves.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">'
                      f'<path d="M0 0 C{L * .3:.0f} {-L * .32:.0f} {L * .75:.0f} {-L * .3:.0f} {L:.0f} 0 C{L * .75:.0f} {L * .3:.0f} {L * .3:.0f} {L * .32:.0f} 0 0z" '
                      f'fill="{IVORY}" stroke="#1B1B1B" stroke-width="2"/><path d="M2 0 L{L - 4:.0f} 0" stroke="#1B1B1B" stroke-width="1.2"/></g>')
    marks = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s * 0.55:.0f}" fill="none" stroke="#D3302F" stroke-width="6"/>'
                    for x, y, s in spots) if marked else ""
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{IVORY}" stroke="#1B1B1B" stroke-width="2.5"/>'
            f'{"".join(out)}{"".join(leaves)}{marks}</svg>')


def p38():
    lst = "".join(f'<div style="display:flex;align-items:center;gap:6pt;font-size:13pt;width:20%;margin-bottom:5pt"><div class="tick" style="width:15pt;height:15pt"></div>{E(n)}</div>' for n in HIDDEN)
    body = (f'<div style="flex:1;min-height:0">{hidden_scene()}</div>'
            f'<div style="display:flex;flex-wrap:wrap;margin-top:10pt">{lst}</div>')
    return page("Find the Hidden Fruits", "10 fruits are hiding in the jungle. Find each one and tick it on the list.", body, 38)


WORDS = ["DURIAN", "RAMBUTAN", "MANGOSTEEN", "LANGSAT", "DUKU", "PAPAYA", "MANGO", "GUAVA", "COCONUT", "POMELO", "DABAI", "TARAP"]
N = 12


def make_grid(seed=11):
    rnd = random.Random(seed)
    while True:
        g = [[None] * N for _ in range(N)]
        placed = {}
        ok = True
        for wd in sorted(WORDS, key=len, reverse=True):
            for _ in range(400):
                d = rnd.choice("AD")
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
            fill = "ABCDEGHIKLMNOPRSTUY"
            for y in range(N):
                for x in range(N):
                    g[y][x] = g[y][x] or rnd.choice(fill)
            return g, placed


GRID, PLACED = make_grid()


def grid_svg(size, solved=False):
    cell = size / N
    hl = ""
    if solved:
        for cells in PLACED.values():
            (y0, x0), (y1, x1) = cells[0], cells[-1]
            hl += (f'<rect x="{x0 * cell + 3:.1f}" y="{y0 * cell + 3:.1f}" width="{(x1 - x0 + 1) * cell - 6:.1f}" '
                   f'height="{(y1 - y0 + 1) * cell - 6:.1f}" rx="{cell / 2 - 3:.1f}" fill="none" stroke="#D3302F" stroke-width="{cell * .09:.1f}"/>')
    txt = "".join(f'<text x="{(x + .5) * cell:.1f}" y="{(y + .5) * cell:.1f}" dy=".36em" text-anchor="middle" '
                  f'font-family="Andika" font-weight="700" font-size="{cell * .58:.1f}">{GRID[y][x]}</text>'
                  for y in range(N) for x in range(N))
    return (f'<svg viewBox="0 0 {size} {size}" width="100%" height="100%" style="display:block">'
            f'<rect x="1" y="1" width="{size - 2}" height="{size - 2}" rx="12" fill="{IVORY}" stroke="#1B1B1B" stroke-width="2.5"/>{txt}{hl}</svg>')


def p39():
    words = "".join(f'<div style="display:flex;align-items:center;gap:6pt;font-size:13pt;width:25%;margin-bottom:5pt"><div class="tick" style="width:15pt;height:15pt"></div>{w}</div>' for w in WORDS)
    body = (f'<div style="flex:1;min-height:0;display:flex;justify-content:center">'
            f'<div style="height:100%;aspect-ratio:1">{grid_svg(600)}</div></div>'
            f'<div style="display:flex;flex-wrap:wrap;margin-top:10pt">{words}</div>')
    return page("Fruit Word Search", "Find the 12 fruit names. They go <b>across →</b> or <b>down ↓</b>.", body, 39)


# --- Creative ----------------------------------------------------------------
def p41():
    qs = ["My favourite fruit is", "Its colours are", "It tastes (sweet / sour / creamy)", "I ate it at", "I like it because"]
    lines = "".join(f'<div class="line"><b>{E(q)}:</b></div>' for q in qs)
    body = f'<div class="box" style="flex:1"><div class="tab">{BRUSH} Draw your favourite fruit</div></div><div style="margin-top:8pt">{lines}</div>'
    return page("My Favourite Malaysian Fruit", "", body, 41)


def p42():
    scene = f"""<svg viewBox="0 0 600 560" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">
<rect x="1" y="1" width="598" height="558" rx="16" fill="{IVORY}" stroke="{INK}" stroke-width="2.5"/>
<circle cx="520" cy="80" r="38" fill="{IVORY}" stroke="{INK}" stroke-width="3"/>
{''.join(f'<path d="M{520 + 50 * math.cos(a):.0f} {80 + 50 * math.sin(a):.0f} L{520 + 66 * math.cos(a):.0f} {80 + 66 * math.sin(a):.0f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])}
<path d="M2 470 Q150 450 300 468 T598 462" fill="none" stroke="{INK}" stroke-width="3"/>
{''.join(f'<path d="M{x} 470 v-60 l10 -12 l10 12 v60" fill="{IVORY}" stroke="{INK}" stroke-width="2.5"/>' for x in range(20, 590, 46))}
<path d="M10 430 H590 M10 452 H590" stroke="{INK}" stroke-width="2.5"/>
</svg>"""
    body = (f'<p class="txt">Plant at least <b>5 fruits</b> from this book. Which ones grow on <b>trees</b>, on <b>vines</b> or on the <b>ground</b>?</p>'
            f'<div style="flex:1;min-height:0">{scene}</div>')
    return page("Design Your Dream Fruit Garden", "", body, 42)


def p43():
    cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center">'
                    f'<div style="width:0.9in;height:0.9in;border-radius:50%;border:2px dashed {INK}"></div>'
                    f'<div style="font-family:\'Baloo 2\';font-weight:700;font-size:10.5pt;margin-top:2pt;line-height:1">{E(f["en"])}</div>'
                    f'<div style="font-size:8.5pt;color:{SOFT}">page {5 + i}</div></div>' for i, f in enumerate(FRUITS))
    body = (f'<div style="flex:1;display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(6,1fr);gap:4pt">{cells}</div>')
    return page("My Tropical Fruit Passport", "Finished a fruit page? Draw a stamp or a tick in its circle!", body, 43)


MISSION = ["Visit a pasar tani or a fruit stall.", "Taste a new fruit with a grown-up.", "Find a fruit with spikes.",
           "Count the “flower” under a mangosteen.", "Find a fruit that grows on a vine.", "Cut a starfruit and count the points.",
           "Find a fruit that came from far away.", "Draw a fruit tree you saw.", "Teach a friend one fruit fact.", "Complete your Fruit Passport."]


def p44():
    rows = "".join(f'<div style="display:flex;align-items:center;gap:12pt;flex:1;border-bottom:1.5px dashed #BDBDBD">'
                   f'<div class="num">{i}</div><div style="font-size:15pt;flex:1">{E(m)}</div><div class="tick" style="width:24pt;height:24pt"></div></div>'
                   for i, m in enumerate(MISSION, 1))
    body = f'<div style="display:flex;gap:10pt;flex:1"><div style="flex:1;display:flex;flex-direction:column">{rows}</div></div>'
    return page("Malaysian Fruit Explorer Mission", "Finish all 10 missions to become a real fruit explorer!", body, 44)


def p45():
    border = "".join(f'<image style="mix-blend-mode:multiply" href="{art(n)}" x="{x}" y="{y}" width="110" height="110"/>' for n, x, y in [
        ("Durian", 20, 20), ("Rambutan", 670, 20), ("Pineapple", 20, 830), ("Starfruit", 670, 830)])
    svg = f"""<svg viewBox="0 0 800 960" width="100%" height="100%" style="display:block" preserveAspectRatio="xMidYMid meet">
<rect x="6" y="6" width="788" height="948" rx="26" fill="{IVORY}" stroke="{INK}" stroke-width="4"/>
<rect x="22" y="22" width="756" height="916" rx="18" fill="none" stroke="{MANGO}" stroke-width="3" stroke-dasharray="10 7"/>
{border}
<text x="400" y="190" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="66">CERTIFICATE</text>
<text x="400" y="240" text-anchor="middle" font-family="Baloo 2" font-weight="700" font-size="30" fill="{JUNGLE}">Malaysian Fruit Expert</text>
<text x="400" y="330" text-anchor="middle" font-family="Andika" font-size="26">This certifies that</text>
<line x1="150" y1="410" x2="650" y2="410" stroke="{INK}" stroke-width="2.5"/>
<text x="400" y="470" text-anchor="middle" font-family="Andika" font-size="26">has explored all 30 tropical fruits</text>
<text x="400" y="506" text-anchor="middle" font-family="Andika" font-size="26">and is now a Malaysian Fruit Expert!</text>
<line x1="110" y1="790" x2="350" y2="790" stroke="{INK}" stroke-width="2"/><text x="230" y="822" text-anchor="middle" font-family="Andika" font-size="20">Date</text>
<line x1="450" y1="790" x2="690" y2="790" stroke="{INK}" stroke-width="2"/><text x="570" y="822" text-anchor="middle" font-family="Andika" font-size="20">Parent / teacher</text>
</svg>"""
    body = (f'<div style="flex:1;min-height:0;position:relative">{svg}'
            f'<div style="position:absolute;left:50%;top:56%;transform:translateX(-50%)">{manggi(1.9, glass=False)}</div></div>')
    return page("", "", body, 45)


# --- Quiz, answers ----------------------------------------------------------
QUIZ = [("What does “rambut” mean in Malay?", "hair (page 6)"),
        ("How can you tell how many white pieces are inside a mangosteen?", "count the “flower” on the bottom (page 7)"),
        ("What shape is a starfruit slice?", "a star (page 17)"),
        ("Which fruit tree's sap was once used to make chewing gum?", "ciku (page 11)"),
        ("What does “mata kucing” mean?", "cat's eye (page 26)"),
        ("True or false: langsat and duku are the same kind of plant.", "true (pages 8 and 9)"),
        ("What do people do to dabai before eating it?", "soak it in warm water (page 27)"),
        ("A papaya plant is really a giant … tree / herb / grass?", "herb (page 13)"),
        ("Dragon fruit grows on a … vine / cactus / palm?", "cactus (page 18)"),
        ("Which is the biggest citrus fruit?", "pomelo (page 21)")]


def p46():
    rows = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
                   f'<div style="display:flex;gap:10pt;align-items:center"><div class="num">{i}</div><div style="font-size:13.5pt">{E(q)}</div></div>'
                   f'<div style="border-bottom:1.6px solid {INK};margin:12pt 0 0 34pt"></div></div>' for i, (q, _) in enumerate(QUIZ, 1))
    body = f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>{manggi_says("Every answer is hiding on a fruit page. Look back if you need help!", 0.9)}'
    return page("Fruit Knowledge Quiz", "Ten questions for a Fruit Expert.", body, 46)


def p47(key35, key40):
    def block(t, inner, extra=""):
        return f'<div class="box" style="padding:15pt 10pt 7pt;{extra}"><div class="tab">{t}</div>{inner}</div>'
    k35 = " · ".join(f"{i}–{key35[n]}" for i, n in enumerate(M35, 1))
    k40 = " · ".join(f"{i}–{key40[n]}" for i, n in enumerate(M40, 1))
    cnt = " · ".join(f"{n} {k}" for n, k in COUNTS) + " · Bonus: 5"
    quiz = "".join(f"<div>{i}. {E(a)}</div>" for i, (_, a) in enumerate(QUIZ, 1))
    small = 'font-size:10.5pt;line-height:1.35'
    body = f"""
<div style="display:grid;grid-template-columns:1fr 1fr;gap:14pt 12pt;flex:none">
  {block("Page 35 · Match", f'<div style="{small}">{k35}</div>')}
  {block("Page 40 · Match", f'<div style="{small}">{k40}</div>')}
  {block("Page 37 · Count", f'<div style="{small}">{cnt}</div>', "grid-column:1/3")}
</div>
<div style="display:flex;gap:12pt;flex:1;min-height:0;margin-top:14pt">
  {block("Page 38 · Hidden fruits", f'<div style="height:3.55in">{hidden_scene(marked=True)}</div>', "flex:1")}
  {block("Page 39 · Word search", f'<div style="height:3.55in;display:flex;justify-content:center"><div style="height:100%;aspect-ratio:1">{grid_svg(600, solved=True)}</div></div>', "flex:1")}
</div>
{block("Page 46 · Quiz", f'<div style="{small};columns:2;column-gap:14pt">{quiz}</div>', "margin-top:14pt")}"""
    return page("Answer Key", "", body, 47)


# --- Reference and closing ---------------------------------------------------
GLOSSARY = [("Native", "A plant that grew in a place first, all by itself."),
            ("Traveller", "A plant that people brought from far away. Scientists say “introduced”."),
            ("Seed", "The part that can grow into a new plant."),
            ("Flesh", "The soft part of a fruit that we eat."),
            ("Peel or rind", "The skin on the outside of a fruit."),
            ("Segment", "One of the pieces inside a fruit, like the parts of a pomelo."),
            ("Sap", "A sticky or milky juice inside a plant."),
            ("Pollen", "Tiny dust from a flower that helps make fruit."),
            ("Vine", "A plant with a long stem that climbs or creeps along the ground."),
            ("Family", "A group of plants that are related, like cousins."),
            ("Heritage", "Foods, names and ways a community has passed down for a long time."),
            ("Ripe", "Ready to eat. Ripe fruit is often softer and sweeter."),
            ("Botanist", "A scientist who studies plants.")]


def p48():
    rows = "".join(f'<div style="display:flex;gap:12pt;align-items:baseline;flex:1;border-bottom:1.5px dashed #BDBDBD;padding-top:6pt">'
                   f'<b style="font-family:\'Baloo 2\';font-size:16pt;color:{JUNGLE};width:1.6in;flex:none">{E(w)}</b>'
                   f'<div style="font-size:13pt">{E(d)}</div></div>' for w, d in GLOSSARY)
    return page("Malaysian Fruit Glossary", "Big words made easy.", f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>', 48)


SOURCES = [("Kew Plants of the World Online (POWO)", "powo.science.kew.org", "names, families, native ranges"),
           ("Julia F. Morton, Fruits of Warm Climates", "hort.purdue.edu/newcrop · growables.org", "fruits, seeds, flowers"),
           ("PROSEA and NParks Flora & Fauna Web", "prosea.prota4u.org · nparks.gov.sg", "Southeast Asian species"),
           ("MARDI, TFNet, ProMusa and FAO", "itfnet.org · promusa.org · fao.org", "varieties, bananas, farming"),
           ("Encyclopaedia Britannica", "britannica.com", "general fruit facts"),
           ("Pusat Rujukan Persuratan Melayu (DBP)", "prpm.dbp.gov.my", "Malay names and meanings"),
           ("Peer-reviewed papers", "PubMed Central · ScienceDirect · NSF", "history, safety, heritage foods")]

NOTES = [("Native or Traveller?", "We follow one standard: the native ranges in Kew POWO. NATIVE means POWO says the plant first "
          "grew wild in Peninsular Malaysia or Borneo."),
         ("Plant names", "Langsat and duku are printed as <i>Epicharis parasitica</i>, the name POWO accepts. Many books still "
          "call them <i>Lansium parasiticum</i>. POWO lists pomelo and coconut as introduced to Malaysia; some older books say native."),
         ("Facts and colours", "Facts were checked on 9 December 2026. Our research file links every fact to its source. "
          "Real Colours are suggestions: real fruits vary.")]


def p49():
    rows = "".join(f'<div style="padding:4.5pt 0;border-bottom:1.5px dashed #BDBDBD"><b style="font-size:12pt">{E(t)}</b>'
                   f'<div style="font-size:10pt;color:{SOFT}">{E(u)} · {E(w)}</div></div>' for t, u, w in SOURCES)
    notes = "".join(f'<div style="margin-bottom:5pt"><b style="color:{JUNGLE}">{t}</b> {d}</div>' for t, d in NOTES)
    pub = ("© 2026 Little Blooms by Legacy. All rights reserved. Published by Little Blooms by Legacy, Malaysia. "
           "You may print copies for your own family or one classroom. Please do not resell or share the file. "
           "Original line art made with the help of digital tools.")
    body = (f'<div style="flex:1;display:flex;flex-direction:column">{rows}'
            f'<div class="box" style="padding:14pt 12pt 6pt;margin-top:12pt;font-size:10.3pt;line-height:1.32"><div class="tab">Botanical notes</div>{notes}</div>'
            f'<div class="box" style="padding:14pt 12pt 8pt;margin-top:12pt;font-size:9.8pt;line-height:1.32"><div class="tab">About this book</div>{pub}</div></div>')
    return page("Sources & Publishing Notes", "Where our fruit facts come from.", body, 49)


def p50():
    pics = "".join(f'<div class="thumb" style="width:1.45in;height:1.45in;background:#fff;border-radius:50%;padding:10pt">'
                   f'<img src="{art(n)}"></div>' for n in ("Mangosteen", "Durian", "Rambutan"))
    blurb = ("Meet 30 amazing fruits from Malaysia, from spiky durian and hairy rambutan to Borneo's dabai and tarap. "
             "Colour each fruit, read real facts from trusted sources, trace its name and stamp your Fruit Passport. "
             "With puzzles, a quiz and a Fruit Expert certificate.")
    body = f"""<div style="flex:1;background:{JUNGLE};border-radius:22px;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40pt;text-align:center">
<div style="font-family:'Baloo 2';font-weight:800;font-size:38pt;line-height:1">Tropical Fruits<br>of Malaysia</div>
<div style="font-size:15pt;margin:16pt 0 26pt;line-height:1.5;max-width:5.4in">{E(blurb)}</div>
<div style="display:flex;gap:16pt">{pics}</div>
<div style="font-family:'Baloo 2';font-weight:700;font-size:20pt;margin-top:30pt">Little Blooms by Legacy · Vol. 2</div>
<div style="font-size:12pt;margin-top:6pt;opacity:.9">Also in the series: Flowers Coloring Book Vol. 1</div></div>"""
    return f'<section class="page" style="padding:0.5in">{body}</section>'


M35 = ["Durian", "Mangosteen", "Papaya", "Starfruit", "Dragon Fruit", "Pomelo", "Guava", "Langsat"]
M40 = ["Pulasan", "Mata Kucing", "Sentul", "Ambarella", "Bambangan", "Kuini", "Soursop", "Sugar Apple"]


def build():
    p35, key35 = match_page("Match the Fruits", "Draw a line from each fruit to its <b>Malay name</b>.", M35,
                            lambda n: BY[n]["ms"].split(" /")[0], 35, seed=3)
    p40, key40 = match_page("Match Fruits to Their Names", "These fruits are less famous. Draw a line to each <b>English name</b>.",
                            M40, lambda n: n, 40, seed=5)
    return {2: p2(), 3: p3(), 4: p4(), 35: p35, 36: p36(), 37: p37(), 38: p38(), 39: p39(), 40: p40,
            41: p41(), 42: p42(), 43: p43(), 44: p44(), 45: p45(), 46: p46(), 47: p47(key35, key40),
            48: p48(), 49: p49(), 50: p50()}


def styles():
    return CSS + EXTRA_CSS
