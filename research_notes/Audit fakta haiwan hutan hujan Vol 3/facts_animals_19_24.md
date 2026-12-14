# Fact audit: Vol. 3 "Rainforest Animals of Malaysia", animals 19-24 (book pp. 23-28)

Printed text was read from `data/animals.py`, `data/facts_v1.py` and the rendered PDF (pdftotext pp. 23-28). The PDF matches the data files word for word. None of the six animals has a "verify" note in the data. All six print the range "Peninsula, Sabah & Sarawak" (range="both").

Tool note: WebFetch could not reach wikipedia.org, guinnessworldrecords.com or reptile-database.reptarium.cz, because these hosts are not on the session's allowed network list. Wikipedia pages were read through Firecrawl scrape. Most other claims are checked against search-result snippets (marked "search snippet"). AmphibiaWeb returned a bot-check page when scraped, so its content is known only from a search snippet.

## Summary of required changes (priority order)

1. **p23 Hanging parrot, Fact 2 is WRONG.** Females also have a blue crown patch, though it is smaller. Only the red throat is male-only.
2. **p28 Orchid mantis, Fact 3 is inaccurate.** The source says the colour changes "between pink and brown" to match the background. It does not say "from white to pink or brown".
3. **p27 Atlas moth, Fact 2 is a minor fix.** The adult lifespan is about 1-2 weeks, not "about a week". The Malay name "Rama-rama Atlas" is unverified; the only Malay name found is "Rama-rama gajah" (Wikimedia Commons).
4. **p24 Python, Fact 1: optional nuance.** It is the longest snake but not the heaviest (the green anaconda is heavier). The current sentence is correct as printed. The genus Malayopython is correct.
5. **p26 Birdwing, Fact 3: optional precision.** "Dutchman's pipe" is a loose common name. The real host plants are *Aristolochia foveolata* and *A. acuminata* (pipevines).
6. **p25 Frog: no errors found.** The Malay name "Katak Terbang" is a generic term for any flying frog.

---

## Animal 19: Blue-crowned Hanging Parrot (p23)

