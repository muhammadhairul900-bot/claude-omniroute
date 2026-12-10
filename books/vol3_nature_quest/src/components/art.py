"""Hand-built vector art for Vol. 3 (all original, no traced references).

Every function returns an SVG fragment (no outer <svg>), drawn in its own
coordinate box documented in the docstring.  `mode` is "line" (black outline,
white fill, colouring-ready) or "colour" (flat palette fills + ink outline).
"""

INK = "#000"
C = dict(jungle="#194A37", gold="#E5A23C", orange="#E87545", teal="#4C9A9A",
         leaf="#8CA65A", sand="#F4EAD5", white="#FFFFFF", ink="#1E2420",
         slate="#3E5F6B", mangrove="#5E7F3A", ocean="#2F6F80")


def _st(w, mode, fill_line="#fff", fill_col=None):
    f = fill_line if mode == "line" else (fill_col or fill_line)
    return f'fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- tapir
TAPIR_BODY = ("M210,135 C260,112 330,102 400,100 C470,98 530,105 555,140 "
              "C578,172 575,225 552,262 C535,288 500,300 460,302 "
              "C400,306 320,306 270,300 C235,295 205,280 196,250 C188,220 190,160 210,135 Z")
TAPIR_HEAD = ("M236,126 C208,110 174,106 150,113 C128,119 110,132 92,146 "
              "C76,158 60,160 50,170 C42,178 45,193 56,193 C64,193 68,187 74,187 "
              "C84,191 93,198 105,200 C119,204 133,206 147,204 "
              "C168,226 190,248 210,262 C228,266 244,240 248,200 Z")
TAPIR_SADDLE = ("M262,80 C276,150 266,250 288,320 L452,320 C462,280 468,245 470,215 "
                "C500,226 540,252 600,262 L600,80 Z")
THIGH = "M470,215 C500,228 516,258 512,296"
LEGS = {
    "far_front": "M240,268 C238,298 238,322 240,343 L268,343 C268,322 270,298 276,276 Z",
    "far_hind":  "M440,282 C442,304 444,326 444,343 L472,343 C472,324 474,304 478,288 Z",
    "near_front": "M204,252 C200,282 202,312 204,345 L240,345 C239,316 242,288 252,262 Z",
    "near_hind": "M486,286 C490,308 494,328 494,345 L530,345 C530,326 534,304 542,278 Z",
}


def _hooves(x0, x1, y, n):
    step = (x1 - x0) / n
    return "".join(f'<path d="M{x0+step*i:.1f},{y} l0,-11" fill="none"/>' for i in range(1, n))


