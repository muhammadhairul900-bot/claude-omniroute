"""Build the complete 48-page book -> build/book.html (render with tools/render.js).

usage: python3 tools/build_book.py && node tools/render.js build/book.html output/Final_48_Page_Book.pdf build/png
Pages whose Canva art is not uploaded yet show a dashed temporary box; re-running swaps the art in automatically.
"""
import math
import build_pilot as P
from book_common import *  # noqa: F401,F403
from book_common import (C, INK, ROOT, art, band, fact, page, img, pic, spic, has, mission, colour_page, find_page,
                         maze_page, match_page, order_page, checkpoint, txt, numbox, tally, mini_maze, ANSWERS,
                         MISSING, MAGNIFIER, ZONE_TRAIL, scene)
from build_pilot import MAGNIFIER  # noqa: F811

MISSIONS = [  # num, page, short title
    (1, 7, "Whose Footprints?"), (2, 8, "The Hidden Tapir Calf"), (3, 9, "Two Rainforests"),
    (4, 10, "Hornbill Home Delivery"), (5, 11, "Colour the Tapir"), (6, 12, "Orangutan's Night Nest"),
    (7, 14, "Up, Up Kinabalu"), (8, 15, "Cooler and Cooler"), (9, 16, "Colour the Pitcher Plant"),
    (10, 17, "Mossy Forest Secrets"), (11, 18, "Feather Detective"), (12, 19, "Which Mountain?"),
    (13, 21, "Colour the Proboscis Monkey"), (14, 22, "Terrapin to the Sandbank"), (15, 23, "Prints by the River"),
    (16, 24, "Under the River"), (17, 25, "The River Comes Back"), (18, 26, "Treetop, Bank or Water?"),
    (19, 28, "Colour the Stilt Roots"), (20, 29, "Mudskipper Mudflat"), (21, 30, "Trails in the Mud"),
    (22, 31, "Firefly River at Night"), (23, 32, "Tide In, Tide Out"), (24, 33, "Big Claw, Small Claw"),
    (25, 35, "Colour the Clownfish"), (26, 36, "Hatchlings to the Sea"), (27, 37, "Turtle Shell Detective"),
    (28, 38, "Reef Count"), (29, 39, "Jellyfish or Plastic?"), (30, 40, "Seahorse Dad"),
]
ORDER_KEYS = {}   # page -> answer string for order pages


def sv(vb, body, h="100%", w="100%"):
    return f'<svg viewBox="{vb}" style="flex:none;height:{h};width:{w}">{body}</svg>'


def para(t, size="11.5pt"):
    return f'<p style="font-size:{size};margin:0 0 2.2mm">{t}</p>'


# ================================================================== FRONT MATTER
def p1():
    badges = "".join(f'<div style="width:31mm">{art.badge(z, "31mm", "colour", f"t{z}")}</div>' for z in range(1, 6))
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:14mm;background:{C["jungle"]}"></div>
    <div style="position:absolute;left:12mm;right:12mm;top:16mm;bottom:78mm;text-align:center;display:flex;flex-direction:column;justify-content:space-evenly;align-items:center">
      <div class="label" style="font-size:16pt;color:{C["teal"]};letter-spacing:.2em">LITTLE BLOOMS BY LEGACY · VOLUME 3</div>
      <div style="width:26mm">{art.compass(98, C["jungle"], C["gold"], rot=-35)}</div>
      <h1 class="display" style="font-size:62pt;color:{C["jungle"]};line-height:.96">THE MALAYSIAN<br>NATURE QUEST</h1>
      <div style="font-size:17pt;font-weight:800">An Explorer's Adventure Through Malaysia's Wild Wonders</div>
      <div style="display:flex;justify-content:center;gap:4mm">{badges}</div>
      <div><div class="label" style="font-size:17pt;color:{C["orange"]};letter-spacing:.18em">EXPLORE • DISCOVER • SOLVE • PROTECT</div>
      <div style="font-size:13pt;margin-top:2mm;font-weight:800;color:{C["jungle"]}">30 Nature Missions · 5 Adventure Zones · Ages 4–8</div></div>
    </div>
    <div style="position:absolute;left:0;bottom:22mm;width:210mm">{img("P01_five_zone_panorama", "auto", "210mm")}</div>
    <div style="position:absolute;left:0;right:0;bottom:0;height:22mm;background:{C["jungle"]};color:#fff;
      display:flex;align-items:center;justify-content:center;flex-direction:column">
      <div class="display" style="font-size:15pt;color:{C["gold"]}">Every Discovery Begins with an Adventure.</div>
      <div class="label" style="font-size:11pt;margin-top:1mm;letter-spacing:.16em">LITTLE BLOOMS BY LEGACY</div>
    </div>'''
    return f'<section class="page z1" data-page="1">{inner}</section>'


def contents():
    parts = [("Start here", "Welcome, map and checklist", "1–6", C["gold"])]
    parts += [(f"Zone {z}", art.ZONES[z]["name"] + " · 6 missions + checkpoint", f"{7 + (z - 1) * 7}–{13 + (z - 1) * 7}",
               art.ZONES[z]["col"]) for z in range(1, 6)]
    parts += [("Final adventure", "Quest, certificate, notes and answers", "42–48", C["orange"])]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:3mm;padding:1.6mm 0;border-bottom:.35mm dashed #CFC6B2">'
                   f'<span style="flex:none;width:4mm;height:4mm;border-radius:50%;background:{col}"></span>'
                   f'<b style="flex:none;width:34mm;color:{C["jungle"]}">{a}</b><span style="flex:1">{b}</span>'
                   f'<b style="color:{C["jungle"]}">p{pg}</b></div>' for a, b, pg, col in parts)
    return (f'<div style="margin-top:5mm;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm;font-size:11pt">'
            f'<div class="label" style="font-size:13pt;color:{C["jungle"]};margin-bottom:1mm">WHAT\'S INSIDE</div>{rows}</div>')


def p2():
    inner = f'''
    <div class="body" style="top:22mm">
      <div class="label" style="font-size:13pt;color:{C["teal"]}">PUBLISHER INFORMATION</div>
      <h1 class="display" style="font-size:26pt;color:{C["jungle"]};margin:1mm 0 6mm">The Malaysian Nature Quest</h1>
      {para("<b>An Explorer's Adventure Through Malaysia's Wild Wonders</b><br>Volume 3 of the Little Blooms by Legacy learning series.")}
      {para("© 2026 Little Blooms by Legacy. All rights reserved.")}
      <div style="height:4mm"></div>
      <div class="label" style="font-size:12pt;color:{C["jungle"]}">PERSONAL USE LICENCE</div>
      {para("This is a digital printable product. When you buy it, you may print as many copies as you need for your own family or one classroom. Please do not share, resell or upload the file or the pages, in print or online.")}
      <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:3mm">PRINTING TIPS</div>
      {para("Print on A4 paper at 100% (actual size). Thicker paper (120–160 gsm) works best for crayons and markers. The colouring pages are black outlines on white, so they print well on any home printer.")}
      <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:3mm">ABOUT THE FACTS</div>
      {para("The wildlife facts in this book were checked against public sources, including PERHILITAN, Sabah Parks, Sarawak Forestry Corporation, WWF-Malaysia, the Malaysian Nature Society, the IUCN Red List and CITES. Conservation status can change over time. This book is for learning and fun. It is not a field guide.")}
      <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:3mm">SAFETY</div>
      {para("Young explorers should always visit forests, rivers, mangroves and beaches with a grown-up. Never touch, feed or chase wild animals.")}
      <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:3mm">CREDITS</div>
      {para("Map outline based on Natural Earth data (public domain). Fonts: Lilita One, Bebas Neue and Nunito, used under the SIL Open Font License. All illustrations were made for this book.", "10.5pt")}
      {contents()}
    </div>'''
    return page(2, "z1", inner)


MT = [  # code, name, how, icon svg (0 0 40 40)
    ("TC", "Track the Clues", "Look at footprints, feathers and shells. Who left them?",
     art.track("tiger", C["jungle"])),
    ("FW", "Find the Way", "Draw a path through the maze from START to FINISH.",
     f'<path d="M4,4 H36 V36 H4 Z M4,14 H26 M14,24 H36 M14,24 V36" fill="none" stroke="{C["jungle"]}" stroke-width="3.2" stroke-linecap="round"/>'),
    ("HN", "Hidden in Nature", "Search the big picture. Circle what you find.",
     f'<g transform="scale(1.6)">{MAGNIFIER[MAGNIFIER.index(">") + 1:MAGNIFIER.rindex("</svg>")]}</g>'),
    ("MH", "Match the Habitat", "Draw lines or sort each living thing into its home.",
     f'<circle cx="8" cy="10" r="5" fill="{C["orange"]}"/><circle cx="32" cy="30" r="5" fill="{C["orange"]}"/>'
     f'<path d="M12,13 C22,14 18,26 28,28" fill="none" stroke="{C["jungle"]}" stroke-width="3" stroke-linecap="round"/>'),
    ("CD", "Colour the Discovery", "Colour a big picture. Use the colour key to help.",
     f'<path d="M8,32 L28,6 L35,11 L15,37 L7,38 Z" fill="{C["gold"]}" stroke="{C["jungle"]}" stroke-width="2.4" stroke-linejoin="round"/>'
     f'<path d="M24,11 L31,16" stroke="{C["jungle"]}" stroke-width="2.4"/>'),
    ("EC", "Explorer's Challenge", "Spot differences, put pictures in order and solve puzzles.",
     f'<path d="M20,3 L25,15 L38,15 L27,23 L31,36 L20,28 L9,36 L13,23 L2,15 L15,15 Z" fill="{C["gold"]}" stroke="{C["jungle"]}" stroke-width="2.4" stroke-linejoin="round"/>'),
]


def p4():
    types = "".join(
        f'<div style="display:flex;gap:4mm;align-items:center;background:{C["sand"]};border-radius:4mm;padding:5mm 4mm">'
        f'<div style="flex:none;width:15mm;height:15mm;background:#fff;border-radius:50%;display:flex;align-items:center;'
        f'justify-content:center;border:.6mm solid {C["jungle"]}">{sv("0 0 40 40", ic, "9mm", "9mm")}</div>'
        f'<div><div class="display" style="font-size:14pt;color:{C["jungle"]}">{name}</div>'
        f'<div style="font-size:10.5pt;line-height:1.25">{how}</div></div></div>' for code, name, how, ic in MT)
    steps = [("1", "Read the mission", "Ask a grown-up to read the story and the orange instruction with you."),
             ("2", "Do the activity", "Use pencils, crayons or markers. There is no rush!"),
             ("3", "Tick your log", "Every zone ends with a checkpoint. Tick each mission you finish."),
             ("4", "Earn 5 badges", "Pass all five checkpoints, then take the Ultimate Nature Quest on page 42."),
             ("5", "Become a Guardian", "Fill in your certificate on page 44. You did it!")]
    st = "".join(
        f'<div style="display:flex;gap:4mm;align-items:flex-start;margin-bottom:5mm">'
        f'<div style="flex:none;width:11mm;height:11mm;border-radius:50%;background:{C["gold"]};font-family:Lilita One;'
        f'font-size:16pt;display:flex;align-items:center;justify-content:center;border:.6mm solid {INK}">{n}</div>'
        f'<div><div style="font-weight:900;font-size:13pt;color:{C["jungle"]}">{t}</div><div style="font-size:11pt">{d}</div></div></div>'
        for n, t, d in steps)
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:34mm;background:{C["jungle"]};color:#fff;padding:9mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["gold"]}">BEFORE YOU START</div>
      <h1 class="display" style="font-size:32pt">How to Play the Quest</h1>
    </div>
    <div class="body" style="top:42mm">
      <p class="intro">You are a <em>Junior Nature Explorer</em>! Travel through five wild places, finish 30 missions and
      collect five badges. Each mission has a type. Look for its name at the top of the page.</p>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin-top:5mm">{types}</div>
      <div style="display:flex;gap:7mm;margin-top:7mm">
        <div style="flex:1">{st}</div>
        <div style="flex:none;width:52mm;text-align:center">
          {pic("I20_explorer_kid", "Explorer kid", "78mm", "52mm")}
          <div style="font-size:10.5pt;margin-top:2mm;font-weight:800">You will need: pencils, crayons and a curious mind!</div>
        </div>
      </div>
      <div style="margin-top:3mm;border:.6mm dashed {C["teal"]};border-radius:4mm;padding:3.5mm 5mm;font-size:11pt">
        <b style="color:{C["teal"]}">For grown-ups:</b> the missions get a little harder in each zone, from ages 4–5 in
        Zone 1 to ages 7–8 in Zone 5. Younger explorers can skip ahead to the colouring pages. All answers and short
        learning notes are on page 47.</div>
    </div>'''
    return page(4, "z1", inner)


