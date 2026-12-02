# Graph Report - claude-omniroute  (2026-12-02)

## Corpus Check
- Corpus is ~855 words - fits in a single context window. You may not need a graph.

## Summary
- 156 nodes · 337 edges · 12 communities
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 14 edges (avg confidence: 0.81)
- Token cost: 297,880 input · 0 output

## Community Hubs (Navigation)
- Book Extras and Sources
- Featured Flower Lineup
- Find Skills Ecosystem
- Puzzles and Garden Flowers
- Flower Colouring Pages
- Garden Activities and Answers
- Age Levels and Guides
- Flower Teas and Matching
- Word Search Flowers
- Poisonous Flowers and Crossword
- Little Blooms Series
- Hibiscus and Flower Parts

## God Nodes (most connected - your core abstractions)
1. `Flowers Coloring Book Vol. 1` - 56 edges
2. `My Flower Passport` - 33 edges
3. `Flower Colouring Pages (30 flowers)` - 33 edges
4. `Flower Word Search` - 14 edges
5. `Flower Hunt Mission` - 14 edges
6. `Activity Pages` - 14 edges
7. `Flower Word Search (Challenge)` - 14 edges
8. `Flower Hunt Mission` - 14 edges
9. `Flower Crossword` - 13 edges
10. `Flower Crossword` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Find Skills (skill)` --conceptually_related_to--> `Claude Code`  [INFERRED]
  .claude/skills/find-skills/SKILL.md → README.md

## Hyperedges (group relationships)
- **Flower Page Structure (fact card, real colours, trace name)** — books_flowers_coloring_book_vol1_edition2_fixed_did_you_know_fact_card, books_flowers_coloring_book_vol1_edition2_fixed_real_colours_guide, books_flowers_coloring_book_vol1_edition2_fixed_trace_the_name, books_flowers_coloring_book_vol1_edition2_fixed_how_to_use_this_book [EXTRACTED 1.00]
- **Poisonous / Irritant Featured Plants** — books_flowers_coloring_book_vol1_edition2_fixed_daffodil, books_flowers_coloring_book_vol1_edition2_fixed_lily, books_flowers_coloring_book_vol1_edition2_fixed_golden_trumpet, books_flowers_coloring_book_vol1_edition2_fixed_crown_of_thorns, books_flowers_coloring_book_vol1_edition2_fixed_flame_lily, books_flowers_coloring_book_vol1_edition2_fixed_periwinkle [EXTRACTED 1.00]
- **Passport to Certificate Reward Flow** — books_flowers_coloring_book_vol1_edition2_fixed_my_flower_passport, books_flowers_coloring_book_vol1_edition2_fixed_flower_hunt_mission, books_flowers_coloring_book_vol1_edition2_fixed_flower_expert_certificate [EXTRACTED 1.00]
- **Poisonous flowers flagged with safety warnings** — books_flowers_coloring_book_vol1_edition3_0_final_daffodil, books_flowers_coloring_book_vol1_edition3_0_final_lily, books_flowers_coloring_book_vol1_edition3_0_final_golden_trumpet, books_flowers_coloring_book_vol1_edition3_0_final_crown_of_thorns, books_flowers_coloring_book_vol1_edition3_0_final_flame_lily, books_flowers_coloring_book_vol1_edition3_0_final_periwinkle, books_flowers_coloring_book_vol1_edition3_0_final_poison_safety_warnings [EXTRACTED 1.00]
- **Passport -> Explorer Levels -> Certificate reward flow** — books_flowers_coloring_book_vol1_edition3_0_final_flower_passport, books_flowers_coloring_book_vol1_edition3_0_final_explorer_levels, books_flowers_coloring_book_vol1_edition3_0_final_flower_expert_certificate, books_flowers_coloring_book_vol1_edition3_0_final_flower_pages [EXTRACTED 1.00]
- **Flowers with Malaysian culinary/cultural uses** — books_flowers_coloring_book_vol1_edition3_0_final_hibiscus, books_flowers_coloring_book_vol1_edition3_0_final_torch_ginger, books_flowers_coloring_book_vol1_edition3_0_final_butterfly_pea, books_flowers_coloring_book_vol1_edition3_0_final_canna_lily [INFERRED 0.75]

## Communities (12 total, 0 thin omitted)

### Community 0 - "Book Extras and Sources"
Cohesion: 0.08
Nodes (28): Activity Pages, ASPCA Animal Poison Control, Bibi the Bee (mascot), Flowers Coloring Book Vol. 1, Colour-Your-Own Bookmarks, Edition 3.0 (filename) / Edition 2.0 (page footers), Encyclopaedia Britannica, Explorer Levels (Seedling 10, Blossom 20, Flower Expert 30) (+20 more)

### Community 1 - "Featured Flower Lineup"
Cohesion: 0.14
Nodes (25): Bibi the Bee (mascot), Bougainvillea, Canna Lily, Champaca, Coleus, Crown of Thorns, Daffodil, Edition 2.0 (+17 more)

### Community 2 - "Find Skills Ecosystem"
Cohesion: 0.12
Nodes (17): anthropics/skills, Common Skill Categories, ComposioHQ/awesome-claude-skills, Find Skills (skill), npx skills add, npx skills find, npx skills init, npx skills update (+9 more)

### Community 3 - "Puzzles and Garden Flowers"
Cohesion: 0.27
Nodes (16): Colour-Your-Own Bookmarks, Daisy, Flame Lily, Flower Crossword, Flower Hunt Mission, Flower Postcards, Flower Word Search, Hibiscus (+8 more)

### Community 4 - "Flower Colouring Pages"
Cohesion: 0.18
Nodes (14): Bougainvillea (Bunga Kertas, Bougainvillea), Bracts (colourful leaves mistaken for petals), Canna Lily (Bunga Tasbih, Canna indica), Champaca (Bunga Cempaka, Magnolia champaca), Coleus (Pokok Ati-ati, Coleus scutellarioides), Crown of Thorns (Bunga Mahkota Duri, Euphorbia milii), Flower page features: Did You Know?, Real Colours, Trace the Name, Example Picture, Flower Colouring Pages (30 flowers) (+6 more)

### Community 5 - "Garden Activities and Answers"
Cohesion: 0.24
Nodes (10): Answer Key, Butterfly Pea, Chrysanthemum, Frangipani, Garden Word Search, Jasmine, Petal Detective, Rainbow Garden (+2 more)

### Community 6 - "Age Levels and Guides"
Cohesion: 0.20
Nodes (10): Challenge Edition (Ages 9+), Did You Know? Fact Card, Easy Edition (Ages 3-5), Flower Expert Certificate, Hello from Little Blooms!, How To Use This Book, Medium Level (Ages 6-8), Real Colours Guide (+2 more)

### Community 7 - "Flower Teas and Matching"
Cohesion: 0.29
Nodes (10): Butterfly Pea (Bunga Telang, Clitoria ternatea), Chrysanthemum (Bunga Kekwa, Chrysanthemum), Flower Teas, Frangipani (Bunga Kemboja, Plumeria), Jasmine (Bunga Melur, Jasminum sambac), Lavender (Bunga Lavender, Lavandula), Rainbow Garden (colour matching), Sunflower (Bunga Matahari, Helianthus annuus) (+2 more)

### Community 8 - "Word Search Flowers"
Cohesion: 0.39
Nodes (8): Daisy (Bunga Daisy, Bellis perennis), Flower Hunt Mission, Flower Word Search (Challenge), Ixora (Bunga Jejarum, Ixora), Orchid (Bunga Orkid, Family Orchidaceae), Rose (Bunga Ros, Rosa), Sacred Lotus (Bunga Seroja, Nelumbo nucifera), Tulip (Bunga Tulip, Tulipa)

### Community 9 - "Poisonous Flowers and Crossword"
Cohesion: 0.38
Nodes (7): Daffodil (Bunga Daffodil, Narcissus), Flame Lily (Bunga Cakar Harimau, Gloriosa superba), Flower Crossword, Golden Trumpet (Bunga Alamanda, Allamanda cathartica), Lily (Bunga Lili, Lilium), Periwinkle (Bunga Tapak Dara, Catharanthus roseus), Poison / Plant Safety Warnings

### Community 10 - "Little Blooms Series"
Cohesion: 0.50
Nodes (4): Little Blooms by Legacy, Malaysia, Vol. 2: Tropical Fruits of Malaysia, Vol. 3: Rainforest Animals of Malaysia

### Community 11 - "Hibiscus and Flower Parts"
Cohesion: 0.50
Nodes (4): Answer Key, Hibiscus (Bunga Raya, Hibiscus rosa-sinensis), National Flowers, Petal Detective (Parts of a Flower)

## Knowledge Gaps
- **47 isolated node(s):** `npx skills find`, `npx skills add`, `npx skills update`, `anthropics/skills`, `ComposioHQ/awesome-claude-skills` (+42 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 47 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Flowers Coloring Book Vol. 1` connect `Featured Flower Lineup` to `Little Blooms Series`, `Puzzles and Garden Flowers`, `Garden Activities and Answers`, `Age Levels and Guides`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **What connects `npx skills find`, `npx skills add`, `npx skills update` to the rest of the system?**
  _47 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Book Extras and Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.07936507936507936 - nodes in this community are weakly interconnected._
- **Why does `Flower Colouring Pages (30 flowers)` connect `Flower Colouring Pages` to `Book Extras and Sources`, `Flower Teas and Matching`, `Word Search Flowers`, `Poisonous Flowers and Crossword`, `Hibiscus and Flower Parts`?**
  _High betweenness centrality (0.107) - this node is a cross-community bridge._
- **Should `Featured Flower Lineup` be split into smaller, more focused modules?**
  _Cohesion score 0.14461538461538462 - nodes in this community are weakly interconnected._
- **Why does `Flowers Coloring Book Vol. 1` connect `Book Extras and Sources` to `Hibiscus and Flower Parts`, `Flower Colouring Pages`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Should `Find Skills Ecosystem` be split into smaller, more focused modules?**
  _Cohesion score 0.12280701754385964 - nodes in this community are weakly interconnected._