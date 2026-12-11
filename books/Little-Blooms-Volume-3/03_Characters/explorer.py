"""The Junior Nature Explorer: the one fixed guide character (vector, so it never drifts between pages).

explorer(pose) returns SVG content in a 0 0 200 400 box (feet on y=392). Poses: wave, point, map, notebook.
Spec (see Art_Direction.md):
- 3.6 heads tall; warm brown skin; dark bob with side fringe.
- Sand safari hat with a jungle band; orange shirt with sand collar; khaki shorts; brown boots.
- Green backpack with gold straps; gold compass; teal notebook; sand map.
"""
INK = "#1E2420"
SKIN, SKIN_SH = "#C68B5E", "#A9714A"
HAIR = "#2B1B14"
HAT, HAT_SH, BAND = "#E9D3A6", "#D2B57E", "#194A37"
SHIRT, SHIRT_SH, COLLAR = "#E87545", "#C95E33", "#F4EAD5"
SHORTS, SHORTS_SH = "#9C7A4E", "#7F6240"
BOOT, SOCK = "#6B4A2B", "#F7F1E3"
PACK, PACK_SH, STRAP = "#194A37", "#12382A", "#E5A23C"
GOLD, TEAL, MAP = "#E5A23C", "#4C9A9A", "#F4EAD5"
W = 2.6


def _s(fill, w=W):
    return f'fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _arm(x0, y0, x1, y1, x2, y2, hand=True, sleeve_len=.38):
    """Upper arm (sleeve) from the shoulder to the elbow, forearm to the hand."""
    sx, sy = x0 + (x1 - x0) * sleeve_len * 2, y0 + (y1 - y0) * sleeve_len * 2
    out = [f'<path d="M{x0},{y0} L{x1},{y1} L{x2},{y2}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
           f'<path d="M{x0},{y0} L{x1},{y1} L{x2},{y2}" fill="none" stroke="{SKIN}" stroke-width="11.8" stroke-linecap="round" stroke-linejoin="round"/>',
           f'<path d="M{x0},{y0} L{sx:.1f},{sy:.1f}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>',
           f'<path d="M{x0},{y0} L{sx:.1f},{sy:.1f}" fill="none" stroke="{SHIRT}" stroke-width="16.8" stroke-linecap="round"/>']
    if hand:
        out.append(f'<circle cx="{x2}" cy="{y2}" r="8.2" {_s(SKIN)}/>')
    return "".join(out)


def _backpack():
    return (f'<path d="M50,150 C46,190 48,228 56,250 L70,250 L70,146 Z" {_s(PACK)}/>'
            f'<path d="M150,150 C154,190 152,228 144,250 L130,250 L130,146 Z" {_s(PACK)}/>'
            f'<path d="M66,108 C70,96 130,96 134,108" fill="none" stroke="{INK}" stroke-width="{W}"/>')


def _legs():
    return (f'<path d="M78,262 L76,350 L96,350 L98,262 Z" {_s(SKIN)}/>'
            f'<path d="M104,262 L106,350 L126,350 L124,262 Z" {_s(SKIN)}/>'
            f'<path d="M75,340 L97,340 L97,354 L75,354 Z" {_s(SOCK)}/>'
            f'<path d="M105,340 L127,340 L127,354 L105,354 Z" {_s(SOCK)}/>'
            f'<path d="M73,352 L99,352 L100,380 C100,388 96,392 88,392 L62,392 C56,392 54,384 60,378 L72,370 Z" {_s(BOOT)}/>'
            f'<path d="M103,352 L129,352 L132,370 L144,378 C150,384 148,392 142,392 L116,392 C108,392 104,388 104,380 Z" {_s(BOOT)}/>'
            f'<path d="M62,384 L100,384 M104,384 L142,384" stroke="{INK}" stroke-width="{W}"/>')


