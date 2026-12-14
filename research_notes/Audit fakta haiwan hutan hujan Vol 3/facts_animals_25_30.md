# Fact audit: animals 25-30 (book pages 29-34), Rainforest Animals of Malaysia Vol. 3

Scope: Malayan Porcupine (p29), Asian Water Monitor (p30), Flying Dragon (p31), Dusky Leaf Monkey (p32), Large Flying Fox (p33), Black Panther (p34). Printed text was read from `data/animals.py`, `data/facts_v1.py` and the rendered PDF (pdftotext p29-p34). The PDF matches the data files exactly.

Method note: this session's network blocks direct page fetches from en.wikipedia.org, ecologyasia.com, nottingham.ac.uk, forestry.sarawak.gov.my and reptile-database.reptarium.cz. The evidence below therefore comes from web-search result snippets. Every URL listed appeared in search results, but none was opened in full, so the wording of each claim has not been checked against the page itself. Items marked "unverified" had no supporting snippet. To confirm them, allow those hosts and check them in a follow-up pass. The source URLs printed in `facts_v1.py` for ecologyasia and nottingham.ac.uk could not be opened.

## 25 Malayan Porcupine (p29)

### Takeaway
The page is largely accurate. Range "both" is correct: *Hystrix brachyura* occurs in Borneo as subspecies *H. b. longicauda*. Borneo also has a second, endemic species, the thick-spined porcupine (*H. crassispinis*). The page never claims quills are shot, but the quill-shooting myth is common, so a "cannot shoot quills" fact is worth adding.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Malayan Porcupine | OK. Also called "Common porcupine" in Borneo sources | Malayan Porcupine | https://forestry.sarawak.gov.my/web/subpage/webpage_view/866 (search snippet) |
| ms: Landak Raya | OK. GBIF lists "Landak Raya" as a Malay name | Landak Raya | https://gbif.org/species/5219890 (search snippet) |
| sci: Hystrix brachyura | OK | Hystrix brachyura | https://www.mammaldiversity.org/taxon/1001284 |
| range: both (Peninsula, Sabah & Sarawak) | OK. Sarawak Forestry lists *H. b. longicauda* from "many localities throughout the lowlands and hills. Up to 900 m on G. Kinabalu" (Kinabalu is in Sabah) | Peninsula, Sabah & Sarawak | https://forestry.sarawak.gov.my/web/subpage/webpage_view/866 |
| (context) Bornean porcupine | Not printed. *H. crassispinis* (thick-spined porcupine) is endemic to Borneo, so Sabah and Sarawak have two porcupine species | No change needed. Optional note: "In Borneo, it shares the forest with the thick-spined porcupine." | https://mammaldiversity.org/taxon/1001285 ; https://gbif.org/species/5219883 |
| Home: Forest and forest edge | OK. Sarawak Forestry says "Occurs in forests and cultivated areas" | Forest, forest edge and farms | https://forestry.sarawak.gov.my/web/subpage/webpage_view/866 |
| Eats: Roots, bark and fallen fruit | OK. Snippets say "fallen fruits including oil palm, roots and stems", and EOL says "roots, tubers, bark and fallen fruit" | Roots, bark and fallen fruit | https://forestry.sarawak.gov.my/web/subpage/webpage_view/866 ; https://api.eol.org/pages/1038712/articles |
| Awake: Night | OK. EOL snippet says it forages at night | Night | https://api.eol.org/pages/1038712/articles |
| Fact 1: "When it is scared, it rattles the hollow quills on its tail." | OK in substance. Hollow rear quills act as a resonance chamber for the warning rattle. Cited ecologyasia page could not be opened | When it is scared, it rattles the hollow quills on its tail. | https://wildlifepark.novascotia.ca/node/1144 (search snippet, general porcupine); printed source unverified |
| Fact 2: "It also stamps its feet and snorts to warn others away." | Plausible for *Hystrix*, but unverified: the printed ecologyasia source could not be opened | Keep only after ecologyasia is checked; otherwise use the replacement fact below | https://www.ecologyasia.com/verts/mammals/malayan-porcupine.htm (unverified) |
| Fact 3: "If that does not work, it runs backwards into the attacker with its quills up." | Plausible: backward charging is typical of Old World porcupines. Unverified this session | Keep only after the source is checked | same as above (unverified) |
| Suggested replacement or added fact | Myth-buster suited to the age group | It cannot shoot its quills. They come loose only when something touches them. | https://wildlifepark.novascotia.ca/node/1144 ; https://massaudubon.org/news/latest/the-truth-about-porcupine-projectiles |
| Tip: "If you hear rattling quills, walk away slowly." | OK | Same | n/a |
| Real Colours: dark brown; quill white; quill black bands | OK. Sarawak Forestry says it "appears blackish with the white parts of the quills prominent from a distance" | Dark brown to black; white quills with black bands | https://forestry.sarawak.gov.my/web/subpage/webpage_view/866 |
| IUCN | Least Concern (2016 assessment, errata 2017, cited on Wikipedia) | Record only. Not needed in print | https://Www.Wikipedia.org/wiki/Hystrix_hodgsoni (search result) |

