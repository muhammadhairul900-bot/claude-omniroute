"""Build the six Phase 5 pilot pages (p3, p5, p9, p10, p11, p13) into build/pilot.html.

usage: python3 tools/build_pilot.py   then   node tools/render.js build/pilot.html output/Pilot_Pages.pdf build/png
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src" / "components"))
sys.path.insert(0, str(ROOT / "tools"))
import art  # noqa: E402
import maze  # noqa: E402
from art import C, INK  # noqa: E402


# ---- user-supplied Canva colour icons (cut out by tools/cut_icons.py)
ICON_DIR = ROOT / "art/icons"
_ICON_SIZE = {}


def icon_size(code):
    if code not in _ICON_SIZE:
        from PIL import Image
        _ICON_SIZE[code] = Image.open(ICON_DIR / f"{code}.png").size
    return _ICON_SIZE[code]


def img(code, h="100%", w="auto"):
    """HTML <img> of an icon."""
    return f'<img src="{(ICON_DIR / f"{code}.png").as_uri()}" style="height:{h};width:{w};max-width:100%;max-height:100%;object-fit:contain">'


def svg_icon(code, cx, cy, h):
    """SVG <image> of an icon centred on cx,cy with height h (user units)."""
    iw, ih = icon_size(code)
    w = h * iw / ih
    return (f'<image href="{(ICON_DIR / f"{code}.png").as_uri()}" x="{cx - w/2:.2f}" y="{cy - h/2:.2f}" '
            f'width="{w:.2f}" height="{h:.2f}"/>')


MAP = json.loads((ROOT / "src/components/malaysia_map.json").read_text())


def lonlat(lon, lat):
    return (lon - MAP["lon0"]) * MAP["k"], (MAP["lat1"] - lat) * MAP["k"]


# ------------------------------------------------------------------ shared parts
def trail(kind="compass", col=None):
    col = col or C["jungle"]
    items = []
    n = 20
    for i in range(n):
        x = 3 + i * (186 - 6) / (n - 1)
        if kind == "compass":
            items.append(f'<circle cx="{x:.1f}" cy="2" r="{0.9 if i % 2 else 0.5}" fill="{col}"/>')
        else:
            y = 0.6 if i % 2 else 2.0
            items.append(f'<g transform="translate({x - 1.7:.1f},{y}) scale(0.085) rotate(90 20 20)">{art.track(kind, col)}</g>')
    return f'<svg class="trail" viewBox="0 0 186 4">{"".join(items)}</svg>'


def foot(pg, kind="compass"):
    return (trail(kind) +
            f'<div class="foot"><span>Little Blooms by Legacy</span>'
            f'<span>The Malaysian Nature Quest · Vol. 3</span><span class="pg">{pg}</span></div>')


def band(zone, num, title, kicker, age, mtype, slim=False):
    return (f'<header class="band {"slim" if slim else "full"}">'
            f'<div class="num"><small>MISSION</small><span>{num:02d}</span></div>'
            f'<div class="titles"><div class="kicker">ZONE {zone} · {art.ZONES[zone]["name"].upper()}'
            f'{" · " + kicker if kicker else ""}</div><h1>{title}</h1></div>'
            f'<div class="meta">{art.compass(46 if not slim else 36, "#fff", C["gold"], rot=-35)}'
            f'<div class="age">AGES {age}</div><div class="type">{mtype}</div></div></header>')


MAGNIFIER = (f'<svg viewBox="0 0 24 24" width="9mm" height="9mm"><circle cx="10" cy="10" r="6.5" fill="#fff" '
             f'stroke="{C["jungle"]}" stroke-width="2.4"/><path d="M15,15 L21,21" stroke="{C["jungle"]}" '
             f'stroke-width="3" stroke-linecap="round"/></svg>')


def fact(text, label="FIELD FACT"):
    return f'<div class="fact">{MAGNIFIER}<span class="label">{label}</span><span>{text}</span></div>'


def page(pg, cls, inner, trail_kind="compass"):
    return f'<section class="page {cls}" data-page="{pg}">{inner}{foot(pg, trail_kind)}</section>'


def malaysia_paths(malay_fill=None, other_fill="#E9E4D8", stroke=INK, sw=1.4):
    malay_fill = malay_fill or C["sand"]
    out = []
    for name, d in MAP["countries"].items():
        if name == "Malaysia":
            continue
        out.append(f'<path d="{d}" fill="{other_fill}" stroke="#B9B2A2" stroke-width="{sw*0.6}" stroke-linejoin="round"/>')
    out.append(f'<path d="{MAP["countries"]["Malaysia"]}" fill="{malay_fill}" stroke="{stroke}" '
               f'stroke-width="{sw}" stroke-linejoin="round"/>')
    return "".join(out)


# ------------------------------------------------------------------ p3 Welcome
ICONS = {
    "EXPLORE": '<circle cx="15" cy="26" r="9"/><circle cx="33" cy="26" r="9"/><path d="M15,17 L18,8 L30,8 L33,17 M21,22 L27,22"/>',
    "DISCOVER": '<circle cx="21" cy="20" r="11"/><path d="M29,28 L40,39"/>',
    "SOLVE": ('<path d="M8,14 L19,14 C19,8 27,8 27,14 L38,14 L38,24 C44,24 44,32 38,32 L38,42 L8,42 L8,32 '
              'C14,32 14,24 8,24 Z"/>'),
    "PROTECT": '<path d="M24,42 C10,32 6,24 6,17 C6,10 12,6 17,6 C21,6 23,8 24,11 C25,8 27,6 31,6 C36,6 42,10 42,17 C42,24 38,32 24,42 Z"/><path d="M24,36 L24,18 M24,26 L31,20"/>',
}


def p3():
    steps = [("EXPLORE", "Travel through 5 wild places in Malaysia.", C["jungle"]),
             ("DISCOVER", "Meet real animals and plants on every mission.", C["teal"]),
             ("SOLVE", "Follow tracks, find the way and crack puzzles.", C["gold"]),
             ("PROTECT", "Learn how you can help nature stay wild.", C["orange"])]
    cards = "".join(
        f'<div style="flex:1;border-top:2.2mm solid {c};padding-top:3mm">'
        f'<svg viewBox="0 0 48 48" width="13mm" height="13mm" fill="none" stroke="{c}" stroke-width="3.4" '
        f'stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'
        f'<div class="label" style="font-size:17pt;color:{C["ink"]};margin:1.5mm 0 1mm">{k}</div>'
        f'<div style="font-size:11.5pt;line-height:1.3">{t}</div></div>' for k, t, c in steps)
    idcard = f'''
    <div style="display:flex;gap:6mm;background:{C["sand"]};border-radius:5mm;padding:4.5mm 6mm;margin-top:5mm">
      <div style="flex:1">
        <div class="label" style="font-size:16pt;color:{C["jungle"]}">JUNIOR NATURE EXPLORER · ID CARD</div>
        <div style="margin-top:4mm;font-weight:800">My name is</div><div class="answer-line"></div>
        <div style="margin-top:3mm;font-weight:800">I am &nbsp;______ &nbsp;years old.</div>
        <div style="margin-top:3mm;font-weight:800">The animal I most want to meet:</div><div class="answer-line"></div>
      </div>
      <div style="width:44mm;flex:none;text-align:center">
        <div style="height:40mm;border:.7mm dashed {C["jungle"]};border-radius:4mm;background:#fff;display:flex;
             align-items:flex-end;justify-content:center;padding-bottom:3mm;font-size:10pt;color:{C["jungle"]};font-weight:800">
             Draw yourself<br>as an explorer!</div>
      </div>
    </div>'''
    inner = f'''
    <div class="body" style="top:13mm">
      <div class="label" style="color:{C["orange"]};font-size:15pt">YOUR QUEST BEGINS HERE</div>
      <h1 class="display" style="font-size:44pt;color:{C["jungle"]};margin:1mm 0 4mm">Welcome,<br>Young Explorer!</h1>
      <p style="font-size:14pt;max-width:168mm">Malaysia is full of wild wonders: steamy rainforests, misty mountains,
      winding rivers, muddy mangroves and bright coral reefs. Your quest is to explore all
      <b>five zones</b>, complete <b>30 missions</b> and collect <b>five explorer badges</b>.</p>
      <p style="font-size:14pt;max-width:168mm">Collect every badge to unlock the <b>Ultimate Nature Quest</b>
      and become a <b style="color:{C["jungle"]}">Malaysian Nature Guardian!</b></p>
      <div style="display:flex;gap:6mm;margin-top:4mm">{cards}</div>
      {idcard}
    </div>
    <div style="position:absolute;left:0;bottom:17mm;width:210mm">
      <img src="{(ICON_DIR / "P01_five_zone_panorama.png").as_uri()}" style="display:block;width:210mm">
      <div style="position:absolute;left:14%;bottom:2.5mm;transform:translateX(-50%);width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};border:.6mm solid {C["ink"]};display:flex;align-items:center;justify-content:center;font-family:'Lilita One';font-size:14pt;color:{C["ink"]}">1</div><div style="position:absolute;left:33%;bottom:2.5mm;transform:translateX(-50%);width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};border:.6mm solid {C["ink"]};display:flex;align-items:center;justify-content:center;font-family:'Lilita One';font-size:14pt;color:{C["ink"]}">2</div><div style="position:absolute;left:46%;bottom:2.5mm;transform:translateX(-50%);width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};border:.6mm solid {C["ink"]};display:flex;align-items:center;justify-content:center;font-family:'Lilita One';font-size:14pt;color:{C["ink"]}">3</div><div style="position:absolute;left:62%;bottom:2.5mm;transform:translateX(-50%);width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};border:.6mm solid {C["ink"]};display:flex;align-items:center;justify-content:center;font-family:'Lilita One';font-size:14pt;color:{C["ink"]}">4</div><div style="position:absolute;left:86%;bottom:2.5mm;transform:translateX(-50%);width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};border:.6mm solid {C["ink"]};display:flex;align-items:center;justify-content:center;font-family:'Lilita One';font-size:14pt;color:{C["ink"]}">5</div>
    </div>
    '''
    return page(3, "front", inner)


# ------------------------------------------------------------------ p5 Map
SITES = [  # zone, lon, lat, label, label dx, dy (map units), anchor
    (1, 102.4, 4.75, "Taman Negara", 14, -16, "start"),
    (1, 116.9, 4.75, "Sabah rainforest", -16, 2, "end"),
    (2, 101.38, 4.47, "Cameron Highlands", 4, 20, "start"),
    (2, 116.56, 6.08, "Mount Kinabalu", -18, -6, "end"),
    (3, 117.75, 5.3, "Kinabatangan River", -16, -10, "end"),
    (4, 100.6, 4.83, "Matang", -16, -2, "end"),
    (4, 101.25, 3.34, "Kuala Selangor", -16, 8, "end"),
    (5, 103.0, 5.78, "Redang Island", 16, -4, "start"),
    (5, 118.08, 6.18, "Turtle Islands", 14, -14, "start"),
]


def map_svg(extra=""):
    W, H = MAP["W"], MAP["H"]
    o = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;display:block">',
         f'<rect width="{W}" height="{H}" fill="#E1EFEF"/>']
    # sea waves texture
    for y in range(40, H, 70):
        for x in range(20 + (y % 140), W, 140):
            o.append(f'<path d="M{x},{y} c6,-5 12,-5 18,0 c6,5 12,5 18,0" fill="none" stroke="{C["teal"]}" '
                     f'stroke-width="2" opacity=".35" stroke-linecap="round"/>')
    o.append(malaysia_paths(sw=2.2))
    lab = lambda x, y, t, size=17, col=C["ink"], anchor="middle", ls=2: (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Bebas Neue" font-size="{size}" '
        f'letter-spacing="{ls}" fill="{col}">{t}</text>')
    o += [lab(*lonlat(102.2, 3.2), "PENINSULAR", 20, C["jungle"]), lab(*lonlat(102.2, 2.85), "MALAYSIA", 20, C["jungle"]),
          lab(*lonlat(113.4, 2.5), "SARAWAK", 24, C["jungle"], ls=4), lab(*lonlat(118.15, 4.55), "SABAH", 24, C["jungle"], ls=4),
          lab(*lonlat(100.4, 7.6), "THAILAND", 14, "#8C8676"), lab(*lonlat(112.8, 0.2), "INDONESIA (KALIMANTAN)", 14, "#8C8676"),
          lab(*lonlat(102.0, 0.4), "INDONESIA (SUMATRA)", 14, "#8C8676"), lab(*lonlat(114.6, 4.25), "BRUNEI", 11, "#8C8676"),
          lab(*lonlat(104.35, 1.05), "SINGAPORE", 10, "#8C8676", "start"),
          lab(*lonlat(108.2, 6.6), "SOUTH CHINA SEA", 20, C["teal"], ls=5),
          lab(*lonlat(99.7, 3.4), "STRAIT OF", 13, C["teal"]), lab(*lonlat(99.7, 3.1), "MALACCA", 13, C["teal"])]
    for zone, lon, lat, text, dx, dy, anchor in SITES:
        x, y = lonlat(lon, lat)
        col = art.ZONES[zone]["col"]
        o.append(f'<g><path d="M{x},{y} c-9,-12 -12,-17 -12,-23 a12,12 0 1 1 24,0 c0,6 -3,11 -12,23 Z" '
                 f'fill="{col}" stroke="#fff" stroke-width="2.4"/>'
                 f'<text x="{x}" y="{y-18}" text-anchor="middle" font-family="Lilita One" font-size="15" fill="#fff">{zone}</text></g>')
        o.append(f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}" font-family="Nunito" font-weight="800" '
                 f'font-size="13.5" fill="{C["ink"]}" paint-order="stroke" stroke="#fff" stroke-width="4">{text}</text>')
    o.append(extra)
    o.append('</svg>')
    return "".join(o)


def p5():
    # small spot animals in the sea margins
    x, y = lonlat(105.4, 3.6)
    spots = svg_icon("I04_tapir_side", x + 48, y + 30, 62)
    x, y = lonlat(110.0, 3.2)
    spots += svg_icon("I03_hornbill_perched", x + 36, y + 36, 78)
    x, y = lonlat(118.7, 4.4)
    spots += svg_icon("I02_orangutan_head", x + 28, y + 28, 54)
    x, y = lonlat(105.0, 8.05)
    spots += f'<g transform="translate({x},{y})">' + art.compass(70, C["jungle"], C["gold"]).replace('<svg ', '<svg x="0" y="0" ') + '</g>'
    legend_rows = [
        (1, "Ancient Rainforest", "Taman Negara (Peninsula) and Sabah", "7–13"),
        (2, "Mountain Mystery", "Cameron Highlands and Mount Kinabalu", "14–20"),
        (3, "River Expedition", "Kinabatangan River, Sabah", "21–27"),
        (4, "Mangrove Secrets", "Matang and Kuala Selangor", "28–34"),
        (5, "Ocean Discovery", "Redang and the Turtle Islands", "35–41"),
    ]
    legend = "".join(
        f'<div style="display:flex;gap:3mm;align-items:flex-start">'
        f'<div style="flex:none;width:10mm;height:10mm;border-radius:50%;background:{art.ZONES[z]["col"]};color:#fff;'
        f'font-family:Lilita One;font-size:15pt;display:flex;align-items:center;justify-content:center;border:.7mm solid {C["gold"]}">{z}</div>'
        f'<div><div class="display" style="font-size:13.5pt;color:{art.ZONES[z]["col"]}">{n}</div>'
        f'<div style="font-size:10pt;line-height:1.25">{where}<br><b>Pages {pages}</b> · Badge: {art.ZONES[z]["badge"].title()}</div></div></div>'
        for z, n, where, pages in legend_rows)
    inner = f'''
    <div class="body" style="top:14mm">
      <div class="label" style="color:{C["orange"]};font-size:15pt">YOUR EXPEDITION ROUTE</div>
      <h1 class="display" style="font-size:33pt;color:{C["jungle"]};margin:1mm 0 3mm">The Great Malaysian Nature Map</h1>
      <p style="font-size:12.5pt;max-width:180mm">Malaysia has two parts: <b>Peninsular Malaysia</b>, and <b>Sabah and
      Sarawak</b> on the island of Borneo. The South China Sea lies between them. Find each numbered pin. That is where your missions take place!</p>
    </div>
    <div style="position:absolute;left:0;right:0;top:66mm;border-top:.8mm solid {C["jungle"]};border-bottom:.8mm solid {C["jungle"]}">{map_svg(spots)}</div>
    <div class="body" style="top:160mm">
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:4.5mm 8mm">{legend}
        <div style="display:flex;gap:3mm;align-items:center;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm">
          <svg viewBox="0 0 40 40" width="10mm" height="10mm">{art.track("tiger", C["jungle"])}</svg>
          <div style="font-size:10.5pt;line-height:1.25"><b>Explorer tip:</b> some animals live in only one part of Malaysia.
          Look for the place name on each mission!</div></div>
      </div>
      <div class="label" style="font-size:14pt;color:{C["jungle"]};margin:6mm 0 2mm;text-align:center">COLLECT ALL FIVE EXPLORER BADGES</div>
      <div style="display:flex;justify-content:space-between">{"".join(art.badge(z, "33mm", "colour", f"m{z}") for z in range(1, 6))}</div>
    </div>
    '''
    return page(5, "front", inner)


# ------------------------------------------------------------------ p9 Mission 03
def crop_map(vb, label_svg=""):
    return (f'<svg viewBox="{vb}" style="width:100%;height:100%;display:block" preserveAspectRatio="xMidYMid meet">'
            f'<rect x="-50" y="-50" width="2000" height="2000" fill="#E1EFEF"/>'
            f'{malaysia_paths(C["leaf"], sw=2)}{label_svg}</svg>')


def p9():
    zone = 1
    pen = crop_map("40 60 250 258")
    bor = crop_map("494 40 470 296")
    whole = crop_map("40 30 930 330")
    panel = lambda title, sub, mp: (
        f'<div style="flex:1;display:flex;flex-direction:column;align-items:center">'
        f'<div class="card" style="width:100%;height:52mm;overflow:hidden;border-color:{C["jungle"]};background:#E1EFEF">{mp}</div>'
        f'<div class="display" style="font-size:15pt;color:{C["jungle"]};margin-top:2mm;text-align:center">{title}</div>'
        f'<div style="font-size:10pt;text-align:center;line-height:1.2;min-height:8mm">{sub}</div>'
        f'<div class="dot" style="margin-top:1.5mm"></div></div>')
    animals = [
        ("Malayan tiger", img("I01_tiger_head")),
        ("Orangutan", img("I02_orangutan_head")),
        ("Rhinoceros hornbill", img("I03_hornbill_perched")),
        ("Malayan tapir", img("I04_tapir_side", h="auto", w="100%")),
        ("Sun bear", img("I05_sunbear_head")),
        ("Rafflesia", img("I06_rafflesia")),
    ]
    cards = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center">'
        f'<div class="dot" style="margin-bottom:1.5mm"></div>'
        f'<div class="card" style="width:100%;height:41mm;display:flex;flex-direction:column;align-items:center;'
        f'justify-content:space-between;padding:2.5mm 2mm 2mm">'
        f'<div style="height:28mm;width:100%;display:flex;justify-content:center;align-items:center">{svg.replace("<svg ", "<svg style=\"height:100%;width:auto\" ")}</div>'
        f'<div style="font-weight:800;font-size:11.5pt">{name}</div></div></div>' for name, svg in animals)
    inner = band(zone, 3, "Two Rainforests, One Malaysia", "", "5–6", "MATCH THE HABITAT") + f'''
    <div class="body" style="top:40mm">
      <p class="intro">Malaysia's rainforest grows in two places: <em>Peninsular Malaysia</em> and <em>Borneo</em>
      (Sabah and Sarawak). Some animals live in only one of them. Others live in both!</p>
      <div class="do"><span class="chip">DRAW</span>Draw a line from each animal to where it lives.</div>
      <div style="display:flex;gap:6mm;margin-top:5mm">
        {panel("Peninsular Malaysia", "the long land in the west", pen)}
        {panel("Both places!", "lives in the Peninsula and in Borneo", whole)}
        {panel("Borneo", "Sabah and Sarawak", bor)}
      </div>
      <div style="height:20mm"></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm 6mm">{cards}</div>
    </div>''' + fact("Orangutans live only on the island of Borneo. In Malaysia, that means Sabah and Sarawak. "
                     "Malayan tigers and tapirs live only in Peninsular Malaysia.")
    return page(9, f"z{zone}", inner, "tiger")


# ------------------------------------------------------------------ p10 Mission 04 maze
def p10():
    zone = 1
    cols, rows, cell = 6, 7, 22
    mx, my = 6, 40
    open_, path, seed = maze.make(cols, rows, seed=304, end=(cols - 1, rows - 1), min_len=22)
    walls = maze.svg_walls(open_, cols, rows, cell, mx, my, entry=((0, 0), "top"), exit_=((cols - 1, rows - 1), "right"))
    figs = ""
    for idx in (len(path) // 4, len(path) // 2, 3 * len(path) // 4):
        c, r = path[idx]
        figs += svg_icon("I09_fig", mx + c * cell + cell / 2, my + r * cell + cell / 2, 11)
    # decoy figs on dead ends (not on the path) for interest
    leaves = (art.leaf(150, 10, 34, 200, C["leaf"], .6) + art.leaf(184, 30, 30, 160, C["jungle"], .6) +
              art.leaf(-4, 205, 30, -30, C["leaf"], .6) + art.leaf(130, 206, 26, -150, C["jungle"], .6))
    svg = f'''<svg viewBox="0 0 186 210" style="width:186mm;height:210mm;display:block">
      {leaves}
      <rect x="{mx}" y="{my}" width="{cols*cell}" height="{rows*cell}" fill="#fff"/>
      <path d="{walls}" stroke="{C["jungle"]}" stroke-width="3.2" stroke-linecap="round" fill="none"/>
      {figs}
      {svg_icon("I03_hornbill_perched", 22, 20, 36)}
      <g transform="translate(44,6)"><rect width="22" height="8" rx="2" fill="{C["orange"]}"/>
        <text x="11" y="6.1" text-anchor="middle" font-family="Bebas Neue" font-size="7" letter-spacing=".6" fill="{C["ink"]}">START</text></g>
      <path d="M{mx + cell/2},{my - 1} L{mx + cell/2},{my + 7}" stroke="{C["orange"]}" stroke-width="1.4" stroke-dasharray="1.5 1.5"/>
      <path d="M{mx+cols*cell+1},{my+(rows-0.5)*cell} C150,{my+(rows-0.5)*cell} 156,{my+(rows-0.5)*cell-6} 162,{my+(rows-0.5)*cell-14}" fill="none" stroke="{C["orange"]}" stroke-width="1.4" stroke-dasharray="1.6 1.6"/>
      {svg_icon("I08_nest_tree", 166, 146, 100)}
      <g transform="translate(146,80)"><rect width="34" height="8" rx="2" fill="{C["orange"]}"/>
        <text x="17" y="6.1" text-anchor="middle" font-family="Bebas Neue" font-size="7" letter-spacing=".6" fill="{C["ink"]}">MUM'S NEST</text></g>
      <g transform="translate(144,40)">
        <rect width="40" height="38" rx="4" fill="{C["sand"]}"/>
        <text x="20" y="9" text-anchor="middle" font-family="Bebas Neue" font-size="7.5" letter-spacing=".5" fill="{C["jungle"]}">COLLECT 3 FIGS</text>
        {svg_icon("I09_fig", 9, 21, 10)}{svg_icon("I09_fig", 20, 21, 10)}{svg_icon("I09_fig", 31, 21, 10)}
        <g fill="none" stroke="{C["ink"]}" stroke-width=".5">
          <rect x="5" y="29" width="7" height="6" rx="1.2"/><rect x="16.5" y="29" width="7" height="6" rx="1.2"/><rect x="28" y="29" width="7" height="6" rx="1.2"/></g>
      </g>
    </svg>'''
    inner = band(zone, 4, "Hornbill Home Delivery", "", "4–5", "FIND THE WAY", slim=True) + f'''
    <div class="body" style="top:30mm">
      <p class="intro" style="margin-bottom:1mm">Mother hornbill is sealed safely inside her tree nest with her egg.
      <em>Father hornbill</em> must bring her food!</p>
      <div class="do"><span class="chip">FIND</span>Help Dad fly to the nest. Pick up 3 figs on the way.</div>
      <div style="margin-top:2mm">{svg}</div>
    </div>''' + fact("The father hornbill feeds the mother through a narrow slit in the nest. "
                     "Rhinoceros hornbills live in Peninsular Malaysia, Sabah and Sarawak.")
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "build/answers_pilot.json").write_text(json.dumps({"M04": {"seed": seed, "path": path}}))
    return page(10, f"z{zone}", inner, "bird")


# ------------------------------------------------------------------ p11 Mission 05 colouring
def p11():
    zone = 1
    # user-supplied Canva line art, cleaned + vectorised by tools/clean_art.py
    art_svg = (ROOT / "art/clean/C01_tapir.svg").read_text()
    svg = art_svg.replace('<svg ', '<svg style="width:186mm;height:148.6mm;display:block" ', 1)
    key = "".join(
        f'<div style="display:flex;align-items:center;gap:2.5mm"><span style="width:11mm;height:8mm;border-radius:2mm;'
        f'background:{bg};border:.5mm solid {INK}"></span><span style="font-size:11pt;font-weight:800">{t}</span></div>'
        for bg, t in (("#1E2420", "Mum: front &amp; legs"), ("#fff", "Mum: saddle (leave white)"),
                      ("repeating-linear-gradient(0deg,#7A4E2D 0 3mm,#F4EAD5 3mm 4.5mm)", "Calf: brown + stripes")))
    inner = band(zone, 5, "Colour the Malayan Tapir", "", "4–5", "COLOUR THE DISCOVERY", slim=True) + f'''
    <div class="body" style="top:30mm">
      <p class="intro" style="margin-bottom:1mm">Meet the <em>Malayan tapir</em>. It looks like it is wearing a white blanket!
      Her calf has stripes and spots instead.</p>
      <div class="do"><span class="chip">COLOUR</span>Colour the mother and her calf.</div>
      <div style="margin-top:6mm;margin-bottom:7mm">{svg}</div>
      <div style="display:flex;justify-content:space-between;margin-top:1mm">{key}</div>
      <div style="margin-top:9mm;display:flex;align-items:center;gap:5mm;font-size:12pt;font-weight:800">
        <span class="chip" style="background:{C['leaf']}">I COLOURED</span><span style="display:inline-flex;align-items:center;gap:2mm;margin-right:7mm"><span style="width:6.5mm;height:6.5mm;border:.6mm solid {INK};border-radius:1.2mm;background:#fff"></span>Mum</span><span style="display:inline-flex;align-items:center;gap:2mm;margin-right:7mm"><span style="width:6.5mm;height:6.5mm;border:.6mm solid {INK};border-radius:1.2mm;background:#fff"></span>Calf</span><span style="display:inline-flex;align-items:center;gap:2mm;margin-right:7mm"><span style="width:6.5mm;height:6.5mm;border:.6mm solid {INK};border-radius:1.2mm;background:#fff"></span>Rafflesia</span></div>
      <p style="margin-top:4mm;font-size:11pt">Look closely: the giant <em>Rafflesia</em> flower has no leaves and no stem!</p>
    </div>''' + fact("Tapir calves are born with stripes and spots. These fade after a few months. "
                     "Malayan tapirs live only in Peninsular Malaysia.")
    return page(11, f"z{zone}", inner, "tapir")


# ------------------------------------------------------------------ p13 Checkpoint
def p13():
    zone = 1
    choice = lambda svg, label: (
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm">'
        f'<div style="width:25mm;height:25mm;border-radius:50%;border:.6mm solid {C["ink"]};display:flex;'
        f'align-items:center;justify-content:center;background:#fff;overflow:hidden">{svg}</div>'
        f'<div style="font-size:10pt;font-weight:800">{label}</div></div>')
    sv = lambda vb, body, h="19mm": f'<svg viewBox="{vb}" style="height:{h};width:{h}">{body}</svg>'
    qs = [
        ("1", "Which animal lives only on the island of Borneo?",
         [choice(img("I01_tiger_head", h="19mm"), "tiger"),
          choice(img("I02_orangutan_head", h="19mm"), "orangutan"),
          choice(img("I04_tapir_side", h="auto", w="20mm"), "tapir")]),
        ("2", "Which track has no claw marks? (Hint: a big cat made it.)",
         [choice(sv("0 0 40 40", art.track("bear"), "15mm"), "A"),
          choice(sv("0 0 40 40", art.track("bird"), "15mm"), "B"),
          choice(sv("0 0 40 40", art.track("tiger"), "15mm"), "C")]),
        ("3", "Which one does a Rafflesia NOT have?",
         [choice(img("I10_leaf_set", h="auto", w="19mm"), "leaves"),
          choice(img("I06_rafflesia", h="auto", w="19mm"), "a big flower"),
          choice(sv("0 0 200 200", '<circle cx="100" cy="100" r="60" fill="#B8402E" stroke="#000" stroke-width="6"/>'
                    + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#F1D7C4" stroke="#000" stroke-width="3"/>'
                              for x, y in ((80, 80), (125, 90), (95, 125), (130, 130)))), "pale spots")]),
    ]
    qhtml = "".join(
        f'<div style="display:flex;align-items:center;gap:5mm;padding:2.2mm 0;border-bottom:.4mm dashed {C["leaf"]}">'
        f'<div style="flex:none;width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};font-family:Lilita One;'
        f'font-size:14pt;display:flex;align-items:center;justify-content:center">{n}</div>'
        f'<div style="flex:1;font-weight:800;font-size:12.5pt;line-height:1.25">{q}</div>'
        f'<div style="display:flex;gap:4mm">{"".join(opts)}</div></div>' for n, q, opts in qs)
    log = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm"><div style="width:10mm;height:10mm;'
        f'border-radius:50%;border:.6mm solid {C["jungle"]}"></div><div class="label" style="font-size:10pt">M{i:02d}</div></div>'
        for i in range(1, 7))
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:84mm;background:{C["jungle"]};color:#fff">
      <div style="position:absolute;left:12mm;top:12mm;width:112mm">
        <div class="label" style="font-size:14pt;color:{C["gold"]}">ZONE 1 COMPLETE · CHECKPOINT</div>
        <h1 class="display" style="font-size:42pt;margin:2mm 0 4mm">Rainforest Checkpoint</h1>
        <p style="font-size:13pt">You followed tracks, sorted animals and helped a hornbill family.
        Answer the Quick Quest below to earn your first badge!</p>
      </div>
      <div style="position:absolute;right:10mm;top:7mm;text-align:center">{art.badge(1, "66mm", "colour", "b13")}</div>
    </div>
    <svg viewBox="0 0 210 12" style="position:absolute;left:0;top:83mm;width:210mm;height:12mm" preserveAspectRatio="none">
      <path d="M0,0 L210,0 L210,4 C190,12 170,2 150,8 C130,13 110,3 90,8 C70,12 45,2 25,8 C15,10 6,8 0,6 Z" fill="{C["jungle"]}"/></svg>
    <div class="body" style="top:97mm">
      <div style="display:flex;align-items:baseline;gap:3mm"><span class="chip">CIRCLE</span>
        <span class="display" style="font-size:20pt;color:{C["jungle"]}">Quick Quest</span>
        <span style="font-size:11.5pt">Circle the right picture.</span></div>
      {qhtml}
      <div style="display:flex;gap:7mm;margin-top:3.5mm;align-items:center">
        <div style="flex:1;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm">
          <div class="label" style="font-size:14pt;color:{C["jungle"]}">MISSION LOG · TICK EACH ONE</div>
          <div style="display:flex;justify-content:space-between;margin:3mm 0 4mm">{log}</div>
          <div style="font-weight:800">Badge earned on: ______________________</div>
          <div style="font-size:11pt;margin-top:2mm">Now stamp or colour the badge on your checklist, page 6.</div>
        </div>
        <div style="flex:none;text-align:center">{art.badge(1, "44mm", "line", "b13l")}
          <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:1mm">COLOUR YOUR BADGE</div></div>
      </div>
    </div>'''
    return page(13, "z1", inner, "tiger")


def build():
    css = (ROOT / "src/styles/book.css").read_text()
    pages = [p3(), p5(), p9(), p10(), p11(), p13()]
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Vol 3 Pilot Pages</title>'
            f'<style>{css}</style></head><body>{"".join(pages)}</body></html>')
    out = ROOT / "build/pilot.html"
    out.write_text(html.replace("url('../fonts/", f"url('{(ROOT / 'fonts').as_posix()}/"))
    print("wrote", out)


if __name__ == "__main__":
    build()
