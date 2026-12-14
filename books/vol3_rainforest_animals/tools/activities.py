"""Vol. 3 Edition 3.2: the Ranger Trail activity section, pages 35-48.

Every activity page is a function returning (html, key). The key feeds the generated answer key on
page 48, so a page and its answers can never drift apart. Every fact an activity relies on is in
ACT_FACTS with a source; the build stops if an activity uses an animal or a fact that is not there.

Art comes from art/act (made by tools/act_art.py from the 30 Canva drawings). The great argus and
the flying frog drawings are not used here: both still need to be redrawn.
"""
import json
import random
from collections import deque
from pathlib import Path

from extra_pages import page, E, BY_SLUG, PAGE_OF, tapi_says
from layout import INK, FOREST, GOLD, TEAL, SOFT, PAPER

ROOT = Path(__file__).resolve().parents[1]
ACT = ROOT / "art" / "act"


def img(name):
    p = ACT / f"{name}.jpg"
    assert p.exists(), f"missing activity art {p.name}: run tools/act_art.py"
    return p.as_uri()


def en(slug):
    return BY_SLUG[slug]["en"]


# --- Facts used by the activities (all also printed on the animal pages) ------------------------
# status: "v1" = the same claim and source are already on the animal page (facts_v1.py / animals.py)
#         "snippet" = source seen only as a search summary; listed in PRINT_CHECKS.md to re-read
ACT_FACTS = {
    "eats": {  # food -> animals, as printed in each animal page's "Eats" line
        "rhinoceros_hornbill": (["figs", "fruit"], "v1", "https://www.worldlandtrust.org/species/rhinoceros-hornbill/"),
        "sunda_pangolin": (["ants"], "v1", "https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/"),
        "blue_crowned_hanging_parrot": (["nectar", "fruit"], "v1", "https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268"),
        "sun_bear": (["honey", "fruit"], "v1", "https://www.nationalgeographic.com/animals/mammals/facts/sun-bear"),
        "malayan_tapir": (["leaves", "fruit"], "v1", "https://news.mongabay.com/2016/09/black-white-and-unique-the-malayan-tapir-struggles-for-recognition/"),
        "large_flying_fox": (["fruit", "nectar"], "snippet", "https://animaldiversity.org/accounts/Pteropus_vampyrus/"),
    },
    "active": {
        "sunda_slow_loris": ("night", "v1", "https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html"),
        "western_tarsier": ("night", "snippet", "https://www.naturalworldsafaris.com/asia/borneo/danum-valley"),
        "colugo": ("night", "snippet", "https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park"),
        "sunda_pangolin": ("night", "snippet", "https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park"),
        "bornean_orangutan": ("day", "v1", "https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf"),
        "siamang": ("day", "v1", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/"),
        "white_handed_gibbon": ("day", "v1", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/"),
        "flying_dragon": ("day", "snippet", "https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard"),
    },
    "layer": {  # A canopy, B understorey, C forest floor, D river
        "bornean_orangutan": ("A", "v1", "https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf"),
        "white_handed_gibbon": ("A", "v1", "https://nationalzoo.si.edu/node/6822"),
        "blue_crowned_hanging_parrot": ("A", "v1", "https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268"),
        "colugo": ("A", "v1", "https://www.nhm.ac.uk/discover/colugos-expert-gliders-of-the-forest.html"),
        "western_tarsier": ("B", "v1", "https://neprimateconservancy.org/horsfields-tarsier/"),
        "gaur": ("C", "v1", "https://www.ecologyasia.com/verts/mammals/gaur.htm"),
        "malayan_tapir": ("CD", "v1", "https://louisvillezoo.org/animalsandplants/malayan-tapir/"),
        "water_monitor": ("D", "snippet", "https://columbuszoo.org/animals/common-water-monitor"),
        "sun_bear": ("AC", "snippet", "https://forestry.sarawak.gov.my/web/subpage/webpage_view/873"),
    },
    "record": {  # champion -> sentence (the same superlatives as the animal pages)
        "reticulated_python": ("The longest snake in the world", "v1", "https://www.guinnessworldrecords.com/world-records/70275-longest-snake"),
        "gaur": ("The biggest wild cattle in the world", "v1", "https://en.wikipedia.org/wiki/Gaur"),
        "sun_bear": ("The smallest bear in the world", "v1", "https://kids.nationalgeographic.com/animals/mammals/sun-bear"),
        "siamang": ("The biggest gibbon", "v1", "https://nationalzoo.si.edu/node/6822"),
        "lesser_mouse_deer": ("One of the smallest hoofed animals in the world", "v1", "https://www.guinnessworldrecords.com/world-records/83199-smallest-ungulate"),
        "water_monitor": ("The second-heaviest lizard in the world", "v1", "https://crocdoc.ifas.ufl.edu/publications/articles/Briggs-Gonzalez%20et%20al%202022%20Asian%20water%20monitor%20bioprofile.pdf"),
        "atlas_moth": ("One of the biggest moths in the world", "v1", "https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html"),
        "asian_elephant": ("Smallest elephants in Asia (in Borneo)", "v1", "https://www.iucn.org/press-release/202406/bornean-elephant-endangered-iucn-red-list"),
    },
}


def fact(kind, slug):
    assert slug in ACT_FACTS[kind], f"{kind} fact for {slug} has no source"
    v = ACT_FACTS[kind][slug]
    assert v[2].startswith("http"), slug
    return v[0]


# --- Small shared pieces ---------------------------------------------------------------------------
LEAF = ('<svg viewBox="0 0 20 20" width="13" height="13" style="display:block"><path d="M3 17 C3 7 9 3 17 3 C17 11 13 17 3 17Z" '
        f'fill="{GOLD}" stroke="{FOREST}" stroke-width="1.6"/><path d="M3 17 L12 8" stroke="{FOREST}" stroke-width="1.4"/></svg>')
AGES = {1: "Ages 4–6", 2: "Ages 6–8", 3: "Ages 8–10"}


def level(n):
    return (f'<span style="display:inline-flex;align-items:center;gap:2pt;border:1.6px solid {FOREST};border-radius:9pt;padding:1pt 6pt;'
            f'font-family:\'Baloo 2\';font-weight:700;font-size:10pt;color:{FOREST};background:#fff;vertical-align:middle;white-space:nowrap">'
            + LEAF * n + f'&nbsp;{AGES[n]}</span>')


def titled(title, n):
    return f'{E(title)} <span style="font-size:0;vertical-align:middle">&nbsp;</span>{level(n)}'


def box(tab, inner, style=""):
    return f'<div class="box" style="padding:15pt 11pt 9pt;background:#fff;min-height:0;{style}"><div class="tab">{tab}</div>{inner}</div>'


def med(slug, size="24mm", src=None):
    return (f'<div style="width:{size};height:{size};flex:none;border-radius:50%;border:2px solid {FOREST};overflow:hidden;background:#fff">'
            f'<img src="{src or img("med_" + slug)}" style="width:100%;height:100%;object-fit:cover;display:block" alt=""></div>')


def pic(name, w, h, extra=""):
    return (f'<div style="width:{w};height:{h};flex:none;display:flex;align-items:center;justify-content:center;{extra}">'
            f'<img src="{img(name)}" style="max-width:100%;max-height:100%;object-fit:contain;mix-blend-mode:multiply" alt=""></div>')


DOT = f'<div style="width:11pt;height:11pt;border-radius:50%;border:2px solid {INK};background:#fff;flex:none"></div>'
LETTERS = "ABCDEFGH"


def match_rows(left, right, seed):
    """left / right: lists of (id, html). Right side is shuffled; returns html and key {left number: letter}."""
    order = right[:]
    random.Random(seed).shuffle(order)
    ids = [r[0] for r in order]
    key = {i + 1: LETTERS[ids.index(lid)] for i, (lid, _) in enumerate(left)}
    rows = ""
    for i, ((_, lh), (_, rh)) in enumerate(zip(left, order)):
        rows += (f'<div style="display:flex;align-items:center;min-height:0">'
                 f'<div class="num">{i + 1}</div><div style="margin:0 7pt 0 6pt;display:flex;align-items:center">{lh}</div>{DOT}'
                 f'<div style="flex:1"></div>{DOT}'
                 f'<b style="font-family:\'Baloo 2\';color:{FOREST};font-size:15pt;margin:0 5pt 0 7pt">{LETTERS[i]}</b>'
                 f'<div style="width:62mm;display:flex;align-items:center">{rh}</div></div>')
    return f'<div style="flex:1;min-height:0;display:grid;grid-template-rows:repeat({len(left)},minmax(0,1fr));gap:4pt">{rows}</div>', key


def name_tag(text, size=15):
    return f'<span style="font-family:\'Baloo 2\';font-weight:700;font-size:{size}pt;line-height:1.05">{E(text)}</span>'


# --- p35 Shadows & Close-ups -----------------------------------------------------------------------
SHADOWS = ["atlas_moth", "colugo", "large_flying_fox", "sunda_pangolin"]
CLOSE = [("tiger_face", "malayan_tiger"), ("pangolin_scales", "sunda_pangolin"),
         ("tarsier_eyes", "western_tarsier"), ("hornbill_casque", "rhinoceros_hornbill")]


def p35():
    l1, k1 = match_rows([(s, pic(f"sil_{s}", "46mm", "25mm")) for s in SHADOWS],
                        [(s, pic(f"iso_{s}", "46mm", "25mm")) for s in SHADOWS], seed=35)
    l2, k2 = match_rows([(s, med(s, "25mm", img(f"zoom_{z}"))) for z, s in CLOSE],
                        [(s, name_tag(en(s))) for _, s in CLOSE], seed=53)
    body = (box(f"{level(1)} Match each shadow to its animal", l1, "flex:1;display:flex;flex-direction:column")
            + box(f"{level(2)} Whose close-up is this? Match it to the name", l2, "flex:1;display:flex;flex-direction:column;margin-top:15pt"))
    key = {"Shadows": " · ".join(f"{n}–{l}" for n, l in k1.items()), "Close-ups": " · ".join(f"{n}–{l}" for n, l in k2.items())}
    return page("Shadows &amp; Close-ups", "Draw a line from each dot on the left to the matching dot on the right.", body, 35), key


# --- p36 Count the animals (I-spy) -----------------------------------------------------------------
COUNTS = [("atlas_moth", 3), ("rajah_brookes_birdwing", 5), ("colugo", 2), ("sunda_pangolin", 4), ("large_flying_fox", 6)]


def p36():
    rnd = random.Random(36)
    items = [s for s, k in COUNTS for _ in range(k)]
    rnd.shuffle(items)
    cols, rows = 5, 5
    cells = rnd.sample(range(cols * rows), len(items))
    placed = ""
    for s, c in zip(items, cells):
        cx, cy = c % cols, c // cols
        w = 15.5 if s in ("large_flying_fox",) else 17.5
        x = cx * 20 + 1.5 + rnd.uniform(0, 20 - w - 3)
        y = cy * 20 + 1.5 + rnd.uniform(0, 3)
        placed += (f'<img src="{img("iso_" + s)}" style="position:absolute;left:{x:.1f}%;top:{y:.1f}%;width:{w}%;height:16%;'
                   f'object-fit:contain;mix-blend-mode:multiply" alt="">')
    assert sorted(items) == sorted(s for s, k in COUNTS for _ in range(k))
    scene = f'<div style="position:relative;flex:1;min-height:0;border:2px solid {FOREST};border-radius:16px;background:#fff">{placed}</div>'
    tally = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:3pt">{pic("iso_" + s, "26mm", "15mm")}'
                    f'<div style="font-size:10pt;text-align:center;line-height:1.05;height:2.1em">{E(en(s))}</div><div class="wb"></div></div>'
                    for s, _ in COUNTS)
    total = sum(k for _, k in COUNTS)
    body = (scene + f'<div style="display:flex;justify-content:space-between;margin-top:9pt">{tally}</div>'
            + box(f"{level(2)} Bonus", f'<div style="display:flex;align-items:center;gap:10pt"><div style="font-size:13pt;flex:1">'
                  f'How many animals are there altogether?</div><div class="wb"></div></div>', "margin-top:13pt;flex:none"))
    key = {"Count": " · ".join(f"{en(s)} {k}" for s, k in COUNTS) + f" · Bonus: {total} altogether"}
    return page(titled("Count the Rainforest Animals", 1), "Find every animal in the big box. Count each kind and write the number.", body, 36), key


# --- Mazes -------------------------------------------------------------------------------------------
def make_maze(n, seed):
    rnd = random.Random(seed)
    walls = {(x, y): {"N", "S", "E", "W"} for x in range(n) for y in range(n)}
    step = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    back = {"N": "S", "S": "N", "E": "W", "W": "E"}
    seen, stack = {(0, 0)}, [(0, 0)]
    while stack:
        x, y = stack[-1]
        opts = [(d, (x + dx, y + dy)) for d, (dx, dy) in step.items() if (x + dx, y + dy) in walls and (x + dx, y + dy) not in seen]
        if not opts:
            stack.pop()
            continue
        d, nxt = rnd.choice(opts)
        walls[(x, y)].discard(d)
        walls[nxt].discard(back[d])
        seen.add(nxt)
        stack.append(nxt)
    return walls


def solve(walls, n, start, goal):
    step = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    prev, q, paths = {start: None}, deque([start]), 0
    while q:
        c = q.popleft()
        for d, (dx, dy) in step.items():
            nb = (c[0] + dx, c[1] + dy)
            if d not in walls[c] and nb in walls and nb not in prev:
                prev[nb] = c
                q.append(nb)
    path, c = [], goal
    while c is not None:
        path.append(c)
        c = prev[c]
    # a perfect maze (a tree) has exactly one route: cells - 1 openings and every cell reached
    openings = sum(4 - len(w) for w in walls.values()) // 2
    assert openings == n * n - 1 and len(prev) == n * n, "maze is not a single-route maze"
    return path[::-1]


def branches(walls, path):
    return sum(1 for c in path[1:-1] if 4 - len(walls[c]) > 2)


def maze_svg(walls, n, size, path=None, start_icon="", goal_icon="", wall=7):
    c = size / n
    lines = ""
    for (x, y), w in walls.items():
        x0, y0 = x * c, y * c
        if "N" in w and (x, y) != (0, 0):
            lines += f"M{x0:.1f} {y0:.1f}h{c:.1f}"
        if "W" in w:
            lines += f"M{x0:.1f} {y0:.1f}v{c:.1f}"
        if y == n - 1 and "S" in w and (x, y) != (n - 1, n - 1):
            lines += f"M{x0:.1f} {y0 + c:.1f}h{c:.1f}"
        if x == n - 1 and "E" in w:
            lines += f"M{x0 + c:.1f} {y0:.1f}v{c:.1f}"
    sol = ""
    if path:
        pts = " ".join(f"{(x + .5) * c:.1f},{(y + .5) * c:.1f}" for x, y in path)
        sol = f'<polyline points="{c / 2:.1f},{-c / 2:.1f} {pts} {size - c / 2:.1f},{size + c / 2:.1f}" fill="none" stroke="#D3302F" stroke-width="{c * .22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    pad = c * 1.3
    return (f'<svg viewBox="{-pad:.1f} {-pad:.1f} {size + 2 * pad:.1f} {size + 2 * pad:.1f}" width="100%" height="100%" style="display:block">'
            f'{start_icon}{goal_icon}<path d="{lines}" fill="none" stroke="{INK}" stroke-width="{wall}" stroke-linecap="round"/>{sol}</svg>')


def arrow_in(x, y, size):
    return (f'<path d="M{x} {y - size} v{size * .8}" stroke="{FOREST}" stroke-width="{size * .14:.1f}" fill="none"/>'
            f'<path d="M{x - size * .28:.1f} {y - size * .45:.1f} L{x} {y - size * .1:.1f} L{x + size * .28:.1f} {y - size * .45:.1f}" '
            f'stroke="{FOREST}" stroke-width="{size * .14:.1f}" fill="none" stroke-linejoin="round"/>')


def termite_mound(cx, base, h):
    w = h * .62
    return (f'<path d="M{cx - w / 2:.1f} {base:.1f} C{cx - w / 2.4:.1f} {base - h * .5:.1f} {cx - w / 6:.1f} {base - h:.1f} {cx:.1f} {base - h:.1f} '
            f'C{cx + w / 6:.1f} {base - h:.1f} {cx + w / 2.4:.1f} {base - h * .5:.1f} {cx + w / 2:.1f} {base:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<ellipse cx="{cx + dx * w:.1f}" cy="{base - dy * h:.1f}" rx="{w * .06:.1f}" ry="{h * .05:.1f}" fill="{INK}"/>'
                      for dx, dy in [(-.12, .3), (.1, .5), (-.05, .72), (.15, .2)]))


