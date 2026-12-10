"""Render a single art function to PNG for checking. usage: preview_art.py func mode out.png [w h]"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "components"))
import art
fn, mode, out = sys.argv[1:4]
vb = sys.argv[4] if len(sys.argv) > 4 else "0 0 600 360"
svg = getattr(art, fn)(mode)
html = f'<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="900">{svg}</svg></body></html>'
p = pathlib.Path(out).with_suffix(".html"); p.write_text(html)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:900,height:700}}}});await pg.goto('file://{p.resolve()}');const e=await pg.$('svg');await e.screenshot({{path:'{out}'}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
