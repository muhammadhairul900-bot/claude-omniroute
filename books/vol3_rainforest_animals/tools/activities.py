"""Vol. 3 Edition 3.2: the Ranger Trail activity section, pages 35-48.

Every activity page is a function returning (html, key). The key feeds the generated answer key on
page 48, so a page and its answers can never drift apart. Every fact an activity relies on is in
ACT_FACTS with a source; the build stops if an activity uses an animal or a fact that is not there.

Art comes from art/act (made by tools/act_art.py from the 30 Canva drawings), plus the six Tapi poses
(art/canva/tapi_*.png) for the guide.
"""
import json
import random
from collections import deque
from pathlib import Path

from extra_pages import page, E, BY_SLUG, PAGE_OF, tapi_says, art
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
AGES = {1: "Sprout", 2: "Explorer", 3: "Ranger"}


def level(n):
    return (f'<span style="display:inline-flex;align-items:center;gap:2pt;border:1.6px solid {FOREST};border-radius:9pt;padding:1pt 6pt;'
            f'font-family:\'Baloo 2\';font-weight:700;font-size:10pt;color:{FOREST};background:#fff;vertical-align:middle;white-space:nowrap">'
            + LEAF * n + f'&nbsp;{AGES[n]}</span>')


def titled(title, n):
    return f'{E(title)} <span style="font-size:0;vertical-align:middle">&nbsp;</span>{level(n)}'


def progress(stop):
    """Tapi's Ranger Trail: 11 leaves on a winding path; the current stop is gold and bigger."""
    x0, x1 = 232, 640
    xs = [x0 + i * (x1 - x0) / 10 for i in range(11)]
    path = "M" + " ".join(f"{x:.0f},{17 + (4 if i % 2 else -4)}" for i, x in enumerate(xs))
    leaves = ""
    for i, x in enumerate(xs, 1):
        y = 17 + (4 if (i - 1) % 2 else -4)
        s = 1.25 if i == stop else .8
        fill = GOLD if i == stop else "#fff"
        leaves += (f'<g transform="translate({x:.0f} {y}) scale({s})"><path d="M-9 8 C-9 -3 -2 -8 9 -8 C9 3 2 8 -9 8Z" fill="{fill}" '
                   f'stroke="{FOREST}" stroke-width="2"/><path d="M-9 8 L4 -4" stroke="{FOREST}" stroke-width="1.6"/></g>')
    return (f'<svg class="trail" viewBox="0 0 740 34" width="100%" style="height:24pt;margin:5pt 0 1pt">'
            f'<text x="2" y="23" font-family="\'Baloo 2\'" font-weight="800" font-size="17" fill="{FOREST}">TAPI\'S RANGER TRAIL</text>'
            f'<text x="738" y="23" text-anchor="end" font-family="\'Baloo 2\'" font-weight="800" font-size="16" fill="{FOREST}">Stop {stop} of 11</text>'
            f'<path d="{path}" fill="none" stroke="{FOREST}" stroke-width="2" stroke-dasharray="5 5"/>{leaves}</svg>')


MISSIONS = {35: (1, "Shadows at the Forest Gate"), 36: (2, "Count at the Fig Tree"), 37: (3, "Pangolin's Supper"),
            38: (4, "Lunchtime in the Forest"), 39: (5, "Day Shift, Night Shift"), 40: (6, "Who's Hiding in the Mist?"),
            41: (7, "Fix the Torn Photos"), 42: (8, "Find Everyone a Home"), 43: (9, "Ranger's Name Hunt"),
            44: (10, "Dad Hornbill's Figs"), 45: (11, "Forest Champions")}
TIPS = {
    35: "Ask: How did you know which shadow it was? Look at the wings, tail and feet together.",
    36: "Count together. Point to each animal once, then colour one stone for it.",
    37: "Ask: Which way did you turn? Why not the other path? Trying again after a dead end is what explorers do.",
    38: "Ask: Which animal eats more than one food? Which food do two animals share?",
    39: "Ask: What do night animals need to find food in the dark?",
    40: "Let your child count the dots out loud. Then ask: What colours do you think it really is?",
    41: "Ask: What is the same on both sides? Try holding a small mirror on the middle line.",
    42: "Ask: Why might a tarsier live low down and an orangutan high up?",
    43: "Say each word together first. Ask which letter it starts with, then hunt for that letter.",
    44: "This maze is hard. Praise careful work, like tracing the path with a finger before drawing.",
    45: "Ask: Which record surprised you most? Then visit that animal's page together.",
}


