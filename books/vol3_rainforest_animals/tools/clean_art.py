"""Clean Canva line art: pure white paper, pure black ink (smooth edges kept), cropped to the drawing.

usage: python3 clean_art.py raw.png out.png
Prints the share of leftover mid-grey pixels so heavy shading can be spotted.
"""
import sys

from PIL import Image, ImageOps

MIN_W = 2200                   # about 7.3 in at 300 DPI; build later caps the long edge at 2400 px
WHITE_AT, BLACK_AT = 205, 95   # >= WHITE_AT becomes white, <= BLACK_AT becomes black


def clean(src, dst):
    g = ImageOps.grayscale(Image.open(src))
    if g.width < MIN_W:  # small downloads: upscale before thresholding so edges stay smooth in print
        k = -(-MIN_W // g.width)
        g = g.resize((g.width * k, g.height * k), Image.LANCZOS)
    lut = [255 if v >= WHITE_AT else 0 if v <= BLACK_AT else round((v - BLACK_AT) * 255 / (WHITE_AT - BLACK_AT))
           for v in range(256)]
    g = g.point(lut)
    inv = ImageOps.invert(g)
    box = inv.point(lambda v: 255 if v > 40 else 0).getbbox()
    if box:
        m = 30
        box = (max(box[0] - m, 0), max(box[1] - m, 0), min(box[2] + m, g.width), min(box[3] + m, g.height))
        g = g.crop(box)
    g.save(dst, dpi=(300, 300))
    h = g.histogram()
    mid = sum(h[40:216]) / sum(h)
    return g.size, mid


if __name__ == "__main__":
    size, mid = clean(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[2]}: {size[0]}x{size[1]}, mid-grey {mid * 100:.1f}%")
