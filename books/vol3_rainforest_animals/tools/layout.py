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
PAPER = "#FAF6EC"       # page background (warm paper)
FOREST = "#194A37"      # headings, lines
GOLD = "#E5A23C"        # number tag, bullets
TEAL = "#4C9A9A"        # map highlight
LEAF = "#E3EBD3"        # facts panel
SAND = "#F1E7D0"        # colours panel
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
.page {{ background: {PAPER}; width: 210mm; height: 297mm; padding: 11mm 13mm 9mm; position: relative;
        display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }}

.head {{ display: flex; align-items: flex-start; gap: 10pt; }}
.tag {{ flex: none; width: 15mm; height: 15mm; border-radius: 50%; background: {GOLD}; border: 2px solid {FOREST};
       display: flex; flex-direction: column; align-items: center; justify-content: center; color: {FOREST};
       font-family: 'Baloo 2'; line-height: .85; margin-top: 2pt; }}
.tag b {{ font-size: 20pt; font-weight: 800; }}
.tag small {{ font-size: 6.5pt; font-weight: 700; letter-spacing: .4pt; }}
.htxt {{ flex: 1; min-width: 0; }}
.title {{ color: {FOREST}; font-family: 'Baloo 2'; font-weight: 800; font-size: 33pt; line-height: .95; letter-spacing: .4pt; }}
.names {{ font-size: 12.5pt; margin-top: 4pt; }}
.names b {{ color: {FOREST}; }}
.info {{ font-size: 9.8pt; margin-top: 3pt; color: {SOFT}; line-height: 1.35; }}
.info b {{ color: {FOREST}; }}
.map {{ flex: none; width: 34mm; text-align: center; }}
.map svg {{ width: 34mm; height: 22mm; display: block; }}
.map .lbl {{ font-family: 'Baloo 2'; font-weight: 800; font-size: 8pt; letter-spacing: .8pt; color: {FOREST}; line-height: 1; }}
.map .where {{ font-size: 8.5pt; color: {INK}; line-height: 1.1; margin-top: 1pt; }}
.trail {{ height: 13px; margin: 4pt 0 2pt; }}

