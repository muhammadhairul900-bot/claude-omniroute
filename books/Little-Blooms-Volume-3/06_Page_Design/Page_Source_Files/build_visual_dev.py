"""Visual Development sheets: cover, character sheet + zone identities, badge system + composition types."""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pilot_v2 as B  # noqa: E402
from build_pilot_v2 import C, S, img, icon, explorer_svg, svgbox, glyph, ROOT, BUILD  # noqa: E402

ZONES = [  # name, badge, colours, art kind
    (1, "The Ancient Rainforest", "Rainforest Ranger", [C["jungle"], C["gold"], "#2B6447"], "rain"),
    (2, "The Mountain Mystery", "Mountain Scout", [C["moss"], C["mist"], C["stone"]], "mount"),
    (3, "The River Expedition", "River Guardian", [C["teal"], "#7DB46C", "#E9D7B0"], "E03_river_badge.png"),
    (4, "The Mangrove Secrets", "Mangrove Protector", ["#4E7A45", C["mud"], C["orange"]], "E04_mangrove_badge.png"),
    (5, "The Ocean Discovery", "Ocean Defender", [C["teal"], "#F07A5A", C["marine"]], "E05_ocean_badge.png"),
]


def badge(z, uid, line=False):
    """Unified badge: zone ring + clipped emblem art + live-text ribbon. 200x220 units."""
    n, zname, bname, cols, art = ZONES[z - 1]
    ring = cols[0]
    o = [f'<defs><clipPath id="bc{uid}"><circle cx="100" cy="96" r="74"/></clipPath></defs>',
         f'<circle cx="100" cy="96" r="92" fill="{ring}"/>',
         f'<circle cx="100" cy="96" r="84" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="1 5" stroke-linecap="round"/>',
         f'<circle cx="100" cy="96" r="76" fill="#fff"/>']
    inner = ""
    if art == "rain":
        inner = (svgless(S.rainforest(400, 400, seed=5, uid=f"b{uid}", path=False, frame=False), 26, 22, 148, 148)
                 + img("E01_hornbill_badge.png", 38, 30, 134))
    elif art == "mount":
        inner = (f'<rect x="20" y="20" width="160" height="160" fill="#DCE8EC"/><g transform="translate(0,-22)">'
                 f'<path d="M20,128 L58,92 L74,104 L96,58 L104,70 L114,48 L126,74 L136,66 L180,120 L180,180 L20,180 Z" fill="{C["stone"]}"/>'
                 f'<path d="M96,58 L104,70 L114,48 L122,66 L114,62 L106,78 L100,70 Z" fill="#fff"/>'
                 f'<path d="M20,112 C60,104 90,120 130,108 C150,102 170,110 180,106 L180,124 L20,126 Z" fill="#fff" opacity=".85"/>'
                 f'<path d="M20,140 q12,-14 24,0 q12,-16 26,0 q12,-14 26,0 q12,-16 26,0 q12,-14 26,0 q12,-14 32,0 V180 H20 Z" fill="{C["moss"]}"/>'
                 f'<path d="M20,158 q14,-14 28,0 q14,-14 28,0 q14,-14 28,0 q14,-14 28,0 q14,-14 28,0 q14,-14 28,0 V202 H20 Z" fill="#3E5A35"/></g>')
    else:
        inner = img(art, 22, 18, 156, 156)
    o.append(f'<g clip-path="url(#bc{uid})">{inner}</g>')
    o.append(f'<circle cx="100" cy="96" r="75" fill="none" stroke="{C["ink"]}" stroke-width="3"/>')
    # ribbon
    o.append(f'<path d="M14,160 L36,160 L36,196 L24,186 L8,196 Z" fill="{cols[1] if z != 2 else C["stone"]}"/>'
             f'<path d="M186,160 L164,160 L164,196 L176,186 L192,196 Z" fill="{cols[1] if z != 2 else C["stone"]}"/>'
             f'<rect x="26" y="152" width="148" height="34" rx="6" fill="{C["ink"]}"/>'
             f'<rect x="29" y="155" width="142" height="28" rx="4" fill="{ring}"/>'
             f'<text x="100" y="176" text-anchor="middle" font-family="Bebas" font-size="{21 if len(bname) <= 14 else 17}" letter-spacing="{1.2 if len(bname) <= 14 else .4}" fill="#fff">{bname.upper()}</text>')
    o.append("".join(f'<path transform="translate({x},{12}) scale(.9)" d="M0,-7 L2,-2 L7,-2 L3,1.5 L4.5,7 L0,3.5 L-4.5,7 L-3,1.5 L-7,-2 L-2,-2 Z" fill="{C["gold"]}" stroke="{C["ink"]}" stroke-width="1"/>'
                     for x in (78, 100, 122)))
    return "".join(o)


