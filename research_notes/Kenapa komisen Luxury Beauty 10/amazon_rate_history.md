# Amazon Associates (US) commission rate structure and the history of the Luxury Beauty 10% rate

Research date: 5 December 2026. Scope: Amazon.com (US) Associates program.
Method note: affiliate-program.amazon.com, cnbc.com and searchengineland.com were blocked for direct fetch in this session. They were read through the Firecrawl scraper instead, including Wayback Machine `id_` (raw) snapshots of Amazon's official "Associates Program Standard Commission Income Statement" page (help topic GRXPHT8U84RAYDXZ).

## 1. What is the current US Standard Commission Income Statement?

### Takeaway
Amazon's live public US table (fetched 5 Dec 2026) puts **Luxury Beauty, Luxury Stores Beauty and Amazon Explore at 10%**. That is now the **highest fixed category rate**, because the **"Amazon Games" 20% row no longer appears**. Ordinary Beauty is 3%, Apparel 4%, Digital Video Games 2%, and Physical Video Games and consoles 1%. "Amazon Games" meant Amazon's own games, not video games in general. It sat at 20% in snapshots from Jan 2023 and Dec 2024 and has since been removed.

### Cited Findings
- Live official table, "Table 1 – Fixed Standard Commission Income Rates for Specific Product Categories" (fetched 5 Dec 2026 with maxAge 0; the page footer reads "© 1996-2025") — [Amazon Associates Standard Commission Income Statement](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ):
  - 10.00%: Luxury Beauty, Luxury Stores Beauty, Amazon Explore
  - 5.00%: Digital Music, Physical Music, Handmade, Digital Videos
  - 4.50%: Physical Books, Kitchen, Automotive
  - 4.00%: Amazon Fire Tablet, Kindle, Luxury Stores Fashion, Apparel, Amazon Cloud Cam, Fire TV Edition Smart TVs, Fire TV, Echo, Ring, Watches, Jewelry, Luggage, Shoes, Handbags & Accessories
  - 3.00%: Toys, Furniture, Home, Home Improvement, Lawn & Garden, Pets, Headphones, **Beauty**, Musical Instruments, Business & Industrial Supplies, Outdoors, Tools, Sports, Baby, Amazon Coins
  - 2.50%: PC, PC Components, DVD & Blu-Ray
  - 2.00%: Televisions, Digital Video Games
  - 1.00%: Amazon Fresh, Physical Video Games & Video Game Consoles, Grocery, Health & Personal Care
  - 0.00%: Gift Cards; Wireless Service Plans; Alcoholic Beverages; Kindle subscriptions; Vehicles (leasing/sales); Pet Prescription Medications; restaurant food delivery; Amazon Appstore, Prime Now, Amazon Pay Places; plus a separate "Coach 0.00%" row
  - 4.00%: All Other Categories
