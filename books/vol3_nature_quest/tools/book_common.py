"""Shared building blocks for the full 48-page book (re-uses the approved pilot system)."""
import random
from build_pilot import *  # noqa: F401,F403  (C, INK, art, maze, band, fact, page, img, svg_icon, ICON_DIR, ROOT ...)
from build_pilot import ICON_DIR, ROOT, C, INK, art, maze, band, fact, page, img, svg_icon  # noqa: F811

CLEAN = ROOT / "art/clean"
MISSING = set()          # icon codes not yet supplied (reported by the build)

ZONE_TRAIL = {1: "tiger", 2: "bird", 3: "bear", 4: "bird", 5: "compass"}
TYPE = {"TC": "TRACK THE CLUES", "FW": "FIND THE WAY", "HN": "HIDDEN IN NATURE",
        "MH": "MATCH THE HABITAT", "CD": "COLOUR THE DISCOVERY", "EC": "EXPLORER'S CHALLENGE"}


def has(code):
    return (ICON_DIR / f"{code}.png").exists()


def pic(code, label, h="100%", w="auto"):
    """User icon if supplied, otherwise a clearly marked temporary box (swapped in automatically later)."""
    if has(code):
        return img(code, h, w)
    MISSING.add(code)
    return (f'<div style="height:{h if h != "auto" else "100%"};width:{w if w != "auto" else "100%"};min-height:12mm;'
            f'border:.5mm dashed {C["leaf"]};border-radius:3mm;background:#FAF5EA;display:flex;align-items:center;'
            f'justify-content:center;text-align:center;font-size:9pt;font-weight:800;color:{C["jungle"]};padding:1mm">'
            f'<span>{label}</span></div>')


def spic(code, label, cx, cy, h):
    """SVG version of pic() (inside an <svg>)."""
    if has(code):
        return svg_icon(code, cx, cy, h)
    MISSING.add(code)
    w = h
    return (f'<g><rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="2" fill="#FAF5EA" stroke="{C["leaf"]}" '
            f'stroke-width=".5" stroke-dasharray="1.5 1"/><text x="{cx}" y="{cy+1.2}" text-anchor="middle" '
            f'font-family="Nunito" font-weight="800" font-size="3.2" fill="{C["jungle"]}">{label}</text></g>')


def scene(code, width_mm, height_mm):
    """Cleaned black line art (vector) from art/clean."""
    svg = (CLEAN / f"{code}.svg").read_text()
    return svg.replace('<svg ', f'<svg style="width:{width_mm}mm;height:{height_mm}mm;display:block" ', 1)


def mission(pg, zone, num, title, age, mtype, intro, do, chip, body, fact_text, slim=True):
    inner = band(zone, num, title, "", age, TYPE[mtype], slim=slim) + f'''
    <div class="body" style="top:{30 if slim else 40}mm;bottom:37mm;display:flex;flex-direction:column">
      <p class="intro" style="margin-bottom:1mm">{intro}</p>
      <div class="do"><span class="chip">{chip}</span>{do}</div>
      {body}
    </div>''' + fact(fact_text)
    return page(pg, f"z{zone}", inner, ZONE_TRAIL[zone])


def numbox(size="9mm", txt=""):
    return (f'<div style="width:{size};height:{size};border:.6mm solid {INK};border-radius:2mm;background:#fff;'
            f'display:flex;align-items:center;justify-content:center;font-family:Lilita One;font-size:14pt">{txt}</div>')


def tally(n_boxes):
    return "".join(f'<span style="display:inline-block;width:6mm;height:6mm;border:.5mm solid {INK};border-radius:1.2mm;'
                   f'margin-right:1.2mm;vertical-align:middle;background:#fff"></span>' for _ in range(n_boxes))


