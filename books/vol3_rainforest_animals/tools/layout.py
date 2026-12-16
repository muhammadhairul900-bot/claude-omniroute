"""Vol. 3 design system: Rainforest Animals of Malaysia (A4, HTML -> PDF via render.js).

Same family as Vol. 2 (big line art, fact card, real colours, trace the name),
with its own identity: deep-forest palette, a paw-print trail instead of the vine,
an animal number tag and a WHERE I LIVE mini-map of Malaysia.
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = (ROOT / "fonts").as_uri()

INK = "#1B1B1B"
PAPER = "#FFFFFF"       # page background: white (Ed. 3.1, printer-friendly)
CREAM = "#FAF6EC"       # brand cream, used only on the cover
FOREST = "#194A37"      # headings, lines
GOLD = "#E5A23C"        # number tag, bullets
TEAL = "#4C9A9A"        # map highlight
LEAF = "#FFFFFF"        # facts panel (outline only in 3.1)
SAND = "#FFFFFF"        # colours panel (outline only in 3.1)
SOFT = "#5E5E57"

CSS = f"""
@font-face {{ font-family:'Baloo 2'; font-weight:500; src:url('{FONTS}/Baloo2-Medium.ttf'); }}
@font-face {{ font-family:'Baloo 2'; font-weight:700; src:url('{FONTS}/Baloo2-Bold.ttf'); }}
@font-face {{ font-family:'Baloo 2'; font-weight:800; src:url('{FONTS}/Baloo2-ExtraBold.ttf'); }}
@font-face {{ font-family:'Andika'; font-weight:400; src:url('{FONTS}/Andika-Regular.ttf'); }}
@font-face {{ font-family:'Andika'; font-weight:700; src:url('{FONTS}/Andika-Bold.ttf'); }}
@font-face {{ font-family:'Andika'; font-style:italic; src:url('{FONTS}/Andika-Italic.ttf'); }}
@page {{ size: 210mm 297mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: {PAPER}; color: {INK}; font-family: 'Andika', sans-serif; }}
.page {{ background: {PAPER}; width: 210mm; height: 297mm; padding: 11mm 13mm 12mm; position: relative;
        display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }}

.head {{ display: flex; align-items: flex-start; gap: 10pt; }}
.tag {{ flex: none; width: 15mm; height: 15mm; border-radius: 50%; background: {GOLD}; border: 2px solid {FOREST};
       display: flex; flex-direction: column; align-items: center; justify-content: center; color: {FOREST};
       font-family: 'Baloo 2'; line-height: .85; margin-top: 2pt; }}
.tag b {{ font-size: 20pt; font-weight: 800; }}
.tag small {{ font-size: 6.5pt; font-weight: 700; letter-spacing: .4pt; }}
.htxt {{ flex: 1; min-width: 0; }}
.title {{ color: {FOREST}; font-family: 'Baloo 2'; font-weight: 800; font-size: 33pt; line-height: .95; letter-spacing: .4pt; }}
.names {{ font-size: 12.5pt; margin-top: 4pt; line-height: 1.2; }}
.names .r {{ font-style: normal; }}
.names b {{ color: {FOREST}; }}
.info {{ font-size: 11pt; margin-top: 3pt; color: {SOFT}; line-height: 1.35; }}
.info b {{ color: {FOREST}; }}
.map {{ flex: none; width: 34mm; text-align: center; }}
.map svg {{ width: 34mm; height: 22mm; display: block; }}
.map .lbl {{ font-family: 'Baloo 2'; font-weight: 800; font-size: 9.5pt; letter-spacing: .3pt; color: {FOREST}; line-height: 1; }}
.map .where {{ font-size: 9.5pt; color: {INK}; line-height: 1.1; margin-top: 1pt; }}
.trail {{ height: 13px; margin: 4pt 0 2pt; flex: none; }}