def _tapir_core(mode, w, base, pattern, clip_id, eye_col, detail_col):
    """Shared tapir drawing: silhouette with seamless outline, pattern clipped inside."""
    sil = [TAPIR_BODY, TAPIR_HEAD, LEGS["near_front"], LEGS["near_hind"]]
    o = []
    for k in ("far_front", "far_hind"):
        o.append(f'<path d="{LEGS[k]}" fill="{base}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
    # 1. outline pass (double width) then fill pass hides internal seams
    o.append(f'<g fill="none" stroke="{INK}" stroke-width="{w*2}" stroke-linejoin="round">'
             + "".join(f'<path d="{d}"/>' for d in sil) + '</g>')
    o.append(f'<g fill="{base}" stroke="none">' + "".join(f'<path d="{d}"/>' for d in sil) + '</g>')
    o.append(f'<clipPath id="{clip_id}"><path d="{TAPIR_BODY}"/><path d="{TAPIR_HEAD}"/></clipPath>')
    o.append(f'<g clip-path="url(#{clip_id})">{pattern}</g>')
    o.append(f'<path d="{THIGH}" fill="none" stroke="{detail_col}" stroke-width="{w*0.8}" stroke-linecap="round"/>')
    # back edge of the near front leg, so it reads in front of the chest
    o.append(f'<path d="M252,262 C244,286 240,312 240,343" fill="none" stroke="{detail_col}" '
             f'stroke-width="{w*0.8}" stroke-linecap="round"/>')
    # ear
    o.append(f'<path d="M168,116 C158,92 166,76 182,80 C196,85 196,102 186,118 Z" fill="{base}" '
             f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
    o.append(f'<path d="M173,108 C168,94 173,87 181,89 C188,92 187,102 182,110" fill="none" '
             f'stroke="{detail_col}" stroke-width="{w*0.55}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="128" cy="142" rx="5.5" ry="6.5" fill="{eye_col}"/>')
    o.append(f'<path d="M110,197 C118,201 126,203 134,202" fill="none" stroke="{detail_col}" '
             f'stroke-width="{w*0.6}" stroke-linecap="round"/>')
    o.append(f'<path d="M50,172 C56,170 60,175 57,181" fill="none" stroke="{detail_col}" '
             f'stroke-width="{w*0.6}" stroke-linecap="round"/>')
    o.append(f'<g stroke="{detail_col}" stroke-width="{w*0.6}" stroke-linecap="round">'
             + _hooves(204, 240, 345, 3) + _hooves(494, 530, 345, 3) + '</g>')
    return "".join(o)


def tapir(mode="line", w=5.5, uid="t"):
    """Adult Malayan tapir, side view facing left. Box 0 0 600 360.
    Colour: black front half, head and legs; white saddle over back and rump."""
    if mode == "colour":
        pat = f'<path d="{TAPIR_SADDLE}" fill="#fff" stroke="{INK}" stroke-width="{w*0.8}"/>'
        return _tapir_core(mode, w, C["ink"], pat, uid + "clip", "#fff", "#fff")
    pat = f'<path d="{TAPIR_SADDLE}" fill="none" stroke="{INK}" stroke-width="{w*0.8}"/>'
    return _tapir_core(mode, w, "#fff", pat, uid + "clip", INK, INK)


def tapir_calf(mode="line", w=5.5, uid="c"):
    """Tapir calf: brown with pale stripes and spots. Box 0 0 600 360."""
    base = "#fff" if mode == "line" else "#7A4E2D"
    sfill = "#fff" if mode == "line" else "#F4EAD5"
    stripes = []
    for y, x0, x1 in [(138, 262, 520), (178, 215, 562), (220, 205, 562), (262, 222, 520), (296, 280, 460)]:
        stripes.append(f'M{x0},{y} C{x0+90},{y-13} {x1-90},{y-13} {x1},{y} '
                       f'C{x1-90},{y+11} {x0+90},{y+11} {x0},{y} Z')
    spots = [(305, 158), (385, 156), (465, 158), (335, 200), (425, 199), (505, 201),
             (300, 241), (390, 242), (470, 240)]
    pat = (f'<g fill="{sfill}" stroke="{INK}" stroke-width="{w*0.7}">'
           + "".join(f'<path d="{d}"/>' for d in stripes)
           + "".join(f'<circle cx="{x}" cy="{y}" r="9.5"/>' for x, y in spots)
           + '<path d="M150,130 C175,124 205,127 230,136 C205,142 175,141 150,130 Z"/>'
           + '<circle cx="196" cy="172" r="8"/><circle cx="225" cy="204" r="8"/></g>')
    return _tapir_core(mode, w, base, pat, uid + "clip", INK, INK if mode == "line" else "#F4EAD5")


# ---------------------------------------------------------------- hornbill
def hornbill(mode="colour", w=5, uid="h"):
    """Rhinoceros hornbill (male: red eye) perched, facing left. Box 0 0 300 320.
    Black body, white tail with black band, yellow bill, orange-red upturned casque."""
    L = mode == "line"
    blk = "#fff" if L else C["ink"]
    wht = "#fff"
    bill = "#fff" if L else "#F2C230"
    casq = "#fff" if L else C["orange"]
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
    o = []
    o.append(f'<path d="M20,282 C90,276 190,280 290,272" fill="none" stroke="{INK if L else "#6B4A2B"}" stroke-width="{w*2.2}" stroke-linecap="round"/>')
    # tail: long white feathers with one broad black band
    tail = "M186,236 C194,266 204,294 216,318 L256,304 C246,278 232,252 216,228 Z"
    o.append(f'<clipPath id="{uid}tail"><path d="{tail}"/></clipPath>')
    o.append(f'<path d="{tail}" fill="{wht}" {s}/>')
    o.append(f'<path d="M150,262 L290,232 L290,262 L150,292 Z" fill="{blk}" stroke="{INK}" stroke-width="{w*0.8}" clip-path="url(#{uid}tail)"/>')
    o.append(f'<path d="{tail}" fill="none" {s}/>')
    # body
    o.append(f'<path d="M150,118 C192,108 228,138 234,184 C240,226 222,256 196,268 L166,274 '
             f'C136,258 124,216 128,170 C130,144 138,124 150,118 Z" fill="{blk}" {s}/>')
    o.append(f'<path d="M160,150 C190,160 210,190 212,240" fill="none" stroke="{INK if L else "#fff"}" '
             f'stroke-width="{w*0.7}" stroke-linecap="round" opacity="{1 if L else .55}"/>')
    # legs
    o.append(f'<path d="M160,266 L156,282 M182,268 L184,282" fill="none" {s}/>')
    # head
    o.append(f'<circle cx="142" cy="104" r="32" fill="{blk}" {s}/>')
    # casque (upturned horn)
    o.append(f'<path d="M126,82 C112,66 92,58 70,62 C78,54 72,44 60,38 C92,32 124,50 144,76 Z" fill="{casq}" {s}/>')
    # bill
    o.append(f'<path d="M124,84 C94,86 62,108 34,152 C64,130 96,118 126,114 Z" fill="{bill}" {s}/>')
    o.append(f'<path d="M126,114 C98,120 66,134 36,154 C70,146 100,138 128,130 Z" fill="{bill}" {s}/>')
    # eye: red iris (male)
    o.append(f'<circle cx="150" cy="98" r="8" fill="{"#fff" if L else "#C8372D"}" {s}/>')
    o.append(f'<circle cx="150" cy="98" r="3.2" fill="{INK}"/>')
    return "".join(o)


def hornbill_head(mode="colour", w=5):
    """Just head + casque + bill for badges. Box 0 0 200 160 (approx)."""
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"'
    blk = "#fff" if L else C["ink"]
    return (f'<g transform="translate(-20,-20)">'
            f'<path d="M150,118 C178,124 192,150 188,180 L120,180 C116,150 128,124 150,118 Z" fill="{blk}" {s}/>'
            f'<circle cx="142" cy="104" r="32" fill="{blk}" {s}/>'
            f'<path d="M126,82 C112,66 92,58 70,62 C78,54 72,44 60,38 C92,32 124,50 144,76 Z" fill="{"#fff" if L else C["orange"]}" {s}/>'
            f'<path d="M124,84 C94,86 62,108 34,152 C64,130 96,118 126,114 Z" fill="{"#fff" if L else "#F2C230"}" {s}/>'
            f'<path d="M126,114 C98,120 66,134 36,154 C70,146 100,138 128,130 Z" fill="{"#fff" if L else "#F2C230"}" {s}/>'
            f'<circle cx="150" cy="98" r="8" fill="{"#fff" if L else "#C8372D"}" {s}/>'
            f'<circle cx="150" cy="98" r="3.2" fill="{INK}"/></g>')


# ---------------------------------------------------------------- portraits (box 0 0 200 200)
def tiger_head(mode="colour", w=5):
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
    org = "#fff" if L else "#E5862F"
    o = [f'<path d="M42,58 C36,30 56,18 74,34 Z" fill="{org}" {s}/>',
         f'<path d="M158,58 C164,30 144,18 126,34 Z" fill="{org}" {s}/>',
         f'<path d="M50,46 C48,34 58,30 66,38" fill="none" {s}/>',
         f'<path d="M150,46 C152,34 142,30 134,38" fill="none" {s}/>',
         f'<path d="M100,28 C150,28 182,62 180,108 C178,150 146,178 100,180 C54,178 22,150 20,108 C18,62 50,28 100,28 Z" fill="{org}" {s}/>',
         # white cheeks & muzzle
         f'<path d="M28,120 C40,104 64,108 82,122 L100,128 L118,122 C136,108 160,104 172,120 '
         f'C166,152 138,174 100,176 C62,174 34,152 28,120 Z" fill="#fff" {s}/>']
    stripes = ("M100,32 L96,52 L104,52 Z M78,36 C80,48 86,56 92,60 M122,36 C120,48 114,56 108,60 "
               "M24,92 C36,92 46,96 52,104 M24,108 C34,108 42,112 46,118 "
               "M176,92 C164,92 154,96 148,104 M176,108 C166,108 158,112 154,118 "
               "M60,150 C66,146 72,146 78,150 M140,150 C134,146 128,146 122,150")
    o.append(f'<path d="{stripes}" fill="{INK}" stroke="{INK}" stroke-width="{w*1.1}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="72" cy="88" rx="8" ry="9" fill="{"#fff" if L else "#E8D24A"}" {s}/>'
             f'<ellipse cx="128" cy="88" rx="8" ry="9" fill="{"#fff" if L else "#E8D24A"}" {s}/>'
             f'<circle cx="72" cy="89" r="3.5" fill="{INK}"/><circle cx="128" cy="89" r="3.5" fill="{INK}"/>')
    o.append(f'<path d="M88,116 L112,116 L100,130 Z" fill="{"#fff" if L else "#C7735B"}" {s}/>'
             f'<path d="M100,130 L100,140 M100,140 C92,148 82,146 78,140 M100,140 C108,148 118,146 122,140" fill="none" {s}/>')
    return "".join(o)


def orangutan_head(mode="colour", w=5):
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
    hair = "#fff" if L else "#C2582A"
    face = "#fff" if L else "#8C6A55"
    o = [f'<path d="M100,20 C130,16 160,30 172,60 C188,70 190,100 178,116 C182,150 156,182 100,184 '
         f'C44,182 18,150 22,116 C10,100 12,70 28,60 C40,30 70,16 100,20 Z" fill="{hair}" {s}/>',
         # hair tufts
         f'<path d="M70,26 C76,40 86,44 96,42 M130,26 C124,40 114,44 104,42" fill="none" {s}/>',
         # face disc
         f'<path d="M100,50 C138,50 156,80 154,112 C152,148 128,170 100,170 C72,170 48,148 46,112 '
         f'C44,80 62,50 100,50 Z" fill="{face}" {s}/>',
         f'<path d="M66,78 C80,70 92,74 96,84 M134,78 C120,70 108,74 104,84" fill="none" {s}/>',
         f'<circle cx="80" cy="92" r="5" fill="{INK}"/><circle cx="120" cy="92" r="5" fill="{INK}"/>',
         f'<ellipse cx="100" cy="126" rx="26" ry="30" fill="{"#fff" if L else "#B08A70"}" {s}/>',
         f'<circle cx="93" cy="112" r="3" fill="{INK}"/><circle cx="107" cy="112" r="3" fill="{INK}"/>',
         f'<path d="M84,136 C94,144 106,144 116,136" fill="none" {s}/>']
    return "".join(o)


def sunbear_head(mode="colour", w=5):
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
    blk = "#fff" if L else C["ink"]
    muz = "#fff" if L else "#D9A55B"
    return "".join([
        f'<circle cx="44" cy="54" r="20" fill="{blk}" {s}/>', f'<circle cx="156" cy="54" r="20" fill="{blk}" {s}/>',
        f'<path d="M100,36 C150,36 178,70 178,112 C178,154 146,180 100,180 C54,180 22,154 22,112 C22,70 50,36 100,36 Z" fill="{blk}" {s}/>',
        f'<path d="M100,92 C132,92 148,112 146,136 C144,160 124,174 100,174 C76,174 56,160 54,136 C52,112 68,92 100,92 Z" fill="{muz}" {s}/>',
        f'<circle cx="70" cy="84" r="5" fill="{"#fff" if not L else INK}"/><circle cx="130" cy="84" r="5" fill="{"#fff" if not L else INK}"/>',
        f'<path d="M86,116 C86,106 114,106 114,116 C114,126 104,130 100,130 C96,130 86,126 86,116 Z" fill="{INK}"/>',
        f'<path d="M100,130 L100,144 M100,144 C92,152 82,150 78,144 M100,144 C108,152 118,150 122,144" fill="none" {s}/>'])


def rafflesia(mode="colour", w=5):
    """Rafflesia flower from above: 5 lobes with pale warts, central disc. NO leaves. Box 0 0 200 200."""
    import math
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"'
    red = "#fff" if L else "#B8402E"
    wart = "#fff" if L else "#F1D7C4"
    o = []
    for i in range(5):
        a = math.radians(-90 + i * 72)
        cx, cy = 100 + 52 * math.cos(a), 100 + 52 * math.sin(a)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="46" ry="40" transform="rotate({i*72} {cx:.1f} {cy:.1f})" fill="{red}" {s}/>')
    for i in range(5):
        a = math.radians(-90 + i * 72)
        for r, dx in ((64, 0), (52, -14), (52, 14), (78, -10), (78, 10)):
            b = a + math.radians(dx * 0.9)
            x, y = 100 + r * math.cos(b), 100 + r * math.sin(b)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{wart}" stroke="{INK}" stroke-width="{w*0.5}"/>')
    o.append(f'<circle cx="100" cy="100" r="38" fill="{"#fff" if L else "#8E2E22"}" {s}/>')
    o.append(f'<circle cx="100" cy="100" r="22" fill="{"#fff" if L else "#3A1712"}" {s}/>')
    for i in range(10):
        a = math.radians(i * 36)
        o.append(f'<circle cx="{100+30*math.cos(a):.1f}" cy="{100+30*math.sin(a):.1f}" r="3" fill="{wart}" stroke="{INK}" stroke-width="{w*0.4}"/>')
    return "".join(o)


# ---------------------------------------------------------------- UI graphics
def compass(size=60, col=None, needle=None, rot=0):
    """Compass rose, box 0 0 100 100. rot = needle rotation in degrees."""
    col = col or C["jungle"]
    needle = needle or C["gold"]
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}">'
            f'<circle cx="50" cy="50" r="46" fill="none" stroke="{col}" stroke-width="4"/>'
            f'<circle cx="50" cy="50" r="38" fill="none" stroke="{col}" stroke-width="1.5" stroke-dasharray="2 4"/>'
            f'<g transform="rotate({rot} 50 50)"><path d="M50,10 L58,50 L50,46 L42,50 Z" fill="{needle}"/>'
            f'<path d="M50,90 L58,50 L50,54 L42,50 Z" fill="{col}"/></g>'
            f'<circle cx="50" cy="50" r="4" fill="#fff" stroke="{col}" stroke-width="2"/>'
            f'<text x="50" y="8.5" text-anchor="middle" font-family="Bebas Neue" font-size="11" fill="{col}">N</text></svg>')