### Inferences
- The page does not state the quill-shooting myth. Swapping fact 2 or 3 for the "cannot shoot quills" fact gives readers a well-sourced myth-buster.

### Gaps
- The ecologyasia.com page (source for all three printed facts) could not be opened, so the stamping, snorting and backward-charging claims are unconfirmed this session.
- No Sabah-specific record was seen apart from the Kinabalu mention.

## 26 Asian Water Monitor (p30)

### Takeaway
Fact 1 needs a qualifier. The water monitor is usually described as the second-heaviest lizard after the Komodo dragon, but it is not the second-longest: the crocodile monitor can be longer (the length point is unverified this session). Use "second-heaviest". Everything else is OK.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Asian Water Monitor; sci: Varanus salvator | OK | Same | https://animaldiversity.org/accounts/Varanus_salvator |
| ms: Biawak Air | Standard Malay usage; no source snippet seen | Biawak Air (unverified) | unverified |
| range: both | OK. Found across South and Southeast Asia including Malaysia; Borneo presence is widely documented, but no state-level snippet was seen | Peninsula, Sabah & Sarawak | https://columbuszoo.org/animals/common-water-monitor |
| Home: Rivers, mangroves and towns | OK. A study of an urban population (Thailand) eating fish, crabs, turtles and frogs supports "towns" | Same | https://en.wikipedia.org/wiki/Asian_water_monitor (search snippet) |
| Eats: Fish, crabs and other animals | OK. Opportunistic carnivore and scavenger | Fish, crabs, frogs, eggs and dead animals | https://columbuszoo.org/animals/common-water-monitor ; https://en.wikipedia.org/wiki/Asian_water_monitor |
| Awake: Day | OK (generally diurnal; no snippet seen) | Day | unverified |
| Fact 1: "It is the second-biggest lizard in the world, after the Komodo dragon." | Ambiguous. Sources say "second-largest" or, more precisely, "second-heaviest lizard, after the Komodo dragon". Adults are usually 1.5-2 m; the record is 3.21 m. The crocodile monitor (*V. salvadorii*) can be longer (unverified this session) | It is the second-heaviest lizard in the world, after the Komodo dragon. | https://en.wikipedia.org/wiki/Asian_water_monitor (search snippet); printed source https://crocdoc.ifas.ufl.edu/publications/articles/Briggs-Gonzalez%20et%20al%202022%20Asian%20water%20monitor%20bioprofile.pdf (not opened) |
| Fact 2: "It swims well, using its flat tail like a paddle." | OK. "Tail is compressed from side to side... used as a paddle while swimming" | Same | https://columbuszoo.org/animals/common-water-monitor ; https://en.wikipedia.org/wiki/Asian_water_monitor |
| Fact 3: "It flicks its forked tongue in and out to smell." | OK. This is standard varanid biology; the printed SeaWorld source was not opened | Same | https://seaworld.org/animals/facts/reptiles/malayan-water-monitor (unverified) |
| Optional extra fact | Child-friendly alternative | It can stay underwater for up to 30 minutes. | https://en.wikipedia.org/wiki/Asian_water_monitor (search snippet) |
| Tip: give space, never feed | OK | Same | n/a |
| Real Colours: dark grey; yellow spots | OK. Dark body with yellow spots or bands, brighter in young animals | Same | unverified (no colour snippet) |
| IUCN | Least Concern | Record only | https://en.wikipedia.org/wiki/Asian_water_monitor (search snippet) |

