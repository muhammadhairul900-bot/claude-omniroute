"""Etsy listing version of the ad: 1440x1080 (4:3, same ratio as the listing photos), 15 s, silent.
Same scenes and timing as make_ad.py, laid out for landscape: picture on the left, words on the right.

    python3 marketing/video_vol2/make_ad_43.py          -> out/Tropical-Fruits-Etsy-15s-4x3.mp4
    python3 marketing/video_vol2/make_ad_43.py stills   -> out/stills_43/*.png
"""
import math, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import make_ad as M
from make_ad import (GREEN, CREAM, ORANGE, MINT, INK, HEAD, HEAD_B, BODY_I, seg, e_out, e_io, e_back, lerp, clamp,
                     page_h, fruit, durian_pair, manggi, crop_view, ZOOMS, center, paste, text, caption, pill_caption,
                     book, background, leaves, turn)

W, H = M.W, M.H = 1440, 1080
M.LEAVES = [
    (-60, 60, -20, 400, GREEN, MINT, 0.0), (-50, 1010, -5, 420, MINT, (190, 225, 205), 2.8),
    (W + 60, 60, 200, 360, (66, 122, 92), (150, 205, 170), 0.7), (W + 50, 1020, 165, 420, GREEN, MINT, 2.1),
]
VX, VY, TX = 470, 560, 1130  # picture centre, text column centre


def scene1(t):
    cv = background(t)
    p = e_io(seg(t, 0, 3.2))
    for name, x, y, h, ph in [("Durian", 190, 880, 230, 0), ("Pineapple", 380, 960, 250, 4),
                              ("Rambutan", 860, 930, 180, 1), ("Mangosteen", 880, 760, 160, 2), ("Langsat", 140, 650, 210, 3)]:
        a = e_out(seg(t, 0.15 * ph, 0.15 * ph + 0.8))
        center(cv, fruit(name, h), x, y + (1 - a) * 60 + 5 * math.sin(t * 2 + ph), a, shadow=12)
    up = e_back(seg(t, 0.05, 1.05), 1.1)
    book(cv, VX, lerp(1100, 520, up), int(lerp(640, 720, p)), alpha=clamp(up * 1.3), tilt=lerp(-6, -2, p), thick=22)
    leaves(cv, t, push=0.2 * p)
    caption(cv, [("Discover the", HEAD_B, 62, GREEN), ("Tropical", HEAD, 84, GREEN), ("Treasures", HEAD, 84, GREEN),
                 ("of Malaysia", HEAD, 74, ORANGE)], t, 0.1, 3.0, y=380, cx=TX)
    return cv


def scene2(t):
    cv = background(t)
    leaves(cv, t, push=0.2 + 0.4 * e_io(seg(t, 3, 4.2)))
    u = t - 3
    zoom = e_io(seg(u, 0, 2.0))
    h = int(lerp(740, 880, zoom))
    if u < 2.0:
        book(cv, VX, VY, h, tilt=lerp(-2, 0, zoom), sheen=seg(u, 0.3, 1.6), thick=22)
    else:
        turn(cv, page_h(1, h).convert("RGBA"), page_h(5, h).convert("RGBA"), VX, VY, e_io(seg(u, 2.0, 2.8)))
    caption(cv, [("30 Amazing", HEAD, 88, ORANGE), ("Tropical Fruits", HEAD, 64, GREEN)], t, 3.2, 6.0, y=470, cx=TX)
    return cv


def scene3(t):
    cv = background(t, 0.6)
    VW, VH = 700, 880
    if t < 8.6:
        for i, a, b, b0, b1 in ZOOMS:
            if a <= t < b:
                x = e_io(seg(t, a + 0.1, b))
                v = crop_view(i, tuple(lerp(p, q, x) for p, q in zip(b0, b1)), VW, VH)
                paste(cv, v.convert("RGBA"), VX - v.width / 2, VY - v.height / 2, shadow=22)
        for lab, a, b in [("Big pictures to colour", 6.0, 6.7), ("Fun facts", 6.7, 7.4),
                          ("Real Colours", 7.4, 8.0), ("Trace the name", 8.0, 8.6)]:
            if a <= t < b:
                pill_caption(cv, lab, t, a + 0.05, b, 760, size=42, fill=ORANGE, col=INK, cx=TX)
    else:
        h = 880
        a, b, c = page_h(5, h), page_h(43, h), page_h(39, h)
        if t < 9.3:
            turn(cv, a.convert("RGBA"), b.convert("RGBA"), VX, VY, e_io(seg(t, 8.6, 9.0)))
            pill_caption(cv, "Fruit Passport", t, 8.75, 9.3, 760, size=42, fill=ORANGE, col=INK, cx=TX)
        else:
            turn(cv, b.convert("RGBA"), c.convert("RGBA"), VX, VY, e_io(seg(t, 9.3, 9.7)))
            pill_caption(cv, "Puzzles & word search", t, 9.45, 10.0, 760, size=42, fill=ORANGE, col=INK, cx=TX)
    caption(cv, [("Colour •", HEAD, 84, GREEN), ("Learn •", HEAD, 84, GREEN), ("Explore", HEAD, 84, ORANGE)],
            t, 6.0, 10.0, y=330, cx=TX)
    return cv