def leaf(x, y, L=90, a=0, fill=None, w=4, vein=True):
    """Simple tropical lance leaf with midrib at (x,y), length L, angle a."""
    fill = fill or C["leaf"]
    h = L * 0.32
    d = f"M0,0 C{L*0.3},{-h} {L*0.75},{-h*0.8} {L},0 C{L*0.75},{h*0.8} {L*0.3},{h} 0,0 Z"
    v = f'<path d="M4,0 L{L*0.92},0" stroke="{INK}" stroke-width="{w*0.6}" fill="none" stroke-linecap="round"/>' if vein else ""
    return (f'<g transform="translate({x},{y}) rotate({a})"><path d="{d}" fill="{fill}" stroke="{INK}" '
            f'stroke-width="{w}" stroke-linejoin="round"/>{v}</g>')


ZONES = {
    1: dict(name="Rainforest", col=C["jungle"], acc=C["leaf"], badge="RAINFOREST RANGER"),
    2: dict(name="Mountain", col=C["slate"], acc=C["gold"], badge="MOUNTAIN SCOUT"),
    3: dict(name="River", col=C["teal"], acc=C["gold"], badge="RIVER GUARDIAN"),
    4: dict(name="Mangrove", col=C["mangrove"], acc=C["sand"], badge="MANGROVE PROTECTOR"),
    5: dict(name="Ocean", col=C["ocean"], acc=C["orange"], badge="OCEAN DEFENDER"),
}


