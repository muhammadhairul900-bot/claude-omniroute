"""Pilot pages v2: CINEMATIC NATURE ADVENTURE (p3, p5, p8, p10, p12, p17).

All text is live HTML/SVG text. All art is either vector (drawn here / scenes.py / explorer.py)
or an existing Canva asset. Answer keys are written from the same data the pages use.
"""
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "04_Illustrations"), str(ROOT / "03_Characters"), str(ROOT / "06_Page_Design/Templates")]
import scenes as S  # noqa: E402
from explorer import explorer_svg  # noqa: E402
import maze  # noqa: E402
from PIL import Image  # noqa: E402

ICONS = ROOT / "04_Illustrations/Shared_Canva_Assets/icons"
CLEAN = ROOT / "04_Illustrations/Shared_Canva_Assets/clean"
FONTS = ROOT / "06_Page_Design/fonts"
BUILD = ROOT / "06_Page_Design/Page_Source_Files/build"
BUILD.mkdir(parents=True, exist_ok=True)

C = dict(jungle="#194A37", gold="#E5A23C", orange="#E87545", teal="#4C9A9A", leaf="#8CA65A", sand="#F4EAD5",
         moss="#6E8B4E", mist="#B9CFD6", stone="#8C9599", mud="#8A6240", marine="#3E7FB0", ink="#1E2420")
ZONE = {1: ("ZONE 1", "THE ANCIENT RAINFOREST", C["jungle"], C["gold"]),
        2: ("ZONE 2", "THE MOUNTAIN MYSTERY", C["moss"], C["mist"])}


def icon(name):
    return (ICONS / name).as_uri()


def img(name, x, y, w, h=None, extra=""):
    """<image> in scene units (keeps aspect)."""
    p = ICONS / name
    if h is None:
        iw, ih = Image.open(p).size
        h = w * ih / iw
    return f'<image href="{p.as_uri()}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" {extra}/>'


def crop(src, box, name, size=360):
    im = Image.open(CLEAN / src).crop(box).convert("L")
    im.thumbnail((size, size))
    out = BUILD / name
    im.save(out, optimize=True)
    return out.as_uri()


# ------------------------------------------------------------------ shared chrome
CSS = f"""
@font-face{{font-family:Lilita;src:url({(FONTS/'lilita-one-latin-400-normal.woff2').as_uri()})}}
@font-face{{font-family:Bebas;src:url({(FONTS/'bebas-neue-latin-400-normal.woff2').as_uri()})}}
@font-face{{font-family:Nunito;font-weight:600;src:url({(FONTS/'nunito-latin-600-normal.woff2').as_uri()})}}
@font-face{{font-family:Nunito;font-weight:800;src:url({(FONTS/'nunito-latin-800-normal.woff2').as_uri()})}}
@font-face{{font-family:Nunito;font-weight:900;src:url({(FONTS/'nunito-latin-900-normal.woff2').as_uri()})}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#888}}
section.page{{width:210mm;height:297mm;position:relative;overflow:hidden;background:#fff;page-break-after:always;
  font-family:Nunito;font-weight:600;color:{C['ink']}}}
.abs{{position:absolute}}
svg{{display:block}}
.h1{{font-family:Lilita;font-weight:400;line-height:1.02;color:{C['jungle']}}}
.lab{{font-family:Bebas;letter-spacing:.06em;line-height:1}}
.body{{font-size:11.5pt;line-height:1.38}}
.chip{{display:inline-block;font-family:Bebas;font-size:12pt;letter-spacing:.08em;padding:1.4mm 3.2mm .9mm;border-radius:10mm;color:#fff}}
.do{{font-weight:900;font-size:12.5pt;line-height:1.3}}
.fact{{font-size:10pt;line-height:1.35}}
.fact b{{font-family:Bebas;font-weight:400;font-size:12pt;letter-spacing:.06em;color:{C['orange']};margin-right:1.5mm}}
.folio{{position:absolute;left:12mm;right:12mm;bottom:7mm;height:7mm;display:flex;align-items:center;justify-content:space-between}}
.folio .t{{font-family:Bebas;font-size:9pt;letter-spacing:.12em;color:#8A928C}}
.folio .n{{width:9mm;height:9mm;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:Lilita;font-size:12pt;color:#fff}}
.film{{position:absolute;overflow:hidden;border-radius:7mm}}
.card{{position:absolute;background:#fff;border-radius:5mm;box-shadow:0 .6mm 0 rgba(30,36,32,.12),0 0 0 .5mm rgba(30,36,32,.10)}}
.line{{border-bottom:.45mm solid #9AA39C;height:8mm}}
"""


def folio(n, col):
    return (f'<div class="folio"><span class="t">The Malaysian Nature Quest · Little Blooms by Legacy · Vol. 3</span>'
            f'<span class="n" style="background:{col}">{n}</span></div>')


def mission_chip(no, zone):
    z, name, col, _ = ZONE[zone]
    return (f'<span class="chip" style="background:{C["orange"]}">MISSION {no:02d}</span>'
            f'<span class="lab" style="font-size:11pt;color:{col};margin-left:2.5mm">{z} · {name}</span>')


def page(n, inner, col):
    return f'<section class="page" data-page="{n}">{inner}{folio(n, col)}</section>'


def svgbox(vb_w, vb_h, content, css, extra=""):
    return f'<svg class="abs" style="{css}" viewBox="0 0 {vb_w} {vb_h}" preserveAspectRatio="xMidYMid slice" {extra}>{content}</svg>'