# ---------------------------------------------------------------- page templates
def colour_page(pg, zone, num, title, age, intro, do, code, key, ticks, note, fact_text):
    keyh = "".join(
        f'<div style="display:flex;align-items:center;gap:2.5mm"><span style="flex:none;width:11mm;height:8mm;border-radius:2mm;'
        f'background:{bg};border:.5mm solid {INK}"></span><span style="font-size:11pt;font-weight:800;line-height:1.15">{t}</span></div>'
        for bg, t in key)
    tick = "".join(f'<span style="display:inline-flex;align-items:center;gap:2mm;margin-right:6mm"><span style="width:6.5mm;'
                   f'height:6.5mm;border:.6mm solid {INK};border-radius:1.2mm;background:#fff"></span>{t}</span>' for t in ticks)
    body = f'''
      <div style="margin-top:6mm;margin-bottom:7mm">{scene(code, 186, 148.6)}</div>
      <div style="display:flex;justify-content:space-between;gap:4mm">{keyh}</div>
      <div style="margin-top:8mm;display:flex;align-items:center;gap:5mm;font-size:12pt;font-weight:800">
        <span class="chip" style="background:{C['leaf']}">I COLOURED</span>{tick}</div>
      <p style="margin-top:4mm;font-size:11pt">{note}</p>'''
    return mission(pg, zone, num, title, age, "CD", intro, do, "COLOUR", body, fact_text)


def find_page(pg, zone, num, title, age, intro, do, code, items, fact_text, extra=""):
    """items: (label, count) ; scene full width + a find list with tally boxes."""
    rows = "".join(
        f'<div style="display:flex;align-items:center;justify-content:space-between;gap:3mm;background:{C["sand"]};'
        f'border-radius:3mm;padding:2mm 3.5mm"><span style="font-weight:800;font-size:11.5pt">{lab}</span>'
        f'<span>{tally(n)}</span></div>' for lab, n in items)
    body = f'''
      <div style="margin-top:5mm;border:.6mm solid {INK};border-radius:4mm;overflow:hidden">{scene(code, 185, 147.8)}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-top:4mm">{rows}</div>
      {extra}'''
    return mission(pg, zone, num, title, age, "HN", intro, do, "FIND", body, fact_text)


ANSWERS = {}   # page -> maze data for the answer key


def marker(code, label, cx, cy, h):
    """Icon code, or raw SVG (string starting with '<') drawn in a 0..100 box."""
    if code.startswith("<"):
        return f'<g transform="translate({cx - h/2:.2f},{cy - h/2:.2f}) scale({h/100:.4f})">{code}</g>'
    return spic(code, label, cx, cy, h)


def maze_page(pg, zone, num, title, age, intro, do, cols, rows, seed, min_len, start, goal, extras, fact_text,
              bands=None, wall=None, note=""):
    """Rectangular maze, entry bottom-left, exit top-right. start/goal: (code,label,h). extras: [(code,label)]
    placed on dead-end cells (obstacles/decoys)."""
    cell = min(176 / cols, 158 / rows)
    W, H = cols * cell, rows * cell
    s_code, s_lab, s_h = start
    g_code, g_lab, g_h = goal
    mx, my = (186 - W) / 2, g_h + 6
    open_, path, used = maze.make(cols, rows, seed=seed, start=(0, rows - 1), end=(cols - 1, 0), min_len=min_len)
    walls = maze.svg_walls(open_, cols, rows, cell, mx, my, entry=((0, rows - 1), "bottom"), exit_=((cols - 1, 0), "top"))
    bg = f'<rect x="{mx}" y="{my}" width="{W}" height="{H}" fill="#fff"/>'
    if bands:     # (label, colour, n_rows) from the top
        y = my
        for lab, col, nr in bands:
            h = nr * cell
            bg += (f'<rect x="{mx}" y="{y:.2f}" width="{W}" height="{h:.2f}" fill="{col}"/>'
                   f'<text x="{mx - 2.5:.2f}" y="{y + h/2:.2f}" transform="rotate(-90 {mx - 2.5:.2f} {y + h/2:.2f})" '
                   f'text-anchor="middle" font-family="Bebas Neue" font-size="5" letter-spacing=".4" '
                   f'fill="{C["jungle"]}">{lab}</text>')
            y += h
    deg = {}
    for e in open_:
        for c in e:
            deg[c] = deg.get(c, 0) + 1
    on_path = set(path)
    dead = sorted((c for c, d in deg.items() if d == 1 and c not in on_path), key=lambda c: (c[1], c[0]))
    rnd = random.Random(seed)
    rnd.shuffle(dead)
    near_path = [c for c in path[2:-2]]
    obs = ""
    for i, (code, lab) in enumerate(extras):
        if i < len(dead):
            c, r = dead[i]
            obs += marker(code, lab, mx + c * cell + cell / 2, my + r * cell + cell / 2, cell * .8)
    sx, sy = mx + cell / 2, my + H + s_h / 2 + 1.5
    gx, gy = mx + W - cell / 2, my - g_h / 2 - 1.5
    svg = f'''<svg viewBox="0 0 186 {my + H + s_h + 3:.1f}" style="width:186mm;display:block">
      {bg}
      <path d="{walls}" stroke="{wall or C["jungle"]}" stroke-width="{max(2.0, cell * .14):.2f}" stroke-linecap="round" fill="none"/>
      {obs}
      {marker(s_code, s_lab, sx + cell * .2 + s_h * .5, sy, s_h)}
      {marker(g_code, g_lab, gx - cell * .2 - g_h * .5, gy, g_h)}
      <g transform="translate({mx - 1:.2f},{my + H + 2:.2f})"><rect width="18" height="6.5" rx="2" fill="{C["orange"]}"/>
        <text x="9" y="4.9" text-anchor="middle" font-family="Bebas Neue" font-size="5.6" letter-spacing=".5" fill="{INK}">START</text></g>
      <g transform="translate({mx + W - 19:.2f},{my - 8.5:.2f})"><rect width="20" height="6.5" rx="2" fill="{C["gold"]}"/>
        <text x="10" y="4.9" text-anchor="middle" font-family="Bebas Neue" font-size="5.6" letter-spacing=".5" fill="{INK}">FINISH</text></g>
    </svg>'''
    ANSWERS[pg] = dict(cols=cols, rows=rows, open=open_, path=path, entry=((0, rows - 1), "bottom"),
                       exit=((cols - 1, 0), "top"))
    body = f'<div style="margin-top:4mm">{svg}</div>{note}'
    return mission(pg, zone, num, title, age, "FW", intro, do, "FIND", body, fact_text)