def badge(zone=1, size=200, mode="colour", uid="b"):
    """Circular achievement emblem. box 0 0 240 240. mode='line' gives a colour-in outline badge."""
    import math
    z = ZONES[zone]
    L = mode == "line"
    ring = "#fff" if L else z["col"]
    inner = "#fff" if L else C["sand"]
    txt = INK if L else "#fff"
    o = [f'<svg viewBox="0 0 240 240" width="{size}" height="{size}">',
         f'<defs><path id="{uid}arc" d="M30,120 A90,90 0 0 1 210,120"/></defs>']
    # scalloped outer edge
    pts = []
    for i in range(48):
        a = math.radians(i * 7.5)
        r = 116 if i % 2 == 0 else 110
        pts.append(f"{120 + r*math.cos(a):.1f},{120 + r*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="{"#fff" if L else C["gold"]}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<circle cx="120" cy="120" r="102" fill="{ring}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<circle cx="120" cy="120" r="70" fill="{inner}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<text font-family="Bebas Neue" font-size="{25 if len(z["badge"]) < 16 else 21}" letter-spacing="{2.5 if len(z["badge"]) < 16 else 1.6}" fill="{txt}">'
             f'<textPath href="#{uid}arc" startOffset="50%" text-anchor="middle">{z["badge"]}</textPath></text>')
    # stars
    for x in (38, 202):
        o.append(f'<path transform="translate({x},150) scale(0.55)" d="M0,-20 L6,-6 L21,-6 L9,3 L13,18 L0,9 L-13,18 L-9,3 L-21,-6 L-6,-6 Z" fill="{"#fff" if L else C["gold"]}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<text x="120" y="214" text-anchor="middle" font-family="Bebas Neue" font-size="17" letter-spacing="2" fill="{txt}">ZONE {zone} · VOL. 3</text>')
    # emblem (zone 1: hornbill head). Other zones added in production.
    o.append(emblem(zone, mode, uid))
    o.append('</svg>')
    return "".join(o)