def svgless(content, x, y, w, h, vb=None):
    """Nest a scene as an inner <svg> positioned in parent units."""
    import re
    m = re.search(r'<rect width="(\d+)" height="(\d+)"', content)
    vw, vh = (m.group(1), m.group(2)) if m else (w, h)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid slice">{content}</svg>'


def badge_svg(z, css, uid):
    return f'<svg class="abs" style="{css}" viewBox="0 0 200 200">{badge(z, uid)}</svg>'


# ================================================================== COVER
def cover():
    W, H = 1000, 1414
    sc = S.rainforest(W, H, seed=3, uid="cv", path=True)
    sc += f'<path d="M560,520 Q760,494 1010,530" stroke="#5A4630" stroke-width="20" fill="none" stroke-linecap="round"/>'
    sc += img("I03_hornbill_perched.png", 700, 330, 230)
    sc += img("I04_tapir_side.png", 590, 830, 330)
    sc += img("I06_rafflesia.png", 40, 930, 190)
    sc += S.leaf(0, 1414, 200, -40, "#194A37") + S.leaf(300, 1430, 170, -125, "#2B6447") + S.leaf(1000, 1300, 220, -150, "#194A37")
    sc += (f'<defs><linearGradient id="cvt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F2E22" stop-opacity=".92"/>'
           f'<stop offset=".33" stop-color="#0F2E22" stop-opacity=".55"/><stop offset=".5" stop-color="#0F2E22" stop-opacity="0"/></linearGradient>'
           f'<linearGradient id="cvb" x1="0" y1="0" x2="0" y2="1"><stop offset=".78" stop-color="#0F2E22" stop-opacity="0"/>'
           f'<stop offset="1" stop-color="#0F2E22" stop-opacity=".9"/></linearGradient></defs>'
           f'<rect width="{W}" height="{H}" fill="url(#cvt)"/><rect width="{W}" height="{H}" fill="url(#cvb)"/>')
    bg = svgbox(W, H, sc, "left:0;top:0;width:210mm;height:297mm")
    kid = f'<div class="abs" style="left:66mm;top:128mm">{explorer_svg("point", "112mm")}</div>'
    t = (f'<div class="abs" style="left:0;right:0;top:14mm;text-align:center;color:#fff">'
         f'<div class="lab" style="font-size:13pt;letter-spacing:.3em;color:{C["gold"]}">Little Blooms by Legacy · Volume 3</div>'
         f'<div style="font-family:Lilita;font-size:30pt;line-height:1;margin-top:5mm;letter-spacing:.02em">THE MALAYSIAN</div>'
         f'<div style="font-family:Lilita;font-size:58pt;line-height:.95;color:{C["gold"]};text-shadow:0 1.2mm 0 #0F2E22">NATURE QUEST</div>'
         f'<div style="font-weight:800;font-size:13pt;margin-top:4mm">A Cinematic Wildlife Adventure Activity Book</div>'
         f'<div class="lab" style="font-size:12pt;letter-spacing:.24em;margin-top:3.5mm;color:#DDE8D6">Explore • Discover • Solve • Protect</div></div>')
    badges = "".join(badge_svg(z, f"left:{19 + (z-1)*35.5}mm;top:236mm;width:30mm;height:30mm", f"cv{z}") for z in range(1, 6))
    bot = (f'<div class="abs" style="left:0;right:0;top:269mm;text-align:center;color:#fff">'
           f'<div style="font-family:Lilita;font-size:17pt">Every Discovery Begins with an Adventure</div>'
           f'<div class="lab" style="font-size:11pt;letter-spacing:.18em;margin-top:2mm;color:{C["gold"]}">30 Missions · 5 Zones · 5 Badges · Ages 4–8 · Printable</div></div>')
    return f'<section class="page" data-page="1">{bg}{kid}{t}{badges}{bot}</section>'