def nest_tree(x, y, s):
    return (f'<path d="M{x - s * .28:.1f} {y + s:.1f} V{y - s * .2:.1f} Q{x:.1f} {y - s * .55:.1f} {x + s * .28:.1f} {y - s * .2:.1f} V{y + s:.1f}" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{x:.1f}" cy="{y + s * .25:.1f}" rx="{s * .13:.1f}" ry="{s * .2:.1f}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{x:.1f} {y + s * .1:.1f} v{s * .3:.1f}" stroke="{INK}" stroke-width="5"/>')


def maze_page(n, seed, maxb, title, lv, sub, start_html, goal_draw, pno, story):
    for s in range(seed, seed + 400):
        walls = make_maze(n, s)
        path = solve(walls, n, (0, 0), (n - 1, n - 1))
        if branches(walls, path) <= maxb and len(path) >= n * 1.8:
            break
    else:
        raise AssertionError("no maze met the rules")
    size = 600
    c = size / n
    goal = goal_draw(size - c / 2, size + c * .1, c)
    svg = maze_svg(walls, n, size, start_icon=arrow_in(c / 2, 0, c * 1.1), goal_icon=goal, wall=max(5, 9 - n // 3))
    body = (f'<div style="display:flex;align-items:center;gap:10pt;flex:none">{start_html}'
            f'<p class="txt" style="flex:1;margin:0">{story}</p></div>'
            f'<div style="flex:1;min-height:0;display:flex;justify-content:center;margin-top:6pt"><div style="height:100%;aspect-ratio:1">{svg}</div></div>')
    key = maze_svg(walls, n, size, path=path, start_icon=arrow_in(c / 2, 0, c * 1.1), goal_icon=goal, wall=max(5, 9 - n // 3))
    return page(titled(title, lv), sub, body, pno), {"maze": key}


def p37():
    return maze_page(6, 3700, 3, "Maze: Pangolin's Supper", 1, "Start at the green arrow. Find the way to the termite mound.",
                     pic("iso_sunda_pangolin", "34mm", "26mm"), lambda x, y, c: termite_mound(x, y + c * .9, c * 1.1), 37,
                     "The Sunda pangolin eats <b>ants and termites</b>. It is hungry! Help it walk to the termite mound.")


def p44():
    return maze_page(12, 4400, 99, "Maze: Dad Hornbill's Figs", 3, "Start at the green arrow. Find the way to the nest hole in the tree.",
                     med("rhinoceros_hornbill", "26mm"), lambda x, y, c: nest_tree(x, y + c * .55, c * 1.2), 44,
                     "Mum hornbill stays sealed inside a tree hole with her eggs. Dad brings her <b>figs</b> through a small slit. "
                     "Help Dad find the way!")


# --- p38 Who Eats What? ------------------------------------------------------------------------------
def food_icon(kind):
    k = f'fill="#fff" stroke="{INK}" stroke-width="3"'
    s = {
        "figs": f'<path d="M30 14 C46 14 52 34 48 44 C44 54 16 54 12 44 C8 34 14 14 30 14Z" {k}/><path d="M30 14 V6 M30 9 L38 5" {k}/>'
                f'<circle cx="30" cy="38" r="3" fill="{INK}"/>',
        "fruit": "".join(f'<circle cx="{x}" cy="{y}" r="10" {k}/>' for x, y in [(20, 38), (40, 38), (30, 22)]) + f'<path d="M30 12 V4" {k}/>',
        "nectar": "".join(f'<ellipse cx="{30 + 13 * dx}" cy="{30 + 13 * dy}" rx="9" ry="9" {k}/>' for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)])
                  + f'<circle cx="30" cy="30" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>',
        "honey": "".join(f'<path d="M{x} {y - 9} l8 4.5 v9 l-8 4.5 l-8 -4.5 v-9 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.6"/>'
                         for x, y in [(22, 22), (38, 22), (30, 36), (14, 36), (46, 36), (22, 50), (38, 50)]),
        "leaves": f'<path d="M10 50 C10 22 26 10 50 10 C50 36 36 50 10 50Z" {k}/><path d="M10 50 L38 22" {k}/>',
        "ants": f'<ellipse cx="18" cy="32" rx="7" ry="6" {k}/><ellipse cx="31" cy="32" rx="6" ry="5" {k}/><ellipse cx="46" cy="32" rx="9" ry="7" {k}/>'
                + "".join(f'<path d="M31 32 l{dx} {dy}" stroke="{INK}" stroke-width="2.6"/>' for dx, dy in [(-8, 13), (0, 14), (8, 13), (-8, -13), (0, -14), (8, -13)])
                + f'<path d="M14 27 l-6 -9 M18 26 l2 -10" stroke="{INK}" stroke-width="2.6"/>',
        "flower": "".join(f'<ellipse cx="{30 + 12 * dx}" cy="{26 + 12 * dy}" rx="8" ry="8" {k}/>' for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)])
                  + f'<circle cx="30" cy="26" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M30 44 V58" {k}/>',
        "insect": f'<ellipse cx="30" cy="32" rx="7" ry="14" {k}/><ellipse cx="17" cy="24" rx="12" ry="7" {k}/><ellipse cx="43" cy="24" rx="12" ry="7" {k}/>'
                  f'<path d="M27 18 l-5 -10 M33 18 l5 -10" stroke="{INK}" stroke-width="2.6"/>',
    }[kind]
    return f'<svg viewBox="0 0 60 60" width="100%" height="100%" style="display:block">{s}</svg>'


