"""Rafflesia (f28) and Periwinkle (f30) – v3: smoother, more organic kids' line art.
Reuses the drawing helpers from draw_new_flowers.py.
Writes crops/f28.png, crops/f30.png, insets/s_i28.png, s_i30.png, assets/colour_new_NN.png."""
import math, os, random
import numpy as np
from PIL import Image

T = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(T, "draw_new_flowers.py")).read().split("# ------------------------------------------------------------ Rafflesia v2")[0]
exec(_src)


def qpt(p0, p1, p2, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])


def qtan(p0, p1, p2, t):
    return (2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]),
            2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1]))


def curved_leaf(A, p0, pc, p1, width, fill, veins=5, lw=LW, bulge=1.0):
    """Leaf whose midrib follows a quadratic curve; curved side veins."""
    n = 70
    left, right, mid = [], [], []
    for k in range(n + 1):
        t = k / n
        x, y = qpt(p0, pc, p1, t)
        tx, ty = qtan(p0, pc, p1, t)
        L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        w = math.sin(math.pi * t ** 0.85) ** 0.9 * width / 2
        left.append((x + nx * w * bulge, y + ny * w * bulge))
        right.append((x - nx * w, y - ny * w))
        mid.append((x, y))
    A.poly(left + right[::-1], fill, lw)
    A.line(mid[2:int(n * 0.93)], 7)
    for k in range(veins):
        t = 0.18 + k * 0.62 / max(1, veins - 1)
        i, j = int(t * n), min(int((t + 0.14) * n), n - 3)
        for side in (left, right):
            ex = (mid[j][0] * 0.25 + side[j][0] * 0.75, mid[j][1] * 0.25 + side[j][1] * 0.75)
            cpt = ((mid[i][0] + ex[0]) / 2 + (mid[j][0] - mid[i][0]) * 0.3, (mid[i][1] + ex[1]) / 2 + (mid[j][1] - mid[i][1]) * 0.3)
            A.line(bez(mid[i], cpt, ex, 14), 5)


def cute_fly(A, x, y, s):
    WING, BODY = (225, 242, 255), (70, 80, 105)
    A.poly(ell(x - 24 * s, y - 40 * s, 26 * s, 42 * s, -0.55), WING, 9)
    A.poly(ell(x + 24 * s, y - 40 * s, 26 * s, 42 * s, 0.55), WING, 9)
    A.poly(ell(x, y, 30 * s, 40 * s), BODY, 10)
    for k in (-1, 1):
        A.circle(x + k * 15 * s, y - 28 * s, 15 * s, (255, 255, 255), 8)
        A.circle(x + k * 13 * s, y - 26 * s, 6 * s, (0, 0, 0), 4)
    A.line(bez((x - 11 * s, y - 2 * s), (x, y + 9 * s), (x + 11 * s, y - 2 * s), 12), 6)
    for k in (-1, 1):
        A.line([(x + k * 26 * s, y + 10 * s), (x + k * 44 * s, y + 26 * s)], 6)