def mpage(pno, lv, sub, body):
    """An activity page: mission title, level badge, the trail progress strip and a grown-up tip."""
    stop, name = MISSIONS[pno]
    title = titled(name, lv) if lv else E(name)
    tip = (f'<div style="flex:none;margin-top:8pt;border:1.6px dashed {TEAL};border-radius:10pt;padding:3pt 10pt;font-size:10pt;line-height:1.3">'
           f'<b style="color:{TEAL};font-family:\'Baloo 2\'">Grown-up tip:</b> {E(TIPS[pno])}</div>')
    foot = (f'<div class="foot"><div>Colour · Learn · Explore</div>'
            f'<div>Little Blooms by Legacy · Rainforest Animals of Malaysia · Vol. 3 &nbsp; <span class="pno">{pno}</span></div></div>')
    return (f'<section class="page"><div class="ptitle">{title}</div><div class="psub">{sub}</div>{progress(stop)}'
            f'<div class="body">{body}{tip}</div>{foot}</section>')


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
    # --- Sprout: four shadows hidden in a dusk forest strip, matched to four ranger photos.
    W, H = 700, 300
    trees = ""
    for tx in (120, 360, 600):
        trees += f'<path d="M{tx - 16} {H} V70 M{tx + 16} {H} V70" stroke="{INK}" stroke-width="3" fill="none"/>'
        trees += "".join(f'<path d="M{tx + 16 * s} {y} q{8 * s} -6 {4 * s} -14" stroke="{INK}" stroke-width="2" fill="none"/>' for s in (-1, 1) for y in (150, 230))
    branch = f'<path d="M376 120 C430 110 480 116 520 104" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    crowns = _crown(80, 40, 120, 52, 12, 22, 351) + _crown(350, 30, 130, 50, 12, 22, 352) + _crown(620, 40, 120, 52, 12, 22, 353)
    ground = (f'<path d="M0 270 Q120 262 240 270 T480 268 T700 270" fill="none" stroke="{INK}" stroke-width="3"/>'
              + _fern(250, 270, 50, -1) + _fern(470, 270, 46, 1)
              + f'<image href="{art("tapi_peek")}" x="8" y="166" width="116" height="102" style="mix-blend-mode:multiply"/>')
    spots = [("atlas_moth", 132, 150, 110, 70), ("colugo", 200, 66, 120, 80), ("large_flying_fox", 478, 108, 60, 82),
             ("sunda_pangolin", 560, 196, 90, 76)]
    shadows = ""
    for i, (s, x, y, w, h) in enumerate(spots, 1):
        shadows += (f'<image href="{img("sil_" + s)}" x="{x}" y="{y}" width="{w}" height="{h}" style="mix-blend-mode:multiply"/>'
                    f'<circle cx="{x + 4}" cy="{y + 4}" r="15" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
                    f'<text x="{x + 4}" y="{y + 4}" dy=".36em" text-anchor="middle" font-family="\'Baloo 2\'" font-weight="800" font-size="19">{i}</text>')
    scene = (f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" style="display:block">'
             f'<clipPath id="c35"><rect width="{W}" height="{H}" rx="14"/></clipPath><g clip-path="url(#c35)">{trees}{branch}{crowns}{ground}{shadows}</g>'
             f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="14" fill="none" stroke="{INK}" stroke-width="2.5"/></svg>')
    order = SHADOWS[:]
    random.Random(35).shuffle(order)
    photos = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:3pt">'
                     f'<div style="border:2px solid {INK};background:#fff;padding:4pt 4pt 10pt;transform:rotate({r}deg);box-shadow:3px 3px 0 #D9D9D9">'
                     f'{pic("iso_" + s, "34mm", "22mm")}</div><b style="font-family:\'Baloo 2\';font-size:15pt;color:{FOREST}">{LETTERS[i]}</b></div>'
                     for i, (s, r) in enumerate(zip(order, (-3, 2, -2, 3))))
    k1 = {i: LETTERS[order.index(s)] for i, (s, *_) in enumerate(spots, 1)}
    top = box(f"{level(1)} Find 4 shadows in the forest. Draw a line from each shadow to its photo",
              f'<div style="height:62mm">{scene}</div><div style="display:flex;justify-content:space-around;margin-top:6pt">{photos}</div>',
              "flex:none")
    # --- Explorer: close-ups seen through binoculars.
    def bino(z):
        return (f'<svg viewBox="0 0 160 96" style="width:40mm;height:24mm;flex:none;display:block"><defs><clipPath id="b{z}">'
                f'<circle cx="50" cy="48" r="44"/><circle cx="110" cy="48" r="44"/></clipPath></defs>'
                f'<image href="{img("zoom_" + z)}" x="20" y="-12" width="120" height="120" clip-path="url(#b{z})" preserveAspectRatio="xMidYMid slice"/>'
                f'<circle cx="50" cy="48" r="44" fill="none" stroke="{FOREST}" stroke-width="4"/><circle cx="110" cy="48" r="44" fill="none" stroke="{FOREST}" stroke-width="4"/>'
                f'<rect x="68" y="6" width="24" height="14" rx="5" fill="#fff" stroke="{FOREST}" stroke-width="3"/></svg>')
    l2, k2 = match_rows([(s, bino(z)) for z, s in CLOSE], [(s, name_tag(en(s))) for _, s in CLOSE], seed=53)
    bottom = box(f"{level(2)} Look through the binoculars. Whose close-up is this?", l2, "flex:1;display:flex;flex-direction:column;margin-top:14pt")
    body = top + bottom
    key = {"Shadows": " · ".join(f"{n}–{l}" for n, l in k1.items()), "Close-ups": " · ".join(f"{n}–{l}" for n, l in k2.items())}
    return mpage(35, 0, "Tapi is peeking out at the forest gate. Tapi's friends are hiding too: can you find their shadows?", body), key


