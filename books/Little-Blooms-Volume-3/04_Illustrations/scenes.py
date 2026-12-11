"""Cinematic vector environments (Art_Direction.md): three depth planes, one light, framed foliage.

Every function returns SVG *content* for a given viewBox (w x h). Seeded, so the art is identical on every build.
"""
import math
import random

INK = "#1E2420"
PAL = {
    1: dict(sky1="#FBF3DC", sky2="#E7F0D8", far="#BFD6B4", far2="#9DBF96", mid="#5F8F5A", mid2="#3F6E45",
            near="#194A37", near2="#2B6447", light="#FFE7A3", ground="#D9C79C", trunk="#6E5A44"),
    2: dict(sky1="#F2F6F7", sky2="#D6E4E8", far="#C3D3D8", far2="#A9BEC5", mid="#7E9A6A", mid2="#5F7D4E",
            near="#3E5A35", near2="#4F6E40", light="#FFFFFF", ground="#B9C4B0", trunk="#6F6A5E"),
    "dusk": dict(sky1="#FBE3C8", sky2="#E9D5E6", far="#C9B9CF", far2="#AE9EBB", mid="#6E7E70", mid2="#55665A",
                 near="#2E4A3C", near2="#3B5B49", light="#FFD9A0", ground="#9C8E78", trunk="#5A4A3C"),
}


def rnd(seed):
    return random.Random(seed)


def bumpy_ridge(r, w, y, amp, step, base_h):
    """Canopy silhouette: chain of round bumps along x, closed down to base_h."""
    pts = [f"M0,{base_h}", f"L0,{y}"]
    x = 0
    while x < w:
        s = step * r.uniform(.6, 1.4)
        top = y - amp * r.uniform(.3, 1.0)
        pts.append(f"Q{x + s/2:.1f},{top - amp*.5:.1f} {x + s:.1f},{y + r.uniform(-amp*.2, amp*.2):.1f}")
        x += s
    pts.append(f"L{w},{base_h} Z")
    return " ".join(pts)


def mountain_ridge(r, w, y, amp, n, base_h):
    pts = [f"M0,{base_h}", f"L0,{y}"]
    for i in range(1, n + 1):
        x = w * i / n
        pk = y - amp * r.uniform(.4, 1.0)
        pts.append(f"L{x - w/n*.5:.1f},{pk:.1f} L{x:.1f},{y + r.uniform(-amp*.15, amp*.15):.1f}")
    pts.append(f"L{w},{base_h} Z")
    return " ".join(pts)


def leaf(x, y, L, ang, col, wid=.36, rib=True, stroke=None):
    """Pointed tropical leaf from its stem point (x,y), length L, angle in degrees."""
    w = L * wid
    d = (f"M0,0 C{L*.25:.1f},{-w:.1f} {L*.75:.1f},{-w*.8:.1f} {L:.1f},0 "
         f"C{L*.75:.1f},{w*.8:.1f} {L*.25:.1f},{w:.1f} 0,0 Z")
    s = f' stroke="{stroke}" stroke-width="{L*.02:.2f}"' if stroke else ""
    r = (f'<path d="M{L*.04:.1f},0 L{L*.92:.1f},0" stroke="{INK}" stroke-opacity=".22" stroke-width="{L*.018:.2f}"/>'
         if rib else "")
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="{d}" fill="{col}"{s}/>{r}</g>'


def frond(x, y, L, ang, col, n=11, curl=.25):
    """Palm/fern frond: leaflets along a gently curved spine."""
    out = [f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">',
           f'<path d="M0,0 Q{L*.5:.1f},{-L*curl:.1f} {L:.1f},{-L*curl*.6:.1f}" fill="none" stroke="{col}" stroke-width="{L*.02:.2f}"/>']
    for i in range(1, n):
        t = i / n
        px, py = L * t, -L * curl * (2 * t * (1 - t) * 1.0 + t * t * .6)
        ll = L * .32 * (1 - t * .7)
        for sgn in (-1, 1):
            out.append(leaf(px, py, ll, sgn * 55 - 10 * t, col, .28, rib=False))
    out.append("</g>")
    return "".join(out)


def light_shafts(w, h, col, xs, spread=.12, op=.28):
    out = []
    for x in xs:
        out.append(f'<path d="M{x:.1f},0 L{x + w*spread:.1f},0 L{x + w*spread*2.6:.1f},{h} L{x + w*spread*.8:.1f},{h} Z" '
                   f'fill="{col}" opacity="{op}"/>')
    return "".join(out)


