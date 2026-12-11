# Pilot v2 — visual QC (Cinematic Nature Adventure)

Date: 11 Dec 2026. Files: `07_Production/Preview_Pages/Vol3_Pilot_v2.pdf` (6 pages, 2.6 MB) and `Vol3_Visual_Development.pdf` (cover + 2 sheets, 2.1 MB).

## Page-by-page checks
Each page was rendered to PNG and inspected; issues found in round 1 were fixed and re-inspected.

| Page | Type | Round-1 issue | Status |
|---|---|---|---|
| p3 Welcome | A | Cropped hornbill badge used as an ID-card ghost | Replaced with a vector "Junior Nature Explorer" stamp — OK |
| p5 Map | E | Medallions 1 and 4 covered the Peninsula label; route arcs overlapped; Kinabalu peak hidden; Q3 asked to colour an already-coloured map | Label moved, arcs alternate up/down, peak removed, Q3/Q4 rewritten — OK |
| p8 Tapir Calf | A | Fact plate covered the mother tapir; checklist overlapped the footer; card 3 overflowed | Fact moved beside the intro, scene 180 mm wide, checklist re-gridded — OK |
| p10 Hornbill | B | Maze ran to the page edge; nest tree covered the exit | Maze scaled to 1.4 (corridor 14 mm ≥ 9 mm), tree outside the exit — OK |
| p12 Night Nest | G | Flat canopy, empty gap under the title | Leaf texture + fireflies, both pictures enlarged — OK |
| p17 Mossy Forest | A | Title card hid the summit; field-guide cards hit the footer | Summit moved right, explorer removed (wildlife is the hero), cards re-gridded — OK |

## Global checks
- Placeholder text ("pending", "coming soon", "placeholder"): 0 hits (pdftotext).
- Fonts: Lilita One, Bebas Neue, Nunito only — all embedded (pdffonts). A fallback serif in VD1 (bullet glyph) was removed.
- All text is live HTML/SVG text; no text inside images. No rotated text.
- Backgrounds: white/light on all activity pages; dark only on the cover.
- Answer keys generated from page data: `05_Editorial_Content/Pilot_Answer_Keys.json` (maze seed + solution path + fig cells; the 5 differences; seek counts; map answers).

## Known limits (honest)
- H01/H02 seek counts (1 calf, 3 buds, 5 butterflies; 1 trogon, 1 birdwing, 6 pitchers) come from the earlier art audit; recount once more before final.
- Rainforest/Mountain scenes and the explorer are vector art drawn in code. River, Mangrove and Ocean emblems are the existing Canva assets; full vector scenes for zones 3–5 are still to be drawn in full production.