def fig_tree(W, H):
    """A big fig tree for the counting page: trunk with buttress roots, branches, a leafy crown and figs."""
    k = f'fill="#fff" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"'
    trunk = (f'<path d="M{W / 2 - 46} {H - 40} C{W / 2 - 40} {H - 160} {W / 2 - 34} {H - 300} {W / 2 - 30} 200 L{W / 2 + 30} 200 '
             f'C{W / 2 + 34} {H - 300} {W / 2 + 40} {H - 160} {W / 2 + 46} {H - 40} '
             f'C{W / 2 + 70} {H - 30} {W / 2 + 110} {H - 22} {W / 2 + 130} {H - 18} L{W / 2 - 130} {H - 18} '
             f'C{W / 2 - 110} {H - 22} {W / 2 - 70} {H - 30} {W / 2 - 46} {H - 40}Z" {k}/>')
    bark = "".join(f'<path d="M{W / 2 + dx} {y} q4 18 0 36" stroke="{INK}" stroke-width="2" fill="none"/>'
                   for dx, y in [(-14, 250), (10, 300), (-6, 360), (14, 410), (-16, 440)])
    branches = (f'<path d="M{W / 2 - 20} 230 C{W / 2 - 90} 220 {W / 2 - 170} 230 {W / 2 - 250} 212" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                f'<path d="M{W / 2 - 20} 230 C{W / 2 - 90} 220 {W / 2 - 170} 230 {W / 2 - 250} 212" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
                f'<path d="M{W / 2 + 20} 214 C{W / 2 + 90} 204 {W / 2 + 170} 214 {W / 2 + 250} 196" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                f'<path d="M{W / 2 + 20} 214 C{W / 2 + 90} 204 {W / 2 + 170} 214 {W / 2 + 250} 196" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>')
    crown = (_crown(W / 2 - 200, 110, 140, 70, 13, 22, 361) + _crown(W / 2 + 200, 100, 140, 70, 13, 22, 362)
             + _crown(W / 2, 80, 170, 78, 15, 24, 363))
    figs = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
                   for x, y in [(160, 140), (240, 160), (300, 120), (420, 140), (470, 112), (560, 150), (610, 120), (360, 150)])
    ground = (f'<path d="M0 {H - 18} H{W}" stroke="{INK}" stroke-width="3"/>' + _fern(70, H - 18, 48, 1) + _fern(W - 70, H - 18, 48, -1))
    return trunk + bark + branches + crown + figs + ground


# --- p36 Count the animals (I-spy) -----------------------------------------------------------------
COUNTS = [("atlas_moth", 3), ("rajah_brookes_birdwing", 5), ("colugo", 2), ("sunda_pangolin", 4), ("large_flying_fox", 6)]


# (x, y, w, h) slots in a 700 x 520 scene: bats hang under the branches, butterflies fly, colugos cling to the
# trunk, pangolins walk on the ground.
COUNT_SLOTS = {
    "large_flying_fox": [(110, 224, 46, 62), (190, 228, 46, 62), (258, 232, 46, 62), (412, 214, 46, 62), (482, 216, 46, 62), (548, 208, 46, 62)],
    "rajah_brookes_birdwing": [(20, 300, 90, 52), (600, 290, 90, 52), (150, 330, 86, 50), (470, 330, 90, 52), (20, 20, 90, 52)],
    "atlas_moth": [(600, 20, 90, 54), (566, 372, 90, 54), (110, 432, 80, 50)],
    "colugo": [(240, 300, 84, 58), (376, 340, 84, 58)],
    "sunda_pangolin": [(30, 446, 66, 56), (196, 448, 66, 56), (438, 448, 66, 56), (610, 446, 66, 56)],
}


def p36():
    W, H = 700, 520
    placed, boxes = "", []
    for s, k in COUNTS:
        slots = COUNT_SLOTS[s]
        assert len(slots) == k, s
        for x, y, w, h in slots:
            placed += f'<image href="{img("iso_" + s)}" x="{x}" y="{y}" width="{w}" height="{h}" style="mix-blend-mode:multiply"/>'
            boxes.append((x, y, x + w, y + h))
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], f"animals overlap: {a} {b}"
    scene = (f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" style="display:block">'
             f'<clipPath id="c36"><rect width="{W}" height="{H}" rx="14"/></clipPath><g clip-path="url(#c36)">{fig_tree(W, H)}{placed}</g>'
             f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="14" fill="none" stroke="{INK}" stroke-width="2.5"/></svg>')
    stones = "".join(f'<circle cx="{14 + i * 27}" cy="13" r="11" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                     f'<text x="{14 + i * 27}" y="13" dy=".36em" text-anchor="middle" font-family="Andika" font-size="11" fill="{SOFT}">{i + 1}</text>'
                     for i in range(10))
    track = "".join(f'<div style="display:flex;align-items:center;gap:6pt;height:11mm">{pic("iso_" + s, "16mm", "10mm")}'
                    f'<div style="width:36mm;font-size:10.5pt;line-height:1.05">{E(en(s))}</div>'
                    f'<svg viewBox="0 0 280 26" style="height:9mm;flex:1;display:block">{stones}</svg></div>' for s, _ in COUNTS)
    total = sum(k for _, k in COUNTS)
    most = max(COUNTS, key=lambda c: c[1])
    assert sum(1 for _, k in COUNTS if k == most[1]) == 1
    body = (f'<div style="flex:1;min-height:0">{scene}</div>'
            + box(f"{level(1)} Colour one stone for each animal you find", track, "flex:none;margin-top:13pt")
            + box(f"{level(2)} Bonus", f'<div style="display:flex;align-items:center;gap:10pt"><div style="font-size:12.5pt;flex:1">'
                  f'How many animals altogether? Which animal did you find the most?</div><div class="wb"></div></div>', "margin-top:13pt;flex:none"))
    key = {"Count": " · ".join(f"{en(s)} {k}" for s, k in COUNTS) + f" · Bonus: {total} altogether; most: {en(most[0])}"}
    return mpage(36, 0, "Lots of animals visit the fig tree. Find them all and count each kind.", body), key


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


def maze_svg(walls, n, size, path=None, start_icon="", goal_icon="", wall=7, deco="", pad_k=1.3):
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
    pad = c * pad_k
    return (f'<svg viewBox="{-pad:.1f} {-pad:.1f} {size + 2 * pad:.1f} {size + 2 * pad:.1f}" width="100%" height="100%" style="display:block">'
            f'{deco}{start_icon}{goal_icon}<path d="{lines}" fill="none" stroke="{INK}" stroke-width="{wall}" stroke-linecap="round"/>{sol}</svg>')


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


def ant(x, y, s):
    k = f'fill="{INK}"'
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})"><ellipse cx="-7" cy="0" rx="4" ry="3.4" {k}/><ellipse cx="0" cy="0" rx="3" ry="2.6" {k}/>'
            f'<ellipse cx="8" cy="0" rx="5.4" ry="4.2" {k}/>'
            + "".join(f'<path d="M0 0 l{dx} {dy}" stroke="{INK}" stroke-width="1.4"/>' for dx, dy in [(-5, 6), (0, 7), (5, 6), (-5, -6), (0, -7), (5, -6)])
            + f'<path d="M-9 -2 l-4 -5 M-8 -3 l0 -6" stroke="{INK}" stroke-width="1.3" fill="none"/></g>')


