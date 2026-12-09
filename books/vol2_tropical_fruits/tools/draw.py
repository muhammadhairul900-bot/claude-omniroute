"""Hand-built vector line art for Vol. 2 (pure black outlines on white, one stroke weight).

Each fruit function returns SVG body markup on a 1000 x 1000 canvas. Shapes are filled white so
front shapes hide what is behind them; the only ink is the black stroke.
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "art" / "svg"
SW = 6          # main outline weight (canvas units; about 1.1 pt when placed on the page)
SW_IN = 4       # inner detail lines (veins, segment lines)


def P(x, y):
    return f"{x:.1f},{y:.1f}"


def path(d, sw=SW, fill="#fff", extra="", part=""):
    cls = f' class="{part}"' if part else ""
    return f'<path{cls} d="{d}" fill="{fill}" stroke="#000" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def line(pts, sw=SW_IN):
    return path("M" + " L".join(P(*p) for p in pts), sw, "none")


def svg(body, fills=None):
    """fills: {part: hex} gives the coloured reference version; None gives B&W line art."""
    style = ""
    if fills:
        style = "<style>" + "".join(f".{k}{{fill:{v}}}" for k, v in fills.items()) + "</style>"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{style}{body}</svg>'


def rot(px, py, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return cx + (px - cx) * c - (py - cy) * s, cy + (px - cx) * s + (py - cy) * c


# --- shared parts -----------------------------------------------------------
def leaf(x, y, length, width, angle_deg, veins=5, sw=SW):
    """Pointed leaf from base (x,y) along angle, with midrib and side veins."""
    a = math.radians(angle_deg)
    tip = (x + length * math.cos(a), y + length * math.sin(a))
    nx, ny = -math.sin(a), math.cos(a)
    m1 = (x + 0.35 * length * math.cos(a), y + 0.35 * length * math.sin(a))
    m2 = (x + 0.75 * length * math.cos(a), y + 0.75 * length * math.sin(a))
    c1 = (m1[0] + nx * width, m1[1] + ny * width)
    c2 = (m2[0] + nx * width * 0.7, m2[1] + ny * width * 0.7)
    c3 = (m2[0] - nx * width * 0.7, m2[1] - ny * width * 0.7)
    c4 = (m1[0] - nx * width, m1[1] - ny * width)
    out = path(f"M{P(x, y)} C{P(*c1)} {P(*c2)} {P(*tip)} C{P(*c3)} {P(*c4)} {P(x, y)} Z", sw, part="leaf")
    out += line([(x, y), tip])
    for i in range(1, veins + 1):
        t = i / (veins + 1)
        bx, by = x + t * length * math.cos(a), y + t * length * math.sin(a)
        local = width * 0.75 * math.sin(math.pi * min(t + 0.06, 0.94)) ** 0.9
        half = local * 0.62
        fwd = 0.10 * length
        for sgn in (1, -1):
            ex = bx + fwd * math.cos(a) + sgn * nx * half
            ey = by + fwd * math.sin(a) + sgn * ny * half
            out += path(f"M{P(bx, by)} Q{P(bx + sgn * nx * half * .55 + fwd * .2 * math.cos(a), by + sgn * ny * half * .55 + fwd * .2 * math.sin(a))} {P(ex, ey)}", SW_IN - 1, "none")
    return out


def spiky_ellipse(cx, cy, rx, ry, n, h, angle=0):
    """Closed outline of an ellipse with n triangular spikes of height h."""
    pts = []
    for i in range(2 * n):
        t = math.pi * 2 * i / (2 * n)
        r = 1 + (h / ((rx + ry) / 2) if i % 2 == 0 else 0)
        px, py = cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)
        pts.append(rot(px, py, cx, cy, angle))
    return "M" + " L".join(P(*p) for p in pts) + " Z"


# --- fruits -----------------------------------------------------------------
def durian():
    b = ""
    # branch with leaves, fruit hanging from it
    b += leaf(600, 175, 300, 66, -18, veins=6)
    b += leaf(250, 185, 280, 60, 200, veins=6)
    b += leaf(520, 160, 240, 52, -70, veins=5)
    b += path("M150 205 C300 160 520 150 860 175 L862 205 C520 182 300 190 152 236 Z", part="wood")
    # stalk
    b += path("M412 300 C408 262 414 228 424 196 L466 199 C458 230 455 262 462 300 Z", part="wood")
    b += line([(413, 250), (459, 254)])
    # whole fruit: spiky silhouette
    cx, cy, rx, ry = 400, 560, 230, 265
    b += path(spiky_ellipse(cx, cy, rx, ry, 30, 30), part="skin")
    # inner spines: pyramids on a staggered grid, smaller near the edge
    rows = 8
    for r in range(rows):
        yy = cy - ry * 0.86 + r * (ry * 1.72) / (rows - 1)
        span = rx * math.sqrt(max(0.0, 1 - ((yy - cy) / ry) ** 2)) * 0.9
        cols = max(1, int(span * 2 / 78))
        for c in range(cols + 1):
            xx = cx - span + (c + (0.5 if r % 2 else 0)) * (span * 2 / max(cols, 1))
            if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 > 0.78:
                continue
            k = 1 - 0.45 * (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
            s = 33 * k
            apex = (xx, yy - s * 0.25)
            base = [(xx - s, yy + s * 0.55), (xx, yy - s * 1.05), (xx + s, yy + s * 0.55), (xx, yy + s * 1.0)]
            b += path("M" + " L".join(P(*p) for p in base) + " Z", SW_IN, part="skin2")
            for q in base:
                b += line([apex, q], SW_IN - 1.5)
    # opened durian (cross-section) bottom right
    ox, oy, orad = 720, 700, 200
    b += path(spiky_ellipse(ox, oy, orad, orad * 0.92, 28, 24, 0.2), part="skin")
    b += path(f"M{ox - orad * .78},{oy} a{orad * .78},{orad * .72} 0 1 0 {orad * 1.56},0 a{orad * .78},{orad * .72} 0 1 0 {-orad * 1.56},0 Z", SW, part="rind")
    # 5 rooms with a pod in each
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        e = (ox + orad * .78 * math.cos(a + math.pi / 5), oy + orad * .72 * math.sin(a + math.pi / 5))
        b += line([(ox, oy), e], SW)
        pa = a
        px, py = ox + orad * .42 * math.cos(pa), oy + orad * .39 * math.sin(pa)
        deg = math.degrees(pa)
        b += f'<ellipse class="flesh" cx="{px:.1f}" cy="{py:.1f}" rx="{orad * .27:.1f}" ry="{orad * .17:.1f}" transform="rotate({deg:.1f} {px:.1f} {py:.1f})" fill="#fff" stroke="#000" stroke-width="{SW}"/>'
    b += f'<circle class="rind" cx="{ox}" cy="{oy}" r="14" fill="#fff" stroke="#000" stroke-width="{SW}"/>'
    return b


FRUIT_ART = {"Durian": durian}

# real-colour fills for the small reference (hex from data/fruits.py palettes)
FILLS = {
    "Durian": {"skin": "#7FA33A", "skin2": "#9BBF4E", "rind": "#F3EBCF", "flesh": "#E0B42F", "leaf": "#4F8A3A", "wood": "#8B5E3C"},
}


def build(names=None):
    OUT.mkdir(parents=True, exist_ok=True)
    done = []
    for name, fn in FRUIT_ART.items():
        if names and name not in names:
            continue
        p = OUT / f"{name.lower().replace(' ', '_')}.svg"
        body = fn()
        p.write_text(svg(body), encoding="utf-8")
        p.with_name(p.stem + "_colour.svg").write_text(svg(body, FILLS.get(name)), encoding="utf-8")
        done.append(p)
    return done


if __name__ == "__main__":
    print(build())