# ------------------------------------------------------------------ small vector glyphs
def glyph(kind, col):
    """48x48 line glyphs for the journey path."""
    st = f'fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "explore":  # binoculars
        return (f'<g {st}><circle cx="15" cy="30" r="9"/><circle cx="33" cy="30" r="9"/><path d="M20,22 L22,12 L26,12 L28,22"/>'
                f'<path d="M9,24 L12,12 L19,12"/><path d="M39,24 L36,12 L29,12"/></g>')
    if kind == "discover":  # magnifier
        return f'<g {st}><circle cx="20" cy="20" r="12"/><path d="M29,29 L41,41" stroke-width="6"/><path d="M14,16 q3,-5 9,-5"/></g>'
    if kind == "solve":  # puzzle piece
        return (f'<path {st} d="M8,14 h10 a5,5 0 1 1 10,0 h10 v10 a5,5 0 1 0 0,10 v10 h-10 a5,5 0 1 0 -10,0 h-10 v-10 '
                f'a5,5 0 1 1 0,-10 Z"/>')
    return (f'<g {st}><path d="M24,41 C10,31 6,24 6,17 a9,9 0 0 1 18,-3 a9,9 0 0 1 18,3 c0,7 -4,14 -18,24 Z"/>'
            f'<path d="M24,34 V20 M24,27 l-6,-5 M24,24 l6,-5"/></g>')


def compass_rose(cx, cy, r):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{C["jungle"]}" stroke-width="2.5"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*.78}" fill="none" stroke="{C["jungle"]}" stroke-width="1" stroke-dasharray="2 3"/>']
    for a, col, L in ((0, C["orange"], .95), (180, C["jungle"], .95), (90, C["jungle"], .7), (270, C["jungle"], .7)):
        o.append(f'<path transform="rotate({a} {cx} {cy})" d="M{cx},{cy - r*L} L{cx + r*.17},{cy} L{cx},{cy + r*.12} L{cx - r*.17},{cy} Z" fill="{col}"/>')
    for a, t in ((0, "N"), (90, "E"), (180, "S"), (270, "W")):
        x = cx + math.sin(math.radians(a)) * r * 1.32
        y = cy - math.cos(math.radians(a)) * r * 1.32 + r * .17
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Lilita" font-size="{r*.5:.1f}" fill="{C["jungle"]}">{t}</text>')
    return "".join(o)