def maze_page(n, seed, maxb, pno, lv, sub, start_html, goal_draw, story, deco=None, pad_k=1.3):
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
    extra, key_extra = deco(walls, path, size, c) if deco else ("", {})
    kw = dict(start_icon=arrow_in(c / 2, 0, c * 1.1), goal_icon=goal, wall=max(5, 9 - n // 3), deco=extra, pad_k=pad_k)
    svg = maze_svg(walls, n, size, **kw)
    body = (f'<div style="display:flex;align-items:center;gap:10pt;flex:none">{start_html}'
            f'<p class="txt" style="flex:1;margin:0">{story}</p></div>'
            f'<div style="flex:1;min-height:0;display:flex;justify-content:center;margin-top:6pt"><div style="height:100%;aspect-ratio:1">{svg}</div></div>')
    key = {"maze": maze_svg(walls, n, size, path=path, **kw)}
    key.update(key_extra)
    return mpage(pno, lv, sub, body), key


def floor_deco(walls, path, size, c):
    """Forest-floor frame for the pangolin maze, plus ants: 5 on the right path and 3 in dead ends."""
    rnd = random.Random(370)
    on = path[1:-1]
    pick = [on[round(i * (len(on) - 1) / 4)] for i in range(5)]
    off = [cell for cell in walls if cell not in path]
    rnd.shuffle(off)
    ants = "".join(ant((x + .5) * c, (y + .5) * c, c / 46) for x, y in pick + off[:3])
    p = c * 1.3
    frame = (_fern(-p * .55, size + p * .95, p * 1.1, 1) + _fern(size + p * .55, size + p * .95, p * 1.1, -1)
             + _fern(-p * .55, p * 1.4, p * .9, 1) + _fern(size + p * .55, p * 1.4, p * .9, -1)
             + f'<g transform="translate({size * .3:.0f} {size + p * .62:.0f})"><rect x="0" y="-16" width="{size * .3:.0f}" height="32" rx="16" fill="#fff" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="{size * .3:.0f}" cy="0" rx="10" ry="16" fill="#fff" stroke="{INK}" stroke-width="3"/>'
             f'<path d="M30 -6 h60 M70 6 h70" stroke="{INK}" stroke-width="2" fill="none"/></g>')
    return frame + ants, {"ants": f"{len(pick)} ants on the right path"}


def tree_deco(walls, path, size, c):
    """The hornbill maze sits inside a tall fig tree: crown above, bark at the sides, figs in some cells."""
    rnd = random.Random(440)
    p = c * 2.2
    crown = "".join(_crown(x, -p * .62, size * .2, p * .4, 10, c * .7, 441 + i) for i, x in enumerate((size * .12, size * .5, size * .88)))
    bark = "".join(f'<path d="M{xx:.0f} {y:.0f} q{6 * sgn} 20 0 40" stroke="{INK}" stroke-width="3" fill="none"/>'
                   for sgn, xx in ((1, -p * .55), (-1, size + p * .55)) for y in range(int(size * .1), int(size), 90))
    sides = (f'<path d="M{-p * .3:.0f} {-p * .2:.0f} V{size + p * .6:.0f} M{size + p * .3:.0f} {-p * .2:.0f} V{size + p * .6:.0f}" '
             f'stroke="{INK}" stroke-width="4" fill="none"/>')
    cells = [cell for cell in walls if cell not in ((0, 0), (len(walls) ** .5 - 1,) * 2)]
    rnd.shuffle(cells)
    figs = "".join(f'<circle cx="{(x + .5) * c:.1f}" cy="{(y + .5) * c:.1f}" r="{c * .16:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                   f'<circle cx="{(x + .5) * c:.1f}" cy="{(y + .5) * c:.1f}" r="{c * .04:.1f}" fill="{INK}"/>' for x, y in cells[:14])
    return crown + bark + sides + figs, {}


def p37():
    return maze_page(6, 3700, 3, 37, 1, "Start at the green arrow. Find the way to the termite mound.",
                     pic("iso_sunda_pangolin", "44mm", "34mm"), lambda x, y, c: termite_mound(x, y + c * .9, c * 1.1),
                     "The Sunda pangolin eats <b>ants and termites</b>. It is hungry! Help it walk to the termite mound. "
                     "<b>Ranger bonus:</b> count the ants you pass on the right path.", deco=floor_deco)


def p44():
    return maze_page(12, 4400, 99, 44, 3, "Start at the green arrow. Find the way to the nest hole in the tree.",
                     med("rhinoceros_hornbill", "26mm"), lambda x, y, c: nest_tree(x, y + c * .55, c * 1.2),
                     "Mum hornbill stays sealed inside a tree hole with her eggs. Dad brings her <b>figs</b> through a small slit. "
                     "Help Dad find the way down the fig tree!", deco=tree_deco, pad_k=2.2)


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
    order = EATERS[:]
    random.Random(38).shuffle(order)
    vine = "".join(_leaf(20 + i * 52, 6 + (i % 2) * 6, 26, 70 + (i % 3) * 20) for i in range(14))
    grass = "".join(f'<path d="M{x} 40 q3 -16 8 -22 M{x + 8} 40 q2 -12 -2 -20" stroke="{INK}" stroke-width="2" fill="none"/>' for x in range(10, 720, 38))
    stations = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2pt">'
                       f'<div style="width:22mm;height:22mm;border:2px solid {FOREST};border-radius:12pt;background:#fff;padding:3mm">{food_icon(f)}</div>'
                       f'<div style="font-size:10.5pt;font-weight:700;text-align:center;line-height:1;height:2em">{t}</div>{DOT}</div>' for f, t in FOODS)
    eaters = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:3pt">{DOT}{med(s, "26mm")}'
                     f'<div style="text-align:center;height:2.2em;line-height:1.05">{name_tag(en(s), 11.5)}</div></div>' for s in order)
    scene = (f'<div class="box" style="flex:1;min-height:0;background:#fff;padding:0;display:flex;flex-direction:column;overflow:hidden">'
             f'<svg viewBox="0 0 740 40" style="width:100%;height:12mm;display:block;flex:none">{vine}</svg>'
             f'<div style="display:flex;justify-content:space-around;flex:none;padding:0 6pt">{stations}</div>'
             f'<div style="flex:1;min-height:14mm"></div>'
             f'<div style="display:flex;justify-content:space-around;flex:none;padding:0 6pt">{eaters}</div>'
             f'<svg viewBox="0 0 740 40" style="width:100%;height:10mm;display:block;flex:none">{grass}</svg></div>')
    chain = "".join(
        (f'<div style="display:flex;flex-direction:column;align-items:center"><div style="width:15mm;height:15mm">{food_icon(i)}</div>'
         f'<div style="font-size:10.5pt">{t}</div></div>' if i else
         f'<div style="display:flex;flex-direction:column;align-items:center">{med("orchid_mantis", "17mm")}<div style="font-size:10.5pt">orchid mantis</div></div>')
        + ('<div style="width:22mm;height:12mm;border:2px dashed #9A9A9A;border-radius:8pt"></div>' if i else "")
        for i, t in [("flower", "flower"), ("insect", "insect"), (None, "")])
    bonus = box(f"{level(3)} Bonus food chain", f'<div style="display:flex;align-items:center;justify-content:space-around">{chain}</div>'
                f'<div style="font-size:10.5pt;margin-top:3pt">Draw an arrow <b>→</b> in each dashed box: a plant is food for an insect, '
                f'and the insect is food for the mantis.</div>', "margin-top:13pt;flex:none")
    for s in EATERS:
        fact("eats", s)
    key = {"Who eats what": " · ".join(f"{en(s)}: " + ", ".join(dict(FOODS)[f].replace('&amp;', '&') for f in fact("eats", s)) for s in EATERS)
           + " · Bonus: flower → insect → orchid mantis"}
    return mpage(38, 2, "Draw an arrow <b>→</b> from each food to every animal that eats it. The arrow means <b>\"is food for\"</b>.",
                 scene + bonus), key


# --- p39 Day or Night? -------------------------------------------------------------------------------
SUN = (f'<svg viewBox="0 0 40 40" width="100%" height="100%"><circle cx="20" cy="20" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
       + "".join(f'<path d="M{20 + 11 * x:.1f} {20 + 11 * y:.1f} L{20 + 16 * x:.1f} {20 + 16 * y:.1f}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
                 for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)]) + '</svg>')
