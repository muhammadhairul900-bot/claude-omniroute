# Old Draft Audit — Volume 3 Draft v1

**Audited file:** `00_Archive/Draft_v1/Vol3_Book_DRAFT_48p.pdf` (48 pages, A4, 9.6 MB).
Original sources are untouched in `books/vol3_nature_quest/`:
- `tools/build_book.py` (1,040 lines)
- `tools/book_common.py` (254 lines)

**Method** (11 Dec 2026, second full pass):
1. Every page was turned into an image and inspected. The contact sheets are kept as evidence in `audit_evidence/draft_v1_p01-24.png` and `audit_evidence/draft_v1_p25-48.png`.
2. `pdftotext -layout` was run page by page. It checked text order and direction, placeholders, and every factual sentence.
3. `pdffonts` was run page by page. It checked font embedding and fallback fonts.
4. Source review: one `mission()` wrapper (`book_common.py:46`) builds every mission page.
5. Facts were checked against `02_Research/Research_References.md`. Two claims that were not in the register were checked on the web (sources at the end).

**Severity levels:**
- **S1:** must never ship.
- **S2:** clearly unprofessional.
- **S3:** weakens quality.

---

## 1. Repetitive layouts

| # | Finding | Pages | Sev. |
|---|---|---|---|
| R1 | All 30 missions share one skeleton: a dark header band (number disc, zone label, title, compass and age chip), a grey intro line, an orange "DO" tag, an activity box, a beige FIELD FACT bar and a ruler footer. Only the activity box changes. | p7–12, 14–19, 21–26, 28–33, 35–40 | S2 |
| R2 | The 5 checkpoint pages are copies of each other. Each has a coloured header with a badge, 3 "Quick Quest" rows with circle answers, mission-log circles and "colour your badge". | p13, 20, 27, 34, 41 | S3 |
| R3 | The "order the story" pages all use the same 2×2 grid of boxes with tick squares. | p15, 25, 40 | S2 |
| R4 | The matching pages all use the same two columns of cards joined by dots. | p7, 18, 23, 37 | S3 |
| R5 | The 5 mazes are all square grids drawn in the same thin line. The zones look the same. | p10, 14, 22, 31, 36 | S3 |
| R6 | The 5 colouring pages all use the same frame, a 3-swatch key and an "I coloured" tick row. | p11, 16, 21, 28, 35 | S3 |

## 2. Missing or unfinished illustrations

| # | Finding | Pages | Sev. |
|---|---|---|---|
| M1 | Placeholder text is printed on the page. The extracted text reads "D01_orangutan_nest: picture A (Canva art pending)" and "picture B with 5 changes (pending)". The same text appears for D02_mangrove_tide. | p12, p32 | **S1** |
| M2 | The two spot-the-difference missions have no pictures at all. The answer key still says "5 differences (see picture B)" and "6 differences (see picture B)". | p12, p32, p47 | **S1** |
| M3 | 52 icon slots (I20–I71) were never supplied. Each slot is an empty dashed box with only a grey name. | 25 pages: p4, 14–15, 18–19, 22–26, 29–31, 33, 36–37, 39–43 | **S1** |
| M4 | Every image box on the sequencing pages is empty, so the child has nothing to put in order. | p15, p25, p40 | **S1** |
| M5 | The jellyfish row and the sorting cards are empty boxes. | p39 | **S1** |
| M6 | The explainer picture on the How to Play page is an empty box. | p4 | S2 |

## 3. Broken typography