# ---------------------------------------------------------------- tracks (box 0 0 40 40)
def track(kind, col=None):
    col = col or INK
    if kind == "tiger":   # 4 toes, three-lobed pad, NO claw marks
        return (f'<g fill="{col}"><path d="M8,30 C8,22 14,19 20,19 C26,19 32,22 32,30 C32,35 28,37 26,35 '
                f'C24,33 22,34 20,36 C18,34 16,33 14,35 C12,37 8,35 8,30 Z"/>'
                f'<ellipse cx="7" cy="15" rx="3.6" ry="4.6" transform="rotate(-20 7 15)"/>'
                f'<ellipse cx="15" cy="8" rx="3.8" ry="5"/><ellipse cx="25" cy="8" rx="3.8" ry="5"/>'
                f'<ellipse cx="33" cy="15" rx="3.6" ry="4.6" transform="rotate(20 33 15)"/></g>')
    if kind == "tapir":   # front foot: usually 3 toe marks
        return (f'<g fill="{col}"><path d="M14,22 C10,22 8,28 10,34 C12,38 16,36 17,32 C18,28 17,22 14,22 Z"/>'
                f'<path d="M20,18 C16,18 15,26 16,32 C17,36 23,36 24,32 C25,26 24,18 20,18 Z"/>'
                f'<path d="M26,22 C23,22 22,28 23,32 C24,36 28,38 30,34 C32,28 30,22 26,22 Z"/>'
                f'<path d="M12,14 C16,8 24,8 28,14" fill="none" stroke="{col}" stroke-width="0" /></g>')
    if kind == "bear":    # wide pad, 5 toes, claw marks
        claws = "".join(f'<path d="M{x},{y} l{dx},-4" stroke="{col}" stroke-width="1.6" stroke-linecap="round"/>'
                        for x, y, dx in ((5, 10, -1), (12, 6, -.5), (20, 5, 0), (28, 6, .5), (35, 10, 1)))
        return (f'<g fill="{col}"><path d="M6,24 C6,19 12,17 20,17 C28,17 34,19 34,24 C34,32 28,37 20,37 '
                f'C12,37 6,32 6,24 Z"/>'
                + "".join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="3.4"/>' for x, y in ((5, 14), (12, 10), (20, 9), (28, 10), (35, 14)))
                + claws + '</g>')
    if kind == "bird":    # 3 forward toes + 1 back
        return (f'<path d="M20,26 L8,6 M20,26 L20,4 M20,26 L32,6 M20,26 L20,37" fill="none" stroke="{col}" '
                f'stroke-width="3.2" stroke-linecap="round"/>')
    raise ValueError(kind)