### Inferences
- "Second-heaviest" is the safest wording and is easy for children to understand.

### Gaps
- The Briggs-Gonzalez et al. 2022 PDF was not opened. Its exact wording on size ranking is unconfirmed.

## 27 Flying Dragon (p31) - PRIORITY

### Takeaway
"Draco spp." with range "both" is accurate at genus level: several *Draco* species occur in Peninsular Malaysia, Sabah and Sarawak. The classic name *Draco volans* should NOT be printed for Malaysia. Malaysian and Singapore populations formerly called *D. volans* are now *D. sumatranus* (common gliding lizard), elevated to species in 2001. If the book names one species, use *Draco sumatranus*: it is recorded in the Peninsula, Sabah and Sarawak, and it is IUCN Least Concern. "Wing orange" and "throat yellow" vary by species and sex, so a generic colour note is safer.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Flying Dragon | Acceptable as a popular name, but most field guides say "gliding lizard" or "flying lizard" | Option A (keep genus): Flying Lizard. Option B (one species): Common Gliding Lizard | https://nparks.gov.sg/florafaunaweb/fauna/8/5/850 |
| sci: Draco spp. | OK at genus level. Malaysia has about 11 species (Grismer 2006; count may be out of date after the 2018 revisions). If one species is named, use *Draco sumatranus*; do not use *D. volans* | Option A: Draco (several species). Option B: Draco sumatranus | https://journals.ku.edu/iguana/article/download/17597/15857 ; https://reptile-database.reptarium.cz/Draco/sumatranus (search snippet) |
| *D. sumatranus* status | Formerly *D. volans*; "elevated to full species status in 2001 by McGuire & Kiew (2001)". Reptile Database range: "Malaysia (incl. Pulau Tioman, Borneo: Sabah, Sarawak)", Thailand, Singapore, Natuna. IUCN Least Concern (2019) | Best single-species choice for a Peninsula + Borneo page | https://nparks.gov.sg/florafaunaweb/fauna/8/5/850 ; https://reptile-database.reptarium.cz/Draco/sumatranus ; https://tb.plazi.org/GgServer/html/88502B73FFC7B829FF6B401D7B1A0B9E |
| Other Malaysian Draco (context) | *D. cornutus*: Borneo endemic (Sabah, Sarawak). *D. quinquefasciatus*: Peninsula, Singapore, Sumatra, Borneo (Sarawak, Danum Valley in Sabah). *D. melanopogon*: Peninsula (Borneo presence unconfirmed this session). *D. fimbriatus*: Thailand, Peninsula, Sumatra, Borneo; Peninsula populations partly split as *D. punctatus* (McGuire et al. 2018) | Supports the genus-level "both" range | https://www.wikipedia.com/wiki/Draco_cornutus ; https://www.ecologyasia.com/verts/lizards/five-banded_gliding_lizard.htm ; https://www.ecologyasia.com/verts/lizards/fringed-gliding-lizard.htm (all search snippets) |
| ms: Cicak Terbang | OK. A historical source gives "Chichak terbang" or "Kubin" for *Draco*. "Cicak Kubin" is unverified as a modern standard name | Cicak Terbang | https://collections.lib.utah.edu/details?id=273064 (search snippet) |
| range: both | OK at genus level, and also OK for *D. sumatranus* | Peninsula, Sabah & Sarawak | https://reptile-database.reptarium.cz/Draco/sumatranus |
| Home: Rainforest trees | OK. *D. sumatranus* also lives in gardens, plantations and parks (unverified) | Trees in forests and gardens | unverified for gardens |
| Eats: Ants and termites | OK. "Small insects, usually ants and termites" | Same | https://nparks.gov.sg/florafaunaweb/fauna/8/5/850 ; https://wikipedia.com/wiki/Draco_sumatranus (search snippet) |
| Awake: Day | OK (diurnal and heliothermic; no explicit snippet) | Day | unverified |
| Fact 1: "Long ribs open out flaps of skin like wings, so it can glide between trees." | OK. The patagium is supported by elongated ribs | Same | https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard |
| Fact 2: "Males flash a bright flap of skin under their chin to show off." | OK (male dewlap display). Note that females of some species also have smaller dewlaps (unverified) | Same | https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard |
| Fact 3: "It almost never touches the ground. Mothers climb down only to lay eggs in the soil." | OK per the printed NatGeo source (not opened in full) | Same | https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard |
| Optional extra fact | Glide distance. National Geographic gives up to 30 ft (about 9 m) per glide for Draco in general, not species-specific | It can glide about 9 metres from one tree to the next. | https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard (search snippet) |
| Tip: look for flying lizards on sunny days | OK | Same | n/a |
| Real Colours: bark brown; wing orange; throat yellow | Species-dependent. Body bark-brown or grey is general. Wing (patagium) colour varies (orange, red, brown or black-banded) and dewlap colour varies (yellow in some species). Not wrong, but not true of every species | Bark brown body; bright patterned wings; yellow throat flap (varies by species) | unverified (no colour snippet for *D. sumatranus*) |
| IUCN | *D. sumatranus*: Least Concern (2019). Genus: n/a | Record only | https://reptile-database.reptarium.cz/Draco/sumatranus (search snippet) |