### Takeaway
Most fields are correct. Fact 2 is wrong: both sexes have a blue crown (the female's is smaller and duller), and only the male has the red throat.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Blue-crowned Hanging Parrot | OK | – | https://datazone.birdlife.org/species/factsheet/blue-crowned-hanging-parrot-loriculus-galgulus/details (search snippet) |
| Malay: Serindit | OK. "Serindit Melayu" is a fuller form that is also in use | Keep "Serindit" (optionally "Serindit Melayu") | https://singaporebirds.com/species/blue-crowned-hanging-parrot (search snippet) |
| Sci: Loriculus galgulus | OK | – | https://datazone.birdlife.org/species/factsheet/blue-crowned-hanging-parrot-loriculus-galgulus/details |
| Range: Peninsula, Sabah & Sarawak | OK. Range covers S Thailand, Peninsular Malaysia, Singapore, Sumatra and Borneo | – | https://parrots.org/encyclopedia/blue-crowned-hanging-parrot/ (search snippet) |
| Home: Forest and gardens | OK (forest canopy; also visits wooded gardens and plantations) | – | https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268 (forest canopy, scraped summary) |
| Eats: Nectar, flowers and fruit | OK (NParks calls it a nectarivore) | – | https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268 |
| Awake: Day | OK (diurnal bird; it roosts at night) | – | https://parrots.org/encyclopedia/blue-crowned-hanging-parrot/ (implied by roosting account) |
| Fact 1: "It sleeps hanging upside down from a branch, like a bat." | OK. Upside-down roosting from both feet is typical of the genus | – | https://en.wikipedia.org/wiki/Hanging_parrot ; https://parrots.org/encyclopedia/blue-crowned-hanging-parrot/ (search snippets) |
| Fact 2: "Only the male has a blue crown and a red throat patch." | **WRONG.** The female also has a blue crown spot, smaller than the male's. Only the red throat is male-only | "Only the male has a red throat patch. Both have a blue spot on the head." (16 words) | https://birdforum.net/opus/Blue-crowned_Hanging-Parrot ; https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268 (females "lack certain colours") |
| Fact 3: "It drinks nectar from flowers high in the trees." | OK | – | https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268 |
| Real Colours: Green, Blue crown, Red throat, Yellow back | OK for an adult male. The art must show the red throat, i.e. a male. Optional addition: a red rump, present in both sexes | Optionally add "Red rump" | https://birdforum.net/opus/Blue-crowned_Hanging-Parrot (search snippet: "both sexes have a blue crown and red rump") |
| Tip: "Wild birds should fly free. Never keep wild birds in cages." | OK. The species is heavily trapped as a cage bird | – | https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268 |
| IUCN | Least Concern. Printing it is optional | – | https://datazone.birdlife.org/species/factsheet/blue-crowned-hanging-parrot-loriculus-galgulus/details |

### Inferences
- Because the colour list includes "Red throat", the illustration should be a male. A colouring-key note could add "(male)".

### Gaps
- No Malaysian (MyBIS or MNS) page was opened to confirm "Serindit" as the official Malaysian checklist name. Evidence for it comes from Singapore sources.

---

## Animal 20: Reticulated Python (p24) – PRIORITY

### Takeaway
All printed content is accurate. *Malayopython reticulatus* is the current name (Reynolds et al. 2014) and is used by the Reptile Database. It is the longest snake by length; the green anaconda is heavier. The Malay name "Ular Sawa" is acceptable, and "Ular Sawa Batik" is the species-specific form.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Reticulated Python | OK | – | https://en.wikipedia.org/wiki/Reticulated_python (Firecrawl) |
| Malay: Ular Sawa | Acceptable but generic: "ular sawa" covers pythons in general. The species-specific name is "Ular Sawa Batik" | Recommend "Ular Sawa Batik" | https://singapore.biodiversity.online/taxo4254/mainSpace/Python%20reticulatus.html (search snippet: "Ular Sawa Batik (ms)") |
| Sci: Malayopython reticulatus | OK. Reynolds, Niemiller & Revell 2014 (Mol. Phylogenet. Evol. 71:201-213) moved it from *Python* to *Malayopython*. Subsequent authors and the Reptile Database accept this; *Python reticulatus* is an older synonym | – | https://en.wikipedia.org/wiki/Reticulated_python (Firecrawl: taxonomy section and synonym list) |
| Range: Peninsula, Sabah & Sarawak | OK. PERHILITAN manages the species in Peninsular Malaysia, and a field study took place in Lower Kinabatangan, Sabah | – | https://cites.org/sites/default/files/eng/com/ac/31/Docs/E-AC31-14-03-A.pdf (PERHILITAN report, search snippet); https://orca.cardiff.ac.uk/152386/15/2022burgerphd.pdf (Sabah study, search snippet) |
| Home: Forest, rivers and even towns | OK. Rainforests and woodland near rivers and lakes; attracted to rats in urban areas and found in city drains in Malaysia | – | https://en.wikipedia.org/wiki/Reticulated_python ; https://nst.com.my/amp/news/2015/10/106369/snakes-city (search snippet) |
| Eats: Rats, birds and other animals | OK. Small pythons eat mainly rats and other small mammals; larger ones take bigger mammals; birds occasionally | – | https://en.wikipedia.org/wiki/Reticulated_python (Diet section); https://www.mybis.gov.my/art/123 (search snippet) |
| Awake: Mostly night | Plausible. The only source found that says "primarily nocturnal" is low quality | Keep. Mark unverified against a primary source | https://a-z-animals.com/animals/reticulated-python/ (search snippet; weak source) |
| Fact 1: "The reticulated python is the longest snake in the world." | OK by **length**. It is the third heaviest, after the green anaconda and Burmese python. NHM: "regularly exceeds 6.25 m". Guinness lists it as the longest species | Keep. Optional longer version: "It is the longest snake in the world. The green anaconda is heavier." (16 words) | https://en.wikipedia.org/wiki/Reticulated_python ; https://www.nhm.ac.uk/discover/what-is-the-biggest-snake-in-the-world.html ; https://www.guinnessworldrecords.com/world-records/70275-longest-snake (search results) |
| Fact 2: "It is not venomous. It squeezes its food instead." | OK. It is a non-venomous constrictor | – | https://en.wikipedia.org/wiki/Reticulated_python |
| Fact 3: "It is a very good swimmer." | OK. An "excellent swimmer… reported far out at sea" | – | https://en.wikipedia.org/wiki/Reticulated_python |
| Real Colours: Yellow-brown, Black net lines, Pale spots | OK. A complex net ("reticulated") pattern of diamonds with pale/light centres on a brown-yellow ground | – | https://en.wikipedia.org/wiki/Reticulated_python (colour pattern section) |
| Tip: "stay back and tell a grown-up. Never touch it." | OK. Large pythons can cause serious bites | – | https://en.wikipedia.org/wiki/Reticulated_python |
| IUCN | Least Concern. Also CITES Appendix II (traded for its skin). Recommend not printing | – | https://en.wikipedia.org/wiki/Reticulated_python |

### Inferences
- The Guinness URL cited in facts_v1.py appears in search results, so it exists. Its content could not be opened (host blocked).

### Gaps
- The Reptile Database page could not be opened (host blocked); its acceptance of *Malayopython* is known only from Wikipedia.
- No primary source was found for "mostly nocturnal".

---

## Animal 21: Wallace's Flying Frog (p25)

### Takeaway
All three facts are supported. Range in Malaysia: Peninsular (e.g. Panti FR, Johor), Sabah and Sarawak. The Malay name is generic.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Wallace's Flying Frog | OK | – | https://www.gbif.org/species/5217285 (search snippet) |
| Malay: Katak Terbang | Generic ("flying frog") and covers several *Rhacophorus* species. No species-specific Malay name found | Keep. Mark unverified as a species name | unverified |
| Sci: Rhacophorus nigropalmatus | OK | – | https://amphibiansoftheworld.amnh.org/Amphibia/Anura/Rhacophoridae/Rhacophorinae/Rhacophorus/Rhacophorus-nigropalmatus (search result) |
| Range: Peninsula, Sabah & Sarawak | OK. AmphibiaWeb lists Sabah and Sarawak; Panti Forest Reserve (Johor) confirms the Peninsula. The range runs from the Malay Peninsula to Sumatra and Borneo | – | https://amphibiaweb.org/species/4524 (search snippet); https://lkcnhm.nus.edu.sg/wp-content/uploads/sites/11/2026/02/NIS-2026-0018.pdf (search snippet) |
| Home: Rainforest trees | OK (arboreal, tropical moist forest) | – | https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus (search snippet) |
| Eats: Insects | Expected for the species, but no source opened confirms it | Keep. Unverified | unverified |
| Awake: Night | Expected for the species, but no source opened confirms it | Keep. Unverified | unverified |
| Fact 1: glides "using its big webbed feet like parachutes" | OK. Large, fully webbed hands and feet plus body skin flaps let it glide from high perches | – | https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus (search snippet) |
| Fact 2: "Sticky pads on its toes help it land softly on tree trunks." | OK. Expanded toe pads grip vertical surfaces | – | https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus (search snippet) |
| Fact 3: foam nest above water; tadpoles drop into water | OK. The female whips fluid into foam on branches or leaves over water; the nest breaks down and the larvae drop in | – | https://amphibiaweb.org/species/4524 (search snippet) |
| Real Colours: Bright green, Yellow sides, Black webbing | OK. Shiny green back with yellow sides. "nigropalmatus" means black-palmed: the webbing is black with yellow streaks | – | https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus (search snippet) |
| Tip | OK | – | – |
| IUCN | Least Concern. Recommend not printing | – | https://amphibiaweb.org/species/4524 (search snippet) |

### Inferences
- The ADW snippet gives the size as "15-20 mm", which looks wrong for this large frog. Nothing on the page depends on it.

### Gaps
- The National Geographic URL cited in facts_v1.py could not be opened.

---

## Animal 22: Rajah Brooke's Birdwing (p26)

### Takeaway
Correct. Fact 3 is acceptable, but "Dutchman's pipe" is only a loose common name for the *Aristolochia* genus; the recorded host plants are *A. foveolata* and *A. acuminata*.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Rajah Brooke's Birdwing | OK | – | https://www.mybis.gov.my/pd/386 (search result) |
| Malay: Kupu-kupu Raja Brooke | Plausible. No Malaysian source seen that uses this exact form | Keep. Unverified | unverified |
| Sci: Trogonoptera brookiana | OK. Current genus is *Trogonoptera* (originally *Ornithoptera brookiana* Wallace, 1855) | – | https://en.wikipedia.org/wiki/Trogonoptera_brookiana (search snippet) |
| Range: Peninsula, Sabah & Sarawak | OK. "found in rainforests of Peninsular Malaysia as well as in Sabah and Sarawak" | – | https://malaymail.com/news/life/2024/07/28/sabah-conserves-national-butterfly-rajah-brookes-birdwing-for-future-generations/145218 (search snippet) |
| Home: Rainforest | OK | same | – |
| Eats: Flower nectar | OK for adults (nectar plants recorded for subsp. *albescens*). Males also drink minerals at wet ground, but no source for that was opened | Keep | https://troplep.org/TLR/5-1/pdf001.pdf (search snippet) |
| Awake: Day | OK (butterfly) | – | – |
| Fact 1: "It is Malaysia's national butterfly." | OK | – | https://malaymail.com/news/life/2024/07/28/sabah-conserves-national-butterfly-rajah-brookes-birdwing-for-future-generations/145218 ; https://www.thestar.com.my/news/nation/2024/07/29/sabah-conserves-national-butterfly |
| Fact 2: named after James Brooke, first Rajah of Sarawak | OK. Wallace named it in 1855 after James Brooke. One source says 1856; 1855 is better supported | – | https://en.wikipedia.org/wiki/Trogonoptera_brookiana (search snippet) |
| Fact 3: "Its caterpillars eat the leaves of a vine called Dutchman's pipe." | Loose but not wrong. "Dutchman's pipe" is a common name for *Aristolochia* (pipevines) in general. Host species are *A. foveolata* (reared on it in the Cameron Highlands) and *A. acuminata* | Optional: "Its caterpillars eat only the leaves of pipevine plants." (10 words) | https://troplep.org/TLR/5-1/pdf001.pdf ; https://www.ag.kagawa-u.ac.jp/birdwingbutterflies/en/category/trogonoptera/brookiana/ (search snippets) |
| Real Colours: Black, Emerald green, Red head | OK. Black wings with emerald-green tooth-shaped bands and a crimson head and collar | – | https://en.wikipedia.org/wiki/Trogonoptera_brookiana (general; colour detail not quoted in snippet) |
| Tip: never catch them | OK. Also CITES Appendix II, so export needs a permit | – | https://en.wikipedia.org/wiki/Trogonoptera_brookiana (search snippet) |
| IUCN | Not found. CITES Appendix II is confirmed. Recommend not printing an IUCN status | – | unverified |

### Inferences
- If the word "only" is used in the new Fact 3, it is still an inference: *Trogonoptera* is known to depend on *Aristolochia*, but no opened source states "only".

### Gaps
- IUCN status not confirmed.
- The MyBIS page (pd/386) appears in search results but was not opened.

---

## Animal 23: Atlas Moth (p27)

### Takeaway
Mostly correct. Lifespan is 1-2 weeks. MyBIS says it is the largest moth in Malaysia by wing area and wingspan. The Malay name is unverified. A newly described species, *A. peigleri*, from Genting Highlands complicates the Peninsular taxonomy slightly.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Atlas Moth | OK | – | https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html (search result) |
| Malay: Rama-rama Atlas | **Unverified.** The only Malay name found is "Rama-rama gajah" (Wikimedia Commons) | Confirm with MyBIS. Otherwise consider "Rama-rama Gajah" or keep "Rama-rama Atlas" with a check | https://commons.wikipedia.com/wiki/Attacus_atlas (search snippet) |
| Sci: Attacus atlas | OK | – | https://www.animaldiversity.org/accounts/Attacus_atlas/ |
| Range: Peninsula, Sabah & Sarawak | OK. The range reaches south to Peninsular Malaysia and western Indonesia including Borneo; Moths of Borneo lists it | – | https://www.animaldiversity.org/accounts/Attacus_atlas/ ; https://mothsofborneo.com/part-3/saturniidae/saturniidae_6_1.php (search results) |
| Home: Forest | OK (tropical and secondary forest, shrubland) | – | https://www.animaldiversity.org/accounts/Attacus_atlas/ (search snippet) |
| Eats: Nothing as an adult (caterpillars eat leaves) | OK. Adults have vestigial mouthparts and live on fat stored as caterpillars | – | https://en.wikipedia.org/wiki/Attacus_atlas (search snippet) |
| Awake: Night | OK (moth; attracted to lights). No explicit source opened | Keep | unverified |
| Fact 1: "one of the biggest moths in the world" | OK. MyBIS: largest moth in Malaysia by wing surface area and wingspan. The world title is disputed with the Hercules moth (wing area) and white witch (wingspan) | – | https://www.mybis.gov.my/art/281 ; https://www.chicagobotanic.org/butterflies/species/atlas-moth (search snippets) |
| Fact 2: "no working mouth. It lives for only about a week." | Minor: adults live about 1-2 weeks | "A grown-up atlas moth has no working mouth. It lives for only one or two weeks." (16 words) | https://en.wikipedia.org/wiki/Attacus_atlas ; https://a-z-animals.com/animals/Atlas-Moth/ (search snippets) |
| Fact 3: wing tips look like snake heads, may scare birds | OK. The word "may" is appropriately cautious | – | https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html (search result) |
| Real Colours: Red-brown, Cream bands, Pink | OK (reddish-brown wings, pale bands, pinkish tones, clear "windows") | – | – |
| Tip: turning off outside lights helps | OK (general advice) | – | – |
| IUCN | Not evaluated (none found). Do not print | – | unverified |

### Gaps
- The Florida Museum 2026 URL in facts_v1.py was not opened.
- Effect of *A. peigleri*: populations at higher altitude in the Peninsula may belong to the new species, but lowland *A. atlas* remains. No change to the page is needed.

---

## Animal 24: Orchid Mantis (p28)

### Takeaway
The name, range and Facts 1-2 are correct. Fact 3's "white to pink or brown" does not match the source, which says "between pink and brown". Research shows it attracts pollinators more than real flowers do, and it does not mimic one particular orchid.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| EN: Orchid Mantis | OK (also called walking flower mantis or orchid-blossom mantis) | – | https://en.wikipedia.org/wiki/Hymenopus_coronatus (Firecrawl) |
| Malay: Mentadak Orkid | Plausible descriptive name. No source found | Keep. Unverified | unverified |
| Sci: Hymenopus coronatus | OK | – | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Range: Peninsula, Sabah & Sarawak | OK. Records from Malaysia; in Sarawak from Kuching, Santubong, Mulu, Bintulu and Limbang; in Sabah from Tawau Hills and Poring. Included in the Sabah Forestry mantis booklet | – | https://tb.plazi.org/GgServer/html/7A2087D2FF90FFDCFF330F885CDA644D ; https://forest.sabah.gov.my/images/pdf/publication/biodiversity/Mantises-Sabah.pdf (search snippets) |
| Home: Forest flowers | OK. Hunts on flowers, e.g. *Melastoma* (Straits rhododendron) | – | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Eats: Insects that visit flowers | OK (pollinators: flies, bees, butterflies) | – | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Awake: Day | Plausible (hunts pollinators, which fly by day). No explicit source | Keep. Unverified | unverified |
| Fact 1: "Its legs look like flower petals." | OK. The four walking legs resemble petals | – | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Fact 2: "Insects think it is a flower. When they come close, the mantis catches them." | OK. Isolated mantises attract pollinators even more than flowers do. There is no specific model orchid; it uses "generalised food deception" | Keep. Optional: "Bees visit it even more than real flowers, then get caught!" (11 words) | https://www.journals.uchicago.edu/doi/10.1086/673858 (O'Hanlon et al. 2013/14); https://academic.oup.com/cz/article/60/1/90/1800993 (Current Zoology 2014) |
| Fact 3: "It can slowly change its colour from white to pink or brown." | **Inaccurate.** The source says it changes "between pink and brown, according to the colour of the background" | "It can slowly change colour between pink and brown to match its background." (13 words) | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Real Colours: Pink-white, Green eyes | OK. Pink-and-white, UV-absorbing white per spectral data. Eye colour is not verified in any opened source | Keep | https://en.wikipedia.org/wiki/Hymenopus_coronatus |
| Tip | OK | – | – |
| IUCN | Not evaluated (none found). Do not print | – | unverified |

### Inferences
- The artwork prompt places it "on an orchid flower". That is fine for a picture, but the text should not say it copies a specific orchid. The current text does not, so it is OK.

### Gaps
- The livescience URL in facts_v1.py was not opened; the primary papers above replace it.

---

## IUCN recommendation (all six)
- Hanging parrot: LC. Python: LC (also CITES II). Wallace's frog: LC. Birdwing: IUCN not found, CITES II confirmed. Atlas moth and orchid mantis: none found.
- Recommendation: do not print IUCN status on these pages. Every assessed species is LC, which adds nothing for ages 4-8. If the book prints status elsewhere, use it only where it is meaningful.