def _body():
    return (
        # shorts
        f'<path d="M70,236 L132,236 L136,276 L104,278 L101,258 L98,278 L66,276 Z" {_s(SHORTS)}/>'
        f'<path d="M101,246 L101,258" stroke="{INK}" stroke-width="{W}"/>'
        # shirt
        f'<path d="M72,140 C62,144 58,150 60,160 L66,244 L136,244 L142,160 C144,150 140,144 130,140 '
        f'C122,136 80,136 72,140 Z" {_s(SHIRT)}/>'
        f'<path d="M100,148 L100,240" stroke="{INK}" stroke-width="1.6" opacity=".55"/>'
        + "".join(f'<circle cx="100" cy="{y}" r="2.2" fill="{INK}"/>' for y in (172, 196, 220)) +
        # pocket
        f'<path d="M110,170 L130,170 L130,190 L110,190 Z" fill="{SHIRT_SH}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
        # collar
        f'<path d="M80,138 L100,158 L92,138 Z M120,138 L100,158 L108,138 Z" {_s(COLLAR, 2.2)}/>'
        # straps
        f'<path d="M74,141 C72,170 72,200 76,226" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M74,141 C72,170 72,200 76,226" fill="none" stroke="{STRAP}" stroke-width="5.6" stroke-linecap="round"/>'
        f'<path d="M128,141 C130,170 130,200 126,226" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M128,141 C130,170 130,200 126,226" fill="none" stroke="{STRAP}" stroke-width="5.6" stroke-linecap="round"/>'
        # compass on cord
        f'<path d="M86,146 C88,170 96,184 98,190 M114,146 C112,170 104,184 102,190" fill="none" stroke="{INK}" stroke-width="1.5"/>'
        f'<circle cx="100" cy="198" r="10" {_s(GOLD, 2.2)}/><circle cx="100" cy="198" r="6" fill="#FFF8E6" stroke="{INK}" stroke-width="1.2"/>'
        f'<path d="M100,193 L102.5,198 L100,203 L97.5,198 Z" fill="{SHIRT}"/>'
        # belt
        f'<path d="M66,236 L136,236 L136,244 L66,244 Z" fill="#5A4026" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="95" y="235" width="12" height="10" rx="1.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
    )


def _head():
    return (
        # neck
        f'<path d="M90,122 L90,140 L110,140 L110,122 Z" {_s(SKIN_SH, 2.2)}/>'
        # hair back
        f'<path d="M52,92 C50,128 60,142 74,140 L126,140 C140,142 150,128 148,92 Z" {_s(HAIR)}/>'
        # face
        f'<ellipse cx="100" cy="96" rx="40" ry="38" {_s(SKIN)}/>'
        # ears
        f'<ellipse cx="60" cy="100" rx="7" ry="9" {_s(SKIN)}/><ellipse cx="140" cy="100" rx="7" ry="9" {_s(SKIN)}/>'
        # fringe
        f'<path d="M60,88 C62,66 84,58 104,60 C124,60 140,70 141,90 C130,84 118,74 108,70 C104,80 90,86 76,84 '
        f'C70,88 64,90 60,88 Z" {_s(HAIR)}/>'
        # eyes
        f'<ellipse cx="84" cy="100" rx="5.6" ry="7" fill="{INK}"/><ellipse cx="116" cy="100" rx="5.6" ry="7" fill="{INK}"/>'
        f'<circle cx="86" cy="97.5" r="2" fill="#fff"/><circle cx="118" cy="97.5" r="2" fill="#fff"/>'
        f'<path d="M76,88 C80,85 87,85 91,87 M109,87 C113,85 120,85 124,88" fill="none" stroke="{HAIR}" stroke-width="2.6" stroke-linecap="round"/>'
        # cheeks, nose, smile
        f'<ellipse cx="74" cy="113" rx="7" ry="4.5" fill="#E58E73" opacity=".7"/>'
        f'<ellipse cx="126" cy="113" rx="7" ry="4.5" fill="#E58E73" opacity=".7"/>'
        f'<path d="M98,106 C99,109 101,109 102,106" fill="none" stroke="{SKIN_SH}" stroke-width="2.2" stroke-linecap="round"/>'
        f'<path d="M88,116 C94,124 106,124 112,116 C106,119 94,119 88,116 Z" fill="#8E3B2B" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
        # hat
        f'<path d="M34,70 C40,58 160,58 166,70 C168,78 32,78 34,70 Z" {_s(HAT)}/>'
        f'<path d="M62,66 C62,36 78,24 100,24 C122,24 138,36 138,66 Z" {_s(HAT)}/>'
        f'<path d="M62,56 L138,56 L138,66 L62,66 Z" {_s(BAND, 2.2)}/>'
        f'<path d="M86,30 C92,26 108,26 114,30" fill="none" stroke="{HAT_SH}" stroke-width="3" stroke-linecap="round"/>'
        f'<circle cx="124" cy="61" r="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.2"/>'
    )