def footprints(points, col, size=6):
    """Little alternating explorer boot prints along a polyline."""
    o = []
    for i in range(len(points) - 1):
        (x1, y1), (x2, y2) = points[i], points[i + 1]
        L = math.hypot(x2 - x1, y2 - y1)
        a = math.degrees(math.atan2(y2 - y1, x2 - x1))
        n = int(L // (size * 3.2))
        for k in range(1, n):
            t = k / n
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            off = size * .7 * (1 if k % 2 else -1)
            nx, ny = -math.sin(math.radians(a)) * off, math.cos(math.radians(a)) * off
            o.append(f'<g transform="translate({x+nx:.1f},{y+ny:.1f}) rotate({a+90:.1f})"><ellipse cx="0" cy="0" rx="{size*.42:.1f}" ry="{size*.7:.1f}" fill="{col}"/>'
                     f'<ellipse cx="0" cy="{size*1.05:.1f}" rx="{size*.34:.1f}" ry="{size*.36:.1f}" fill="{col}"/></g>')
    return "".join(o)


def stamp():
    col = "#B9A57C"
    return (f'<circle cx="50" cy="50" r="46" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<circle cx="50" cy="50" r="39" fill="none" stroke="{col}" stroke-width="1.2" stroke-dasharray="3 3"/>'
            f'<g transform="translate(36,17) scale(.58)">{glyph("explore", col)}</g>'
            f'<text x="50" y="62" text-anchor="middle" font-family="Bebas" font-size="13" letter-spacing="1" fill="{col}">JUNIOR NATURE</text>'
            f'<text x="50" y="76" text-anchor="middle" font-family="Bebas" font-size="13" letter-spacing="1" fill="{col}">EXPLORER</text>')


# ================================================================== P3 WELCOME
def p3():
    W, H = 1000, 760
    scene = S.rainforest(W, H, seed=7, uid="p3")
    # wildlife in the mid plane, one light from upper left
    scene += img("I04_tapir_side.png", 600, 455, 300)                       # tapir on the far bank
    scene += f'<path d="M640,250 Q760,232 1010,262" stroke="#5A4630" stroke-width="16" fill="none" stroke-linecap="round"/>'
    scene += img("I03_hornbill_perched.png", 700, 92, 190)                    # hornbill on the branch
    scene += img("I06_rafflesia.png", 40, 600, 190)                           # Rafflesia in the foreground
    scene += S.leaf(0, 760, 140, -40, "#194A37") + S.leaf(230, 770, 120, -120, "#2B6447")
    hero = svgbox(W, H, scene, "left:0;top:0;width:210mm;height:160mm")
    curve = (f'<svg class="abs" style="left:0;top:146mm;width:210mm;height:16mm" viewBox="0 0 210 16" preserveAspectRatio="none">'
             f'<path d="M0,6 C60,16 150,-2 210,8 L210,16 L0,16 Z" fill="#fff"/></svg>')
    kid = f'<div class="abs" style="left:73mm;top:62mm">{explorer_svg("wave", "88mm")}</div>'
    title = (f'<div class="card" style="left:14mm;top:13mm;width:92mm;padding:5mm 6mm 5.5mm">'
             f'<div class="lab" style="font-size:11pt;color:{C["orange"]}">Your adventure begins</div>'
             f'<div class="h1" style="font-size:31pt;margin-top:1mm">Welcome,<br>Young Explorer!</div></div>')
    intro = (f'<div class="abs body" style="left:16mm;top:163mm;width:178mm;font-size:12.5pt">'
             f'Malaysia is full of wild wonders: <b style="font-weight:900">ancient rainforests, misty mountains, winding rivers, '
             f'muddy mangroves</b> and <b style="font-weight:900">bright coral reefs</b>. Complete <b style="font-weight:900">30 missions</b> '
             f'in 5 zones, earn 5 badges and become a <b style="font-weight:900;color:{C["jungle"]}">Malaysian Nature Guardian!</b></div>')
    # journey path
    steps = [("explore", "EXPLORE", "Look closely at every page", C["jungle"]),
             ("discover", "DISCOVER", "Learn a true nature fact", C["teal"]),
             ("solve", "SOLVE", "Finish the mission puzzle", C["gold"]),
             ("protect", "PROTECT", "Help keep nature safe", C["orange"])]
    xs = [26, 72, 118, 164]
    j = [f'<svg class="abs" style="left:0;top:186mm;width:210mm;height:40mm" viewBox="0 0 210 40">',
         footprints([(26, 14), (72, 14), (118, 14), (164, 14)], "#D9CBA8", 2.2)]
    for (k, t, cap, col), x in zip(steps, xs):
        j.append(f'<circle cx="{x}" cy="14" r="11.5" fill="#fff" stroke="{col}" stroke-width="1.6"/>'
                 f'<g transform="translate({x-7.2},{6.8}) scale(.3)">{glyph(k, col)}</g>'
                 f'<text x="{x}" y="32" text-anchor="middle" font-family="Bebas" font-size="7" letter-spacing=".4" fill="{col}">{t}</text>'
                 f'<text x="{x}" y="38" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="3.3" fill="#4A524C">{cap}</text>')
    j.append("</svg>")
    # explorer ID passport card
    idcard = (f'<div class="card" style="left:14mm;top:229mm;width:182mm;height:52mm;background:{C["sand"]};box-shadow:none;border:.6mm dashed #C9B68C">'
              f'<div class="abs lab" style="left:7mm;top:5mm;font-size:16pt;color:{C["jungle"]}">My Explorer ID</div>'
              f'<div class="abs" style="left:7mm;top:13mm;width:30mm;height:34mm;background:#fff;border-radius:3mm;border:.5mm solid #C9B68C;'
              f'display:flex;align-items:flex-end;justify-content:center;padding-bottom:2mm;font-size:7.5pt;font-weight:800;color:#9AA39C;text-align:center">Draw<br>yourself here</div>'
              f'<div class="abs" style="left:43mm;top:12mm;width:88mm;font-weight:800;font-size:10.5pt">'
              f'<div class="line" style="display:flex;align-items:flex-end">Name:</div>'
              f'<div class="line" style="display:flex;align-items:flex-end">Age:</div>'
              f'<div class="line" style="display:flex;align-items:flex-end">Favourite animal:</div>'
              f'<div class="line" style="display:flex;align-items:flex-end">Quest start date:</div></div>'
              f'<svg class="abs" style="right:8mm;top:7mm;width:38mm;height:38mm" viewBox="0 0 100 100">{stamp()}</svg></div>')
    return page(3, hero + curve + kid + title + intro + "".join(j) + idcard, C["jungle"])


# ================================================================== P5 MAP
SITES = [  # (zone, label, place, lon, lat, colour, label dx, dy)
    (1, "Ancient Rainforest", "Taman Negara, Pahang", 102.40, 4.55, C["jungle"], -1, 1),
    (2, "Mountain Mystery", "Mount Kinabalu, Sabah", 116.56, 6.08, C["moss"], -1, -1),
    (3, "River Expedition", "Kinabatangan River, Sabah", 118.10, 5.45, C["teal"], 1, 1),
    (4, "Mangrove Secrets", "Kuala Selangor, Selangor", 101.25, 3.34, C["mud"], -1, 1),
    (5, "Ocean Discovery", "Pulau Redang, Terengganu", 103.00, 5.77, C["marine"], 1, -1),
]


def p5():
    m = json.load(open(ROOT / "06_Page_Design/Templates/malaysia_map.json"))
    k, lon0, lat1 = m["k"], m["lon0"], m["lat1"]
    # crop window in map units (Peninsula + Borneo north coast)
    X0, Y0, MW, MH = 20, 10, 960, 360

    def P(lon, lat):
        return ((lon - lon0) * k, (lat1 - lat) * k)

    o = [f'<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4F2F1"/>'
         f'<stop offset="1" stop-color="#D3EAE8"/></linearGradient>'
         f'<pattern id="waves" width="40" height="22" patternUnits="userSpaceOnUse"><path d="M4,12 q6,-6 12,0 t12,0" fill="none" stroke="#B9DCD9" stroke-width="1.4"/></pattern></defs>',
         f'<rect x="{X0}" y="{Y0}" width="{MW}" height="{MH}" fill="url(#sea)"/>',
         f'<rect x="{X0}" y="{Y0}" width="{MW}" height="{MH}" fill="url(#waves)" opacity=".7"/>']
    for name, d in m["countries"].items():
        if name == "Malaysia":
            continue
        o.append(f'<path d="{d}" fill="#EFE9DC" stroke="#CFC6B2" stroke-width="1.2"/>')
    o.append(f'<path d="{m["countries"]["Malaysia"]}" fill="#CFE0B4" stroke="{C["jungle"]}" stroke-width="2.2" stroke-linejoin="round"/>')
    # terrain marks: tiny tree clusters and Kinabalu peak (vector, generated inside the land shape only)
    r = random.Random(3)
    trees = [(101.6, 5.3), (102.0, 4.0), (102.9, 4.2), (101.4, 4.6), (103.2, 3.4), (102.5, 2.9), (113.5, 2.6), (112.0, 1.6),
             (114.8, 3.6), (116.0, 4.9), (117.4, 4.9), (111.4, 2.4), (115.4, 4.3), (113.0, 3.3), (117.0, 5.6), (110.6, 1.4)]
    for lon, lat in trees:
        x, y = P(lon, lat)
        for dx in (-7, 0, 7):
            o.append(f'<path d="M{x+dx},{y-9 + abs(dx)*.3} l5,9 h-10 Z" fill="{C["leaf"]}"/>')
    # region labels (live text)
    for t, lon, lat, sz, col in (("PENINSULAR", 102.75, 2.95, 12, C["jungle"]), ("MALAYSIA", 102.75, 2.6, 12, C["jungle"]),
                                 ("SARAWAK", 113.0, 2.25, 18, C["jungle"]), ("SABAH", 117.1, 4.55, 17, C["jungle"]),
                                 ("SOUTH CHINA SEA", 108.3, 6.0, 20, "#5E9C99"), ("STRAIT OF", 99.6, 4.8, 12, "#5E9C99"),
                                 ("MALACCA", 99.6, 4.5, 12, "#5E9C99"), ("BORNEO", 112.2, 0.9, 13, "#9A9078")):
        x, y = P(lon, lat)
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Bebas" font-size="{sz}" letter-spacing="2" fill="{col}">{t}</text>')
    # route 1 -> 5 (curved dashed arcs, numbered order)
    pts = [P(s[3], s[4]) for s in SITES]
    route = ""
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(pts, pts[1:])):
        lift = (60 + abs(x2 - x1) * .08) if i % 2 == 0 else -(40 + abs(x2 - x1) * .12)
        mx, my = (x1 + x2) / 2, (min(y1, y2) if lift > 0 else max(y1, y2)) - lift
        route += f'<path d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{C["orange"]}" stroke-width="3.2" stroke-dasharray="2 9" stroke-linecap="round"/>'
    o.append(route)
    # medallions
    for (z, name, place, lon, lat, col, dx, dy), (x, y) in zip(SITES, pts):
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{col}" stroke="#fff" stroke-width="4"/>'
                 f'<text x="{x:.1f}" y="{y+8:.1f}" text-anchor="middle" font-family="Lilita" font-size="23" fill="#fff">{z}</text>')
    o.append(compass_rose(905, 300, 34))
    mapsvg = (f'<svg class="abs" style="left:10mm;top:42mm;width:190mm;height:{190*MH/MW:.1f}mm" viewBox="{X0} {Y0} {MW} {MH}">'
              f'<clipPath id="mc"><rect x="{X0}" y="{Y0}" width="{MW}" height="{MH}" rx="22"/></clipPath><g clip-path="url(#mc)">{"".join(o)}</g>'
              f'<rect x="{X0+1.5}" y="{Y0+1.5}" width="{MW-3}" height="{MH-3}" rx="21" fill="none" stroke="{C["jungle"]}" stroke-width="3"/></svg>')
    head = (f'<div class="abs" style="left:14mm;top:13mm"><span class="lab" style="font-size:12pt;color:{C["orange"]}">Expedition map</span>'
            f'<div class="h1" style="font-size:30pt;margin-top:1mm">The Great Malaysian Nature Map</div></div>')
    # zone legend cards
    leg = ['<div class="abs" style="left:12mm;top:118mm;width:186mm;display:grid;grid-template-columns:repeat(5,1fr);gap:2.6mm">']
    for z, name, place, lon, lat, col, dx, dy in SITES:
        leg.append(f'<div style="background:#fff;border-radius:4mm;border:.5mm solid #E1DCCD;border-top:2.2mm solid {col};padding:2.6mm 2.4mm 3mm">'
                   f'<div style="display:flex;align-items:center;gap:1.8mm"><span style="width:7mm;height:7mm;border-radius:50%;background:{col};color:#fff;'
                   f'font-family:Lilita;font-size:11pt;display:flex;align-items:center;justify-content:center">{z}</span>'
                   f'<span class="lab" style="font-size:9.5pt;color:{col}">Zone {z}</span></div>'
                   f'<div style="font-weight:900;font-size:9.5pt;line-height:1.15;margin-top:1.8mm">{name}</div>'
                   f'<div style="font-size:7.8pt;line-height:1.25;color:#5C645E;margin-top:1mm">{place}</div></div>')
    leg.append("</div>")
    # activities
    qs = (f'<div class="abs" style="left:14mm;top:158mm;width:112mm">'
          f'<div class="lab" style="font-size:13pt;color:{C["jungle"]}">Map missions</div>'
          f'<div class="do" style="margin-top:2.5mm"><span style="color:{C["orange"]}">1.</span> Trace the dotted route from zone 1 to zone 5 with your finger, then with a pencil.</div>'
          f'<div class="do" style="margin-top:4mm"><span style="color:{C["orange"]}">2.</span> Two zones are in Sabah, on the island of Borneo. Write their numbers.</div>'
          f'<div style="display:flex;gap:6mm;margin-top:3mm;margin-left:6mm">'
          f'<span style="width:16mm;height:13mm;border:.6mm solid #9AA39C;border-radius:3mm"></span><span style="font-family:Lilita;font-size:16pt;color:#9AA39C;align-self:center">and</span>'
          f'<span style="width:16mm;height:13mm;border:.6mm solid #9AA39C;border-radius:3mm"></span></div>'
          f'<div class="do" style="margin-top:4.5mm"><span style="color:{C["orange"]}">3.</span> Which zone is on an island in the sea? Zone '
          f'<span style="display:inline-block;width:12mm;border-bottom:.6mm solid #9AA39C"></span></div>'
          f'<div class="do" style="margin-top:4.5mm"><span style="color:{C["orange"]}">4.</span> Draw a star next to the zone you want to visit first.</div>'
          f'<div class="fact" style="margin-top:5mm;padding:3mm 4mm;background:{C["sand"]};border-radius:3.5mm"><b>Did you know?</b>'
          f'Malaysia has two parts: Peninsular Malaysia, and Sabah and Sarawak on the island of Borneo. The South China Sea lies between them.</div></div>')
    kid = f'<div class="abs" style="left:140mm;top:170mm">{explorer_svg("map", "100mm")}</div>'
    return page(5, head + mapsvg + "".join(leg) + qs + kid, C["jungle"])