def p6():
    rows = ""
    for z in range(1, 6):
        zc = art.ZONES[z]["col"]
        ms = MISSIONS[(z - 1) * 6:z * 6]
        cells = "".join(
            f'<div style="display:flex;align-items:center;gap:2mm;background:#fff;border-radius:2.5mm;padding:1.4mm 2mm;'
            f'border:.4mm solid {zc}"><span style="flex:none;width:5.5mm;height:5.5mm;border:.5mm solid {INK};border-radius:50%"></span>'
            f'<span style="font-size:9.5pt;line-height:1.1"><b>M{n:02d}</b> {t} <span style="opacity:.6">p{pg}</span></span></div>'
            for n, pg, t in ms)
        rows += f'''
        <div style="display:flex;gap:4mm;align-items:center;background:{C["sand"]};border-radius:4mm;padding:3mm;margin-bottom:3.2mm">
          <div style="flex:none;width:30mm;align-self:stretch;background:{zc};color:#fff;border-radius:3mm;padding:2.5mm;
            display:flex;flex-direction:column;justify-content:center">
            <div class="label" style="font-size:11pt;opacity:.85">ZONE {z}</div>
            <div class="display" style="font-size:14pt;line-height:1.05">{art.ZONES[z]["name"]}</div></div>
          <div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:1.6mm">{cells}</div>
          <div style="flex:none;width:31mm;text-align:center">{art.badge(z, "28mm", "line", f"c{z}")}
            <div class="label" style="font-size:8.5pt;color:{C["jungle"]}">{art.ZONES[z]["badge"]}</div></div>
        </div>'''
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:30mm;background:{C["jungle"]};color:#fff;padding:7mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["gold"]}">KEEP TRACK OF YOUR ADVENTURE</div>
      <h1 class="display" style="font-size:30pt">Explorer's Mission Checklist</h1>
    </div>
    <div class="body" style="top:36mm">
      <div class="do" style="margin:0 0 3mm"><span class="chip">TICK</span>Tick each mission. Colour each badge you earn.</div>
      {rows}
    </div>'''
    return page(6, "z1", inner)


# ================================================================== ZONE 1
def p7():
    t = lambda k: sv("0 0 40 40", art.track(k), "34mm", "34mm")
    left = [t("tapir"), t("tiger"), t("bird"), t("bear")]
    right = [img("I05_sunbear_head"), img("I03_hornbill_perched"), img("I04_tapir_side", "auto", "100%"), img("I01_tiger_head")]
    names = ["Sun bear", "Rhinoceros hornbill", "Malayan tapir", "Malayan tiger"]
    right = [f'<div style="display:flex;flex-direction:column;align-items:center;height:100%;width:100%">'
             f'<div style="flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center">{h}</div>'
             f'<div style="font-weight:800;font-size:10.5pt">{n}</div></div>' for h, n in zip(right, names)]
    left = [f'<div style="display:flex;flex-direction:column;align-items:center">{h}'
            f'<div class="label" style="font-size:11pt">TRACK {l}</div></div>' for h, l in zip(left, "ABCD")]
    note = (f'<div style="display:flex;gap:4mm;margin-top:5mm;font-size:10.5pt">'
            f'<div style="flex:1;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm"><b>Clue:</b> a big cat walks with its claws tucked in.</div>'
            f'<div style="flex:1;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm"><b>Clue:</b> birds walk on thin toes.</div></div>')
    return match_page(7, 1, 1, "Whose Footprints?", "4–5", "TC",
                      "Fresh tracks in the mud! Who walked here this morning?",
                      "Draw a line from each track to its animal.", left, right,
                      "A tiger walks with its claws tucked in, so its tracks show no claw marks.", note=note)


def p8():
    return find_page(8, 1, 2, "The Hidden Tapir Calf", "4–5",
                     "A baby <em>tapir</em> is hiding in the sun and shadow of the forest floor.",
                     "Find the calf, 3 Rafflesia buds and 5 butterflies.", "H01_forest_floor",
                     [("Tapir calf", 1), ("Rafflesia buds", 3), ("Butterflies", 5)],
                     "Tapir calves are born with stripes and spots. They fade after a few months.")


def diff_page(pg, zone, num, title, age, intro, do, code, n, fact_text, diffs=None):
    """Spot-the-difference: the same Canva picture twice; diffs = SVG overlay (viewBox of the image) for the lower copy."""
    w = 170
    if has(code):
        from PIL import Image
        iw, ih = Image.open(ROOT / f"art/icons/{code}.png").size
        h = w * ih / iw
        top = img(code, "auto", f"{w}mm")
        bottom = (f'<div style="position:relative;width:{w}mm;height:{h:.1f}mm">{img(code, "auto", f"{w}mm")}'
                  f'<svg viewBox="0 0 {iw} {ih}" style="position:absolute;inset:0;width:100%;height:100%">{diffs or ""}</svg></div>')
    else:
        h = w * 9 / 16
        top = pic(code, f"{code}: picture A (Canva art pending)", f"{h:.0f}mm", f"{w}mm")
        bottom = pic(code, f"{code}: picture B with {n} changes (pending)", f"{h:.0f}mm", f"{w}mm")
    frame = lambda x, lab: (f'<div style="position:relative;border:.6mm solid {INK};border-radius:3mm;overflow:hidden;width:{w}mm;margin:0 auto">{x}'
                            f'<div class="label" style="position:absolute;left:2mm;top:2mm;background:{C["gold"]};padding:1mm 2mm;border-radius:1.5mm;font-size:11pt">{lab}</div></div>')
    body = (f'<div style="margin-top:4mm;display:flex;flex-direction:column;gap:4mm">{frame(top, "PICTURE A")}{frame(bottom, "PICTURE B")}</div>'
            f'<div style="margin-top:3mm;font-weight:800;font-size:12pt;text-align:center">Differences found: {tally(n)}</div>')
    return mission(pg, zone, num, title, age, "EC", intro, do, "SPOT", body, fact_text)


def p12():
    return diff_page(12, 1, 6, "Orangutan's Night Nest", "5–6",
                     "Every evening an <em>orangutan</em> bends branches into a cosy new bed, high in the trees of Borneo.",
                     "Find 5 differences between the two pictures.", "D01_orangutan_nest", 5,
                     "Orangutans build a fresh nest almost every night. In Malaysia they live in Sabah and Sarawak.")


# ================================================================== ZONE 2
FLAG = ('<path d="M30,92 L30,18" stroke="#1E2420" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M32,18 L80,30 L32,44 Z" fill="#E87545" stroke="#1E2420" stroke-width="4" stroke-linejoin="round"/>'
        '<path d="M8,96 L30,70 L52,96 Z" fill="#9AA7A0" stroke="#1E2420" stroke-width="4" stroke-linejoin="round"/>')


def p14():
    bands = [("ROCKY SUMMIT", "#ECEFF0", 2), ("MOSSY FOREST", "#E6EFD9", 3), ("LOWLAND FOREST", "#F4EAD5", 4)]
    return maze_page(14, 2, 7, "Up, Up Kinabalu", "5–6",
                     "Mount Kinabalu is the tallest mountain in Malaysia. The forest changes as you climb!",
                     "Climb from the lowland forest to the summit.", 8, 9, 701, 22,
                     ("I20_explorer_kid", "Explorer", 22), (FLAG, "", 22),
                     [("I28_pitcher_sanguinea", "Pitcher"), ("I30_birdwing", "Birdwing"), ("I27_trogon", "Trogon")],
                     "Mount Kinabalu in Sabah is 4,095 metres high.", bands=bands, wall=C["slate"])


def p15():
    order = [("I23_climber_3", "C"), ("I21_climber_1", "A"), ("I24_climber_4", "D"), ("I22_climber_2", "B")]
    # climber_1 = bottom (warmest) ... climber_4 = top (coolest)
    panels = [(pic(c, f"Climber {c[-1]}", "100%"), f"Picture {lab}") for c, lab in order]
    ORDER_KEYS[15] = "A=1, B=2, C=3, D=4 (T-shirt at the bottom, warmest clothes at the top)"
    note = (f'<div style="margin-top:4mm;background:{C["sand"]};border-radius:3mm;padding:3mm 4mm;font-size:11pt">'
            f'<b>Clue:</b> look at the clothes and the thermometer. Who needs the warmest jacket?</div>')
    return order_page(15, 2, 8, "Cooler and Cooler", "5–6",
                      "Our explorer is climbing a mountain. The higher she goes, the more she wears!",
                      "Number the pictures 1 to 4, from bottom to top.", panels,
                      "The higher you climb up a mountain, the cooler the air gets.", note=note)


def p16():
    return colour_page(16, 2, 9, "Colour the Pitcher Plant", "5–6",
                       "This giant pitcher plant grows on Mount Kinabalu. A <em>mountain treeshrew</em> has come to visit!",
                       "Colour the pitcher plant and the treeshrew.", "C02_pitcher",
                       [(C["leaf"], "Leaves: green"), ("#B8402E", "Pitcher: red-purple"), ("#8A6240", "Treeshrew: brown")],
                       ["Pitcher", "Treeshrew", "Leaves"],
                       "The pitcher is like a pot. Insects slip in and the plant uses them as food.",
                       "Treeshrews lick sweet nectar from the lid, and their droppings feed the plant!")


def p17():
    return find_page(17, 2, 10, "Secrets of the Mossy Forest", "6–7",
                     "High on the mountain, the forest is wet, green and full of <em>moss</em>. Who is hiding here?",
                     "Find the trogon, the birdwing butterfly and 6 pitchers.", "H02_mossy_forest",
                     [("Whitehead's trogon", 1), ("Birdwing butterfly", 1), ("Pitcher plants", 6)],
                     "Mossy forest is often wrapped in cloud.")


def feather(col, kind):
    if kind == "eye":
        extra = ('<ellipse cx="50" cy="38" rx="13" ry="16" fill="#2F6F80" stroke="#1E2420" stroke-width="2.5"/>'
                 '<ellipse cx="50" cy="38" rx="6" ry="8" fill="#E5A23C" stroke="#1E2420" stroke-width="2"/>')
    else:
        extra = ""
    return (f'<path d="M50,96 L50,10" stroke="#1E2420" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M50,8 C76,22 80,52 54,84 L50,90 L46,84 C20,52 24,22 50,8 Z" fill="{col}" stroke="#1E2420" '
            f'stroke-width="3" stroke-linejoin="round"/>'
            + "".join(f'<path d="M50,{y} L{30 if i % 2 else 70},{y - 8}" stroke="#1E2420" stroke-width="1.6" opacity=".55"/>'
                      for i, y in enumerate(range(26, 80, 9))) + extra)


def p18():
    clues = [("#2B3A67", "", "Dark blue all over, with a whistling song. Lives in Peninsular Malaysia."),
             ("#C8372D", "", "Bright red. Lives in the mossy forest of Mount Kinabalu."),
             ("#8A6240", "eye", "Brown, with shiny blue eye-spots. Lives in Peninsular Malaysia.")]
    left = [f'<div style="display:flex;align-items:center;gap:3mm;height:100%">{sv("0 0 100 100", feather(c, k), "34mm", "20mm")}'
            f'<div style="font-size:10.5pt;font-weight:800;line-height:1.25">{t}</div></div>' for c, k, t in clues]
    birds = [("I25_peacock_pheasant", "Mountain peacock-pheasant"), ("I26_whistling_thrush", "Malayan whistling-thrush"),
             ("I27_trogon", "Whitehead's trogon")]
    right = [f'<div style="display:flex;flex-direction:column;align-items:center;height:100%;width:100%">'
             f'<div style="flex:1;min-height:0;width:100%;display:flex;justify-content:center">{pic(c, n)}</div>'
             f'<div style="font-weight:800;font-size:10.5pt;text-align:center">{n}</div></div>' for c, n in birds]
    return match_page(18, 2, 11, "Feather Detective", "6–7", "TC",
                      "You found three feathers on the mountain path. Which bird dropped each one?",
                      "Match each feather clue to the right bird.", left, right,
                      "The Malayan whistling-thrush lives only in the mountains of Peninsular Malaysia.")


def sort_page(pg, zone, num, title, age, mtype, intro, do, cats, items, fact_text, chip="SORT", head="", foot_note=""):
    """cats: [(letter, name, colour)], items: [(code, label)]. Child writes the letter in each box."""
    ch = "".join(
        f'<div style="flex:1;background:{col};color:#fff;border-radius:3.5mm;padding:3mm;display:flex;align-items:center;gap:3mm">'
        f'<div style="flex:none;width:12mm;height:12mm;border-radius:50%;background:#fff;color:{INK};font-family:Lilita One;'
        f'font-size:20pt;display:flex;align-items:center;justify-content:center">{l}</div>'
        f'<div class="display" style="font-size:14pt;line-height:1.05">{n}</div></div>' for l, n, col in cats)
    cards = "".join(
        f'<div class="card" style="position:relative;min-height:0;padding:2.5mm;display:flex;flex-direction:column;align-items:center">'
        f'<div style="position:absolute;right:2.5mm;top:2.5mm">{numbox("10mm")}</div>'
        f'<div style="flex:1;min-height:0;width:80%;display:flex;align-items:center;justify-content:center">{pic(c, l)}</div>'
        f'<div style="font-weight:800;font-size:10.5pt;text-align:center;line-height:1.15">{l}</div></div>' for c, l in items)
    body = (f'{head}<div style="display:flex;gap:4mm;margin-top:5mm">{ch}</div>'
            f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:4mm;margin-top:5mm">{cards}</div>{foot_note}')
    return mission(pg, zone, num, title, age, mtype, intro, do, chip, body, fact_text)


def p19():
    items = [("I29_pitcher_rajah", "<i>Nepenthes rajah</i> pitcher"), ("I26_whistling_thrush", "Malayan whistling-thrush"),
             ("I30_birdwing", "Kinabalu birdwing"), ("I28_pitcher_sanguinea", "<i>Nepenthes sanguinea</i> pitcher"),
             ("I27_trogon", "Whitehead's trogon"), ("I25_peacock_pheasant", "Mountain peacock-pheasant")]
    pen = P.crop_map("40 60 250 258")
    sab = P.crop_map("700 30 250 200")
    head = (f'<div style="display:flex;gap:5mm;margin-top:4mm">'
            f'<div class="card" style="flex:1;height:30mm;overflow:hidden;background:#E1EFEF">{pen}</div>'
            f'<div class="card" style="flex:1;height:30mm;overflow:hidden;background:#E1EFEF">{sab}</div></div>')
    return sort_page(19, 2, 12, "Which Mountain?", "6–7", "MH",
                     "Malaysia has mountains in the <em>Peninsula</em> and in <em>Sabah</em>. Each has its own special living things.",
                     "Write P or K in each box.",
                     [("P", "Peninsula mountains", C["slate"]), ("K", "Mount Kinabalu, Sabah", C["jungle"])], items,
                     "<i>Nepenthes rajah</i> grows wild only on Mount Kinabalu and nearby Mount Tambuyukon.", head=head)


def p20():
    qs = [("Which plant catches its food in a pot?",
           [(pic("I28_pitcher_sanguinea", "pitcher"), "pitcher plant"), (img("I06_rafflesia"), "Rafflesia"),
            (img("I10_leaf_set"), "leaves")]),
          ("The higher you climb, the air gets…", [(txt("warmer"), "A"), (txt("cooler"), "B")]),
          ("Which bird lives only in the Peninsula's mountains?",
           [(pic("I27_trogon", "trogon"), "trogon"), (pic("I26_whistling_thrush", "thrush"), "whistling-thrush"),
            (img("I03_hornbill_perched"), "hornbill")])]
    return checkpoint(20, 2, "Mountain Checkpoint",
                      "You climbed Kinabalu, met a pitcher plant and solved the feather mystery. Answer the Quick Quest to earn your badge!",
                      qs, "MOUNTAIN SCOUT: you climbed into the clouds!")


# ================================================================== ZONE 3
def p21():
    return colour_page(21, 3, 13, "Colour the Proboscis Monkey", "5–6",
                       "Look at that nose! The <em>proboscis monkey</em> lives in the trees beside Borneo's rivers.",
                       "Colour the monkey and his riverside tree.", "C03_proboscis",
                       [("#D98B4A", "Body: orange-brown"), ("#EFE3CF", "Arms and legs: pale grey"), ("#E6A08A", "Nose: pink")],
                       ["Monkey", "Tree", "River"],
                       "Proboscis monkeys live only on the island of Borneo. In Malaysia, that means Sabah and Sarawak.",
                       "Proboscis monkeys have partly webbed toes and can swim across rivers.")


SANDBANK = ('<path d="M4,80 C20,58 80,58 96,80 Z" fill="#F1DDB0" stroke="#1E2420" stroke-width="4" stroke-linejoin="round"/>'
            '<path d="M2,88 C18,82 30,94 50,88 C70,82 82,94 98,88" fill="none" stroke="#4C9A9A" stroke-width="4" stroke-linecap="round"/>'
            '<ellipse cx="40" cy="70" rx="5" ry="4" fill="#fff" stroke="#1E2420" stroke-width="2.5"/>'
            '<ellipse cx="52" cy="68" rx="5" ry="4" fill="#fff" stroke="#1E2420" stroke-width="2.5"/>'
            '<ellipse cx="62" cy="71" rx="5" ry="4" fill="#fff" stroke="#1E2420" stroke-width="2.5"/>')


def p22():
    goal = "I32_sandbank_nest" if has("I32_sandbank_nest") else SANDBANK
    return maze_page(22, 3, 14, "Terrapin to the Sandbank", "6–7",
                     "Mother <em>painted terrapin</em> needs a clean sandy beach to lay her eggs. Help her swim there safely!",
                     "Guide the terrapin to the sandbank. Avoid nets and rubbish.", 10, 11, 1402, 30,
                     ("I31_painted_terrapin", "Terrapin", 22), (goal, "Sandbank", 26),
                     [("I33_fishing_net", "Net"), ("I34_plastic_bottle", "Bottle"), ("I33_fishing_net", "Net"),
                      ("I34_plastic_bottle", "Bottle")],
                     "Painted terrapins lay their eggs on sandy beaches near rivers. They are Critically Endangered.",
                     wall=C["teal"])


def trail_card(kind):
    """A strip of prints walking across the card (box 0 0 120 40). Stylised for young children."""
    out = []
    if kind == "elephant":
        for i, x in enumerate((14, 44, 74, 104)):
            y = 14 if i % 2 else 27
            out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#1E2420"/>'
                       + "".join(f'<ellipse cx="{x + dx}" cy="{y - 10}" rx="2.6" ry="2" fill="#fff"/>' for dx in (-5, 0, 5)))
    elif kind == "otter":
        for i, x in enumerate((12, 32, 52, 72, 92, 110)):
            y = 13 if i % 2 else 28
            out.append(f'<ellipse cx="{x}" cy="{y + 2}" rx="4.5" ry="4" fill="#1E2420"/>'
                       + "".join(f'<circle cx="{x + dx}" cy="{y - 4 + abs(dx) * .3}" r="1.6" fill="#1E2420"/>' for dx in (-5, -2.5, 0, 2.5, 5)))
    elif kind == "monitor":
        out.append('<path d="M2,21 C14,15 22,27 34,21 C46,15 54,27 66,21 C78,15 86,27 98,21 C106,17 112,21 118,21" '
                   'fill="none" stroke="#1E2420" stroke-width="2.2" stroke-linecap="round"/>')
        for i, x in enumerate((16, 40, 64, 88, 108)):
            y = 9 if i % 2 else 33
            out.append(f'<ellipse cx="{x}" cy="{y}" rx="3.5" ry="3" fill="#1E2420"/>'
                       + "".join(f'<path d="M{x},{y} l{dx},-5" stroke="#1E2420" stroke-width="1.4" stroke-linecap="round"/>' for dx in (-4, -2, 0, 2, 4)))
    else:  # bird
        for i, x in enumerate((14, 40, 66, 92)):
            y = 6 if i % 2 else 18
            out.append(f'<g transform="translate({x - 8},{y}) scale(.42) rotate(90 20 20)">{art.track("bird")}</g>')
    return sv("0 0 120 40", "".join(out), "20mm", "60mm")


def p23():
    left = [trail_card(k) for k in ("monitor", "elephant", "bird", "otter")]
    left = [f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm">{h}'
            f'<div class="label" style="font-size:11pt">TRAIL {l}</div></div>' for h, l in zip(left, "ABCD")]
    an = [("I35_elephant", "Asian elephant"), ("I36_otter", "Otter"), ("I37_water_monitor", "Water monitor lizard"),
          ("I38_kingfisher", "Stork-billed kingfisher")]
    right = [f'<div style="display:flex;flex-direction:column;align-items:center;height:100%;width:100%">'
             f'<div style="flex:1;min-height:0;width:100%;display:flex;justify-content:center">{pic(c, n)}</div>'
             f'<div style="font-weight:800;font-size:10.5pt">{n}</div></div>' for c, n in an]
    note = (f'<div style="margin-top:4mm;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm;font-size:10.5pt">'
            f'<b>Clues:</b> the biggest animal makes the biggest, roundest prints. A lizard drags its long tail. '
            f'A bird has thin toes. An otter has five small round toes.</div>')
    return match_page(23, 3, 15, "Prints by the River", "6–7", "TC",
                      "The muddy riverbank keeps a record of everyone who came to drink last night.",
                      "Match each trail to the animal that made it.", left, right,
                      "Elephants can swim. They use their trunk like a snorkel!", note=note)


def p24():
    return find_page(24, 3, 16, "Under the River", "6–7",
                     "Put on your goggles! Let's look under the water of a Malaysian <em>river</em>.",
                     "Find the fish. Then count 6 pieces of rubbish.", "H03_under_river",
                     [("Arowana dad", 1), ("Kelah fish", 2), ("Archerfish", 1), ("Rubbish to clean up", 6)],
                     "An arowana father keeps his babies safe inside his mouth.")


def p25():
    order = [("I41_river_clear", "Clear water"), ("I39_river_dirty", "A dirty river"),
             ("I42_river_otters", "An otter family"), ("I40_river_cleanup", "Clean-up day")]
    panels = [(pic(c, l, "100%"), l) for c, l in order]
    ORDER_KEYS[25] = "dirty river 1, clean-up day 2, clear water 3, otter family 4"
    return order_page(25, 3, 17, "The River Comes Back to Life", "6–7",
                      "This river was full of rubbish. Then people came to help!",
                      "Number the pictures 1 to 4 to tell the story.", panels,
                      "Otters have come back to some rivers in Kuala Lumpur as the water got cleaner.")


def p26():
    xs = ('<rect width="186" height="44" fill="#fff"/>'
          '<rect y="0" width="186" height="15" fill="#E6EFD9"/><rect y="15" width="186" height="14" fill="#F1DDB0"/>'
          '<rect y="29" width="186" height="15" fill="#D3E8E8"/>'
          '<path d="M0,29 C40,27 60,33 100,30 C140,27 160,32 186,29" fill="none" stroke="#4C9A9A" stroke-width="1.2"/>'
          + "".join(f'<text x="4" y="{y}" font-family="Bebas Neue" font-size="7" fill="#194A37">{t}</text>'
                    for y, t in ((10, "T · TREETOP"), (25, "B · RIVERBANK"), (40, "W · IN THE WATER"))))
    head = f'<div style="margin-top:4mm;border:.6mm solid {INK};border-radius:3mm;overflow:hidden">{sv("0 0 186 44", xs, "auto", "100%")}</div>'
    items = [("I43_proboscis_full", "Proboscis monkey"), ("I44_kelah", "Kelah fish"), ("I35_elephant", "Asian elephant"),
             ("I38_kingfisher", "Stork-billed kingfisher"), ("I31_painted_terrapin", "Painted terrapin"),
             ("I37_water_monitor", "Water monitor lizard")]
    foot = (f'<div style="margin-top:3mm;font-weight:800;font-size:11pt;color:{C["orange"]}">'
            f'Safety first: never play near a river without a grown-up.</div>')
    return sort_page(26, 3, 18, "Treetop, Bank or Water?", "6–7", "MH",
                     "A river has many homes: high in the trees, on the bank and down in the water.",
                     "Write T, B or W in each box.", [], items,
                     "Proboscis monkeys sleep in trees beside the river. Terrapins swim in the water.",
                     head=head, foot_note=foot)


def p27():
    qs = [("Which animal has partly webbed toes and swims across rivers?",
           [(pic("I43_proboscis_full", "proboscis"), "proboscis monkey"), (img("I02_orangutan_head"), "orangutan"),
            (img("I05_sunbear_head"), "sun bear")]),
          ("Which father keeps his babies safe in his mouth?",
           [(txt("Arowana"), "A"), (txt("Otter"), "B"), (txt("Elephant", "11pt"), "C")]),
          ("What brings animals back to a river?",
           [(pic("I39_river_dirty", "dirty"), "rubbish"), (pic("I41_river_clear", "clear"), "clean water")])]
    return checkpoint(27, 3, "River Checkpoint",
                      "You tracked prints, helped a terrapin and cleaned the river. Answer the Quick Quest to earn your badge!",
                      qs, "RIVER GUARDIAN: rivers are happier because of you!")


# ================================================================== ZONE 4
def p28():
    return colour_page(28, 4, 19, "Colour the Stilt-Root Forest", "6–7",
                       "Welcome to the <em>mangrove</em>! These trees stand on tall roots in salty, muddy water.",
                       "Colour the mangrove forest and its roots.", "C04_mangrove",
                       [(C["leaf"], "Leaves: green"), ("#8A6240", "Roots: brown"), ("#B9A88A", "Mud: grey-brown")],
                       ["Tree", "Roots", "Animals"],
                       "Find the long seed hanging from a branch. It is called a propagule.",
                       "Some mangrove seeds start to grow while they are still on the tree.")


def p29():
    return find_page(29, 4, 20, "Mudskipper Mudflat", "6–7",
                     "The tide is out! The <em>mudflat</em> is busy with animals that love mud.",
                     "Find 5 mudskippers and 4 fiddler crabs.", "H04_mudflat",
                     [("Mudskippers", 5), ("Fiddler crabs", 4), ("Kingfisher (bonus!)", 1)],
                     "Mudskippers are fish that can breathe through their skin.")


BURROW = ('<path d="M4,86 C10,56 30,46 50,46 C70,46 90,56 96,86 Z" fill="#B9A88A" stroke="#1E2420" stroke-width="4" stroke-linejoin="round"/>'
          '<ellipse cx="50" cy="74" rx="16" ry="10" fill="#1E2420"/>')
ROOT_PERCH = ('<path d="M0,90 L100,90" stroke="#4C9A9A" stroke-width="4"/>'
              '<path d="M50,10 L50,40 M50,40 C30,46 18,64 14,90 M50,40 C70,46 82,64 86,90 M50,40 C46,60 44,76 44,90" '
              'fill="none" stroke="#8A6240" stroke-width="7" stroke-linecap="round"/>')
MTREE = ('<path d="M50,92 L50,46" stroke="#8A6240" stroke-width="8" stroke-linecap="round"/>'
         '<path d="M50,70 C38,76 30,84 26,94 M50,70 C62,76 70,84 74,94" fill="none" stroke="#8A6240" stroke-width="5" stroke-linecap="round"/>'
         '<circle cx="50" cy="30" r="24" fill="#8CA65A" stroke="#1E2420" stroke-width="4"/>'
         '<circle cx="30" cy="42" r="14" fill="#8CA65A" stroke="#1E2420" stroke-width="4"/>'
         '<circle cx="70" cy="42" r="14" fill="#8CA65A" stroke="#1E2420" stroke-width="4"/>')


def p30():
    L, R = 30, 156
    ys = (34, 104, 174)
    starts = [("I45_fiddler_male", "Fiddler crab"), ("I46_mudskipper", "Mudskipper"), ("I47_heron", "Heron")]
    ends = [(ROOT_PERCH, "Root perch"), (MTREE, "Mangrove tree"), (BURROW, "Burrow")]
    # crab -> burrow (y174), mudskipper -> root perch (y34), heron -> tree (y104)
    route = {0: 2, 1: 0, 2: 1}
    curves = [
        f"M{L + 18},{ys[0]} C80,{ys[0]} 60,150 100,150 C130,150 110,{ys[2]} {R - 18},{ys[2]}",
        f"M{L + 18},{ys[1]} C70,{ys[1] - 60} 90,170 110,110 C125,60 115,{ys[0]} {R - 18},{ys[0]}",
        f"M{L + 18},{ys[2]} C70,{ys[2]} 70,60 95,70 C120,80 120,{ys[1]} {R - 18},{ys[1]}",
    ]
    paths = "".join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="4 2.2" stroke-linecap="round"/>'
                    for d in curves)
    icons = "".join(spic(c, l, L, y, 30) + f'<text x="{L}" y="{y + 22}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="4.4">{l}</text>'
                    for (c, l), y in zip(starts, ys))
    goals = "".join(f'<g transform="translate({R - 15},{y - 17}) scale(.32)">{g}</g>'
                    f'<text x="{R + 1}" y="{y + 22}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="4.4">{l}</text>'
                    for (g, l), y in zip(ends, ys))
    svg = f'<svg viewBox="0 0 186 205" style="width:186mm;display:block">{paths}{icons}{goals}</svg>'
    body = f'<div style="margin-top:5mm">{svg}</div>'
    ORDER_KEYS[30] = "fiddler crab → burrow; mudskipper → root perch; heron → mangrove tree"
    return mission(30, 4, 21, "Trails in the Mud", "7–8", "TC",
                   "At low tide, the mud shows where everyone went. The trails are all tangled up!",
                   "Follow each trail with your finger. Where does each animal go?", "TRACE", body,
                   "Mudskippers blink by pulling their eyes down into their heads.")


def p31():
    return maze_page(31, 4, 22, "Firefly River at Night", "7–8",
                     "Tonight we take a little boat up the river to see the <em>fireflies</em> twinkle on the trees.",
                     "Steer the boat to the firefly trees.", 12, 12, 2203, 40,
                     ("I48_boat", "Boat", 22), ("I49_firefly_tree", "Firefly tree", 28),
                     [("I49_firefly_tree", "Tree"), ("I49_firefly_tree", "Tree")],
                     "Fireflies gather on berembang trees along the river, for example in Kuala Selangor.",
                     wall=C["ocean"])


def p32():
    return diff_page(32, 4, 23, "Tide In, Tide Out", "7–8",
                     "Look carefully at the mangrove riverbank. Something has changed in picture B!",
                     "Find 6 differences between the two pictures.", "D02_mangrove_tide", 6,
                     "Mangrove animals are busy on the mud when the water goes out.")


def p33():
    row = [("I45_fiddler_male", ""), ("I50_fiddler_female", ""), ("I45_fiddler_male", ""),
           ("I50_fiddler_female", ""), ("I50_fiddler_female", ""), ("I45_fiddler_male", "")]
    crabs = "".join(f'<div class="card" style="min-height:0;padding:2mm;display:flex;flex-direction:column;align-items:center">'
                    f'<div style="flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center;'
                    f'{"transform:scaleX(-1);" if i % 2 and has(c) else ""}">{pic(c, "crab")}</div>'
                    f'<div class="label" style="font-size:10pt">{i + 1}</div></div>' for i, (c, _) in enumerate(row))
    roots = sv("0 0 100 100", ROOT_PERCH, "42mm", "42mm")
    sea = sv("0 0 100 100", "".join(f'<path d="M5,{y} C20,{y - 8} 30,{y + 8} 50,{y} C70,{y - 8} 80,{y + 8} 95,{y}" fill="none" stroke="#4C9A9A" stroke-width="5" stroke-linecap="round"/>' for y in (30, 50, 70)), "42mm", "42mm")
    babies = "".join(f'<div style="display:flex;align-items:center;gap:3mm"><div class="card" style="width:46mm;height:36mm;padding:2mm;display:flex;justify-content:center">{pic(c, l)}</div>'
                     f'<div class="dot"></div><div style="font-weight:800;font-size:10.5pt">{l}</div></div>' for c, l in (("I51_baby_fish", "Baby fish"), ("I52_prawn", "Young prawn")))
    body = f'''
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:4mm">PART A · CIRCLE THE MALE CRABS</div>
      <div style="font-size:11pt">A male fiddler crab has one very big claw. A female has two small claws.</div>
      <div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:3mm;margin-top:2mm">{crabs}</div>
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:6mm">PART B · FIND A SAFE NURSERY</div>
      <div style="font-size:11pt">Draw a line from each baby to the safest place to grow up.</div>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:3mm">
        <div style="display:flex;flex-direction:column;gap:4mm">{babies}</div>
        <div style="display:flex;gap:6mm">
          <div style="text-align:center"><div class="dot" style="margin:0 auto 1mm"></div><div class="card" style="padding:1mm">{roots}</div><div style="font-weight:800;font-size:10.5pt">Mangrove roots</div></div>
          <div style="text-align:center"><div class="dot" style="margin:0 auto 1mm"></div><div class="card" style="padding:1mm">{sea}</div><div style="font-weight:800;font-size:10.5pt">Open sea</div></div>
        </div>
      </div>'''
    return mission(33, 4, 24, "Big Claw, Small Claw", "7–8", "MH",
                   "Fiddler crabs wave their claws on the mud. The mangrove roots are a nursery for baby sea animals.",
                   "Circle the males. Then find the babies a safe home.", "CIRCLE", body,
                   "Young fish and prawns grow up safely among mangrove roots.")


def p34():
    qs = [("Which one is a fish that lives on the mud?",
           [(pic("I46_mudskipper", "mudskipper"), "mudskipper"), (pic("I45_fiddler_male", "crab"), "crab"),
            (pic("I47_heron", "heron"), "heron")]),
          ("Which fiddler crab is a male?",
           [(pic("I50_fiddler_female", "crab A"), "A"), (pic("I45_fiddler_male", "crab B"), "B")]),
          ("Where do young fish grow up safely?",
           [(sv("0 0 100 100", ROOT_PERCH, "17mm", "17mm"), "mangrove roots"), (txt("sandy beach", "11pt"), "sandy beach")])]
    return checkpoint(34, 4, "Mangrove Checkpoint",
                      "You found mudskippers, followed muddy trails and saw the fireflies. Answer the Quick Quest to earn your badge!",
                      qs, "MANGROVE PROTECTOR: the roots and the crabs thank you!")


# ================================================================== ZONE 5
def p35():
    return colour_page(35, 5, 25, "Colour the Clownfish Home", "7–8",
                       "Two <em>clownfish</em> live safely among the waving arms of a sea anemone.",
                       "Colour the clownfish and their anemone home.", "C05_clownfish",
                       [(C["orange"], "Clownfish: orange"), ("#fff", "Stripes: white"), ("#C9A6D6", "Anemone: purple or pink")],
                       ["Clownfish", "Anemone", "Coral"],
                       "Clownfish stripes have thin black edges. Colour the stripes white.",
                       "A clownfish's slimy coat stops the anemone from stinging it.")


SEA = ('<rect x="0" y="40" width="100" height="60" rx="8" fill="#D3E8E8" stroke="#1E2420" stroke-width="3"/>'
       + "".join(f'<path d="M8,{y} C22,{y - 8} 34,{y + 8} 50,{y} C66,{y - 8} 78,{y + 8} 92,{y}" fill="none" stroke="#2F6F80" stroke-width="5" stroke-linecap="round"/>' for y in (56, 74, 90))
       + '<text x="50" y="32" text-anchor="middle" font-family="Bebas Neue" font-size="22" fill="#2F6F80">THE SEA</text>')


def p36():
    start = "I54_turtle_nest" if has("I54_turtle_nest") else "I53_hatchling"
    return maze_page(36, 5, 26, "Hatchlings to the Sea", "7–8",
                     "Crack! Baby <em>sea turtles</em> have hatched in the sand. Now they must reach the sea.",
                     "Help the hatchling reach the sea. Avoid crabs and plastic.", 12, 13, 2601, 44,
                     (start, "Hatchling", 22), (SEA, "Sea", 28),
                     [("I56_ghost_crab", "Crab"), ("I55_plastic_bag", "Plastic"), ("I56_ghost_crab", "Crab"),
                      ("I55_plastic_bag", "Plastic")],
                     "Terengganu has banned the sale of turtle eggs since 2022.", wall=C["ocean"])


def shell(side, kind):
    """Top view of a turtle with its shell plates (box 0 0 100 120)."""
    o = ['<ellipse cx="50" cy="12" rx="10" ry="11" fill="#F4EAD5" stroke="#1E2420" stroke-width="2.5"/>']
    for x, y, r in ((18, 34, -35), (82, 34, 35), (24, 96, 30), (76, 96, -30)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{16 if y < 50 else 9}" ry="6" transform="rotate({r} {x} {y})" '
                 f'fill="#F4EAD5" stroke="#1E2420" stroke-width="2.5"/>')
    o.append('<ellipse cx="50" cy="64" rx="33" ry="44" fill="#E5C990" stroke="#1E2420" stroke-width="3"/>')
    if kind == "ridges":
        o.append('<path d="M50,20 C49,60 49,90 50,108 M36,24 C30,60 32,90 44,106 M64,24 C70,60 68,90 56,106 '
                 'M24,36 C18,60 22,86 36,100 M76,36 C82,60 78,86 64,100" fill="none" stroke="#1E2420" stroke-width="2.6"/>')
        return "".join(o)
    o.append('<path d="M41,24 L41,104 M59,24 L59,104" stroke="#1E2420" stroke-width="2.2"/>')
    for y in (40, 56, 72, 88):
        o.append(f'<path d="M41,{y} L59,{y}" stroke="#1E2420" stroke-width="2.2"/>')
    y0, y1 = 26, 102
    for i in range(1, side):
        y = y0 + (y1 - y0) * i / side
        if kind == "overlap":
            o.append(f'<path d="M41,{y + 3} C33,{y - 4} 25,{y - 3} 17,{y + 2}" fill="none" stroke="#1E2420" stroke-width="2.2"/>'
                     f'<path d="M59,{y + 3} C67,{y - 4} 75,{y - 3} 83,{y + 2}" fill="none" stroke="#1E2420" stroke-width="2.2"/>'
                     f'<path d="M40,{y + 6} C33,{y + 1} 27,{y + 1} 20,{y + 5}" fill="none" stroke="#1E2420" stroke-width="1" opacity=".6"/>'
                     f'<path d="M60,{y + 6} C67,{y + 1} 73,{y + 1} 80,{y + 5}" fill="none" stroke="#1E2420" stroke-width="1" opacity=".6"/>')
        else:
            o.append(f'<path d="M41,{y} L17,{y}" stroke="#1E2420" stroke-width="2.2"/><path d="M59,{y} L83,{y}" stroke="#1E2420" stroke-width="2.2"/>')
    return "".join(o)


def p37():
    clues = [(4, "overlap", "4 side plates that overlap like roof tiles."), (6, "plain", "6 or more side plates."),
             (0, "ridges", "No plates! Long ridges down a leathery back."), (4, "plain", "4 smooth side plates.")]
    left = [f'<div style="display:flex;align-items:center;gap:3mm;height:100%">{sv("0 0 100 120", shell(n, k), "34mm", "29mm")}'
            f'<div style="font-size:10.5pt;font-weight:800;line-height:1.25">{t}</div></div>' for n, k, t in clues]
    turtles = [("I58_green_turtle", "Green turtle"), ("I61_leatherback", "Leatherback turtle"),
               ("I59_hawksbill", "Hawksbill turtle"), ("I60_olive_ridley", "Olive ridley turtle")]
    right = [f'<div style="display:flex;flex-direction:column;align-items:center;height:100%;width:100%">'
             f'<div style="flex:1;min-height:0;width:100%;display:flex;justify-content:center">{pic(c, n)}</div>'
             f'<div style="font-weight:800;font-size:10.5pt">{n}</div></div>' for c, n in turtles]
    note = (f'<div style="margin-top:4mm;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm;font-size:10.5pt">'
            f'<b>How to count:</b> count the big plates along ONE side of the shell, between the middle row and the edge.</div>')
    return match_page(37, 5, 27, "Turtle Shell Detective", "7–8", "TC",
                      "Four kinds of sea turtle visit Malaysia. Scientists can tell them apart by their shells!",
                      "Match each shell clue to the right turtle.", left, right,
                      "The hawksbill turtle is Critically Endangered. Its shell plates overlap like roof tiles.", note=note)


def p38():
    rows = "".join(
        f'<div style="display:flex;align-items:center;gap:3mm;background:{C["sand"]};border-radius:3mm;padding:2mm 3.5mm">'
        f'<span style="flex:1;font-weight:800;font-size:12pt">{l}</span>{numbox("10mm")}</div>'
        for l in ("Seahorses", "Clownfish", "Giant clams", "Sea turtles"))
    body = f'''
      <div style="margin-top:5mm;border:.6mm solid {INK};border-radius:4mm;overflow:hidden">{scene("H05_reef", 185, 147.8)}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-top:4mm">{rows}</div>'''
    return mission(38, 5, 28, "Reef Count", "7–8", "HN",
                   "Dive into a Malaysian <em>coral reef</em>! It is one of the busiest places in the sea.",
                   "Count each animal. Write the number in the box.", "COUNT", body,
                   "Corals are animals. They are related to sea anemones.")


