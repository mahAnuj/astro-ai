"""#2207: the Mercury remedies guide's "which god" answer. tests/test_learn_mercury_god_answer_2207.py."""

_T = "src/astro_ai/templates/learn/mercury-remedies.html"

MUTATIONS = [
    ("#2207: the god h2 is renamed",
     _T, "<h2>Which god to worship for Mercury?</h2>", "<h2>Mercury deities</h2>",
     "test_the_god_h2_exists_once_and_precedes_the_why_h2"),
    ("#2207: the block drops Narayana",
     _T, "three: Vishnu, Narayana and Buddha.", "two: Vishnu and Buddha.",
     "test_the_block_names_the_three_deities"),
    ("#2207: the section-4 anchor id is removed",
     _T, '<h2 id="deity-propitiation-for-mercury">', "<h2>",
     "test_the_block_links_to_an_anchor_that_exists"),
    ("#2207: the dasha h3 reverts",
     _T, "<h3>Mercury Mahadasha remedies (17 years) and Mercury Antardasha</h3>",
     "<h3>Currently in Mercury Mahadasha (17 years) or Mercury Antardasha</h3>",
     "test_the_dasha_h3_is_retitled"),
]
