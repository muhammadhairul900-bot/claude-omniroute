"""Redraw Water Lily (f08), Ten O'Clock Flower (f22) and Canna Lily (f24) in the same style as draw_new_flowers_v3.py.
Writes crops/f08.png, crops/f24.png, insets/s_i08.png, s_i24.png, assets/colour_new_08.png, _24.png."""
import math, os, random
import numpy as np
from PIL import Image

T = os.path.dirname(os.path.abspath(__file__))
_v3 = open(os.path.join(T, "draw_new_flowers_v3.py")).read()
exec(_v3.split("# ------------------------------------------------------------ Rafflesia v3")[0])


def pointed_petal(cx, cy, tx, ty, width, tip=0.75):
    return lens(cx, cy, tx, ty, width, tip=tip)


def ruffled_petal(cx, cy, length, width, ang, wave=0.05, freq=9):
    P = []
    for i in range(120):
        th = 2 * math.pi * i / 120
        rr = 1 + (wave * math.sin(freq * th) if math.cos(th) > -0.2 else 0)
        x = length * 0.55 + length * 0.47 * rr * math.cos(th)
        y = width * 0.5 * rr * math.sin(th)
        if x < length * 0.3:
            y *= 0.35 + 0.65 * x / (length * 0.3)
        P.append((x, y))
    return rot(P, cx, cy, ang)


def dragonfly(A, x, y, s):
    WING, BODY = (225, 245, 255), (40, 150, 170)
    for (dx, dy, a) in [(-1, -1, -0.25), (1, -1, 0.25), (-1, 1, 0.3), (1, 1, -0.3)]:
        A.poly(ell(x + dx * 70 * s, y + dy * 16 * s, 72 * s, 20 * s, a), WING, 8)
    A.poly(ell(x, y + 70 * s, 11 * s, 95 * s), BODY, 9)
    A.circle(x, y - 20 * s, 24 * s, BODY, 9)
    for k in (-1, 1):
        A.circle(x + k * 13 * s, y - 30 * s, 11 * s, (255, 255, 255), 6)
        A.circle(x + k * 13 * s, y - 29 * s, 4 * s, (0, 0, 0), 3)
    for k in range(4):
        A.line([(x - 10 * s, y + (30 + 28 * k) * s), (x + 10 * s, y + (30 + 28 * k) * s)], 5)


# ------------------------------------------------------------ Water Lily
def water_lily():
    A = Art(2200, 2000)
    PINK, PINK2, YEL, YEL2, PAD, PAD2 = (246, 150, 190), (238, 118, 170), (255, 210, 60), (250, 175, 40), (70, 160, 85), (95, 180, 100)

    def pad(cx, cy, rx, notch_ang, fill):
        ry = rx * 0.42
        pts = [(cx, cy)]
        for i in range(161):
            a = notch_ang + 0.16 + (2 * math.pi - 0.32) * i / 160
            pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
        A.poly(pts, fill)
        for k in range(1, 9):
            a = notch_ang + 0.16 + (2 * math.pi - 0.32) * k / 9
            A.line([(cx + rx * 0.12 * math.cos(a), cy + ry * 0.12 * math.sin(a)),
                    (cx + rx * 0.82 * math.cos(a), cy + ry * 0.82 * math.sin(a))], 5)

    # ripples (behind)
    for (cx, cy, rx) in [(1100, 1560, 1000), (1100, 1560, 860), (380, 1250, 300), (1820, 1300, 280)]:
        arc = [(cx + rx * math.cos(t), cy + rx * 0.3 * math.sin(t)) for t in [(0.15 + 2.84 * j / 80) for j in range(81)]]
        A.line(arc, 6)
    # floating pads
    pad(380, 1180, 330, 0.9, PAD2)
    pad(1840, 1220, 300, 2.3, PAD2)
    pad(1500, 1720, 380, -2.6, PAD)
    pad(1050, 1380, 640, 1.25, PAD)       # big pad under the flower
    # bud on a small pad
    A.poly(lens(390, 1150, 470, 860, 150, tip=1.2), PINK2, LW)
    A.line(bez((400, 1110), (440, 1000), (455, 900), 12), 6)
    # flower
    cx, cy, R = 1050, 1250, 560
    outer = [(-math.pi / 2 + k * 2 * math.pi / 11 + 0.15) for k in range(11)]
    back = [a for a in outer if math.sin(a) < 0]
    front = [a for a in outer if math.sin(a) >= 0]
    for a in back:
        A.poly(pointed_petal(cx, cy, cx + R * math.cos(a), cy + R * 0.42 * math.sin(a) - 30, 210), PINK)
        A.line([(cx + R * 0.25 * math.cos(a), cy + R * 0.1 * math.sin(a)), (cx + R * 0.8 * math.cos(a), cy + R * 0.34 * math.sin(a) - 24)], 5)
    # upright inner petals (cup)
    for k, a in enumerate([-1.15, -1.45, -1.75, -2.05, -1.0, -2.2]):
        L_ = R * (0.78 if k < 4 else 0.62)
        A.poly(pointed_petal(cx, cy - 40, cx + L_ * math.cos(a), cy - 40 + L_ * math.sin(a), 190), PINK)
        A.line([(cx + 0.25 * L_ * math.cos(a), cy - 40 + 0.25 * L_ * math.sin(a)), (cx + 0.8 * L_ * math.cos(a), cy - 40 + 0.8 * L_ * math.sin(a))], 5)
    # golden stamens
    A.poly(ell(cx, cy - 70, 150, 60), YEL2)
    rnd = random.Random(4)
    for k in range(22):
        a = math.pi + k * math.pi / 21
        x0, y0 = cx + 130 * math.cos(a) * 0.9, cy - 70 + 50 * math.sin(a) * 0.4
        x1, y1 = cx + 150 * math.cos(a), cy - 120 + 70 * math.sin(a) - rnd.uniform(20, 50)
        A.line([(x0, y0), (x1, y1)], 6)
        A.circle(x1, y1, 13, YEL, 5)
    A.poly(ell(cx, cy - 55, 95, 34), YEL, 8)
    for a in front:
        A.poly(pointed_petal(cx, cy, cx + R * math.cos(a), cy + R * 0.42 * math.sin(a) + 20, 230), PINK)
        A.line([(cx + R * 0.25 * math.cos(a), cy + R * 0.1 * math.sin(a)), (cx + R * 0.8 * math.cos(a), cy + R * 0.34 * math.sin(a) + 16)], 5)
    dragonfly(A, 1760, 640, 1.4)
    A.line(bez((1610, 820), (1470, 770), (1530, 680), 16), 5)
    return A


