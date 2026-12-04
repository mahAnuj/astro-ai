"""#1690: the four "crawled, not indexed" /learn pages keep the inbound links added from indexed
articles. Each row removes one appended slug from a source article's `related=` tuple and must
turn its named test red. Navigation links only: no astrological claim is involved."""

_R = "src/astro_ai/learn_registry.py"
_LINK = "test_source_page_links_the_target_under_related_reading"

MUTATIONS = [
    ("#1690: krittika-nakshatra stops listing pushya-nakshatra under Related reading",
     _R,
     '        related=("ashwini-nakshatra", "bharani-nakshatra", "surya-sun-in-vedic-astrology", "pushya-nakshatra"),',
     '        related=("ashwini-nakshatra", "bharani-nakshatra", "surya-sun-in-vedic-astrology"),',
     _LINK),
    ("#1690: chitra-nakshatra stops listing pushya-nakshatra (pushya falls to 3 article sources, then fails the floor)",
     _R,
     '        related=("hasta-nakshatra", "mangal-mars-in-vedic-astrology", "swati-nakshatra", "pushya-nakshatra"),',
     '        related=("hasta-nakshatra", "mangal-mars-in-vedic-astrology", "swati-nakshatra"),',
     _LINK),
    ("#1690: guru-jupiter-in-vedic-astrology stops listing santan-prapti-children-in-kundli",
     _R,
     '"shani-saturn", "gochar-2027-planetary-transits", "santan-prapti-children-in-kundli"),',
     '"shani-saturn", "gochar-2027-planetary-transits"),',
     _LINK),
    ("#1690: pitru-dosh stops listing santan-prapti-children-in-kundli",
     _R,
     '        related=("kaal-sarp-dosh", "manglik-dosh", "surya-sun-in-vedic-astrology", "santan-prapti-children-in-kundli"),',
     '        related=("kaal-sarp-dosh", "manglik-dosh", "surya-sun-in-vedic-astrology"),',
     _LINK),
    ("#1690: jupiter-remedies stops listing santan-prapti-children-in-kundli (santan back to 2 article sources)",
     _R,
     '        related=("saturn-remedies", "guru-jupiter-in-vedic-astrology", "gajakesari-yoga", "santan-prapti-children-in-kundli"),',
     '        related=("saturn-remedies", "guru-jupiter-in-vedic-astrology", "gajakesari-yoga"),',
     _LINK),
    ("#1690: vimshottari-dasha-explained stops listing chandra-moon-in-vedic-astrology",
     _R,
     '        related=("rahu-mahadasha-ketu-antardasha", "sun-mahadasha", "shani-saturn", "chandra-moon-in-vedic-astrology"),',
     '        related=("rahu-mahadasha-ketu-antardasha", "sun-mahadasha", "shani-saturn"),',
     _LINK),
    ("#1690: kundali-matching-ashtakoot-guna-milan stops listing chandra-moon-in-vedic-astrology",
     _R,
     '"shukra-venus-in-vedic-astrology", "guru-jupiter-in-vedic-astrology", "chandra-moon-in-vedic-astrology"),',
     '"shukra-venus-in-vedic-astrology", "guru-jupiter-in-vedic-astrology"),',
     _LINK),
    ("#1690: a typo slug replaces pushya-nakshatra in krittika's tuple (related_articles() skips it silently)",
     _R,
     '"surya-sun-in-vedic-astrology", "pushya-nakshatra"),\n',
     '"surya-sun-in-vedic-astrology", "pushya-nakshtra"),\n',
     _LINK),
]
