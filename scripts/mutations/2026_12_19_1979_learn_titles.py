"""#1979: ten /learn article titles fit 60 chars, keyword first."""

MUTATIONS = [
    ("#1979: the Ashwini seo_title goes back to the 71-char original",
     "src/astro_ai/learn_registry.py",
     'seo_title="Ashwini Nakshatra: Celestial Healer, First Lunar Mansion",',
     'seo_title="Ashwini Nakshatra: The Celestial Healer, First of the 27 Lunar Mansions",',
     "test_learn_title_fits_the_serp_window_and_leads_with_its_keyword"),

    ("#1979: the Punarvasu title leads with its epithet instead of the keyword",
     "src/astro_ai/learn_registry.py",
     'seo_title="Punarvasu Nakshatra: The Return Home — Aditi\'s Renewal",',
     'seo_title="The Return Home — Punarvasu Nakshatra: Aditi\'s Renewal",',
     "test_learn_title_fits_the_serp_window_and_leads_with_its_keyword"),

    ("#1979: the Ketu Remedies title regains 'What Actually Works' (61 chars)",
     "src/astro_ai/learn_registry.py",
     'seo_title="Ketu Remedies: Ganesha, Mantra, Service — What Works",',
     'seo_title="Ketu Remedies: Ganesha, Mantra, Service — What Actually Works",',
     "test_learn_title_fits_the_serp_window_and_leads_with_its_keyword"),
]