# ------------------------------------------------------------ Canna Lily
def canna():
    A = Art(2000, 2750)
    RED, RED2, ORA, YEL, LEAF, LEAF2, STEMC, POD, SEED = (232, 52, 45), (205, 40, 40), (248, 120, 40), (255, 205, 60), (60, 150, 80), (85, 172, 95), (70, 135, 70), (120, 170, 80), (40, 40, 45)
    # ground + grass
    A.line(bez((180, 2670), (1000, 2630), (1820, 2670), 40), 8)
    for gx in (300, 470, 1530, 1700):
        for k in (-1, 0, 1):
            A.line(bez((gx, 2665), (gx + k * 30, 2590), (gx + k * 60, 2530), 10), 7)
    # stems
    stem(A, bez((1000, 2660), (980, 1700), (1000, 900)), 26, STEMC)
    stem(A, bez((1005, 1450), (1300, 1250), (1440, 1050)), 14, STEMC)
    # big arching banana-like leaves, alternate, drooping tips
    for (p0, pc, p1, w, c, b) in [((990, 2560), (380, 2200), (170, 2380), 480, LEAF, 1.1),
                                  ((1010, 2380), (1620, 2020), (1840, 2200), 480, LEAF, 1.1),
                                  ((990, 2120), (420, 1720), (240, 1830), 430, LEAF2, 1.1),
                                  ((1010, 1880), (1580, 1500), (1760, 1600), 420, LEAF2, 1.1),
                                  ((995, 1640), (560, 1250), (420, 1280), 340, LEAF, 1.1)]:
        curved_leaf(A, p0, pc, p1, w, c, veins=9, bulge=b)
    # seed capsule with black seeds (prayer-bead seeds!)
    px, py = 1450, 1030
    A.circle(px, py, 90, POD)
    for k in range(11):
        a = k * 2 * math.pi / 11
        A.poly(rot([(-12, 0), (0, -40), (12, 0)], px + 87 * math.cos(a), py + 87 * math.sin(a), a + math.pi / 2), POD, 6)
    A.poly(ell(px, py, 58, 42), (240, 240, 230), 8)
    for (dx, dy) in [(-23, -8), (19, -12), (0, 17)]:
        A.circle(px + dx, py + dy, 18, SEED, 6)
        A.circle(px + dx - 5, py + dy - 6, 4, (255, 255, 255), 2)

    def bloom(fx, fy, sc, tilt):
        for (L_, W_, a, c) in [(560, 330, -2.55, RED), (600, 350, -0.6, RED), (640, 330, -1.6, ORA),
                               (520, 300, -2.05, RED2), (540, 300, -1.12, ORA)]:
            L_, W_ = L_ * sc, W_ * sc
            A.poly(ruffled_petal(fx, fy, L_, W_, a + tilt, wave=0.06, freq=10), c)
            A.line(rot([(L_ * 0.25, 0), (L_ * 0.78, 0)], fx, fy, a + tilt), 5)
            for sgn in (1, -1):
                A.line(rot([(L_ * 0.35, 0), (L_ * 0.7, sgn * W_ * 0.2)], fx, fy, a + tilt), 4)
        # curled lip petal, red with yellow speckles
        A.poly(ruffled_petal(fx, fy, 430 * sc, 260 * sc, 1.25 + tilt, wave=0.07, freq=8), RED)
        for (dx, dy) in [(10, 160), (60, 220), (-20, 250), (90, 300), (30, 330), (-40, 190)]:
            A.circle(fx + dx * sc, fy + dy * sc, 13 * sc, YEL, 5)
        A.poly(ell(fx, fy, 75 * sc, 50 * sc), YEL, 10)

    bloom(1010, 820, 0.62, 0.35)      # second, smaller flower behind
    bloom(950, 760, 1.0, -0.05)       # main flower
    for (bx, by, a) in [(880, 280, -1.95), (1040, 250, -1.25)]:
        A.poly(lens(bx, by + 120, bx + 180 * math.cos(a), by + 120 + 180 * math.sin(a), 74, tip=1.2), RED, 12)
    return A


