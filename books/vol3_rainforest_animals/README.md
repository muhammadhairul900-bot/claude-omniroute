# Vol. 3: Rainforest Animals of Malaysia (colouring book, A4)

- `data/animals.py`: 30 animals (names, range, habitat, colours, art brief, facts + sources).
- `art/CANVA_PROMPTS.md`: line-art prompts. Upload PNGs to `art/canva/<slug>.png`.
- `tools/layout.py`: design system + animal page template. `tools/build_pilot.py` builds the pilot.
- Render: `python3 tools/build_pilot.py && node tools/render.js build/pilot.html output/Vol3_Rainforest_Animals_Pilot_A4.pdf build/prev`
- Fonts: Baloo 2 + Andika (OFL), in `fonts/`.
