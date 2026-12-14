"""Page 1: front cover, built from the Canva line art (no text inside images)."""
from extra_pages import art, E
from layout import FOREST, GOLD, TEAL, CREAM as PAPER, PAW


def disc(slug, size, extra=""):
    return (f'<div style="width:{size};height:{size};border-radius:50%;background:#fff;border:3pt solid {FOREST};'
            f'display:flex;align-items:center;justify-content:center;overflow:hidden;{extra}">'
            f'<img src="{art(slug)}" style="width:84%;height:84%;object-fit:contain" alt=""></div>')


def cover():
    _chips = "".join(f'<span style="background:{c};color:#fff;border-radius:99px;padding:5pt 13pt;font-family:\'Baloo 2\';'
                    f'font-weight:700;font-size:13pt">{E(t)}</span>'
                    for t, c in (("30 Real Animals", FOREST), ("True Wild Facts", TEAL), ("Puzzles & Quiz", GOLD)))
    ring = "".join(disc(s, "33mm") for s in ("bornean_orangutan", "rhinoceros_hornbill", "sun_bear", "western_tarsier"))
    feats = "".join(f'<div style="flex:1;text-align:center;font-size:10pt;line-height:1.15;color:#fff">'
                    f'<b style="font-family:\'Baloo 2\';font-size:12pt;color:{GOLD}">{t}</b><br>{d}</div>'
                    for t, d in (("Colouring", "30 animal pages"), ("Wild Facts", "true &amp; sourced"),
                                 ("Maps", "Where I live"), ("Puzzles", "&amp; food chains"), ("Certificate", "Junior Ranger")))
    badge = (f'<div style="position:absolute;top:6mm;right:6mm;width:25mm;height:25mm;border-radius:50%;background:{GOLD};'
             f'border:3pt solid {FOREST};display:flex;flex-direction:column;align-items:center;justify-content:center;'
             f'font-family:\'Baloo 2\';font-weight:800;color:{FOREST};line-height:.9"><span style="font-size:13pt">VOL.</span>'
             f'<span style="font-size:34pt">3</span></div>')
    ages = (f'<div style="position:absolute;left:6mm;top:6mm;width:25mm;height:25mm;border-radius:50%;background:#fff;'
            f'border:3pt solid {TEAL};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;'
            f'font-family:\'Baloo 2\';font-weight:800;color:{FOREST};line-height:.95"><span style="font-size:9pt">BEST FOR</span>'
            f'<span style="font-size:11pt">AGES</span><span style="font-size:22pt">4–8</span></div>')
    return f"""<section class="page" style="padding:10mm;background:{FOREST}">
<div style="flex:1;background:{PAPER};border-radius:20px;display:flex;flex-direction:column;align-items:center;padding:10mm 10mm 8mm;text-align:center;position:relative">
 {badge}
 <div style="background:{TEAL};color:#fff;border-radius:99px;padding:3pt 16pt;font-family:'Baloo 2';font-weight:700;font-size:13pt;letter-spacing:2pt">COLOUR · LEARN · EXPLORE</div>
 <div style="font-family:'Baloo 2';font-weight:800;font-size:43pt;line-height:.95;color:{FOREST};margin-top:8pt;padding:0 14mm">Rainforest Animals<br>of Malaysia</div>
 <div style="width:60mm;height:4pt;background:{GOLD};border-radius:4pt;margin:10pt 0 8pt"></div>
 <div style="font-size:14pt;color:{FOREST}">Discover 30 real animals from Malaysia's rainforests</div>
 <div style="flex:1;width:100%;display:flex;align-items:center;justify-content:center;margin:8pt 0">
  {disc("malayan_tiger", "118mm", "border-width:5pt")}
 </div>
 <div style="display:flex;gap:9mm;justify-content:center">{ring}</div>
 <div style="margin-top:9pt;width:100%;background:{FOREST};border-radius:14px;padding:7pt 6pt;display:flex;gap:4pt">{feats}</div>
 <div style="margin-top:8pt;border:2pt solid {FOREST};border-radius:12px;padding:3pt 18pt;background:#fff">
  <div style="font-family:'Baloo 2';font-weight:800;font-size:16pt;color:{FOREST};line-height:1.1">Little Blooms by Legacy</div>
  <div style="font-size:9.5pt;color:#5E5E57;letter-spacing:1pt">NURTURE · INSPIRE · GROW</div></div>
 {ages}
</div></section>"""