# ================================================================== P8 HIDDEN TAPIR CALF
def p8():
    W, H = 1000, 300
    strip = S.rainforest(W, H, seed=21, uid="p8", path=False, frame=False)
    strip += S.foliage_frame(W, H, S.PAL[1], random.Random(5), left=False, right=True, top=True, scale=.6)
    strip += img("I04_tapir_side.png", 640, 100, 260)
    bubble = (f'<div class="abs" style="left:118mm;top:16mm;background:#fff;border-radius:6mm;padding:2.5mm 4.5mm;font-family:Lilita;'
              f'font-size:14pt;color:{C["jungle"]};box-shadow:0 .6mm 0 rgba(0,0,0,.15)">Where is my calf?'
              f'<svg class="abs" style="left:24mm;bottom:-4.5mm;width:7mm;height:5mm" viewBox="0 0 7 5"><path d="M0,0 L7,0 L5.5,5 Z" fill="#fff"/></svg></div>')
    film = svgbox(W, H, strip, "left:10mm;top:10mm;width:190mm;height:54mm;border-radius:7mm")
    head = (f'<div class="card" style="left:16mm;top:19mm;width:88mm;padding:4mm 5mm 4.5mm">{mission_chip(2, 1)}'
            f'<div class="h1" style="font-size:24pt;margin-top:2mm">The Hidden Tapir Calf</div></div>')
    intro = (f'<div class="abs" style="left:15mm;top:68mm;width:116mm"><div class="body">A baby tapir is hiding in the sun and shadow.</div>'
             f'<div class="do" style="margin-top:1mm">Find and circle: the calf, 3 Rafflesia buds and 5 butterflies.</div></div>'
             f'<div class="abs fact" style="left:134mm;top:67mm;width:61mm;padding:2.4mm 3mm;background:{C["sand"]};border-radius:3.5mm">'
             f'<b>Fact</b>Tapir calves are born with stripes and spots that fade after a few months.</div>')
    scene = (f'<div class="abs" style="left:15mm;top:91mm;width:180mm;height:143.9mm;border-radius:6mm;overflow:hidden;border:.7mm solid {C["jungle"]}">'
             f'<img src="{(CLEAN/"H01_forest_floor_clean.png").as_uri()}" style="width:100%;height:100%;display:block"></div>')
    items = [("tapir calf", 1, crop("H01_forest_floor_clean.png", (1290, 540, 2100, 960), "h01_calf.png")),
             ("Rafflesia buds", 3, crop("H01_forest_floor_clean.png", (1215, 1470, 1650, 1830), "h01_bud.png")),
             ("butterflies", 5, crop("H01_forest_floor_clean.png", (2355, 300, 2550, 480), "h01_fly.png"))]
    nb = [f'<div class="card" style="left:15mm;top:239mm;width:180mm;height:40mm;background:{C["sand"]};box-shadow:none">',
          f'<div class="abs" style="left:0;top:0;bottom:0;width:11mm;background:{C["jungle"]};border-radius:5mm 0 0 5mm"></div>']
    for i in range(5):
        nb.append(f'<div class="abs" style="left:3.6mm;top:{5 + i*7.3}mm;width:3.8mm;height:3.8mm;border-radius:50%;background:{C["sand"]}"></div>')
    nb.append(f'<div class="abs lab" style="left:16mm;top:4mm;font-size:11pt;color:{C["jungle"]}">Explorer checklist · tick a circle for each find</div>')
    for i, (name, n, src) in enumerate(items):
        x = 15 + i * 54.5
        dots = "".join(f'<span style="width:4.6mm;height:4.6mm;border-radius:50%;border:.55mm solid {C["jungle"]};background:#fff"></span>' for _ in range(n))
        nb.append(f'<div class="abs" style="left:{x}mm;top:10mm;width:52mm;height:27mm;background:#fff;border-radius:3.5mm;display:flex;align-items:center;gap:2.5mm;padding:2mm">'
                  f'<img src="{src}" style="width:23mm;height:23mm;object-fit:cover;border-radius:2.5mm;border:.4mm solid #D8D2C2">'
                  f'<div><div style="font-family:Lilita;font-size:17pt;color:{C["orange"]};line-height:1">{n}</div>'
                  f'<div style="font-weight:900;font-size:9.5pt;line-height:1.1">{name}</div>'
                  f'<div style="display:flex;flex-wrap:wrap;gap:1mm;margin-top:1.6mm;width:27mm">{dots}</div></div></div>')
    nb.append("</div>")
    inner = film + bubble + head + intro + scene + "".join(nb)
    return page(8, inner, C["jungle"])