MOON = (f'<svg viewBox="0 0 40 40" width="100%" height="100%"><path d="M26 6 A15 15 0 1 0 34 28 A12 12 0 1 1 26 6Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
        f'<path d="M32 10 l1.2 2.6 2.6 1.2 -2.6 1.2 -1.2 2.6 -1.2 -2.6 -2.6 -1.2 2.6 -1.2Z" fill="{INK}"/></svg>')
DAYNIGHT = ["sunda_slow_loris", "bornean_orangutan", "colugo", "siamang", "flying_dragon", "western_tarsier", "white_handed_gibbon", "sunda_pangolin"]


def p39():
    def panel(day):
        W, H = 200, 620
        trees = _crown(40, H - 150, 60, 40, 9, 16, 391 + day) + _crown(160, H - 170, 60, 40, 9, 16, 393 + day)
        trunks = f'<path d="M34 {H} V{H - 120} M46 {H} V{H - 120} M154 {H} V{H - 140} M166 {H} V{H - 140}" stroke="{INK}" stroke-width="3" fill="none"/>'
        if day:
            sky = (f'<g transform="translate(60 70) scale(2.2)"><circle cx="0" cy="0" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
                   + "".join(f'<path d="M{12 * x:.1f} {12 * y:.1f} L{18 * x:.1f} {18 * y:.1f}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
                             for x, y in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)]) + '</g>'
                   f'<path d="M110 170 q10 -26 34 -14 q16 -18 34 2 q20 0 16 20 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
            shade, word = "", "DAY"
            sky += f'<image href="{art("tapi_sleep")}" x="8" y="{H / 2 + 44}" width="184" height="102" style="mix-blend-mode:multiply"/>'
            trees = _crown(40, H - 95, 56, 34, 9, 15, 391) + _crown(160, H - 105, 56, 34, 9, 15, 393)
            trunks = f'<path d="M34 {H} V{H - 70} M46 {H} V{H - 70} M154 {H} V{H - 80} M166 {H} V{H - 80}" stroke="{INK}" stroke-width="3" fill="none"/>'
        else:
            sky = (f'<path d="M150 46 A40 40 0 1 0 172 112 A32 32 0 1 1 150 46Z" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
                   + "".join(f'<path d="M{x} {y} l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
                             for x, y in [(40, 60), (90, 120), (60, 200), (150, 230), (30, 300), (120, 330)]))
            shade = "".join(f'<path d="M{x} 0 L{x - H} {H}" stroke="#C9C9C9" stroke-width="1.6"/>' for x in range(0, W + H, 22))
            word = "NIGHT"
        label = (f'<rect x="40" y="{H / 2 - 30}" width="120" height="60" rx="14" fill="#fff" stroke="{FOREST}" stroke-width="3"/>'
                 f'<text x="100" y="{H / 2}" dy=".36em" text-anchor="middle" font-family="\'Baloo 2\'" font-weight="800" font-size="34" fill="{FOREST}">{word}</text>')
        return (f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" style="display:block">'
                f'<clipPath id="c39{day}"><rect width="{W}" height="{H}" rx="14"/></clipPath><g clip-path="url(#c39{day})">{shade}{sky}{trunks}{trees}</g>'
                f'{label}<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="14" fill="none" stroke="{INK}" stroke-width="2.5"/></svg>')
    rows = "".join(f'<div style="display:flex;align-items:center;gap:6pt;min-height:0">{DOT}{med(s, "19mm")}'
                   f'<div style="flex:1;line-height:1.05">{name_tag(en(s), 11.5)}</div>{DOT}</div>' for s in DAYNIGHT)
    mid = f'<div style="display:grid;grid-template-rows:repeat(8,minmax(0,1fr));gap:3pt;min-height:0">{rows}</div>'
    scene = (f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 64mm 1fr;gap:9pt">'
             f'<div style="min-height:0">{panel(1)}</div>{mid}<div style="min-height:0">{panel(0)}</div></div>')
    bonus = box(f"{level(3)} Bonus", f'<div style="display:flex;align-items:flex-end;gap:8pt;font-size:13pt">Look at the night animals. '
                f'Many night animals have very big <div style="flex:1;border-bottom:1.6px solid {INK};height:20pt"></div>.</div>', "margin-top:12pt;flex:none")
    day = [en(s) for s in DAYNIGHT if fact("active", s) == "day"]
    night = [en(s) for s in DAYNIGHT if fact("active", s) == "night"]
    key = {"Day or night": "DAY: " + ", ".join(day) + " · NIGHT: " + ", ".join(night) + " · Bonus: eyes"}
    return mpage(39, 2, "Some animals work the day shift, some the night shift. Draw a line from each animal to <b>DAY</b> or <b>NIGHT</b>.",
                 scene + bonus), key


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
        labels.append([lx, ly])
    # 3.9: two numbers must never run together (22 and 23 read as "2322"): push close pairs apart sideways
    gap = W * .05
    for _ in range(20):
        moved = False
        for i in range(len(labels)):
            for j in range(i + 1, len(labels)):
                (ax, ay), (bx, by) = labels[i], labels[j]
                if abs(ay - by) < W * .03 and abs(ax - bx) < gap:
                    push = (gap - abs(ax - bx)) / 2 + 1
                    sgn = 1 if (bx >= ax) else -1
                    labels[i][0] -= sgn * push
                    labels[j][0] += sgn * push
                    moved = True
        if not moved:
            break
    for i, ((x, y), (lx, ly)) in enumerate(zip(pts, labels)):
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
    stems = "".join(f'<path d="M{x} 250 C{x - 8} 200 {x + 8} 150 {x} {90 + (i % 2) * 30}" stroke="{INK}" stroke-width="3.4" fill="none"/>'
                    + _leaf(x, 200 - (i % 2) * 20, 44, -30 if i % 2 else 210)
                    for i, x in enumerate((70, 200, 330)))
    garden = (f'<div style="display:flex;gap:10pt;align-items:stretch;flex:1;min-height:0">'
              f'<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMax meet" style="flex:1.3;height:100%;display:block">'
              f'<path d="M0 250 H400" stroke="{INK}" stroke-width="3"/>{stems}</svg>'
              f'<img src="{art("tapi_sniff")}" style="height:30mm;align-self:flex-end;mix-blend-mode:multiply" alt="">'
              f'<div style="flex:1;font-size:12pt;line-height:1.5"><b>1.</b> Draw a round middle on top of each stem.<br>'
              f'<b>2.</b> Add five petals around it.<br><b>3.</b> Colour your flowers.</div></div>')
    body = (f'<div style="height:112mm;flex:none">{dot_svg(s)}</div>'
            + box(f"{level(1)} Grow a garden for it", f'<div style="font-size:12pt;margin-bottom:4pt">This butterfly drinks sweet <b>nectar</b> from flowers.</div>{garden}',
                  "flex:1;margin:4pt 0 0;display:flex;flex-direction:column")
            + box("Who is it?", f'<div style="display:flex;align-items:flex-end;gap:8pt;font-size:12.5pt">Hint: it is Malaysia\'s national butterfly. Its name: '
                  f'<div style="flex:1;border-bottom:1.6px solid {INK};height:20pt"></div></div>'
                  f'<div style="font-size:10.5pt;margin-top:3pt">Check on page 48, then colour it with its real colours from page {PAGE_OF[s]}.</div>',
                  "flex:none;margin-top:13pt"))
    return (mpage(40, 2, "Someone is hiding in the mist. Join the dots from 1 to 30, then back to 1, to find out!", body),
            {"dots": dot_svg(s, True), "name": en(s)})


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
    rnd = random.Random(slug)
    tear = f"M{w} -30 " + " ".join(f"L{w + rnd.uniform(-12, 12):.0f} {y:.0f}" for y in range(-10, int(H) + 30, 26))
    frame = f'<rect x="-30" y="-30" width="{W + 60}" height="{H + 60:.0f}" fill="none" stroke="{INK}" stroke-width="4"/>'
    corners = "".join(f'<path d="M{x} {y} l{40 * sx} 0 l{-40 * sx} {40 * sy}Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
                      for x, y, sx, sy in [(-30, -30, 1, 1), (W + 30, -30, -1, 1), (-30, H + 30, 1, -1), (W + 30, H + 30, -1, -1)])
    return (f'<div style="height:{h_mm}mm;display:flex;justify-content:center"><svg viewBox="-36 -36 {W + 72} {H + 72:.0f}" height="100%" style="display:block">'
            f'<image href="{img("half_" + slug)}" x="0" y="{(H - h) / 2:.1f}" width="{w}" height="{h}"/>{grid}{frame}{corners}'
            f'<path d="{tear}" fill="none" stroke="{FOREST}" stroke-width="5" stroke-linejoin="round"/></svg></div>')


