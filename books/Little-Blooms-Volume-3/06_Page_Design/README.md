# Page design: editable sources

All text on every page is live HTML/SVG text. To change a word, edit the Python source and rebuild.

| File | What it makes |
|---|---|
| `Page_Source_Files/build_pilot_v2.py` | The six pilot pages (p3, p5, p8, p10, p12, p17) and `05_Editorial_Content/Pilot_Answer_Keys.json` |
| `Page_Source_Files/build_visual_dev.py` | Cover, character sheet, zone identities, badge system, composition types |
| `../04_Illustrations/scenes.py` | Vector environments: rainforest, misty mountain, dusk canopy |
| `../03_Characters/explorer.py` | Vector Junior Nature Explorer, 4 poses |
| `Templates/maze.py` | Seeded maze generator; the seed is stored in the answer key |
| `Templates/render.js` | Renders HTML to an A4 PDF plus per-page PNGs (Playwright Chromium) |
| `fonts/` | Lilita One, Bebas Neue, Nunito (SIL OFL licences included) |

## Rebuild

From `Little-Blooms-Volume-3/`:

```bash
python3 06_Page_Design/Page_Source_Files/build_pilot_v2.py
node 06_Page_Design/Templates/render.js 06_Page_Design/Page_Source_Files/build/pilot_v2.html \
     07_Production/Preview_Pages/Vol3_Pilot_v2.pdf 07_Production/Preview_Pages/png 1
```