def p39():
    row = [("I55_plastic_bag", "?"), ("I62_jellyfish", "?"), ("I55_plastic_bag", "?"), ("I55_plastic_bag", "?"), ("I62_jellyfish", "?")]
    a = "".join(f'<div class="card" style="height:40mm;padding:2mm;display:flex;align-items:center;justify-content:center;background:#EAF4F4">{pic(c, "?")}</div>' for c, _ in row)
    items = [("I63_drink_can", "Drink can"), ("I67_cloth_bag", "Cloth bag"), ("I64_banana_peel", "Banana peel"),
             ("I34_plastic_bottle", "Plastic bottle"), ("I66_newspaper", "Newspaper"), ("I65_glass_jar", "Glass jar")]
    cards = "".join(
        f'<div class="card" style="position:relative;min-height:0;padding:2mm;display:flex;flex-direction:column;align-items:center">'
        f'<div style="position:absolute;right:2mm;top:2mm">{numbox("9mm")}</div>'
        f'<div style="flex:1;min-height:0;width:75%;display:flex;justify-content:center">{pic(c, l)}</div>'
        f'<div style="font-weight:800;font-size:10pt">{l}</div></div>' for c, l in items)
    cats = "".join(f'<div style="flex:1;background:{col};color:#fff;border-radius:3mm;padding:2mm 3mm;display:flex;gap:2.5mm;align-items:center">'
                   f'<span style="width:9mm;height:9mm;border-radius:50%;background:#fff;color:{INK};font-family:Lilita One;font-size:15pt;display:flex;align-items:center;justify-content:center">{l}</span>'
                   f'<span class="display" style="font-size:13pt">{n}</span></div>'
                   for l, n, col in (("U", "Use again", C["leaf"]), ("R", "Recycle", C["teal"]), ("B", "Bin", C["slate"])))
    body = f'''
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:4mm">PART A · WHICH ONES ARE REAL JELLYFISH? CIRCLE THEM.</div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm;margin-top:2mm">{a}</div>
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:6mm">PART B · KEEP PLASTIC OUT OF THE SEA. WRITE U, R OR B.</div>
      <div style="display:flex;gap:3mm;margin-top:2mm">{cats}</div>
      <div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:3mm;margin-top:3mm">{cards}</div>'''
    return mission(39, 5, 29, "Jellyfish or Plastic?", "7–8", "MH",
                   "A hungry sea turtle is looking for jellyfish. But some of these are plastic bags!",
                   "Circle the real jellyfish. Then sort the rubbish.", "SORT", body,
                   "Sea turtles can mistake floating plastic bags for jellyfish.")


