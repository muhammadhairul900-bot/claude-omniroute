# Vol. 3 "Rainforest Animals of Malaysia": design, illustration, activity and print audit (Edition 3.0 → 3.1)

Method: every page of the A4 PDF was rendered with `pdftoppm` (75 dpi for p1–34, 110 dpi for p35–50) and inspected by eye. The US Letter PDF was rendered at 40 dpi and measured. Doubtful art was checked by cropping the source PNGs in `art/canva/`. Measurements came from `pdfinfo`, `pdffonts`, `pdfimages -list` and small Python/PIL scripts (page margins, cream/non-white area, stroke-width proxy). The word search was checked programmatically with the book's own `extra_pages.GRID`. No project file was changed. Renders are in `/tmp/claude-0/-home-user-claude-omniroute/fa8dbf36-01fc-5205-be78-f47aa07e8b78/scratchpad/audit/`.

Local evidence is cited as file links: A4 = `books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf`, LTR = `.../Rainforest_Animals_of_Malaysia_Vol3_US_Letter.pdf`, code = `books/vol3_rainforest_animals/tools/*.py`.

Priority key: **High** = wrong content, broken layout or a print failure that a buyer will notice. **Medium** = quality or consistency. **Low** = polish.

---

## 1. Illustrations (p5–34, and art reused on p1, p35–46, p50)

### Takeaway
Most of the 30 line-art pieces are usable for ages 4–10. Two are factually wrong and must be regenerated: p22 "Great Argus" is a peacock, and p25 Wallace's flying frog has bat-like skin membranes. Two more should be regenerated for accuracy or legibility: p28 orchid mantis and p26 birdwing. About eight need clean-up edits, mainly hatching and texture that is too dense, background clutter, a few eraser artefacts, and four pieces drawn at roughly one third of the line weight of the rest. Resolution is fine: the effective resolution is 351–414 ppi on every animal page. The p13 gaur now has four legs.