# ------------------------------------------------------------ Ten O'Clock Flower
def ten_oclock():
    A = Art(2100, 2000)
    PINK, PINK2, ORA, YEL, LEAF, STEMC, SOIL = (240, 90, 160), (225, 70, 140), (250, 140, 60), (255, 215, 60), (95, 175, 90), (190, 90, 90), (150, 105, 70)
    SUN, SUN2 = (255, 210, 60), (255, 235, 150)

    def paddle(x0, y0, ang, L, W, fill):
        P = []
        for i in range(80):
            th = 2 * math.pi * i / 80
            x = L * 0.6 + L * 0.42 * math.cos(th)
            y = W * 0.5 * math.sin(th)
            if x < L * 0.4:
                y *= 0.3 + 0.7 * (x / (L * 0.4)) ** 1.3
            P.append((x, y))
        A.poly(rot(P, x0, y0, ang), fill, 12)
        A.line(rot([(L * 0.2, 0), (L * 0.75, 0)], x0, y0, ang), 5)
        A.line(rot([(L * 0.55, -W * 0.25), (L * 0.75, -W * 0.3)], x0, y0, ang), 4)

    def flower(cx, cy, R, rot0, fill):
        for k in range(5):
            a = rot0 + k * 2 * math.pi / 5
            P = []
            for i in range(120):
                th = 2 * math.pi * i / 120
                rr = 1 - 0.10 * math.exp(-(math.atan2(math.sin(th), math.cos(th))) ** 2 / 0.015)  # notch at tip
                x = R * 0.55 + R * 0.47 * rr * math.cos(th)
                y = R * 0.46 * math.sin(th)
                if x < R * 0.22:
                    y *= 0.45 + 0.55 * x / (R * 0.22)
                P.append((x, y))
            A.poly(rot(P, cx, cy, a), fill)
            for off in (-0.14, 0, 0.14):
                A.line(rot([(R * 0.3, off * R * 0.4), (R * 0.68, off * R)], cx, cy, a), 5)
        A.circle(cx, cy, R * 0.26, YEL, 10)
        for k in range(14):
            a = k * 2 * math.pi / 14
            A.circle(cx + R * 0.19 * math.cos(a), cy + R * 0.19 * math.sin(a), R * 0.045, (255, 240, 150), 5)
        st = []
        for k in range(10):
            r = R * (0.10 if k % 2 == 0 else 0.04)
            a = -math.pi / 2 + k * math.pi / 5
            st.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        A.poly(st, (255, 160, 60), 6)

    # smiling sun with a clock face at 10 o'clock
    sx, sy, SR = 1780, 330, 190
    for k in range(12):
        a = k * 2 * math.pi / 12
        A.poly(rot([(SR + 20, -26), (SR + 95, 0), (SR + 20, 26)], sx, sy, a), SUN)
    A.circle(sx, sy, SR, SUN)
    A.circle(sx, sy, SR * 0.78, SUN2, 8)
    for k in range(12):
        a = -math.pi / 2 + k * 2 * math.pi / 12
        A.line([(sx + SR * 0.66 * math.cos(a), sy + SR * 0.66 * math.sin(a)), (sx + SR * 0.74 * math.cos(a), sy + SR * 0.74 * math.sin(a))], 6)
    a10 = -math.pi / 2 - 2 * 2 * math.pi / 12          # hour hand at 10
    A.line([(sx, sy), (sx + SR * 0.38 * math.cos(a10), sy + SR * 0.38 * math.sin(a10))], 12)
    A.line([(sx, sy), (sx, sy - SR * 0.58)], 9)          # minute hand at 12
    A.line([(sx, sy), (sx + 0.5, sy)], 26)
    for k in (-1, 1):
        A.line([(sx + k * 62, sy + 40), (sx + k * 62 + 0.5, sy + 40)], 30)
    A.line(bez((sx - 45, sy + 92), (sx, sy + 125), (sx + 45, sy + 92), 14), 8)
    for k in (-1, 1):
        A.circle(sx + k * 100, sy + 95, 18, (255, 160, 150), 4)

    # soil mound
    mound = bez((150, 1900), (1050, 1640), (1950, 1900)) + [(1950, 1960), (150, 1960)]
    A.poly(mound, SOIL)
    for (x, y) in [(500, 1890), (760, 1840), (1300, 1850), (1580, 1890), (1050, 1810)]:
        A.circle(x, y, 14, (175, 130, 95), 5)

    # fleshy sprawling stems
    base = (1050, 1780)
    stems = [bez(base, (700, 1640), (380, 1500)), bez(base, (1400, 1620), (1720, 1480)),
             bez(base, (900, 1400), (700, 1080)), bez(base, (1200, 1380), (1380, 1050)),
             bez(base, (1060, 1400), (1050, 900)), bez(base, (650, 1720), (300, 1760)),
             bez(base, (1450, 1730), (1820, 1760))]
    for p in stems:
        stem(A, p, 15, STEMC)
    # paddle leaves along the stems
    rnd = random.Random(5)
    for p in stems:
        for t in (0.25, 0.45, 0.65, 0.85):
            i = int(t * (len(p) - 1))
            x, y = p[i]
            x2, y2 = p[min(i + 1, len(p) - 1)]
            sa = math.atan2(y2 - y, x2 - x)
            for s in (1, -1):
                if rnd.random() < 0.8:
                    paddle(x, y, sa + s * rnd.uniform(0.7, 1.1), rnd.uniform(130, 175), rnd.uniform(70, 90), LEAF)
    # closed bud (it closes in the afternoon) and a twisted bud
    def bud(x, y, ang):
        A.poly(lens(x, y, x + 150 * math.cos(ang), y + 150 * math.sin(ang), 80, tip=1.3), PINK2, 12)
        for t in (0.35, 0.65):
            bx, by = x + 150 * t * math.cos(ang), y + 150 * t * math.sin(ang)
            A.line(bez((bx - 32 * math.sin(ang), by + 32 * math.cos(ang)),
                       (bx + 26 * math.cos(ang), by + 26 * math.sin(ang)),
                       (bx + 32 * math.sin(ang), by - 32 * math.cos(ang)), 10), 6)
    bud(300, 1760, -2.6)
    bud(1820, 1760, -0.5)
    # open flowers at the stem tips
    flower(700, 1000, 250, 0.3, PINK)
    flower(1390, 960, 250, -0.2, ORA)
    flower(1050, 780, 290, 0.0, PINK)
    flower(380, 1430, 190, 0.6, PINK)
    flower(1730, 1410, 190, -0.4, PINK)
    return A


def trim(im):
    a = np.array(im.convert("L"))
    ys, xs = np.where(a < 240)
    return im.crop((xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5))


for num, maker in ((8, water_lily), (22, ten_oclock), (24, canna)):
    art = maker()
    line = trim(art.render(False)).convert("L")
    a = np.array(line)
    a[a > 200] = 255
    Image.fromarray(a).save(os.path.join(T, "crops", f"f{num:02d}.png"))
    col = trim(art.render(True))
    s = 260 / col.height
    col.resize((round(col.width * s), 260), Image.LANCZOS).save(os.path.join(T, "insets", f"s_i{num:02d}.png"))
    col.save(os.path.join(T, "assets", f"colour_new_{num:02d}.png"))
    print("drew", num, line.size)
