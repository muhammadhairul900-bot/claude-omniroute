# Design system: Tropical Fruits of Malaysia (Vol. 2)

Source code: `tools/layout.py` (tokens, icons, fruit-page template) and `tools/render.js` (Chromium → US Letter PDF).
Samples: `design/sample_p05_durian.png`, `design/sample_p17_starfruit.png`.

## Page
- US Letter 8.5 × 11 in, portrait, white background, vector PDF (text and icons stay sharp; art placed at 300 DPI).
- Safe margin: 0.42 in top, 0.55 in sides, 0.36 in bottom. Nothing important sits outside it.

## Type (both SIL Open Font License; licence files in `fonts/`)
| Use | Font | Size |
|---|---|---|
| Fruit name | Baloo 2 ExtraBold, capitals | 36 pt |
| Card labels, "Trace the name" | Baloo 2 Bold | 12–13 pt |
| Body, facts | Andika (made for early readers: single-storey a and g) | 10.8 pt |
| Scientific name | Andika Italic | 12.5 pt |
| Tracing word | Andika, dashed hollow letters on a 3-line handwriting guide | 46–64 pt |

Vol. 1 used Fredoka and Nunito. Vol. 2 deliberately uses a different pair.

## Colour (ink-light: colour only in small accents)
| Token | Hex | Use |
|---|---|---|
| Ink | `#1B1B1B` | line art, text, card borders |
| Jungle | `#2E6B3F` | labels ("Malay:", card tabs) |
| Mango | `#E8901F` | stamp ring, fact bullets |
| Soft | `#6B6B6B` | footer |
Real Colours dots use each fruit's own hex values from `data/fruits.py`.

## Fruit page anatomy (p5–34)
1. Header: fruit name (left), Malay name and scientific name below, and a round **Native / Traveller** stamp (right, outline only so it can be coloured).
2. A vine line with leaves (outline, colourable) under the header. This is the Vol. 2 signature.
3. Illustration area: full width, about 56% of the page height.
4. Two cards: **Did You Know?** (2–3 facts plus a "Grown-up tip" safety line) and **Real Colours** (dots with names plus a small coloured reference).
5. **Trace the name** on a 3-line handwriting guide.
6. Footer: "Colour · Learn · Explore" and the series line with the page number.

How it differs from Vol. 1: Vol. 1 has a centred title with flower icons, one shared box and a single trace line. Vol. 2 has a left-aligned title with a stamp, a vine, two separate cards and a 3-line guide.

## Automatic checks (run on all 30 pages)
- No card overflows and the trace word fits. Checked by measuring every page in Chromium.

## Line-art standard (for every illustration)
Pure black outlines on white, one consistent medium-thick stroke, closed shapes, large colouring areas. No grey, shading, hatching, gradients, text or frame. Show the whole fruit plus a cut-open view and a leaf, and keep the "Keep it distinct" note from the storyboard.