.art {{ flex: 1 1 auto; min-height: 0; display: flex; align-items: center; justify-content: center;
       border: 1.6px solid {FOREST}; border-radius: 16px; background: #fff; padding: 5mm; }}
.art img {{ max-width: 100%; max-height: 100%; object-fit: contain; mix-blend-mode: multiply; }}

.cards {{ display: flex; gap: 11pt; margin-top: 13pt; height: 47mm; flex: none; }}
.card {{ border: 1.6px solid {FOREST}; border-radius: 14px; padding: 14pt 11pt 8pt; position: relative; }}
.card .tab {{ position: absolute; top: -11pt; left: 11pt; background: {PAPER}; border: 1.6px solid {FOREST}; border-radius: 10pt;
             padding: 0 8pt; font-family: 'Baloo 2'; font-weight: 700; font-size: 12.5pt; color: {FOREST};
             display: flex; gap: 4pt; align-items: center; }}
.facts {{ flex: 2.15; display: flex; flex-direction: column; background: {LEAF}; }}
.facts ul {{ list-style: none; font-size: 10.6pt; line-height: 1.24; }}
.facts li {{ padding-left: 14pt; position: relative; margin-bottom: 3pt; }}
.facts li svg {{ position: absolute; left: 0; top: 2.5pt; }}
.tip {{ margin-top: auto; padding-top: 4pt; border-top: 1px dashed {FOREST}; font-size: 9.5pt; line-height: 1.2; }}
.tip b {{ color: {FOREST}; }}
.palette {{ flex: 1; display: flex; gap: 6pt; align-items: center; background: {SAND}; }}
.dots {{ display: grid; gap: 3.5pt; flex: 1; }}
.dot {{ display: flex; align-items: center; gap: 5pt; }}
.dot span {{ flex: none; width: 15pt; height: 15pt; border-radius: 50%; border: 1.5px solid {INK}; }}
.dot em {{ font-style: normal; font-size: 9.5pt; line-height: 1.05; }}
.mini {{ width: 24mm; flex: none; display: flex; align-items: center; justify-content: center; }}
.mini img {{ max-width: 100%; max-height: 30mm; mix-blend-mode: multiply; }}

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


# Simplified outlines: Peninsular Malaysia (left) and the island of Borneo (right).
# Only the Malaysian part of Borneo (Sarawak + Sabah, the north) is shaded, using a clip path.
PEN = ("M17 4 C20 4 22 7 23 11 C25 17 29 22 32 28 C35 34 34 40 31 42 C27 44 24 40 22 35 "
       "C20 29 17 23 16 17 C15 12 14 6 17 4Z")
BORNEO = ("M96 3 C99 4 101 6 103 8 C106 9 109 10 108 13 C107 15 103 15 102 17 C104 21 103 26 101 30 "
          "C99 35 95 40 90 43 C84 46 77 45 71 41 C66 37 62 31 60 26 C59 23 61 21 64 20 C70 18 77 16 84 12 C88 9 92 4 96 3Z")
MY_BORNEO = "M50 0 L116 0 L116 16 L104 17 L96 19 L88 23 L75 25 L61 23 L50 23Z"
WHERE = {"peninsula": "Peninsular Malaysia", "borneo": "Sabah & Sarawak", "both": "Peninsula, Sabah & Sarawak"}


def map_svg(rng):
    pen = TEAL if rng in ("peninsula", "both") else "#fff"
    bor = TEAL if rng in ("borneo", "both") else "#fff"
    return (f'<svg viewBox="0 0 116 48"><defs><clipPath id="bc{rng}"><path d="{BORNEO}"/></clipPath></defs>'
            f'<rect x="1" y="1" width="114" height="46" rx="9" fill="#fff" stroke="{FOREST}" stroke-width="1.4"/>'
            f'<path d="{PEN}" fill="{pen}" stroke="{FOREST}" stroke-width="1.6"/>'
            f'<path d="{BORNEO}" fill="#EEEAE0"/>'
            f'<path d="{MY_BORNEO}" fill="{bor}" clip-path="url(#bc{rng})"/>'
            f'<path d="{BORNEO}" fill="none" stroke="{FOREST}" stroke-width="1.6"/>'
            f'<path d="M58 23 L61 23 L75 25 L88 23 L96 19 L104 17" fill="none" stroke="{FOREST}" stroke-width="0.9" stroke-dasharray="2 1.6" clip-path="url(#bc{rng})"/></svg>')


def guide_svg(word):
    size = 60 if len(word) <= 12 else 50 if len(word) <= 16 else 40
    return (f'<svg class="guide" viewBox="0 0 560 72" preserveAspectRatio="xMinYMin meet">'
            f'<line x1="0" y1="6" x2="560" y2="6" stroke="#9A9A9A" stroke-width="1"/>'
            f'<line x1="0" y1="20" x2="560" y2="20" stroke="#B5B5B5" stroke-width="1" stroke-dasharray="6 5"/>'
            f'<line x1="0" y1="52" x2="560" y2="52" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="6" y="52" font-family="Andika" font-size="{size}" fill="none" stroke="#5A5A5A" '
            f'stroke-width="1.5" stroke-dasharray="3.5 2.5">{html.escape(word)}</text></svg>')


def animal_page(a, page_no, art, mini=None):
    e = html.escape
    facts = "".join(f"<li>{PAW}{e(t)}</li>" for t, _ in a["facts"])
    dots = "".join(f'<div class="dot"><span style="background:{h}"></span><em>{e(n)}</em></div>' for n, h in a["colours"])
    mini_html = f'<div class="mini"><img src="{mini}" alt=""></div>' if mini else ""
    return f"""
<section class="page">
  <div class="head">
    <div class="tag"><small>ANIMAL</small><b>{a['n']:02d}</b></div>
    <div class="htxt"><div class="title"{' style="font-size:%dpt"' % (27 if len(a['en']) > 22 else 30) if len(a['en']) > 17 else ''}>{e(a['en'].upper())}</div>
      <div class="names"><b>Malay:</b> {e(a['ms'])} &nbsp;·&nbsp; <i>{e(a['sci'])}</i></div>
      <div class="info"><b>Home:</b> {e(a['habitat'])} &nbsp;·&nbsp; <b>Eats:</b> {e(a['eats'])}<br><b>Awake:</b> {e(a['active'])}</div></div>
    <div class="map"><div class="lbl">WHERE I LIVE</div>{map_svg(a['range'])}<div class="where">{WHERE[a['range']]}</div></div>
  </div>
  {trail_svg()}
  <div class="art"><img src="{art}" alt=""></div>
  <div class="cards">
    <div class="card facts"><div class="tab">{LENS} Wild Facts</div><ul>{facts}</ul>
      <div class="tip"><b>Kind explorer tip:</b> {e(a['tip'])}</div></div>
    <div class="card palette"><div class="tab">{BRUSH} Real Colours</div><div class="dots">{dots}</div>{mini_html}</div>
  </div>
  <div class="trace"><label>Trace the name</label>{guide_svg(a['en'])}</div>
  <div class="foot"><div>Colour · Learn · Protect</div>
    <div>Little Blooms by Legacy · Rainforest Animals of Malaysia · Vol. 3 &nbsp; <span class="pno">{page_no}</span></div></div>
</section>"""


def document(pages):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
