"""Page 1: front cover, built from the Canva line art (no text inside images)."""
from extra_pages import art, E
from layout import FOREST, GOLD, TEAL, PAPER, PAW


def disc(slug, size, extra=""):
    return (f'<div style="width:{size};height:{size};border-radius:50%;background:#fff;border:3pt solid {FOREST};'
            f'display:flex;align-items:center;justify-content:center;overflow:hidden;{extra}">'
            f'<img src="{art(slug)}" style="width:84%;height:84%;object-fit:contain" alt=""></div>')


def cover():
    chips = "".join(f'<span style="background:{c};color:#fff;border-radius:99px;padding:5pt 13pt;font-family:\'Baloo 2\';'
                    f'font-weight:700;font-size:13pt">{E(t)}</span>'
                    for t, c in (("30 Real Animals", FOREST), ("True Wild Facts", TEAL), ("Puzzles & Quiz", GOLD)))
    ring = "".join(disc(s, "33mm") for s in ("bornean_orangutan", "rhinoceros_hornbill", "sun_bear", "western_tarsier"))
    return f"""<section class="page" style="padding:10mm;background:{FOREST}">
<div style="flex:1;background:{PAPER};border-radius:20px;display:flex;flex-direction:column;align-items:center;padding:14mm 12mm 10mm;text-align:center">
 <div style="font-family:'Baloo 2';font-weight:700;font-size:13pt;letter-spacing:3pt;color:{TEAL}">COLOURING &amp; LEARNING BOOK · AGES 4–8</div>
 <div style="font-family:'Baloo 2';font-weight:800;font-size:46pt;line-height:.95;color:{FOREST};margin-top:8pt">Rainforest Animals<br>of Malaysia</div>
 <div style="width:60mm;height:4pt;background:{GOLD};border-radius:4pt;margin:12pt 0 10pt"></div>
 <div style="display:flex;gap:8pt;flex-wrap:wrap;justify-content:center">{chips}</div>
 <div style="flex:1;width:100%;display:flex;align-items:center;justify-content:center;margin:12pt 0">
  {disc("malayan_tiger", "128mm", "border-width:5pt")}
 </div>
 <div style="display:flex;gap:9mm;justify-content:center">{ring}</div>
 <div style="margin-top:12pt;font-family:'Baloo 2';font-weight:700;font-size:17pt;color:{FOREST};display:flex;align-items:center;gap:7pt">
  Little Blooms by Legacy · Vol. 3</div>
 <div style="font-size:11.5pt;color:#5E5E57;margin-top:2pt">Colour · Learn · Protect</div>
</div></section>"""
