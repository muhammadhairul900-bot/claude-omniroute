"""Vol. 2 design system: shared CSS, icons and the fruit-page template (HTML).

Pages are rendered to US Letter PDF by tools/render.js (Chromium).
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = (ROOT / "fonts").as_uri()

# Design tokens -------------------------------------------------------------
INK = "#1B1B1B"          # all line art and body text
# Tropical Botanical palette
IVORY = "#F7F2E5"        # page background
SAGE = "#DCE8D2"         # "Did You Know?" panel
JUNGLE = "#315B3C"       # Forest Green: headings and important text
MANGO = "#E8BD54"        # Golden Mango: small accents (bullets, icons)
PEACH = "#E9A17E"        # Papaya Peach: small accents (badge ring)
SAND = "#E7E0CE"         # "Real Colours" panel
SOFT = "#5E5E57"         # footer and secondary text (contrast on ivory)

CSS = f"""
@font-face {{ font-family:'Baloo 2'; font-weight:500; src:url('{FONTS}/Baloo2-Medium.ttf'); }}
@font-face {{ font-family:'Baloo 2'; font-weight:700; src:url('{FONTS}/Baloo2-Bold.ttf'); }}
@font-face {{ font-family:'Baloo 2'; font-weight:800; src:url('{FONTS}/Baloo2-ExtraBold.ttf'); }}
@font-face {{ font-family:'Andika'; font-weight:400; src:url('{FONTS}/Andika-Regular.ttf'); }}
@font-face {{ font-family:'Andika'; font-weight:700; src:url('{FONTS}/Andika-Bold.ttf'); }}
@font-face {{ font-family:'Andika'; font-style:italic; src:url('{FONTS}/Andika-Italic.ttf'); }}
@page {{ size: 8.5in 11in; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: {IVORY}; color: {INK}; font-family: 'Andika', sans-serif; }}
.page {{ background: {IVORY}; width: 8.5in; height: 11in; padding: 0.42in 0.55in 0.36in; position: relative;
        display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }}

/* header */
.head {{ display: flex; align-items: flex-start; justify-content: space-between; }}
.title {{ color: {JUNGLE}; font-family: 'Baloo 2'; font-weight: 800; font-size: 36pt; line-height: .95; letter-spacing: .5pt; }}
.names {{ font-size: 12.5pt; margin-top: 4pt; }}
.info {{ font-size: 10pt; margin-top: 3pt; color: {SOFT}; line-height: 1.3; padding-bottom: 2px; }}
.info b {{ color: {JUNGLE}; font-weight: 700; }}
.names b {{ color: {JUNGLE}; }}
.names i {{ color: {INK}; }}
.badge {{ width: 0.85in; height: 0.85in; flex: none; }}
.vine {{ height: 16px; margin: 3pt 0 2pt; }}