### Cited Findings
**Resolution and technical facts**
- All 30 art images are embedded as 4-bit greyscale at 2400 px on the long edge. On the animal pages they are placed at **351–414 effective ppi**: 351 ppi for landscape art, 401–414 for portrait art (orangutan 414, tarsier 401, sun bear 407, dusky leaf monkey 402, flying fox 406). That is above 300 ppi, so blur is not an issue. On p1 the cover tiger is at 582 ppi; thumbnails on p36–50 are at 665–4762 ppi — [pdfimages -list, A4](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Source PNGs are 2400×~1500–2400 px, mode L, tagged 300 dpi — [art/canva/*.png](books/vol3_rainforest_animals/art/canva/)
- Only one animal page (p6, tapir) carries a colour reference picture in its Real Colours panel: `art/colour/malayan_tapir.png` is the only file in `art/colour/`. The other 29 panels hold dots only, leaving about 40% of the panel empty — [build_book.py `colour()`](books/vol3_rainforest_animals/tools/build_book.py); [A4 p6 vs p5, p7–34](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**Line weight (proxy = median horizontal run of dark pixels; px converted at the placed ppi; approximate)**
- Most art sits at about 9–16 px, which is **≈0.65–1.15 mm** printed. Examples: tiger 16 px ≈1.16 mm, hornbill 15 px ≈1.09 mm, sun bear 15 px.
- Four pieces are much thinner, at 5–6 px ≈ **0.32–0.38 mm**: dusky leaf monkey (p32), flying dragon (p31), large flying fox (p33) and black panther (p34). They also look visibly lighter on the page and in the p37 thumbnails — [art/canva measurements](books/vol3_rainforest_animals/art/canva/)
- For comparison, one practitioner guide gives ~1 mm (12 px at 300 dpi) as "standard kids' pages", 1.5–3 mm for "bold and easy", and 0.26 mm (0.75 pt) as the KDP print minimum. The same guide says "A 0.5 mm line is hard to see and easy to cross; a 2 mm line forgives a shaky hand" — [BookCoversLab](https://bookcoverslab.com/blog/how-to-make-bold-and-easy-coloring-pages)

**Per-animal ratings (what I saw in the art; page = A4 page)**

| p | Animal | Observation | Rating | Priority |
|---|---|---|---|---|
| 5 | Malayan tiger | Clean, bold, correct anatomy; large stripe shapes. Also used on p1, p36, p50. | Keep | – |
| 6 | Malayan tapir | Adult and striped calf are correct. A Rafflesia with ~60 tiny spot holes (≈1–2 mm) sits at the bottom right. Busy but optional. | Minor edit (enlarge or reduce the Rafflesia spots) | Low |
| 7 | Bornean orangutan | Mother and baby hanging; correct. Long-hair hatching is moderate. | Keep | – |
| 8 | Rhinoceros hornbill | Casque and bill plausible; tail band shown; berries and leaves clean. | Keep | – |
| 9 | Sun bear | Chest crescent shown. The tongue is a stiff straight "stick" into the hive. Bark hatching dense. | Minor edit (curve and shorten the tongue; thin out bark lines) | Low |
| 10 | Asian elephant | Adult and calf correct; large areas. | Keep | – |
| 11 | Proboscis monkey | Monkey correct (nose, pot belly, tail). Background is a dense mangrove and riverbank with hundreds of tiny tree-crown shapes and water ripples. Too busy for 4–6. | Minor edit (simplify the background, keep the river) | Medium |
| 12 | Clouded leopard | Good pose and large cloud spots. Eraser artefacts: white gaps break the whisker and muzzle lines, and a stray line below the mouth reads like a twig (seen on a crop of the source). | Minor edit (repair the broken lines, remove the stray line) | Low |
| 13 | Gaur | **Four legs (2 fore, 2 hind), white "socks" shown; the earlier extra leg is gone and no residue is visible.** The face looks rather like domestic cattle. | Keep | – |
| 14 | Siamang | Throat sac drawn as a perfect circle in front of the chest (balloon-like), but readable. Limbs correct. | Keep (optional: tuck the sac under the chin) | Low |
| 15 | White-handed gibbon | Correct; hands drawn plainly (could be outlined as white "gloves"). | Keep | – |
| 16 | Sunda slow loris | Four limbs gripping; eye rings clear. | Keep | – |
| 17 | Western tarsier | Correct proportions, eyes and long tail. | Keep | – |
| 18 | Sunda colugo | The patagium is drawn as thin lines from wrists to ankles rather than a full cape to the tail tip. The gliding animal is shown at ground level among plants. | Minor edit (draw the membrane to the tail; place on a tree trunk) | Low |
| 19 | Binturong | Anatomy fine. Very dense spiky fur hatching over the whole body (crop confirmed) leaves few clean colouring areas. | Minor edit (remove most fur hatching) | Medium |
| 20 | Sunda pangolin | Bipedal stance (real behaviour) beside a termite mound; ~100 small scale cells. Acceptable for 6–10, fiddly for 4–5. | Keep | Low |
| 21 | Lesser mouse-deer | Four thin legs, no antlers; correct. | Keep | – |
| 22 | Great argus | **It is a peacock:** crest fan, peacock body and an upright train covered in eye-spots. A real great argus has no upright crest fan, a blue bare head and very long secondary wing feathers with rows of ocelli. The same wrong art is reused on p38 and in the p48 key. | **Regenerate** | **High** |
| 23 | Blue-crowned hanging parrot | Hangs upside down (correct behaviour); feathers clean. | Keep | – |
| 24 | Reticulated python | Net pattern in large cells; good colouring value. | Keep | – |
| 25 | Wallace's flying frog | **Anatomical error:** large bat-like membranes run from the front feet back to the body and hind legs. The real frog has huge webbed feet plus small skin flaps, not a wing membrane. Crop confirmed. Reused on p37 (×7) and p36 (cut off). | **Regenerate** (or erase the membranes) | **High** |
| 26 | Rajah Brooke's birdwing | Generic symmetrical butterfly with broad rounded forewings and scalloped hindwings. It lacks the birdwing's long, pointed forewings and the green "tooth" band shapes, so a child colouring "emerald green" cannot find the bands. | Regenerate (accuracy) | Medium |
| 27 | Atlas moth | Stylised but recognisable; the "snake-head" wing tips and windows are shown. | Keep | – |
| 28 | Orchid mantis | The mantis merges into the orchid. Legs and abdomen are hard to count or trace (six legs cannot be confirmed), and the petal-shaped leg lobes the Wild Fact describes ("Its legs look like flower petals") are not drawn. | Regenerate | Medium |
| 29 | Malayan porcupine | Very dense quill and fur strokes (crop confirmed); quills are not closed shapes, so they cannot be coloured as bands. | Minor edit (fewer, larger closed quills) | Medium |
| 30 | Asian water monitor | Four limbs, forked tongue, spot pattern; good. | Keep | – |
| 31 | Flying dragon (Draco) | Anatomy acceptable, but thin lines (≈0.36 mm) and small spots. | Minor edit (thicken lines) | Medium |
| 32 | Dusky leaf monkey | Mother and baby correct; thin lines (≈0.32 mm). | Minor edit (thicken lines) | Medium |
| 33 | Large flying fox | Hanging by its feet, wings wrapped; correct. Thin lines (≈0.38 mm). | Minor edit (thicken lines) | Medium |
| 34 | Black panther | Drawn as a fully rosetted leopard: hundreds of 2–3 mm rosettes plus a lichen-textured rock (crop confirmed). Thin lines (≈0.36 mm). Too tiny for ages 4–6 and odd for an animal to be coloured "Black". | Minor edit (thicken; fewer, larger rosettes; plain rock) or regenerate | Medium |

- Cropping: nothing is cropped on the animal pages. The art is `object-fit: contain` inside a white box with 5 mm padding — [layout.py `.art`](books/vol3_rainforest_animals/tools/layout.py)
- Art reuse with the same problems: peacock on p38 and the p48 key; frog on p36 and p37; proboscis-monkey clutter is shrunk into the p46 certificate corner, where it becomes illegible — [A4 p36–48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Vol. 2's own art rule says: "Pure black outlines on white, one consistent medium-thick stroke, closed shapes, large colouring areas. No grey, shading, hatching…". Vol. 3's binturong, porcupine, black panther and proboscis background break this series rule — [vol2 DESIGN_SYSTEM.md](books/vol2_tropical_fruits/DESIGN_SYSTEM.md)

### Inferences
- Summary: **Regenerate 4** (great argus High, flying frog High, orchid mantis Medium, birdwing Medium). **Minor edit 11** (tapir, sun bear, proboscis, clouded leopard, colugo, binturong, porcupine, flying dragon, dusky leaf monkey, flying fox, black panther). **Keep 15.**
- Fix line weight in one pass: dilate the four thin images by ~2–3 px at source so all art sits at roughly 0.8–1.2 mm. This matches the "standard kids' pages" band in the cited guide and keeps the series look consistent.
- To serve ages 6–10 as well, detailed art (pangolin, python, atlas moth) can stay. The 4–5-year-old end needs fewer micro-shapes, so the edits above should target texture, not subject.

### Gaps
- The stroke widths are a pixel-run proxy, not a vector measurement. Confirm by printing one page of each group and measuring with a ruler or loupe.
- I did not compare each drawing against reference photos beyond the obvious features listed. A zoologist's check of the birdwing, Draco and colugo membranes would be prudent.

---

## 2. Animal page template (p5–34)

### Takeaway
The template is clear and consistent in hierarchy: number tag, title, Malay and scientific names, Home/Eats/Awake, mini-map, art, Wild Facts, Real Colours, trace line, footer. Scientific names are italic. The main weaknesses are small body text for the age range (10.6 pt facts, 9.5–9.8 pt info and tip, 8–8.5 pt map caption and footer). The bottom margin is ~10.5 mm and the content is tightly packed, and flex compression visibly shrinks the paw-print divider on several pages. The mini-map is legible but small. The Real Colours panel is mostly empty space.

### Cited Findings
- Page box: A4 210×297 mm with padding 11 mm top, 13 mm sides and 9 mm bottom. Title 33 pt, or 30/27 pt for long names, Baloo 2 ExtraBold. Malay/scientific line 12.5 pt; Home/Eats/Awake 9.8 pt grey (#5E5E57); Wild Facts 10.6 pt / 1.24 line-height; tip 9.5 pt; colour labels 9.5 pt; map label 8 pt; map caption 8.5 pt; footer 8.5 pt; mini-map 34×22 mm — [layout.py CSS](books/vol3_rainforest_animals/tools/layout.py)
- Measured printed content margins on the A4 animal pages: left 12.9 mm, top 10.8 mm, right 12.5 mm, bottom 10.5 mm. That is ≥10 mm, but only 0.5 mm of headroom at the bottom (footer) — [A4 render measurement](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- The US Letter edition scales each A4 page by 0.941 and centres it. Measured margins are 21.0 mm left/right and 10.2 mm top/bottom, and every type size shrinks 6% (facts ≈10.0 pt, footer and map caption ≈8.0 pt) — [to_letter.py](books/vol3_rainforest_animals/tools/to_letter.py); [LTR render measurement](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_US_Letter.pdf)
- Scientific names render in Andika Italic (embedded) on every animal page; "Draco spp." is italicised including "spp." (convention puts spp. in roman) — [A4 p31](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [pdffonts p5](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- **Flex compression symptom:** the paw-print divider (`.trail`, fixed 13 px high, `preserveAspectRatio meet`) renders visibly narrower and smaller on p7, p16, p17, p32, p33 and p40 (and slightly on p9). This shows the column is over-full and the flex layout is shrinking items. On p7 and p11 the Home/Eats line wraps to a second line. On p23 the two-line title "BLUE-CROWNED HANGING PARROT" pushes the header down — [A4 p7, p11, p16, p17, p23, p32, p33](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [layout.py `.trail`](books/vol3_rainforest_animals/tools/layout.py)
- WHERE I LIVE map: 34×22 mm with real outlines, teal fill. The caption "Peninsula, Sabah & Sarawak" wraps to two lines at 8.5 pt on 19 pages. The Peninsula/Borneo shapes read clearly at print size. Brunei and Singapore are not marked at this size (they are on the p4 large map) — [A4 p8 etc.](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Real Colours panel: 2–4 dots of 15 pt with 9.5 pt labels, centred vertically in a 47 mm-tall panel. With 2 colours (p14, p17, p20, p21, p24, p26, p28, p30, p33) the panel is mostly empty sand fill. Only p6 has a colour reference image — [A4 p5–34](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Trace-the-name guide: dashed outline letters on a three-line guide (top, dashed midline, baseline), font size 60/50/40 by name length. Rendered heights look appropriate. On the longest names ("Blue-crowned Hanging Parrot", "Rajah Brooke's Birdwing") the traced letters fill the full width and become small. The trace text is outlined with a stroke-dasharray, which Chromium embeds as a Type 3 font — [layout.py `guide_svg`](books/vol3_rainforest_animals/tools/layout.py); [pdffonts](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Wild Facts panels: the tip sits at the panel bottom (`margin-top:auto`), leaving a visible gap when facts are short (p9, p13, p19, p20, p24, p26, p29, p33). No text overflow or collision was seen on any animal page — [A4 p5–34](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Footer: "Colour · Learn · Protect" left, series line and page number right, 8.5 pt. Vol. 1 and 2 use "Colour · Learn · Explore" — [A4](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [Vol 2 DESIGN_SYSTEM.md](books/vol2_tropical_fruits/DESIGN_SYSTEM.md)
- Best practice: for new readers, set text "large (14 to 24 point depending on the typeface and age of the reader) and with very generous leading (4 to 6 points)… Avoid all cap settings" — [Strizver, Fonts.com "Typography for Children"](https://www.fonts.com/content/learning/fyti/situational-typography/typography-for-children)
- Best practice: in children aged 7–9, sentences with Arial at **5.0 mm x-height were verified 9% faster** than at 4.2 mm. Reading age measured 4 months higher when the test's type stayed at 3.3 mm x-height instead of shrinking — [Wilkins et al. 2009, J. Research in Reading 32(4)](https://repository.essex.ac.uk/1476/)

### Inferences
- **Medium:** the 10.6 pt facts are adult-read-aloud size. For independent reading by 6–8-year-olds, raise facts to ≥12 pt and info/tip to ≥11 pt. That needs vertical space, which can come from (a) shrinking the Real Colours card width or merging it into a horizontal colour strip under the art, and (b) dropping the paw-print divider row on animal pages.
- **Medium:** fix the flex compression by giving `.trail` `flex: none` and reserving header height. Otherwise the divider will keep changing size from page to page.
- **Medium:** the all-caps titles (33 pt) are fine as display type. The 8 pt all-caps "WHERE I LIVE" label is small; consider 9–10 pt sentence case.
- **Low:** use the empty Real Colours space for a small "Size: as long as a…" or "Status: Endangered" badge, or the colour thumbnail if all 30 colour references get made. Otherwise remove the tapir thumbnail for consistency.
- **Low:** the bottom margin is 10.5 mm on A4. Raise the bottom padding to ≥12 mm so the footer stays clear of printers' unprintable areas, which are often ~3–5 mm, but larger on some home inkjets.
- **Low:** render "Draco spp." with "spp." in roman.

### Gaps
- The minimum unprintable margin varies by home printer. I found no single authoritative figure, so ≥10 mm is used as the brief's own threshold.

---

## 3. Activities p35–48: answers, function and weakest activity

### Takeaway
**Every answer in the key (p48) is correct.** I checked footprints, Malay names, counts, Where Do I Live against `range`, word search programmatically, hidden animals and quiz page references. The serious problems are layout bugs, not answers:
- **p36 Colour Challenge overflows the page:** the third row (sun bear, flying frog) is cut off and runs into the footer.
- **p39 word-search grid runs edge to edge (0 mm margin)** and has no "down" words although the instructions promise them.
- **p38 is not a hidden-object puzzle,** and it shows the peacock.
- **p46 certificate art collides with the signature labels.**

p38 is the weakest activity and the best candidate to become a simple food-chain page.

### Cited Findings
**p35 Footprints:** prints are 1 = four round toes + pad (tiger), 2 = round print with nails (elephant), 3 = three-toed bird track (hornbill), 4 = three-toed hoof print (tapir), 5 = cloven hoof (mouse-deer), 6 = five toes with claws (sun bear). Key "1–D · 2–F · 3–E · 4–A · 5–C · 6–B" is **correct**. Note: a hornbill footprint is not a typical wild sign, since hornbills rarely walk on the ground. Low priority — [A4 p35, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p36 Colour Challenge (High):** the code places six cards in a 2×3 grid (tiger, hornbill, parrot, birdwing, sun bear, flying frog). The rendered page shows only two full rows. The third row is cut off at the page bottom, the footer text is hidden behind it, and the measured bottom margin is **0 mm**. Text extraction finds only four labels. Cause: the image elements expand the `minmax(0,1fr)` rows. There is no answer key entry (none is needed) — [extra_pages.py `p36`](books/vol3_rainforest_animals/tools/extra_pages.py); [A4 p36](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p37 Count:** printed counts are atlas moth 5, flying frog 7 (wrapped as 6+1), mouse-deer 4, orchid mantis 6, flying fox 8 (wrapped 6+2). Bonus 4 mouse-deer × 4 legs = 16. The key "5 · 7 · 4 · 6 · 8 · Bonus 16" is **correct** and matches `COUNTS`. Usability issues:
- The wrapped rows of 7 and 8 are harder for 4-year-olds to count.
- The thumbnails (21×19 mm) are full scenes with background plants, so the "pictures" contain several animals and plants each.
- The flying-fox thumbnails are faint because of the thin line art.
— [A4 p37, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [extra_pages.py `COUNTS`](books/vol3_rainforest_animals/tools/extra_pages.py)

**p38 Hidden animals (High / weakest):** ten complete, uncovered thumbnails are placed in a 4×3 cell layout. 75 outline leaves are then scattered, and the code explicitly keeps leaves away from the animals (`if hypot(...) < z*0.45: continue`). As a result nothing is hidden: each animal is plainly visible at a glance. Several leaves spill outside the frame border at the top and sides. The "Great Argus" thumbnail is the peacock. The list matches the 10 pictures, and the p48 key circles all 10 correctly — [extra_pages.py `hidden_scene`](books/vol3_rainforest_animals/tools/extra_pages.py); [A4 p38, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p39 Word search (High for layout):**
- All 12 words occur **exactly once** in the grid (programmatic 8-direction check): TIGER, TAPIR, ORANGUTAN, HORNBILL, ELEPHANT, SIAMANG, PANGOLIN, KANCIL, TARSIER, PYTHON, COLUGO, BINTURONG. The p48 key circles them correctly.
- **All 12 are placed across, none down**, while the instruction says "They go across → or down ↓". The generator picks a random direction, but this seed produced only across placements.
- The grid box is `height:100%; aspect-ratio:1`, which makes it wider than the text column. It renders from the page edge to the page edge: measured **0 mm left/right margin on A4 and 8.9 mm on US Letter**. Home printers will clip the outer letter columns.
- Letters are Andika Bold, about 9 mm cells; readable.
— [extra_pages.py `make_grid`, `p39`](books/vol3_rainforest_animals/tools/extra_pages.py); [A4/LTR p39](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p40 Malay names:** pictures are 1 orangutan, 2 sun bear, 3 elephant, 4 pangolin, 5 mouse-deer, 6 flying fox, 7 hornbill. The key "1–C (Orang Utan) · 2–G (Beruang Madu) · 3–F (Gajah) · 4–E (Tenggiling) · 5–A (Kancil) · 6–B (Keluang) · 7–D (Enggang Badak)" is **correct** and matches `data/animals.py` `ms`. The paw divider is compressed on this page — [A4 p40, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [animals.py](books/vol3_rainforest_animals/data/animals.py)

**p41 Where Do I Live:** the key matches the `range` field for all 10 animals: proboscis borneo, tiger peninsula, sun bear both, orangutan borneo, siamang peninsula, tarsier borneo, python both, dusky leaf monkey peninsula, birdwing both, gaur peninsula. **Correct.** Layout: the three header map thumbnails overlap each other, with the middle one raised about 2 mm and overlapping its neighbours (Low) — [A4 p41, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [animals.py](books/vol3_rainforest_animals/data/animals.py)

**p42 Favourite animal:** a large drawing box plus five write-on lines about 10 mm apart. It repeats the p2 "draw yourself" format, and its learning content is low. The "Draw your favourite animal" tab overlaps the paw divider (Low) — [A4 p42](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p43 Rainforest layers:** the four layers are labelled correctly (emergent, canopy, understorey, forest floor). Issues:
- The trees are crude "lollipop" outlines.
- The rightmost canopy crosses the frame border.
- About 25 mm of empty space sits between the intro and the frame, and about 25 mm below.
- No list of which book animals belong in which layer is offered (an answer prompt for parents would help).
(Medium) — [A4 p43](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p44 Passport:** 30 stamp circles with names and page numbers 5–34, all page numbers **correct**. Two-line labels (Blue-crowned Hanging Parrot, Rajah Brooke's Birdwing) push their circles about 2 mm higher than the rest of the row (Low) — [A4 p44](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p45 Junior Ranger missions:** 10 clear, safe missions with tick boxes, about 14 pt text. Fine — [A4 p45](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p46 Certificate (High):**
- The corner art collides with the signature block: "Parent / teacher" overlaps the proboscis-monkey corner image, and the sun-bear corner sits under the "Date" line.
- The corner images show grey/white rectangles and the cluttered proboscis scene.
- The title "CERTIFICATE" is specified as `font-family="Baloo 2"` in SVG, but no Baloo2-ExtraBold is embedded on p46. The title falls back to Andika Bold, unlike every other heading. The unquoted family name in the SVG attribute is the likely cause.
- About 37 mm of blank space sits above the frame.
— [extra_pages.py `p46`](books/vol3_rainforest_animals/tools/extra_pages.py); [pdffonts p46](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p47 Quiz and p48 key:** quiz answers and page references were checked against the animal pages, and **all 10 are correct**:
1. tapir, p6 ("little watermelon")
2. Sabah and Sarawak, p11
3. blue-crowned hanging parrot, p23
4. binturong, p19
5. fingernails (keratin), p20
6. sun bear, p9
7. Rajah Brooke's birdwing, p26
8. siamang, p14
9. bright orange, p32
10. reticulated python, p24

The p48 key has about 60 mm of empty space under the hidden-animals and word-search panels (Low) — [A4 p6–32, p47, p48](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

**p4 count statement:** "19 animals live in both parts, 8 only in Peninsular Malaysia and 3 only in Sabah and Sarawak" matches `Counter(range)`: both 19, peninsula 8, borneo 3 — [animals.py](books/vol3_rainforest_animals/data/animals.py); [A4 p4](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)

### Inferences
- **Wrong answers found: none.** The defects are p36 (cut-off cards), p39 (instruction says "or down" but all words are across; grid outside the margins), p38 (not hidden; peacock) and p46 (collision and font fallback).
- **Weakest activity: p38 "Find the Hidden Animals".** It fails its own premise, reuses the wrong argus art, and a real hidden-object scene would need costly custom art. **Recommend replacing p38 with a simple food-chain page** (same page number, so the page count and the p48 key layout are kept). Four chains of 3 boxes use existing art, for example:
  - fig/fruit → hornbill
  - leaves → mouse-deer → tiger
  - insect → flying frog → python
  - ants/termites → pangolin

  The child draws arrows ("is eaten by"). Every link is supported by the book's own "Eats" fields: hornbill "figs and other fruit", tiger "deer, wild pigs…", pangolin "ants and termites", frog "insects", python "rats, birds and other animals" — [animals.py](books/vol3_rainforest_animals/data/animals.py). Check each predator link against a source before printing; for example, python eating frogs is plausible but needs a citation.
- **Alternative candidate:** p42 "Favourite animal" duplicates p2 and has the lowest learning value. If the owner wants to keep a seek-and-find, replace p42 instead and rebuild p38 later.
- p39: either regenerate the grid with a direction quota (for example 6 across + 6 down for ages 6–10) or change the instruction to "They go across →". Constrain the grid to the 184 mm text column (`width:100%; aspect-ratio:1; max-height`).
- p37: keep each row on one line (max 6 thumbnails, or smaller tiles) and use animal-only crops so 4-year-olds count animals, not scenes.

### Gaps
- Correctness of the food-chain links was not verified against external sources (outside my scope). The facts researchers should confirm them.

---

## 4. Print experience, ink, fonts, page sizes, file size

### Takeaway
The PDFs are technically sound: fonts embedded, true A4 and US Letter page sizes, about 7.7 MB each against Etsy's 20 MB limit. Ink use is not printer-friendly, though:
- every interior page is flooded with cream #FAF6EC;
- the Wild Facts and Real Colours panels are filled;
- the back cover is about 58% dark-green ink coverage.

The Vol. 2 design system explicitly chose a white background with "colour only in small accents", so Vol. 3 departs from the series standard.

### Cited Findings
- Page sizes: A4 594.96×841.92 pt; US Letter 612×792 pt; 50 pages each. Producer Skia/PDF (Chromium) — [pdfinfo A4/LTR](books/vol3_rainforest_animals/output/)
- Fonts: Andika (Regular, Bold, Italic) and Baloo 2 (Bold, ExtraBold) are all embedded and subset. The Type 3 "Andika" entries come from the dashed trace-the-name SVG text — [pdffonts](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- File sizes: A4 7,659,245 bytes; US Letter 7,671,210 bytes. Both are under the limit. For comparison, Vol. 1 Ed. 3.0 is 17,597,566 bytes and Vol. 2 A4 is 15,893,200 bytes — [ls -la](books/); Etsy: "The maximum size for each file is 20MB", with up to five files per listing — [Etsy Help: How to Manage Your Digital Listings](https://help.etsy.com/hc/en-us/articles/115015628347-How-to-Manage-Your-Digital-Listings)
- Measured area at 75 dpi:
  - **Animal pages:** about 35% of each page is the cream fill. About 60% of the page is non-white in total (cream + green LEAF #E3EBD3 / SAND #F1E7D0 panels + line work), so the filled panels add roughly 13–15% more tinted area.
  - **Activity pages:** cream covers 70–94% of p35, p37, p40, p41, p44, p45 and p47.
  - **Covers:** p50 back cover has a mean ink coverage of about **58%** (solid forest green #194A37). The p1 cover is about 21% (green 10 mm frame).
  — [A4 measurement](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [layout.py palette](books/vol3_rainforest_animals/tools/layout.py)
- The US Letter conversion paints the side strips the page's edge colour (cream inside, green on the cover), so the cream flood also applies to Letter — [to_letter.py](books/vol3_rainforest_animals/tools/to_letter.py)
- **The US Letter edition still says "print at 100% scale (actual size) on plain white A4 paper"** on p3 — [LTR p3 text](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_US_Letter.pdf)
- Vol. 2 design system: "US Letter 8.5 × 11 in, portrait, white background…" and "Colour (ink-light: colour only in small accents)" — [vol2 DESIGN_SYSTEM.md](books/vol2_tropical_fruits/DESIGN_SYSTEM.md)

### Inferences
- **High:** change the page background to white (#FFFFFF) on all interior pages (p2–49). Keep the cream only as a thin 1–2 mm rounded inner frame or not at all. This removes the light tint from 35–94% of every printed page.
- **Medium:** make the Wild Facts and Real Colours cards outline-only: a 1.6 px forest-green border and white fill. Keep identity through the green tab label (a small filled pill is fine), the gold number tag and the paw icons. Optionally use a 10% LEAF tint only in the tab.
- **Medium:** p50 back cover: make it white or cream with a green header band (≤15% area), or offer it as "screen-only"/optional. The p1 green frame is acceptable for a cover, but add a note on p3: "Pages 1 and 50 are covers; skip them to save ink."
- **High:** fix the US Letter p3 print note ("US Letter paper") and add "choose 'Actual size'/'100%', not 'Fit'".
- Keep the identity: forest green #194A37 for titles, lines and tabs; gold #E5A23C for number tags and bullets; teal only in the maps. These are small-area accents and print cheaply.
- Optional: ship a third file, "Ink-saver / black-only", within Etsy's 5-file limit.

### Gaps
- Actual ink cost per page (ml or $) was not measured. It depends on the printer. The percentages above are area and luminance proxies.

---

## 5. Sources page (p49)

### Takeaway
p49 gives an institutional list and says "our research file links every fact to its source", but the buyer never gets that file. The printed list also leaves out the most-used sources. Of the 90 cited fact URLs in `animals.py`, the most common domain is en.wikipedia.org (15), and Ecology Asia (5), LiveScience (3), Culture Trip, animalia.bio and others are not listed. No printed fact can be traced from the book itself.

### Cited Findings
- Printed p49 list: Smithsonian's National Zoo; San Diego, Denver, Cincinnati and Columbus Zoos; National Geographic; NHM London; Animal Diversity Web; Primate Info Net; WWF; MyBIS; NParks; "Peer-reviewed papers and university pages (listed in our research file)". Also: "Wild Facts were checked on 13 December 2026; our research file links every fact to its source" — [A4 p49](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- Domain count of the 90 fact sources in `data/animals.py`:
  - en.wikipedia.org 15
  - nationalgeographic.com 10
  - animaldiversity.org 6
  - ecologyasia.com 5
  - cincinnatizoo.org 4
  - nationalzoo.si.edu 4
  - primate.wisc.edu 4
  - nhm.ac.uk 4
  - livescience.com 3
  - 2 each: denverzoo, wwf.panda, nathab.com, columbuszoo, scienceworld.scholastic, nparks, adelaidezoo
  - 1 each: about 20 others, including theculturetrip.com, animalia.bio, guinnessworldrecords.com, mybis.gov.my

  Wikipedia, Ecology Asia, LiveScience, Culture Trip, Scholastic, Adelaide Zoo, Guinness and animalia.bio are absent from the printed list — [animals.py](books/vol3_rainforest_animals/data/animals.py)
- Each fact is stored as a `(text, url)` pair, so per-fact traceability already exists in the data — [animals.py](books/vol3_rainforest_animals/data/animals.py)

### Inferences
- **Medium:** make p49 truthful and traceable:
  1. Number every Wild Fact in the book (for example a tiny superscript "5a, 5b, 5c" = page + fact letter, or a 1–90 running number).
  2. On p49, or a new half-page, print a compact table "Page · Fact · Source (short name) · short URL or DOI".
  3. If space is short, print the short names plus one QR code or short link to a public "Sources" web page that lists all 90 URLs with access dates.

  Example row: `5a Tiger only in Peninsular Malaysia — MyBIS / WWF-Malaysia — https://… — accessed 13 Dec 2026`.
- Replace low-authority sources (Culture Trip, animalia.bio, Wikipedia) with primary or institutional ones wherever the facts audit allows, and list every domain actually used.
- Keep "Real Colours are suggestions" and the "in Malaysia" range caveat; both are good.

### Gaps
- Whether each URL still supports its fact is covered by the parallel facts audit (facts_animals_*.md), not here.

---

## 6. Commercial presentation: cover p1, back cover p50, series consistency

### Takeaway
The Vol. 3 cover breaks the series look. Vols 1 and 2 have saturated, fully illustrated colour covers: big decorative title, mascot (Vol. 2 "Manggi"), "VOL. 2" badge, ages badge, "Colour · Learn · Explore". Vol. 3 has a flat cream card with black-and-white line art in circles, a plain text "Vol. 3" line, a different tagline ("Protect") and no series logo. The p50 back cover is a dense green text block with no "what's inside" preview, no page count/format/age/print info and no logo. This is weaker than Vol. 2's back cover, which has a "What's inside" icon grid, benefits, "Digital product (PDF) · US Letter & A4" and social handle. The project's own storyboard planned a "Cover (full colour)".

### Cited Findings
- **Vol. 3 p1:** green 10 mm frame, cream card. Teal kicker "COLOURING & LEARNING BOOK · AGES 4–8"; title "Rainforest Animals of Malaysia" 46 pt Baloo; gold rule; three chips ("30 Real Animals", "True Wild Facts", "Puzzles & Quiz"); a 128 mm circle with black-and-white tiger line art; four small B/W animal discs. "Little Blooms by Legacy · Vol. 3" as plain 17 pt text, and "Colour · Learn · Protect". No colour illustration, no logo mark, no volume badge, no "printable PDF" or page count — [A4 p1](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf); [cover.py](books/vol3_rainforest_animals/tools/cover.py)
- **Vol. 3 p50:** solid green panel with the title, a 5-line blurb, three B/W discs (tiger, orangutan, hornbill), "Little Blooms by Legacy · Vol. 3" and "Also in the series: Flowers Coloring Book (Vol. 1) · Tropical Fruits of Malaysia (Vol. 2)". The US spelling "Coloring" sits beside the book's "Colouring". There is no age range, page count, file format, inside-page preview or logo — [A4 p50](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)
- **Vol. 1 Ed. 3.0 cover and back:** fully painted colour flowers. Title "Flowers Coloring Book – 30 Beautiful Flowers of Malaysia & the World". "AGES 6–8" badge, "Colour · Learn · Explore", "LITTLE BLOOMS BY LEGACY" at the bottom. The back cover has feature boxes ("Discover nature", "Learn & explore"…) — [Vol 1 PDF p1 and p50](books/Flowers_Coloring_Book_Vol1_Edition3.0_FINAL.pdf)
- **Vol. 2 cover and back:** painted colour scene with fruits and the mascot, "VOL. 2" circle badge top-right, "30 AMAZING MALAYSIAN FRUITS" tag, "BEST FOR AGES 4–8" badge, "Little Blooms by Legacy – NURTURE · INSPIRE · GROW" logo plaque, and a bottom feature strip. The back has "What's inside" icons, "Plus more fun activities" thumbnails, "Benefits for your child", "DIGITAL PRODUCT (PDF)… Instant download US Letter & A4" and a social handle — [Vol 2 A4 PDF p1 and p50](books/vol2_tropical_fruits/output/Tropical_Fruits_of_Malaysia_Vol2_A4.pdf)
- The Vol. 3 storyboard lists page 1 as "Cover (full colour)" — [STORYBOARD.md](books/vol3_rainforest_animals/STORYBOARD.md)
- Etsy: "The first photo will be the thumbnail for your listing", and the first listing photo "should be horizontal (landscape) or square" — [Etsy Help: How to Edit Your Listing Photos](https://help.etsy.com/hc/en-us/articles/360016260113-How-to-Edit-Your-Listing-Photos); [Etsy Help: Requirements and Best Practices for Images](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop)

### Inferences
- **High (cover p1):**
  - Commission or produce a full-colour painted cover in the Vol. 1 and 2 style: the tiger, orangutan and hornbill in coloured jungle, the bright title as the hero, and the coloured version of Tapi the tapir (the book's own mascot; today it is only a paw icon).
  - Reuse Vol. 2's elements: top-right "VOL. 3" circle badge, "BEST FOR AGES 4–8" badge (or "4–10" if the owner widens the range), and the "Little Blooms by Legacy" logo plaque at the bottom.
  - Add a bottom feature strip: 30 colouring pages · Wild Facts · Where I Live maps · Puzzles & Quiz · Certificate.
  - Use the series tagline "Colour · Learn · Explore", or brand "Protect" deliberately as Vol. 3's sub-line under the series tagline.
  - Keep the cream/forest/gold palette inside the colour illustration so the identity carries through.
- **High (back cover p50):** follow the Vol. 2 back-cover template:
  - "What's inside" with 4–6 thumbnails of real inside pages (an animal page, word search, map, passport, certificate);
  - "50 printable pages · Ages 4–8 (great to 10) · Instant PDF download · A4 + US Letter";
  - "Also in the series" with small cover thumbnails of Vol. 1 and 2, the logo and the social handle.

  Reduce the solid green so it prints affordably, or mark p50 as optional.
- **Etsy listing set (outside the PDF):** use a square first image with the colour cover plus "50 PAGES · PRINTABLE PDF · AGES 4–8" overlay text, followed by inside-page mockups (p5 tiger, p25 frog after fix, p39 word search, p44 passport, p46 certificate), a "what's inside" grid and an "A4 + US Letter" image.
- Fix the "Coloring" vs "Colouring" inconsistency on p50; Vol. 1's title is literally "Flowers Coloring Book", so quote it exactly or use "Flowers Colouring Book" consistently with the shop's chosen spelling.
- Ages: if the target becomes 4–10, update the p1 kicker and the listing. The content supports 6–10 through the word search, quiz, layers page and Wild Facts, as long as the type-size fixes in section 2 are made.

### Gaps
- I did not research live Etsy competitor listings for colouring-book cover conventions. That belongs to the Etsy research skill or another researcher. The "what buyers expect" points above rest on the Etsy Help image guidance plus the owner's own Vol. 2 template.

---

## 7. Best practice for ages 4–10 (line weight, type, activity difficulty)

### Takeaway
The evidence is thin but consistent:
- **Type:** children read larger type better, with large x-heights and infant (single-storey) a/g, at 14–24 pt for new readers. Vol. 3's Andika has infant letterforms, which is a good choice, but body text of 9.5–10.6 pt is below that range.
- **Line art:** practitioner guidance puts kids' outlines at about 1 mm and "bold and easy" at 1.5–3 mm, with closed shapes, minimal hatching and fingertip-sized minimum areas. Vol. 3's main art is at about 0.7–1.2 mm, but four pieces are at about 0.35 mm, and several have hatching or tiny cells.
- I found no authoritative standard for activity difficulty by age.

### Cited Findings
- Strizver (Fonts.com):
  - "Typefaces with larger x-heights are generally easier to read… especially true for children."
  - "For very young readers, select designs with one-story 'a's and 'g's (also called infant characters)."
  - "set the text large (14 to 24 point depending on the typeface and age of the reader) and with very generous leading (4 to 6 points)"
  - "Avoid all cap settings"
  - "Keep line lengths short"
  — [Typography for Children](https://www.fonts.com/content/learning/fyti/situational-typography/typography-for-children)
- Wilkins, Cleave, Grayson & Wilson (2009), peer-reviewed: in children aged 7–9, sentences with Arial at 5.0 mm x-height were verified 9% faster than at 4.2 mm. Holding type at 3.3 mm x-height raised measured reading age by 4 months. "the size and design of the typeface in textual material for children aged 7–9 may impair speed of reading and comprehension" — [Essex Research Repository / J. Research in Reading 32(4):402–412](https://repository.essex.ac.uk/1476/)
- BookCoversLab (commercial KDP tool vendor; practitioner, not academic):
  - ~1 mm (12 px at 300 dpi) for "standard kids' pages";
  - 1.5–3 mm for bold and easy;
  - smallest colouring area "about a fingertip or larger";
  - "One clear subject, simple background";
  - KDP minimum line 0.75 pt (0.26 mm);
  - avoid prompt words like "intricate, detailed… texture, fur detail";
  - "Clean to pure black and white first, then thicken."
  — [How to Make Bold and Easy Coloring Pages](https://bookcoverslab.com/blog/how-to-make-bold-and-easy-coloring-pages)
- Etsy digital file limit, 20 MB per file and up to 5 files — [Etsy Help](https://help.etsy.com/hc/en-us/articles/115015628347-How-to-Manage-Your-Digital-Listings)

### Inferences
- Applying the sources to Vol. 3:
  - Keep Andika, which has infant a/g.
  - Raise Wild Facts to about 12–14 pt and the info lines to ≥11 pt. Andika at 12 pt has an x-height of roughly 2.6 mm (estimate), still below the 3.3–5 mm the Wilkins study tested, so 14 pt would be closer.
  - Avoid 8 pt all-caps labels.
  - Bring every illustration to about 0.8–1.2 mm outlines, remove hatching and enlarge cells below fingertip size: black panther rosettes, Rafflesia spots, binturong and porcupine strokes, proboscis background.
- Activity difficulty is graded sensibly: footprints/match/count for 4–6; word search/quiz/layers for 6–10. A 12×12 across-only grid is right for 4–7, and adding down words suits 7–10.

### Gaps
- No academic or educator standard for colouring line thickness by age was found. The figures come from practitioner/vendor sources and should be treated as rules of thumb.
- Further academic sources found in search but not opened: Grade-1 font-size study (McNeese, 14–18 pt) and a 5–11-year-old font-size study. They are not cited because I did not read them.

---

### Consolidated Edition 3.1 fix list (ranked)

**High**
1. Regenerate p22 great argus (also p38 thumbnail and p48 key).
2. Regenerate or fix p25 flying frog (no membranes; also p36 and p37).
3. Fix p36 overflow (show all 6 cards inside the margins).
4. Constrain the p39 grid to the margins and make the instruction match the placement (add down words or say "across").
5. Fix the p46 corner-art collision and the CERTIFICATE font fallback (quote `'Baloo 2'`).
6. White interior background.
7. US Letter p3 says "A4 paper".
8. Full-colour series-consistent cover.
9. Informative back cover.

**Medium**
1. Replace p38 with a food-chain page.
2. Thicken p31–34 line art.
3. Clean up dense art (binturong, porcupine, proboscis background, black panther).
4. Regenerate orchid mantis and birdwing.
5. Outline-only info panels.
6. Larger body type.
7. Fix flex compression of the divider.
8. Traceable numbered sources on p49.
9. Tidy p43 layout.

**Low**
1. p41 header thumbnails overlap.
2. p44 circle alignment.
3. p42 tab overlap.
4. p48 empty space.
5. "Draco spp." roman.
6. Clouded leopard artefacts.
7. Tapir-only colour thumbnail (make all 30 or remove).
8. "Coloring/Colouring" on p50.
9. Tagline consistency ("Protect" vs "Explore").
