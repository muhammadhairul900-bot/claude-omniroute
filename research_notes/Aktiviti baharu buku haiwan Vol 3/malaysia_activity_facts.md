# Malaysia-specific facts for new activity pages: Rainforest Animals of Malaysia (Vol. 3, 30 animals)

Research date: 14 Dec 2026. Builds on `data/animals.py` and `data/facts_v1.py` (those sources count as already verified by the project; they are re-cited here and marked **[v1]**).

**How each row was checked:**
- **[v1]**: the URL is already in facts_v1.py and the claim matches it.
- **[snippet]**: the claim comes from a search-result summary for that URL. I could not open the page.
- **[book]**: the claim is only in animals.py's `habitat`, `eats` or `active` fields. Those fields have no source URL, so the claim stays "unverified" until someone sources it.

**Network limits in this session:** wikipedia.org, mycat.my, forestry.sarawak.gov.my, ecologyasia.com and animaldiversity.org all failed to resolve (ENOTFOUND). Firecrawl loaded the Sarawak Forestry page, but the page's own AJAX request failed, so its table never loaded. Firecrawl credits then ran out. Because of this, no new claim below is page-verified. Every new claim is [snippet]. Before printing, re-check them once those hosts are allowed.

**"Safe to print" key:**
- **SAFE**: well established and kind for children.
- **SAFE-after-check**: probably right, but confirm on the page first.
- **AVOID**: disputed, gruesome or unverified.

---

## 1. Rainforest layers: which layer each animal mainly uses

### Takeaway
Most sources use a simple 4-layer model: emergent, canopy, understorey, forest floor. Add a "river / water edge" band for this book. For most of the 30 animals the layer can be backed by a fact already in v1 (nests high in trees, glides between trees, leaps low near the ground). Big ground mammals are well supported. A few are genuinely multi-layer (sun bear, binturong, python, clouded leopard). For those, print "lives in more than one layer" rather than forcing one answer.

