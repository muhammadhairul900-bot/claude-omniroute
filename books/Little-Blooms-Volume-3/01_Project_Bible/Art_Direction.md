# Art Direction — CINEMATIC NATURE ADVENTURE

## Core principle
**Cinematic visuals + real interaction + educational discovery.**
- Every page opens a window into a Malaysian place.
- Every page asks the child to *do* something there.

## How "cinematic" is achieved (vector, print-friendly)

1. **Three depth planes in every scene**
   - Far plane: pale and low contrast, tinted with the zone's mist colour.
   - Middle plane: medium value; this is where the subject sits.
   - Near plane: dark foliage that frames the view.
2. **Light, not effects**
   - One warm light direction per scene: soft gold light shafts or a rim glow.
   - At most one soft gradient (the sky). No glow filters, no 3D, no textures.
3. **Wide framing**
   - Scenes sit in wide "film windows" (16:9, 21:9 or tall portrait).
   - Each window has rounded corners.
   - Its position changes from page to page: top, side, full-bleed band or inset.
4. **A focal animal**
   - Each scene has one hero subject, placed on a third, with a clear silhouette.
5. **Ink economy**
   - Colour fills only the illustration windows, about 25–45% of a page.
   - Activity areas are white.
   - There are no dark full-page backgrounds, except the cover.

## Zone identities (one family, five moods)

| Zone | Mood | Key colours | Light |
|---|---|---|---|
| 1 Rainforest | warm, deep, green | Jungle #194A37, Leaf #8CA65A, Gold #E5A23C | gold shafts through canopy |
| 2 Mountain | cool, misty | Moss #6E8B4E, Mist blue #B9CFD6, Stone #8C9599 | white cloud bands |
| 3 River | fresh, open | Teal #4C9A9A, Fresh green #9BC27A, Sand #F4EAD5 | bright midday, water sparkle |
| 4 Mangrove | earthy, golden hour | Mangrove #5E7F3A, Mud brown #8A6240, Sunset #E87545 | low orange sun |
| 5 Ocean | clear, blue | Ocean #2F6F80, Marine #3E7FB0, Coral #E87545 | light ripples from above |

Shared across all zones:
- Jungle Green for text.
- Gold for mission numbers and badges.
- Orange for the one action word on each page.

## Typography (3 families, all SIL OFL, commercially usable)

| Role | Font | Use |
|---|---|---|
| Display | Lilita One | Page titles, mission numbers, badge words |
| Mission heading and labels | Bebas Neue | Small caps labels, zone tags, "FIND / TRACE / COLOUR" action tags |
| Body | Nunito 600/800/900 | Story lines and instructions, 12.5–15 pt, never below 10.5 pt |

Instructions never use display type.

## The Junior Nature Explorer (guide character)

The character is drawn once as a vector component (`03_Characters/explorer.py`), so it is identical on every page. Fixed specification:

- **Body:** 3.6 heads tall; round face; warm brown skin; dark brown short bob with a side fringe; gender-neutral.
- **Clothes:**
  - Sand safari hat with a Jungle Green band.
  - Explorer Orange short-sleeve shirt with a sand collar.
  - Khaki shorts and brown boots.
- **Gear:**
  - Jungle Green backpack with gold straps.
  - Gold compass on a cord.
  - Teal field notebook.
  - Folded sand-coloured map.
- **Poses:** wave, point, map and notebook.
- **Line:** 2.6 px ink outline, matching the weight of the Canva icons.
- **Size rule:**
  - Never taller than 30% of the page.
  - Never covers the hero animal.
  - Appears about every 2–3 pages, not on every page.

## Composition vocabulary (8 types)

| Type | Name | Layout idea |
|---|---|---|
| A | Cinematic Scene Activity | Big scene, with the task integrated as a notebook card overlapping the scene |
| B | Visual Puzzle Adventure | The puzzle *is* the scene: a maze drawn as canopy, river or trail |
| C | Wildlife Investigation | One large hero animal with callout clues around it |
| D | Full-Scene Colouring | Full-width line art, a slim cinematic colour strip as a colour guide |
| E | Interactive Map Challenge | Illustrated map with route tracing and location questions |
| F | Discovery and Classification | Habitat panels as illustrated "places" the child sorts into |
| G | Sequencing and Logic | Film-frame sequence or two stacked scenes (spot the difference) |
| H | Checkpoint and Achievement | Trail summit: recap, a visual challenge, mission tracker and a big badge |

## Rules carried into production

- No placeholder may ever print. A page is built only when all of its art exists.
- All text is live HTML text: no text inside images. Illustrations are vector or separate PNG assets.
- No two consecutive pages share the same mechanic or the same window position.
- Answer keys are generated from the same data as the pages (mazes are seeded; difference lists come from code).