def scene4(t):
    cv = background(t)
    u = t - 10
    col, bw = durian_pair(560)
    card = Image.new("RGBA", (col.width + 70, col.height + 70), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 44, fill=(255, 255, 255, 255))
    pop = e_back(seg(u, 0, 0.45))
    center(cv, card, VX, VY, clamp(pop * 1.5), shadow=28, scale=lerp(0.8, 1.0, pop))
    if pop >= 0.99:
        x0, y0 = VX - col.width / 2, VY - col.height / 2
        paste(cv, bw.convert("RGBA"), x0, y0)
        r = e_io(seg(u, 0.5, 2.2))
        m = Image.new("L", col.size, 0)
        edge = r * (col.width + col.height)
        ImageDraw.Draw(m).polygon([(0, 0), (edge, 0), (edge - col.height, col.height), (0, col.height)], fill=255)
        c = col.convert("RGBA"); c.putalpha(m.filter(ImageFilter.GaussianBlur(12)))
        paste(cv, c, x0, y0)
    for name, x, y, h, ph in [("Rambutan", 120, 960, 170, 0), ("Starfruit", 790, 200, 150, 2)]:
        a = e_out(seg(u, 0.2 + 0.15 * ph, 0.9 + 0.15 * ph))
        center(cv, fruit(name, h), x, y + 6 * math.sin(t * 2.2 + ph), a, shadow=10)
    mp = e_back(seg(u, 0.6, 1.2))
    if mp > 0:
        center(cv, manggi(380), TX + 60 + (1 - mp) * 300, 800, clamp(mp * 1.4), shadow=14, angle=4 * math.sin(t * 4))
        b = e_out(seg(u, 1.0, 1.4)) * (1 - seg(t, 12.7, 13))
        if b > 0:
            text(cv, "Hi! I'm Manggi!", HEAD, 46, GREEN, TX, 575, b)
    leaves(cv, t, push=0.3)
    caption(cv, [("Learning", HEAD, 88, GREEN), ("Made Fun!", HEAD, 88, ORANGE)], t, 10.15, 13.0, y=260, cx=TX)
    return cv


def scene5(t):
    cv = background(t)
    u = t - 13
    a = e_out(seg(u, 0, 0.6))
    book(cv, VX, VY, int(lerp(700, 780, a)), tilt=-2, sheen=seg(u, 0.3, 1.6), thick=22)
    leaves(cv, t, push=0.1)
    caption(cv, [("Little Books.", HEAD, 70, GREEN), ("Big Discoveries.", HEAD, 70, ORANGE)], t, 13.1, 15.4, y=380, cx=TX)
    caption(cv, [("Little Blooms by Legacy", HEAD, 50, GREEN), ("Explore. Colour. Discover.", BODY_I, 40, ORANGE)],
            t, 13.5, 15.4, y=680, cx=TX)
    return cv


M.SCENES = [(0, 3, scene1), (3, 6, scene2), (6, 10, scene3), (10, 13, scene4), (13, 15, scene5)]


def render(i):
    return np.asarray(M.frame(i / M.FPS)).tobytes()


def main():
    M.OUT.mkdir(exist_ok=True)
    if sys.argv[1:] == ["stills"]:
        d = M.OUT / "stills_43"; d.mkdir(exist_ok=True)
        for t in [1.8, 4.6, 5.95, 7.0, 7.9, 9.8, 12.4, 14.6]:
            M.frame(t).save(d / f"t{t:05.2f}.png")
        return
    out = M.OUT / "Tropical-Fruits-Etsy-15s-4x3.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(M.FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for buf in pool.imap(render, range(int(M.DUR * M.FPS)), chunksize=4):
            ff.stdin.write(buf)
    ff.stdin.close(); ff.wait()
    print(out)


if __name__ == "__main__":
    main()
