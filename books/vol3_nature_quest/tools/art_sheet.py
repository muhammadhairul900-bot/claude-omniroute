"""Contact sheet of all art for review. usage: art_sheet.py out.png"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "components"))
import art
cells = [("tapir colour", f'<svg viewBox="0 0 600 360">{art.tapir("colour")}</svg>'),
         ("calf colour", f'<svg viewBox="0 0 600 360">{art.tapir_calf("colour")}</svg>'),
         ("hornbill", f'<svg viewBox="0 0 300 320">{art.hornbill("colour")}</svg>'),
         ("hornbill line", f'<svg viewBox="0 0 300 320">{art.hornbill("line")}</svg>'),
         ("tiger", f'<svg viewBox="0 0 200 200">{art.tiger_head()}</svg>'),
         ("orangutan", f'<svg viewBox="0 0 200 200">{art.orangutan_head()}</svg>'),
         ("sun bear", f'<svg viewBox="0 0 200 200">{art.sunbear_head()}</svg>'),
         ("rafflesia", f'<svg viewBox="0 0 200 200">{art.rafflesia()}</svg>'),
         ("badge", art.badge(1, 220)),("badge2", art.badge(2, 220, "colour", "bb2")),("badge3", art.badge(3, 220, "colour", "bb3")),("badge4", art.badge(4, 220, "colour", "bb4")),("badge5", art.badge(5, 220, "colour", "bb5")), ("badge line", art.badge(1, 220, "line", "bl")),
         ("compass", art.compass(160)),
         ("leaves", '<svg viewBox="0 0 200 200">' + art.leaf(20, 100, 150, -20) + art.leaf(30, 150, 120, 10, "#5E7F3A") + '</svg>')]
fonts = pathlib.Path(__file__).resolve().parents[1] / "fonts"
html = (f"<html><head><style>@font-face{{font-family:'Bebas Neue';src:url('file://{fonts}/bebas-neue-latin-400-normal.woff2')}}"
        "body{margin:0;display:grid;grid-template-columns:repeat(4,300px);gap:10px;padding:10px;background:#eee;font:12px sans-serif}"
        "div{background:#fff;padding:6px}svg{width:100%;height:220px}</style></head><body>"
        + "".join(f"<div>{c}<br>{n}</div>" for n, c in cells) + "</body></html>")
out = pathlib.Path(sys.argv[1]); h = out.with_suffix(".html"); h.write_text(html)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1250,height:800}}}});await pg.goto('file://{h}');await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({{path:'{out}',fullPage:true}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