FOODS = [("figs", "Figs"), ("fruit", "Fruit"), ("nectar", "Nectar"), ("honey", "Honey"), ("leaves", "Leaves"), ("ants", "Ants &amp; termites")]
EATERS = ["rhinoceros_hornbill", "sunda_pangolin", "blue_crowned_hanging_parrot", "sun_bear", "malayan_tapir", "large_flying_fox"]


def p38():
    head = '<div></div>' + "".join(f'<div style="display:flex;flex-direction:column;align-items:center"><div style="width:15mm;height:15mm">{food_icon(f)}</div>'
                                   f'<div style="font-size:10pt;font-weight:700;text-align:center;line-height:1;height:2em">{t}</div></div>' for f, t in FOODS)
    rows = ""
    for s in EATERS:
        rows += (f'<div style="display:flex;align-items:center;gap:6pt;border-top:1.5px dashed #BDBDBD">{med(s, "19mm")}{name_tag(en(s), 12)}</div>'
                 + "".join(f'<div style="display:flex;align-items:center;justify-content:center;border-top:1.5px dashed #BDBDBD"><div class="tick"></div></div>' for _ in FOODS))
    grid = (f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:62mm repeat(6,1fr);grid-template-rows:auto repeat(6,minmax(0,1fr));'
            f'column-gap:2pt">{head}{rows}</div>')
    chain = "".join(
        (f'<div style="display:flex;flex-direction:column;align-items:center"><div style="width:15mm;height:15mm">{food_icon(i)}</div>'
         f'<div style="font-size:10.5pt">{t}</div></div>' if i else
         f'<div style="display:flex;flex-direction:column;align-items:center">{med("orchid_mantis", "17mm")}<div style="font-size:10.5pt">orchid mantis</div></div>')
        + ('<div style="width:22mm;height:12mm;border:2px dashed #9A9A9A;border-radius:8pt"></div>' if i else "")
        for i, t in [("flower", "flower"), ("insect", "insect"), (None, "")])
    bonus = box(f"{level(3)} Bonus food chain", f'<div style="display:flex;align-items:center;justify-content:space-around">{chain}</div>'
                f'<div style="font-size:10.5pt;margin-top:3pt">Draw an arrow <b>→</b> in each dashed box. The arrow means <b>"is food for"</b>: '
                f'a plant is food for an insect, and the insect is food for the mantis.</div>', "margin-top:13pt;flex:none")
    for s in EATERS:
        fact("eats", s)
    key = {"Who eats what": " · ".join(f"{en(s)}: " + ", ".join(dict(FOODS)[f].replace('&amp;', '&') for f in fact("eats", s)) for s in EATERS)
           + " · Bonus: flower → insect → orchid mantis"}
    return page(titled("Who Eats What?", 2), "Tick every food each animal eats. Some animals eat more than one food!",
                grid + bonus, 38), key