/* art */
.art {{ flex: 1 1 auto; min-height: 0; display: flex; align-items: center; justify-content: center; position: relative; }}
.art img {{ max-width: 100%; max-height: 100%; object-fit: contain; mix-blend-mode: multiply; }}  /* paper shows through; lines untouched */
.art .ph {{ width: 100%; height: 100%; border: 2px dashed #B9B9B9; border-radius: 18px; display: flex;
           align-items: center; justify-content: center; text-align: center; color: #9A9A9A; font-size: 12pt; padding: 0 40pt; }}

/* bottom cards */
.cards {{ display: flex; gap: 12pt; margin-top: 12pt; height: 1.78in; flex: none; }}
.card {{ border: 1.6px solid {JUNGLE}; border-radius: 14px; padding: 15pt 12pt 9pt; position: relative; }}
.card .tab {{ position: absolute; top: -11pt; left: 12pt; background: {IVORY}; border: 1.6px solid {JUNGLE}; border-radius: 10pt; padding: 0 8pt;
             font-family: 'Baloo 2'; font-weight: 700; font-size: 13pt; color: {JUNGLE}; display: flex; gap: 4pt; align-items: center; }}
.notes {{ flex: 2.1; display: flex; flex-direction: column; background: {SAGE}; }}
.tip {{ margin-top: auto; padding-top: 4pt; border-top: 1px dashed {JUNGLE}; font-size: 9.5pt; line-height: 1.2; display: flex; gap: 5pt; align-items: flex-start; }}
.tip svg {{ flex: none; margin-top: 1pt; }}
.tip b {{ color: {JUNGLE}; }}
.notes ul {{ list-style: none; font-size: 10.8pt; line-height: 1.25; }}
.notes li {{ padding-left: 13pt; position: relative; margin-bottom: 3pt; }}
.notes li::before {{ content: ''; position: absolute; left: 0; top: 5.5pt; width: 6pt; height: 6pt; border-radius: 50%; background: {MANGO}; box-shadow: 0 0 0 1px {JUNGLE}; }}
.palette {{ flex: 1; display: flex; gap: 6pt; align-items: center; padding-left: 10pt; background: {SAND}; }}
.dots {{ display: grid; grid-template-columns: 1fr; gap: 3pt; flex: 1; }}
.dot {{ display: flex; align-items: center; gap: 5pt; }}
.dot span {{ flex: none; width: 15pt; height: 15pt; border-radius: 50%; border: 1.5px solid {INK}; }}
.dot em {{ font-style: normal; font-size: 9.5pt; line-height: 1.05; }}
.notes li.her::before {{ background: {JUNGLE}; border-radius: 1pt; transform: rotate(45deg); }}
.her small {{ display: block; font-family: 'Baloo 2'; font-weight: 700; font-size: 8.5pt; letter-spacing: .6pt; color: {JUNGLE}; line-height: 1; margin-bottom: 1pt; }}
.mini {{ width: 0.95in; height: 1.05in; flex: none; display: flex; align-items: center; justify-content: center; }}
.mini img {{ max-height: 100%; max-width: 100%; mix-blend-mode: multiply; }}
.mini .ph {{ font-size: 8pt; color: #9A9A9A; border: 1.5px dashed #C9C9C9; border-radius: 10px; padding: 8pt; }}

/* trace */
.trace {{ display: flex; align-items: flex-start; gap: 10pt; margin-top: 6pt; }}
.trace label {{ font-family: 'Baloo 2'; font-weight: 700; font-size: 12pt; color: {JUNGLE}; width: 0.85in; line-height: 1; margin-top: 14pt; }}
.guide {{ flex: 1; height: 0.77in; }}

/* footer */
.foot {{ display: flex; justify-content: space-between; align-items: center; margin-top: 4pt; font-size: 8.5pt; color: {SOFT}; }}
.safety {{ display: flex; gap: 5pt; align-items: center; color: {INK}; font-size: 9pt; }}
.pno {{ font-family: 'Baloo 2'; font-weight: 700; font-size: 12pt; color: {JUNGLE}; }}
"""

# Icons (outline only, so children can colour them) --------------------------
LEAF = ('<svg width="16" height="16" viewBox="0 0 24 24"><path d="M4 20C4 9 11 4 21 3c0 10-5 17-16 17z M4 20 14 10" '
        f'fill="none" stroke="{JUNGLE}" stroke-width="2" stroke-linecap="round"/></svg>')
LENS = ('<svg width="16" height="16" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5" fill="' + MANGO + '" stroke="' + JUNGLE +
        '" stroke-width="2.4"/><path d="M15 15l6 6" stroke="' + JUNGLE + '" stroke-width="2.8" stroke-linecap="round"/></svg>')
BRUSH = ('<svg width="16" height="16" viewBox="0 0 24 24"><path d="M14 3l7 7-8 8-7-7z" fill="' + PEACH + '" stroke="' + JUNGLE +
         '" stroke-width="2"/><path d="M6 11c-3 1-3 5-4 9 4-1 8-1 9-4" fill="none" stroke="' + JUNGLE + '" stroke-width="2"/></svg>')
WARN = ('<svg width="13" height="13" viewBox="0 0 24 24"><path d="M12 2 23 21H1z" fill="none" stroke="' + INK +
        '" stroke-width="2.2" stroke-linejoin="round"/><path d="M12 9v5M12 17.5v.5" stroke="' + INK + '" stroke-width="2.4" stroke-linecap="round"/></svg>')


def vine_svg():
    """A thin vine with small leaves across the page width (outline, colourable)."""
    leaves = "".join(
        f'<path d="M{x} 9c4-8 12-8 16-6-4 6-11 8-16 6z" fill="none" stroke="{JUNGLE}" stroke-width="1.3"/>'
        if i % 2 == 0 else
        f'<path d="M{x} 9c4 8 12 8 16 6-4-6-11-8-16-6z" fill="none" stroke="{JUNGLE}" stroke-width="1.3"/>'
        for i, x in enumerate(range(30, 700, 58)))
    return (f'<svg class="vine" viewBox="0 0 740 18" preserveAspectRatio="none" width="100%">'
            f'<path d="M0 9 Q 92 2 185 9 T 370 9 T 555 9 T 740 9" fill="none" stroke="{JUNGLE}" stroke-width="1.4"/>{leaves}</svg>')


def badge_svg(native):
    """Round stamp: 'Native' (leaf) or 'Traveller' (globe with path). Outline for colouring."""
    word = "NATIVE" if native else "TRAVELLER"
    icon = ('<path d="M36 60c0-16 10-24 26-25 0 16-8 25-26 25z M36 60l14-14" fill="none" stroke="#1B1B1B" stroke-width="2.4" stroke-linecap="round"/>'
            if native else
            '<circle cx="48" cy="48" r="13" fill="none" stroke="#1B1B1B" stroke-width="2.2"/>'
            '<path d="M35 48h26M48 35c-6 7-6 19 0 26M48 35c6 7 6 19 0 26" fill="none" stroke="#1B1B1B" stroke-width="1.6"/>')
    return (f'<svg class="badge" viewBox="0 0 96 96">'
            f'<circle cx="48" cy="48" r="45" fill="none" stroke="{PEACH}" stroke-width="3"/>'
            f'<circle cx="48" cy="48" r="38" fill="none" stroke="#1B1B1B" stroke-width="1.6" stroke-dasharray="3 3"/>'
            f'{icon}'
            f'<path id="arc" d="M18 50a30 30 0 0 0 60 0" fill="none"/>'
            f'<text font-family="Baloo 2" font-weight="800" font-size="{13 if native else 11}" letter-spacing="1.5" text-anchor="middle" fill="#1B1B1B">'
            f'<textPath href="#arc" startOffset="50%">{word}</textPath></text></svg>')


def guide_svg(word):
    """Three-line handwriting guide with the word as dashed outline letters to trace."""
    size = 64 if len(word) <= 10 else 54 if len(word) <= 13 else 46
    return (f'<svg class="guide" viewBox="0 0 560 72" preserveAspectRatio="xMinYMin meet">'
            f'<line x1="0" y1="6" x2="560" y2="6" stroke="#9A9A9A" stroke-width="1"/>'
            f'<line x1="0" y1="20" x2="560" y2="20" stroke="#B5B5B5" stroke-width="1" stroke-dasharray="6 5"/>'
            f'<line x1="0" y1="52" x2="560" y2="52" stroke="{INK}" stroke-width="1.4"/>'
            f'<text x="6" y="52" font-family="Andika" font-size="{size}" fill="none" stroke="#5A5A5A" '
            f'stroke-width="1.5" stroke-dasharray="3.5 2.5">{html.escape(word)}</text></svg>')


def fruit_page(f, page_no, art=None, mini=None):
    native = f["status"].startswith("Native")
    sci = html.escape(f["sci"])
    sci = sci.replace(" (", "</i> (", 1) + ("" if "(" in sci else "</i>")
    art_html = f'<img src="{art}">' if art else f'<div class="ph">Illustration: {html.escape(f["art"])}</div>'
    facts = "".join(f'<li class="her"><small>MALAYSIAN HERITAGE FACT</small>{html.escape(t)}</li>' if i == f.get("heritage")
                    else f"<li>{html.escape(t)}</li>" for i, (t, _) in enumerate(f["facts"]))
    fam = f'<b>Family:</b> <i>{html.escape(f["family"])}</i> ({html.escape(f.get("family_en", ""))})'
    info = (f'<div class="info">{fam} &nbsp;·&nbsp; <b>Grows on:</b> {html.escape(f.get("habit", ""))}'
            f'<br><b>First grew wild in:</b> {html.escape(f.get("home", ""))}</div>')
    dots = "".join(f'<div class="dot"><span style="background:{h}"></span><em>{html.escape(n)}</em></div>'
                   for n, h in f["colours"])
    return f"""
<section class="page">
  <div class="head">
    <div><div class="title">{html.escape(f['en'].upper())}</div>
      <div class="names"><b>Malay:</b> {html.escape(f['ms'])} &nbsp;·&nbsp; <i>{sci}</div>{info}</div>
    {badge_svg(native)}
  </div>
  {vine_svg()}
  <div class="art">{art_html}</div>
  <div class="cards">
    <div class="card notes"><div class="tab">{LENS} Did You Know?</div><ul>{facts}</ul><div class="tip">{WARN}<span><b>Grown-up tip:</b> {html.escape(f['safety'])}</span></div></div>
    <div class="card palette"><div class="tab">{BRUSH} Real Colours</div><div class="dots">{dots}</div>{f'<div class="mini"><img src="{mini}" alt=""></div>' if mini else ''}</div>
  </div>
  <div class="trace"><label>Trace the name</label>{guide_svg(f['en'])}</div>
  <div class="foot"><div>Colour · Learn · Explore</div>
    <div>Little Blooms by Legacy · Tropical Fruits of Malaysia · Vol. 2 &nbsp; <span class="pno">{page_no}</span></div></div>
</section>"""


def document(pages_html):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages_html)}</body></html>'