def p40():
    order = [("I70_seahorse_3", "C"), ("I68_seahorse_1", "A"), ("I71_seahorse_4", "D"), ("I69_seahorse_2", "B")]
    caps = {"I68_seahorse_1": "Mum and Dad dance together", "I69_seahorse_2": "Mum gives Dad her eggs",
            "I70_seahorse_3": "Dad's pouch grows big", "I71_seahorse_4": "Tiny babies swim out"}
    panels = [(pic(c, caps[c], "100%"), caps[c]) for c, _ in order]
    ORDER_KEYS[40] = "dance 1, eggs to Dad 2, pouch grows 3, babies swim out 4"
    note = (f'<div style="margin-top:4mm;font-size:10.5pt;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm">'
            f'All seahorses are protected in international trade by CITES.</div>')
    return order_page(40, 5, 30, "Seahorse Dad", "7–8",
                      "In the seahorse family, it is Dad who carries the eggs!",
                      "Number the pictures 1 to 4 to tell the story.", panels,
                      "Seahorse fathers carry the eggs in a pouch and give birth to the babies.", note=note)


def p41():
    qs = [("What stops the anemone from stinging a clownfish?", [(txt("slimy coat", "12pt"), "A"), (txt("sharp teeth", "12pt"), "B")]),
          ("Which one could a turtle mistake for a jellyfish?",
           [(pic("I55_plastic_bag", "bag"), "plastic bag"), (pic("I64_banana_peel", "peel"), "banana peel"),
            (pic("I67_cloth_bag", "cloth bag"), "cloth bag")]),
          ("Who carries the seahorse eggs?", [(txt("Dad"), "A"), (txt("Mum"), "B")])]
    return checkpoint(41, 5, "Ocean Checkpoint",
                      "You counted the reef, saved the hatchlings and met the seahorse dad. Answer the Quick Quest to earn your last badge!",
                      qs, "OCEAN DEFENDER: the sea is safer with you!")


