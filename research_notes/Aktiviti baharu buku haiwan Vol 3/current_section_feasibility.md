# Vol. 3 activity section p35–p48: current inventory and feasibility of a brand-new replacement

Method: I read `tools/extra_pages.py` (574 lines), `tools/layout.py`, `tools/build_book.py`, `tools/to_letter.py`, `tools/clean_art.py`, `data/animals.py` and the earlier audit. I rendered p2–4 and p35–50 of `output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf` (built 14 Dec 2026 14:04, Edition 3.1) at 50 dpi and looked at every page. I made a contact sheet of all 30 drawings and ran PIL/scipy/skimage prototypes for silhouettes, isolated line art, symmetry halves, dot-to-dot, grid overlay and zoom crops. No project file was changed. Scratch files are in `/tmp/claude-0/-home-user-claude-omniroute/fa8dbf36-01fc-5205-be78-f47aa07e8b78/scratchpad/act/`: page renders `p-NN.png` and `sheet0–4.png`, `contact.png`, prototypes in `proto/`, scripts `proto.py` and `iso.py`.

All sources are local, so I cite them as paths. `EP` = `books/vol3_rainforest_animals/tools/extra_pages.py`. `A4` = `books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf`. `SCR` = the scratchpad folder above.

---

## 1. What each current page p35–p48 is, what it uses, its weaknesses and what depends on it

### Takeaway
The 3.1 section works and its answers are correct (earlier audit), but it is plain and mostly text or grid-based. Four pages reuse full-scene art at thumbnail size (p36, p37, p38, p40). Two pages repeat other pages or have low value (p42 repeats p2; p47 is a text-only quiz). The footprint icons (p35) and the layer trees (p43) are crude hand-coded SVG. A replacement must keep five links in other pages in step: the p3 instructions, the p44 passport mentioned on p3, the p45/p46 wording, the p48 key and the p50 "What's inside?" cards. The p49 glossary and sources do not depend on p35–48.

### Cited Findings

**Page by page (code location → render observation)**

| Page | Activity | Code / data | Assets used | Weaknesses seen in the 3.1 render |
|---|---|---|---|---|
| 35 | Whose Footprint? Draw lines from 6 prints to 6 names | `p35()` EP:192–195, `match_page()` EP:171–186, `foot_svg()` EP:151–168, `FEET` EP:189 | Hand-coded SVG prints (no art); seeded shuffle `random.Random(4)` | Prints are crude geometric icons (two lollipop "hooves", plain circles). A hornbill print is not a realistic wild sign (earlier audit). The right half of the page is mostly empty white. |
| 36 | Animal Colour Challenge: colour 6 animals in their Real Colours, then tick | `p36()` EP:201–211, `COLOUR6` EP:198 | 6 full-scene line arts + `colours` hex dots from `data/animals.py` | Now fits (3.1 fixed the overflow). It still repeats the colouring pages at a small size, and the frog art still has the wrong wing membranes (see §3). |
| 37 | Count the animals (5 rows) + bonus: legs | `p37()` EP:217–227, `COUNTS` EP:214 | Full-scene thumbnails repeated 4–8 times | Thumbnails are whole scenes with leaves, about 17–27 mm wide, so they are hard to count. Flying frog and flying fox look grey and busy. Low-effort layout. |
| 38 | Rainforest Food Chains: draw "is eaten by" arrows | `p38()` EP:294–301, `CHAINS` EP:267–271, `food_box`/`gap`/`chain_row` EP:274–291 | Full-scene thumbnails; word boxes for the food | Chains are only 1–2 links long. Scenes are cluttered at about 46×36 mm. Dead code is left behind: `HIDDEN` and `hidden_scene()` EP:230–263 are no longer used. |
| 39 | Word search, 12×12, 12 words across/down | `p39()` EP:349–355, `make_grid()` EP:308–329 (seed 21, alternating A/D at EP:314), `grid_svg()` EP:335–346, `WORDS` EP:304 | Pure SVG text | Works and fits the margins. Generic. The word list is English plus KANCIL. |
| 40 | Match the Malay Names: 7 lines | `p40()` EP:361–364, `M40` EP:358 | Full-scene thumbnails (44 mm) + `ms` field | Small cluttered scenes. Same mechanic as p35, so two of 14 pages are "draw a line". |
| 41 | Where Do I Live? Tick peninsula / Borneo / both | `p41()` EP:371–383, `WHERE41` EP:367–368, `map_svg()` from `layout.py` | Mini-map SVGs, `range` field | Text table. The header maps still touch or overlap slightly. Low visual appeal. |
| 42 | My Favourite Animal: draw box + 5 lines | `p42()` EP:387–391 | none | Repeats p2 ("Draw yourself…"). Low learning value. |
| 43 | Design Your Own Rainforest (4 layers) | `p43()` EP:394–410 | SVG lollipop trees | The trees look like crude lollipops, and most of each layer is empty. The idea is good but the drawing is weak. |
| 44 | Rainforest Passport: 30 stamp circles | `p44()` EP:413–419 | data only | Fine. Referenced by p3, p45 and p46. |
| 45 | Junior Ranger Mission: 10 tick boxes | `p45()` EP:428–433, `MISSION` EP:422–425 | text | Fine, but text only. |
| 46 | Certificate | `p46()` EP:436–454 | 4 corner arts (hornbill, tapir, sun bear, proboscis) | Fine in 3.1. The wording "has met all 30 rainforest animals" ties it to the passport. |
| 47 | Rainforest Quiz: 10 written questions | `p47()` EP:469–474, `QUIZ` EP:457–466 | text | Text only. Every answer needs writing, which is hard for ages 4–6. |
| 48 | Answer Key | `p48(key35, key40)` EP:477–499 | `FEET`, `M40`, `COUNTS`, `WHERE41`, `CHAINS`, `grid_svg(solved=True)`, `QUIZ`, `PAGE_OF` | Hard-wired to page numbers and constants. The block titles name pages ("Page 35 · Footprints" and so on). |