### Inferences
- Recommendation: keep it generic as "Flying Lizard (Draco)", with Malay "Cicak Terbang" and range "both". This avoids mismatches between species, the art and colours. If the editor wants a binomial, print *Draco sumatranus* (Common Gliding Lizard) and check that the illustration's wing and dewlap colours match that species.
- Avoid *Draco volans*: under current taxonomy, Malaysian populations are *D. sumatranus*. The current *D. volans* range is unconfirmed this session, but it is generally given as Java, Bali and nearby islands.

### Gaps
- Exact wing and dewlap colours of *D. sumatranus* could not be confirmed.
- *D. melanopogon* in Borneo was not confirmed.
- The current total of Malaysian *Draco* species is unsettled (11 in 2006; the 2018 splits change it).

## 28 Dusky Leaf Monkey (p32)

### Takeaway
Content is correct, but the Malay name "Lotong Cenekah" could not be found in any source. Sources give "Lotong bercelak" and "Lotong Cengkung"; Lotong bercelak fits the spectacled look. The "turns grey at about 6 months" timing is borderline: Malaysian sources say grey by about 3-6 months, so "in a few months" is safer. IUCN Endangered.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Dusky Leaf Monkey; sci: Trachypithecus obscurus | OK. Also called spectacled langur or spectacled leaf monkey | Same | https://animaldiversity.org/accounts/Trachypithecus_obscurus ; https://mammaldiversity.org/taxon/1000710 |
| ms: Lotong Cenekah | No source found for "cenekah". Search snippets give "Lotong bercelak" in Malaysia (a page apparently on mybis.gov.my) and "Lotong Cengkung" (GBIF) | Lotong Bercelak (verify against MyBIS/PERHILITAN before print) | https://www.mybis.gov.my/art/268 (search result, attribution of snippet not confirmed) ; https://gbif.org/species/197824538 |
| range: peninsula | OK. Range is Myanmar, Thailand and Peninsular Malaysia (occasionally Singapore). Not found in Borneo | Peninsular Malaysia | https://zoolstud.sinica.edu.tw/Journals/59/59-64.pdf ; https://Www.Wikipedia.org/wiki/Dusky_langur (search snippets) |
| Home: Forest and parks | OK (forest; also forest-edge parks such as Penang Hill and Langkawi, unverified) | Same | unverified for "parks" |
| Eats: Leaves and fruit | OK | Same | https://animaldiversity.org/accounts/Trachypithecus_obscurus (not opened) |
| Awake: Day | OK | Day | unverified |
| Fact 1: white rings round eyes like glasses | OK. "Incomplete white rings around its eyes resembling spectacles" | Same | https://www.mybis.gov.my/art/268 (search snippet) |
| Fact 2: "Its babies are born bright orange. They turn grey when they are about 6 months old." | Orange babies OK. Malaysian sources say head and back go grey by about 4 months and the whole body by about 6 months; another says 3-5 months (silvered langur) | Its babies are born bright orange. They turn grey within their first few months. | https://malaysianwildlifephotography.blogspot.com/2020/12/dusky-langurs-why-orange-babies.html ; https://www.thestar.com.my/news/true-or-not/2025/09/17/quickcheck-is-it-true-that-the-silvery-langur039s-fur-colour-changes-with-age |
| Fact 3: "It eats mostly leaves." | OK | Same | https://www.adelaidezoo.com.au/animals/dusky-leaf-monkey/ (printed; not opened) |
| Tip: never feed monkeys | OK | Same | n/a |
| Real Colours: dark grey; white eye rings; baby orange | OK | Same | sources above |
| IUCN | Endangered (Wikipedia, "classified as endangered in 2015"). An older Plazi treatment says Near Threatened, which is out of date | Record: Endangered. Optional print: "It is endangered." | https://Www.Wikipedia.org/wiki/Dusky_langur (search snippet) |