| # | Finding | Pages | Sev. |
|---|---|---|---|
| T1 | **A fallback font prints.** `pdffonts` finds *LiberationSans-Bold* on p47 only. The 11 "→" arrows in the answer key are missing from the Nunito font file, so the browser used a system font instead. | p47 | S2 |
| T2 | The maze band labels are rotated for no design reason. They extract backwards as "TIMMUS YKCOR", "TSEROF YSSOM" and "TSEROF DNALWOL". | p14 | S2 |
| T3 | The crab card was flipped with `scaleX(-1)`, so in the first build its label printed mirrored, as "derɔ". | p33 | S2 |
| T4 | Each name prints twice: once inside the empty box and again as the caption. | p18, 19, 23, 26, 37, 39 | S2 |
| T5 | Some text is about 5–6 pt Bebas. This is too small for an adult to read at print size. It appears in the header age chip, the mission-number disc, the checklist rows (p6) and the footer ruler. | all mission pages, p6 | S3 |
| T6 | A few placeholder labels lost their word spaces (e.g. "Nepenthes rajahpitcher"). | p19 (first build) | S3 |

What passes: Lilita One, Bebas Neue and Nunito are embedded on all 48 pages.

## 4. Weak visual hierarchy

| # | Finding | Pages | Sev. |
|---|---|---|---|
| H1 | The dark full-width header is the heaviest element on every page. The eye lands on the band, not on the activity or the animal. | all missions | S2 |
| H2 | The intro, the orange DO tag and the FIELD FACT bar are about the same size and weight. Nothing says "read this first". | all missions | S3 |
| H3 | The dense pages use 9–10 pt text in long rows. The answer key is crowded, and the final quest has 8 rows plus stepping stones. | p42, p47 | S3 |
| H4 | Full-width dark bars on the front and back pages use a lot of ink and look like a worksheet, not a premium book. | p1, 4, 6, 13, 20, 27, 34, 41–48 | S3 |

## 5. Poor activity composition

| # | Finding | Pages | Sev. |
|---|---|---|---|
| A1 | **The placeholder text gives the answer away.** The sequencing boxes are labelled with the solution ("Climber 1" to "Climber 4"; "A dirty river", "Clean-up day", "Clear water"). | p15, p25 | **S1** |
| A2 | Each maze repeats one obstacle icon 2–3 times (net, bottle, crab or bag). | p14, 22, 31, 36, 39 | S3 |
| A3 | "Trails in the Mud" has only 3 thick, smooth lines. This is too easy for the stated age of 7–8. | p30 | S3 |
| A4 | The hidden-object scenes H01–H05 are very dense line art. They are equally dense for ages 4–5 and ages 7–8. | p8, 17, 24, 29, 38 | S3 |
| A5 | The matching pages leave large empty gaps between the two columns. The dots are small targets for 4-year-olds. | p7, 9, 18, 23 | S3 |
| A6 | There is no story thread and no recurring guide, so every page starts cold. | whole book | S2 |

## 6. Inconsistent illustrations

| # | Finding | Sev. |
|---|---|---|
| I1 | Three unrelated art styles appear side by side:<br>- sticker-style colour icons with a thick green outline (I01–I10);<br>- very detailed traced line scenes (H01–H05, C01–C05);<br>- flat UI glyphs and solid black footprint silhouettes. | S2 |
| I2 | The tapir calf is drawn three different ways: a cartoon sticker (p9), realistic line art (p11) and the scene calf (p8). | S3 |
| I3 | The badges do not match:<br>- E03–E05 are full-colour circular emblems;<br>- E01 is a cropped hornbill head, not a badge shape;<br>- the mountain badge (E02) does not exist. | S2 |
| I4 | The cover and the welcome page reuse the same panorama strip (P01). The cover has no main subject and no character. | S3 |

## 7. Factual and editorial problems (verified)