# ================================================================== FINAL PAGES
QUEST = [  # zone, question, [(choice, letter)], right letter
    (1, "Which animal lives only on Borneo?", [("orangutan", "G"), ("tiger", "M")]),
    (1, "Which flower has no leaves and no stem?", [("Rafflesia", "U"), ("orchid", "E")]),
    (2, "The higher you climb, the air gets…", [("warmer", "O"), ("cooler", "A")]),
    (2, "A pitcher plant catches food in a…", [("pot", "R"), ("nest", "S")]),
    (3, "Who has webbed toes and swims across rivers?", [("sun bear", "T"), ("proboscis monkey", "D")]),
    (4, "A mudskipper is a kind of…", [("fish", "I"), ("frog", "L")]),
    (4, "Baby fish hide and grow among…", [("mangrove roots", "A"), ("sand dunes", "K")]),
    (5, "Who carries the seahorse eggs?", [("Mum", "B"), ("Dad", "N")]),
]


def p42():
    rows = ""
    for i, (z, q, ch) in enumerate(QUEST):
        zc = art.ZONES[z]["col"]
        chips = "".join(f'<span style="display:inline-flex;align-items:center;gap:1.5mm;border:.5mm solid {INK};border-radius:5mm;'
                        f'padding:.8mm 3mm .8mm 1mm;margin-left:2mm;font-weight:800;font-size:10.5pt;background:#fff">'
                        f'<span style="width:6mm;height:6mm;border-radius:50%;background:{C["gold"]};font-family:Lilita One;'
                        f'display:flex;align-items:center;justify-content:center;font-size:10pt">{l}</span>{t}</span>' for t, l in ch)
        rows += (f'<div style="display:flex;align-items:center;gap:3mm;padding:3.1mm 0;border-bottom:.4mm dashed {C["leaf"]}">'
                 f'<span style="flex:none;width:8mm;height:8mm;border-radius:50%;background:{zc};color:#fff;font-family:Lilita One;'
                 f'display:flex;align-items:center;justify-content:center;font-size:12pt">{i + 1}</span>'
                 f'<span style="flex:1;font-weight:800;font-size:12pt;line-height:1.2">{q}</span>{chips}</div>')
    stones = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm;transform:translateY({(-4 if i % 2 else 3)}mm)">'
        f'<div style="width:19mm;height:17mm;border-radius:50% 50% 45% 55%;background:{C["sand"]};border:.7mm solid {INK};'
        f'display:flex;align-items:center;justify-content:center"><div style="width:10mm;height:9mm;border-bottom:.6mm solid {INK}"></div></div>'
        f'<div class="label" style="font-size:9pt">{i + 1}</div></div>' for i in range(8))
    badges = "".join(f'<div style="width:20mm">{art.badge(z, "20mm", "colour", f"q{z}")}</div>' for z in range(1, 6))
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:46mm;background:{C["jungle"]};color:#fff;padding:8mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["gold"]}">ALL 5 BADGES UNLOCK THE FINAL CHALLENGE</div>
      <h1 class="display" style="font-size:34pt">The Ultimate Nature Quest</h1>
      <div style="display:flex;gap:3mm;margin-top:2mm">{badges}</div>
    </div>
    <div class="body" style="top:52mm">
      <p class="intro">Use what you learned in all five zones. Circle the right answer, then write its <em>letter</em>
      on the stepping stone with the same number. The stones spell a secret word!</p>
      <div style="margin-top:3mm">{rows}</div>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:9mm;padding:0 2mm">
        {pic("I20_explorer_kid", "Explorer", "24mm", "18mm")}{stones}
        <div style="width:18mm">{art.compass(60, C["jungle"], C["gold"], rot=-35)}</div></div>
      <div style="text-align:center;font-weight:900;font-size:13pt;color:{C["jungle"]};margin-top:6mm">
        The secret word is: ____ ____ ____ ____ ____ ____ ____ ____</div>
      <div style="margin-top:7mm;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm;display:flex;gap:4mm;align-items:center">
        <div style="flex:none;width:16mm">{art.badge(1, "16mm", "colour", "qq")}</div>
        <div style="font-size:12pt"><b style="color:{C["jungle"]}">Did you find the secret word?</b> That is what you are now!
        Turn to page 44 and fill in your Malaysian Nature Guardian certificate.</div></div>
    </div>'''
    return page(42, "z1", inner)


PROMISES = [
    ("Stay on the path", "Paths keep plants and animal homes safe.", "I20_explorer_kid"),
    ("Take rubbish home", "Leave only footprints behind.", "I34_plastic_bottle"),
    ("Use less plastic", "Carry a cloth bag and a water bottle.", "I67_cloth_bag"),
    ("Look, don't touch", "Never touch, feed or chase wild animals.", "I05_sunbear_head"),
    ("Let wild plants grow", "Never pick wild flowers or plants.", "I06_rafflesia"),
    ("Share what you learned", "Tell your family and friends about Malaysia's nature.", "I03_hornbill_perched"),
]


def p43():
    cards = "".join(
        f'<div class="card" style="display:flex;gap:3mm;align-items:center;padding:3mm;height:50mm">'
        f'<div style="flex:none;width:34mm;height:42mm;display:flex;align-items:center;justify-content:center">{pic(c, t)}</div>'
        f'<div style="flex:1"><div class="display" style="font-size:14pt;color:{C["jungle"]};line-height:1.05">{t}</div>'
        f'<div style="font-size:10.5pt;margin:1.5mm 0 2mm">{d}</div>'
        f'<div style="display:flex;align-items:center;gap:2mm;font-weight:800;font-size:10pt"><span style="width:6mm;height:6mm;'
        f'border:.6mm solid {INK};border-radius:1.2mm"></span>I promise!</div></div></div>' for t, d, c in PROMISES)
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:34mm;background:{C["leaf"]};color:{INK};padding:8mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["jungle"]}">BE A NATURE GUARDIAN EVERY DAY</div>
      <h1 class="display" style="font-size:32pt;color:#fff">Protect Malaysia's Nature</h1>
    </div>
    <div class="body" style="top:42mm">
      <p class="intro">Malaysia's forests, rivers, mangroves and seas need friends like you. Tick each promise you will keep.</p>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:5mm">{cards}</div>
      <div style="margin-top:6mm;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm">
        <div class="label" style="font-size:13pt;color:{C["jungle"]}">MY OWN PROMISE</div>
        <div style="border-bottom:.5mm solid {INK};height:11mm"></div><div style="border-bottom:.5mm solid {INK};height:11mm"></div>
        <div style="display:flex;gap:8mm;margin-top:5mm;font-weight:800;font-size:11pt"><div style="flex:1">Signed: <span style="display:inline-block;width:45mm;border-bottom:.5mm solid {INK}"></span></div>
        <div style="flex:1">Date: <span style="display:inline-block;width:40mm;border-bottom:.5mm solid {INK}"></span></div></div>
      </div>
    </div>'''
    return page(43, "z1", inner)


