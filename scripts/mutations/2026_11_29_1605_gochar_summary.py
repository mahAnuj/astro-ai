"""#1605: the gochar-2026 summary (Article JSON-LD description and lede) names no dates.
tests/test_learn_gochar_2026_seo.py."""

_R = "src/astro_ai/learn_registry.py"

MUTATIONS = [
    ("#1605: the gochar-2026 summary names 'June 2026' again",
     _R, "Jupiter's exaltation in Cancer, Saturn still",
     "Jupiter entering exaltation in Cancer in June 2026, Saturn still",
     "test_summary_has_no_dates"),
    ("#1605: the gochar-2026 summary says 'late November' again",
     _R, "and the Rahu-Ketu axis shifting into Capricorn-Cancer. Here's",
     "and the Rahu-Ketu axis shifting into Capricorn-Cancer in late November. Here's",
     "test_summary_has_no_dates"),
]