# ================================================================== CHARACTER + ZONES
def sheet_head(kicker, title):
    return (f'<div class="abs" style="left:14mm;top:12mm"><div class="lab" style="font-size:11pt;color:{C["orange"]}">{kicker}</div>'
            f'<div class="h1" style="font-size:25pt;margin-top:1mm">{title}</div></div>')


def chars():
    poses = [("wave", "Wave · welcome & badges"), ("point", "Point · how to play"), ("map", "Map · expedition map"), ("notebook", "Notebook · checkpoints")]
    o = [sheet_head("Visual development · 1", "Junior Nature Explorer")]
    o.append(f'<div class="abs" style="left:10mm;top:32mm;width:190mm;height:104mm;border-radius:6mm;background:{C["sand"]}"></div>')
    for i, (p, cap) in enumerate(poses):
        x = 14 + i * 46
        o.append(f'<div class="abs" style="left:{x}mm;top:35mm">{explorer_svg(p, "84mm")}</div>'
                 f'<div class="abs lab" style="left:{x}mm;top:121mm;width:46mm;text-align:center;font-size:10pt;color:{C["jungle"]}">{cap}</div>')
    sw = [("Shirt", "#E87545"), ("Hat", "#E9D3A6"), ("Band / pack", "#194A37"), ("Straps", "#E5A23C"), ("Shorts", "#9C7A4E"),
          ("Boots", "#6B4A2B"), ("Notebook", "#4C9A9A"), ("Skin", "#C68B5E")]
    o.append('<div class="abs" style="left:14mm;top:129mm;width:182mm;display:flex;gap:2.4mm">')
    for n, h in sw:
        o.append(f'<div style="flex:1;display:flex;align-items:center;gap:1.4mm"><span style="width:5mm;height:5mm;border-radius:50%;background:{h};'
                 f'border:.3mm solid #0003"></span><span style="font-size:6.8pt;font-weight:800;line-height:1.05">{n}<br><span style="color:#7A827C">{h}</span></span></div>')
    o.append("</div>")
    rules = ["Same outfit, colours and proportions on every page; drawn as vector, never AI-regenerated.",
             "Appears where a guide helps: welcome, how to play, map, checkpoints, final quest, certificate.",
             "On mission pages the wildlife is the hero. The explorer is never larger than the focal animal.",
             "Never covers an answer area, an instruction or the page number."]
    o.append(f'<div class="abs" style="left:14mm;top:139mm;width:182mm;font-size:9pt;line-height:1.4">'
             + "".join(f'<div style="display:flex;gap:2mm"><span style="flex:none;width:2mm;height:2mm;border-radius:50%;background:{C["orange"]};margin-top:1.6mm"></span>{r}</div>' for r in rules) + "</div>")
    # zone identities
    o.append(f'<div class="abs lab" style="left:14mm;top:166mm;font-size:15pt;color:{C["jungle"]}">Five zone identities</div>')
    for i, (n, zname, bname, cols, art) in enumerate(ZONES):
        x = 10 + i * 38.4
        if n == 1:
            pic = svgbox(1000, 900, S.rainforest(1000, 900, seed=9, uid="zi1"), "left:0;top:0;width:100%;height:100%")
        elif n == 2:
            pic = svgbox(1000, 900, S.mist_mountains(1000, 900, seed=4, uid="zi2"), "left:0;top:0;width:100%;height:100%")
        else:
            pos = {3: "47%", 4: "68%", 5: "93%"}[n]
            pic = (f'<img src="{icon("P01_five_zone_panorama.png")}" style="position:absolute;height:100%;left:0;top:0;'
                   f'width:auto;object-fit:cover;object-position:{pos} 50%;width:100%">')
        o.append(f'<div class="abs" style="left:{x}mm;top:174mm;width:36mm;height:96mm;border-radius:5mm;overflow:hidden;background:#fff;'
                 f'box-shadow:0 0 0 .5mm #E1DCCD">'
                 f'<div style="position:relative;height:40mm;overflow:hidden">{pic}</div>'
                 f'<div style="padding:2.5mm 2.6mm"><div class="lab" style="font-size:10pt;color:{cols[0]}">Zone {n}</div>'
                 f'<div style="font-weight:900;font-size:9pt;line-height:1.15;min-height:8mm">{zname}</div>'
                 f'<div style="display:flex;gap:1.2mm;margin-top:2mm">'
                 + "".join(f'<span style="flex:1;height:7mm;border-radius:1.6mm;background:{c}"></span>' for c in cols) +
                 f'</div><div style="font-size:6.4pt;color:#7A827C;margin-top:1mm">{" · ".join(cols)}</div></div>'
                 f'<svg style="position:absolute;left:6mm;bottom:2mm;width:24mm;height:24mm" viewBox="0 0 200 200">{badge(n, f"zi{n}")}</svg></div>')
    return f'<section class="page" data-page="91">{"".join(o)}{B.folio("VD1", C["jungle"])}</section>'