def mini_maze(data, width_mm, label):
    cols, rows = data["cols"], data["rows"]
    cell = 10
    W, H = cols * cell, rows * cell
    walls = maze.svg_walls(data["open"], cols, rows, cell, 2, 2, entry=data["entry"], exit_=data["exit"])
    pts = " ".join(f"{2 + c * cell + cell/2},{2 + r * cell + cell/2}" for c, r in data["path"])
    return (f'<div style="text-align:center"><svg viewBox="0 0 {W + 4} {H + 4}" style="width:{width_mm}mm;display:block">'
            f'<path d="{walls}" stroke="{INK}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
            f'<polyline points="{pts}" fill="none" stroke="{C["orange"]}" stroke-width="3.2" stroke-linejoin="round" '
            f'stroke-linecap="round"/></svg><div class="label" style="font-size:9pt;margin-top:.5mm">{label}</div></div>')


def match_page(pg, zone, num, title, age, mtype, intro, do, left, right, fact_text, chip="DRAW", note=""):
    """left/right: lists of html blocks (same length); child draws lines between the dots."""
    def col(items, side):
        return "".join(
            f'<div style="flex:1;min-height:0;display:flex;align-items:stretch;gap:3mm;flex-direction:{"row" if side == "L" else "row-reverse"}">'
            f'<div class="card" style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:2.5mm">{it}</div>'
            f'<div class="dot" style="align-self:center;flex:none"></div></div>' for it in items)
    body = f'''
      <div style="flex:1;min-height:0;display:flex;justify-content:space-between;gap:36mm;margin-top:6mm">
        <div style="flex:1;display:flex;flex-direction:column;gap:4.5mm">{col(left, "L")}</div>
        <div style="flex:1;display:flex;flex-direction:column;gap:4.5mm">{col(right, "R")}</div>
      </div>{note}'''
    return mission(pg, zone, num, title, age, mtype, intro, do, chip, body, fact_text)


def order_page(pg, zone, num, title, age, intro, do, panels, fact_text, note=""):
    """panels: list of (html, caption) already shuffled; child writes 1-4."""
    cards = "".join(
        f'<div class="card" style="position:relative;padding:3mm;display:flex;flex-direction:column;align-items:center;gap:2mm">'
        f'<div style="position:absolute;left:3mm;top:3mm">{numbox("11mm")}</div>'
        f'<div style="flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center">{h}</div>'
        f'<div style="font-weight:800;font-size:11.5pt;text-align:center;line-height:1.2;min-height:9mm">{cap}</div></div>'
        for h, cap in panels)
    body = f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:5mm;margin-top:6mm">{cards}</div>{note}'
    return mission(pg, zone, num, title, age, "EC", intro, do, "ORDER", body, fact_text)