def trunk(x, y0, y1, wd, col, r=None):
    r = r or rnd(int(x))
    b = wd * r.uniform(.9, 1.1)
    return (f'<path d="M{x - b/2:.1f},{y1} C{x - b*.4:.1f},{(y0+y1)/2:.1f} {x - b*.35:.1f},{y0 + 20:.1f} {x - b*.3:.1f},{y0} '
            f'L{x + b*.3:.1f},{y0} C{x + b*.35:.1f},{y0 + 20:.1f} {x + b*.4:.1f},{(y0+y1)/2:.1f} {x + b/2:.1f},{y1} '
            f'C{x + b*.9:.1f},{y1 + 6:.1f} {x - b*.9:.1f},{y1 + 6:.1f} {x - b/2:.1f},{y1} Z" fill="{col}"/>')


def vine(x, y, L, col, r):
    pts, out = [], []
    cy = y
    d = f"M{x},{y}"
    for i in range(1, 9):
        ny = y + L * i / 8
        nx = x + math.sin(i * 1.3) * 10
        d += f" Q{x + math.sin(i) * 14:.1f},{(cy + ny)/2:.1f} {nx:.1f},{ny:.1f}"
        out.append(leaf(nx, ny, 22 + r.uniform(-4, 6), 60 if i % 2 else 120, col, .5, rib=False))
        cy = ny
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"/>' + "".join(out)


