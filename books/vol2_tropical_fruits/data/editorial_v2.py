"""Editorial v2 corrections (9 Dec 2026), applied on top of fruits.py.

Draft v1 is preserved at commit 3575374. Every change here has a source that was
read on 2026-12-09 (see editorial/FACT_CHECK.md). Geographic standard: Kew POWO
native range. A fruit is NATIVE if POWO lists Malaya or Borneo as native range.
"""

MORTON_G = "https://www.growables.org/information/TropicalFruit/"
POWO = "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:"

FAMILY_EN = {
    "Malvaceae": "mallow family", "Sapindaceae": "soapberry family", "Clusiaceae": "mangosteen family",
    "Meliaceae": "mahogany family", "Moraceae": "fig family", "Sapotaceae": "sapodilla family",
    "Musaceae": "banana family", "Caricaceae": "papaya family", "Bromeliaceae": "pineapple family",
    "Anacardiaceae": "cashew family", "Myrtaceae": "myrtle family", "Oxalidaceae": "wood-sorrel family",
    "Cactaceae": "cactus family", "Cucurbitaceae": "gourd family", "Arecaceae": "palm family",
    "Rutaceae": "citrus family", "Burseraceae": "frankincense family", "Annonaceae": "custard-apple family",
    "Passifloraceae": "passion-flower family",
}

# How it grows (POWO life form, or the source named in FACT_CHECK.md).
HABIT = {
    "Durian": "a tall tree", "Rambutan": "a tree", "Mangosteen": "a tree", "Langsat": "a tree", "Duku": "a tree",
    "Cempedak": "a tree, right on its trunk", "Ciku": "a tree", "Banana": "a giant herb", "Papaya": "a giant herb",
    "Pineapple": "a low, spiky plant", "Mango": "a tree", "Guava": "a small tree", "Starfruit": "a tree",
    "Dragon Fruit": "a cactus", "Watermelon": "a vine", "Coconut": "a palm", "Pomelo": "a tree", "Kuini": "a tree",
    "Wax Apple": "a tree", "Snake Fruit": "a spiny palm", "Pulasan": "a tree", "Mata Kucing": "a tree",
    "Dabai": "a tree", "Tarap": "a tree", "Bambangan": "a tall tree", "Sentul": "a tree", "Ambarella": "a tree",
    "Soursop": "a small tree", "Passion Fruit": "a climbing vine", "Sugar Apple": "a small tree",
}

# Where it first grew wild (Kew POWO native range, simplified for children).
HOME = {
    "Durian": "Borneo and Sumatra", "Rambutan": "Malaysia and nearby islands", "Mangosteen": "Peninsular Malaysia and Borneo",
    "Langsat": "Taiwan to Malaysia and New Guinea", "Duku": "Taiwan to Malaysia and New Guinea",
    "Cempedak": "southern Thailand to Indonesia", "Ciku": "Mexico and Central America", "Banana": "Southeast Asia",
    "Papaya": "tropical America", "Pineapple": "South America", "Mango": "India and Myanmar",
    "Guava": "tropical America", "Starfruit": "eastern Indonesia", "Dragon Fruit": "Mexico and Central America",
    "Watermelon": "north-east Africa", "Coconut": "the Philippines to the Pacific", "Pomelo": "Assam to Indo-China",
    "Kuini": "Indo-China", "Wax Apple": "north-east India to the Pacific", "Snake Fruit": "Java and Sumatra",
    "Pulasan": "Malaysia and nearby islands", "Mata Kucing": "Malaysia and Borneo", "Dabai": "Borneo, Sumatra and Palawan",
    "Tarap": "Borneo and nearby islands", "Bambangan": "Borneo", "Sentul": "Southeast Asia to New Guinea",
    "Ambarella": "eastern Indonesia and the Pacific", "Soursop": "tropical America", "Passion Fruit": "South America",
    "Sugar Apple": "Mexico to Colombia",
}