- The same live page lists flat-dollar "bounties", for example Prime Free Trial/Paid Membership $12.00, Audible Standard free trial/membership $20.00, Audible Premium Plus Annual $25.00, Amazon Business registration $15.00, Prime Video First Stream $5.00, Amazon Haul first purchase $4.00, Baby/Wedding Registry $3.00. It also lists bonus events (Amazon Fresh first purchase $1.00, Pet Food first purchase $3.00) — [Amazon Associates](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- **"Amazon Games" 20.00%** was the top row of the official table in snapshots from 6 Jan 2023 and 28 Dec 2024, above the 10% Luxury Beauty row — [Wayback 2023-01-06](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ); [Wayback 2024-12-28](https://web.archive.org/web/20241228213258id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ). The live Dec 2026 page has no Amazon Games row — [Amazon Associates](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- In those same 2023 and 2024 tables, generic "Digital Video Games" stood at 2% and "Physical Video Games & Video Game Consoles" at 1%. So the 20% "Amazon Games" category was separate from video games in general — [Wayback 2023-01-06](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- Some third-party 2026 blog guides still say Amazon Games pays 20% and is the "highest paying niche". They do not agree on what it covers (digital game purchases vs. Amazon's Amazon Games division) — [Lasso 2026 guide](https://getlasso.co/amazon-affiliate-commission-rate/); [AzonPress](https://azonpress.com/amazon-affiliate-commission-rates/) (search-snippet level only)
- The old public URL `affiliate-program.amazon.com/help/operating/schedule` now redirects (HTTP 302) to a login-gated page, `/home/account/payment/customratecard`. Wayback captured this redirect on 3 Dec 2026, and a Feb 2026 capture also lands on the sign-in page — [Wayback 2026-12-03](https://web.archive.org/web/20261203040953/https://affiliate-program.amazon.com/help/operating/schedule)
- Adweek (18 May 2026) reported that over the previous several months Amazon cut commission rates "by as much as 50%" for some publishers. It also reported that Amazon removed milestone-based bonuses and reduced reporting tools. The changes reportedly reached the US around 9 March 2026, after Asia-Pacific in late 2025, and "were never publicly announced". Publishers learned of them from account managers — [Adweek](https://www.adweek.com/media/amazon-associates-affiliate-rate-cuts-publishers/). Per a secondary summary, Amazon said the changes affected "a tiny fraction of associates" — [HelloPartner](https://hellopartner.com/affiliates-face-financial-shock-as-amazons-associates-programme-cuts-commission-rates/) (snippet only; not verified in full)

### Inferences
- With Amazon Games gone from the public table, 10% (Luxury Beauty / Luxury Stores Beauty / Amazon Explore) is now the top percentage rate on the public US standard table.
- The new redirect to a per-account "custom rate card", together with Adweek's report of individually negotiated cuts, suggests that some (especially large) accounts may now be paid rates that differ from the public table. The public table is therefore the default, not necessarily what every Associate earns.

### Gaps
- I could not find the exact date Amazon Games was removed (some time between 28 Dec 2024 and Dec 2026). I also found no Amazon statement explaining the removal.
- The live page footer says "© 1996-2025", so the table's last-revision date is unknown.
- I could not see what the login-gated "custom rate card" contains.
- Amazon's own definition of the "Amazon Games" category (which products it covered) was not found. Searches only turned up third-party blog descriptions.

## 2. When was Luxury Beauty introduced, and how has its rate changed?

### Takeaway
Luxury Beauty first appeared as its own 10% category with the **March 2017 overhaul**. That overhaul ended volume-based "Variable Standard Fee" tiers (4% up to 8.5%) and moved to fixed per-category rates. The category has stayed at **10% without interruption** from 2017 to December 2026. It came through the **21 April 2020 cuts** unchanged, while regular Beauty fell from 6% to 3%. "Luxury Stores Beauty" was later added to the same 10% row, as was Amazon Explore. Amazon Coins, which shared the 10% row, was cut to 3% by 2023.

### Cited Findings
- **2017 overhaul:** On 1 Mar 2017 GeekWire reported that Amazon was ending the "Variable Standard Fee", under which Associates could earn up to 8.5% by selling more than 3,131 products a month. It was replaced with category-based fixed rates. Those pushing "digital video games, luxury beauty, and Amazon Coins" stood to keep a higher percentage, while books, physical video games and non-Amazon devices took a "fairly significant cut" — [GeekWire, 1 Mar 2017](https://www.geekwire.com/2017/amazon-quietly-kills-program-rewards-high-volume-affiliate-sellers-favor-flat-commission-structure/)
- Before the change the variable rate started at 4% and scaled to 8.5% with volume — [Written Word Media](https://www.writtenwordmedia.com/changes-to-amazons-affiliate-program/) (search snippet; dates the change 1 March 2017)
- Geniuslink's historical guide says "The Luxury Beauty category spun out of the major April 1st, 2017 update at a solid 10% commission rate which it holds through to today" (written as of 2020). It lists Luxury Beauty among the categories with "NO CHANGE" — [Geniuslink historical guide](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- **Date conflict:** GeekWire dates the change to 1 March 2017. Geniuslink labels it the "April 1st, 2017 update". Geniuslink's dates appear to be the dates of the snapshots it used, so 1 March 2017 is the better-supported effective date — [GeekWire](https://www.geekwire.com/2017/amazon-quietly-kills-program-rewards-high-volume-affiliate-sellers-favor-flat-commission-structure/); [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- Rates that also launched with the 2017 overhaul (Geniuslink): Beauty 6%, Apparel 7%, Furniture/Home/Home Improvement/Lawn & Garden/Pets/Pantry 8%, Headphones and Musical Instruments 6%, Outdoors/Tools 5.5%, Baby/Sports/Health & Personal Care 4.5%, Physical Books 4.5%, Toys 3%, Video Games 1%, All Other 4% — [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- Other high rates that existed for a time: Amazon Fashion Women 10% (Jul 2017, cut to 4% in May 2019); Amazon Echo 7–10% (2015–2019, later 4%); Digital Video Games 10% (2010 to Dec 2017, then 2%); Amazon Coins 10% from 2014 — [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- **May 2019:** Apparel cut from 7% to 4%, and Amazon Fashion Women from 10% to 4%. Luxury Beauty was unchanged — [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- **April 2020 cuts:** Amazon emailed Associates on 14 Apr 2020 about changes effective 21 Apr 2020. Furniture and home improvement went from 8% to 3%, and grocery from 5% to 1% — [CNBC, 14 Apr 2020](https://www.cnbc.com/2020/04/14/amazon-slashes-commission-rates-for-affiliate-program.html)
- The full list of April 2020 cuts: Furniture, Home, Home Improvement, Lawn & Garden, Pets, Pantry 8% → 3%; Headphones, **Beauty**, Musical Instruments, Business & Industrial 6% → 3%; Outdoors, Tools 5.5% → 3%; Sports, Baby 4.5% → 3%; Health & Personal Care 5% → 1%; Amazon Fresh 3% → 1% — [Search Engine Land, 15 Apr 2020](https://searchengineland.com/amazon-affiliate-commission-rates-cut-332966)
- The official table on 27 May 2020 (after the cut) still showed "Luxury Beauty, Amazon Coins | 10.00%", with Beauty at 3.00% — [Wayback 2020-05-27](https://web.archive.org/web/20200527121719id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- Several news summaries note that Luxury Beauty and Amazon Coins kept 10% after the April 2020 cut — [Search Engine Journal](https://www.searchenginejournal.com/amazon-slashes-affiliate-payouts/361610/); [The Register](https://www.theregister.com/2020/04/15/amazon_cuts_affiliate_fees/) (search-snippet level)
- **30 Jun 2021 table:** "Luxury Beauty, Luxury Stores Beauty, Amazon Coins | 10.00%". This is the first appearance of Luxury Stores Beauty in the snapshots checked here. Luxury Stores Fashion was added at 4% — [Wayback 2021-06-30](https://web.archive.org/web/20210630224631id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- **6 Jan 2023 table:** "Amazon Games | 20.00%" was added. The 10% row now read "Luxury Beauty, Luxury Stores Beauty, Amazon Explore", and Amazon Coins had moved to the 3% row — [Wayback 2023-01-06](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- **Dec 2026 (live):** The 10% row is unchanged (Luxury Beauty, Luxury Stores Beauty, Amazon Explore). Amazon Games has been removed — [Amazon Associates](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)

### Timeline summary (US, Luxury Beauty vs. comparators)
| Date | Luxury Beauty | Beauty | Apparel | Video games (physical / digital) | Other high rows |
|---|---|---|---|---|---|
| Before Mar 2017 | no separate category (volume tiers 4–8.5%) | — | — | Digital Video Games 10% | Amazon Coins 10% |
| Mar/Apr 2017 | 10% (new) | 6% | 7% | 1% / 10% (digital cut to 2% Dec 2017) | Coins 10% |
| May 2019 | 10% | 6% | 4% | 1% / 2% | Coins 10% |
| 21 Apr 2020 | 10% (unchanged) | 3% | 4% | 1% / 2% | Coins 10% |
| Jun 2021 | 10% (+ Luxury Stores Beauty) | 3% | 4% | 1% / 2% | Coins 10% |
| Jan 2023 – Dec 2024 | 10% (+ Amazon Explore) | 3% | 4% | 1% / 2% | Amazon Games 20%; Coins 3% |
| Dec 2026 | 10% | 3% | 4% | 1% / 2% | Amazon Games removed; 10% is the top row |

Sources for the table: [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/); [GeekWire](https://www.geekwire.com/2017/amazon-quietly-kills-program-rewards-high-volume-affiliate-sellers-favor-flat-commission-structure/); [SEL](https://searchengineland.com/amazon-affiliate-commission-rates-cut-332966); Wayback snapshots [2020](https://web.archive.org/web/20200527121719id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ), [2021](https://web.archive.org/web/20210630224631id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ), [2023](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ), [2024](https://web.archive.org/web/20241228213258id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ); [live page](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ).

### Inferences
- Luxury Beauty is one of the few categories whose rate has never changed since the 2017 restructuring. As other categories were cut (2017, 2019, 2020), the gap widened from roughly 1.7× regular Beauty (10% vs. 6%) to more than 3× (10% vs. 3%).
- The rate followed the Luxury Beauty storefront into the newer "Luxury Stores" program (launched by Amazon around 2020; launch date not verified here). Luxury Stores Beauty got 10%, but Luxury Stores Fashion got only 4%. So the 10% looks tied to prestige *beauty* specifically, not to "luxury" as such.

### Gaps
- I did not see Amazon's own Feb/Mar 2017 notice listing Luxury Beauty's launch rate. The 2017 rate comes from GeekWire, which reproduced Amazon's rate table as an image I could not read, and from Geniuslink.
- I did not verify the exact dates when Luxury Stores Beauty was added (between May 2020 and Jun 2021) or when Amazon Explore and Amazon Games were added and Coins cut (between Jul 2021 and Jan 2023).

## 3. What does Amazon say about why rates differ by category?

### Takeaway
Amazon has never publicly explained why any *particular* category (including Luxury Beauty) gets a particular rate. Its official statements are generic. In 2017 it said fixed category rates made the fee structure "clearer". In 2020 a spokesperson said Amazon "regularly evaluates its program offerings to ensure it's competing with the broader industry", calling such evaluations "standard industry practice", and declined to say whether COVID-19 played a role.

### Cited Findings
- 2017: Amazon said the move to a fixed-rate-only model responded to "feedback from associates that the advertising fee structure could be made clearer, especially with respect to understanding which products are in fixed-fee categories and which products are in tiered-fee categories" — [GeekWire](https://www.geekwire.com/2017/amazon-quietly-kills-program-rewards-high-volume-affiliate-sellers-favor-flat-commission-structure/)
- 2020: "The spokesperson said Amazon regularly evaluates its program offerings to ensure it's competing with the broader industry and added that such rate evaluations are a standard industry practice." The spokesperson "declined to comment on whether the decision was a result of the coronavirus pandemic" — [CNBC](https://www.cnbc.com/2020/04/14/amazon-slashes-commission-rates-for-affiliate-program.html)
- Amazon's 14 Apr 2020 email to Associates gave no reasons. It only announced Operating Agreement changes effective 21 Apr 2020 and pointed to a "What's Changed" page — [CNBC (email text)](https://www.cnbc.com/2020/04/14/amazon-slashes-commission-rates-for-affiliate-program.html)
- "Amazon has not commented on whether the coronavirus pandemic played a role in informing the new rate structure" — [Search Engine Land](https://searchengineland.com/amazon-affiliate-commission-rates-cut-332966)
- Context: the April 2020 cut came alongside Amazon removing third-party affiliate networks (Skimlinks, Sovrn) and pausing commerce-marketing deals with publishers such as BuzzFeed and Vox, during COVID-era fulfillment strain — [Search Engine Land](https://searchengineland.com/amazon-affiliate-commission-rates-cut-332966)
- Industry commentary: Geniuslink's CEO frames the cuts as ordinary business: "if they can cut commission rates with little to no forecasted downside then why wouldn't they?" He notes the average Amazon.com commission rate peaked at 9.25% in mid-2012 and fell to 3.14% by early 2020 — [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- The 2020 cuts hit everyday, high-volume categories hardest (grocery, health and personal care, Amazon Fresh down to 1%) — [Search Engine Land](https://searchengineland.com/amazon-affiliate-commission-rates-cut-332966)

### Inferences
- The pattern fits margin- and demand-based pricing, though Amazon has not confirmed this. Low-margin, high-volume or price-competitive goods (grocery, health and personal care, consoles, TVs, PCs) get 1–2.5%. Amazon's own ecosystem products and services, and high-margin prestige beauty, get the higher rates. Treat this as an analyst inference, not an Amazon statement.
- "Competing with the broader industry" suggests rates are benchmarked against competing affiliate programs per category. Prestige beauty brands sold elsewhere commonly offer higher affiliate rates, which may explain why Luxury Beauty was kept at 10%. I found no source that documents this link.

### Gaps
- I found no Amazon statement specifically about Luxury Beauty's rate, and no Amazon FAQ explaining category rate-setting. The Associates help pages describe the rates but not the reasoning.
- I could not read Amazon's "What's Changed" comparison pages for 2017 or 2020 (login or blocked).

## 4. Which other categories are high, and why?

### Takeaway
Besides Luxury Beauty, the high payouts are (a) **Amazon's own ecosystem products and services**: Amazon Games at 20% (2023–2024, since removed), Amazon Explore at 10%, Amazon Coins at 10% until about 2021–22, and large flat bounties for Prime, Audible and Amazon Business sign-ups ($12–$25), and (b) **Luxury Stores Beauty** at 10%. Amazon gives no reasons. These are categories where Amazon earns the full margin (first-party digital goods and services) or wants to acquire subscribers.

### Cited Findings
- Amazon Games 20% (Jan 2023 and Dec 2024 snapshots); Amazon Explore 10% (Jan 2023 onward); Amazon Coins 10% (2014 to at least Jun 2021), then 3% by Jan 2023 — [Wayback 2023](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ); [Wayback 2021](https://web.archive.org/web/20210630224631id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ); [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)
- Current bounties include Prime Free Trial or Paid Membership $12, Audible Standard trial/membership $20, Audible Premium Plus Annual $25, Amazon Business account $15, Prime Video first stream $5 — [Amazon Associates](https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- In Jan 2023 Amazon ran a promotional Prime Video Free Trial bounty of $10, up from $2, for 1 Sep to 31 Dec 2022 — [Wayback 2023](https://web.archive.org/web/20230106094051id_/https://affiliate-program.amazon.com/help/node/topic/GRXPHT8U84RAYDXZ)
- Historically, even higher rates existed for niche or owned properties: Magazines 25% (2012–2013), Endless.com/smallparts.com 15% (2010–2012) — [Geniuslink](https://geniuslink.com/blog/amazon-affiliate-commission-rates-historical-guide/)

### Inferences
- The high-rate categories are mostly Amazon-owned digital or service products (Games, Coins, Explore, Prime, Audible), where the marginal cost is low and customer lifetime value is high, plus prestige beauty, which carries high retail margins. Amazon does not state this rationale.

### Gaps
- I found no Amazon statement on why Amazon Games was set at 20% or why it was removed. I also did not confirm whether Amazon Explore (live virtual experiences) is still an active service, even though it remains in the 10% row.
- Other marketplaces: the Canadian table reportedly groups Luxury Beauty with Beauty, Apparel, Jewelry, Luggage, Shoes and Handbags at 10% — [Amazon.ca Associates](https://associates.amazon.ca/help/node/topic/GRXPHT8U84RAYDXZ) (search snippet only; not verified)