# ================================================================== P10 HORNBILL HOME DELIVERY
def p10():
    cols, rows, cell = 9, 10, 10
    open_, path, seed = maze.make(cols, rows, 404, start=(0, 0), end=(cols - 1, rows - 1), min_len=34)
    walls = maze.svg_walls(open_, cols, rows, cell, 0, 0, entry=((0, 0), "left"), exit_=((cols - 1, rows - 1), "right"))
    # 3 figs on the solution path, evenly spaced
    figs = [path[int(len(path) * f)] for f in (.25, .5, .75)]
    MW, MH = cols * cell, rows * cell
    pad = 8
    r = random.Random(9)
    o = [f'<rect x="{-pad}" y="{-pad}" width="{MW+2*pad}" height="{MH+2*pad}" rx="7" fill="#F1F5E9"/>',
         f'<path d="{walls}" stroke="{C["jungle"]}" stroke-width="2.6" stroke-linecap="round" fill="none"/>',
         f'<path d="{walls}" stroke="#3E7A55" stroke-width="1.1" stroke-linecap="round" fill="none"/>']
    # leaf clusters on wall corners (decoration only, never inside corridors' centres)
    corners = set()
    for seg in walls.split("M")[1:]:
        a, b = seg.split("L")
        corners.add(tuple(map(float, a.split(","))))
        corners.add(tuple(map(float, b.split(","))))
    for (x, y) in sorted(corners):
        if r.random() < .22:
            ang = r.uniform(0, 360)
            o.append(S.leaf(x, y, 3.6, ang, C["leaf"], .45, rib=False) + S.leaf(x, y, 3.0, ang + 140, "#5F8F5A", .45, rib=False))
    for (c, rr) in figs:
        o.append(f'<image href="{icon("I09_fig.png")}" x="{c*cell+2.3}" y="{rr*cell+1.6}" width="5.4" height="6.6"/>')
    # start / end markers
    o.append(f'<path d="M{-pad+1},{cell/2} l5,0" stroke="{C["orange"]}" stroke-width="1.4" marker-end="url(#ar)"/>')
    defs = f'<defs><marker id="ar" markerWidth="4" markerHeight="4" refX="2" refY="2" orient="auto"><path d="M0,0 L4,2 L0,4 Z" fill="{C["orange"]}"/></marker></defs>'
    mz = (f'<svg class="abs" style="left:26mm;top:62mm;width:{(MW+2*pad)*1.4}mm;height:{(MH+2*pad)*1.4}mm" viewBox="{-pad} {-pad} {MW+2*pad} {MH+2*pad}">'
          f'{defs}{"".join(o)}</svg>')
    # scene framing: canopy band top and forest floor band bottom (vector, light)
    W, H = 1000, 230
    band = S.rainforest(W, H, seed=33, uid="p10", path=False, shafts=True, frame=False)
    top = svgbox(W, H, band, "left:0;top:0;width:210mm;height:48mm")
    curve = (f'<svg class="abs" style="left:0;top:40mm;width:210mm;height:9mm" viewBox="0 0 210 9" preserveAspectRatio="none">'
             f'<path d="M0,9 L0,4 C70,-2 140,10 210,3 L210,9 Z" fill="#fff"/></svg>')
    head = (f'<div class="card" style="left:14mm;top:9mm;width:104mm;padding:4mm 5mm 4.5mm">{mission_chip(4, 1)}'
            f'<div class="h1" style="font-size:25pt;margin-top:2mm">Hornbill Home Delivery</div></div>')
    intro = (f'<div class="abs" style="left:14mm;top:50mm;width:182mm"><div class="body">Mother hornbill is sealed safely inside her tree nest. Father hornbill must bring her figs!</div></div>')
    bird = (f'<img class="abs" src="{icon("I03_hornbill_perched.png")}" style="left:2mm;top:56mm;width:27mm">'
            f'<div class="abs lab" style="left:8mm;top:84mm;font-size:11pt;color:{C["orange"]}">Start</div>')
    tree = (f'<img class="abs" src="{icon("I08_nest_tree.png")}" style="left:174mm;top:{62 + (MH+2*pad)*1.4 - 52}mm;width:28mm">'
            f'<div class="abs lab" style="left:181mm;top:{62 + (MH+2*pad)*1.4 - 58}mm;font-size:11pt;color:{C["orange"]}">Nest</div>')
    yb = 62 + (MH + 2 * pad) * 1.4
    do = (f'<div class="abs" style="left:14mm;top:{yb+3}mm;width:118mm"><div class="do">Help Dad fly through the forest to the nest. '
          f'Pick up all 3 figs on the way!</div>'
          f'<div style="display:flex;gap:2.5mm;margin-top:2.5mm;align-items:center"><span class="lab" style="font-size:10pt;color:#5C645E">Figs collected</span>'
          + "".join(f'<span style="width:7mm;height:7mm;border-radius:50%;border:.6mm dashed {C["orange"]}"></span>' for _ in range(3)) +
          f'</div></div>'
          f'<div class="abs fact" style="left:136mm;top:{yb+2}mm;width:60mm;padding:3mm 3.5mm;background:{C["sand"]};border-radius:3.5mm">'
          f'<b>Fact</b>The father feeds the mother through a narrow slit in the nest.</div>')
    key = {"page": 10, "mission": 4, "seed": seed, "cols": cols, "rows": rows, "solution": path, "figs": figs}
    return page(10, top + curve + head + intro + mz + bird + tree + do, C["jungle"]), key


