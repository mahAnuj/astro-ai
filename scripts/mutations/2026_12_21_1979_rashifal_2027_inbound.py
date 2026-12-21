"""#1979 item 2: gochar-2026 and sade-sati list the Rashifal 2027 hub under Related reading.

Owner ruling 2026-12-21. Each row drops the hub from one page's `related` and must turn
the named test red."""

MUTATIONS = [
    ("#1979: gochar-2026 stops listing the Rashifal 2027 hub under Related reading",
     "src/astro_ai/learn_registry.py",
     '        related=("rashifal-2027", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),',
     '        related=("sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),',
     "test_the_ranking_pages_link_the_rashifal_2027_hub_under_related_reading"),
    ("#1979: sade-sati stops listing the Rashifal 2027 hub under Related reading",
     "src/astro_ai/learn_registry.py",
     '        related=("rashifal-2027", "shani-saturn", "rahu-mahadasha-ketu-antardasha"),',
     '        related=("shani-saturn", "rahu-mahadasha-ketu-antardasha"),',
     "test_the_ranking_pages_link_the_rashifal_2027_hub_under_related_reading"),
]