# Per-fruit overrides. "facts" replaces the whole list. "heritage" is the index of the
# fact printed with the MALAYSIAN HERITAGE label.
CHANGES = {
    "Durian": dict(
        facts=[("Durian flowers open in the late afternoon. At night, bats carry their pollen.", "https://hort.purdue.edu/newcrop/morton/durian_ars.html"),
               ("Inside are 5 little rooms full of creamy flesh.", "https://www.britannica.com/plant/durian"),
               ("Some Malay families mix ripe durian with salt and let it ferment to make tempoyak.", "https://www.sciencedirect.com/science/article/abs/pii/S1878450X20301748")],
        heritage=2, verify=[]),
    "Rambutan": dict(heritage=0),
    "Mangosteen": dict(facts=[
        ("Count the little 'flower' on the bottom. It tells you how many white pieces are inside!", "https://hort.purdue.edu/newcrop/morton/mangosteen.html"),
        ("Some botanists think wild mangosteen trees once grew in the forests of Kemaman, Terengganu.", "https://hort.purdue.edu/newcrop/morton/mangosteen.html"),
        ("Its purple juice can stain your clothes, so wear an old shirt.", "https://hort.purdue.edu/newcrop/morton/mangosteen.html")], verify=[]),
    "Langsat": dict(sci="Epicharis parasitica", verify=[]),
    "Duku": dict(sci="Epicharis parasitica", verify=[]),
    "Cempedak": dict(facts=[
        ("Its fruits grow right on the trunk and the big branches.", MORTON_G + "Chempedak.htm"),
        ("It is a cousin of tarap and jackfruit. They all belong to the fig family.", POWO + "582622-1"),
        ("Many people in Malaysia dip cempedak in batter and fry it. This snack is called cempedak goreng.", "http://www.seasaltwithfood.com/2009/09/deep-fried-cempedak-fritters.html")],
        heritage=2, verify=["Colours are suggestions"]),
    "Banana": dict(facts=[
        ("People first grew bananas in New Guinea and Southeast Asia, about 7,000 years ago.", "https://www.promusa.org/Domestication+of+the+banana"),
        ("Wild banana plants grow naturally in Peninsular Malaysia.", "https://powo.science.kew.org/taxon/797527-1"),
        ("Its 'trunk' is not wood. It is made of leaves rolled up tightly together.", "https://www.promusa.org/Morphology+of+banana+plant")],
        sci="Musa (banana plants)", verify=[]),
    "Pineapple": dict(facts=[
        ("Josapine is Malaysia's own pineapple. MARDI scientists made it by crossing two older kinds.", "https://www.itfnet.org/v1/2018/12/josapine-malaysia/"),
        ("Each 'eye' on a pineapple grew from one small purple flower.", "https://hort.purdue.edu/newcrop/morton/pineapple.html"),
        ("A new pineapple plant can grow from the leafy top or from little shoots on the old plant.", MORTON_G + "PineappleJuliaMorton.htm")],
        heritage=0, verify=[]),
    "Mango": dict(facts=[
        ("People in India have grown mangoes for more than 4,000 years.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3249901/"),
        ("Kuini, bambangan and ambarella are its cousins.", POWO + "69913-1"),
        ("Today mango trees grow in warm countries everywhere.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3249901/")], verify=[]),
    "Guava": dict(facts=[
        ("One guava can hold more than 100 tiny hard seeds.", "https://hort.purdue.edu/newcrop/morton/guava.html"),
        ("Guava trees have smooth, copper-coloured bark that peels off.", "https://hort.purdue.edu/newcrop/morton/guava.html"),
        ("Birds and other animals eat guavas and spread the seeds.", MORTON_G + "GuavaCRFG.htm")], verify=[]),
    "Starfruit": dict(facts=[
        ("Slice it across and every piece is a star!", "https://hort.purdue.edu/newcrop/morton/carambola.html"),
        ("Its leaves fold up at night.", "https://hort.purdue.edu/newcrop/morton/carambola.html"),
        ("There are two kinds: small sour ones and bigger sweet ones.", MORTON_G + "CarambolaJuliaMorton.htm")],
        safety_src="https://pmc.ncbi.nlm.nih.gov/articles/PMC7735120/", verify=[]),
    "Dragon Fruit": dict(facts=[
        ("Dragon fruit grows on a cactus.", POWO + "77163184-1"),
        ("Malaysia grows white-flesh, red-flesh and yellow-skin dragon fruit.", "https://ap.fftc.org.tw/article/1602"),
        ("Its big white flowers open at night and close by morning.", "https://www.facebook.com/OxfordBGA/posts/short-and-sweet-the-flowers-of-selenicereus-undatus-dragon-fruit-play-a-fleeting/1458181273005985/")], verify=[]),
    "Watermelon": dict(facts=[
        ("People have grown watermelons for more than 4,000 years.", "https://pubmed.ncbi.nlm.nih.gov/26141130/"),
        ("Watermelon first came from Africa.", POWO + "291938-1"),
        ("A watermelon is about 92% water!", "https://www.watermelon.org/nutrition/watermelons-benefits/")], verify=[]),
    "Coconut": dict(
        status="Introduced (first grew wild on islands from the Philippines to the Pacific)",
        facts=[("Coconut palms first grew wild on islands from the Philippines to the Pacific.", POWO + "666160-1"),
               ("People first grew coconuts in two places: Southeast Asia and southern India.", "https://pubmed.ncbi.nlm.nih.gov/21731660/"),
               ("A coconut can float across the sea on its thick, hairy husk.", "https://www.britannica.com/science/How-do-coconuts-disperse-seeds-across-oceans")],
        verify=[]),
    "Wax Apple": dict(facts=[
        ("Wax apple grows naturally from north-east India to the Pacific, including Malaysia.", POWO + "602209-1"),
        ("Its Malay name is jambu air. 'Air' means water, because the fruit is so juicy.", "https://prpm.dbp.gov.my/cari1?keyword=jambu+air"),
        ("It is a cousin of guava. Both belong to the myrtle family.", POWO + "602209-1")],
        heritage=1, verify=[]),
    "Mata Kucing": dict(heritage=0),
    "Dabai": dict(facts=[
        ("Dabai grows wild only in Borneo, Sumatra and Palawan.", POWO + "127442-1"),
        ("Inside the hard seed is a nut that people can eat.", "https://www.researchgate.net/publication/391662238_Development_and_Evaluation_of_Dabai_Kernel_Canarium_Odontophyllum_Miq_Spread"),
        ("In Sarawak, dabai is soaked in warm water for a few minutes to make it soft before eating.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9572975/")],
        heritage=2, verify=["Colours are suggestions"]),
    "Tarap": dict(facts=[
        ("Tarap is covered in soft bumps about 1 cm long.", "https://www.nparks.gov.sg/florafaunaweb/flora/3/5/3575"),
        ("It is a cousin of cempedak and jackfruit.", POWO + "850422-1"),
        ("The people of Borneo knew there were two kinds of tarap. Scientists later proved them right!", "https://www.nsf.gov/news/indigenous-borneans-knew-tree-was-two-distinct")],
        heritage=2),
    "Bambangan": dict(facts=[
        ("Bambangan is one of the biggest mango fruits. One can weigh more than 1 kg!", "https://www.sciencedirect.com/topics/agricultural-and-biological-sciences/mangifera"),
        ("Its rough brown skin looks like a potato.", "https://www.sciencedirect.com/topics/agricultural-and-biological-sciences/mangifera"),
        ("In Sabah, people make a pickle from it called nonsom bambangan.", "https://www.theborneopost.com/2026/10/05/nonsom-bambangan-from-traditional-delicacy-to-sabah-heritage-food/")],
        heritage=2),
    "Ambarella": dict(facts=[
        ("The stone inside is spiky, like a little hedgehog.", MORTON_G + "AmbarellaPopenoe.htm"),
        ("Its fruits fall while still green and hard, then turn golden as they ripen.", MORTON_G + "AmbarellaJuliaMorton.htm"),
        ("In Malaysia, many people eat kedondong green and crunchy with a dip.", "https://specialtyproduce.com/produce/Kedondong_12821.php")],
        heritage=2, verify=["Colours are suggestions"]),
    "Passion Fruit": dict(facts=[
        ("A passion fruit is ripest when its skin is wrinkly.", "https://hort.purdue.edu/newcrop/morton/passionfruit.html"),
        ("It grows on a climbing vine, not a tree.", POWO + "321964-2"),
        ("Purple passion fruit likes cool hills, such as Cameron Highlands.", "https://gobowtie.com/my/en/blog/passion-fruit/")], verify=["Colours are suggestions"]),
    "Sugar Apple": dict(facts=[
        ("Its bumpy skin is made of little segments.", MORTON_G + "annonasquamosa.htm"),
        ("When it is ripe, the segments pull apart easily.", MORTON_G + "annonasquamosa.htm"),
        ("It is a cousin of soursop.", "https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:1966-1")], verify=["Colours are suggestions"]),
}


def apply(fruits):
    names = {f["en"] for f in fruits}
    assert set(CHANGES) <= names and set(HABIT) == names and set(HOME) == names
    for f in fruits:
        f.update(CHANGES.get(f["en"], {}))
        f["habit"], f["home"] = HABIT[f["en"]], HOME[f["en"]]
        f["family_en"] = FAMILY_EN[f["family"]]
        f.setdefault("heritage", None)
        assert len(f["facts"]) == 3, f["en"]
    return fruits
