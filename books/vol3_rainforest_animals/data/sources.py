"""Short, printable names for the source websites behind each Wild Fact (page 49 and the links file)."""
from urllib.parse import urlparse

NAMES = {
    "adelaidezoo.com.au": "Adelaide Zoo", "animaldiversity.org": "Animal Diversity Web (Univ. of Michigan)",
    "animals.sandiegozoo.org": "San Diego Zoo", "biodiversitysg.nparks.gov.sg": "NParks Singapore",
    "borneonaturefoundation.org": "Borneo Nature Foundation", "cincinnatizoo.org": "Cincinnati Zoo",
    "columbuszoo.org": "Columbus Zoo", "crocdoc.ifas.ufl.edu": "Univ. of Florida (Briggs-Gonzalez et al. 2022)",
    "ecologyasia.com": "Ecology Asia", "en.wikipedia.org": "Wikipedia", "floridamuseum.ufl.edu": "Florida Museum",
    "guinnessworldrecords.com": "Guinness World Records", "iucn.org": "IUCN (2024)",
    "kids.nationalgeographic.com": "National Geographic Kids", "livescience.com": "Live Science",
    "louisvillezoo.org": "Louisville Zoo", "malaymail.com": "Malay Mail (2024)", "malaysia.wcs.org": "WCS Malaysia",
    "mammaldiversity.org": "Mammal Diversity Database", "massaudubon.org": "Mass Audubon", "mnzoo.org": "Minnesota Zoo",
    "nationalgeographic.com": "National Geographic", "nationalzoo.si.edu": "Smithsonian's National Zoo",
    "neprimateconservancy.org": "New England Primate Conservancy", "news.mongabay.com": "Mongabay (2015-16)",
    "nhm.ac.uk": "Natural History Museum, London", "nottingham.ac.uk": "Univ. of Nottingham (2015)",
    "nparks.gov.sg": "NParks Singapore", "nwf.org": "National Wildlife Federation", "primate.wisc.edu": "Primate Info Net (Univ. of Wisconsin)",
    "scienceworld.scholastic.com": "Scholastic Science World", "seaworld.org": "SeaWorld", "thestar.com.my": "The Star (2025)",
    "troplep.org": "Tropical Lepidoptera Research", "worldanimalprotection.org": "World Animal Protection",
    "worldlandtrust.org": "World Land Trust", "wwf.org.uk": "WWF-UK", "wwf.panda.org": "WWF", "zsl.org": "ZSL",
}


def name_of(url):
    d = urlparse(url).netloc.lower().removeprefix("www.")
    n = NAMES[d]
    if d == "en.wikipedia.org":
        n += ": " + url.rsplit("/", 1)[-1].replace("_", " ")
    return n