### Inferences
- "Lotong Cenekah" may be a garbled form of "Lotong Cengkung" or a regional name. Confirm the Malay name with MyBIS or PERHILITAN before reprinting.

### Gaps
- No official PERHILITAN Malay name was confirmed.
- The IUCN assessment year was not confirmed from the Red List directly.

## 29 Large Flying Fox (p33)

### Takeaway
Accurate overall. The wingspan is understated: sources say "more than 1.5 m", and up to 1.8 m. The species is IUCN Endangered, mainly from hunting, which is worth noting in the tip. Malay "Keluang" is fine; "Keluang Besar" is more specific.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Large Flying Fox; sci: Pteropus vampyrus | OK (also called Malayan flying fox) | Same | https://animaldiversity.org/accounts/Pteropus_vampyrus/ |
| ms: Keluang | OK but generic. GBIF lists "Keluang Besar" | Keluang Besar (or keep Keluang) | https://www.gbif.org/species/5218644 (search snippet) |
| range: both | OK. Described as the largest bat on Borneo in a Sarawak (UNIMAS) study | Peninsula, Sabah & Sarawak | https://threatenedtaxa.org/index.php/JoTT/article/download/6977/8293?inline=1 (search snippet) |
| Home: Forest, mangroves and orchards | OK (mangrove roosts and orchard visits are well known; no snippet) | Same | unverified |
| Eats: Fruit and nectar | OK | Same | https://animaldiversity.org/accounts/Pteropus_vampyrus/ |
| Awake: Night | OK (nocturnal and crepuscular) | Night | https://animaldiversity.org/accounts/Pteropus_vampyrus/ (not opened) |
| Fact 1: "Its wings can stretch up to 1.5 metres wide." | Understated. Scientific American says "wingspan of more than 1.5 meters"; SeaWorld says up to 1.8 m; it is among the world's largest bats | Its wings can stretch more than 1.5 metres wide, wider than a grown-up is tall. | https://www.scientificamerican.com/blog/extinction-countdown/worlds-largest-bat-being-hunted-into-extinction/ ; https://seaworld.org/animals/facts/mammals/malayan-flying-fox/ |
| Fact 2: big bat, hangs upside down to rest | OK | Same | https://animaldiversity.org/accounts/Pteropus_vampyrus/ |
| Fact 3: eats fruit and nectar, spreads seeds | OK (also pollinates flowers, for example durian; not checked this session) | It eats fruit and nectar, and spreads seeds to help forests grow. | https://animaldiversity.org/accounts/Pteropus_vampyrus/ |
| Tip: never disturb a bat roost | OK. Could add that hunting is the main threat | Same | n/a |
| Real Colours: black wings; orange-brown mantle | OK | Same | unverified (no colour snippet) |
| Printed source https://en.wikipedia.org/wiki/Large_flying_fox | Weak source type for a print book | Replace with the Scientific American or SeaWorld URL | as above |
| IUCN | Endangered (IUCN 2022). Older "Near Threatened" listings are out of date | Record: Endangered. Optional print: "It is endangered because of hunting." | https://mammaldiversity.org/taxon/1004507 ; https://en.wikipedia.org/wiki/Large_flying_fox (search snippets) |

