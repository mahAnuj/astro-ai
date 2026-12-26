"""#2240: the planets-in-7th "which planet is the 7th house lord" answer. tests/test_learn_planets_in_7th_lord_answer_2240.py."""

_T = "src/astro_ai/templates/learn/planets-in-7th-house-marriage.html"
_G = "src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html"

MUTATIONS = [
    ("#2240: the answer h2 is renamed",
     _T, "<h2>Which planet is the 7th house lord?</h2>", "<h2>About the 7th house lord</h2>",
     "test_the_answer_h2_exists_once_after_the_tip_and_before_framing"),
    ("#2240: Cancer rising gets the Moon as 7th lord",
     _T, "Cancer, Saturn; Leo, Saturn", "Cancer, Moon; Leo, Saturn",
     "test_the_twelve_pairs_match_the_chart_oracle"),
    ("#2240: Capricorn rising gets Saturn as 7th lord",
     _T, "Capricorn, the Moon", "Capricorn, Saturn",
     "test_five_pairs_typed_independently"),
    ("#2240: the rule names the rising sign itself",
     _T, "the sign opposite your rising sign", "the sign of your rising sign",
     "test_the_block_states_the_rule"),
    ("#2240: the guide section anchor id is removed",
     _G, '<h2 id="your-7th-lord-by-ascendant">', "<h2>",
     "test_the_answer_links_to_an_anchor_that_exists"),
    ("#2240: the link fragment is broken",
     _T, "marriage-guide/#your-7th-lord-by-ascendant", "marriage-guide/#your-7th-lord",
     "test_the_answer_links_to_an_anchor_that_exists"),
    ("#2240: the block gains a delay claim",
     _T, "Pisces, Mercury. <a href", "Pisces, Mercury, which delays marriage. <a href",
     "test_the_answer_makes_no_unsourced_claim"),
]