def fig(x, y, r=4.2):
    """Wild fig (hornbill food), centred at x,y, in mm units."""
    return (f'<g transform="translate({x},{y})"><path d="M0,{-r*1.15} C{r*.9},{-r*.7} {r*1.05},{r*.5} 0,{r} '
            f'C{-r*1.05},{r*.5} {-r*.9},{-r*.7} 0,{-r*1.15} Z" fill="#C2553A" stroke="{INK}" stroke-width=".55"/>'
            f'<path d="M0,{-r*1.15} l0,{-r*.45}" stroke="{INK}" stroke-width=".55"/>'
            f'<circle cx="{-r*.3}" cy="{-r*.2}" r="{r*.16}" fill="#F4EAD5"/></g>')


def nest_tree(mode="colour"):
    """Tree trunk with a sealed hornbill nest hole; mother's bill tip in the slit. Box 0 0 120 220."""
    L = mode == "line"
    s = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
    bark = "#fff" if L else "#8A6240"
    o = [f'<path d="M28,220 C34,170 34,90 30,0 L92,0 C88,90 88,170 96,220 Z" fill="{bark}" {s}/>',
         f'<path d="M44,30 C46,60 44,90 46,120 M76,150 C78,180 76,200 80,218 M74,20 C76,40 74,60 76,70" fill="none" {s}/>',
         f'<ellipse cx="61" cy="92" rx="20" ry="30" fill="{"#fff" if L else "#6B4A2B"}" {s}/>',
         f'<ellipse cx="61" cy="92" rx="14" ry="23" fill="{"#fff" if L else "#A9845C"}" {s}/>',
         f'<path d="M61,74 L61,110" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
         f'<path d="M57,88 L65,88 L61,98 Z" fill="{"#fff" if L else "#F2C230"}" {s}/>',
         f'<path d="M30,0 C10,10 0,30 4,46 M92,0 C112,8 122,26 118,44" fill="none" {s}/>']
    return "".join(o)