def sky(w, h, p, uid):
    return (f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{p["sky1"]}"/><stop offset="1" stop-color="{p["sky2"]}"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#sky{uid})"/>')


def foliage_frame(w, h, p, r, left=True, right=True, top=True, scale=1.0):
    """Dark near-plane leaves framing the view (cinematic foreground)."""
    out = []
    if top:
        for i in range(9):
            x = w * i / 8 + r.uniform(-30, 30)
            out.append(leaf(x, -10, 120 * scale * r.uniform(.7, 1.2), r.uniform(60, 120), p["near"] if i % 2 else p["near2"], .34))
    if left:
        for i in range(6):
            out.append(leaf(-20, h * (.15 + i * .15), 150 * scale * r.uniform(.8, 1.2), r.uniform(-35, 25), p["near"] if i % 2 else p["near2"]))
        out.append(frond(-10, h * .95, 260 * scale, -60, p["near"], 12, .2))
    if right:
        for i in range(6):
            out.append(leaf(w + 20, h * (.1 + i * .16), 150 * scale * r.uniform(.8, 1.2), 180 + r.uniform(-25, 35), p["near"] if i % 2 else p["near2"]))
        out.append(frond(w + 10, h * .9, 240 * scale, -125, p["near2"], 12, -.2))
    return "".join(out)


# ------------------------------------------------------------------ scenes
def rainforest(w=1000, h=780, seed=11, uid="rf", path=True, shafts=True, frame=True, zone=1):
    p = PAL[zone]
    r = rnd(seed)
    o = [sky(w, h, p, uid)]
    o.append(f'<path d="{bumpy_ridge(r, w, h*.38, h*.08, w*.07, h)}" fill="{p["far"]}"/>')
    if shafts:
        o.append(light_shafts(w, h, p["light"], [w * .18, w * .46, w * .7], .06, .35))
    for i in range(7):
        x = w * (.08 + i * .14) + r.uniform(-20, 20)
        o.append(trunk(x, h * .2, h * .72, w * .022, p["far2"], r))
    o.append(f'<path d="{bumpy_ridge(r, w, h*.5, h*.08, w*.09, h)}" fill="{p["far2"]}"/>')
    for i in range(5):
        x = w * (.12 + i * .2) + r.uniform(-30, 30)
        o.append(trunk(x, 0, h * .8, w * .045, p["trunk"], r))
    o.append(f'<path d="{bumpy_ridge(r, w, h*.18, h*.07, w*.08, -10)}" fill="{p["mid2"]}"/>'.replace(f"M0,{-10}", "M0,-10"))
    o.append(f'<path d="{bumpy_ridge(r, w, h*.72, h*.06, w*.1, h)}" fill="{p["mid"]}"/>')
    if path:
        o.append(f'<path d="M{w*.38},{h} C{w*.44},{h*.88} {w*.5},{h*.82} {w*.52},{h*.74} L{w*.56},{h*.74} '
                 f'C{w*.6},{h*.84} {w*.66},{h*.92} {w*.74},{h} Z" fill="{p["ground"]}"/>')
    for i in range(14):
        o.append(leaf(r.uniform(0, w), h * r.uniform(.78, .98), r.uniform(50, 90), r.uniform(-160, -20), p["mid2"], .35))
    for i in range(4):
        o.append(vine(w * (.15 + i * .23) + r.uniform(-20, 20), 0, h * r.uniform(.25, .45), p["mid2"], r))
    if frame:
        o.append(foliage_frame(w, h, p, r))
    return "".join(o)


def mist_mountains(w=1000, h=420, seed=21, uid="mm"):
    p = PAL[2]
    r = rnd(seed)
    o = [sky(w, h, p, uid)]
    o.append(f'<path d="{mountain_ridge(r, w, h*.55, h*.42, 3, h)}" fill="{p["far"]}"/>')
    # Kinabalu-like granite summit (jagged)
    sx = w * .27  # summit shifted to the right third, clear of the title card
    o.append(f'<path d="M{w*.35+sx},{h*.62} L{w*.42+sx},{h*.3} L{w*.45+sx},{h*.36} L{w*.48+sx},{h*.18} L{w*.51+sx},{h*.3} L{w*.54+sx},{h*.2} '
             f'L{w*.57+sx},{h*.34} L{w*.6+sx},{h*.26} L{w*.68+sx},{h*.62} Z" fill="{p["far2"]}"/>'
             f'<path d="M{w*.45+sx},{h*.36} L{w*.48+sx},{h*.18} L{w*.51+sx},{h*.3} L{w*.54+sx},{h*.2} L{w*.555+sx},{h*.27} '
             f'L{w*.53+sx},{h*.25} L{w*.5+sx},{h*.33} L{w*.48+sx},{h*.26} Z" fill="#fff" opacity=".8"/>')
    for i, y in enumerate((h * .5, h * .62)):
        o.append(f'<path d="M0,{y} C{w*.2},{y-14} {w*.35},{y+10} {w*.55},{y-6} C{w*.75},{y-18} {w*.9},{y+8} {w},{y-4} '
                 f'L{w},{y+28} L0,{y+28} Z" fill="#fff" opacity="{.75 - i*.15}"/>')
    o.append(f'<path d="{bumpy_ridge(r, w, h*.72, h*.07, w*.06, h)}" fill="{p["mid"]}"/>')
    o.append(f'<path d="{bumpy_ridge(r, w, h*.86, h*.06, w*.05, h)}" fill="{p["mid2"]}"/>')
    o.append(f'<path d="M0,{h*.7} C{w*.3},{h*.66} {w*.6},{h*.76} {w},{h*.68} L{w},{h*.78} L0,{h*.8} Z" fill="#fff" opacity=".55"/>')
    # mossy branch framing the top-right corner, with soft hanging moss
    x0, y0, x1, y1 = w + 10, h * .1, w * .66, h * .22
    o.append(f'<path d="M{x0},{y0} Q{(x0+x1)/2},{y0 - 26} {x1},{y1}" fill="none" stroke="#5A5040" stroke-width="13" stroke-linecap="round"/>')
    for i in range(16):
        t = i / 15
        mx = x0 + (x1 - x0) * t
        my = y0 + (y1 - y0) * t - 26 * 2 * t * (1 - t)
        o.append(f'<ellipse cx="{mx:.1f}" cy="{my - 6:.1f}" rx="{r.uniform(9, 14):.1f}" ry="{r.uniform(5, 8):.1f}" fill="{p["mid"]}"/>')
        if i % 2 == 0:
            L = r.uniform(26, 60)
            o.append(f'<path d="M{mx-5:.1f},{my:.1f} C{mx-6:.1f},{my+L*.5:.1f} {mx-1:.1f},{my+L*.8:.1f} {mx:.1f},{my+L:.1f} '
                     f'C{mx+2:.1f},{my+L*.7:.1f} {mx+6:.1f},{my+L*.4:.1f} {mx+5:.1f},{my:.1f} Z" fill="{p["mid"]}" opacity=".9"/>')
    return "".join(o)


def dusk_canopy(w=1000, h=560, seed=31, uid="dk", diff=None):
    """Orangutan night-nest scene. diff = set of change keys applied to picture B (see DIFFS)."""
    from_icons = diff  # noqa
    p = PAL["dusk"]
    r = rnd(seed)
    diff = diff or set()
    o = [sky(w, h, p, uid)]
    if "moon" not in diff:
        o.append(f'<circle cx="{w*.82}" cy="{h*.2}" r="{h*.075}" fill="#FFF6DD"/>'
                 f'<circle cx="{w*.82}" cy="{h*.2}" r="{h*.11}" fill="#FFF6DD" opacity=".35"/>')
    stars = [(w * .1, h * .1), (w * .3, h * .07), (w * .55, h * .12), (w * .66, h * .06), (w * .93, h * .36)]
    for i, (x, y) in enumerate(stars):
        if "star" in diff and i == 2:
            continue
        o.append(f'<path d="M{x},{y-7} L{x+2},{y-2} L{x+7},{y} L{x+2},{y+2} L{x},{y+7} L{x-2},{y+2} L{x-7},{y} L{x-2},{y-2} Z" fill="#FFF6DD"/>')
    o.append(f'<path d="{bumpy_ridge(r, w, h*.55, h*.1, w*.08, h)}" fill="{p["far"]}"/>')
    o.append(f'<path d="{bumpy_ridge(r, w, h*.7, h*.08, w*.1, h)}" fill="{p["far2"]}"/>')
    # big tree with fork holding the nest
    tx = w * .42
    o.append(f'<path d="M{tx-34},{h} C{tx-28},{h*.7} {tx-24},{h*.55} {tx-60},{h*.38} L{tx-44},{h*.34} C{tx-10},{h*.48} {tx},{h*.48} '
             f'{tx+14},{h*.36} L{tx+34},{h*.38} C{tx+20},{h*.56} {tx+26},{h*.72} {tx+34},{h} Z" fill="{p["trunk"]}"/>')
    # canopy masses
    for cx, cy, rr in ((tx - 150, h * .28, 120), (tx + 150, h * .24, 130), (tx, h * .12, 140), (w * .9, h * .62, 110), (w * .05, h * .5, 120)):
        o.append(f'<path d="{blob(r, cx, cy, rr)}" fill="{p["mid"]}"/>')
        for _ in range(int(rr / 9)):
            a = r.uniform(0, 2 * math.pi); d = rr * r.uniform(.15, .8)
            o.append(leaf(cx + d * math.cos(a), cy + d * .6 * math.sin(a), r.uniform(18, 28), r.uniform(0, 360), p["mid2"], .42, rib=False))
    for fx, fy in ((w * .2, h * .62), (w * .66, h * .44), (w * .74, h * .7), (w * .1, h * .3), (w * .58, h * .78)):
        o.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="7" fill="#FFE9A8" opacity=".35"/><circle cx="{fx:.1f}" cy="{fy:.1f}" r="2.6" fill="#FFF3C4"/>')
    # nest of bent branches
    nx, ny = tx - 10, h * .39
    o.append(f'<ellipse cx="{nx}" cy="{ny + 12}" rx="96" ry="30" fill="#7A6447"/>')
    for i in range(16):
        a = r.uniform(-.5, .5)
        x0 = nx - 100 + i * 12
        o.append(f'<path d="M{x0:.1f},{ny + 24 + r.uniform(-6, 6):.1f} q{40:.1f},{-26 + r.uniform(-8, 8):.1f} {r.uniform(60, 90):.1f},{r.uniform(-6, 10):.1f}" '
                 f'fill="none" stroke="#5A4630" stroke-width="5" stroke-linecap="round"/>')
    for i in range(10):
        o.append(leaf(nx - 100 + i * 22, ny + r.uniform(-6, 10), 34, r.uniform(-150, -30), p["mid2"], .4, rib=False))
    if "pillow" not in diff:
        o.append(leaf(nx + 70, ny - 4, 46, -60, "#6E9A5E", .45))
    return "".join(o), (nx, ny)


def blob(r, cx, cy, rr, n=9):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rad = rr * r.uniform(.75, 1.05)
        pts.append((cx + rad * math.cos(a), cy + rad * .7 * math.sin(a)))
    d = f"M{(pts[0][0]+pts[-1][0])/2:.1f},{(pts[0][1]+pts[-1][1])/2:.1f}"
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        d += f" Q{x1:.1f},{y1:.1f} {(x1+x2)/2:.1f},{(y1+y2)/2:.1f}"
    return d + " Z"
