"""Sourced facts for animals 1-30 (researched 13 Dec 2026). Merged into ANIMALS by animals.py.
Each entry: facts = [(text, source_url)], tip = kind-explorer tip, verify = notes (never printed)."""
W = "https://en.wikipedia.org/wiki/"
FACTS = {
 "malayan_tiger": dict(facts=[
   ("Fewer than 150 Malayan tigers are left in the wild.", "https://www.malaymail.com/news/malaysia/2024/09/16/malayan-tigers-in-peril-fewer-than-150-left-in-peninsular-malaysia-amid-rising-threats-despite-revered-status/150519"),
   ("Two tigers stand on Malaysia's coat of arms, holding up the shield.", W + "Coat_of_arms_of_Malaysia"),
   ("Tigers need big, safe forests to find food and raise their cubs.", "https://malaysia.wcs.org/Wildlife/Tiger.aspx")],
   tip="Big cats need big forests. Help by never buying anything made from wild animals."),
 "bornean_orangutan": dict(facts=[
   ("Orangutans live only on Borneo and Sumatra. In Malaysia, they live in Sabah and Sarawak.", "https://wwf.panda.org/knowledge_hub/endangered_species/great_apes/orangutans"),
   ("Every night, an orangutan builds a new sleeping nest of branches high up in a tree.", "https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf"),
   ("Orangutans eat lots of fruit and spread the seeds, so they help plant the forest.", "https://borneonaturefoundation.org/?p=12196")],
   tip="Watch orangutans quietly from far away. They can catch colds from people."),
 "rhinoceros_hornbill": dict(facts=[
   ("The orange 'horn' on top of its beak is called a casque.", "https://cincinnatizoo.org/animals/rhinoceros-hornbill/"),
   ("Mum hornbill stays sealed inside a tree hole with her eggs. Dad passes food through a small slit.", "https://www.worldlandtrust.org/species/rhinoceros-hornbill/"),
   ("Hornbills eat figs and other fruit, and they spread the seeds across the forest.", "https://www.worldlandtrust.org/species/rhinoceros-hornbill/")],
   tip="Big old trees are hornbill homes. Help protect them."),
 "sun_bear": dict(facts=[
   ("The sun bear is the smallest bear in the world.", "https://kids.nationalgeographic.com/animals/mammals/sun-bear"),
   ("Its very long tongue can reach honey and insects deep inside trees.", "https://www.nationalgeographic.com/animals/mammals/facts/sun-bear"),
   ("The golden patch on its chest is different on every sun bear.", W + "Sun_bear")],
   tip="Sun bears are wild animals, not pets. Never try to keep one."),
 "asian_elephant": dict(facts=[
   ("Asian elephants have smaller, rounder ears than African elephants.", "https://www.nationalgeographic.com/animals/mammals/facts/asian-elephant"),
   ("The tip of its trunk has one 'finger' for picking up small things.", "https://nationalzoo.si.edu/animals/asian-elephant"),
   ("In Borneo, wild elephants live only in Sabah. They are the smallest elephants in Asia.", "https://www.iucn.org/press-release/202406/bornean-elephant-endangered-iucn-red-list")],
   tip="If you see elephants on the road, stay in the car and give them lots of space.",
   verify=["Fixed in 3.1: map shades Peninsula + Sabah only (range=pen_sabah)."]),
 "clouded_leopard": dict(facts=[
   ("For the size of its head, the clouded leopard has the longest fangs of any wild cat.", "https://nationalzoo.si.edu/animals/clouded-leopard"),
   ("Special ankle bones let it climb down trees head first.", "https://nationalzoo.si.edu/animals/clouded-leopard"),
   ("In Sabah and Sarawak lives a different species: the Sunda clouded leopard.", "https://nationalzoo.si.edu/animals/clouded-leopard")],
   tip="Clouded leopards are shy. Quiet forests help them feel safe."),
 "gaur": dict(facts=[
   ("The gaur, or seladang, is the biggest wild cattle in the world.", W + "Gaur"),
   ("Its lower legs are white or pale yellow, like it is wearing socks.", "https://www.ecologyasia.com/verts/mammals/gaur.htm"),
   ("Gaur often visit salt licks to lick minerals from the ground.", "https://www.ecologyasia.com/verts/mammals/gaur.htm")],
   tip="Never walk close to big wild animals. Watch them from far away."),
 "siamang": dict(facts=[
   ("The siamang is the biggest of all the gibbons.", "https://nationalzoo.si.edu/node/6822"),
   ("It blows up the pouch on its throat until it is as big as its head, to make very loud calls.", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/"),
   ("Mums and dads sing loud songs together, often in the morning.", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/")],
   tip="Listen for gibbon songs in the morning, but never shout back at them."),
 "white_handed_gibbon": dict(facts=[
   ("It gets its name from its white hands and feet.", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/"),
   ("It swings from branch to branch using its long arms.", "https://nationalzoo.si.edu/node/6822"),
   ("Mum and dad sing a loud morning duet. Mum's big song is called the 'great call'.", "https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/")],
   tip="Gibbons belong in the trees, not in cages. Never keep one as a pet."),
 "sunda_slow_loris": dict(facts=[
   ("Slow lorises are the only venomous primates. They lick a patch near their elbows to make a venom bite.", "https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html"),
   ("Its huge eyes help it see in the dark, when it comes out to feed.", "https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html"),
   ("It moves slowly and quietly along branches, so it is hard to spot.", W + "Sunda_slow_loris")],
   tip="Never touch or tickle a slow loris. It is a wild animal, not a pet."),
 "western_tarsier": dict(facts=[
   ("Each of its eyes is about as big as its whole brain.", "https://animaldiversity.org/accounts/Tarsius_bancanus/"),
   ("Its eyes cannot move, so it turns its head to look behind it, like an owl.", "https://animaldiversity.org/accounts/Tarsius_bancanus/"),
   ("It leaps between thin stems low down, close to the forest floor.", "https://neprimateconservancy.org/horsfields-tarsier/")],
   tip="Never shine bright torches at night animals. It hurts their big eyes."),
 "colugo": dict(facts=[
   ("The colugo is often called a 'flying lemur', but it is not a lemur and it cannot fly.", "https://www.livescience.com/animals/land-mammals/colugo-the-flying-lemur-that-doesnt-fly-and-isnt-a-lemur"),
   ("It glides between trees on a cape of skin that joins its neck, legs and tail.", "https://www.nhm.ac.uk/discover/colugos-expert-gliders-of-the-forest.html"),
   ("A mother colugo can wrap her baby in her soft skin cape.", "https://www.nparks.gov.sg/florafaunaweb/fauna/4/7/478")],
   tip="Look up on tree trunks at dusk. A colugo might be hiding there."),
 "binturong": dict(facts=[
   ("A binturong smells like buttered popcorn.", "https://www.livescience.com/animals/land-mammals/binturong-the-bearcat-that-smells-like-hot-buttered-popcorn"),
   ("Its tail can grip branches like an extra hand.", "https://animals.sandiegozoo.org/node/170"),
   ("It is called a 'bearcat', but it is neither a bear nor a cat.", "https://www.nationalgeographic.com/animals/mammals/facts/binturong")],
   tip="Fig trees feed many animals. Help protect them."),
 "sunda_pangolin": dict(facts=[
   ("Its scales are made of keratin, the same stuff as your fingernails.", "https://www.zsl.org/pangolins"),
   ("When it is scared, it rolls up into a tight, scaly ball.", "https://www.nationalgeographic.com/animals/mammals/facts/sunda-pangolin"),
   ("It has no teeth. It licks up ants and termites with a very long, sticky tongue.", "https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/")],
   tip="Never buy anything made from pangolin scales."),
 "lesser_mouse_deer": dict(facts=[
   ("It is one of the smallest hoofed animals in the world.", "https://biodiversitysg.nparks.gov.sg/our-biodiversity/mammals/ungulates-hoofed-animals/lesser-mousedeer/"),
   ("It is called a mouse-deer, but it is not a true deer.", W + "Lesser_mouse-deer"),
   ("In Malay folk tales, Sang Kancil is a clever little mouse-deer who tricks bigger animals.", W + "Lesser_mouse-deer")],
   tip="Ask a grown-up to tell you a Sang Kancil story!"),
 "great_argus": dict(facts=[
   ("The male clears a patch of forest floor to use as his dance floor.", "https://mnzoo.org/blog/animals/malay-great-argus"),
   ("When he dances, he spreads his long wing feathers into a giant fan covered in eye-spots.", W + "Great_argus"),
   ("It is named after Argus, a giant with a hundred eyes in old Greek stories.", W + "Great_argus")],
   tip="If you find a cleared patch on the forest floor, leave it as it is."),
 "blue_crowned_hanging_parrot": dict(facts=[
   ("It sleeps hanging upside down from a branch, like a bat.", W + "Blue-crowned_hanging_parrot"),
   ("Only the male has a red throat patch. Both have a blue spot on the head.", "https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268"),
   ("It drinks nectar from flowers high in the trees.", "https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268")],
   tip="Wild birds should fly free. Never keep wild birds in cages."),
 "reticulated_python": dict(facts=[
   ("The reticulated python is the longest snake in the world.", "https://www.guinnessworldrecords.com/world-records/70275-longest-snake"),
   ("It is not venomous. It squeezes its food instead.", W + "Reticulated_python"),
   ("It is a very good swimmer.", W + "Reticulated_python")],
   tip="If you see a snake, stay back and tell a grown-up. Never touch it."),
 "wallaces_flying_frog": dict(facts=[
   ("It glides from tree to tree, using its big webbed feet like parachutes.", "https://www.nationalgeographic.com/animals/amphibians/facts/wallaces-flying-frog"),
   ("Sticky pads on its toes help it land softly on tree trunks.", "https://www.nationalgeographic.com/animals/amphibians/facts/wallaces-flying-frog"),
   ("It lays eggs in a foam nest above water. The tadpoles drop down into the water.", "https://animaldiversity.org/accounts/Rhacophorus_nigropalmatus")],
   tip="Frogs need clean water. Never throw rubbish into streams."),
 "rajah_brookes_birdwing": dict(facts=[
   ("It is Malaysia's national butterfly.", "https://malaymail.com/news/life/2024/07/28/sabah-conserves-national-butterfly-rajah-brookes-birdwing-for-future-generations/145218"),
   ("It is named after James Brooke, the first Rajah of Sarawak.", W + "Birdwing"),
   ("Its caterpillars eat the leaves of pipevine plants.", "https://troplep.org/TLR/5-1/pdf001.pdf")],
   tip="Look at butterflies, but never catch them. Their wings break easily."),
 "atlas_moth": dict(facts=[
   ("The atlas moth is one of the biggest moths in the world.", "https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html"),
   ("A grown-up atlas moth has no working mouth. It lives for only one or two weeks.", "https://www.floridamuseum.ufl.edu/mcguire/news/2026/01/creature-corner-the-atlas-moth-attacus-atlas-at-the-mcguire-center"),
   ("The tips of its wings look like snake heads, which may scare hungry birds away.", "https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html")],
   tip="Let moths rest. Turning off outside lights at night helps them."),
 "orchid_mantis": dict(facts=[
   ("Its legs look like flower petals.", W + "Hymenopus_coronatus"),
   ("Insects think it is a flower. When they come close, the mantis catches them.", "https://www.livescience.com/41605-predator-lures-prey-by-mimicking-flowers.html"),
   ("It can slowly change colour between pink and brown to match its background.", W + "Hymenopus_coronatus")],
   tip="Look closely at flowers. Some of them might be insects!"),
 "malayan_porcupine": dict(facts=[
   ("When it is scared, it rattles the hollow quills on its tail.", "https://www.ecologyasia.com/verts/mammals/malayan-porcupine.htm"),
   ("It cannot shoot its quills. They come loose only when something touches them.", "https://massaudubon.org/news/latest/the-truth-about-porcupine-projectiles"),
   ("In Sabah and Sarawak, it shares the forest with another kind: the thick-spined porcupine.", "https://mammaldiversity.org/taxon/1001285")],
   tip="If you hear rattling quills, walk away slowly."),
 "water_monitor": dict(facts=[
   ("It is the second-heaviest lizard in the world, after the Komodo dragon.", "https://crocdoc.ifas.ufl.edu/publications/articles/Briggs-Gonzalez%20et%20al%202022%20Asian%20water%20monitor%20bioprofile.pdf"),
   ("It swims well, using its flat tail like a paddle.", "https://columbuszoo.org/animals/common-water-monitor"),
   ("It flicks its forked tongue in and out to smell.", "https://seaworld.org/animals/facts/reptiles/malayan-water-monitor")],
   tip="Monitor lizards often visit parks and rivers. Give them space and never feed them."),
 "flying_dragon": dict(facts=[
   ("Long ribs open out flaps of skin like wings, so it can glide between trees.", "https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard"),
   ("Males flash a bright flap of skin under their chin to show off.", "https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard"),
   ("It almost never touches the ground. Mothers climb down only to lay eggs in the soil.", "https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard")],
   tip="Look for flying lizards gliding between tree trunks on sunny days."),
 "dusky_leaf_monkey": dict(facts=[
   ("White rings round its eyes make it look like it is wearing glasses.", "https://www.adelaidezoo.com.au/animals/dusky-leaf-monkey/"),
   ("Its babies are born bright orange. They turn grey within their first few months.", "https://www.thestar.com.my/news/true-or-not/2025/09/17/quickcheck-is-it-true-that-the-silvery-langur039s-fur-colour-changes-with-age"),
   ("It eats mostly leaves.", "https://www.adelaidezoo.com.au/animals/dusky-leaf-monkey/")],
   tip="Never feed monkeys in parks. Human food makes them sick."),
 "large_flying_fox": dict(facts=[
   ("Its wings can stretch more than 1.5 metres wide.", "https://seaworld.org/animals/facts/mammals/malayan-flying-fox/"),
   ("A flying fox is a big bat. It hangs upside down to rest.", "https://animaldiversity.org/accounts/Pteropus_vampyrus/"),
   ("It eats fruit and nectar, and it spreads seeds to help forests grow back.", "https://animaldiversity.org/accounts/Pteropus_vampyrus/")],
   tip="Bats help fruit trees. Never disturb a bat roost."),
 "black_panther": dict(facts=[
   ("A black panther is a leopard with black fur.", "https://news.mongabay.com/2015/09/rare-spotted-leopards-sighted-on-malaysian-peninsula/"),
   ("Its spots are still there. You can see them if you look very closely.", "https://www.nwf.org/Magazines/National-Wildlife/2007/Malasian-Mystery"),
   ("In Peninsular Malaysia, almost all leopards are black.", "https://nottingham.ac.uk/news/pressreleases/2015/july/malaysias-black-panthers-finally-reveal-their-leopards-spots.aspx")],
   tip="Protecting forests protects leopards too."),
}
