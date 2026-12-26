"""#2243: the 10th-lord-in-6th "which planet is the 10th lord" answer. tests/test_learn_10th_lord_in_6th_answer_2243.py."""

_T = "src/astro_ai/templates/learn/10th-lord-in-6th-house-career.html"

MUTATIONS = [
    ("#2243: the answer h2 is renamed",
     _T, "<h2>Which planet is the 10th lord in the 6th house?</h2>", "<h2>About the 10th lord</h2>",
     "test_the_answer_h2_exists_once_between_the_tip_and_the_meaning_h2"),
    ("#2243: Taurus rising gets the Moon as 10th lord",
     _T, "Taurus, Saturn (Libra)", "Taurus, Moon (Libra)",
     "test_the_twelve_pairs_match_the_chart_oracle"),
    ("#2243: Libra rising gets Saturn as 10th lord",
     _T, "Libra, the Moon (Pisces)", "Libra, Saturn (Pisces)",
     "test_pairs_typed_independently"),
    ("#2243: Pisces rising gets Virgo as its 6th-house sign",
     _T, "Pisces, Jupiter (Leo)", "Pisces, Jupiter (Virgo)",
     "test_the_twelve_pairs_match_the_chart_oracle"),
    ("#2243: the by-ascendant list disagrees with the block on Taurus",
     _T, "Saturn (10th lord of Aquarius) in the 6th sign Libra", "Saturn (10th lord of Aquarius) in the 6th sign Scorpio",
     "test_the_block_agrees_with_the_by_ascendant_list"),
    ("#2243: the rule counts ten from the rising sign",
     _T, "the sign nine on from your rising sign", "the sign ten on from your rising sign",
     "test_the_block_states_the_rule"),
    ("#2243: the by-ascendant anchor id is removed",
     _T, '<h2 id="10th-lord-in-6th-by-ascendant">', "<h2>",
     "test_the_answer_links_to_an_anchor_that_exists"),
    ("#2243: the block gains a delay claim",
     _T, "Pisces, Jupiter (Leo). <a href", "Pisces, Jupiter (Leo), which delays a career. <a href",
     "test_the_answer_makes_no_unsourced_claim"),
]
