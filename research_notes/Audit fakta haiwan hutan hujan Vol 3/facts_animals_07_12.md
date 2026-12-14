# Fact audit: Rainforest Animals of Malaysia Vol. 3, animals 7-12 (book pp. 11-16)

Scope: printed text on PDF pages 11-16 (checked with pdftotext), from `data/animals.py` (fields) and `data/facts_v1.py` (Wild Facts + tip). Audit date: 14 Dec 2026.

Method note: WebFetch could not reach any outside host in this session (DNS blocked). Pages were opened with Firecrawl scrape. Anything confirmed only in search-result summaries is marked "(search summary)". Anything not confirmed is marked "unverified". The IUCN Red List site itself was NOT opened; every IUCN status below comes from secondary sources that cite the IUCN assessment.

Sources opened in full (Firecrawl):
- Smithsonian National Zoo, clouded leopard: https://nationalzoo.si.edu/animals/clouded-leopard
- Smithsonian National Zoo, siamang: https://nationalzoo.si.edu/node/6822 (redirects to /animals/siamang)
- Wisconsin PIN, lar gibbon: https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/
- Wisconsin PIN, siamang: https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/
- Wisconsin PIN, proboscis monkey: https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/
- National Geographic, proboscis monkey: https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey
- Scholastic Science World, "Cute but Deadly": https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html
- Ecology Asia, gaur: https://www.ecologyasia.com/verts/mammals/gaur.htm
- Wikipedia: https://en.wikipedia.org/wiki/Clouded_leopard , https://en.wikipedia.org/wiki/Gaur , https://en.wikipedia.org/wiki/Sunda_slow_loris
- Toronto Zoo gibbon page: returned HTTP 503 (site under maintenance), so its content is unverified.

Cited URLs NOT opened (unverified): wwf.panda.org clouded leopard page, animalia.bio/gaur, pdza.org siamang songs, columbuszoo.org white-handed gibbon, sandiegozoowildlifealliance.org loris story.

---

## Q1. Names (English, Malay, scientific), with the clouded leopard (p12) as top priority

### Takeaway
English and scientific names for all six are correct and current. The p12 clouded leopard page needs the most work. Peninsular Malaysia has the mainland clouded leopard (*Neofelis nebulosa*) and Sabah/Sarawak have the Sunda clouded leopard (*N. diardi*). One shared page is acceptable because both species share the Malay name Harimau Dahan, the same body plan and the same IUCN category. The sci-name line should say which species lives where, so readers don't take "&" to mean both live everywhere. Malay names could not be confirmed against MyBIS or PERHILITAN pages; mark them unverified until a Malaysian authority confirms them.

