"""Build RESEARCH_30_FRUITS.xlsx and STORYBOARD.md from data/fruits.py."""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
from fruits import FRUITS  # noqa: E402

FIRST_FRUIT_PAGE = 5


def build_xlsx(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "30 fruits"
    cols = ["Page", "English", "Malay", "Scientific name", "Family", "Native or introduced", "Skin", "Flesh", "Seeds",
            "Fact 1", "Fact 2", "Fact 3", "Sources", "Real colours", "Safety", "Season", "Kew POWO", "Needs verification"]
    ws.append(cols)
    for i, f in enumerate(FRUITS):
        facts = [t for t, _ in f["facts"]] + ["", "", ""]
        srcs = "\n".join(dict.fromkeys(u for _, u in f["facts"]))
        ws.append([FIRST_FRUIT_PAGE + i, f["en"], f["ms"], f["sci"], f["family"], f["status"], f["skin"], f["flesh"],
                   f["seeds"], facts[0], facts[1], facts[2], srcs,
                   ", ".join(f"{n} {h}" for n, h in f["colours"]), f["safety"], f["season"], f["powo"],
                   "; ".join(f["verify"]) or "OK"])
    head = PatternFill("solid", fgColor="2F5D3A")
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = head
    widths = [6, 14, 16, 30, 15, 34, 30, 24, 24, 45, 45, 45, 50, 40, 32, 28, 40, 45]
    for col, w in zip(ws.columns, widths):
        ws.column_dimensions[col[0].column_letter].width = w
        for c in col[1:]:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    flag = PatternFill("solid", fgColor="FFF2CC")
    for row in ws.iter_rows(min_row=2):
        if row[-1].value != "OK":
            row[-1].fill = flag
    ws.freeze_panes = "C2"
    wb.save(path)


FRONT = """\
## Pages 1–4: opening pages

### Page 1: Front cover (full colour)
- **Title:** TROPICAL FRUITS OF MALAYSIA
- **Subtitle:** 30 Amazing Malaysian Fruits – Colour, Learn & Explore!
- **Publisher:** Little Blooms by Legacy · Vol. 2
- **Art:** a full-colour fruit "basket" with durian at the centre, flanked by rambutan, mangosteen (one cut open to show white segments), pineapple, dragon fruit (cut half), a langsat bunch and starfruit slices. Rainforest leaves frame the edges: banana leaf, pandan and fern.
- **Thumbnail rule:** the title must still be readable at 340 px wide (Etsy search size), so use 2–3 short lines of large type. Keep the fruit picture out from behind the title.

### Page 2: This Book Belongs To
- Lines for: Name, Age, Date started.
- A large framed drawing box: "Draw yourself as a fruit explorer!"
- **Mascot (original):** "Manggi", a smiling mangosteen with a green-leaf explorer hat and a small magnifying glass. Manggi returns on the How-To, activity and certificate pages. The name is a placeholder that the owner can change.

### Page 3: How To Use This Book
Five steps, each with a small icon:
1. **Colour** the big picture with any colours you like.
2. **Read** "Did You Know?" to learn amazing facts.
3. **Look** at "Real Colours" to see the fruit's true colours.
4. **Trace** the fruit's name.
5. **Stamp** your Fruit Passport (page 43) after every fruit.

**For grown-ups:** printing tips (print one page at a time, use 100% scale), the safety message "Some seeds and saps in this book are not safe to eat. Always taste new fruit with a grown-up", and a note on how to use the book for homeschool and class (one fruit a day, 30-day challenge).

### Page 4: Hello From Malaysia!
- Short text, about 60 words: Malaysia is warm and rainy all year, so many fruits grow here. Some fruits grew in our forests first. Others travelled from faraway places like America and Africa. Look for the "Native" and "Traveller" badges on each page!
- **B&W art:** a kampung fruit orchard with a wooden house, a durian tree, a banana plant and a coconut palm, ready to colour.
- **Note:** 14 of the 30 fruits are native and 16 came from elsewhere (Kew POWO; coconut counted as a traveller because its first home is debated, salak because the art shows the Indonesian type). This becomes a "Native / Traveller" badge on every fruit page.
"""

BACK = """\
## Pages 35–40: Learning activities

| Page | Activity | Content | Answers |
|---|---|---|---|
| 35 | **Match the Fruits** (inside and outside) | 8 whole fruits on the left, 8 cut-open insides on the right; draw a line. Durian, mangosteen, papaya, starfruit, dragon fruit, pomelo, guava, langsat | p47 |
| 36 | **Tropical Fruit Colour Challenge** | 6 small fruits (rambutan, pineapple, watermelon, banana, mangosteen, salak). Colour each one using its Real Colours, then tick ✓ | No answers needed |
| 37 | **Count the Fruits** | 5 rows: 6 rambutans, 4 starfruit, 5 mangosteens, 8 bananas, 9 dabai. Write the number in the box. Bonus: "How many points does a starfruit slice have?" (5) | p47 |
| 38 | **Find the Hidden Fruits** | A B&W orchard scene with 10 fruits hidden in it: durian, rambutan, mangosteen, banana, papaya, pineapple, coconut, starfruit, jackfruit, salak. Tick the list | p47 (small marked copy) |
| 39 | **Tropical Fruit Word Search** | 12×12 grid, words only across and down (ages 6–10): DURIAN, RAMBUTAN, MANGOSTEEN, LANGSAT, DUKU, PAPAYA, MANGO, GUAVA, COCONUT, POMELO, DABAI, TARAP | p47 (small grid) |
| 40 | **Match Fruits to Their Names** | 8 lesser-known fruits with name labels to draw a line to: pulasan, mata kucing, sentul, ambarella, bambangan, kuini, soursop, sugar apple | p47 |

My call: the brief has two "match" activities (p35 and p40). To keep them from repeating, p35 matches outside to inside and p40 matches picture to name.

## Pages 41–45: Creative exploration
- **41 My Favourite Malaysian Fruit:** a large drawing box plus 5 lines: name; its colours; how it tastes (sweet / sour / creamy); where I ate it; why I like it.
- **42 Design Your Dream Fruit Garden:** a frame with a soil line, sun and a fence. Prompt: "Plant at least 5 fruits from this book. Which grow on trees, vines or on the ground?"
- **43 My Tropical Fruit Passport:** 30 stamp circles in a 5×6 grid, each labelled with a fruit name and page number. Children draw a "stamp" or a tick after finishing each page.
- **44 Malaysian Fruit Explorer Mission:** a checklist of 10:
  1. Visit a pasar tani or fruit stall.
  2. Taste a new fruit with a grown-up.
  3. Find a fruit with spikes.
  4. Count the "flower" under a mangosteen.
  5. Find a fruit that grows on a vine.
  6. Cut a starfruit and count the points.
  7. Find a fruit that came from far away.
  8. Draw a fruit tree you saw.
  9. Teach a friend one fruit fact.
  10. Complete your passport.
- **45 Fruit Expert Certificate:** "This certifies that ______ is a Malaysian Fruit Expert", date, and a signature line for a parent or teacher. Manggi holds a ribbon, with a fruit border.

## Pages 46–47: Quiz and answers
**46 Fruit Knowledge Quiz** (10 questions, every answer comes from a fruit page):
1. What does "rambut" mean in Malay? → hair (p6)
2. How can you tell how many white pieces are inside a mangosteen? → count the "flower" on the bottom (p7)
3. What shape is a starfruit slice? → a star (p17)
4. Which fruit is the biggest fruit that grows on a tree? → jackfruit (p11)
5. What does "mata kucing" mean? → cat's eye (p26)
6. True or false: langsat and duku are the same kind of plant. → true (p8–9)
7. What do people do to dabai before eating it? → soak it in warm water (p27)
8. A papaya plant is really a giant… tree / herb / grass? → herb (p13)
9. Dragon fruit grows on a… vine / cactus / palm? → cactus (p18)
10. Which is the biggest citrus fruit? → pomelo (p21)

**47 Answer Key:** answers for p35, p37, p38 (small marked copy), p39 (small solved grid), p40 and p46.

## Pages 48–50: Reference and closing
- **48 Malaysian Fruit Glossary** (12 words, one simple sentence each): native, traveller (introduced), seed, flesh, peel/rind, segment, sap, pollen, vine, cluster, ripe, botanist.
- **49 Research Sources & References:** Kew Plants of the World Online (POWO), Julia Morton *Fruits of Warm Climates* (Purdue NewCROP), PROSEA, NParks Flora & Fauna Web, MARDI/TFNet, Britannica, and peer-reviewed papers (PMC/PubMed). List the main URLs, add the note "Facts checked in December 2026", and include the line "Illustrations made with the help of digital tools".
- **50 Back cover (colour):** a 40–60 word blurb, a small fruit cluster, "Little Blooms by Legacy", "Vol. 2", and a series line: "Also in the series: Flowers Coloring Book Vol. 1".
"""


def build_storyboard(path):
    out = ["# Storyboard: Tropical Fruits of Malaysia (Vol. 2), 50 pages",
           "",
           "Generated from `data/fruits.py` by `tools/build_docs.py`. **US Letter 8.5×11 in, portrait, 300 DPI, 0.5 in safe margin.** "
           "Fruit order follows the MASTER PROMPT list. ⚠️ marks items that must be checked before print.",
           "",
           "## Fixed layout for every fruit page (p5–34)",
           "```",
           "┌─────────────────────────────────────┐",
           "│ FRUIT NAME (big)        [Native ●]  │  header band",
           "│ Malay name · Scientific name (ital) │",
           "│ ┌─────────────────────────────────┐ │",
           "│ │                                 │ │",
           "│ │   MAIN B&W ILLUSTRATION         │ │  ~62% of page height",
           "│ │   whole fruit + cut-open + leaf │ │",
           "│ └─────────────────────────────────┘ │",
           "│ DID YOU KNOW?      │ REAL COLOURS   │  2–3 facts │ 3–5 dots + small",
           "│ • fact • fact      │ ● ● ● ● [mini] │            colour reference",
           "│ Trace: D·U·R·I·A·N ___________      │  dotted letters",
           "│ ⚠ safety line (small)          p. 5 │",
           "└─────────────────────────────────────┘",
           "```",
           "",
           FRONT,
           "## Pages 5–34: The 30 fruits",
           ""]
    for i, f in enumerate(FRUITS):
        p = FIRST_FRUIT_PAGE + i
        badge = "Native" if f["status"].startswith("Native") else "Traveller"
        out += [f"### Page {p}: {f['en']} ({f['ms']}) · *{f['sci']}* · {f['family']} · badge: **{badge}**",
                f"- **Status:** {f['status']}",
                f"- **Illustration:** {f['art']}",
                f"- **Keep it distinct:** {f['distinct']}",
                "- **Did You Know?**"]
        out += [f"  - {t} ([source]({u}))" for t, u in f["facts"]]
        out += [f"- **Real Colours:** " + ", ".join(f"{n} `{h}`" for n, h in f["colours"]),
                f"- **Trace:** {f['en'].upper()}",
                f"- **Safety line:** {f['safety']}"]
        if f["verify"]:
            out.append("- ⚠️ **Check:** " + "; ".join(f["verify"]))
        out.append("")
    out.append(BACK)
    path.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    build_xlsx(ROOT / "RESEARCH_30_FRUITS.xlsx")
    build_storyboard(ROOT / "STORYBOARD.md")
    print("ok", len(FRUITS))