# ================================================================== P12 ORANGUTAN'S NIGHT NEST
DIFFS = [("moon", "The moon"), ("hornbill", "The hornbill"), ("fig", "A fig (3 figs become 2)"),
         ("flower", "The vine flower"), ("pillow", "The leaf pillow")]


def night_scene(diff, uid):
    W, H = 1000, 540
    back, (nx, ny) = S.dusk_canopy(W, H, seed=31, uid=uid, diff={d for d in diff if d in ("moon", "pillow", "star")})
    o = [back]
    o.append(img("I02_orangutan_head.png", nx - 50, ny - 88, 104))
    # front rim of the nest, drawn over the orangutan's chin
    r = random.Random(77)
    for i in range(12):
        x0 = nx - 92 + i * 15
        o.append(f'<path d="M{x0:.1f},{ny + 22:.1f} q{20:.1f},{-12 + r.uniform(-4, 4):.1f} {r.uniform(36, 52):.1f},{r.uniform(-3, 5):.1f}" fill="none" stroke="#6B5236" stroke-width="7" stroke-linecap="round"/>')
    for i in range(8):
        o.append(S.leaf(nx - 96 + i * 26, ny + 18 + r.uniform(-3, 4), 30, r.uniform(-160, -20), "#4E7356", .42, rib=False))
    if "pillow" not in diff:
        o.append(S.leaf(nx + 62, ny + 2, 46, -45, "#7FAE6A", .5))
    # branch on the right with figs
    o.append(f'<path d="M1010,300 Q880,276 760,300" stroke="#5A4A3C" stroke-width="14" fill="none" stroke-linecap="round"/>')
    for i, fx in enumerate((800, 860, 920)):
        if "fig" in diff and i == 1:
            continue
        o.append(img("I09_fig.png", fx - 16, 302, 32))
    # hornbill on the left branch
    o.append(f'<path d="M-10,250 Q120,230 230,262" stroke="#5A4A3C" stroke-width="14" fill="none" stroke-linecap="round"/>')
    if "hornbill" not in diff:
        o.append(img("I03_hornbill_perched.png", 70, 112, 150))
    # vine with a flower
    o.append(S.vine(640, 0, 220, "#55665A", random.Random(4)))
    if "flower" not in diff:
        fx, fy = 652, 200
        o.append("".join(f'<ellipse cx="{fx + 13*math.cos(math.radians(a)):.1f}" cy="{fy + 13*math.sin(math.radians(a)):.1f}" rx="10" ry="7" '
                         f'transform="rotate({a} {fx + 13*math.cos(math.radians(a)):.1f} {fy + 13*math.sin(math.radians(a)):.1f})" fill="#F2B8C6"/>' for a in range(0, 360, 72))
                 + f'<circle cx="{fx}" cy="{fy}" r="7" fill="{C["gold"]}"/>')
    o.append(S.foliage_frame(W, H, S.PAL["dusk"], random.Random(12), top=False, scale=.55))
    return W, H, "".join(o)