def p44():
    rings = "".join(f'<div style="text-align:center;width:28mm">{art.badge(z, "27mm", "line", f"x{z}")}'
                    f'<div class="label" style="font-size:8pt;color:{C["jungle"]}">{art.ZONES[z]["badge"]}</div></div>' for z in range(1, 6))
    corner = lambda r: f'<div style="position:absolute;{r};width:18mm">{art.compass(60, C["jungle"], C["gold"], rot=-35)}</div>'
    inner = f'''
    <div style="position:absolute;inset:9mm;border:2.4mm solid {C["jungle"]};border-radius:6mm"></div>
    <div style="position:absolute;inset:13.5mm;border:.7mm solid {C["gold"]};border-radius:4mm"></div>
    {corner("left:18mm;top:18mm")}{corner("right:18mm;top:18mm")}
    <div style="position:absolute;left:22mm;right:22mm;top:30mm;text-align:center">
      <div class="label" style="font-size:15pt;color:{C["teal"]};letter-spacing:.2em">CERTIFICATE OF ACHIEVEMENT</div>
      <div style="font-size:13pt;margin-top:8mm">This certificate is proudly given to</div>
      <div style="border-bottom:.7mm solid {INK};height:20mm;margin:2mm 10mm 0"></div>
      <div style="font-size:10pt;opacity:.7">name</div>
      <div style="font-size:13pt;margin-top:7mm">for completing all 30 missions of The Malaysian Nature Quest and becoming a</div>
      <h1 class="display" style="font-size:40pt;color:{C["jungle"]};margin-top:4mm;line-height:1">MALAYSIAN<br>NATURE GUARDIAN</h1>
      <div style="display:flex;justify-content:center;gap:2mm;margin-top:9mm">{rings}</div>
      <div style="font-size:11pt;margin-top:2mm;font-weight:800">Colour in each badge you earned.</div>
      <div style="display:flex;justify-content:space-between;gap:16mm;margin-top:14mm;padding:0 6mm">
        <div style="flex:1"><div style="border-bottom:.6mm solid {INK};height:10mm"></div><div style="font-size:10.5pt;margin-top:1mm">Date</div></div>
        <div style="flex:none;width:30mm;height:30mm;border-radius:50%;background:{C["gold"]};border:.8mm solid {C["jungle"]};
          display:flex;align-items:center;justify-content:center;flex-direction:column;color:{C["jungle"]};margin-top:-8mm">
          <div class="label" style="font-size:8pt">LITTLE BLOOMS</div><div class="display" style="font-size:13pt">VOL. 3</div>
          <div class="label" style="font-size:8pt">BY LEGACY</div></div>
        <div style="flex:1"><div style="border-bottom:.6mm solid {INK};height:10mm"></div><div style="font-size:10.5pt;margin-top:1mm">Signed by a grown-up</div></div>
      </div>
    </div>'''
    return f'<section class="page z1" data-page="44">{inner}</section>'