Renders: `SCR/sheet0.png` (p2–4, p35), `sheet1` (p36–39), `sheet2` (p40–43), `sheet3` (p44–47), `sheet4` (p48–50).

**Dependencies outside p35–48**
- **p3** `p3()` EP:89–107. Step 6 says "Stamp your Rainforest Passport on page 44" (EP:95). The grown-ups box says "Pages 35–47 are activities, with answers on page 48" (EP:102). Both are hard-coded strings.
- **p48** takes the keys returned by `p35()` and `p40()` through `build()` EP:558–562 and reads every activity constant.
- **p49** `p49()` EP:508–527. `GLOSSARY` EP:502–506 has no links to activity pages. Words like "Canopy" match p43 but are not referenced by page number. Nothing needs changing unless new glossary terms are wanted.
- **p50** `p50()` EP:530–555. The "What's inside?" cards name "Puzzles & food chains: Footprints, word search, counting, quiz", "Passport & missions: Stamp 30 animals, finish 10 ranger missions" and "Certificate: Become a Junior Rainforest Ranger" (EP:534–536). These must be rewritten to match any new section.
- Inside the section: p45 mission 10 says "Complete your Rainforest Passport" (EP:425), and the p46 certificate text says the child "has met all 30 rainforest animals" (EP:448).
- **Build guard:** `build_book.py` line 21 asserts that the pages are exactly 1–50. `build()` must keep returning keys 2–4 and 35–50.
- **Page numbering:** `PAGE_OF` EP:20 maps animal pages as n+4 (5–34). The quiz key and the passport use it.

### Inferences
- If the replacement keeps p44 Passport, p45 Missions and p46 Certificate (they are cheap, popular, and linked to p3/p50), the parts that actually need replacing are p35–43 and p47 (10 pages), plus p48 regenerated. Replacing all 14 pages means rewriting the p3 and p50 strings and the p45/p46 wording.
- p48 should be generated from per-activity `key()` functions, not hand-placed blocks. Then any new activity mix keeps a correct key automatically.

### Gaps
- I did not re-verify the facts behind the food-chain links. The earlier audit and the code comment at EP:266 say they come from p49 sources.

---

## 2. Technical capabilities that exist or can be built cheaply