### Cited Findings
- Rainforests have four layers: emergent, canopy, understorey, forest floor. Animals in the canopy are typically good at climbing, gliding and flying. The forest floor is the darkest layer, and only about 5% of sunlight reaches the understorey. [snippet] — [IFAW](https://www.ifaw.org/journal/animals-layers-forest); [Smithsonian STRI](https://striresearch.si.edu/rainforest/home/rainforest-layers/)
- The emergent layer suits animals that fly or glide, because its branches are thin. [snippet] — [IFAW](https://www.ifaw.org/journal/animals-layers-forest)
- Orangutans spend most of their time in treetops. [snippet] — [National Geographic](https://www.nationalgeographic.com/animals/2019/04/extreme-animals-that-live-in-jungles). They build a sleeping nest high in a tree each night. [v1] — [WWF-UK factsheet](https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf)
- In Borneo, a camera trap recorded a gibbon high in the canopy at 36 m. [snippet] — [Mongabay 2021](https://news.mongabay.com/2021/08/in-the-borneo-canopy-life-thrives-in-surprising-ways-camera-trap-study-shows/amp/)
- Tarsiers spend most of their foraging time below 1 m and sleep about 2 to 5 m above the ground. [snippet] — [ADW Tarsiidae](https://animaldiversity.org/accounts/Tarsiidae). The Western tarsier leaps between thin stems close to the forest floor. [v1] — [NE Primate Conservancy](https://neprimateconservancy.org/horsfields-tarsier/)

**Table 1: layer per animal**

| # | Animal | Main layer(s) | Evidence | Status |
|---|---|---|---|---|
| 1 | Malayan tiger | Forest floor | big ground hunter; needs big forests [v1 WCS](https://malaysia.wcs.org/Wildlife/Tiger.aspx) | SAFE-after-check (layer inferred) |
| 2 | Malayan tapir | Forest floor + river edge | loves water, swims, uses mud pools [v1](https://louisvillezoo.org/animalsandplants/malayan-tapir/) | SAFE |
| 3 | Bornean orangutan | Canopy | treetops; nightly nest high in a tree [v1](https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf) | SAFE |
| 4 | Rhinoceros hornbill | Canopy / emergent | nests in holes in big old trees; eats figs [v1](https://www.worldlandtrust.org/species/rhinoceros-hornbill/) | SAFE as "high in the trees"; exact "emergent" not sourced |
| 5 | Sun bear | Forest floor + climbs trees | claw marks where it climbed a trunk; digs and opens termite mounds [snippet] [Sarawak Forestry](https://forestry.sarawak.gov.my/web/subpage/webpage_view/873) | SAFE as "ground and trees" |
| 6 | Asian elephant | Forest floor | ground animal [book] | SAFE (obvious) |
| 7 | Proboscis monkey | Canopy + river edge | riverside forest, swamps, mangroves [book]; seen by rivers at Kinabatangan and Bako [snippet] [Audley](https://www.audleytravel.com/borneo/country-guides/kinabatangan-river-cruise) | SAFE-after-check |
| 8 | Clouded leopard | Canopy + forest floor | climbs down trees head first [v1](https://nationalzoo.si.edu/animals/clouded-leopard) | SAFE as "trees and ground" |
| 9 | Gaur | Forest floor | visits salt licks [v1](https://www.ecologyasia.com/verts/mammals/gaur.htm) | SAFE |
| 10 | Siamang | Canopy | biggest gibbon; sings from trees [v1](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/) | SAFE |
| 11 | White-handed gibbon | Canopy | swings branch to branch [v1](https://nationalzoo.si.edu/node/6822) | SAFE |
| 12 | Sunda slow loris | Canopy / understorey | moves slowly along branches [v1](https://en.wikipedia.org/wiki/Sunda_slow_loris) | SAFE as "in the trees" |
| 13 | Western tarsier | Understorey (low) | forages below 1 m; leaps between low stems [snippet] [ADW](https://animaldiversity.org/accounts/Tarsiidae); [v1](https://neprimateconservancy.org/horsfields-tarsier/) | SAFE |
| 14 | Sunda colugo | Canopy (tree trunks) | glides between trees [v1](https://www.nhm.ac.uk/discover/colugos-expert-gliders-of-the-forest.html); seen asleep high in tall trees at Bako [snippet] [Culture Trip](https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park) | SAFE |
| 15 | Binturong | Canopy | grips branches with its tail [v1](https://animals.sandiegozoo.org/node/170) | SAFE |
| 16 | Sunda pangolin | Forest floor + climbs | eats ants and termites [v1](https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/) | SAFE-after-check: it also climbs, so print "mostly ground" |
| 17 | Lesser mouse-deer | Forest floor | [book] "Forest floor" | SAFE-after-check (no new source) |
| 18 | Great argus | Forest floor | male clears a dance floor on the ground [v1](https://mnzoo.org/blog/animals/malay-great-argus) | SAFE |
| 19 | Blue-crowned hanging parrot | Canopy | drinks nectar high in trees [v1](https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268) | SAFE |
| 20 | Reticulated python | Forest floor + water edge | very good swimmer [v1](https://en.wikipedia.org/wiki/Reticulated_python) | SAFE as "ground and water" |
| 21 | Wallace's flying frog | Canopy (above water) | glides tree to tree; foam nest above water [v1](https://www.nationalgeographic.com/animals/amphibians/facts/wallaces-flying-frog) | SAFE |
| 22 | Rajah Brooke's birdwing | Canopy / forest edge | flying insect [book] | unverified layer; use "flies through the forest" |
| 23 | Atlas moth | Understorey | [book] "Forest" | unverified layer |
| 24 | Orchid mantis | Understorey (on flowers) | sits on flowers [v1](https://www.livescience.com/41605-predator-lures-prey-by-mimicking-flowers.html) | SAFE as "on flowers" |
| 25 | Malayan porcupine | Forest floor | [book]; ground animal with quills [v1](https://www.ecologyasia.com/verts/mammals/malayan-porcupine.htm) | SAFE-after-check |
| 26 | Asian water monitor | River / water edge | swims with its tail [v1](https://columbuszoo.org/animals/common-water-monitor) | SAFE |
| 27 | Flying dragon | Canopy / tree trunks | almost never touches the ground [v1](https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard) | SAFE |
| 28 | Dusky leaf monkey | Canopy | eats mostly leaves [v1](https://www.adelaidezoo.com.au/animals/dusky-leaf-monkey/) | SAFE-after-check (layer inferred) |
| 29 | Large flying fox | Canopy / emergent (flies above) | hangs upside down to rest; wings over 1.5 m [v1](https://animaldiversity.org/accounts/Pteropus_vampyrus/) | SAFE as "flies above the trees" |
| 30 | Black panther (leopard) | Forest floor + trees | [book] | unverified layer |

### Inferences
- For an "ABOVE / MIDDLE / GROUND / WATER" sorting game with no wrong answers, use only animals with a v1 fact that implies the layer: orangutan, gibbons, colugo, flying dragon, flying frog, hanging parrot, tarsier, argus, tapir, water monitor.
- Show sun bear, clouded leopard, python, pangolin and porcupine with two arrows ("ground AND trees" or "ground AND water").

### Gaps
- No Malaysia-specific source assigns a strict layer to each of the 30 animals. The emergent layer could not be confirmed for any single animal (hornbill and flying fox are the best candidates).
- Mouse-deer, black panther, atlas moth and birdwing layers have no new source.

---

## 2. Day vs night

### Takeaway
Most activity patterns come from animals.py's `active` field, which has no source. A few are now backed by sources: nocturnal tarsier, slow loris and colugo; diurnal singing gibbons and sunny-day flying lizards. Use three simple labels: DAY, NIGHT, DAWN & DUSK. Avoid the label for animals active "day and night".

### Cited Findings
- Night walks at Danum Valley can show the lesser chevrotain (mouse-deer), the Sunda slow loris and the Western tarsier, which are nocturnal primates. [snippet] — [Natural World Safaris](https://www.naturalworldsafaris.com/asia/borneo/danum-valley)
- At Bako, colugos are seen asleep high in tall trees, because they are nocturnal. Pangolin, mouse-deer, tarsier, slow loris and palm civet are listed as Bako's night animals. [snippet] — [Culture Trip Bako](https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park)
- Siamang and white-handed gibbon pairs sing in the morning. [v1] — [PIN siamang](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/)
- The slow loris has huge eyes for seeing in the dark. [v1] — [Scholastic](https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html)
- Kinabatangan river wildlife is best seen at dawn and dusk. [snippet] — [Audley](https://www.audleytravel.com/borneo/country-guides/kinabatangan-river-cruise)

**Table 2: activity time per animal**

| # | Animal | Label for kids | Source | Status |
|---|---|---|---|---|
| 1 | Tiger | DAWN, DUSK & NIGHT | [book] | unverified |
| 2 | Tapir | NIGHT | [book]; the Kumbang hide trip report saw tapirs at night [snippet] [mammalwatching](https://www.mammalwatching.com/wp-content/uploads/2016/08/Malayan-Tapir-Malaysia-June-2018.pdf) | SAFE-after-check |
| 3 | Orangutan | DAY | nests each night [v1] | SAFE |
| 4 | Rhinoceros hornbill | DAY | [book] | SAFE-after-check |
| 5 | Sun bear | DAY & NIGHT | [book] | avoid in a binary game |
| 6 | Elephant | DAY & NIGHT | [book] | avoid in a binary game |
| 7 | Proboscis monkey | DAY | [book] | SAFE-after-check |
| 8 | Clouded leopard | NIGHT (mostly) | [book] | unverified |
| 9 | Gaur | DAY (mostly) | [book] | unverified |
| 10–11 | Siamang, white-handed gibbon | DAY | morning songs [v1] | SAFE |
| 12 | Slow loris | NIGHT | [v1]; [snippet] Danum | SAFE |
| 13 | Western tarsier | NIGHT | [snippet] Danum | SAFE |
| 14 | Colugo | NIGHT | [snippet] Bako | SAFE |
| 15 | Binturong | NIGHT (mostly) | [book] | unverified |
| 16 | Pangolin | NIGHT | [snippet] Bako night list | SAFE |
| 17 | Mouse-deer | NIGHT / DAWN & DUSK | [snippet] Danum and Bako night lists | SAFE-after-check |
| 18 | Great argus | DAY | [book] | unverified |
| 19 | Hanging parrot | DAY | [book] | unverified |
| 20 | Python | NIGHT (mostly) | [book] | unverified |
| 21 | Flying frog | NIGHT | [book] | unverified |
| 22 | Birdwing | DAY | [book] | SAFE-after-check (butterflies fly by day) |
| 23 | Atlas moth | NIGHT | [book]; the v1 tip about outside lights at night fits | SAFE-after-check |
| 24 | Orchid mantis | DAY | [book] | unverified |
| 25 | Porcupine | NIGHT | [book] | unverified |
| 26 | Water monitor | DAY | [book] | unverified |
| 27 | Flying dragon | DAY | v1 tip: "gliding on sunny days" | SAFE-after-check |
| 28 | Dusky leaf monkey | DAY | [book] | unverified |
| 29 | Flying fox | NIGHT | [book] | SAFE-after-check |
| 30 | Black panther | DAY & NIGHT | [book] | avoid in a binary game |

### Inferences
- The safest "night animals" page uses the slow loris, tarsier, colugo, pangolin and mouse-deer, all backed by park night-walk lists. The safest "day animals" page uses the orangutan, the two gibbons, the flying dragon and the birdwing.

### Gaps
- No new sources were found for tiger, clouded leopard, binturong, python, porcupine, frog, parrot, argus, monitor or leaf monkey activity times.

---

## 3. Food chains (true eater → food links)

### Takeaway
Plant-eater links are well sourced: fruit or figs to hornbill, orangutan and binturong; leaves to tapir and leaf monkey; nectar to parrot and flying fox; ants and termites to pangolin; pipevine leaves to birdwing caterpillar; insects to mantis. Predator-to-prey links between two of the 30 animals are mostly unverified. The one sourced link (tiger eats sun bear) is unsuitable for children. Build each chain as "plant → animal" or "insect → animal", and end the tiger chain at "deer and wild pigs", which are not among the 30.

### Cited Findings
- Malayan tiger prey includes sambar deer, barking deer, wild boar and bearded pig. [snippet] — [Wikipedia Malayan tiger](https://en.wikipedia.org/wiki/Malayan_tiger). A WWF-Malaysia biologist says tiger numbers will fall if sambar deer numbers fall. [snippet] — [Mongabay 2013](https://news.mongabay.com/2013/10/scientists-to-save-the-malayan-tiger-save-its-prey/)
- The same Wikipedia snippet lists sun bear among tiger prey. **AVOID** printing this for children.
- Other v1 eater links: hornbill eats figs [v1](https://www.worldlandtrust.org/species/rhinoceros-hornbill/); orangutan eats fruit and spreads seeds [v1](https://borneonaturefoundation.org/?p=12196); pangolin eats ants and termites [v1](https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/); flying fox eats fruit and nectar [v1](https://animaldiversity.org/accounts/Pteropus_vampyrus/); hanging parrot drinks nectar [v1](https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268); birdwing caterpillars eat pipevine leaves [v1](https://troplep.org/TLR/5-1/pdf001.pdf); orchid mantis catches insects that visit flowers [v1](https://www.livescience.com/41605-predator-lures-prey-by-mimicking-flowers.html); tapir pulls leaves and fruit with its trunk-like nose [v1](https://news.mongabay.com/2016/09/black-white-and-unique-the-malayan-tapir-struggles-for-recognition/); dusky leaf monkey eats mostly leaves [v1](https://www.adelaidezoo.com.au/animals/dusky-leaf-monkey/); sun bear eats honey and insects [v1](https://www.nationalgeographic.com/animals/mammals/facts/sun-bear); flying frog tadpoles drop into water [v1](https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus); python squeezes its food [v1](https://en.wikipedia.org/wiki/Reticulated_python).
- Sun bear signs include opened termite mounds and logs torn apart while foraging for invertebrates. [snippet] — [Sarawak Forestry sun bear page](https://forestry.sarawak.gov.my/web/subpage/webpage_view/873)

**Table 3: food links (SAFE unless marked)**

| Food | → Eater (from the 30) | Source |
|---|---|---|
| Figs / fruit | Rhinoceros hornbill, orangutan, binturong, flying fox | v1 links above (binturong figs: [book] plus v1 tip "fig trees feed many animals") |
| Leaves | Tapir, dusky leaf monkey, proboscis monkey [book], colugo [book] | v1 / [book] |
| Nectar | Hanging parrot, flying fox, birdwing adult [book] | v1 |
| Pipevine leaves | Birdwing caterpillar | v1 |
| Ants & termites | Pangolin, flying dragon [book], sun bear (termite mounds) [snippet] | v1 / snippet |
| Honey | Sun bear | v1 |
| Flower-visiting insects | Orchid mantis | v1 |
| Insects | Flying frog [book], tarsier [book], slow loris [book] | unverified |
| Fish, crabs | Water monitor [book] | unverified |
| Rats, birds | Python [book] | unverified |
| Deer, wild pigs | Tiger | snippet (Wikipedia / Mongabay) |
| Monkeys, birds, small deer | Clouded leopard [book] | unverified; no source found |

**Example 3-link chains:**
- **SAFE:** "Fig tree → hornbill" and "Flower → insect → orchid mantis" (all v1).
- **SAFE-after-check:** "Pipevine plant → birdwing caterpillar". "Termites → pangolin".
- **AVOID:** any chain that ends with one of the 30 animals being eaten (tiger → sun bear, python → mouse-deer, clouded leopard → monkey). These are either unverified or upsetting for young children.

### Inferences
- A "who eats what?" matching page (animal to food icon) is better supported than linear predator chains.

### Gaps
- No source found for clouded leopard prey in Malaysia, python prey species in Malaysia, or water monitor diet. Search was attempted and no result covered them.

---

## 4. Animal groups

### Takeaway
The class of each animal is fixed by its scientific name in animals.py and confirmed by the v1 species accounts. All are SAFE to print. Note for teachers: the colugo, flying fox and flying dragon "fly" but are a mammal, a mammal and a reptile; the flying frog is an amphibian.

### Cited Findings
- Flying fox is a big bat (a mammal). [v1] — [ADW](https://animaldiversity.org/accounts/Pteropus_vampyrus/)
- Colugo is not a lemur and cannot truly fly (it is a mammal). [v1] — [Live Science](https://www.livescience.com/animals/land-mammals/colugo-the-flying-lemur-that-doesnt-fly-and-isnt-a-lemur)
- Flying dragon is a lizard. [v1] — [NatGeo Draco](https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard)
- Wallace's flying frog is an amphibian. [v1] — [NatGeo](https://www.nationalgeographic.com/animals/amphibians/facts/wallaces-flying-frog)

**Table 4: class per animal**

| Group | Animals (#) |
|---|---|
| Mammal (20) | tiger 1, tapir 2, orangutan 3, sun bear 5, elephant 6, proboscis monkey 7, clouded leopard 8, gaur 9, siamang 10, white-handed gibbon 11, slow loris 12, tarsier 13, colugo 14, binturong 15, pangolin 16, mouse-deer 17, porcupine 25, dusky leaf monkey 28, flying fox 29, black panther 30 |
| Bird (3) | rhinoceros hornbill 4, great argus 18, hanging parrot 19 |
| Reptile (3) | python 20, water monitor 26, flying dragon 27 |
| Amphibian (1) | flying frog 21 |
| Insect (3) | birdwing 22, atlas moth 23, orchid mantis 24 |

Totals: 20 mammals + 3 birds + 3 reptiles + 1 amphibian + 3 insects = 30.

### Inferences
- A "Who flies or glides?" odd-one-out is a strong activity: colugo (mammal), flying fox (mammal), flying dragon (reptile), flying frog (amphibian), hornbill (bird), birdwing (insect). Each of these has a v1 source.

### Gaps
- None for class. These are textbook classifications based on species identity.

---

## 5. Size comparisons

### Takeaway
Few exact numbers could be verified because ADW and Wikipedia were blocked. Verified superlatives already in v1 make a good "record-breakers" page: longest snake, biggest wild cattle, smallest bear, biggest gibbon, one of the smallest hoofed animals, second-heaviest lizard, one of the biggest moths. For a strict biggest-to-smallest ordering, use broad bands (as big as a car, as big as a dog, as big as your hand) and confirm the numbers before printing.

### Cited Findings
- Reticulated python is the longest snake in the world. [v1] — [Guinness](https://www.guinnessworldrecords.com/world-records/70275-longest-snake)
- Gaur is the biggest wild cattle [v1] — [Wikipedia Gaur](https://en.wikipedia.org/wiki/Gaur). It is also the tallest wild cattle. [snippet] — [Culture Trip Taman Negara](https://theculturetrip.com/asia/malaysia/articles/11-amazing-animals-you-can-see-in-taman-negara-malaysia)
- Sun bear is the smallest bear. [v1] — [NatGeo Kids](https://kids.nationalgeographic.com/animals/mammals/sun-bear)
- Siamang is the biggest gibbon. [v1] — [Smithsonian](https://nationalzoo.si.edu/node/6822)
- Lesser mouse-deer weighs about 1.5–2.5 kg. Chevrotains are the smallest hoofed mammals. [snippet] — [Guinness smallest ungulate](https://www.guinnessworldrecords.com/world-records/83199-smallest-ungulate). Zoo Taiping gives about 2 kg. [snippet] — [Zoo Taiping](https://zootaiping.gov.my/en/animal/139/details)
- Bornean orangutan males weigh about 50–100 kg and females 30–50 kg. Sources differ: another gives a male average of 87 kg. [snippet] — [ADW Pongo pygmaeus](https://animaldiversity.org/accounts/Pongo_pygmaeus/); [PIN factsheet](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-orang-utan/)
- Water monitor is the second-heaviest lizard after the Komodo dragon. [v1] — [UF crocdoc PDF](https://crocdoc.ifas.ufl.edu/publications/articles/Briggs-Gonzalez%20et%20al%202022%20Asian%20water%20monitor%20bioprofile.pdf)
- Large flying fox wings can stretch more than 1.5 m. [v1] — [SeaWorld](https://seaworld.org/animals/facts/mammals/malayan-flying-fox/)
- Atlas moth is one of the biggest moths in the world. [v1] — [NHM](https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html)
- Bornean elephants are the smallest elephants in Asia. [v1] — [IUCN 2024](https://www.iucn.org/press-release/202406/bornean-elephant-endangered-iucn-red-list)

**Table 5: size bands (for ordering; numbers need checking)**

| Band | Animals | Status |
|---|---|---|
| Giant (bigger than a car) | elephant, gaur | ordering SAFE (gaur is the biggest wild cattle; the elephant is plainly bigger) but no number verified |
| Very big (bigger than a grown-up) | tiger, tapir, python (length), water monitor (length), proboscis monkey (male), orangutan (male 50–100 kg) | numbers unverified except orangutan [snippet] |
| Medium (dog-sized) | sun bear, clouded leopard, black panther, binturong, siamang, gibbon, leaf monkey, porcupine, pangolin, hornbill, great argus (long tail) | unverified numbers |
| Small (cat-sized or smaller) | mouse-deer (~2 kg), colugo, slow loris, flying fox (body; wings >1.5 m) | mouse-deer [snippet]; others unverified |
| Tiny (fits in a hand) | tarsier, hanging parrot, flying frog, flying dragon, birdwing, atlas moth, orchid mantis | unverified numbers |

### Inferences
- A "Record Breakers of Malaysia" page using only the v1 superlatives is fully SAFE and needs no new numbers.

### Gaps
- No verified weights or lengths for tiger, tapir, gaur, sun bear, elephant, python, tarsier, parrot or moth wingspan. ADW and Wikipedia were blocked and the snippets did not cover them. Next step: the ADW species pages once animaldiversity.org is reachable.

---

## 6. Tracks and other signs

### Takeaway
Well-documented, child-friendly signs include sun bear claw marks on tree trunks, tapir three-toed prints, orangutan sleeping nests, the hornbill's sealed nest hole, the flying frog's foam nest, the argus "dance floor", gibbon morning songs, porcupine quill rattles, elephant dung and gaur at salt licks. Big-cat pugmarks were not sourced.

### Cited Findings
- Sun bears leave prominent claw marks on trunks they have climbed, much more obvious than those of other carnivores or monitor lizards. They also leave diggings, opened termite mounds and torn-apart logs. [snippet] — [Sarawak Forestry](https://forestry.sarawak.gov.my/web/subpage/webpage_view/873). Researchers use claw marks to survey sun bears. [snippet] — [J. Wildlife Mgmt via BioOne](https://bioone.org/journals/journal-of-wildlife-management/volume-72/issue-3/2007-098/Distinguishing-Asiatic-Black-Bears-and-Sun-Bears-by-Claw-Marks/10.2193/2007-098.short)
- Tapir front feet have 4 toes and hind feet have 3. Prints usually show 3 toes, because the fourth front toe barely touches the ground. One front print measured 15 cm across in sand. [snippet] — [ADW Tapirus indicus](https://animaldiversity.org/accounts/Tapirus_indicus/). A 1978 Taman Negara study followed tapir tracks. [snippet] — same source.
- In Taman Negara, any sighting, "even elephant dung", should be treated as a bonus. [snippet] — [Yahoo Malaysia](https://malaysia.news.yahoo.com/what-you-should-know-about-taman-negara-030438296.html)
- Gaur visit salt licks. [v1] — [Ecology Asia](https://www.ecologyasia.com/verts/mammals/gaur.htm). The Kumbang hide in Taman Negara overlooks a salt lick where a tapir and a gaur were seen. [snippet] — [mammalwatching PDF](https://www.mammalwatching.com/wp-content/uploads/2016/08/Malayan-Tapir-Malaysia-June-2018.pdf)
- Other v1 signs: orangutan nest each night [WWF](https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf); hornbill sealed nest hole [WLT](https://www.worldlandtrust.org/species/rhinoceros-hornbill/); flying frog foam nest above water [ADW](https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus); argus dance floor [MN Zoo](https://mnzoo.org/blog/animals/malay-great-argus); siamang throat-pouch calls [PIN](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/); porcupine quill rattle [Ecology Asia](https://www.ecologyasia.com/verts/mammals/malayan-porcupine.htm); binturong popcorn smell [Live Science](https://www.livescience.com/animals/land-mammals/binturong-the-bearcat-that-smells-like-hot-buttered-popcorn).

**Table 6: "Who left this sign?" matching**

| Sign | Animal | Status |
|---|---|---|
| Claw scratches up a tree trunk | Sun bear | SAFE-after-check |
| 3-toed footprint near a river | Tapir | SAFE-after-check (draw 3 toes) |
| Leafy nest high in a tree | Orangutan | SAFE |
| Tree hole sealed with mud and a slit | Rhinoceros hornbill | SAFE |
| Foam ball on a leaf over a pond | Wallace's flying frog | SAFE |
| Swept-clean patch on the forest floor | Great argus | SAFE |
| Loud morning songs | Siamang / gibbon | SAFE |
| Rattling sound | Porcupine | SAFE |
| Smell of buttered popcorn | Binturong | SAFE |
| Big round dung pile | Elephant | SAFE-after-check |
| Licked muddy ground (salt lick) | Gaur (also tapir) | SAFE |

### Gaps
- No source found for tiger or leopard pugmark shape or size, python tracks, or monitor lizard tail-drag tracks.

---

## 7. Malay vocabulary

### Takeaway
Several of the book's Malay names now have independent support: tenggiling, kubung, kancil, kongkang, lotong bercelak, seladang. Serindit, kuang raya, katak terbang, cicak terbang, harimau dahan, binturung, landak raya and keluang besar were **not** verified this round, nor any body-part or habitat words, because no DBP/PRPM page was reachable. Treat those as "check in PRPM before print".

### Cited Findings
- Tenggiling = pangolin (Manis javanica); Kubung = flying lemur / colugo. These are listed in Sarawak's protected animals list. [snippet] — [Sarawak Forestry Protected Animals](https://forestry.sarawak.gov.my/web/subpage/webpage_view/791)
- Kancil = mouse-deer. The word also means "clever person", which links to the Sang Kancil tales. [snippet] — [Wikipedia (IPFS mirror) Lesser mouse-deer](https://en.wikipedia-on-ipfs.org/wiki/Lesser_mouse-deer)
- Kongkang = slow loris (Nycticebus coucang). [snippet] — [Cilisos](https://cilisos.my/?p=138633)
- Lotong bercelak = dusky leaf monkey. The name refers to the white eye rings that look like spectacles. [snippet] — [MyBIS](https://www.mybis.gov.my/art/268)
- Seladang = gaur (Bos gaurus). [snippet] — [Culture Trip](https://theculturetrip.com/asia/malaysia/articles/11-amazing-animals-you-can-see-in-taman-negara-malaysia)

**Table 7: Malay names in animals.py and their verification status**

| # | Book name | Status |
|---|---|---|
| 1 | Harimau Malaya | SAFE: national name, but no new URL this round |
| 2 | Tapir / Cipan / Tenuk | unverified this round |
| 3 | Orang Utan | SAFE: the word is Malay |
| 4 | Enggang Badak | unverified |
| 5 | Beruang Madu | unverified (widely used) |
| 6 | Gajah | SAFE: basic word |
| 7 | Monyet Belanda | unverified |
| 8 | Harimau Dahan | unverified |
| 9 | Seladang | verified [snippet] |
| 10 | Siamang | SAFE: the English name is borrowed from Malay |
| 11 | Ungka Tangan Putih | unverified |
| 12 | Kongkang | verified [snippet] |
| 13 | Kera Hantu | unverified, and a "ghost" name could frighten young children |
| 14 | Kubung | verified [snippet] |
| 15 | Binturung | unverified spelling |
| 16 | Tenggiling | verified [snippet] |
| 17 | Kancil | verified [snippet] |
| 18 | Kuang Raya | unverified |
| 19 | Serindit | unverified (no result found) |
| 20 | Ular Sawa Batik | unverified |
| 21 | Katak Terbang | unverified (descriptive) |
| 22 | Kupu-kupu Raja Brooke | unverified |
| 23 | Rama-rama Atlas | unverified |
| 24 | Mentadak Orkid | unverified |
| 25 | Landak Raya | unverified |
| 26 | Biawak Air | unverified |
| 27 | Cicak Terbang | unverified |
| 28 | Lotong Bercelak | verified [snippet] |
| 29 | Keluang Besar | unverified |
| 30 | Harimau Kumbang | unverified |

### Inferences
- A name-matching game can safely use the 8 names marked verified or SAFE: Gajah, Orang Utan, Harimau Malaya, Seladang, Kancil, Tenggiling, Kubung, Kongkang. Lotong Bercelak and Siamang can join after a PRPM check.

### Gaps
- No sourced list of Malay body-part words was found. Candidates are ekor, sayap, paruh, belalai, kaki, sisik, duri, bulu. Habitat word candidates are hutan, sungai, pokok, gua, paya, bakau. All need a PRPM (prpm.dbp.gov.my) check, which was not reachable or searched successfully.
- Serindit, kuang raya and the other names above need a PRPM or MyBIS check.

---

## 8. Conservation actions for children in Malaysia

### Takeaway
The wildlife crime hotlines below are current as listed on MYCAT's site (via search snippet). MYCAT's own hotline (019-356 4194) is **discontinued**, so do not print it. The Central Forest Spine eco-viaducts (e.g. Sungai Yu) are real and child-friendly to explain. Phrase every action so the child tells a grown-up, never approaching poachers or animals themselves.

### Cited Findings
- **Peninsular Malaysia:** PERHILITAN hotline 1-800-88-5151, plus an online form at apps.wildlife.gov.my. **Sabah:** Sabah Wildlife Department 088-254767. **Sarawak:** Sarawak Forestry Corporation 1800-88-7777. MYCAT's own Wildlife Crime Hotline is no longer active. [snippet] — [MYCAT inquiries page](https://mycat.my/inquiries-1); the old PERHILITAN number is corroborated in a 2017 article — [Malay Mail 2017](https://www.malaymail.com/news/what-you-think/2017/04/07/serving-the-public-through-the-wildlife-crime-hotline-quek-yew-aun/1351389)
- The Sungai Yu eco-viaduct on the Central Spine Road lets tigers, elephants and other wildlife cross above traffic, between forest areas linked to Greater Taman Negara and Belum-Temengor. [snippet] — [BFM](https://bfm.my/article/sungai-yu-eco-via-duct); [The Rakyat Post](https://www.therakyatpost.com/?p=804171)
- Johor announced (Sept 2025) its first wildlife crossing along Federal Route FT50, including a 200 m viaduct. [snippet] — [The Star 2025](https://www.thestar.com.my/news/nation/2025/09/05/new-horizons-johor-to-build-first-animal-crossing-along-ft50-road)
- The Central Forest Spine programme aims to reconnect forests in Peninsular Malaysia. Sources disagree on the number of corridors (37 vs 15). [snippet] — [UNDP IC-CFS](https://www.undp.org/malaysia/stories/decade-conservation-reflecting-ic-cfs-programs-achievements)
- Tigers are poached for so-called healing properties. [snippet] — [WWF-Malaysia illegal wildlife trade page](https://wwf.org.my/how_you_can_help/donate_now/fight_illegal_wildlife_trade)
- Hides at Taman Negara must be booked with park officials. [snippet] — [Yahoo Malaysia](https://malaysia.news.yahoo.com/what-you-should-know-about-taman-negara-030438296.html)
- Kids' tips already in v1: never buy pangolin scales; never keep wild birds in cages; never feed monkeys; never shine bright torches at night animals; give elephants space and stay in the car; never touch snakes, tell a grown-up.

**Table 8: printable actions**

| Action | Phrasing for children | Status |
|---|---|---|
| Don't buy wildlife | "Never buy anything made from wild animals." | SAFE (v1 and WWF) |
| Report | "If you see a trapped or sold wild animal, tell a grown-up. They can call PERHILITAN on 1-800-88-5151 (Sabah: 088-254767, Sarawak: 1800-88-7777)." | SAFE-after-check: confirm the numbers on the official sites before print |
| Wildlife bridges | "In Malaysia, some roads have bridges so tigers and elephants can walk safely underneath the cars." (The viaduct lifts the road; animals pass beneath it.) | SAFE-after-check: wording must match how viaducts work |
| Pets | "Wild animals are not pets." | SAFE (v1) |
| Feeding | "Never feed wild animals or monkeys." | SAFE (v1) |
| Stay on trails | "Stay on the path with your grown-up." | No Malaysian source found; general-safety advice only |
| Quiet watching | "Watch quietly from far away." | SAFE (v1 tips) |

### Gaps
- No WWF-Malaysia or PERHILITAN kids' page with a "stay on trails" tip was found.
- PERHILITAN, Sabah Wildlife Department and SFC numbers were not confirmed on their own official sites, only via MYCAT's listing.

---

## 9. Protected areas to see the animals

### Takeaway
There is good support for mapping animals to Taman Negara (Pahang), Royal Belum (Perak), Danum Valley (Sabah), Kinabatangan (Sabah) and Bako (Sarawak). Stress that sightings are never guaranteed, and that many listed animals are rare or nocturnal.

### Cited Findings
- **Taman Negara:** the tapir is the park's mascot. Gaur (seladang), Asian elephant, tiger (rare), rhinoceros hornbill and great hornbill are present. Hides overlook salt licks. [snippet] — [Culture Trip](https://theculturetrip.com/asia/malaysia/articles/11-amazing-animals-you-can-see-in-taman-negara-malaysia); [Ecology Asia](https://www.ecologyasia.com/html-loc/taman-negara.htm); [KBA factsheet](https://www.keybiodiversityareas.org/site/factsheet/16043)
- **Royal Belum / Belum-Temengor:** 10 hornbill species (BirdLife). Tiger, elephant, gaur and tapir are among its threatened species. WWF camera traps recorded tapir, elephant and sun bear. [snippet] — [BirdLife factsheet](https://datazone.birdlife.org/site/factsheet/belum-temenggor-iba-malaysia/text); [The Star Jan 2026](https://www.thestar.com.my/news/nation/2026/01/02/royal-belum-still-the-hornbill-capital); [WWF 2023](https://www.worldwildlife.org/news/magazine/winter-2023/thriving-tigers-thriving-forests/)
- **Danum Valley:** orangutan, Sunda clouded leopard (rare), western tarsier, slow loris, colugo, binturong, mouse-deer, pygmy elephant, sun bear, great argus and hornbills. [snippet] — [Natural World Safaris](https://www.naturalworldsafaris.com/asia/borneo/danum-valley); [Yale e360](https://e360.yale.edu/features/in_imperiled_forests_of_borneo_a_rich_tropical_eden_endures)
- **Kinabatangan:** the "Borneo Big Five" are pygmy elephant, proboscis monkey, rhinoceros hornbill, estuarine crocodile and orangutan (orangutans are less reliable). Best seen at dawn and dusk. [snippet] — [Audley](https://www.audleytravel.com/borneo/country-guides/kinabatangan-river-cruise); [Malaysia Airlines Going Places](https://goingplaces.malaysiaairlines.com/kinabatangan-river-ecotourism/)
- **Bako (Sarawak's oldest national park):** proboscis monkey, silvered langur, colugo, plus pangolin, mouse-deer, tarsier and slow loris at night. [snippet] — [Culture Trip Bako](https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park); [The Star 2025](https://www.thestar.com.my/lifestyle/travel/2025/06/17/where-the-wild-waits)

**Table 9: park to animals**

| Park | State | Animals from the 30 |
|---|---|---|
| Taman Negara | Pahang/Kelantan/Terengganu | tapir, gaur, elephant, tiger (rare), rhinoceros hornbill |
| Royal Belum | Perak | rhinoceros hornbill (10 hornbill species), tiger, elephant, gaur, tapir, sun bear |
| Danum Valley | Sabah | orangutan, clouded leopard (rare), tarsier, slow loris*, colugo, binturong, mouse-deer, elephant, sun bear, great argus, hornbills |
| Kinabatangan | Sabah | proboscis monkey, elephant, rhinoceros hornbill, orangutan |
| Bako | Sarawak | proboscis monkey, colugo, pangolin, mouse-deer, tarsier, slow loris* |

\*Slow loris caution: the book's animal is the Sunda slow loris (Peninsula). Sources list "slow loris" for Danum and Bako, but in Borneo these are different loris species (animals.py verify note). Do not map the Sunda slow loris to Borneo parks.

### Inferences
- A "Where could you see me?" map page can safely pin 5 parks with 3–5 animals each. Add the line "Animals are shy, so you might only see their signs!"

### Gaps
- No official park species checklists were reached. All park lists come from travel and NGO snippets.
- No source was found for Peninsula parks with siamang, white-handed gibbon or dusky leaf monkey (e.g. Fraser's Hill, Kuala Selangor), or for black panther sighting locations.