def p45():
    field = lambda lab: (f'<div style="display:flex;align-items:flex-end;gap:2mm;flex:1"><span class="label" style="font-size:11pt;'
                         f'color:{C["jungle"]}">{lab}</span><span style="flex:1;border-bottom:.5mm solid {INK};height:7mm"></span></div>')
    lines = "".join(f'<div style="border-bottom:.45mm solid #9AA7A0;height:10mm"></div>' for _ in range(6))
    boxes = "".join(f'<div style="flex:1"><div class="card" style="height:74mm;border-style:dashed"></div>'
                    f'<div style="display:flex;gap:2mm;margin-top:1.5mm">{field("NAME")}</div></div>' for _ in range(2))
    weather = "".join(f'<span style="display:inline-flex;align-items:center;gap:1.5mm;margin-right:5mm"><span style="width:6mm;height:6mm;'
                      f'border:.5mm solid {INK};border-radius:1.2mm"></span>{w}</span>' for w in ("sunny", "cloudy", "rainy", "windy"))
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:30mm;background:{C["teal"]};color:#fff;padding:7mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["sand"]}">FOR YOUR OWN ADVENTURES</div>
      <h1 class="display" style="font-size:30pt">My Explorer Field Notes</h1>
    </div>
    <div class="body" style="top:38mm">
      <p class="intro">Go outside with a grown-up: a park, a garden, a beach or a forest trail. Look, listen and draw what you find!</p>
      <div style="display:flex;gap:6mm;margin-top:4mm">{field("DATE")}{field("PLACE")}</div>
      <div style="margin-top:4mm;font-weight:800;font-size:11pt">Weather: {weather}</div>
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:6mm">DRAW TWO THINGS YOU DISCOVERED</div>
      <div style="display:flex;gap:6mm;margin-top:2mm">{boxes}</div>
      <div class="label" style="font-size:13pt;color:{C["jungle"]};margin-top:6mm">WHAT DID YOU SEE, HEAR OR SMELL?</div>
      {lines}
      <div style="display:flex;gap:6mm;margin-top:6mm">
        <div style="flex:1;background:{C["sand"]};border-radius:3mm;padding:3mm 4mm;font-weight:800">Animals I saw: {tally(6)}</div>
        <div style="flex:1;background:{C["sand"]};border-radius:3mm;padding:3mm 4mm;font-weight:800">Plants I saw: {tally(6)}</div>
      </div>
    </div>'''
    return page(45, "z3", inner)


GLOSSARY = [
    ("Adaptation", "A body part or habit that helps a living thing survive where it lives."),
    ("Borneo", "A big island. The Malaysian states of Sabah and Sarawak are on Borneo."),
    ("Camouflage", "Colours or patterns that help an animal hide."),
    ("Canopy", "The leafy top layer of a forest, high above the ground."),
    ("Conservation", "Protecting nature, wild animals and plants for the future."),
    ("Coral reef", "An underwater home built by tiny animals called corals."),
    ("Endangered", "At risk of disappearing from the wild."),
    ("Habitat", "The natural home of an animal or plant."),
    ("Mangrove", "A forest of trees that grow in salty water along the coast."),
    ("Mossy forest", "A cool, cloudy mountain forest covered in moss."),
    ("Nursery", "A safe place where young animals grow up."),
    ("Peninsular Malaysia", "The part of Malaysia joined to the mainland of Asia."),
    ("Pitcher plant", "A plant with leaves shaped like pots that catch insects."),
    ("Propagule", "A mangrove seed that starts to grow while still on the tree."),
    ("Tide", "The sea rising and falling along the shore every day."),
    ("Track", "A footprint or mark left by an animal."),
]


def p46():
    items = "".join(
        f'<div style="display:flex;gap:3mm;padding:3.6mm 0;border-bottom:.4mm dashed {C["leaf"]}">'
        f'<div class="display" style="flex:none;width:48mm;font-size:14.5pt;color:{C["jungle"]}">{w}</div>'
        f'<div style="font-size:12pt;line-height:1.3">{d}</div></div>' for w, d in GLOSSARY)
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:30mm;background:{C["jungle"]};color:#fff;padding:7mm 12mm">
      <div class="label" style="font-size:13pt;color:{C["gold"]}">WORDS EVERY EXPLORER SHOULD KNOW</div>
      <h1 class="display" style="font-size:30pt">Nature Discovery Glossary</h1>
    </div>
    <div class="body" style="top:38mm">{items}</div>'''
    return page(46, "z1", inner)