### Takeaway
The environment has numpy 2.5.3, scipy 1.18.1, scikit-image 0.26.0 and Pillow 13.0.0. It has no OpenCV, no potrace, and no Python Playwright (the PDF is rendered elsewhere, by `render.js` according to `layout.py` line 1). With these tools, **isolated line art, silhouettes, half-images, grids and zoom crops are cheap and look good**. Automatic dot-to-dot is usable only for simple outline animals. Mazes, word searches, crosswords, cut-out cards and board paths are pure SVG/HTML work.

### Cited Findings
- **Existing reusable pieces:** `match_page()` EP:171 (generic line-matching with a seeded shuffle that returns a key); `make_grid()`/`grid_svg()` EP:308–346 (word search with a solved overlay); `map_svg()`, `trail_svg`, `PAW`, `LENS`, `BRUSH` icons and the `MAP_W/MY_PEN/MY_BOR/OTHER` map paths in `tools/layout.py`; `big_map()` EP:110–126 (labelled Malaysia map); `pic()`/`art()` EP:23–33 (thumbnail with a fallback for pending art); `tapi_says()` EP:71–75 (mascot speech bubble, which falls back to a paw because no `tapi_mascot` art exists); `.box/.tab/.num/.tick/.wb/.line` CSS EP:36–55. `build_book.py` already converts art to grey JPEG and thickens 4 thin drawings with `MinFilter(5)` (lines 26–41). Derived PNGs (silhouettes and so on) could be pre-made into `build/` and go through the same path.
- **Silhouette (prototype `SCR/proto.py` → `proto/S_sil.png`):** threshold below 140 → `binary_closing(2)` → `binary_fill_holes` → keep the largest component. Results:
  - Very clean, recognisable silhouettes for **atlas moth, Rajah Brooke's birdwing, colugo and sunda pangolin**.
  - The flying fox keeps its branch and leaves.
  - Tiger, tarsier and flying frog merge with the foliage they touch (tiger + monstera leaves form one blob; frog + leaf).
  - The largest component held 66–83% of the filled area, so a share below about 0.8 is a useful automatic warning that foliage is attached.
- **Isolated line art (prototype `SCR/iso.py` → `proto/S_iso.png`):** add `binary_opening(6)` to the mask to cut thin stems, dilate the mask by 3 px, then keep only the original pixels inside it. This produced clean, background-free line art of the **moth, birdwing, colugo and pangolin**, good enough to print. The flying fox still kept the branch with two leaves, so it needs a manual erase rectangle. This is the key enabler for every activity below: animal-only art without the leafy scene.
- **Symmetry halves (`proto/S_half.png`):** best-axis mirror IoU scores were atlas moth 0.55, birdwing 0.40, slow loris 0.14, tarsier 0.12, colugo 0.08 (prototype output). Only the moth and the birdwing are truly symmetric. Cut on the raw art, the half keeps asymmetric leaves. Cut on isolated art (moth in `S_iso.png`), it gives a clean "draw the other half" page.
- **Dot-to-dot:**
  - `approximate_polygon` on the outline (`proto/S_dot.png`) gave bad results: dots bunch at fur and leaf detail and leave large gaps elsewhere, and leaves get included.
  - Equal-arc-length sampling of 40 points on an isolated silhouette (`S_iso.png`) gives evenly spaced, readable dots. The moth and birdwing butterfly shapes are recognisable. The colugo and pangolin come out only as a vague blob, because outline-only dots lose all inner features.
  - Point 1 lands wherever the contour starts, and in tight spots the number labels can collide.
- **Grid copy:** `proto/grid_tarsier.png`. A 6×6 teal grid drawn over the art is trivial. The child copies into an empty grid of the same size.
- **Zoom crops** (`proto/S_zoom.png`): tiger face, hornbill casque and eye, pangolin scales and tarsier eyes are all distinctive at about 20–30% crops of the 2400 px originals. There is plenty of resolution (2400 px source, about 350–400 ppi on the animal pages per the earlier audit).
- **US Letter:** `to_letter.py` scales each A4 page uniformly by min(612/595, 792/842) ≈ 0.94 and centres it (lines 54–59). Small dot numbers and thin maze walls shrink by about 6%, so they should be sized with that margin in mind. No separate layout is needed.

### Inferences (effort to build *and verify automatically*)