def panorama(w=210, h=58):
    """Five-zone horizon strip in mm units (viewBox 0 0 210 58)."""
    o = [f'<rect width="210" height="58" fill="#fff"/>']
    # zone 5 ocean (right)
    o.append(f'<path d="M168,30 C176,27 184,33 192,30 C200,27 206,32 210,30 L210,58 L168,58 Z" fill="{C["ocean"]}"/>')
    for x in (176, 192, 203):
        o.append(f'<path d="M{x},56 L{x},48 M{x},51 L{x-3},46 M{x},50 L{x+3},45 M{x-3},46 L{x-4},43 M{x+3},45 L{x+4},42" '
                 f'stroke="{C["orange"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    # zone 4 mangrove
    o.append(f'<path d="M126,40 L170,40 L170,58 L126,58 Z" fill="{C["sand"]}"/>')
    for x in (134, 152):
        o.append(f'<ellipse cx="{x}" cy="22" rx="11" ry="8" fill="{C["mangrove"]}"/>'
                 f'<path d="M{x},28 L{x},36 M{x},34 C{x-4},36 {x-7},39 {x-8},44 M{x},34 C{x+4},36 {x+7},39 {x+8},44 '
                 f'M{x},33 C{x-1},37 {x-2},40 {x-2},44 M{x},33 C{x+1},37 {x+2},40 {x+2},44" '
                 f'stroke="{C["ink"]}" stroke-width="1.3" fill="none" stroke-linecap="round"/>')
    # zone 3 river
    o.append(f'<path d="M84,40 L128,40 L128,58 L84,58 Z" fill="{C["leaf"]}"/>')
    o.append(f'<path d="M84,46 C96,42 110,52 128,46 L128,54 C110,60 96,50 84,54 Z" fill="{C["teal"]}"/>')
    # zone 2 mountain
    o.append(f'<path d="M42,40 L56,12 L64,22 L72,6 L86,40 Z" fill="{C["slate"]}"/>'
             f'<path d="M68,14 L72,6 L76,14 L73,12 L71,15 Z" fill="#fff"/>'
             f'<path d="M48,30 C54,26 60,30 66,27" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".7"/>')
    o.append(f'<path d="M42,40 L86,40 L86,58 L42,58 Z" fill="{C["leaf"]}"/>')
    # zone 1 rainforest
    o.append(f'<path d="M0,40 L44,40 L44,58 L0,58 Z" fill="{C["jungle"]}"/>')
    for x, y, r in ((7, 22, 9), (20, 14, 11), (34, 24, 9)):
        o.append(f'<path d="M{x},{40} L{x},{y+r-2}" stroke="#6B4A2B" stroke-width="2.2"/>'
                 f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["jungle"]}"/>'
                 f'<circle cx="{x-r*.35}" cy="{y-r*.3}" r="{r*.45}" fill="{C["leaf"]}" opacity=".55"/>')
    o.append(f'<path d="M0,40 L210,40" stroke="{C["ink"]}" stroke-width=".6" opacity=".25"/>')
    # zone numbers
    for i, x in enumerate((22, 64, 106, 148, 189)):
        o.append(f'<circle cx="{x}" cy="50" r="4.6" fill="{C["gold"]}" stroke="{C["ink"]}" stroke-width=".6"/>'
                 f'<text x="{x}" y="52.3" text-anchor="middle" font-family="Lilita One" font-size="6.2" fill="{C["ink"]}">{i+1}</text>')
    return "".join(o)


