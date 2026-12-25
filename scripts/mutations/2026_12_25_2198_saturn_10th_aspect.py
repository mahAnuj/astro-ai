"""#2198: the Saturn-in-10th guide's aspect section. tests/test_learn_saturn_10th_aspect_2198.py."""

_T = "src/astro_ai/templates/learn/saturn-in-10th-house-career.html"

MUTATIONS = [
    ("#2198: the aspect conclusion drops the 4th house",
     _T, "So Saturn in the 10th aspects the 12th, 4th and 7th houses of the chart.",
     "So Saturn in the 10th aspects the 12th and 7th houses of the chart.",
     "test_the_aspect_h2_exists_once_and_names_the_12th_4th_7th"),
    ("#2198: the section claims he aspects the house he sits in",
     _T, "he does not aspect the 10th house he sits in", "he also aspects the 10th house he sits in",
     "test_the_aspect_h2_exists_once_and_names_the_12th_4th_7th"),
    ("#2198: the hedge sentence becomes a verdict",
     _T, "is therefore not settled by the placement alone", "is therefore always harsh",
     "test_the_section_keeps_the_hedge_and_the_raman_quote"),
    ("#2198: the section states an age",
     _T, "Counting the 10th house as the first, those are:",
     "Counting the 10th house as the first, those are, from age 36:",
     "test_the_section_gives_no_age_and_no_harm_claim"),
    ("#2198: the Kundli pointer is removed",
     _T, "the <em>Planetary positions</em> panel of your <a href=\"/kundli\">free Kundli</a> lists them.",
     "the Planetary positions panel of your chart lists them.",
     "test_the_section_points_to_the_kundli_planetary_positions"),
]