def p41():
    body = (box(f"{level(2)} Photo 1: atlas moth. Use the squares to help you", half_panel("atlas_moth", 12, 82)
                + '<div style="font-size:11pt;margin-top:3pt">Look closely at the shapes on the wing tip.</div>', "flex:none")
            + box(f"{level(3)} Photo 2: Rajah Brooke's birdwing. No squares this time!", half_panel("rajah_brookes_birdwing", 0, 70)
                  + '<div style="font-size:11pt;margin-top:3pt">Count the tooth-shaped bands, then draw the same number.</div>', "flex:none;margin-top:14pt")
            + f'<p class="txt" style="margin-top:8pt">Moths and butterflies are <b>symmetrical</b>: the left wings and the right wings match, like a mirror.</p>')
    key = {"Other half": f"Drawings will differ. Compare with the atlas moth on page {PAGE_OF['atlas_moth']} "
                         f"and the birdwing on page {PAGE_OF['rajah_brookes_birdwing']}."}
    return mpage(41, 0, "Oh no! The ranger's photos are torn. Draw the missing half of each wing.", body), key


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
    floor += f'<image href="{art("tapi_walk")}" x="{W - 128}" y="{ground - 70}" width="104" height="70" style="mix-blend-mode:multiply"/>'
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
    return mpage(42, 3, "Every animal needs a home! Write the letter of the place where each animal spends most of its time. Can you spot Tapi too?", body), key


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