def emblem(zone, mode="colour", uid="e"):
    """Central badge emblem, drawn inside the 70-radius disc centred at 120,120."""
    L = mode == "line"
    f = lambda c: "#fff" if L else c
    s = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    import pathlib as _pl
    _codes = {2: "E02_mountain_badge", 3: "E03_river_badge", 4: "E04_mangrove_badge", 5: "E05_ocean_badge"}
    _png = _pl.Path(__file__).resolve().parents[2] / "art/icons" / (_codes.get(zone, "-") + ("_line" if L else "") + ".png")
    if zone in _codes and _png.exists():   # user's round Canva badge art, clipped to the disc
        return (f'<clipPath id="{uid}disc"><circle cx="120" cy="120" r="68.5"/></clipPath>'
                f'<rect x="50" y="50" width="140" height="140" fill="#fff" clip-path="url(#{uid}disc)"/>'
                f'<image href="{_png.as_uri()}" x="45" y="45" width="150" height="150" clip-path="url(#{uid}disc)"/>'
                f'<circle cx="120" cy="120" r="70" fill="none" stroke="{INK}" stroke-width="3"/>')
    if zone == 1:   # hornbill head from the user's Canva icon (tools/make_badge_emblem.py)
        import pathlib
        png = pathlib.Path(__file__).resolve().parents[2] / "art/icons" / (
            "E01_hornbill_badge_line.png" if L else "E01_hornbill_badge.png")
        return (f'<clipPath id="{uid}disc"><circle cx="120" cy="120" r="68.5"/></clipPath>'
                f'<image href="{png.as_uri()}" x="52" y="58" width="138" height="138" clip-path="url(#{uid}disc)"/>'
                f'<circle cx="120" cy="120" r="70" fill="none" stroke="{INK}" stroke-width="3"/>')
    if zone == 2:   # mountain peak + pitcher plant
        return (f'<path d="M64,160 L104,92 L120,112 L138,80 L178,160 Z" fill="{f(C["slate"])}" {s}/>'
                f'<path d="M126,98 L138,80 L150,98 L143,94 L138,100 L132,94 Z" fill="#fff" {s}/>'
                f'<path d="M98,168 C84,166 80,140 88,122 C90,116 106,116 108,122 C114,140 112,166 98,168 Z" fill="{f(C["leaf"])}" {s}/>'
                f'<ellipse cx="98" cy="121" rx="11" ry="4" fill="{f("#7A2E25")}" {s}/>'
                f'<path d="M90,116 C92,104 108,104 112,112" fill="{f(C["leaf"])}" {s}/>'
                f'<path d="M98,168 C100,176 110,178 120,176" fill="none" {s}/>')
    if zone == 3:   # river waves + terrapin head
        return (f'<path d="M56,150 C72,140 88,160 104,150 C120,140 136,160 152,150 C168,140 178,150 184,148" fill="none" stroke="{INK if L else C["teal"]}" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M64,170 C80,160 96,180 112,170 C128,160 144,180 160,170 C170,164 176,168 180,168" fill="none" stroke="{INK if L else C["teal"]}" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M84,136 C86,104 112,88 140,92 C164,96 176,116 172,136 Z" fill="{f("#6E7B4A")}" {s}/>'
                f'<path d="M96,136 C100,114 116,104 136,106 M120,104 L126,136 M150,110 L146,136" fill="none" {s}/>'
                f'<path d="M84,128 C70,122 62,106 70,96 C78,88 92,96 96,110" fill="{f("#8C9A6A")}" {s}/>'
                f'<circle cx="76" cy="102" r="3" fill="{INK}"/>')
    if zone == 4:   # mangrove stilt roots + fiddler crab
        roots = "M120,118 L120,128 M120,124 C108,128 98,138 94,156 M120,124 C132,128 142,138 146,156 M120,124 C114,134 110,146 110,156 M120,124 C126,134 130,146 130,156"
        return (f'<ellipse cx="120" cy="96" rx="40" ry="26" fill="{f(C["mangrove"])}" {s}/>'
                f'<path d="{roots}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
                f'<path d="M78,160 L162,160" stroke="{INK if L else "#8A6240"}" stroke-width="5" stroke-linecap="round"/>'
                f'<ellipse cx="160" cy="148" rx="13" ry="8" fill="{f(C["orange"])}" {s}/>'
                f'<path d="M150,140 C140,130 132,132 132,140 C140,140 144,142 148,146 Z" fill="{f(C["gold"])}" {s}/>'
                f'<path d="M170,142 C174,138 176,138 176,142" fill="none" {s}/>')
    if zone == 5:   # sea turtle from above
        return (f'<path d="M86,104 C72,92 66,80 76,78 C88,78 98,92 100,100 Z M154,104 C168,92 174,80 164,78 C152,78 142,92 140,100 Z" fill="{f("#7FA36B")}" {s}/>'
                f'<path d="M92,146 C80,154 76,166 84,168 C94,168 100,158 102,150 Z M148,146 C160,154 164,166 156,168 C146,168 140,158 138,150 Z" fill="{f("#7FA36B")}" {s}/>'
                f'<ellipse cx="120" cy="80" rx="13" ry="15" fill="{f("#7FA36B")}" {s}/>'
                f'<ellipse cx="120" cy="124" rx="34" ry="42" fill="{f("#5E7F3A")}" {s}/>'
                f'<path d="M120,94 L120,154 M98,108 L142,108 M96,138 L144,138 M108,108 L104,138 M132,108 L136,138" fill="none" {s}/>')
    return ""