def p47():
    mz = "".join(mini_maze(ANSWERS[p], 31, f"p{p}") for p in (10, 14, 22, 31, 36) if p in ANSWERS)
    key = [
        ("M01 p7", "A tapir · B tiger · C hornbill · D sun bear"),
        ("M02 p8", "1 calf, 3 Rafflesia buds, 5 butterflies"),
        ("M03 p9", "Peninsula: tiger, tapir · Borneo: orangutan · Both: hornbill, sun bear, Rafflesia (different species)"),
        ("M06 p12", "5 differences (see picture B)"),
        ("M08 p15", ORDER_KEYS.get(15, "")),
        ("M10 p17", "1 trogon, 1 birdwing, 6 pitchers"),
        ("M11 p18", "blue → whistling-thrush · red → trogon · eye-spots → peacock-pheasant"),
        ("M12 p19", "P: <i>N. sanguinea</i>, whistling-thrush, peacock-pheasant · K: <i>N. rajah</i>, birdwing, trogon"),
        ("M15 p23", "A monitor lizard · B elephant · C kingfisher · D otter"),
        ("M16 p24", "1 arowana, 2 kelah, 1 archerfish, 6 rubbish"),
        ("M17 p25", ORDER_KEYS.get(25, "")),
        ("M18 p26", "T: proboscis monkey, kingfisher · B: elephant, monitor lizard · W: kelah, terrapin"),
        ("M20 p29", "5 mudskippers, 4 fiddler crabs, 1 kingfisher"),
        ("M21 p30", ORDER_KEYS.get(30, "")),
        ("M23 p32", "6 differences (see picture B)"),
        ("M24 p33", "A: crabs 1, 3 and 6 are males · B: both babies → mangrove roots"),
        ("M27 p37", "overlap → hawksbill · 6+ → olive ridley · ridges → leatherback · 4 smooth → green"),
        ("M28 p38", "3 seahorses, 2 clownfish, 2 giant clams, 1 turtle"),
        ("M29 p39", "A: pictures 2 and 5 · B: can R, cloth bag U, banana peel B, bottle R, newspaper R, jar U or R"),
        ("M30 p40", ORDER_KEYS.get(40, "")),
        ("Checkpoints", "p13: orangutan, C, leaves · p20: pitcher, B, thrush · p27: proboscis, A, clean water · "
                        "p34: mudskipper, B, roots · p41: A, plastic bag, A"),
        ("Quest p42", "G U A R D I A N"),
    ]
    rows = "".join(f'<div style="display:flex;gap:2mm;padding:.9mm 0;border-bottom:.3mm solid #E3DCCB;font-size:9.4pt;line-height:1.22">'
                   f'<b style="flex:none;width:23mm;color:{C["jungle"]}">{a}</b><span>{b}</span></div>' for a, b in key)
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:26mm;background:{C["jungle"]};color:#fff;padding:6mm 12mm">
      <div class="label" style="font-size:12pt;color:{C["gold"]}">FOR GROWN-UPS</div>
      <h1 class="display" style="font-size:27pt">Answer Key and Learning Notes</h1>
    </div>
    <div class="body" style="top:31mm">
      <div style="display:flex;justify-content:space-between;gap:2mm">{mz}</div>
      <div style="margin-top:3mm">{rows}</div>
      <div style="margin-top:3mm;background:{C["sand"]};border-radius:3mm;padding:2.5mm 3.5mm;font-size:9.4pt;line-height:1.3">
        <b>Learning notes.</b> Mountain air cools as you go higher (on Kinabalu, roughly half a degree for every 100 m).
        A pitcher plant does not eat treeshrews; it gets food from their droppings. Colouring pages (M05, M09, M13, M19, M25)
        have no single answer: any careful colouring is right!</div>
    </div>'''
    return page(47, "z1", inner)


def p48():
    vols = [("Volume 1", "Flowers Coloring Book for Kids", "30 real blooms"),
            ("Volume 2", "Tropical Fruits of Malaysia", "30 educational activities"),
            ("Volume 3", "The Malaysian Nature Quest", "30 nature missions")]
    vh = "".join(f'<div style="flex:1;background:{C["sand"]};border-radius:4mm;padding:4mm;text-align:center">'
                 f'<div class="label" style="font-size:12pt;color:{C["teal"]}">{v}</div>'
                 f'<div class="display" style="font-size:14pt;color:{C["jungle"]};margin:1.5mm 0">{t}</div>'
                 f'<div style="font-size:10.5pt">{d}</div></div>' for v, t, d in vols)
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:120mm;background:{C["jungle"]};color:#fff">
      <div style="position:absolute;left:12mm;right:12mm;top:16mm;text-align:center">
        <div style="width:24mm;margin:0 auto">{art.compass(90, "#fff", C["gold"], rot=-35)}</div>
        <div class="label" style="font-size:14pt;color:{C["gold"]};margin-top:5mm;letter-spacing:.2em">ABOUT THE PUBLISHER</div>
        <h1 class="display" style="font-size:38pt;margin-top:2mm">Little Blooms by Legacy</h1>
        <p style="font-size:13pt;margin-top:4mm">We make printable learning books that help children explore the natural world:
        curious, playful and carefully checked. Thank you for exploring Malaysia with us!</p>
      </div>
    </div>
    <div class="body" style="top:130mm">
      <div class="label" style="font-size:13pt;color:{C["jungle"]}">THE LITTLE BLOOMS LIBRARY</div>
      <div style="display:flex;gap:4mm;margin-top:3mm">{vh}</div>
      <p style="font-size:12pt;margin-top:8mm">If your explorer enjoyed this quest, we would love to hear about it.
      You can find all our books on Etsy at <b>Little Blooms by Legacy</b>.</p>
      <div style="margin-top:8mm;display:flex;justify-content:center;gap:5mm">{"".join(f'<div style="width:28mm">{art.badge(z, "28mm", "colour", f"ab{z}")}</div>' for z in range(1, 6))}</div>
      <div style="margin-top:6mm;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm;font-size:11pt">
        <b style="color:{C["jungle"]}">Printing again?</b> You may print extra copies of any page for your own family or
        one classroom, for example a second certificate or more field notes pages.</div>
      <div style="text-align:center;margin-top:10mm">
        <div class="display" style="font-size:20pt;color:{C["jungle"]}">Every Discovery Begins with an Adventure.</div>
        <div class="label" style="font-size:13pt;color:{C["orange"]};margin-top:2mm;letter-spacing:.18em">EXPLORE • DISCOVER • SOLVE • PROTECT</div>
      </div>
    </div>'''
    return page(48, "z1", inner)


# ================================================================== BUILD
def p10_answer():
    import maze
    open_, path, _ = maze.make(6, 7, seed=304, end=(5, 6), min_len=22)
    ANSWERS[10] = dict(cols=6, rows=7, open=open_, path=path, entry=((0, 0), "top"), exit=((5, 6), "right"))


def build():
    pages = [p1(), p2(), P.p3(), p4(), P.p5(), p6(),
             p7(), p8(), P.p9(), P.p10(), P.p11(), p12(), P.p13(),
             p14(), p15(), p16(), p17(), p18(), p19(), p20(),
             p21(), p22(), p23(), p24(), p25(), p26(), p27(),
             p28(), p29(), p30(), p31(), p32(), p33(), p34(),
             p35(), p36(), p37(), p38(), p39(), p40(), p41(),
             p42(), p43(), p44(), p45(), p46()]
    p10_answer()
    pages += [p47(), p48()]
    assert len(pages) == 48
    css = (ROOT / "src/styles/book.css").read_text()
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Malaysian Nature Quest</title>'
            f'<style>{css}</style></head><body>{"".join(pages)}</body></html>')
    out = ROOT / "build/book.html"
    out.write_text(html.replace("url('../fonts/", f"url('{(ROOT / 'fonts').as_posix()}/"))
    print("wrote", out)
    print("art still pending:", " ".join(sorted(MISSING)) or "none")


if __name__ == "__main__":
    build()