| Activity type | How | Auto-verification | Effort |
|---|---|---|---|
| Shadow match (silhouette ↔ animal or name) | iso mask → black fill; reuse `match_page` | Answer key from the shuffle; mask-share check (≥0.8) flags bad silhouettes | **Easy** for 6–8 good animals |
| Draw the other half (symmetry) | isolated art, crop at the bbox centre | Mirror IoU score ≥0.4 as a gate | **Easy**, but only moth and birdwing qualify (others are not symmetric) |
| Grid copy drawing | isolated simple art + 2 SVG grids | none needed (no answer) | **Easy** |
| Zoom / "Whose eyes? Whose pattern?" | hand-chosen crop boxes (data list) | key from the list; render check by eye | **Easy–medium** (boxes must be chosen by hand) |
| Maze (grid maze, animal start → food or home end) | recursive backtracker in SVG; solution by BFS | BFS proves exactly one solution; draw the solved path on p48 | **Easy–medium** |
| Word search | exists (EP:308–346) | existing 8-direction check (earlier audit) | **Easy** (reuse; can add a Malay-names version) |
| Crossword (picture clues) | small placement search over animal names; grid SVG | programmatic crossing check; key = filled grid | **Medium** (layout search + numbering) |
| Dot-to-dot | arc-length dots on isolated silhouette, plus faint interior line art | can check spacing and min label distance | **Medium** for moth or butterfly; **hard** to make good for furry animals (inner features lost) |
| Cut-out cards (memory/snap, fact cards) | CSS grid of 3×4 cards with dashed cut lines, isolated art | none needed | **Easy**, but cut-outs remove pages from the book (a product decision) |
| Board game (path of numbered squares) | SVG path along a Bézier with squares and animal "events" | none (no key) | **Medium** (path layout, legible events) |
| Map activities (stickers or "draw where I live") | existing `big_map()`/`map_svg()` | key from `range` | **Easy** |
| Spot the difference | isolated art + programmatic edits (erase a mask region, add or remove a spot) | diff mask gives circles for p48 automatically | **Medium–hard** (edits must look natural; needs art judgement) |

### Gaps
- I did not test rendering in Chromium (Python Playwright is absent here, and I did not run `render.js`). SVG `mix-blend-mode` with pre-made PNG silhouettes is assumed to behave like the current `<image>` use on p46 (EP:438).
- I made no maze or crossword prototype. The estimates come from the algorithms being standard, not from a built result.

---

## 3. Which of the 30 drawings suit which activity

### Takeaway
Most of the 30 drawings are **full scenes** with leaves, branches, rocks or water (`SCR/contact.png`). Only animals drawn mostly in the open isolate cleanly. Best candidates:
- **Silhouettes:** atlas moth, Rajah Brooke's birdwing, colugo, sunda pangolin, plus the flying fox after a manual branch erase. Likely also gaur, lesser mouse-deer, porcupine, elephant, hornbill and white-handed gibbon, after per-animal checks.
- **Symmetry:** moth and birdwing only.
- **Grid copy:** moth, birdwing, colugo, flying fox, tarsier head.
- **Zoom:** tiger, clouded leopard, tarsier, slow loris, hornbill, pangolin, python, porcupine, tapir calf.

Two drawings are still flawed and should not be featured: great argus (peacock-style fan) and flying frog (bat-like membranes).

### Cited Findings
- Contact sheet (`SCR/contact.png`, all 2400 px on the long edge, mode L, ink cover 5.8–20.8%):
  - Near-isolated: atlas moth, Rajah Brooke's birdwing, colugo, large flying fox (branch), orchid mantis (sits on a big flower, so the flower dominates).
  - Heavy scene: proboscis monkey (river and forest), tapir (plants and Rafflesia), tiger (monsteras), black panther (on a rock), sun bear (tree trunk), siamang/gibbon/orangutan/dusky leaf monkey (branches), tarsier and slow loris (vertical branch), clouded leopard (branch), python (log), water monitor (stones).