# ================================================================== BADGES + COMPOSITIONS
COMPS = [("A", "Cinematic scene activity", "Full-bleed film window + task card", "p3, p8, p17"),
         ("B", "Visual puzzle", "Maze or path drawn into the scene", "p10, p14"),
         ("C", "Wildlife investigation", "Clue cards around one hero animal", "p7, p18"),
         ("D", "Full-scene colouring", "Edge-to-edge line art, small key", "p11, p16"),
         ("E", "Interactive map", "Illustrated map + route + questions", "p5, p9"),
         ("F", "Discovery / classification", "Sort cards into habitat columns", "p19, p26"),
         ("G", "Sequencing / logic", "Spot-the-difference or story panels", "p12, p15"),
         ("H", "Checkpoint", "Badge reveal + 3-question recap", "p13, p20")]


def wire(k):
    """Schematic page thumbnail 60x85 units."""
    g, d, a = "#E3E7E1", "#B8C2B6", C["orange"]
    o = [f'<rect width="60" height="85" rx="3" fill="#fff" stroke="#C9CFC6" stroke-width=".8"/>']
    t = lambda y, w=30: f'<rect x="5" y="{y}" width="{w}" height="3.2" rx="1" fill="{C["jungle"]}"/>'
    if k == "A":
        o += [f'<rect x="0" y="0" width="60" height="44" rx="3" fill="#CFE0B4"/>', '<rect x="5" y="5" width="28" height="11" rx="2" fill="#fff"/>',
              t(8, 20), f'<rect x="5" y="50" width="50" height="2" fill="{d}"/>', f'<rect x="5" y="58" width="50" height="20" rx="2" fill="{g}"/>']
    elif k == "B":
        o += [t(5), f'<rect x="5" y="13" width="50" height="58" rx="3" fill="#F1F5E9"/>']
        o += [f'<path d="M10,20 h20 v10 h-10 v10 h25 v-15 M15,50 h30 v12 h-20 M50,20 v40" stroke="{C["jungle"]}" stroke-width="1.6" fill="none"/>']
    elif k == "C":
        o += [t(5), f'<circle cx="30" cy="40" r="14" fill="#CFE0B4"/>'] + [f'<rect x="{x}" y="{y}" width="16" height="11" rx="2" fill="{g}"/>' for x, y in ((4, 20), (40, 20), (4, 56), (40, 56))]
    elif k == "D":
        o += [t(5), f'<rect x="4" y="12" width="52" height="62" rx="3" fill="#fff" stroke="{C["ink"]}" stroke-width=".9"/>',
              f'<path d="M10,60 q10,-25 20,-5 t20,-15" stroke="{C["ink"]}" stroke-width=".8" fill="none"/>'] + [f'<circle cx="{x}" cy="79" r="2.4" fill="{c}"/>' for x, c in ((10, a), (17, C["teal"]), (24, C["gold"]))]
    elif k == "E":
        o += [t(5), f'<rect x="4" y="12" width="52" height="30" rx="3" fill="#E4F2F1"/>', '<path d="M10,30 q8,-12 14,-2 q6,8 18,-6 l8,6 v8 h-40 Z" fill="#CFE0B4"/>',
              f'<path d="M14,28 Q30,14 46,24" stroke="{a}" stroke-width="1" stroke-dasharray="1 2" fill="none"/>'] + [f'<rect x="{4+i*10.6}" y="46" width="9" height="10" rx="1.6" fill="{g}"/>' for i in range(5)]
    elif k == "F":
        o += [t(5)] + [f'<rect x="{4+i*18}" y="14" width="16" height="50" rx="2" fill="{c}"/>' for i, c in enumerate(("#CFE0B4", "#D6EAE8", "#EADCC6"))] + \
             [f'<rect x="{6+i*9}" y="69" width="7" height="9" rx="1.4" fill="{d}"/>' for i in range(6)]
    elif k == "G":
        o += [t(5)] + [f'<rect x="{4 + (i%2)*27}" y="{14 + (i//2)*30}" width="25" height="27" rx="2" fill="{g}"/><circle cx="{8 + (i%2)*27}" cy="{18 + (i//2)*30}" r="3" fill="{a}"/>' for i in range(4)]
    else:
        o += [f'<circle cx="30" cy="26" r="16" fill="{C["gold"]}"/>', f'<circle cx="30" cy="26" r="11" fill="#fff"/>', t(46, 50)] + [f'<rect x="5" y="{54+i*8}" width="50" height="5" rx="1.4" fill="{g}"/>' for i in range(3)]
    return "".join(o)


