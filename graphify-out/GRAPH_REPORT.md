# Graph Report - claude-omniroute  (2026-12-02)

## Corpus Check
- Corpus is ~5,346 words - fits in a single context window. You may not need a graph.

## Summary
- 51 nodes · 47 edges · 17 communities (4 shown, 13 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Bougainvillea + Bougainvillea genus + Champaca
- AST extraction + Graph clustering + Community detection
- Flowers Coloring Boo + Little Blooms by Leg + Malaysia
- Claude Code + claude-omniroute + OmniRoute AI
- Butterfly Pea + Clitoria ternatea
- Chrysanthemum + Chrysanthemum genus
- Jasmine + Jasminum sambac
- Lavender + Lavandula genus
- Orchid + Orchidaceae family
- Queen of the Night + Epiphyllum oxypetalu
- Rose + Rosa genus
- Sunflower + Helianthus annuus
- Torch Ginger + Etlingera elatior
- Water lily + Nymphaea genus
- Ylang-Ylang + Cananga odorata
- Code file extraction
- Obsidian vault expor

## God Nodes (most connected - your core abstractions)
1. `Tropical flowers` - 17 edges
2. `graphify skill` - 5 edges
3. `Knowledge graph` - 5 edges
4. `Flowers Coloring Book Vol1 Edition 2` - 3 edges
5. `claude-omniroute` - 2 edges
6. `Little Blooms by Legacy` - 2 edges
7. `Malaysia` - 2 edges
8. `Hibiscus` - 2 edges
9. `Jasmine` - 2 edges
10. `Orchid` - 2 edges

## Surprising Connections (you probably didn't know these)
- `Flowers Coloring Book Vol1 Edition 2` --references--> `Tropical flowers`  [EXTRACTED]
  ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf → ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf  _Bridges community 2 → community 0_
- `Tropical flowers` --references--> `Butterfly Pea`  [EXTRACTED]
  ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf → ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf  _Bridges community 0 → community 4_
- `Tropical flowers` --references--> `Chrysanthemum`  [EXTRACTED]
  ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf → ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf  _Bridges community 0 → community 5_
- `Tropical flowers` --references--> `Jasmine`  [EXTRACTED]
  ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf → ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf  _Bridges community 0 → community 6_
- `Tropical flowers` --references--> `Lavender`  [EXTRACTED]
  ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf → ./books/Flowers-Coloring-Book-Vol1-Edition2-FIXED.pdf  _Bridges community 0 → community 7_

## Communities (17 total, 13 thin omitted)

### Community 0 - "Bougainvillea + Bougainvillea genus + Champaca"
Cohesion: 0.18
Nodes (11): Bougainvillea, Bougainvillea genus, Champaca, Magnolia champaca, Frangipani, Plumeria genus, Hibiscus, Hibiscus rosa-sinensis (+3 more)

### Community 1 - "AST extraction + Graph clustering + Community detection"
Cohesion: 0.20
Nodes (9): AST extraction, Graph clustering, Community detection, FalkorDB, graphify skill, GraphRAG, Knowledge graph, Neo4j (+1 more)

### Community 2 - "Flowers Coloring Boo + Little Blooms by Leg + Malaysia"
Cohesion: 1.00
Nodes (3): Flowers Coloring Book Vol1 Edition 2, Little Blooms by Legacy, Malaysia

### Community 3 - "Claude Code + claude-omniroute + OmniRoute AI"
Cohesion: 0.67
Nodes (3): Claude Code, claude-omniroute, OmniRoute AI

## Knowledge Gaps
- **27 isolated node(s):** `AST extraction`, `Semantic extraction`, `Code file extraction`, `Graph clustering`, `Community detection` (+22 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 28 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **13 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tropical flowers` connect `Bougainvillea + Bougainvillea genus + Champaca` to `Flowers Coloring Boo + Little Blooms by Leg + Malaysia`, `Butterfly Pea + Clitoria ternatea`, `Chrysanthemum + Chrysanthemum genus`, `Jasmine + Jasminum sambac`, `Lavender + Lavandula genus`, `Orchid + Orchidaceae family`, `Queen of the Night + Epiphyllum oxypetalu`, `Rose + Rosa genus`, `Sunflower + Helianthus annuus`, `Torch Ginger + Etlingera elatior`, `Water lily + Nymphaea genus`, `Ylang-Ylang + Cananga odorata`?**
  _High betweenness centrality (0.470) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Knowledge graph` (e.g. with `AST extraction` and `Graph clustering`) actually correct?**
  _`Knowledge graph` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AST extraction`, `Semantic extraction`, `Code file extraction` to the rest of the system?**
  _27 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Flowers Coloring Book Vol1 Edition 2` connect `Flowers Coloring Boo + Little Blooms by Leg + Malaysia` to `Bougainvillea + Bougainvillea genus + Champaca`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._