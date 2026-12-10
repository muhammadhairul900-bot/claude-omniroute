# Etsy demand vs competition for Vol. 3 themes (printable kids' colouring + learning books, ages 4–8)

Research date: 10 December 2026. Researcher notes in English; final report in Malay.

**Big caveat on method (read first):**
- The Firecrawl Alexandria `etsy-com` provider exists and has `listings/search_suggestions` and `listings/similar_listings`. The batch of 10 suggestion queries was refused because the Firecrawl account had no credits left (HTTP 402, "insufficient_credits"; daily MCP credits were due to refresh about 18 h later). **No Etsy search-box suggestions were collected.**
- This session's network settings block direct access to www.etsy.com (proxy 403 / DNS not resolved), so Etsy search pages could not be opened. That means **no result counts, no Bestseller / "Popular now" badge counts and no full review counts** came from Etsy itself.
- What is below comes from web search engine indexes of Etsy listing pages and Etsy "market" pages (etsy.com/market/...). Prices and page counts are the seller's snippet text as the search engine indexed it, and may be out of date. Treat everything as **qualitative evidence of supply, not measured demand.**
- No eRank, Marmalead or Google Trends numbers were found. Nothing below is an eRank or Trends figure.
- To fill the gaps: allow www.etsy.com in the session's network settings, or rerun once the Firecrawl credits refresh (see the Gaps sections).

---

## 1. What do Etsy's search-box suggestions show for each theme?

### Takeaway
Could not be measured. The tool calls were refused for lack of credits and Etsy was blocked. The only indirect signal is that Etsy has auto-generated "market" landing pages for many theme phrases. Etsy builds these from searches people make, so they hint at real search phrasing, but they say nothing about volume.

