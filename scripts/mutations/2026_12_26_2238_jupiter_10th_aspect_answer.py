"""#2238: the Jupiter-in-10th "which houses does he aspect" answer. tests/test_learn_jupiter_10th_aspect_answer_2238.py."""

_T = "src/astro_ai/templates/learn/jupiter-in-10th-house-career.html"

MUTATIONS = [
    ("#2238: the answer h2 is renamed",
     _T, "<h2>Which houses does Jupiter in the 10th house aspect?</h2>", "<h2>About Jupiter in the 10th house</h2>",
     "test_the_answer_h2_exists_once_after_the_tip_and_before_the_first_body_h2"),
    ("#2238: the block names the wrong houses",
     _T, "aspects the 2nd, 4th and 6th houses of the chart. The sources", "aspects the 3rd, 5th and 7th houses of the chart. The sources",
     "test_the_block_names_the_2nd_4th_6th_and_the_5th_7th_9th"),
    ("#2238: the block says he aspects the 7th",
     _T, "he does not aspect the 7th house or the 10th house itself.", "he also aspects the 7th house.",
     "test_the_block_says_the_7th_and_10th_are_not_aspected"),
    ("#2238: the section anchor id is removed",
     _T, '<h2 id="which-houses-does-jupiter-in-the-10th-aspect">', "<h2>",
     "test_the_jupiter_10th_answer_links_to_an_anchor_that_exists"),
    ("#2238: the block gains an unsourced wealth claim",
     _T, ". The sources we hold give Jupiter", ", which brings wealth. The sources we hold give Jupiter",
     "test_the_jupiter_10th_answer_makes_no_unsourced_claim"),
]
