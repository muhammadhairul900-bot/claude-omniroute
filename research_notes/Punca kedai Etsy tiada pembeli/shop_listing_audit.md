# Shop and Listing Audit: LITTLEBLOOMSByLegacy (Etsy, Malaysia), observed 2026-12-08

Method: live scrape of the shop home page and both listing URLs on 2026-12-08 (~15:26 UTC), plus Etsy's structured listing record (via Firecrawl's Alexandria etsy-com provider), measured against Etsy Seller Handbook / Help Center / House Rules pages fetched the same day. Seller-only data (views, search impressions, traffic sources, conversion rate, search visibility dashboard flags) is not public and is marked unknown.

## 1. What each active listing shows to a buyer today

### Takeaway
Only one listing is active (the new $2.99 kids' flower coloring book); the older $2.00 "Tropical Flowers" listing is no longer available. Several live details differ from what the owner described: the price is **$2.99, not $4.99**, the title is a **shortened 9-word version**, and the tag set differs from the intended tags (one tag is truncated to "flower colouring b"; "flower coloring book", "flower coloring page" and "kids coloring book" are not present).

### Cited Findings
**Shop-level counts**
- Shop home shows "All (1)": exactly one active item, "Printable Flower Coloring Book for Kids: 30 Real Blooms", $2.99, Digital Download. Shop shows 1 sale, 5.0 (1) rating, "New on Etsy", 1 admirer, "On Etsy since 2026", latest activity Dec 4, 2026 (made a shop announcement, updated policies, added an item). — [Shop home](https://littlebloomsbylegacy.etsy.com)

**Old listing (4621787900, "Tropical Flowers Coloring Book - 30 Beautiful Flower Designs")**
- The URL now returns "Sorry, this item is unavailable." and shows similar items/ads from other sellers. So it has been deactivated or removed. The "10 people have this in their cart" note no longer shows. — [Old listing URL](https://www.etsy.com/listing/4621787900/flower-colouring-book)
- The shop's only review (5 stars, "Muhammad", Nov 20, 2026) is still attached to that unavailable listing. It shows on the shop page and on the new listing under "All reviews from this shop (1)". The new listing itself says "Be the first to review this item / No reviews yet." — [Shop home](https://littlebloomsbylegacy.etsy.com); [Main listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- The review text is repeated word for word inside the one review ("Beautiful coloring book! I love the colorful tropical flower designs. The cover is lovely and eye-catching. A wonderful product for anyone who enjoys coloring flowers." appears twice, then "Thank you!"). — [Shop home](https://littlebloomsbylegacy.etsy.com)

**Main listing (4632032146)**
- Title (live): "Printable Flower Coloring Book for Kids: 30 Real Blooms". That is 9 words, not the longer title the owner described ("...of Malaysia & the World, Fun Facts, PDF"). — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids); [Etsy listing record via Alexandria](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Price: $2.99 USD (product:price:amount 2.99). There is no sale price and no variations. The owner's stated price was $4.99, so it appears to have been lowered (when is unknown). — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Listed on Dec 4, 2026, 08:04 UTC (created_at). Last updated Dec 8, 2026, 15:22 UTC, minutes before this audit, so the owner is still editing it. — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Category: Books, Movies & Music > Books > Coloring Books (taxonomy 339). — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Photos: 13 images plus 1 product video (the scraper could not play the video: "Hm, we're having trouble loading this video". Whether real buyers can play it is unknown). — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- First photo: a flat book-cover graphic ("Flowers Coloring Book... 30 Beautiful Flowers of Malaysia & the World", with hibiscus, lotus, plumeria, heliconia and butterflies), **988 x 1280 px, portrait**. Images 2–13 are 3000 x 2250 (4:3 landscape). Photo 2 is a second cover variant, and photo 11 is a third cover-style graphic ("17 MB PDF"). The others are a before/after Heliconia page, a contents list, "What's Inside?" counts, an open-book spread, a single Hibiscus page, puzzles, passport/hunt/certificate, a "More than colouring" benefits graphic, a puzzles collage and a how-to-download graphic. — [Listing record images](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Tags (13 present): "flower colouring b" [truncated], "homeschool printable", "homeschool art", "first grade activity", "coloring bookmarks", "kids coloring pages", "screen free activity", "parts of a flower", "nature study kids", "botanical coloring", "tropical flowers", "rainy day activity", "printable coloring". Compared with the intended list, these are missing: "flower coloring book", "flower coloring page", "kids coloring book". Added: "homeschool art", "first grade activity". — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Materials: empty. Shop section: none (section_id null). when_made: "2020–2026". — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Item details: "Digital download", "Digital file type(s): 2 PDF", Width 21.6 cm, Height 27.9 cm, Depth 0.1 inches (cm and inches mixed). — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Page meta description reads "Ships from United States", and the listing record shows ships_from_country "US", although the shop is located in Malaysia. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Description opening: "A printable flower coloring book for kids aged 6–8, with 30 real flowers from Malaysia and around the world. Colour each one, learn its name and discover a fun fact on every page." It is followed by structured sections (WHAT'S INSIDE, GREAT FOR, HOW IT WORKS, PLEASE NOTE), mentions fact sources (Kew POWO, NParks, FRIM, Britannica, ASPCA, Queensland Health), the personal/family-use licence, and a disclosure that "Illustrations were made with the help of digital tools, then checked and refined by hand." — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- Delivery / returns: "Instant Download... Instant download items don't accept returns, exchanges or cancellations." Klarna "4 payments" is offered. Favorites: 1. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- "You may also like" on the listing shows competing ads. Examples: a 50-page adult color-by-number flower book on sale at $3.46 (was $13.85), a "Beautiful Flowers" 30-image book at $4.99, and 200 floral pattern pages at $5.50. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

### Inferences
- The live listing has already moved away from the owner's description (price, title, tags), probably through recent edits (updated today). Any advice should be based on the live state, not the owner's notes.
- "flower colouring b" looks like "flower colouring book" (21 characters) cut at Etsy's 20-character tag limit. That leaves a non-word tag that matches no real query. The main head term "flower coloring book" (US spelling) is not a tag, although it is partly covered by the title "Flower Coloring Book".
- The cover-style first photo shows the product clearly, but it is a portrait image with text on it. Etsy search thumbnails are landscape, so the cover is likely cropped in search results. That is unverified because no search-result screenshot was taken.
- "Ships from United States" on a digital item from a Malaysian shop is probably a quirk of how Etsy handles digital items or the shop's settings. Its effect on buyers is unknown.

### Gaps
- Views, visits, search impressions, click-through and conversion: not public (the listing record's views field is null).
- Whether the video plays for real buyers. The scraper environment could not load it.
- Alt text on each image: not visible. The "May include:" captions are Etsy-generated.
- Whether attributes (e.g., age group, subject, holiday) are filled: not visible beyond the item-details block.

## 2. How long the main listing has been live and how much search exposure it could have had

### Takeaway
The main listing has been live about **4 days 7 hours** (Dec 4, 08:04 UTC to Dec 8, 15:26 UTC). Etsy says a new listing's recency boost lasts only "a few hours to a few days". After that, ranking depends on engagement and conversion, and with zero sales on this listing there is no engagement data to push it up. Four days is too short to conclude that the listing "doesn't sell".

### Cited Findings
- "When a new listing is created, it gets a small, temporary boost in search results so that Etsy search can learn more about how buyers interact with it... This temporary boost can last anywhere from a few hours to a few days... Regularly renewing your items or creating new listings just to get this small boost isn't an effective search optimization strategy." — [How Etsy Search Works (Seller Handbook, updated Aug 2025)](https://www.etsy.com/seller-handbook/article/375461474487)
- Etsy ranks matching listings on relevancy, shop quality, listing quality, customer service quality, language, listing engagement rate (how many viewers buy) and recency, and personalises results with Context Specific Ranking. — [How Etsy Search Works](https://www.etsy.com/seller-handbook/article/375461474487)
- "Searching for your own listings and comparing the results over time or across devices isn't an effective way to determine where your listings are appearing in search." Etsy recommends using shop stats and the traffic details page instead. — [How Etsy Search Works](https://www.etsy.com/seller-handbook/article/375461474487)
- "New listings will still be shown in search even if they don't have any reviews or ratings yet, as long as they don't have any other listing or shop quality issues." — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- Changes "can take up to one day to reflect in search." — [How to Use the Etsy Search Visibility Page (Help Center)](https://help.etsy.com/hc/en-us/articles/25869947521175-How-to-Use-the-Etsy-Search-Visibility-Page)
- Listing created Dec 4, 2026, 08:04 UTC. Last updated Dec 8, 2026, 15:22 UTC. 1 favorite. — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

### Inferences
- The recency boost has probably already ended or is ending. Etsy gives no numbers, so the actual impressions received are unknown.
- Frequent edits (it was updated again today) are not penalised in any guidance found, but each change takes up to a day to show in search. Rapid back-and-forth edits make results hard to read.
- With no sales history and a single listing, the shop has little engagement data. Etsy says it rewards listings that convert, which is a slow start for any new shop.

### Gaps
- Real impressions or views for the listing. These are only in the owner's Shop Manager Stats.
- Whether the owner's Search Visibility page flags any listing or shop quality issues. It is visible only to the owner.

## 3. Etsy's official guidance vs. this shop

### Takeaway
The shop meets several basics: a shop icon and banner, an about section with video, an instant-download return statement, a specific category, 13 tags, 13 photos plus video, and a structured description. It falls short of Etsy's written guidance on the **first photo** (below the 2000 px recommendation, portrait, text-heavy cover), **tags** (one broken tag, head terms missing), **shop sections** (one section exists but is empty, and the listing is not in it), **shop policies** (a minimal public policy block, no FAQ visible) and a **shop title** that does not describe what the shop sells.

### Cited Findings
**First photo / photos**
- Priority-placement requirements include: the primary photo is high resolution ("we recommend a width and height of 2000 pixels or more"), "a singular image of a finished product (no collaged or stitched together images)", clear and well-lit, the category as specific as possible, and the listing has a return policy even if "No returns". — [Search Visibility Page (Help Center)](https://help.etsy.com/hc/en-us/articles/25869947521175-How-to-Use-the-Etsy-Search-Visibility-Page)
- "If you're looking to optimize your first listing for search engines, avoid text overlays, collages, or using a collection of images for your first thumbnail." Up to 20 photos are allowed. Include lifestyle images. The first photo must be at least 635 px to avoid ranking lower, and 2000 px or more is recommended. — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- Shop status: the first photo is 988 x 1280 (meets the 635 px minimum, below the 2000 px recommendation), a portrait cover graphic with large title text. No photo shows the printed product in use (e.g., a child colouring a printed page). The open-book spread is the closest to a mockup. — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

**Title**
- Guidance: name the item clearly, put the most important traits first, "consider using less than 15 words", move subjective words like "perfect"/"beautiful" to the description, avoid repeating words, and leave out price/shipping info. "Shoppers only see the first few words of your title when they're looking at search results." — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014); [New Guidance for Listing Titles](https://www.etsy.com/seller-handbook/article/1399426136697)
- Search engines show only the first 50–60 characters of a page title. — [SEO for Shop and Listing Pages (Help Center)](https://help.etsy.com/hc/en-us/articles/115015663987-Search-Engine-Optimization-SEO-for-Shop-and-Listing-Pages)
- Shop status: the live title (9 words, ~55 characters) follows this guidance. It names the item ("Flower Coloring Book"), the audience ("for Kids") and the format ("Printable"). "Malaysia" no longer appears in the title. It is in the description and the first photo. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

**Tags and attributes**
- "You should add 13 tags to all of your listings. Your tags should be multi-word phrases and use natural-sounding language... If you can't imagine someone typing a phrase into Google, it shouldn't be in your tags." Attributes act like tags, and a phrase already in the attributes does not need its own tag. — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- Etsy considers title, tags, attributes, descriptions, first photo and reviews in query matching. Exact matches may rank higher. — [How Etsy Search Works](https://www.etsy.com/seller-handbook/article/375461474487)
- Shop status: 13 tags are used, but "flower colouring b" is truncated and not a natural phrase. "flower coloring book", "kids coloring book" and "flower coloring page" are absent. Materials are empty. — [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

**Description**
- Guidance: put essential info at the top, use relevant keywords in the first few sentences, don't copy the title word for word, use bullets or short paragraphs, and tell a story. — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- Shop status: the description follows this guidance. Keywords appear in the first sentence ("printable flower coloring book for kids"), the sections use bullets, and it covers the brand story, printing instructions and licence. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

**Shop completeness**
- Shop quality: "your shop should have a shop icon". If a shop is not complete, its listings' search visibility "may be impacted". — [How Etsy Search Works](https://www.etsy.com/seller-handbook/article/375461474487); [Search Visibility Page](https://help.etsy.com/hc/en-us/articles/25869947521175-How-to-Use-the-Etsy-Search-Visibility-Page)
- "Having shop policies has a positive effect on your search placement and using Etsy's shop policies template can give you an additional boost." — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- The about section and shop title are places to tell the shop's story. The shop title works best as "a tagline or slogan, or a concise description of what you sell". The shop announcement "appears under the listings on your shop homepage... Keep your announcement short and sweet." — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014); [How to Add a Shop Announcement and Shop Title](https://help.etsy.com/hc/en-us/articles/360000343708-How-to-Add-a-Shop-Announcement-and-Shop-Title)
- Shop status: it has a banner, shop icon and owner avatar. The about section has a video and a long story ("Welcome to Little Blooms by Legacy... Where Little Dreams Bloom"). The shop title/tagline is "Growing Creativity, One Colour at a Time🌺", which is a slogan and does not name the product (no "coloring book" or "printable"). The public shop policies show only payment methods and "Returns & exchanges: See item details for return and exchange eligibility." No FAQ section was visible in the scrape. The shop announcement text was not captured, although the activity log says one was made on Dec 4. — [Shop home](https://littlebloomsbylegacy.etsy.com)
- Shop sections: one section, "Digital book", exists with 0 active listings. The main listing is not assigned to it (section_id null). — [Etsy shop sections record](https://littlebloomsbylegacy.etsy.com); [Listing record](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- "Diversifying your inventory and trying lots of different relevant tags on your listings gives you the opportunity to match with more searches." — [How Etsy Search Works](https://www.etsy.com/seller-handbook/article/375461474487)

### Inferences
- The most concrete, guidance-backed fixes are: a 2000 px+ first photo (Etsy's 4:3 landscape listing images such as photos 2–13 already meet this), fixing the broken tag and adding the head-term tags, putting the listing in its section, and filling the shop policies and FAQs using Etsy's template.
- Having only one active listing limits how many searches the shop can match, according to Etsy's own "diversify inventory" guidance.
- Price positioning: at $2.99 it is among the cheaper options next to competitors shown in the ads ($3.46–$5.50). Low price alone is therefore unlikely to be the barrier, and the $4.99 → $2.99 drop may not have been needed. This is an inference, not tested.

### Gaps
- Whether Etsy's shop policies template is used, and the full policy text (privacy, FAQs). Only the summary block was captured.
- Shop announcement wording: not captured.
- Whether the owner's Search Visibility dashboard shows any title-suggestion or photo warnings.

## 4. Trust gaps a buyer would see

### Takeaway
A first-time buyer sees: a brand-new shop ("New on Etsy", 1 sale, 1 review), **zero reviews on this listing**, a lone shop review that belongs to a now-unavailable product and repeats its own text, and an about-section link labelled "shop-website" that actually opens a personal WhatsApp chat (wa.me with a Malaysian phone number). The duplicate-product problem (two versions at $2.00 and $4.99) has been resolved, because the old listing is unavailable.

### Cited Findings
- Shop header: "1 Sale", "5.0 (1)", "New on Etsy", "1 Admirer". — [Shop home](https://littlebloomsbylegacy.etsy.com)
- Main listing: "Be the first to review this item. No reviews yet." — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)
- The only shop review references "Tropical Flowers Coloring Book - 30 Beautiful Flower Designs", which is now unavailable. The review body repeats the same three sentences twice. — [Shop home](https://littlebloomsbylegacy.etsy.com); [Old listing](https://www.etsy.com/listing/4621787900/flower-colouring-book)
- The about section's link labelled "shop-website" points to wa.me/601…, a WhatsApp click-to-chat link (full number not reproduced here). — [Shop home](https://littlebloomsbylegacy.etsy.com)
- Good reviews "help give them confidence to purchase from your shop". Star Seller "serves as a further trust signal to buyers and can drive increased conversion". — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- "Shoppers come to Etsy to buy from real people. Getting to see the person behind the products can give them greater confidence." — [Anatomy of a Well-Crafted Etsy Listing](https://www.etsy.com/seller-handbook/article/1347574487014)
- On the positive side, the listing shows Etsy Purchase Protection, Klarna, and a clear instant-download explanation, and the description discloses that digital tools were used for the illustrations. — [Listing](https://www.etsy.com/listing/4632032146/printable-flower-coloring-book-for-kids)

### Inferences
- A "shop-website" label that opens WhatsApp may confuse buyers who expect a website. It also exposes a personal phone number publicly and invites contact off Etsy. A neutral buyer may see this as less professional. Etsy Messages are the expected channel.
- The duplicated review text and its link to an unavailable product may make the only review look less convincing. That is a subjective buyer-perception point.
- The "Ships from United States" meta text conflicts with "Malaysia" on the shop header. This is a small inconsistency that buyers may or may not notice.

### Gaps
- Whether Etsy's policies restrict a WhatsApp link in the about-section links. I did not retrieve the current text of Etsy's fee-avoidance / off-platform contact rule (the current Fees & Payments page summary did not include it). The report writer should not state that this is a violation without that text.
- Buyer-side reaction data (e.g., bounce on the listing). Not public.

## 5. Anything that could hurt the shop with Etsy (reviews policy, duplicate listings)

### Takeaway
Etsy prohibits "shilling". That includes a friend or family member buying and leaving a "biased, inauthentic, or untruthful positive review", and friends-and-family transactions where "the sole purpose of the transaction" is a review or where the buyer shares a material connection with the shop. Honest friends-and-family purchases are allowed. Whether the shop's single review falls under these rules cannot be determined from public data. The duplicate-listing concern is resolved, because the old listing is no longer available.

### Cited Findings
- Shilling includes when a seller "has a friend or family member purchase an item and leave a biased, inauthentic, or untruthful positive review", compensates third parties for positive reviews, or uses extra accounts ("sock puppetry"), including "deceptively favoriting the first account's shop or listings". — [Shilling – House Rules](https://www.etsy.com/legal/policy/shilling/243317364583)
- Friends and family transactions are not shilling only if: the transaction occurs on Etsy, "the buyer and seller may not share a material connection (such as a shared bank account, credit card, or financial interest in the shop being reviewed)", the buyer is not compensated, and "the sole purpose of the transaction may not be to leave a review." — [Shilling – House Rules](https://www.etsy.com/legal/policy/shilling/243317364583)
- Reviews may not "include shilling or otherwise falsely inflate a shop's review score" or "undermine the integrity of the Reviews system". Etsy "may take actions that limit the visibility of your shop, listings or ads". (Seller Policy last updated Oct 5, 2026.) — [Seller Policy – House Rules](https://www.etsy.com/legal/sellers/)
- Offering a buyer goods or compensation in exchange for a positive review is listed as extortion. — [Extortion – House Rules](https://www.etsy.com/legal/policy/extortion/239966959186)
- Old listing 4621787900 now shows "Sorry, this item is unavailable", so only one version of the product is for sale. — [Old listing](https://www.etsy.com/listing/4621787900/flower-colouring-book)

### Inferences
- If the Nov 20 review came from a family member, or from someone who shares a payment method or household finances with the owner, or was bought mainly to seed a review, it could fall under shilling. If it came from an independent buyer, it is fine. Public data cannot tell these apart. The report should state the rule and let the owner judge, not assume either way.
- The same rule covers favourites from the owner's own extra accounts. The shop has 1 admirer and the listing has 1 favorite. Who they are is unknown.
- With the duplicate listing gone, no current duplicate-listing risk is visible.

### Gaps
- Identity or relationship of the reviewer and favoriters: unknown, and deliberately not investigated (private).
- Whether Etsy has applied any visibility limit to the shop: not public. Only the owner's Shop Manager and policy-violations page would show it.
- Current wording of Etsy's fee-avoidance / off-Etsy-contact rule (see Section 4 gap).