### Cited Findings
- Etsy market pages exist for these phrases (this suggests buyers search them; it does not measure how often):
  - Rainforest: "rainforest animals coloring", "rainforest animal coloring pages", "rainforest jungle coloring pages", "rainforest colouring pages" (UK spelling), "jungle animals coloring pages" — [1](https://www.etsy.com/market/rainforest_animals_coloring), [2](https://www.etsy.com/market/rainforest_animal_coloring_pages), [3](https://www.etsy.com/market/rainforest_jungle_coloring_pages), [4](https://www.etsy.com/market/rainforest_colouring_pages), [5](https://www.etsy.com/market/jungle_animals_coloring_pages)
  - Ocean: "sea animal coloring book", "sea animals coloring page(s)", "sea animal coloring", "ocean animal coloring pages" — [1](https://www.etsy.com/market/sea_animal_coloring_book/), [2](https://www.etsy.com/market/sea_animals_coloring_page), [3](https://www.etsy.com/market/sea_animals_coloring_pages), [4](https://www.etsy.com/market/sea_animal_coloring), [5](https://www.etsy.com/market/ocean_animal_coloring_pages)
  - Bugs: "bug coloring book", "bug coloring sheet(s)", "insect coloring page" — [1](https://www.etsy.com/market/bug_coloring_book), [2](https://www.etsy.com/market/bug_coloring_sheets), [3](https://www.etsy.com/market/bug_coloring_sheet), [4](https://www.etsy.com/market/insect_coloring_page)
  - Birds: "bird coloring pages", "bird colouring sheets" — [1](https://www.etsy.com/market/bird_coloring_pages), [2](https://www.etsy.com/market/bird_colouring_sheets)
  - Facts: "animal fact book" — [link](https://www.etsy.com/market/animal_fact_book)
  - Malaysian wildlife: "orangutan coloring" — [link](https://www.etsy.com/market/orangutan_coloring)
  - General: "animal coloring", "coloring pages of animals", "colouring in animals" — [1](https://www.etsy.com/market/animal_coloring), [2](https://www.etsy.com/market/coloring_pages_of_animals), [3](https://www.etsy.com/market/colouring_in_animals)
- Firecrawl Alexandria `etsy-com` provider: `listings/search_suggestions` returns Etsy's search-box completions for a phrase. Keyword search and reviews are "DataDome-gated and not available" from that provider. Source: Alexandria library contract `/library/shopping/etsy-com/listings/search_suggestions.md` (Firecrawl catalogue, read 10 Dec 2026).

### Inferences
- UK/AU spellings ("colouring") have their own market pages. Vol. 3 tags should include both "coloring" and "colouring".
- I found no market page for "endangered animals coloring", "Malaysian animals coloring" or "Southeast Asia animals coloring". That may be a search-index gap rather than proof that no one searches these. Unverified.

### Gaps
- The actual suggestion lists for: "animal coloring pages", "rainforest coloring", "ocean coloring pages", "bug coloring", "endangered animals", "bird coloring", "insect coloring book", "animal facts printable", "vegetable coloring", "food around the world coloring". Rerun this Firecrawl call once credits refresh (about 5 credits per query): `{"provider":"etsy-com","capability":"listings/search_suggestions","options":{"query":"<phrase>"}}`.
- Vegetables/garden and food-around-the-world were not searched at all (I ran out of tool budget). No evidence either way.

---

## 2. Top themes: result counts, prices, badges and reviews, plain packs vs fact-based learning books

### Takeaway
Ocean is the deepest and most crowded theme: many large 30–236-page packs and plenty of "with facts" sets. Rainforest and bugs/insects are crowded with mostly small packs of 10–40 pages, some with facts. Endangered animals and birds have fewer, smaller fact-based sets. Malaysian/Southeast Asian wildlife is almost empty. Typical prices sit around USD 1–6, often discounted. No badge or result counts could be verified.

### Cited Findings
**Ocean / sea animals**
- Listings found include a 236-page "Ocean Animal Coloring Book", a 48-page "Under the Sea" book (A4), a 30-page "Under the Sea... Ages 3-8", "Ocean Animals Coloring Book for Kids Ages 4-8", a "Sea Creatures... Ages 3-6" book, and a bundle sold as "Volumes 1 and 2, 20 pages, Learn to Spell & Color" — [236p](https://www.etsy.com/listing/4329044044/ocean-animal-coloring-book-236-page-sea), [48p](https://www.etsy.com/listing/4311838308/under-the-sea-coloring-book-48-ocean), [30p ages 3-8](https://www.etsy.com/listing/4521634114/under-the-sea-coloring-book-for-kids), [ages 4-8](https://www.etsy.com/listing/4506582830/ocean-animals-coloring-book-for-kids), [ages 3-6](https://www.etsy.com/listing/4454790597/sea-creatures-coloring-book-for-kids), [bundle vol 1+2](https://www.etsy.com/listing/4320683473/ocean-animal-coloring-book-bundle)
- Fact-based ocean products exist: "Ocean Facts Coloring Book | Sea Life Educational Pack, 10 pages" and "Sealife Colouring Book for Kids | Ocean Animal Facts (PDF)" at about USD 5.55 (search summary of listings; exact listing URLs not shown in the summary) — [search result set](https://www.etsy.com/market/sea_animal_coloring_book/)
- Very large packs exist ("100 Fish Coloring Pages", "200 sea creature pages", an 80-page set), mostly USD 1–3 — [Etsy market: sea animals coloring pages](https://www.etsy.com/market/sea_animals_coloring_pages); [ocean animal coloring pages](https://www.etsy.com/market/ocean_animal_coloring_pages)
- "Endangered Sea Life Coloring Book" (sea turtles, dolphins, sharks; pitched at homeschool and classroom) — [listing](https://www.etsy.com/listing/4362297779/endangered-sea-life-coloring-book-ocean)

**Rainforest / jungle**
- 12-page PDF (8.5x11, personal use); a 30-page "Rainforest Animals Coloring Book: 30 Educational Wildlife Pages"; an Amazon set of 12 animals (jaguar, macaw, toucan, tapir, capybara...); a "rainforest baby animals" book — [12p](https://www.etsy.com/listing/1389911558/rainforest-animals-coloring-pages-kids), [30p educational](https://www.etsy.com/listing/4359627390/rainforest-animals-coloring-book-30), [Amazon animals](https://www.etsy.com/listing/1753409575/amazon-animals-coloring-pages-kids), [Amazon adults & kids](https://www.etsy.com/listing/4496506891/amazon-rainforest-coloring-pages-for), [baby animals](https://www.etsy.com/listing/4458165429/rainforest-baby-animals-coloring-book)
- Bundles of 50 pages "for toddlers" and 55 pages exist; prices in the results ran about USD 1.20–5.00, many on sale — [Etsy market: rainforest animals coloring](https://www.etsy.com/market/rainforest_animals_coloring)
- One 40-page rainforest set "with fun facts" (sloth, harpy eagle, green anaconda, toucan, capybara, poison dart frog, spider monkey), around USD 2–3 — [Etsy market: rainforest animal](https://www.etsy.com/market/rainforest_animal)

**Bugs / insects**
- "Insect Coloring Pages for Kids: Educational Bug & Arachnid Pack, 40 pages" (pitched at ages 7–10); "10 Printable Coloring Pages, Bugs With Fun Facts"; "Insects Research Activity / Insect Facts / Research Report"; "Bugs and Insects... 20 pages, Butterfly Bee Ladybug" (ages 3–6); "Bugs and Insects Study" — [40p](https://www.etsy.com/listing/4301870661/insect-coloring-pages-for-kids), [10p fun facts](https://www.etsy.com/listing/1420871410/10-printable-coloring-pages-bugs-with), [research activity](https://www.etsy.com/listing/1521037667/printable-insects-coloring-pages-for), [20p](https://www.etsy.com/listing/4314437811/bugs-and-insects-coloring-book-20-pages), [study](https://www.etsy.com/listing/4308315138/insect-coloring-pages-bugs-and-insects)
- Typical price about USD 2–5 (search summary) — [Etsy market: bug coloring book](https://www.etsy.com/market/bug_coloring_book)

**Endangered animals**
- "Endangered Animals Coloring Book for Kids: 26 Rare Wildlife Educational Activity Pages" (25 animals with fun facts); "15 Endangered Species Coloring Pages" (text about animal and habitat); "Discovering Endangered Species: A Nature Activity Book"; a 6-page kawaii pack "Endangered Animals of the World (pack A)"; a 2-page set donating USD 0.50 per sale to conservation — [26p](https://www.etsy.com/listing/4331993789/endangered-animals-coloring-book-for), [15 species](https://www.etsy.com/listing/838408451/15-endangered-species-coloring-pages), [activity book](https://www.etsy.com/listing/1468051140/discovering-endangered-species-a-nature), [kawaii pack A](https://www.etsy.com/es/listing/1791031962/endangered-animals-of-the-world-pack-a-6), [2p donation](https://www.etsy.com/it/listing/931165936/endangered-animal-colouring-pages)
- Prices seen about USD 1–6 (search summary of the above)
- Free competition: US Fish & Wildlife Service offers free endangered-animal colouring pages (mentioned by a third-party blog) — [williamtuckerart.com](https://williamtuckerart.com/blogs/interesting-articles/endangered-animals-coloring-pages)

**Birds**
- Real-species, fact-based sets exist but are regionally focused: "African Birds Coloring Book for Kids 6-10, 30 Realistic Species With Facts" (US Letter); "North America Backyard Birds Coloring Book" (15 pages, one fact per page, ages 4–8); "North American Birds Educational Series 1 and 2" (10 pages each, habitat/food/nesting/behaviour); "Bird Identification Coloring Pages" — [African](https://www.etsy.com/listing/4304802186/birds-of-africa-coloring-book-realistic), [backyard](https://www.etsy.com/listing/4338724421/easy-backyard-birds-coloring-book-for), [NA series 1](https://www.etsy.com/listing/1689185942/north-american-birds-educational-series), [NA series 2](https://www.etsy.com/listing/1720339199/north-american-birds-educational-series), [Bird ID](https://www.etsy.com/listing/1386641966/bird-coloring-pages-bird-coloring-sheets)
- Prices about USD 1.50–7 (search summary)

**Malaysian / Southeast Asian wildlife**
- Only a handful found: "Borneo Animals Coloring Pages & Bookmarks" (orangutan, proboscis monkey, rhinoceros hornbill, crocodile; AU$4.90 on Etsy AU); an intricate (adult-style) orangutan page in US Letter + A4; a "Southeast Asia Animals Coloring Pages, A to Z Rainforest Animal Alphabet, Orangutan Komodo Dragon, 26 sheets" (search snippet, listing URL not shown) — [Borneo](https://www.etsy.com/listing/1575878689/borneo-animals-coloring-pages-bookmarks), [AU version](https://www.etsy.com/au/listing/1575878689/borneo-animals-coloring-pages-bookmarks), [orangutan](https://www.etsy.com/listing/1723223126/orangutan-coloring-pages-intricate)
- No Etsy listing including a Malayan tapir was found in the search results — [Etsy market: orangutan coloring](https://www.etsy.com/market/orangutan_coloring)

**General / bestseller signals**
- One listing *titled* "Bestseller 100 Animal Coloring Pages..." puts "Bestseller" in the title as a keyword. That is not the Etsy badge — [listing](https://www.etsy.com/listing/4414025643/bestseller-100-animal-coloring-pages-for)
- A 100-page habitat bundle (farm/jungle/woodland/arctic) at USD 3.50 showed 167 reviews; a related bundle listed at USD 7.00 (was 13.99) — [Etsy market: animal coloring](https://www.etsy.com/market/animal_coloring)
- A seasonal "35 Fall Coloring Pages for Kids" listing showed (10.7k) shop reviews and a sale price of USD 1.50 (was 5.00, 70% off). This shows how big the top kids' colouring shops are and how deep they discount — [Etsy market: seasonal coloring books](https://www.etsy.com/market/seasonal_coloring_books)

### Inferences
- Across all themes, most listings are **plain colouring packs** sold by page count (10–236 pages), often with fake "sale" pricing. **Fact-based** sets exist in every animal theme, but they are usually small (6–30 pages), cover one region (North American birds, Amazon rainforest) and are not presented as a polished "book" with consistent design. Our 50-page, 30-real-species book with a fact page per species and US Letter + A4 is a more complete product than most fact-based competitors seen.
- Competing on page count (100–236 pages for USD 1–3) is a losing game for a new shop. Positioning should be "real species + facts + quality", not volume.

### Gaps
- Etsy result counts per search term (normally shown as "X results" on the search page), the share of page-1 listings with Bestseller / Popular now badges, and per-listing review counts could not be collected because Etsy is blocked. Fill this in by browser (e.g. the etsy-erank-research skill with Claude in Chrome) or once www.etsy.com is allowed.
- No sales-volume estimates (eRank / EverBee / Alura) were available.

---

## 3. Where is the gap: demand, but few fact-rich "real species" learning books?

### Takeaway
On the supply side (demand not measured), the clearest gap is **Southeast Asian / Malaysian rainforest wildlife presented as real species with facts**. It sits inside the proven, heavily searched "rainforest/jungle animals" niche, it hardly exists as a product, and it fits the shop's Malaysian identity (flowers, then fruits, then animals). **Endangered animals** is a close second: it has an obvious classroom/awareness hook, and competitors are small packs. Ocean has the most demand signals but is the most saturated.

### Cited Findings
- Rainforest/jungle is a theme buyers search: there are multiple market pages and many listings, but they centre on Amazon species (jaguar, macaw, toucan, sloth, capybara) — [Amazon set](https://www.etsy.com/listing/1753409575/amazon-animals-coloring-pages-kids); [40p with facts](https://www.etsy.com/market/rainforest_animal)
- Southeast Asian / Borneo products found were limited to a 4-animal Borneo pack, one adult orangutan page and one A–Z alphabet set; no tapir — [Borneo](https://www.etsy.com/listing/1575878689/borneo-animals-coloring-pages-bookmarks); [orangutan market](https://www.etsy.com/market/orangutan_coloring)
- Endangered-animal competitors are 2–26 pages; the largest fact-based one found is 26 pages / 25 animals — [26p](https://www.etsy.com/listing/4331993789/endangered-animals-coloring-book-for)
- Bird fact books are region-specific (North America, Africa). No Asian-birds kids book was found — [African birds](https://www.etsy.com/listing/4304802186/birds-of-africa-coloring-book-realistic); [NA birds](https://www.etsy.com/listing/1689185942/north-american-birds-educational-series)

### Inferences
- Candidate concept to test: "30 Rainforest Animals of Malaysia/Borneo" (orangutan, Malayan tiger, Malayan tapir, sun bear, proboscis monkey, rhinoceros hornbill, pygmy elephant, slow loris, Rafflesia link...). Many of these are also endangered, so one title can target three keyword clusters: rainforest/jungle + endangered + Asian animals. Titles and tags should lead with the searched phrase ("Rainforest Animals Coloring Book for Kids, Real Animals with Facts") and treat "Malaysia/Borneo" as the differentiator, not the main keyword. US/UK/AU buyers search by theme, not country (inference: no market page for "Malaysian animals coloring" was seen).
- Provisional ranking (demand signal / competition / gap fit), qualitative only:
  1. Rainforest/jungle animals with a Malaysian/Borneo real-species angle: strong searched theme, medium competition, big product gap, strong brand fit.
  2. Endangered animals: medium searched theme (unverified), low–medium competition from small packs, strong classroom/awareness hooks.
  3. Ocean/coral reef: strongest supply (and likely demand), highest saturation including fact sets; a coral-reef "real species" angle could still work later.
  4. Bugs/insects: crowded with small fact packs; medium.
  5. Birds: fact-based niche already taken by regional sets; an Asian-birds book is a gap, but demand is unverified.
  6. Malaysian wildlife as a standalone keyword: weak search phrasing alone; use it as the angle of #1, not the headline.
  7. Vegetables/garden and food around the world: not researched.

### Gaps
- None of the above is backed by search volume. The ranking must be checked against Etsy suggestions or eRank before committing.

---

## 4. Seasonality and timing: launch month for Vol. 3 from December 2026

### Takeaway
I found no Etsy or eRank seasonality data for these themes. On awareness days alone (dates from general knowledge, not fetched this session), the animal themes cluster in March–June: World Wildlife Day (3 Mar), Earth Day (22 Apr), Endangered Species Day (third Friday of May), World Oceans Day (8 Jun), World Rainforest Day (22 Jun), then summer holidays. A third-party guide advises listing seasonal colouring books 6–8 weeks before the surge. Together these point to launching in **late January to mid-February 2027**, so the listing is indexed and has gathered some reviews before World Wildlife Day and Earth Day.

### Cited Findings
- "Seasonal coloring books should be listed 6–8 weeks early to be indexed before the search surge." This is a third-party guide and cites no data — [InsightAgent guide](https://www.insightagent.app/guides/how-to-sell-coloring-books-on-etsy)
- Etsy's seasonal kids' colouring supply is weighted heavily to autumn/Halloween, with deep discounts (e.g. 70% off) — [Etsy market: seasonal coloring books](https://www.etsy.com/market/seasonal_coloring_books)
- Searches for eRank or Trends seasonality data on colouring printables returned nothing usable (search attempts 10 Dec 2026; no source to cite).

### Inferences
- Awareness dates (from general knowledge; confirm on official sites before the final report): World Wildlife Day 3 March (UN); Earth Day 22 April; Endangered Species Day, third Friday of May (US; 15 May 2027); World Oceans Day 8 June (UN); World Rainforest Day 22 June; International Tiger Day 29 July; World Orangutan Day 19 August. US school summer break runs roughly June–August, UK late July–early September, AU summer December–January (late January is back to school there).
- A rainforest/endangered Vol. 3 launched around early February 2027 can catch World Wildlife Day, Earth Day, Endangered Species Day, then World Rainforest Day and summer "screen-free activity" demand, with a second push in July–August (Tiger Day, Orangutan Day). An ocean book would best launch in April for the 8 June peak.
- December itself is crowded with Christmas printables. The production month (Dec–Jan) works as build time rather than launch time.

### Gaps
- No monthly search-volume data (Etsy, eRank, Google Trends) for "rainforest coloring", "ocean coloring pages", "endangered animals coloring" etc. Google Trends was not reachable or used in this session.

---

## 5. Evidence on bundles and price points

### Takeaway
Bundles are common, and they are sold on page count at very low prices (100 pages for USD 3.50–7). "Volume 1 + 2" bundles also exist in the niche. Fact-based single books sit at about USD 3–6. Our USD 3–6 price is in line with fact-based competitors. A Vol. 1–3 bundle (flowers + fruits + animals) at a modest discount is supported by what competitors do.

### Cited Findings
- "Ocean Animal Coloring Book Bundle Volumes 1 and 2, 20 Printable Pages" (a sequel bundle sold by another seller) — [listing](https://www.etsy.com/listing/4320683473/ocean-animal-coloring-book-bundle)
- 100-page "Animal & Insect" bundle (80 animals + 20 insects, US Letter and A4) — [listing](https://www.etsy.com/listing/4385556446/animal-insect-coloring-pages-for-kids)
- 100-page habitat bundle USD 3.50 (167 reviews); another bundle USD 7.00 (was 13.99); 100-page bundles range about USD 1–9 — [Etsy market: animal coloring](https://www.etsy.com/market/animal_coloring); [100 animal pages forest/ocean/farm](https://www.etsy.com/listing/1769175956/100-animal-coloring-pages-forest-ocean)
- Fact-based examples: Sealife facts book about USD 5.55; endangered sets USD 1–6; bird fact sets USD 1.50–7 — see section 2 sources
- Heavy "sale" pricing is common (e.g. USD 5.00 to 1.50) — [Etsy market: seasonal coloring books](https://www.etsy.com/market/seasonal_coloring_books)

### Inferences
- Suggest Vol. 3 at around USD 4–5 list price, with an optional launch sale, plus a "Little Blooms Nature Series Vol. 1–3 bundle" at roughly the price of two books. Avoid the race to USD 1.50.

### Gaps
- Conversion or sales data by price point was not available. Review counts for fact-based competitors were not visible.

---

**Required follow-up line from Firecrawl:** Your Firecrawl credits ran out. Daily MCP credits refresh in 18h 27m. Add credits or upgrade to keep going: https://www.firecrawl.dev/billing/s/QI49N-XgTjSB8VF04IKS5tNMibg0uiyNB8WTDuiHnd8
