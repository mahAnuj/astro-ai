"""#1600: the gochar-2026 page keeps its Moon-sign SEO title.

Reverting seo_title drops the page back to its long evergreen title, which the title
bounds and the "Moon Sign" / planet-name checks must catch."""

MUTATIONS = [
    ("#1600: gochar-2026 seo_title reverts to the long title (no seo_title set)",
     "src/astro_ai/learn_registry.py",
     '        seo_title="Gochar 2026: Jupiter, Saturn, Rahu-Ketu by Your Moon Sign",\n',
     "",
     "test_title_length_and_terms"),
]