def p12():
    W, H, a = night_scene(set(), "nA")
    _, _, b = night_scene({d for d, _ in DIFFS}, "nB")
    fa = svgbox(W, H, a, "left:10mm;top:41mm;width:190mm;height:102.6mm;border-radius:6mm")
    fb = svgbox(W, H, b, "left:10mm;top:148mm;width:190mm;height:102.6mm;border-radius:6mm")
    tagA = f'<div class="abs chip" style="left:15mm;top:45mm;background:{C["jungle"]}">Picture A</div>'
    tagB = f'<div class="abs chip" style="left:15mm;top:152mm;background:{C["jungle"]}">Picture B</div>'
    borneo = (f'<div class="abs lab" style="left:157mm;top:46mm;font-size:10pt;padding:1.2mm 2.6mm .8mm;border-radius:3mm;background:rgba(255,255,255,.9);color:{C["jungle"]}">'
              f'Borneo · Sabah &amp; Sarawak</div>')
    head = (f'<div class="abs" style="left:14mm;top:11mm;width:182mm">{mission_chip(6, 1)}'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:1.5mm">'
            f'<div class="h1" style="font-size:27pt">Orangutan\'s Night Nest</div></div>'
            f'<div class="body" style="margin-top:1mm">Every evening an orangutan bends branches into a new bed, high in the trees.</div></div>')
    dots = "".join(f'<span style="width:9mm;height:9mm;border-radius:50%;border:.7mm solid {C["orange"]};display:flex;align-items:center;justify-content:center;'
                   f'font-family:Lilita;font-size:12pt;color:{C["orange"]}">{i}</span>' for i in range(1, 6))
    foot = (f'<div class="abs" style="left:14mm;top:255mm;width:182mm;display:flex;justify-content:space-between;align-items:center">'
            f'<div><div class="do">Find 5 differences in picture B.</div><div style="display:flex;gap:2.5mm;margin-top:2mm">{dots}</div></div>'
            f'<div class="fact" style="width:84mm;padding:3mm 3.5mm;background:{C["sand"]};border-radius:3.5mm"><b>Fact</b>Orangutans build a fresh nest almost every night.</div></div>')
    key = {"page": 12, "mission": 6, "differences": [t for _, t in DIFFS], "changed_in": "Picture B"}
    return page(12, head + fa + fb + tagA + tagB + borneo + foot, C["jungle"]), key