def _map_prop(x, y, w=74, h=50, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<path d="M0,0 L{w/3:.1f},6 L{2*w/3:.1f},0 L{w},6 L{w},{h} L{2*w/3:.1f},{h-6} L{w/3:.1f},{h} L0,{h-6} Z" {_s(MAP, 2.2)}/>'
            f'<path d="M{w/3:.1f},6 L{w/3:.1f},{h} M{2*w/3:.1f},0 L{2*w/3:.1f},{h-6}" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
            f'<path d="M8,{h-12} C20,{h-30} 34,{h-8} 46,{h-26} C54,{h-36} 62,{h-30} {w-8},18" fill="none" stroke="{SHIRT}" '
            f'stroke-width="2.4" stroke-dasharray="4 3" stroke-linecap="round"/>'
            f'<path d="M{w-14},12 l8,8 m0,-8 l-8,8" stroke="#C0392B" stroke-width="2.6" stroke-linecap="round"/></g>')


def _notebook(x, y, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})">'
            f'<rect x="0" y="0" width="40" height="52" rx="4" {_s(TEAL, 2.2)}/>'
            f'<rect x="6" y="8" width="28" height="10" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M0,6 L-4,6 M0,16 L-4,16 M0,26 L-4,26 M0,36 L-4,36 M0,46 L-4,46" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M12,30 C16,26 22,28 24,32 C26,36 32,38 34,34" fill="none" stroke="#fff" stroke-width="2"/></g>')


def explorer(pose="wave"):
    parts = [_backpack(), _legs()]
    if pose == "wave":
        back = _arm(66, 152, 54, 196, 58, 236)
        front = _arm(136, 152, 160, 124, 168, 82)
        extra = f'<path d="M180,72 C186,78 186,88 180,94 M188,66 C197,76 197,90 188,100" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
        parts += [back, _body(), front, _head(), extra]
    elif pose == "point":
        back = _arm(66, 152, 56, 198, 64, 238)
        front = _arm(136, 152, 166, 146, 192, 128, hand=False)
        hand = (f'<circle cx="190" cy="129" r="8.2" {_s(SKIN)}/>'
                f'<path d="M194,126 L208,118" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M194,126 L208,118" stroke="{SKIN}" stroke-width="3.6" stroke-linecap="round"/>')
        parts += [back, _body(), front, hand, _head()]
    elif pose == "map":
        a1 = _arm(66, 152, 58, 190, 76, 206)
        a2 = _arm(136, 152, 144, 190, 126, 206)
        parts += [_body(), a1, a2, _map_prop(62, 186, 78, 52), _head()]
    else:  # notebook
        a1 = _arm(66, 152, 62, 192, 84, 202)
        a2 = _arm(136, 152, 152, 176, 140, 150)
        pencil = (f'<path d="M140,150 L150,124" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                  f'<path d="M140,150 L150,124" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round"/>')
        parts += [_body(), _notebook(76, 172, -8), a1, a2, pencil, _head()]
    return "".join(parts)


def explorer_svg(pose="wave", height="80mm", flip=False):
    t = ' transform="translate(200,0) scale(-1,1)"' if flip else ""
    return (f'<svg viewBox="-8 0 222 400" style="height:{height};width:auto;display:block;overflow:visible">'
            f'<g{t}>{explorer(pose)}</g></svg>')


if __name__ == "__main__":
    import pathlib
    here = pathlib.Path(__file__).parent / "Explorer_Character_Sheet"
    for p in ("wave", "point", "map", "notebook"):
        (here / f"explorer_{p}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 0 222 400" width="444" height="800">{explorer(p)}</svg>')
    print("wrote 4 poses to", here)