def checkpoint(pg, zone, title, blurb, qs, msg):
    """qs: list of (question, [(html, label), ...]) picture choices."""
    z = art.ZONES[zone]
    col = z["col"]

    def choice(h, lab):
        return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm">'
                f'<div style="width:25mm;height:25mm;border-radius:50%;border:.6mm solid {INK};display:flex;'
                f'align-items:center;justify-content:center;background:#fff;overflow:hidden;padding:2.5mm">{h}</div>'
                f'<div style="font-size:10pt;font-weight:800;text-align:center;max-width:28mm;line-height:1.1">{lab}</div></div>')
    qhtml = "".join(
        f'<div style="display:flex;align-items:center;gap:5mm;padding:2.2mm 0;border-bottom:.4mm dashed {C["leaf"]}">'
        f'<div style="flex:none;width:9mm;height:9mm;border-radius:50%;background:{C["gold"]};font-family:Lilita One;'
        f'font-size:14pt;display:flex;align-items:center;justify-content:center">{i+1}</div>'
        f'<div style="flex:1;font-weight:800;font-size:12.5pt;line-height:1.25">{q}</div>'
        f'<div style="display:flex;gap:4mm">{"".join(choice(h, l) for h, l in opts)}</div></div>'
        for i, (q, opts) in enumerate(qs))
    first = (zone - 1) * 6 + 1
    log = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:1mm"><div style="width:10mm;height:10mm;'
        f'border-radius:50%;border:.6mm solid {C["jungle"]}"></div><div class="label" style="font-size:10pt">M{i:02d}</div></div>'
        for i in range(first, first + 6))
    inner = f'''
    <div style="position:absolute;left:0;right:0;top:0;height:84mm;background:{col};color:#fff">
      <div style="position:absolute;left:12mm;top:12mm;width:112mm">
        <div class="label" style="font-size:14pt;color:{C["gold"]}">ZONE {zone} COMPLETE · CHECKPOINT</div>
        <h1 class="display" style="font-size:40pt;margin:2mm 0 4mm">{title}</h1>
        <p style="font-size:13pt">{blurb}</p>
      </div>
      <div style="position:absolute;right:10mm;top:7mm;text-align:center">{art.badge(zone, "66mm", "colour", f"b{pg}")}</div>
    </div>
    <svg viewBox="0 0 210 12" style="position:absolute;left:0;top:83mm;width:210mm;height:12mm" preserveAspectRatio="none">
      <path d="M0,0 L210,0 L210,4 C190,12 170,2 150,8 C130,13 110,3 90,8 C70,12 45,2 25,8 C15,10 6,8 0,6 Z" fill="{col}"/></svg>
    <div class="body" style="top:97mm">
      <div style="display:flex;align-items:baseline;gap:3mm"><span class="chip">CIRCLE</span>
        <span class="display" style="font-size:20pt;color:{C["jungle"]}">Quick Quest</span>
        <span style="font-size:11.5pt">Circle the right answer.</span></div>
      {qhtml}
      <div style="display:flex;gap:7mm;margin-top:3.5mm;align-items:center">
        <div style="flex:1;background:{C["sand"]};border-radius:4mm;padding:4mm 5mm">
          <div class="label" style="font-size:14pt;color:{C["jungle"]}">MISSION LOG · TICK EACH ONE</div>
          <div style="display:flex;justify-content:space-between;margin:3mm 0 3mm">{log}</div>
          <div style="font-weight:800;font-size:12pt;color:{C["jungle"]}">{msg}</div>
          <div style="font-weight:800;margin-top:2mm">Badge earned on: ______________________</div>
        </div>
        <div style="flex:none;text-align:center">{art.badge(zone, "44mm", "line", f"b{pg}l")}
          <div class="label" style="font-size:12pt;color:{C["jungle"]};margin-top:1mm">COLOUR YOUR BADGE</div></div>
      </div>
    </div>'''
    return page(pg, f"z{zone}", inner, ZONE_TRAIL[zone])


def txt(word, size="13pt", col=None):
    """Big word used as a picture choice."""
    return (f'<span class="display" style="font-size:{size};color:{col or C["jungle"]};text-align:center;'
            f'line-height:1.05">{word}</span>')