# ================================================================== P17 SECRETS OF THE MOSSY FOREST
def p17():
    W, H = 1000, 380
    hero = svgbox(W, H, S.mist_mountains(W, H, seed=21, uid="p17"), "left:0;top:0;width:210mm;height:80mm")
    curve = (f'<svg class="abs" style="left:0;top:71mm;width:210mm;height:10mm" viewBox="0 0 210 10" preserveAspectRatio="none">'
             f'<path d="M0,10 L0,5 C60,0 150,11 210,2 L210,10 Z" fill="#fff"/></svg>')
    head = (f'<div class="card" style="left:14mm;top:12mm;width:104mm;padding:4mm 5mm 4.5mm">{mission_chip(10, 2)}'
            f'<div class="h1" style="font-size:24pt;margin-top:2mm;color:#3E5A35">Secrets of the Mossy Forest</div>'
            f'<div class="body" style="margin-top:1.5mm;font-size:10.5pt">High on Mount Kinabalu in Sabah, the trees wear coats of moss.</div></div>')
    kid = f'<div class="abs" style="left:152mm;top:20mm">{explorer_svg("notebook", "70mm", flip=True)}</div>'
    do = f'<div class="abs do" style="left:15mm;top:79mm;width:182mm">Find the trogon, the birdwing butterfly and 6 pitchers. Circle them!</div>'
    scene = (f'<div class="abs" style="left:15mm;top:88mm;width:180mm;height:143.9mm;border-radius:6mm;overflow:hidden;border:.7mm solid #4F6E40">'
             f'<img src="{(CLEAN/"H02_mossy_forest_clean.png").as_uri()}" style="width:100%;height:100%;display:block"></div>')
    cards = [("Whitehead's trogon", "a red mountain bird", 1, crop("H02_mossy_forest_clean.png", (600, 180, 900, 900), "h02_trogon.png")),
             ("Kinabalu birdwing", "a big butterfly", 1, crop("H02_mossy_forest_clean.png", (1590, 1500, 2010, 1830), "h02_birdwing.png")),
             ("Pitcher plants", "find 6 of them", 6, crop("H02_mossy_forest_clean.png", (1305, 1050, 1515, 1485), "h02_pitcher.png"))]
    out = []
    for i, (name, sub, n, src) in enumerate(cards):
        x = 15 + i * 61
        boxes = "".join(f'<span style="width:3.8mm;height:3.8mm;border-radius:1.1mm;border:.5mm solid #4F6E40"></span>' for _ in range(n))
        out.append(f'<div class="card" style="left:{x}mm;top:237mm;width:58mm;height:38mm;overflow:hidden">'
                   f'<div class="abs lab" style="left:0;top:0;right:0;height:6mm;background:{C["mist"]};color:#3E5A35;font-size:9pt;padding:1.6mm 0 0 3mm">Field guide · {i+1}</div>'
                   f'<img class="abs" src="{src}" style="left:3mm;top:9mm;width:22mm;height:26mm;object-fit:contain;background:#fff">'
                   f'<div class="abs" style="left:27mm;top:9.5mm;width:29mm"><div style="font-weight:900;font-size:9.6pt;line-height:1.12">{name}</div>'
                   f'<div style="font-size:8pt;color:#5C645E;margin-top:.8mm">{sub}</div>'
                   f'<div style="display:flex;flex-wrap:wrap;gap:.9mm;margin-top:2mm">{boxes}</div></div></div>')
    inner = hero + curve + head + do + scene + "".join(out)
    inner += (f'<div class="abs fact" style="left:126mm;top:50mm;width:70mm;background:rgba(255,255,255,.94);border-radius:3.5mm;padding:2.2mm 3mm">'
              f'<b>Fact</b>Mossy forest is often wrapped in cloud.</div>')
    return page(17, inner, C["moss"])


# ================================================================== build
def build():
    keys = []
    pages = [p3(), p5(), p8()]
    pg, k = p10(); pages.append(pg); keys.append(k)
    pg, k = p12(); pages.append(pg); keys.append(k)
    pages.append(p17())
    keys.append({"page": 8, "mission": 2, "find": {"tapir calf": 1, "Rafflesia buds": 3, "butterflies": 5}})
    keys.append({"page": 17, "mission": 10, "find": {"Whitehead's trogon": 1, "Kinabalu birdwing": 1, "pitcher plants": 6}})
    keys.append({"page": 5, "answers": {"Q2": "Zones 2 and 3 (Mount Kinabalu and Kinabatangan River, Sabah)", "Q3": "Zone 5 (Pulau Redang)"}})
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
    out = BUILD / "pilot_v2.html"
    out.write_text(html)
    (ROOT / "05_Editorial_Content/Pilot_Answer_Keys.json").write_text(json.dumps(sorted(keys, key=lambda d: d["page"]), indent=1))
    print(out)


if __name__ == "__main__":
    build()