# ------------------------------------------------------------ Rafflesia v3
def rafflesia():
    rnd = random.Random(21)
    A = Art(2300, 2250)
    cx, cy = 1150, 1150
    RED, SPOT, DISC, RING, WIN, HOLE, PROC = (186, 56, 42), (248, 226, 210), (150, 42, 32), (170, 58, 44), (244, 206, 190), (84, 24, 18), (232, 168, 138)
    LEAF1, LEAF2 = (58, 140, 74), (88, 170, 92)
    # big tropical leaves behind (clean, few)
    for (p0, pc, p1, w, c) in [((580, 1700), (260, 1930), (200, 2120), 400, LEAF1),
                               ((1720, 1700), (2040, 1930), (2100, 2120), 400, LEAF1),
                               ((700, 700), (380, 470), (230, 330), 360, LEAF2),
                               ((1600, 700), (1920, 470), (2070, 330), 360, LEAF2)]:
        curved_leaf(A, p0, pc, p1, w, c, veins=5)
    # petals: smooth organic lobes, each drawn with its warts
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        pcx, pcy = cx + 570 * math.cos(a), cy + 570 * math.sin(a)
        pts = []
        for i in range(220):
            th = 2 * math.pi * i / 220
            r = 1 + 0.025 * math.sin(5 * th + k) + (0.03 * math.sin(3 * th) if math.cos(th) > 0 else 0)
            x = 440 * r * math.cos(th)
            y = 400 * r * math.sin(th) * (1 - 0.12 * max(0, -math.cos(th)))
            pts.append((x, y))
        A.poly(rot(pts, pcx, pcy, a), RED)
        # thick-petal rim (outer arc only)
        rim = [(395 * math.cos(th), 355 * math.sin(th)) for th in [(-1.15 + 2.3 * j / 60) for j in range(61)]]
        A.line(rot(rim, pcx, pcy, a), 7)
        placed = []
        tries = 0
        while len(placed) < 20 and tries < 2000:
            tries += 1
            u, v = rnd.uniform(-0.45, 0.75), rnd.uniform(-0.65, 0.65)
            if (u / 0.8) ** 2 + (v / 0.72) ** 2 > 0.78:
                continue
            x, y = rot([(440 * u, 400 * v)], pcx, pcy, a)[0]
            dcen = math.hypot(x - cx, y - cy)
            if dcen < 470:
                continue
            r = 20 + 30 * min(1, (dcen - 470) / 480) + rnd.uniform(-4, 4)
            if any(math.hypot(x - px, y - py) < r + pr + 16 for px, py, pr in placed):
                continue
            placed.append((x, y, r))
            A.poly(ell(x, y, r * 1.1, r * 0.9, rnd.uniform(0, 3), n=48), SPOT, 9)
            if r > 28:
                A.poly(ell(x + r * 0.12, y + r * 0.1, r * 0.45, r * 0.36, rnd.uniform(0, 3), n=32), None, 5)
    # central disc
    A.circle(cx, cy, 410, DISC)
    A.circle(cx, cy, 350, RING, 10)
    for k in range(18):
        a = k * 2 * math.pi / 18
        A.poly(ell(cx + 298 * math.cos(a), cy + 298 * math.sin(a), 28, 17, a, n=36), WIN, 7)
    A.circle(cx, cy, 240, HOLE)
    A.circle(cx, cy, 170, PROC, 10)
    for ring, n_, r in ((118, 12, 19), (62, 6, 17)):
        for k in range(n_):
            a = k * 2 * math.pi / n_ + ring
            px, py = cx + ring * math.cos(a), cy + ring * math.sin(a)
            A.poly(rot([(-r, r * 0.8), (0, -r * 1.4), (r, r * 0.8)], px, py, a + math.pi / 2), (250, 205, 180), 6)
    A.circle(cx, cy, 22, (250, 205, 180), 6)
    # one cute fly with motion swirl
    cute_fly(A, 1980, 170, 1.45)
    A.line(bez((1880, 330), (1760, 260), (1820, 170), 16), 5)
    A.line(bez((1820, 170), (1870, 110), (1910, 150), 10), 5)
    return A