### Cited Findings
- Clouded leopard range includes "Peninsular Malaysia" (*N. nebulosa*). — [Wikipedia: Clouded leopard](https://en.wikipedia.org/wiki/Clouded_leopard)
- In late 2006, genetic evidence showed two clouded leopard species. The Sumatra/Borneo species is "Sundaland Clouded Leopard", *Neofelis diardi*, with proposed subspecies *N. d. borneensis* (Borneo) and *N. d. sumatrensis*. *N. n. nebulosa* covers "southeast Asia and China". — [Smithsonian National Zoo](https://nationalzoo.si.edu/animals/clouded-leopard)
- Kitchener et al. 2006 ("Geographical variation in the clouded leopard, *Neofelis nebulosa*, reveals two species") treats mainland Asia as *N. nebulosa* and Sumatra + Borneo as *N. diardi*. The 2017 Cat Specialist Group revised taxonomy (Kitchener et al. 2017, Cat News Special Issue 11) keeps two species, with *N. diardi* subspecies *diardi* and *borneensis* (search summary). — [PubMed 17141621](https://pubmed.ncbi.nlm.nih.gov/17141621); [CSG revised taxonomy PDF](https://conservewildcats.org/wp-content/uploads/sites/5/2019/08/TigerpagesCSG-revisedtaxonomy17.pdf)
- The Malay Wikipedia article for the clouded leopard is titled "Harimau dahan". — [Wikipedia: Clouded leopard (language links)](https://en.wikipedia.org/wiki/Clouded_leopard)
- Gaur: "In Malaysia the species is generally called *Seladang*." — [Ecology Asia](https://www.ecologyasia.com/verts/mammals/gaur.htm)
- Proboscis monkey other names include "bekantan, bangkatan, monyet belanda". — [PIN proboscis](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/)
- Siamang (*Symphalangus syndactylus*); the Malaysian subspecies is *S. s. continentis*. — [PIN siamang](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/)
- White-handed gibbon = lar gibbon (*Hylobates lar*); the Malaysian subspecies is *H. l. lar*. — [PIN lar gibbon](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/)
- Sunda slow loris (*Nycticebus coucang*), also called the greater slow loris. — [Wikipedia: Sunda slow loris](https://en.wikipedia.org/wiki/Sunda_slow_loris)
- Searches of MyBIS turned up no page confirming "Ungka Tangan Putih", "Kongkang" or "Harimau Dahan" as listed local names. — [MyBIS references (search result)](https://mybis.gov.my/one/references.php)

### Inferences
- **p12 recommended phrasing:** keep the title CLOUDED LEOPARD. Replace the sci line with: `Malay: Harimau Dahan · Peninsula: Neofelis nebulosa · Sabah & Sarawak: Neofelis diardi (Sunda clouded leopard)`. If space is short: `Neofelis nebulosa (Peninsula) & N. diardi (Borneo)`. The "WHERE I LIVE" stamp ("Peninsula, Sabah & Sarawak") is correct at genus level.
- The page can stay a single page. Its facts are worded for "clouded leopards" in general, and the third fact already explains the split.
- Malay names: Monyet Belanda, Seladang and Siamang are supported by the sources above. Harimau Dahan is supported by Wikipedia only. Ungka Tangan Putih and Kongkang are unverified; get a check from MyBIS or PERHILITAN before print.

### Gaps
- No PERHILITAN or MyBIS species page was reachable to confirm the official Malay names.
- The full Kitchener et al. 2017 PDF was not opened; its subspecies ranges are known only from a search summary.

---

## Q2. Distribution in Malaysia

### Takeaway
Range fields are correct for all six. Proboscis monkey: Borneo only. Clouded leopard: both regions, as two species. Gaur, siamang, white-handed gibbon and Sunda slow loris: Peninsula only within Malaysia. One open item: Sabah and Sarawak do have slow lorises, but of different Bornean species (*N. kayan*, and in Sabah possibly *N. menagensis*), so "Peninsular Malaysia" is correct for *N. coucang* only. Wikipedia's claim that the gaur is "regionally extinct in Peninsular Malaysia" conflicts with every Malaysian source and should be treated as an error.

### Cited Findings
- Proboscis monkeys "are only found on Borneo", in Brunei, Indonesia and Malaysia. — [PIN proboscis](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/); also "endemic to the jungles of Borneo" — [National Geographic](https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey)
- Gaur in Southeast Asia occur in "Vietnam, Cambodia, Laos, Myanmar, Thailand and Peninsular Malaysia", with a photo of an adult male in primary forest in Peninsular Malaysia (MYCAT). — [Ecology Asia](https://www.ecologyasia.com/verts/mammals/gaur.htm)
- Conflict: Wikipedia says the gaur "is regionally extinct in Peninsular Malaysia and Sri Lanka". — [Wikipedia: Gaur](https://en.wikipedia.org/wiki/Gaur). This is contradicted by Ecology Asia (above). A 2018 paper reports a Malayan gaur population of 273-333 individuals (DWNP statistics), and a 2016 paper reports considerable numbers in Perak, Pahang and Terengganu (search summary). — [core.ac.uk PDF](https://core.ac.uk/download/478068023.pdf)
- *B. g. hubbacki* was described from Pahang, Peninsular Malaysia. — [Wikipedia: Gaur](https://en.wikipedia.org/wiki/Gaur)
- Siamang: Sumatra and the Malay Peninsula. *S. s. continentis* lives in the northwest and central Malay Peninsula, bounded by the Pahang River (east), the Muar River and Tasek Bera (south) and the Perak River (north). — [PIN siamang](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/)
- Lar gibbon: "found through the Malay Peninsula except for a discontinuity … between the Perak and Muda Rivers". *H. l. lar* is in peninsular Malaysia. — [PIN lar gibbon](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/). Borneo has other gibbons; for example, *Hylobates muelleri* occurs in eastern Sabah. — [PIN proboscis](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/)
- Sunda slow loris occurs "in Malaysia on the Malay Peninsula and Pulau Tioman", plus Sumatra, the Riau and Natuna islands, southern Thailand and Singapore. — [Wikipedia: Sunda slow loris](https://en.wikipedia.org/wiki/Sunda_slow_loris)
- *Nycticebus kayan* (Munds, Nekaris & Ford 2013) ranges south to the Rajang River in Sarawak and north to the southern side of Mount Kinabalu in Sabah. It overlaps with *N. menagensis* in East Kalimantan and Sabah (search summary). — [Wikipedia: Nycticebus kayan](https://en.wikipedia.org/wiki/Nycticebus_kayan)
- Conflict on *N. menagensis*: one summary says the name "now applies exclusively to the Philippine slow loris", while another says it overlaps with *N. kayan* in Sabah (search summary). — [Wikipedia: Philippine slow loris](https://Www.Wikipedia.org/wiki/Nycticebus_menagensis)

### Inferences
- The `verify` note in animals.py ("Borneo has other loris species (Nycticebus menagensis)") is incomplete. Change it to "Sabah & Sarawak have other slow loris species, e.g. Kayan River slow loris *N. kayan*". It is not printed, so this is not urgent.
- Optional child-friendly line for p16: "Sabah and Sarawak have their own kinds of slow loris."

### Gaps
- The IUCN range map for *Bos gaurus* (2016) was not opened, so I could not confirm why Wikipedia says "regionally extinct". Keep "Peninsular Malaysia" as the range; it is supported by Ecology Asia/MYCAT and the Malaysian papers.
- Whether *N. menagensis* (in its 2013 sense) occurs in Sabah remains unclear from the sources reached.

---

## Q3-Q4. Per-animal field and fact tables

### Takeaway
The pages are mostly accurate. Fixes are needed in five places:
- **Gibbon (p15):** the "great call" is the female's part of the duet, not a mum-and-dad duet.
- **Slow loris (p16):** say "the only venomous primates" (plural), and say the gland is on the upper arm near the elbow.
- **Clouded leopard (p12):** the "hang by its back feet" part is not in the cited Smithsonian page, and the WWF citation was not verified.
- **Proboscis monkey (p11):** the webbed-feet fact is not in its cited PIN page (National Geographic supports it). "Cream arms" should be grey or whitish-grey.
- **Gaur (p13):** "Awake: Day" needs a qualifier, and the "shy" fact cites a weak source.

### Cited Findings and tables

#### 7. Proboscis Monkey (p11)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name: Proboscis Monkey | OK | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Malay: Monyet Belanda | OK | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/ |
| Sci: *Nasalis larvatus* | OK | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Where I live: Sabah & Sarawak | OK (Borneo endemic) | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/ |
| Home: Riverside forest and mangroves | OK. Lowland coastal and riverine habitat, rarely more than 1 km from water. Could add "swamps". | "Riverside forest, swamps and mangroves" (optional) | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/ |
| Eats: Mostly leaves, also seeds and unripe fruit | OK. NatGeo: "mainly … leaves, seeds, and unripe fruits". PIN: young leaves 72.7%. | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Awake: Day | OK (diurnal; groups sleep near water at night) | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Colours: Red-brown head | OK ("red around the head and shoulders") | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Colours: Cream arms | Problem: NatGeo says the coat is "gray at the arms, legs, and tail" | "Grey-white arms and legs" | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Colours: Pink-orange face | OK ("The face of adults is orange-pink") | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/ |
| Colours: Grey tail | OK | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Fact 1: Live only on Borneo; in Malaysia, Sabah and Sarawak | OK; the URL supports it | — | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Fact 2: Grown-up males have a very big nose. Females and babies have smaller noses. | OK. PIN: female nose large for a primate; male nose "dwarf[s]" it and can exceed 10 cm. Infant male nose is upturned. (NatGeo's "Only males develop the namesake nose" is looser; PIN is better.) | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-proboscis-monkey/ |
| Fact 3: Back feet are partly webbed, so strong swimmers, can cross rivers | Claim is true, but the cited PIN page does not mention webbing (it does cover swimming and crossing rivers). NatGeo mentions webbed feet and hands. | "Their feet are partly webbed. They are great swimmers and often cross rivers." (16 words) Re-cite to NatGeo. | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |
| Tip: On a river boat trip, stay quiet so the monkeys are not scared. | OK (behavioural advice, no factual claim) | — | — |
| IUCN status | Endangered (decreasing) | Record: EN. Optional to print. | https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey |

#### 8. Clouded Leopard (p12)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name: Clouded Leopard | OK as a group name for both species | Keep title. Name both species on the sci line (see Q1). | https://nationalzoo.si.edu/animals/clouded-leopard |
| Malay: Harimau Dahan | Probably OK (Malay Wikipedia title). Unverified against MyBIS/PERHILITAN. | — | https://en.wikipedia.org/wiki/Clouded_leopard |
| Sci: "Neofelis nebulosa & N. diardi" | Ambiguous: does not say which species lives where | "Peninsula: Neofelis nebulosa · Sabah & Sarawak: Neofelis diardi" | https://nationalzoo.si.edu/animals/clouded-leopard ; https://pubmed.ncbi.nlm.nih.gov/17141621 |
| Where I live: Peninsula, Sabah & Sarawak | OK at genus level | — | https://en.wikipedia.org/wiki/Clouded_leopard |
| Home: Rainforest | OK. Prefers lowland tropical rainforest; in Borneo also reported in mangrove swamps. | — | https://nationalzoo.si.edu/animals/clouded-leopard |
| Eats: Monkeys, birds and small deer | OK. "Chief prey are gibbons, macaques, slow loris, small deer and wild boars … also birds and rodents". | Optional: "Monkeys, small deer, wild pigs and birds" | https://nationalzoo.si.edu/animals/clouded-leopard |
| Awake: Mostly night | OK ("thought to be primarily nocturnal") | — | https://nationalzoo.si.edu/animals/clouded-leopard |
| Colours: Tawny / Dark cloud / Cream | OK. "Brown or yellowish-gray … irregular dark stripes, spots and blotches". | — | https://nationalzoo.si.edu/animals/clouded-leopard |
| Fact 1: "For its size, the clouded leopard has the longest fang teeth of any wild cat." | Mostly OK. Smithsonian says canines are longest "in proportion to skull size" of any wild cat. "For its size" is looser (an SCBI note says body size). True for both species: a Sunda clouded leopard source says canines are longer relative to skull size than in any other felid (search summary). | "For the size of its head, the clouded leopard has the longest fangs of any wild cat." (17 words) | https://nationalzoo.si.edu/animals/clouded-leopard ; https://en.wikipedia.org/wiki/Sunda_clouded_leopard (search summary) |
| Fact 2: "Its bendy ankles let it climb down trees head first and even hang by its back feet." | Partly unsupported by the cited URL. Smithsonian supports "specialized anklebones … climbing headfirst down trees" but says nothing about hanging. Wikipedia: captive clouded leopards "hang down from branches only by bending their hind paws and their tail around them". Evidence is for *N. nebulosa*; that it applies to *N. diardi* is assumed, not checked. | "Special ankle bones let it climb down trees head first." (10 words). Or keep "hang by its back feet and tail" and add a Wikipedia citation. | https://nationalzoo.si.edu/animals/clouded-leopard ; https://en.wikipedia.org/wiki/Clouded_leopard |
| Fact 3: "The clouded leopards of Borneo are a different species, called the Sunda clouded leopard." | Fact is true. The cited WWF URL was not opened (unverified). | "In Sabah and Sarawak lives a different species: the Sunda clouded leopard." (12 words). Re-cite to Smithsonian. | https://nationalzoo.si.edu/animals/clouded-leopard |
| Tip: Clouded leopards are shy. Quiet forests help them feel safe. | OK (general; the threats are habitat loss and poaching) | — | https://nationalzoo.si.edu/animals/clouded-leopard |
| IUCN status | *N. nebulosa*: Vulnerable (2021 assessment, e.T14519A198843258, search summary). *N. diardi*: Vulnerable (2015, per Wikipedia, search summary). CSG/ADW list the Bornean and Sumatran subspecies as Endangered (search summary; unverified). | Record both as VU. | https://www.mdpi.com/2079-7737/13/11/902/html ; https://en.wikipedia.org/wiki/Sunda_clouded_leopard |

#### 9. Gaur (p13)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name: Gaur; Malay: Seladang; Sci: *Bos gaurus* | OK | — | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Where I live: Peninsular Malaysia | OK (not in Borneo; Sabah's wild cattle is the banteng). Wikipedia's "regionally extinct in Peninsular Malaysia" is contradicted; see Q2. | — | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Home: Forest and grassy clearings | OK. Hilly forest, forest edge, salt licks. | Optional: "Hill forest, forest edges and clearings" | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Eats: Grass, leaves and bamboo | OK ("grasses, shrubs and bamboos") | — | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Awake: Day | Needs a qualifier: "typically diurnal, but will become nocturnal if persecuted" | "Mostly day (night where people disturb them)" | https://www.ecologyasia.com/verts/mammals/gaur.htm ; https://en.wikipedia.org/wiki/Gaur |
| Colours: Dark brown / White socks / Horn | OK. "Dark brown throughout, except for the knee and lower part of the leg which is creamy white". | Optional: rename "White socks" to "Creamy-white socks" | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Fact 1: "biggest wild cattle in the world" | True, but the cited Ecology Asia page only says "one of the world's largest species of wild bovine". Wikipedia: "the largest species among the wild cattle and the Bovidae". | Keep text. Re-cite to Wikipedia. | https://en.wikipedia.org/wiki/Gaur |
| Fact 2: "lower legs are white or pale yellow, like … socks" | OK; supported ("creamy white") | — | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Fact 3: "Gaur are shy and usually move away from people." | Cited animalia.bio was not opened (unverified, weak source). Related support: they become nocturnal where hunted. | Replace: "Gaur often visit salt licks to lick minerals from the ground." (11 words) | https://www.ecologyasia.com/verts/mammals/gaur.htm |
| Tip: Never walk close to big wild animals. | OK | — | — |
| IUCN status | Vulnerable since 1986 (2016 assessment e.T2891A46363646). Malaysian population declined >70% over three generations. | Record: VU | https://en.wikipedia.org/wiki/Gaur |

#### 10. Siamang (p14)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name / Malay / Sci: Siamang · Siamang · *Symphalangus syndactylus* | OK (Malay name from general usage; not checked against MyBIS) | — | https://nationalzoo.si.edu/node/6822 |
| Where I live: Peninsular Malaysia | OK (west-central Peninsula only) | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/ |
| Home: Hill and lowland forest | OK ("mountains of the Malay Peninsula … rainforests and monsoon forests") | — | https://nationalzoo.si.edu/node/6822 |
| Eats: Leaves and fruit | OK. About 49% fruit and 38% leaves, plus some flowers and insects. | Optional: "Fruit, young leaves and some insects" | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/ |
| Awake: Day | OK ("They are diurnal") | — | https://nationalzoo.si.edu/node/6822 |
| Colours: Black fur | OK | — | https://nationalzoo.si.edu/node/6822 |
| Colours: Throat sac grey-pink | OK ("grayish or pinkish throat sac") | — | https://nationalzoo.si.edu/node/6822 |
| Fact 1: biggest of all the gibbons | OK ("largest of the gibbons") | — | https://nationalzoo.si.edu/node/6822 |
| Fact 2: blows up throat pouch as big as its head, to make very loud calls | OK. PIN: "comparable in size to the animal's head"; the sac amplifies calls. (Smithsonian: "as large as a grapefruit".) Cite is correct. | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/ |
| Fact 3: "Mums and dads sing loud songs together, often in the morning." | OK. PIN: singing usually in the morning, mostly by the mated pair (about once every 4-5 days in the wild). Smithsonian: "morning concert". Cited pdza.org not opened. | Keep text. Re-cite to PIN or Smithsonian. | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/ |
| Tip: Listen for gibbon songs in the morning, but never shout back | OK | — | — |
| IUCN status | Endangered (Smithsonian: "Siamangs are endangered", 50% decline over 40 years) | Record: EN | https://nationalzoo.si.edu/node/6822 |

#### 11. White-handed Gibbon (p15)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name / Sci: White-handed Gibbon · *Hylobates lar* | OK (also "lar gibbon") | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Malay: Ungka Tangan Putih | Unverified (no MyBIS/PERHILITAN page reached) | Confirm with MyBIS/PERHILITAN before print | — |
| Where I live: Peninsular Malaysia | OK. Through the Malay Peninsula, with a gap between the Perak and Muda rivers. Borneo has other gibbon species. | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Home: Rainforest | OK | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Eats: Fruit, leaves and insects | OK. About 66% fruit, 24% leaves, 9% insects. | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Awake: Day | OK (diurnal; active about 8.7 h a day) | — | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Colours: Buff or dark fur / White hands / Black face | OK. Light (buff/creamy) or dark (brown/black) phases, white hands and feet, ring around the hairless face. | Optional: add "White face ring" swatch (the art brief already draws it) | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Fact 1: named for its white hands and feet | True per PIN ("white feet and hands that contrast"). Cited Toronto Zoo URL returned 503 (unverified). | Keep text. Re-cite to PIN. | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Fact 2: swings branch to branch using its long arms | True (brachiation is standard for gibbons; Smithsonian describes hand-over-hand swinging for gibbons). Cited Columbus Zoo URL not opened (unverified). | Keep text. Re-cite. | https://nationalzoo.si.edu/node/6822 (gibbon brachiation, siamang page) |
| Fact 3: "Each morning, the mum and dad sing a duet called the 'great call'." | Wrong. The duet "culminates in the female's great call": the great call is the mother's part, not the duet's name. Duets are usually mid-morning, and not necessarily every morning. | "Mum and dad sing a loud morning duet. Mum's big song is called the 'great call'." (15 words) | https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/ |
| Tip: Gibbons belong in the trees … never keep one as a pet | OK (the pet trade is a recognised threat to gibbons) | — | https://nationalzoo.si.edu/node/6822 |
| IUCN status | Endangered (secondary sources: Wikipedia hominoid list and PMC table) | Record: EN (verify on IUCN) | https://Www.wikipedia.org/wiki/List_of_hominoids |

#### 12. Sunda Slow Loris (p16)

| Field / statement as printed | Problem (or "OK") | Corrected statement | Source URL |
|---|---|---|---|
| Name / Sci: Sunda Slow Loris · *Nycticebus coucang* | OK | — | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Malay: Kongkang | Unverified (MyBIS/PERHILITAN not reached). Wikipedia gives only the Indonesian names kukang and malu-malu. | Confirm before print | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Where I live: Peninsular Malaysia | OK for *N. coucang* (Malay Peninsula and Pulau Tioman). Sabah/Sarawak have other *Nycticebus* species (e.g. *N. kayan*). | Optional extra line: "Sabah and Sarawak have their own kinds of slow loris." | https://en.wikipedia.org/wiki/Sunda_slow_loris ; https://en.wikipedia.org/wiki/Nycticebus_kayan |
| Home: Rainforest | OK ("continuous canopy tropical rainforests") | — | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Eats: Tree gum, nectar, fruit and insects | OK (sap, gum, floral nectar, fruit, arthropods) | Optional: "Tree sap and gum, nectar, fruit and insects" | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Awake: Night | OK (nocturnal) | — | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Colours: Golden brown / Eye ring brown / Cream | Plausible, but no colour description was checked (unverified) | — | — |
| Fact 1: "The slow loris is the only primate with a venom bite. The venom comes from a patch on its elbows." | Two problems. (a) Slow lorises are a genus of several species, so the accurate claim is "the only venomous primates". (b) Scholastic says "a small gland on the side of their elbow". The scientific term is the brachial gland (upper arm, near the elbow). The venom becomes a bite only after the loris licks the gland and the secretion mixes with its saliva. | "Slow lorises are the only venomous primates. They lick a patch near their elbows to make a venom bite." (19 words) | https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html ; https://en.wikipedia.org/wiki/Sunda_slow_loris (brachial gland reference) |
| Fact 2: huge eyes help it see in the dark | OK; the URL supports it ("their huge eyes give them the ability to see at night") | — | https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html |
| Fact 3: moves slowly and quietly along branches, hard to spot | Plausible (arboreal, nocturnal, extremely low metabolism; stays in trees almost all its life). Cited SDZWA URL not opened (unverified). | Keep text, or: "It moves slowly and quietly through the trees, so it is hard to spot." Re-cite to Wikipedia. | https://en.wikipedia.org/wiki/Sunda_slow_loris |
| Tip: Never touch or tickle a slow loris … not a pet | OK and well-motivated: the pet trade is the main threat and teeth are pulled for pets. Venom can cause allergic-type reactions. | — | https://en.wikipedia.org/wiki/Sunda_slow_loris ; https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html |
| IUCN status | Endangered (2020 assessment, e.T163017685A17970966). CITES Appendix I since 2007. Older 2008 listing was VU. | Record: EN | https://en.wikipedia.org/wiki/Sunda_slow_loris |

### Inferences
- Priority fixes before reprint:
  1. Gibbon "great call" (p15, factual error).
  2. Slow loris singular "only primate" and the gland wording (p16).
  3. Clouded leopard sci line and fact 2 support (p12).
  4. Proboscis "Cream arms" swatch and fact 3 citation (p11).
  5. Gaur "Awake" qualifier and replacement of fact 3 or its citation (p13).
- Several cited URLs were unreachable or not opened (WWF, animalia.bio, pdza.org, Columbus Zoo, Toronto Zoo, SDZWA). Replace them with the opened sources listed above so every printed fact has a verified citation.

### Gaps
- Slow loris and gaur colour swatches were not checked against a primary description.
- Whether the "hang by hind feet" and ankle-rotation traits apply to *N. diardi* was inferred from genus-level descriptions; no *diardi*-specific source was opened.

---

## Q5. IUCN Red List status and whether to print it

### Takeaway
Record the following (global IUCN; all taken from secondary sources citing the IUCN, since the IUCN site was not opened):
- Proboscis monkey: EN
- Mainland clouded leopard (*N. nebulosa*): VU (2021)
- Sunda clouded leopard (*N. diardi*): VU (2015)
- Gaur: VU (2016)
- Siamang: EN
- White-handed gibbon: EN
- Sunda slow loris: EN (2020)

Recommendation: printing is optional. If printed, use a small "IUCN status: Endangered (2020)" badge with the assessment year, and check it on iucnredlist.org at print time.

### Cited Findings
- Proboscis monkey: IUCN Red List Status Endangered, population decreasing. — [National Geographic](https://www.nationalgeographic.com/animals/mammals/facts/proboscis-monkey). Endangered since 2000 (Smithsonian Magazine, search summary). — [Smithsonian Magazine](https://www.smithsonianmag.com/science-nature/endangered-proboscis-monkey-easily-identifiable-by-one-physical-trait-supersized-schnoz-180988420/)
- *N. nebulosa*: Vulnerable in the 2021 IUCN assessment (search summary). — [MDPI Biology 2024](https://www.mdpi.com/2079-7737/13/11/902/html); "Clouded leopards are a vulnerable species", fewer than 10,000 mature individuals. — [Smithsonian](https://nationalzoo.si.edu/animals/clouded-leopard)
- *N. diardi*: Vulnerable (2015) (search summary). — [Wikipedia: Sunda clouded leopard](https://en.wikipedia.org/wiki/Sunda_clouded_leopard). Subspecies listed as Endangered by CSG/ADW (search summary, unverified). — [CSG](https://www.catsg.org/living-species-sundacloudedleopard)
- Gaur: Vulnerable since 1986; 2016 assessment. — [Wikipedia: Gaur](https://en.wikipedia.org/wiki/Gaur). Peninsular Malaysia red list also Vulnerable (DWNP 2010); totally protected under the Wildlife Conservation Act 2010 [Act 716] (search summary). — [ESABII database](https://www.esabii.biodic.go.jp/database/mammal/cetartiodactyla/bos_gaurus.html)
- Siamang: endangered. — [Smithsonian](https://nationalzoo.si.edu/node/6822)
- *Hylobates lar*: EN (secondary). — [Wikipedia list of hominoids](https://Www.wikipedia.org/wiki/List_of_hominoids)
- *N. coucang*: Endangered (IUCN 2020). — [Wikipedia: Sunda slow loris](https://en.wikipedia.org/wiki/Sunda_slow_loris)

### Inferences
- Printing the status supports the book's "Protect" theme, but statuses change. Printing the category with the assessment year is safer than printing the category alone.
- Because p12 covers two species, print "Vulnerable (both species)" rather than a single unqualified status.

### Gaps
- iucnredlist.org was not opened. Before print, confirm each status, the assessment year and the population trend directly on the IUCN Red List, especially *H. lar* and *N. diardi*.