.art {{ flex: 1 1 auto; min-height: 0; display: flex; align-items: center; justify-content: center;
       border: 1.6px solid {FOREST}; border-radius: 16px; background: #fff; padding: 5mm; }}
.art img {{ max-width: 100%; max-height: 100%; object-fit: contain; mix-blend-mode: multiply; }}

.cards {{ display: flex; gap: 11pt; margin-top: 13pt; height: 60mm; flex: none; }}
.card {{ border: 1.6px solid {FOREST}; border-radius: 14px; padding: 14pt 11pt 8pt; position: relative; }}
.card .tab {{ position: absolute; top: -11pt; left: 11pt; background: {PAPER}; border: 1.6px solid {FOREST}; border-radius: 10pt;
             padding: 0 8pt; font-family: 'Baloo 2'; font-weight: 700; font-size: 12.5pt; color: {FOREST};
             display: flex; gap: 4pt; align-items: center; }}
.facts {{ flex: 2.9; display: flex; flex-direction: column; background: {LEAF}; }}
.facts ul {{ list-style: none; font-size: 12pt; line-height: 1.27; }}
.facts li {{ padding-left: 14pt; position: relative; margin-bottom: 3pt; }}
.fid {{ font-size: 8pt; color: {SOFT}; white-space: nowrap; }}
.facts li svg {{ position: absolute; left: 0; top: 3.5pt; }}
.tip {{ margin-top: auto; padding-top: 4pt; border-top: 1px dashed {FOREST}; font-size: 11pt; line-height: 1.22; }}
.tip b {{ color: {FOREST}; }}
.palette {{ flex: 1.3; display: flex; gap: 6pt; align-items: center; background: {SAND}; }}
.dots {{ display: grid; gap: 3.5pt; flex: 1; }}
.dot {{ display: flex; align-items: center; gap: 5pt; }}
.dot span {{ flex: none; width: 15pt; height: 15pt; border-radius: 50%; border: 1.5px solid {INK}; }}
.dot em {{ font-style: normal; font-size: 10.5pt; line-height: 1.08; }}
.mini {{ width: 31mm; flex: none; display: flex; align-items: center; justify-content: center; }}
.mini img {{ max-width: 100%; max-height: 29mm; border-radius: 6pt; }}

.trace {{ display: flex; align-items: flex-start; gap: 10pt; margin-top: 6pt; }}
.trace label {{ font-family: 'Baloo 2'; font-weight: 700; font-size: 12pt; color: {FOREST}; width: 21mm; line-height: 1; margin-top: 13pt; }}
.guide {{ flex: 1; height: 19mm; }}

.foot {{ display: flex; justify-content: space-between; align-items: center; margin-top: 3pt; font-size: 8.5pt; color: {SOFT}; }}
.pno {{ font-family: 'Baloo 2'; font-weight: 700; font-size: 12pt; color: {FOREST}; }}
"""

PAW = (f'<svg width="11" height="11" viewBox="0 0 24 24"><ellipse cx="12" cy="16" rx="6" ry="5" fill="{GOLD}" stroke="{FOREST}" stroke-width="1.6"/>'
       + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{GOLD}" stroke="{FOREST}" stroke-width="1.4"/>'
                 for x, y in [(5, 9), (9.5, 5), (14.5, 5), (19, 9)]) + '</svg>')
LENS = (f'<svg width="15" height="15" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5" fill="{GOLD}" stroke="{FOREST}" '
        f'stroke-width="2.4"/><path d="M15 15l6 6" stroke="{FOREST}" stroke-width="2.8" stroke-linecap="round"/></svg>')
BRUSH = (f'<svg width="15" height="15" viewBox="0 0 24 24"><path d="M14 3l7 7-8 8-7-7z" fill="{TEAL}" stroke="{FOREST}" '
         f'stroke-width="2"/><path d="M6 11c-3 1-3 5-4 9 4-1 8-1 9-4" fill="none" stroke="{FOREST}" stroke-width="2"/></svg>')


def trail_svg():
    """A wandering line of outline paw prints across the page (colourable)."""
    def print_(x, y, s):
        return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{FOREST}" stroke-width="1.3">'
                f'<ellipse cx="0" cy="2" rx="4" ry="3.2"/><circle cx="-4.2" cy="-3" r="1.5"/><circle cx="-1.4" cy="-5" r="1.5"/>'
                f'<circle cx="1.6" cy="-5" r="1.5"/><circle cx="4.3" cy="-3" r="1.5"/></g>')
    prints = "".join(print_(x, 7 if i % 2 else 9, 0.9) for i, x in enumerate(range(14, 740, 34)))
    return f'<svg class="trail" viewBox="0 0 740 14" preserveAspectRatio="xMidYMid meet" width="100%">{prints}</svg>'


from my_map import W as MAP_W, H as MAP_H, MY_PEN, MY_BOR, OTHER  # noqa: E402  real outlines (Natural Earth)

WHERE = {"peninsula": "Peninsular Malaysia", "borneo": "Sabah & Sarawak", "both": "Peninsula, Sabah & Sarawak",
         "pen_sabah": "Peninsula & east Sabah"}


def _xy(lon, lat):
    return f"{(lon - 99.4) / 20.2 * MAP_W:.2f},{(7.6 - lat) / 12.1 * MAP_H:.2f}"


# Rough Sabah-only window (east of the Sabah-Sarawak border); MY_BOR clipped by it = Sabah.
SABAH_CLIP = "M" + " L".join(_xy(lo, la) for lo, la in
                             [(115.62, 7.6), (115.62, 4.95), (115.72, 4.6), (115.85, 4.35), (116.1, 4.25),
                              (116.1, 3.0), (119.6, 3.0), (119.6, 7.6)]) + " Z"


def map_svg(rng):
    pen = TEAL if rng in ("peninsula", "both", "pen_sabah") else "#fff"
    bor = TEAL if rng in ("borneo", "both") else "#fff"
    box = f'x="0.8" y="0.8" width="{MAP_W - 1.6}" height="{MAP_H - 1.6}" rx="8"'
    return (f'<svg viewBox="0 0 {MAP_W} {MAP_H}"><defs><clipPath id="mc{rng}"><rect {box}/></clipPath></defs>'
            f'<rect {box} fill="#fff"/>'
            f'<g clip-path="url(#mc{rng})"><path d="{OTHER}" fill="#E6E2D6"/>'
            f'<path d="{MY_PEN}" fill="{pen}" stroke="{FOREST}" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="{MY_BOR}" fill="{bor}" stroke="{FOREST}" stroke-width="1.1" stroke-linejoin="round"/>'
            + (f'<clipPath id="sab{rng}"><path d="{SABAH_CLIP}"/></clipPath>'
               f'<path d="{MY_BOR}" fill="{TEAL}" clip-path="url(#sab{rng})"/>'
               f'<path d="{MY_BOR}" fill="none" stroke="{FOREST}" stroke-width="1.1" stroke-linejoin="round"/>'
               if rng == "pen_sabah" else "") + '</g>'
            f'<rect {box} fill="none" stroke="{FOREST}" stroke-width="1.4"/></svg>')


def guide_svg(word):
    size = 60 if len(word) <= 12 else 50 if len(word) <= 16 else 40
    return (f'<svg class="guide" viewBox="0 0 560 72" preserveAspectRatio="xMinYMin meet">'
            f'<line x1="0" y1="6" x2="560" y2="6" stroke="#9A9A9A" stroke-width="1"/>'
            f'<line x1="0" y1="20" x2="560" y2="20" stroke="#B5B5B5" stroke-width="1" stroke-dasharray="6 5"/>'
            f'<line x1="0" y1="52" x2="560" y2="52" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="6" y="52" font-family="Andika" font-size="{size}" fill="none" stroke="#5A5A5A" '
            f'stroke-width="1.5" stroke-dasharray="3.5 2.5">{html.escape(word)}</text></svg>')


def sci_html(sci):
    """Italic scientific name; words in brackets, '&' and 'spp.' stay roman."""
    import re
    out = []
    for part in re.split(r"(\([^)]*\)|&|\bspp\.)", sci):
        if not part:
            continue
        if part.startswith("(") or part in ("&", "spp."):
            out.append(f'<span class="r">{html.escape(part)}</span>')
        elif part.strip():
            out.append(f"<i>{html.escape(part.strip())}</i>")
    return " ".join(out)


def animal_page(a, page_no, art, mini=None):
    e = html.escape
    facts = "".join(f'<li>{PAW}{e(t)} <span class="fid">{page_no}{"abc"[i]}</span></li>' for i, (t, _) in enumerate(a["facts"]))
    dots = "".join(f'<div class="dot"><span style="background:{h}"></span><em>{e(n)}</em></div>' for n, h in a["colours"])
    mini_html = f'<div class="mini"><img src="{mini}" alt=""></div>' if mini else ""  # 3.5: coloured reference picture on every animal page
    return f"""
<section class="page">
  <div class="head">
    <div class="tag"><small>ANIMAL</small><b>{a['n']:02d}</b></div>
    <div class="htxt"><div class="title"{' style="font-size:%dpt"' % (27 if len(a['en']) > 22 else 30) if len(a['en']) > 17 else ''}>{e(a['en'].upper())}</div>
      <div class="names"><b>Malay:</b> {e(a['ms'])} &nbsp;·&nbsp; {sci_html(a['sci'])}</div>
      <div class="info"><b>Home:</b> {e(a['habitat'])} &nbsp;·&nbsp; <b>Eats:</b> {e(a['eats'])}<br><b>Awake:</b> {e(a['active'])}</div></div>
    <div class="map"><div class="lbl">Where I live</div>{map_svg(a['range'])}<div class="where">{WHERE[a['range']]}</div></div>
  </div>
  {trail_svg()}
  <div class="art"><img src="{art}" alt=""></div>
  <div class="cards">
    <div class="card facts"><div class="tab">{LENS} Wild Facts</div><ul>{facts}</ul>
      <div class="tip"><b>Kind explorer tip:</b> {e(a['tip'])}</div></div>
    <div class="card palette"><div class="tab">{BRUSH} Real Colours</div><div class="dots">{dots}</div>{mini_html}</div>
  </div>
  <div class="trace"><label>Trace the name</label>{guide_svg(a['en'])}</div>
  <div class="foot"><div>Colour · Learn · Explore</div>
    <div>Little Blooms by Legacy · Rainforest Animals of Malaysia · Vol. 3 &nbsp; <span class="pno">{page_no}</span></div></div>
</section>"""


def document(pages):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