# --- p39 Day or Night? -------------------------------------------------------------------------------
SUN = (f'<svg viewBox="0 0 40 40" width="100%" height="100%"><circle cx="20" cy="20" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
       + "".join(f'<path d="M{20 + 11 * x:.1f} {20 + 11 * y:.1f} L{20 + 16 * x:.1f} {20 + 16 * y:.1f}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
                 for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)]) + '</svg>')
MOON = (f'<svg viewBox="0 0 40 40" width="100%" height="100%"><path d="M26 6 A15 15 0 1 0 34 28 A12 12 0 1 1 26 6Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        f'<path d="M32 10 l1.2 2.6 2.6 1.2 -2.6 1.2 -1.2 2.6 -1.2 -2.6 -2.6 -1.2 2.6 -1.2Z" fill="{INK}"/></svg>')
DAYNIGHT = ["sunda_slow_loris", "bornean_orangutan", "colugo", "siamang", "flying_dragon", "western_tarsier", "white_handed_gibbon", "sunda_pangolin"]


def p39():
    def opt(icon, word):
        return (f'<div style="display:flex;flex-direction:column;align-items:center;border:2px solid {INK};border-radius:10pt;padding:3pt 6pt 1pt">'
                f'<div style="width:11mm;height:11mm">{icon}</div><div style="font-size:10pt;font-weight:700">{word}</div></div>')
    cards = "".join(f'<div class="box" style="padding:8pt;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:space-between;min-height:0">'
                    f'{med(s, "37mm")}{name_tag(en(s), 12.5)}<div style="display:flex;gap:10pt">{opt(SUN, "DAY")}{opt(MOON, "NIGHT")}</div></div>'
                    for s in DAYNIGHT)
    grid = f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:10pt">{cards}</div>'
    bonus = box(f"{level(3)} Bonus", f'<div style="display:flex;align-items:flex-end;gap:8pt;font-size:13pt">Look at the night animals. '
                f'Many night animals have very big <div style="flex:1;border-bottom:1.6px solid {INK};height:20pt"></div>.</div>', "margin-top:13pt;flex:none")
    day = [en(s) for s in DAYNIGHT if fact("active", s) == "day"]
    night = [en(s) for s in DAYNIGHT if fact("active", s) == "night"]
    key = {"Day or night": "DAY: " + ", ".join(day) + " · NIGHT: " + ", ".join(night) + " · Bonus: eyes"}
    return page(titled("Day or Night?", 2), "Is each animal awake in the <b>day</b> or at <b>night</b>? Circle the sun or the moon.",
                grid + bonus, 39), key


# --- p40 Dot-to-dot ------------------------------------------------------------------------------------
def dot_svg(slug, solved=False):
    d = json.loads((ACT / f"dots_{slug}.json").read_text())
    W, H, pts = d["w"], d["h"], d["pts"]
    cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    r = W * .0085
    out = ""
    labels = []
    for i, (x, y) in enumerate(pts):
        vx, vy = x - cx, y - cy
        L = (vx * vx + vy * vy) ** .5 or 1
        lx, ly = x + vx / L * W * .03, y + vy / L * W * .03
        labels.append((lx, ly))
        out += (f'<circle cx="{x}" cy="{y}" r="{r * (1.6 if i == 0 else 1):.1f}" fill="{INK}"/>'
                f'<text x="{lx:.1f}" y="{ly:.1f}" dy=".35em" text-anchor="middle" font-family="Andika" font-weight="700" font-size="{W * .026:.1f}">{i + 1}</text>')
    # every number must sit clear of the other dots (so a child never mistakes which dot it belongs to)
    for i, (lx, ly) in enumerate(labels):
        for j, (x, y) in enumerate(pts):
            if j != i:
                assert ((lx - x) ** 2 + (ly - y) ** 2) ** .5 > W * .022, f"label {i + 1} too close to dot {j + 1}"
    star = (f'<text x="{pts[0][0]:.1f}" y="{pts[0][1] - W * .045:.1f}" text-anchor="middle" font-family="\'Baloo 2\'" font-weight="800" '
            f'font-size="{W * .028:.1f}" fill="{FOREST}">START</text>')
    line = (f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#D3302F" stroke-width="{W * .006:.1f}"/>' if solved else "")
    pad = W * .07
    return (f'<svg viewBox="{-pad:.0f} {-pad:.0f} {W + 2 * pad:.0f} {H + 2 * pad:.0f}" width="100%" height="100%" style="display:block">'
            f'<image href="{img("dotin_" + slug)}" x="0" y="0" width="{W}" height="{H}"/>{line}{out}{star}</svg>')


def p40():
    s = "rajah_brookes_birdwing"
    body = (f'<div style="height:118mm;flex:none">{dot_svg(s)}</div>'
            + box(f"{level(1)} Draw a flower", '<div style="font-size:12.5pt">This butterfly drinks sweet <b>nectar</b> from flowers. '
                  'Draw a big flower for it in this space!</div>', "flex:1;margin:4pt 0 12pt")
            + tapi_says(f"This is <b>Rajah Brooke's birdwing</b>, Malaysia's national butterfly. When you finish, colour it in! "
                        f"Its real colours are on page {PAGE_OF[s]}."))
    return page(titled("Dot-to-Dot Butterfly", 2), "Join the dots from 1 to 30, then back to 1.", body, 40), {"dots": dot_svg(s, True)}


# --- p41 Draw the other half --------------------------------------------------------------------------
def half_panel(slug, grid_cols, h_mm):
    from PIL import Image
    w, h = Image.open(ACT / f"half_{slug}.jpg").size
    W = 2 * w
    cell = W / (grid_cols or 1)
    rows = int(h / cell) + 1 if grid_cols else 1
    grid = ""
    if grid_cols:
        grid = "".join(f'<path d="M{i * cell:.1f} 0 V{rows * cell:.1f}" stroke="#9A9A9A" stroke-width="2" stroke-dasharray="7 6"/>' for i in range(grid_cols + 1))
        grid += "".join(f'<path d="M0 {j * cell:.1f} H{W}" stroke="#9A9A9A" stroke-width="2" stroke-dasharray="7 6"/>' for j in range(rows + 1))
    H = rows * cell if grid_cols else h
    mid = f'<path d="M{w} -10 V{H + 10:.0f}" stroke="{FOREST}" stroke-width="4"/>'
    return (f'<div style="height:{h_mm}mm;display:flex;justify-content:center"><svg viewBox="-4 -12 {W + 8} {H + 24:.0f}" height="100%" style="display:block">'
            f'<image href="{img("half_" + slug)}" x="0" y="{(H - h) / 2:.1f}" width="{w}" height="{h}"/>{grid}{mid}</svg></div>')


def p41():
    body = (box(f"{level(2)} Atlas moth: use the squares to help you", half_panel("atlas_moth", 12, 98), "flex:none")
            + box(f"{level(3)} Rajah Brooke's birdwing: no squares this time!", half_panel("rajah_brookes_birdwing", 0, 86), "flex:none;margin-top:14pt")
            + f'<p class="txt" style="margin-top:10pt">Moths and butterflies are <b>symmetrical</b>: the left wings and the right wings match, like a mirror.</p>')
    key = {"Other half": f"Drawings will differ. Compare with the atlas moth on page {PAGE_OF['atlas_moth']} "
                         f"and the birdwing on page {PAGE_OF['rajah_brookes_birdwing']}."}
    return page("Draw the Other Half", "Copy the wing on the left to draw the matching wing on the right.", body, 41), key


# --- p42 Rainforest layers ------------------------------------------------------------------------------
LAYERS = [("A", "High in the trees", "the canopy"), ("B", "Low down", "the understorey"),
          ("C", "On the ground", "the forest floor"), ("D", "In and by the river", "the river")]
LAYER_ANIMALS = ["gaur", "bornean_orangutan", "western_tarsier", "water_monitor", "blue_crowned_hanging_parrot", "malayan_tapir",
                 "colugo", "white_handed_gibbon"]


def _leaf(x, y, L, ang, w=.36):
    """One leaf with a midrib, base at (x, y), pointing at angle ang (degrees)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})">'
            f'<path d="M0 0 C{L * .3:.1f} {-L * w:.1f} {L * .75:.1f} {-L * w:.1f} {L:.1f} 0 C{L * .75:.1f} {L * w:.1f} {L * .3:.1f} {L * w:.1f} 0 0Z" '
            f'fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M0 0 L{L * .85:.1f} 0" stroke="{INK}" stroke-width="1.5"/></g>')


def _crown(cx, cy, rx, ry, n, L, seed):
    """A tree crown for colouring: a scalloped leafy outline with a few leaf details inside."""
    import math
    r = random.Random(seed)
    pts = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        rr = math.hypot(x1 - x0, y1 - y0) * .62
        d += f" A{rr:.1f} {rr:.1f} 0 0 1 {x1:.1f} {y1:.1f}"
    out = f'<path d="{d}Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for _ in range(max(2, n // 4)):
        t, dd = r.uniform(0, 2 * math.pi), r.uniform(.15, .5)
        out += _leaf(cx + rx * dd * math.cos(t) - L * .4, cy + ry * dd * math.sin(t), L * .8, r.uniform(-40, 40))
    return out


def _fern(x, y, h, lean):
    out = f'<path d="M{x} {y} Q{x + lean * .5:.0f} {y - h * .6:.0f} {x + lean} {y - h}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    for i in range(1, 7):
        f = i / 7
        px, py = x + lean * f * f, y - h * f
        size = h * .24 * (1 - f * .6)
        out += _leaf(px, py, size, -155, .4) + _leaf(px, py, size, -25, .4)
    return out


def forest_svg(W=300, H=980):
    k = f'stroke="{INK}" stroke-width="3"'
    bands = [(0, 340), (340, 610), (610, 820), (820, H)]  # A canopy, B understorey, C forest floor, D river
    ground, water = bands[2][1] - 10, bands[3][0] + 10
    trunks = "".join(
        f'<path d="M{x - 10} {ground} C{x - 8} {ground - 200} {x - 6} 320 {x - 5} {top} L{x + 5} {top} C{x + 6} 320 {x + 8} {ground - 200} {x + 10} {ground}Z" fill="#fff" {k}/>'
        f'<path d="M{x - 9} {ground - 34} Q{x - 22} {ground - 10} {x - 36} {ground} M{x + 9} {ground - 34} Q{x + 22} {ground - 10} {x + 36} {ground}" fill="none" {k}/>'
        for x, top in [(80, 170), (222, 150)])
    vines = "".join(f'<path d="M{x} {y0} q{d} 50 0 100 t0 100" fill="none" stroke="{INK}" stroke-width="2"/>' + _leaf(x, y0 + 100, 16, 30) + _leaf(x, y0 + 200, 16, 150)
                    for x, y0, d in [(122, 270, 14), (182, 260, -14)])
    canopy = (_crown(40, 285, 52, 38, 9, 26, 4) + _crown(262, 280, 52, 38, 9, 26, 5) + _crown(150, 250, 74, 52, 12, 28, 3)
              + _crown(82, 170, 84, 72, 14, 30, 1) + _crown(222, 150, 86, 74, 14, 30, 2))
    under = ""
    for x, top, s in [(40, 500, 7), (262, 485, 8), (150, 520, 6)]:
        under += f'<path d="M{x - 4} {ground} V{top + 20} M{x + 4} {ground} V{top + 20}" {k} fill="none"/>' + _crown(x, top, 42, 34, 9, 22, s)
    litter = "".join(_leaf(x, ground + 30 + (i % 3) * 25, 22, a) for i, (x, a) in enumerate([(30, 10), (95, 160), (150, 40), (205, 200), (262, -20), (60, 120), (185, 80)]))
    floor = (f'<path d="M0 {ground} H{W}" {k}/>'
             f'<rect x="112" y="{ground - 30}" width="104" height="28" rx="14" fill="#fff" {k}/><ellipse cx="216" cy="{ground - 16}" rx="8" ry="14" fill="#fff" {k}/>'
             f'<path d="M140 {ground - 22} h40 M150 {ground - 12} h46" stroke="{INK}" stroke-width="1.6"/>'
             + _fern(32, ground, 86, 16) + _fern(270, ground, 76, -14) + litter
             + f'<path d="M250 {ground - 2} v-14 M242 {ground - 14} q8 -14 16 0 z" fill="#fff" {k}/>')
    river = (f'<path d="M0 {water} H{W}" stroke="{INK}" stroke-width="2.5"/>'
             + "".join(f'<path d="M{8 + 56 * i + (18 if j % 2 else 0)} {water + 82 + 30 * j} q13 -10 26 0 t26 0" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                       for j in range(3) for i in range(5))
             + "".join(f'<ellipse cx="{x}" cy="{water + 4}" rx="{rx}" ry="12" fill="#fff" {k}/>' for x, rx in [(36, 24), (262, 28)])
             + "".join(f'<path d="M{x} {water + 2} q{d} -26 {d * 2} -46" fill="none" stroke="{INK}" stroke-width="2.4"/>' for x, d in [(140, -4), (150, 3), (160, 8)]))
    labels = ""
    for (L, a, b), (y0, _) in zip(LAYERS, bands):
        labels += (f'<rect x="8" y="{y0 + 10}" width="{W - 16}" height="54" rx="12" fill="#fff" stroke="{FOREST}" stroke-width="2.5"/>'
                   f'<rect x="8" y="{y0 + 10}" width="54" height="54" rx="12" fill="{GOLD}" stroke="{FOREST}" stroke-width="2.5"/>'
                   f'<text x="35" y="{y0 + 50}" text-anchor="middle" font-family="\'Baloo 2\'" font-weight="800" font-size="36" fill="{FOREST}">{L}</text>'
                   f'<text x="72" y="{y0 + 34}" font-family="\'Baloo 2\'" font-weight="800" font-size="19" fill="{FOREST}">{E(a)}</text>'
                   f'<text x="72" y="{y0 + 55}" font-family="Andika" font-size="16" fill="{INK}">{E(b)}</text>')
    seps = "".join(f'<path d="M0 {y} H{W}" stroke="{FOREST}" stroke-width="2.5" stroke-dasharray="10 7"/>' for _, y in bands[:3])
    return (f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" style="display:block">'
            f'<clipPath id="fclip"><rect x="0" y="0" width="{W}" height="{H}" rx="16"/></clipPath>'
            f'<g clip-path="url(#fclip)">{trunks}{under}{canopy}{vines}{floor}{river}{seps}</g>{labels}'
            f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="16" fill="none" stroke="{INK}" stroke-width="3"/></svg>')


def p42():
    cards = "".join(f'<div class="box" style="padding:6pt;background:#fff;display:flex;align-items:center;gap:6pt;min-height:0">'
                    f'{med(s, "25mm")}<div style="flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:6pt">'
                    f'<div style="line-height:1">{name_tag(en(s), 11.5)}</div><div class="wb" style="width:30pt;height:26pt"></div></div></div>'
                    for s in LAYER_ANIMALS)
    bear = (f'<div class="box" style="padding:12pt 8pt 6pt;background:#fff;display:flex;align-items:center;gap:8pt;grid-column:1/3"><div class="tab">{level(3)} Bonus</div>'
            f'{med("sun_bear", "21mm")}<div style="font-size:11pt;flex:1;line-height:1.25">The <b>sun bear</b> uses <b>two</b> layers. Write two letters!</div>'
            f'<div class="wb" style="width:30pt;height:26pt"></div><div class="wb" style="width:30pt;height:26pt"></div></div>')
    right = (f'<div style="flex:1;min-width:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,minmax(0,1fr)) auto;gap:8pt">'
             f'{cards}{bear}</div>')
    body = f'<div style="flex:1;min-height:0;display:flex;gap:11pt"><div style="width:70mm;flex:none">{forest_svg()}</div>{right}</div>'
    lay = {s: fact("layer", s) for s in LAYER_ANIMALS + ["sun_bear"]}
    key = {"Layers": " · ".join(f"{en(s)} {('C or D' if v == 'CD' else v)}" for s, v in lay.items() if s != "sun_bear")
           + " · Bonus: sun bear A and C"}
    return page(titled("Who Lives Where?", 3),
                "A rainforest has layers, like a tall building. Write the letter of the place where each animal spends most of its time.", body, 42), key


# --- p43 Word search -------------------------------------------------------------------------------------
WS_ACROSS = ["ORANGUTAN", "HORNBILL", "PANGOLIN", "TARSIER", "GIBBON"]
WS_DOWN = ["SIAMANG", "COLUGO", "PYTHON", "TAPIR", "TIGER"]
WS_DIAG = ["KANCIL", "GAJAH"]  # Malay bonus words (Kancil = mouse-deer, Gajah = elephant)
WN = 12
DIRS = {"A": (0, 1), "D": (1, 0), "G": (1, 1)}


def make_words(seed=43):
    rnd = random.Random(seed)
    jobs = [(w, "A") for w in WS_ACROSS] + [(w, "D") for w in WS_DOWN] + [(w, "G") for w in WS_DIAG]
    jobs.sort(key=lambda j: -len(j[0]))
    for _ in range(2000):
        g, placed, ok = [[None] * WN for _ in range(WN)], {}, True
        for wd, d in jobs:
            dy, dx = DIRS[d]
            for _ in range(400):
                r = rnd.randrange(WN - dy * (len(wd) - 1))
                c = rnd.randrange(WN - dx * (len(wd) - 1))
                cells = [(r + dy * i, c + dx * i) for i in range(len(wd))]
                if all(g[y][x] in (None, ch) for (y, x), ch in zip(cells, wd)):
                    for (y, x), ch in zip(cells, wd):
                        g[y][x] = ch
                    placed[wd] = cells
                    break
            else:
                ok = False
                break
        if not ok:
            continue
        for y in range(WN):
            for x in range(WN):
                g[y][x] = g[y][x] or rnd.choice("BDEFHLMRSUWY")
        if all(count_word(g, w) == 1 for w in placed):
            return g, placed
    raise AssertionError("word search failed")


def count_word(g, w):
    n = 0
    for y in range(WN):
        for x in range(WN):
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if (dy or dx) and all(0 <= y + dy * i < WN and 0 <= x + dx * i < WN and g[y + dy * i][x + dx * i] == ch for i, ch in enumerate(w)):
                        n += 1
    return n


WGRID, WPLACED = make_words()


def words_svg(size, solved=False):
    cell = size / WN
    hl = ""
    if solved:
        for cells in WPLACED.values():
            (y0, x0), (y1, x1) = cells[0], cells[-1]
            hl += (f'<line x1="{(x0 + .5) * cell:.1f}" y1="{(y0 + .5) * cell:.1f}" x2="{(x1 + .5) * cell:.1f}" y2="{(y1 + .5) * cell:.1f}" '
                   f'stroke="#D3302F" stroke-opacity=".75" stroke-width="{cell * .62:.1f}" stroke-linecap="round"/>')
    txt = "".join(f'<text x="{(x + .5) * cell:.1f}" y="{(y + .5) * cell:.1f}" dy=".36em" text-anchor="middle" font-family="Andika" '
                  f'font-weight="700" font-size="{cell * .58:.1f}">{WGRID[y][x]}</text>' for y in range(WN) for x in range(WN))
    return (f'<svg viewBox="0 0 {size} {size}" width="100%" height="100%" style="display:block">'
            f'<rect x="1" y="1" width="{size - 2}" height="{size - 2}" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/>{hl}{txt}</svg>')


def p43():
    def words(ws):
        return "".join(f'<div style="display:flex;align-items:center;gap:5pt;font-size:12pt;margin:2pt 0"><div class="tick" style="width:14pt;height:14pt"></div>{w}</div>' for w in ws)
    def head(t, n):
        return f'<div style="font-family:\'Baloo 2\';font-weight:800;color:{FOREST};font-size:13pt;margin:6pt 0 2pt">{t}</div>{level(n)}'
    side = box("Find these words", head("Across →", 2) + words(WS_ACROSS) + head("Down ↓", 2) + words(WS_DOWN) + head("Malay words (slanting)", 3)
               + words(WS_DIAG) + '<div style="font-size:10pt;line-height:1.25;margin-top:3pt">Kancil = mouse-deer<br>Gajah = elephant</div>',
               "width:47mm;flex:none")
    grid = f'<div style="flex:1;min-width:0;display:flex;align-items:center;justify-content:center"><div style="width:100%;aspect-ratio:1">{words_svg(600)}</div></div>'
    body = f'<div style="flex:1;min-height:0;display:flex;gap:11pt;align-items:center">{side}{grid}</div>'
    return page("Rainforest Word Search", "Find the animal names. Tick each word when you find it.", body, 43), {"words": words_svg(600, True)}


# --- p45 Record breakers -----------------------------------------------------------------------------------
RECORDS = [("reticulated_python", ["water_monitor", "flying_dragon"]), ("gaur", ["malayan_tapir", "lesser_mouse_deer"]),
           ("sun_bear", ["asian_elephant", "gaur"]), ("siamang", ["white_handed_gibbon", "sunda_slow_loris"]),
           ("lesser_mouse_deer", ["gaur", "malayan_tapir"]), ("water_monitor", ["flying_dragon", "reticulated_python"]),
           ("atlas_moth", ["orchid_mantis", "blue_crowned_hanging_parrot"]), ("asian_elephant", ["malayan_tapir", "gaur"])]


def p45():
    rnd = random.Random(45)
    cards, key = "", []
    for i, (champ, others) in enumerate(RECORDS, 1):
        assert champ not in others and len(set(others)) == 2
        three = [champ] + others
        rnd.shuffle(three)
        key.append(f"{i}. {en(champ)} (p{PAGE_OF[champ]})")
        cards += (f'<div class="box" style="padding:7pt 8pt;background:#fff;display:flex;flex-direction:column;justify-content:space-between;min-height:0">'
                  f'<div style="display:flex;gap:6pt;align-items:flex-start"><div class="num">{i}</div>'
                  f'<div style="font-family:\'Baloo 2\';font-weight:700;font-size:12.5pt;line-height:1.1">{E(fact("record", champ))}</div></div>'
                  f'<div style="display:flex;justify-content:space-around">' + "".join(med(s, "27mm") for s in three) + '</div></div>')
    grid = f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,minmax(0,1fr));gap:9pt">{cards}</div>'
    body = grid + tapi_says("Not sure? Each champion's Wild Facts are on its animal page.")
    return page(titled("Record Breakers of Malaysia", 3), "Read each record. Circle the animal that holds it.", body, 45), {"Records": " · ".join(key)}


# --- p48 Answer key -----------------------------------------------------------------------------------------
def p48(keys):
    small = "font-size:9.8pt;line-height:1.3"

    def text(pno, title, lines):
        return box(f"Page {pno} · {title}", f'<div style="{small}">' + "<br>".join(E(l) for l in lines) + "</div>", "flex:none")

    def pic_box(pno, title, svg, h="54mm"):
        return box(f"Page {pno} · {title}", f'<div style="height:{h};display:flex;justify-content:center"><div style="height:100%;aspect-ratio:1">{svg}</div></div>', "flex:none")
    k = keys
    left = (text(35, "Shadows & close-ups", [f"Shadows: {k[35]['Shadows']}", f"Close-ups: {k[35]['Close-ups']}"])
            + text(36, "Count", [k[36]["Count"]]) + text(38, "Who eats what", k[38]["Who eats what"].split(" · "))
            + text(39, "Day or night", k[39]["Day or night"].split(" · ")) + text(42, "Layers", [k[42]["Layers"]])
            + text(45, "Record breakers", k[45]["Records"].split(" · ")) + text(41, "Other half", [k[41]["Other half"]]))
    right = (pic_box(37, "Maze", k[37]["maze"], "46mm") + pic_box(44, "Maze", k[44]["maze"], "52mm")
             + pic_box(43, "Word search", k[43]["words"], "56mm") + pic_box(40, "Dot-to-dot", k[40]["dots"], "36mm").replace("aspect-ratio:1", "aspect-ratio:1.6"))
    body = (f'<div style="flex:1;min-height:0;display:flex;gap:11pt">'
            f'<div style="flex:1.25;min-width:0;display:flex;flex-direction:column;gap:12pt">{left}</div>'
            f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:12pt">{right}</div></div>')
    return page("Answer Key", "", body, 48)


def build(passport, certificate):
    pages, keys = {}, {}
    for n, f in [(35, p35), (36, p36), (37, p37), (38, p38), (39, p39), (40, p40), (41, p41), (42, p42), (43, p43), (44, p44), (45, p45)]:
        pages[n], keys[n] = f()
    pages[46], pages[47], pages[48] = passport, certificate, p48(keys)
    return pages
