# Old Draft Audit — Volume 3 Draft v1

Audited file: `00_Archive/Draft_v1/Vol3_Book_DRAFT_48p.pdf` (48 pages, A4, 9.6 MB).
Original sources stay untouched in `books/vol3_nature_quest/`.

Method:
- Page-by-page visual inspection of all 48 renders.
- `pdftotext -layout` extraction to check text order and direction.
- `pdffonts` check.
- Source-code review of `build_book.py` and `book_common.py`.

## 1. Defects found (evidence)

| # | Defect | Where | Evidence | Cause |
|---|---|---|---|---|
| 1 | Placeholder text printed on the page | p12, p32 | Extracted text: "D01_orangutan_nest: picture A (Canva art pending)" and 3 more lines | `pic()` drew a labelled box whenever an asset was missing |
| 2 | Empty illustration boxes | p4, p14–15, p18–19, p22–26, p29–31, p33, p36–37, p39–43 (25 pages) | 52 icon slots showed dashed boxes | 52 icons (I20–I71) were never supplied |
| 3 | Repeated labels | p18, p19, p23, p26, p37, p39 | Each card shows the subject name twice: inside the empty box and again as a caption | Placeholder label plus card caption |
| 4 | Rotated text with no purpose | p14 maze | Extracts as "TIMMUS YKCOR", "TSEROF YSSOM", "TSEROF DNALWOL" | Band labels set at −90° |
| 5 | Mirrored text | p33 (first build) | Crab placeholder read "derɔ" | `scaleX(-1)` applied to the whole card |
| 6 | Duplicated objects | p14, p22, p31, p36, p39 | The same net, bottle, tree, crab or bag icon repeated 2–3 times on one page | Maze obstacle lists reused one asset |
| 7 | One repeated template | 30 missions | Every mission used the same header band, intro, orange instruction and Field Fact bar | One `mission()` wrapper for every page |
| 8 | Worksheet look, little story | All missions | No recurring character, and no scene to open the zone | Activity-first build |
| 9 | Heavy colour bars | p1, p4, p6, p13, p20, p27, p34, p41–48 | Full-width dark headers waste ink | Header style |
| 10 | Weak hierarchy on dense pages | p47, p42 | 9–10 pt key text; question rows crowded | Too much on one page |
| 11 | Spot-the-difference not built | p12, p32 | No real difference pictures | The pages depended on D01/D02 uploads |
| 12 | File size | Whole PDF | 9.6 MB | Potrace SVG scenes embedded at full detail; icons repeated |

Fonts are not a defect: `pdffonts` shows every font embedded.

## 2. What is kept (content, not design)

- **Locked 48-page architecture and mission subjects.** All [OK] facts from `Research_References.md`. All [VERIFY] items stay excluded.
- **User-made Canva art,** used as source assets only:
  - Colouring art C01–C05 and hidden-object scenes H01–H05.
  - Zone 1 colour icons I01–I10.
  - Badges E01 and E03–E05.
  - Panorama P01.
- **Maze generator** (`maze.py`, seeded, so the answer key stays exact) and the Natural Earth map data.

## 3. What is redesigned from zero

- Page system: 8 composition types (A–H), and no shared header band.
- Recurring guide character: the Junior Nature Explorer, drawn once as a vector so the design cannot drift.
- Cinematic vector environments for all five zones. Colour lives in illustration windows; activity areas stay white.
- Spot-the-difference pages built from vector scenes I control. Every difference is exact, so the answer key is exact.
- A strict "no placeholder" rule: a page is not built until all of its art exists.