WORD_PIC = {"ORANGUTAN": "bornean_orangutan", "HORNBILL": "rhinoceros_hornbill", "PANGOLIN": "sunda_pangolin", "TARSIER": "western_tarsier",
            "GIBBON": "white_handed_gibbon", "SIAMANG": "siamang", "COLUGO": "colugo", "PYTHON": "reticulated_python", "TAPIR": "malayan_tapir",
            "TIGER": "malayan_tiger", "KANCIL": "lesser_mouse_deer", "GAJAH": "asian_elephant"}


def p43():
    def words(ws):
        return "".join(f'<div style="display:flex;align-items:center;gap:5pt;font-size:12pt;margin:2pt 0">{med(WORD_PIC[w], "11mm")}'
                       f'<div class="tick" style="width:13pt;height:13pt"></div>{w}</div>' for w in ws)
    def head(t, n):
        return f'<div style="font-family:\'Baloo 2\';font-weight:800;color:{FOREST};font-size:13pt;margin:5pt 0 1pt">{t}</div>{level(n)}'
    side = box("Find these words", head("Across →", 2) + words(WS_ACROSS) + head("Down ↓", 2) + words(WS_DOWN) + head("Malay words (slanting)", 3)
               + words(WS_DIAG) + '<div style="font-size:10pt;line-height:1.25;margin-top:3pt">Kancil = mouse-deer<br>Gajah = elephant</div>',
               "width:56mm;flex:none")
    grid = f'<div style="flex:1;min-width:0;display:flex;align-items:center;justify-content:center"><div style="width:100%;aspect-ratio:1">{words_svg(600)}</div></div>'
    body = f'<div style="flex:1;min-height:0;display:flex;gap:11pt;align-items:center">{side}{grid}</div>'
    return mpage(43, 0, "The ranger lost the animal name tags in this grid! Find each name and tick it.", body), {"words": words_svg(600, True)}


