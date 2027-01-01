"""#2437: the Saturn Mahadasha article. Exercised by tests/test_saturn_mahadasha_claims.py."""

MUTATIONS = [
    ("saturn-mahadasha: an antardasha length is mistyped",
     "src/astro_ai/templates/learn/saturn-mahadasha.html",
     "<strong>Saturn-Rahu</strong> — 34.2 months",
     "<strong>Saturn-Rahu</strong> — 36.2 months",
     "test_antardasha_months_are_computed_and_sum_to_228"),
    ("saturn-mahadasha: a health outcome is named",
     "src/astro_ai/templates/learn/saturn-mahadasha.html",
     "the same three-factor rule, applied twice:",
     "the same three-factor rule, applied twice, and a risk to health:",
     "test_no_worst_or_outcome_words"),
    ("saturn-mahadasha: sade-sati loses its link to the page",
     "src/astro_ai/templates/learn/sade-sati.html",
     'href="/learn/saturn-mahadasha/"',
     'href="/learn/saturn-remedies/"',
     "test_six_pages_link_to_it"),
]
