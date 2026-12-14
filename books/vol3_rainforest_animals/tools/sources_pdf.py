"""Companion file: 'Sources and Links' - every Wild Fact with its code, source name and full URL."""
import html
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "data")]
from layout import CSS, FOREST, SOFT  # noqa: E402
from animals import ANIMALS  # noqa: E402
from sources import name_of  # noqa: E402

E = html.escape
rows = "".join(
    f'<tr><td><b>{a["n"] + 4}{"abc"[i]}</b></td><td><b>{E(a["en"])}</b><br>{E(t)}</td>'
    f'<td>{E(name_of(u))}<br><span class="u">{E(u)}</span></td></tr>'
    for a in ANIMALS for i, (t, u) in enumerate(a["facts"]))
doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
@page {{ size: 210mm 297mm; margin: 14mm 13mm; }}
body {{ font-size: 9pt; }}
h1 {{ font-family:'Baloo 2'; color:{FOREST}; font-size:24pt; line-height:1; }}
p {{ margin:4pt 0 8pt; line-height:1.35; }}
table {{ border-collapse:collapse; width:100%; }}
td {{ border-bottom:1px solid #D5D5D0; padding:3pt 4pt; vertical-align:top; line-height:1.25; }}
td:first-child {{ width:10mm; color:{FOREST}; }}
td:nth-child(3) {{ width:78mm; }}
.u {{ color:{SOFT}; font-size:7.5pt; word-break:break-all; }}
tr {{ break-inside: avoid; }}
</style></head><body>
<h1>Sources and Links</h1>
<p><b>Rainforest Animals of Malaysia · Little Blooms by Legacy · Vol. 3 · Edition 3.1</b><br>
Every Wild Fact in the book has a code, like <b>5a</b> (page 5, fact a). This list gives the web page each fact comes from.
Facts were checked in December 2026. Some pages could not be opened in full during research and were checked from search
summaries; those are being re-checked against Malaysian sources (MyBIS, PERHILITAN, Sabah Wildlife Department, Sarawak Forestry).
Web pages can change or move over time.</p>
<table>{rows}</table></body></html>"""
(ROOT / "build" / "sources.html").write_text(doc)
print("rows", doc.count("<tr>"))