### Inferences
- Printing "up to 1.5 m" is technically wrong, because the true maximum is higher. "More than 1.5 metres" is correct.

### Gaps
- No Sabah-specific population data was found.

## 30 Black Panther (p34) - PRIORITY

### Takeaway
The core message is correct: a black panther is a melanistic leopard, and almost all leopards south of the Isthmus of Kra are black. Kawanishi et al. 2010 found only black leopards there. Tan et al. 2015 later photographed two spotted leopards in Ulu Muda, Kedah, so "almost all" is exactly right. The subspecies *P. p. delacouri* is correct under Kitchener et al. 2017. For children, a simpler "Panthera pardus" is clearer. Leopards do not occur in Borneo, so range "peninsula" is correct.

### Cited Findings
| Field / statement as printed | Problem | Corrected statement | Source URL |
|---|---|---|---|
| en: Black Panther | OK as a popular name; the text correctly explains it is a leopard. Optional heading: "Black Panther (Black Leopard)" | Black Panther (Black Leopard) | https://mongabay.co.id/2025/03/27/macan-tutul-dan-macan-kumbang-satu-spesies-dua-nama/ |
| ms: Harimau Kumbang | OK. "Harimau Kumbang" is the black leopard and "Harimau Bintang" the spotted one (ESABII; historical "Rimau kumbang" means black-beetle tiger). PERHILITAN officers use "harimau kumbang" for leopards in Negeri Sembilan. Note: PERHILITAN press usage has also applied "harimau bintang" to clouded leopards, so avoid that term | Harimau Kumbang | https://www.esabii.biodic.go.jp/database/mammal/carnivora/panthera_pardus.html ; https://collections.lib.utah.edu/details?id=271696 ; https://www.kosmo.com.my/?p=385127 (search snippets) |
| sci: Panthera pardus delacouri | Correct. Indochinese leopard, Pocock 1930, accepted in the Kitchener et al. 2017 CATnews Special Issue 11 revision | Recommend the simpler "Panthera pardus" (black form) for a children's book; *P. p. delacouri* is acceptable | https://repository.si.edu/items/3d130d51-a9e7-47b0-b24a-422fbebce472/full ; https://gbif.org/species/5219438 ; https://ielc.libguides.com/sdzg/factsheets/leopard/taxonomy |
| range: peninsula | OK. Leopards are not found in Borneo (Sunda clouded leopard is Borneo's largest cat; this point is unverified this session). Peninsular range has "greatly reduced distributions in Malaysia" | Peninsular Malaysia | https://www.zoo.ox.ac.uk/node/1993591 |
| Home: Rainforest | OK | Same | n/a |
| Eats: Deer, wild pigs and monkeys | Plausible; no Malaysia-specific diet source seen | Same (unverified) | unverified |
| Awake: Day and night | OK (leopards are active by day and night; camera-trap records at all hours; unverified this session) | Same | unverified |
| Fact 1: "A black panther is a leopard with black fur." | OK. Leopards and black leopards are one species | Same | https://mongabay.co.id/2025/03/27/macan-tutul-dan-macan-kumbang-satu-spesies-dua-nama/ |
| Fact 2: "Its spots are still there. You can see them if you look very closely." | OK. Hedges et al. 2015 (Oryx) used infrared camera traps to reveal the rosettes of melanistic leopards in Malaysia. The printed NWF and Nottingham URLs could not be opened | Its spots are still there. Special night cameras can show them clearly. (or keep the printed text) | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0030605315000988 (search result, not opened; Hedges et al. attribution unverified) |
| Fact 3: "In Peninsular Malaysia, almost all leopards are black." | OK. Kawanishi et al. 2010: 22 sites, 42,565 trap-nights, 445 photos of black leopards, and all 29 spotted photos from north of the Isthmus of Kra. Tan et al. 2015 then found 2 spotted leopards in Ulu Muda FR, Kedah | Same | https://bioone.org/journals/tropical-conservation-science/volume-8/issue-3/194008291500800310/The-discovery-of-two-spotted-leopards-Panthera-pardus-in-Peninsular/10.1177/194008291500800310.full ; https://news.mongabay.com/2015/09/rare-spotted-leopards-sighted-on-malaysian-peninsula/ |
| Printed source https://en.wikipedia.org/wiki/Black_panther | Weak source type | Replace with the Mongabay or BioOne URL | as above |
| Tip: protecting forests protects leopards | OK. Main threats are poaching for wildlife trade, prey loss and habitat loss | Same | https://www.zoo.ox.ac.uk/node/1993591 |
| Real Colours: black; hidden spots; eye green-gold | OK. Eye colour is not verified; leopard eyes are typically yellow-green or gold | Same | unverified |
| IUCN | Species *Panthera pardus*: Vulnerable. Subspecies *P. p. delacouri*: Critically Endangered (IUCN 2019, Rostro-García et al.). The 2016 paper proposed Endangered and estimated 973-2,503 animals left in about 6.2% of the historical range | Record. Optional print: "Leopards in Malaysia are in danger and protected by law." (legal-protection wording unverified) | https://panthera.org/newsroom/panthera-study-finds-indochinese-leopard-functionally-extinct-cambodia-signaling-loss ; https://en.wikipedia.com/wiki/Indochinese_leopard ; https://eld.bl.uk/catalog/100070947859_0x000001 |

### Inferences
- The "verify" note in `animals.py` is confirmed: rosettes are still present, and the animal is Peninsula-only in Malaysia.
- "Almost all" is the right hedge. "All" would be wrong after Tan et al. 2015.

### Gaps
- The Kawanishi et al. 2010 paper was not opened. Its figures come from Tan et al. 2015 and Mongabay as quoted in search snippets.
- The Nottingham 2015 press release and the Hedges et al. 2015 Oryx paper could not be opened, so their exact content is not confirmed.
- No Malaysia-specific leopard diet source was found.

## Summary of required changes (priority order)

1. p33 Large Flying Fox, fact 1: "up to 1.5 metres" should become "more than 1.5 metres". Status is Endangered.
2. p30 Water Monitor, fact 1: "second-biggest" should become "second-heaviest".
3. p32 Dusky Leaf Monkey: Malay name "Lotong Cenekah" is unverified (sources give Lotong Bercelak or Lotong Cengkung). Soften "about 6 months" to "within their first few months".
4. p31 Flying Dragon: keep genus-level, or name *Draco sumatranus*; never *D. volans*. Consider the English name "Flying Lizard". Real Colours vary by species.
5. p29 Porcupine: confirm the ecologyasia facts (stamping, backward charge), or swap one for "It cannot shoot its quills."
6. p34 Black Panther: content is correct. Optionally simplify the scientific name to *Panthera pardus*, and replace the Wikipedia source URLs.

IUCN record: Malayan porcupine LC; Asian water monitor LC; *Draco sumatranus* LC; dusky leaf monkey EN; large flying fox EN; leopard VU (Indochinese subspecies CR). Print a status only for the EN/CR animals (28, 29, 30) if the book format allows, as one short line.