# ------------------------------------------------------------ Periwinkle v3
def periwinkle():
    A = Art(1800, 2350)
    PINK, PINK2, EYE, STAR, LEAF, STEMC = (245, 128, 182), (232, 96, 160), (205, 30, 95), (255, 228, 100), (64, 160, 84), (78, 140, 70)
    POT, RIM, SOIL, DECO = (214, 118, 76), (232, 145, 98), (112, 72, 46), (255, 222, 140)
    A.poly(ell(900, 1690, 360, 55), SOIL)
    stems = [bez((900, 1700), (860, 1250), (905, 760)), bez((892, 1380), (620, 1200), (520, 800)),
             bez((898, 1280), (1170, 1080), (1270, 740)), bez((610, 1110), (430, 1010), (380, 860)),
             bez((1180, 1020), (1420, 960), (1450, 850))]
    for p in stems[::-1]:
        stem(A, p, 17, STEMC)
    # curved glossy leaves in pairs
    for (p0, pc, p1, w) in [((895, 1600), (700, 1500), (480, 1560), 230), ((905, 1590), (1100, 1480), (1320, 1540), 230),
                            ((885, 1450), (690, 1330), (500, 1360), 210), ((905, 1430), (1110, 1310), (1290, 1330), 210),
                            ((760, 1260), (600, 1170), (430, 1210), 170), ((1030, 1180), (1190, 1080), (1360, 1110), 170),
                            ((600, 1000), (470, 950), (330, 1010), 140), ((1190, 940), (1330, 880), (1470, 940), 140),
                            ((890, 1060), (790, 960), (680, 960), 140), ((905, 1040), (1010, 940), (1120, 940), 140)]:
        curved_leaf(A, p0, pc, p1, w, LEAF, veins=4)

    def bud(x, y, ang):
        A.poly(lens(x, y, x + 160 * math.cos(ang), y + 160 * math.sin(ang), 76, tip=1.3), PINK2, 12)
        for t in (0.35, 0.65):
            bx, by = x + 160 * t * math.cos(ang), y + 160 * t * math.sin(ang)
            A.line(bez((bx - 30 * math.sin(ang), by + 30 * math.cos(ang)),
                       (bx + 26 * math.cos(ang), by + 26 * math.sin(ang)),
                       (bx + 30 * math.sin(ang), by - 30 * math.cos(ang)), 10), 6)

    bud(380, 870, -1.95)
    bud(1450, 860, -1.2)

    def flower(cx, cy, R, rot0):
        for k in range(5):
            a = rot0 + k * 2 * math.pi / 5
            P = []
            for i in range(100):
                th = 2 * math.pi * i / 100
                rr = 1 + 0.07 * max(0, math.cos(th)) ** 14 - 0.04 * max(0, math.cos(th - 0.5)) ** 30
                x = R * 0.58 + R * 0.45 * rr * math.cos(th)
                y = R * 0.41 * math.sin(th) + 0.16 * R * (x / R) ** 2
                if x < R * 0.25:
                    y *= 0.5 + 0.5 * x / (R * 0.25)
                P.append((x, y))
            A.poly(rot(P, cx, cy, a), PINK)
            for off in (-0.16, -0.05, 0.06, 0.17):
                A.line(rot([(R * 0.3, off * R * 0.6), (R * 0.52, off * R)], cx, cy, a + 0.05), 5)
        A.circle(cx, cy, R * 0.25, EYE, 12)
        A.circle(cx, cy, R * 0.15, (235, 70, 130), 7)
        st = []
        for k in range(10):
            r = R * (0.095 if k % 2 == 0 else 0.042)
            a = -math.pi / 2 + k * math.pi / 5
            st.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        A.poly(st, STAR, 6)

    flower(520, 760, 235, 0.45)
    flower(1270, 700, 245, -0.15)
    flower(905, 620, 290, 0.12)
    # butterfly
    bx, by = 1460, 290
    for s_, (ox, oy, rx, ry, a) in enumerate([(-62, -40, 88, 62, -0.6), (62, -40, 88, 62, 0.6), (-52, 42, 62, 46, 0.5), (52, 42, 62, 46, -0.5)]):
        A.poly(ell(bx + ox, by + oy, rx, ry, a), (95, 165, 240) if s_ < 2 else (255, 175, 70))
        A.circle(bx + ox * 1.15, by + oy * 1.1, 17 if s_ < 2 else 12, (255, 255, 255), 7)
    A.poly(ell(bx, by, 16, 78), (60, 60, 85), 9)
    A.line(bez((bx - 5, by - 72), (bx - 30, by - 122), (bx - 52, by - 132), 12), 6)
    A.line(bez((bx + 5, by - 72), (bx + 30, by - 122), (bx + 52, by - 132), 12), 6)
    for k in range(9):
        t = k / 8
        A.circle(1110 + 255 * t, 470 - 120 * t - 50 * math.sin(math.pi * t), 6, None, 6)
    # rounded pot
    body = bez((560, 1740), (520, 2050), (700, 2290)) + bez((700, 2290), (900, 2320), (1100, 2290))[1:] + bez((1100, 2290), (1280, 2050), (1240, 1740))[1:]
    A.poly(body, POT)
    rim = ell(900, 1700, 400, 70, n=120)
    A.poly([(500, 1690), (1300, 1690), (1300, 1780), (500, 1780)], RIM)
    A.poly(ell(900, 1690, 400, 46, n=120), RIM, 12)
    A.poly(ell(900, 1690, 350, 36, n=120), SOIL, 8)
    for k, x in enumerate((700, 900, 1100)):
        yy = 2010 + (20 if k != 1 else 0)
        for j in range(5):
            aa = -math.pi / 2 + j * 2 * math.pi / 5
            A.circle(x + 34 * math.cos(aa), yy + 34 * math.sin(aa), 22, DECO, 7)
        A.circle(x, yy, 16, (255, 245, 210), 6)
    A.line(bez((620, 2170), (900, 2215), (1180, 2170), 30), 7)
    return A


def trim(im):
    a = np.array(im.convert("L"))
    ys, xs = np.where(a < 240)
    return im.crop((xs.min() - 4, ys.min() - 4, xs.max() + 5, ys.max() + 5))


for num, maker in ((28, rafflesia), (30, periwinkle)):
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