| # | Draft text | Problem | Fix in the new book | Pages | Sev. |
|---|---|---|---|---|---|
| F1 | "Orangutans live only on the island of Borneo."<br>Quiz: "Which animal lives only on (the island of) Borneo?" → orangutan | **False worldwide.** Sumatran and Tapanuli orangutans live on Sumatra. It is only true for Malaysia. | "In Malaysia, orangutans live only in Sabah and Sarawak, on Borneo."<br>Quiz: "Which animal lives only in Sabah and Sarawak?" | p9, p13, p42 | **S1** |
| F2 | "Malayan tigers and tapirs live only in Peninsular Malaysia."<br>"Malayan tapirs live only in Peninsular Malaysia." | Misleading. The Malayan tapir also lives in southern Thailand, Myanmar and Sumatra. It is only true within Malaysia. | "In Malaysia, they live only in Peninsular Malaysia." | p9, p11 | S2 |
| F3 | "Proboscis monkeys live only on the island of Borneo." | Correct. The species lives only on Borneo. | Keep. | p21 | OK |
| F4 | "Terengganu has banned the sale of turtle eggs since 2022." | Correct but vague. The law passed in Nov 2021 and took effect on 1 June 2022. | "Since 2022, selling any turtle eggs is banned in Terengganu." Put the exact date in the learning notes. | p36 | S3 |
| F5 | "Otters have come back to some rivers in Kuala Lumpur as the water got cleaner." | Supported by Klang River sightings after the river improved to Class 3. But it was **missing from the reference register**. | Keep the careful wording ("some rivers") and add the claim to the register. | p25 | S3 |
| F6 | "All seahorses are protected in international trade by CITES." | Not precise. All seahorse species are on CITES Appendix II, which **controls** trade but does not ban it. | "Trade in seahorses is controlled by an international agreement called CITES." | p40 | S2 |
| F7 | Answer key: "5/6 differences (see picture B)" | The key refers to pictures that do not exist (see M2). | Generate the key from the same data that draws the differences. | p47 | **S1** |

**Checked and correct (keep):**
- Mount Kinabalu is 4,095 m high.
- Tiger tracks show no claw marks.
- *Nepenthes rajah* grows wild only on Kinabalu and Tambuyukon.
- Treeshrews lick nectar from the pitcher lid, and their droppings feed the plant.
- The Malayan whistling-thrush lives only in the mountains of Peninsular Malaysia.
- The painted terrapin is Critically Endangered.
- The hawksbill turtle is Critically Endangered, and its shell plates overlap.
- The arowana father keeps the young in his mouth.
- Mudskippers breathe through their skin and pull their eyes down to blink.
- Corals are animals related to sea anemones.
- Seahorse fathers carry the eggs.

## 8. Other production issues

- The file is 9.6 MB, because the full-detail traced scenes are embedded and icons are repeated.
- In the 40 dpi checks, the raster icons in the map and checklist look soft.

---

## 9. Decision

**Kept (content only):**
- The locked 48-page plan and the mission titles.
- The facts marked [OK]. F1, F2, F4 and F6 are reworded.
- The user's Canva art, used only as source material: C01–C05, H01–H05, I01–I10, E01, E03–E05 and P01.
- The seeded maze generator and the Natural Earth map data.

**Rebuilt from zero:**
- A page system with 8 composition types and no shared header band.
- A vector Junior Nature Explorer character.
- Vector cinematic scenes for each zone.
- Spot-the-difference pages built from vector scenes, so every difference is exact.
- Answer keys generated from the page data.
- A strict rule: a page is not built until all of its art exists.

**Sources for the web-checked items:**
- Terengganu turtle-egg ban:
  - [The Star, 18 Nov 2021](https://www.thestar.com.my/news/nation/2021/11/18/terengganu-bans-sale-of-all-types-of-turtle-eggs)
  - [WorldOfBuzz: ban enforced from June 2022](https://worldofbuzz.com/terengganu-to-enforce-ban-on-turtle-egg-sales-starting-june-2022/)
- Kuala Lumpur otters:
  - [SCMP](https://www.scmp.com/news/asia/southeast-asia/article/3375422/otterly-delighted-rare-malaysian-wildlife-returns-once-polluted-kuala-lumpur-river)
  - [Malay Mail, 24 Nov 2026](https://www.malaymail.com/news/malaysia/2026/11/24/otters-make-a-splash-in-kls-klang-river-bringing-hope-for-cleaner-waters-and-trouble-for-fish-pond-owners/244394)
