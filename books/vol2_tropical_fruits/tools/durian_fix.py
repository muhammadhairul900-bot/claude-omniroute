"""Redraw the durian cross-section with 5 pods (Canva kept drawing 4). Geometry measured on durian_raw.png."""
import math
from PIL import Image, ImageDraw

S = 4                                    # supersampling of the cut-face crop
BOX = (560, 460, 1200, 1140)             # crop holding the cut face
CX, CY = 870 - BOX[0], 815 - BOX[1]      # centre of the cut face, crop coords
A, B, TILT = 295, 267, math.radians(80)  # inner-rim semi-axes and tilt of the major axis


def P(u, v):  # unit-circle coords -> supersampled crop coords
    x, y = u * A, v * B
    c, s = math.cos(TILT), math.sin(TILT)
    return ((CX + x * c - y * s) * S, (CY + x * s + y * c) * S)


def pod(a, tip=0.09, c=0.57, r=0.31, n=40):
    """Teardrop pointing at the centre: tangent lines from the tip to a round outer end."""
    phi = math.asin(r / (c - tip))
    span = math.pi / 2 + phi
    pts = [(tip * math.cos(a), tip * math.sin(a))]
    for i in range(n + 1):
        t = a - span + 2 * span * i / n
        pts.append((c * math.cos(a) + r * math.cos(t), c * math.sin(a) + r * math.sin(t)))
    return [P(u, v) for u, v in pts]


im = Image.open("art/canva/durian_raw.png").convert("L")
crop = im.crop(BOX)
big = crop.resize((crop.width * S, crop.height * S), Image.LANCZOS)
d = ImageDraw.Draw(big)
d.polygon([P(0.94 * math.cos(t), 0.94 * math.sin(t)) for t in (2 * math.pi * i / 180 for i in range(180))], fill=255)
for k in range(5):
    a = math.radians(-100 + 72 * k)
    pts = pod(a)
    d.line(pts + pts[:2], fill=0, width=9 * S, joint="curve")
    shine = [P(0.57 * math.cos(a) + 0.19 * math.cos(a + t), 0.57 * math.sin(a) + 0.19 * math.sin(a + t))
             for t in (x / 10 for x in range(-6, 7))]
    d.line(shine, fill=0, width=4 * S, joint="curve")
im.paste(big.resize(crop.size, Image.LANCZOS), BOX[:2])
im.save("art/canva/durian_fixed_raw.png")