- Silhouette and isolation results are as in §2 (`proto/S_sil.png`, `proto/S_iso.png`). Tiger, tarsier and frog failed automatically because foliage touches the body.
- Thin-line art: `build_book.py` line 26 lists flying dragon, dusky leaf monkey, large flying fox and black panther as thin and thickens them. Thin lines make weaker silhouettes and dot sources. The flying dragon and dusky leaf monkey have only 5.8–6.0% ink (prototype stats).
- Art defects: the contact sheet still shows `great_argus.png` with an upright eye-spot fan, and `wallaces_flying_frog.png` with large membranes. Both files are dated 14 Dec 05:18 and remain the art flagged as **Regenerate** in the earlier audit (audit lines 48 and 51).
- Front-facing faces for "zoom" or "whose eyes": tarsier, slow loris, colugo, tiger, sun bear, binturong and the flying fox (upside-down face) have large clear eyes (contact sheet, `proto/S_zoom.png`).

### Inferences
- Plan for a **semi-manual asset step**: a small `ISOLATE` table per slug (opening iterations, optional erase rectangles, keep-component seed point) that writes `build/iso/<slug>.png` and `build/sil/<slug>.png`, plus a contact-sheet check. This is about half a day. It unlocks shadow match, counting with clean icons (fixes p37), cleaner p38/p40 thumbnails, grid copy and cut-out cards.
- Hand-clean (erase rectangles) is realistic for about 10–12 animals. Full-scene animals hugging trees (sun bear, tarsier, slow loris, gibbons) would need a lot of erasing. Use them for zoom crops instead.
- New art made for the activities (for example simple cartoon icons, mazes with a home or food picture) would need Canva work. That is outside the cheap path.

### Gaps
- I prototyped only 9 of the 30 drawings. The silhouette quality for gaur, mouse-deer, porcupine, elephant, hornbill and gibbon is predicted from the contact sheet, not tested.

---

## 4. Constraints and effort summary for the replacement

### Takeaway
Hard constraints:
- A4 210×297 mm with `.page` padding 11 mm top, 13 mm sides, 12 mm bottom (`layout.py` line 33), so the content area is 184×274 mm.
- White interior (`PAPER #FFFFFF`, `layout.py` line 14).
- Baloo 2 for headings, Andika for text (`layout.py` lines 24–29).
- FOREST/GOLD/TEAL palette (`layout.py` lines 16–18).
- Every page goes through `page()` EP:58–62 (title, trail, footer).
- 50 pages exactly (`build_book.py` line 21); p49 and p50 stay; Letter is made by scaling at 0.94.

A realistic new section mixes easy generated activities (shadow match, maze, grid copy, symmetry, zoom, word search, map) with the kept passport, missions and certificate. Crossword and board game are medium. Dot-to-dot and spot-the-difference are the risky ones.

### Cited Findings
- `.page` sizing and padding: `tools/layout.py` line 33. Footer and title structure: EP:58–62. The SVG fonts must be written as `'Baloo 2'` in quotes, or the font falls back (p46 bug in the earlier audit, lines 157–160).
- Page key lists in `build()` EP:558–562. Answer-key coupling EP:477–499. p3 strings EP:95 and EP:102. p50 cards EP:531–536.

### Inferences
- Suggested ranking by value and effort for ages 4–8:
  1. Shadow match (easy, high appeal).
  2. Maze to food or home (easy–medium, verifiable).
  3. Draw the other half, moth or birdwing (easy).
  4. Grid copy (easy).
  5. "Whose eyes / whose skin?" zoom match (easy–medium).
  6. Count with clean isolated icons (easy; fixes p37).
  7. Picture crossword (medium).
  8. Board game "Rainforest Trail" (medium).
  9. Keep the word search, passport, missions, certificate and a simplified picture quiz.
  10. Avoid automatic dot-to-dot except a single moth/butterfly page, and avoid spot-the-difference unless there is time for manual art review.
- Make every new activity return `(html, key)` like `match_page()`, and have p48 render the keys in a loop. Add asserts, such as BFS maze unique, word search found once, crossword crossings consistent, and silhouette share ≥0.8, so verification is automatic.
- After the change, update the p3 strings (EP:95, EP:102), the p50 cards (EP:534–536), and the p45/p46 wording if the passport moves. Delete the dead `HIDDEN`/`hidden_scene` code (EP:230–263).

### Gaps
- I found no measured data on which activity types sell best in Etsy printables. That is outside this local-files scope.
- Dot sizes and number font for Letter-scaled printing were not print-tested.