def badges_comps():
    o = [sheet_head("Visual development · 2", "Badge system &amp; page compositions")]
    o.append(f'<div class="abs" style="left:10mm;top:32mm;width:190mm;height:58mm;border-radius:6mm;background:{C["sand"]}"></div>')
    for z in range(1, 6):
        n, zname, bname, cols, art = ZONES[z - 1]
        x = 13 + (z - 1) * 37
        o.append(badge_svg(z, f"left:{x}mm;top:35mm;width:34mm;height:34mm", f"bs{z}"))
        msg = {1: "You tracked the tiger and helped the hornbill!", 2: "You climbed into the clouds!", 3: "You followed the river!",
               4: "You found the secrets in the mud!", 5: "You dived into the reef!"}[z]
        o.append(f'<div class="abs" style="left:{x}mm;top:71mm;width:34mm;text-align:center"><div class="lab" style="font-size:9pt;color:{cols[0]}">Zone {z}</div>'
                 f'<div style="font-size:7.6pt;line-height:1.25;font-weight:800;margin-top:.6mm">{msg}</div></div>')
    o.append(f'<div class="abs fact" style="left:14mm;top:94mm;width:182mm;font-size:8.6pt;color:#5C645E">One badge frame for all five zones: zone-colour ring, emblem art, '
             f'live-text ribbon. Rainforest and Mountain emblems use the book\'s own vector scenes; River, Mangrove and Ocean use the approved Canva emblems.</div>')
    o.append(f'<div class="abs lab" style="left:14mm;top:112mm;font-size:15pt;color:{C["jungle"]}">Eight composition types</div>')
    for i, (k, name, desc, pages) in enumerate(COMPS):
        x = 10 + (i % 4) * 48
        y = 120 + (i // 4) * 80
        o.append(f'<svg class="abs" style="left:{x+4}mm;top:{y}mm;width:38mm;height:53.8mm" viewBox="0 0 60 85">{wire(k)}</svg>'
                 f'<div class="abs" style="left:{x}mm;top:{y+55}mm;width:46mm;text-align:center">'
                 f'<div style="font-family:Lilita;font-size:12pt;color:{C["orange"]}">{k} · <span style="color:{C["jungle"]}">{name}</span></div>'
                 f'<div style="font-size:7.8pt;line-height:1.25;color:#5C645E">{desc}</div>'
                 f'<div class="lab" style="font-size:8pt;color:#8A928C;margin-top:.6mm">e.g. {pages}</div></div>')
    return f'<section class="page" data-page="92">{"".join(o)}{B.folio("VD2", C["jungle"])}</section>'


def build():
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{B.CSS}</style></head><body>'
            f'{cover()}{chars()}{badges_comps()}</body></html>')
    out = BUILD / "visual_dev.html"
    out.write_text(html)
    print(out)


if __name__ == "__main__":
    build()