# --- p45 Record breakers -----------------------------------------------------------------------------------
RECORDS = [("reticulated_python", ["water_monitor", "flying_dragon"]), ("gaur", ["malayan_tapir", "lesser_mouse_deer"]),
           ("sun_bear", ["asian_elephant", "gaur"]), ("siamang", ["white_handed_gibbon", "sunda_slow_loris"]),
           ("lesser_mouse_deer", ["gaur", "malayan_tapir"]), ("water_monitor", ["flying_dragon", "reticulated_python"]),
           ("atlas_moth", ["orchid_mantis", "blue_crowned_hanging_parrot"]), ("asian_elephant", ["malayan_tapir", "gaur"])]


def record_icon(text):
    t = text.lower()
    k = f'fill="#fff" stroke="{INK}" stroke-width="3"'
    if "longest" in t:
        s = f'<rect x="4" y="20" width="52" height="20" rx="3" {k}/>' + "".join(f'<path d="M{x} 20 v{8 if i % 2 else 12}" stroke="{INK}" stroke-width="2.4"/>' for i, x in enumerate(range(10, 54, 7)))
    elif "smallest" in t:
        s = f'<circle cx="24" cy="24" r="15" {k}/><path d="M35 35 L52 52" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    else:
        s = (f'<path d="M12 50 L18 22 H42 L48 50Z" {k}/><circle cx="30" cy="15" r="6" {k}/>'
             f'<text x="30" y="44" text-anchor="middle" font-family="\'Baloo 2\'" font-weight="800" font-size="14">BIG</text>')
    return f'<svg viewBox="0 0 60 60" style="width:12mm;height:12mm;flex:none;display:block">{s}</svg>'


def p45():
    champs = [c for c, _ in RECORDS]
    assert len(set(champs)) == len(champs)
    left = [(c, f'<div style="display:flex;align-items:center;gap:6pt;width:74mm;border:2px solid {GOLD};border-radius:6pt 20pt 20pt 6pt;'
                f'padding:2pt 8pt 2pt 4pt;background:#fff">{record_icon(fact("record", c))}'
                f'<div style="font-family:\'Baloo 2\';font-weight:700;font-size:11.5pt;line-height:1.08">{E(fact("record", c))}</div></div>') for c in champs]
    right = [(c, f'<div style="display:flex;align-items:center;gap:6pt">{med(c, "19mm")}{name_tag(en(c), 11)}</div>') for c in champs]
    rows, k = match_rows(left, right, seed=45)
    body = box(f"{level(3)} Draw a line from each record to its champion", rows, "flex:1;display:flex;flex-direction:column")
    body += tapi_says("Not sure? Each champion's Wild Facts are on its animal page.")
    key = {"Records": " · ".join(f"{n}–{l} {en(champs[n - 1])} (p{PAGE_OF[champs[n - 1]]})" for n, l in k.items())}
    return mpage(45, 0, "Every champion gets a ribbon. Match each record to the animal that holds it.", body), key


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
    right = (pic_box(37, "Maze · " + k[37]["ants"], k[37]["maze"], "46mm") + pic_box(44, "Maze", k[44]["maze"], "52mm")
             + pic_box(43, "Word search", k[43]["words"], "56mm") + pic_box(40, "Dot-to-dot · " + k[40]["name"], k[40]["dots"], "36mm").replace("aspect-ratio:1", "aspect-ratio:1.6"))
    body = (f'<div style="flex:1;min-height:0;display:flex;gap:11pt">'
            f'<div style="flex:1.25;min-width:0;display:flex;flex-direction:column;gap:12pt">{left}</div>'
            f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:12pt">{right}</div></div>')
    return page("Ranger's Notebook: Answers", "", body, 48)


def build(passport, certificate):
    pages, keys = {}, {}
    for n, f in [(35, p35), (36, p36), (37, p37), (38, p38), (39, p39), (40, p40), (41, p41), (42, p42), (43, p43), (44, p44), (45, p45)]:
        pages[n], keys[n] = f()
    pages[46], pages[47], pages[48] = passport, certificate, p48(keys)
    return pages
