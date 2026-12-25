"""#2212: the Pushya guide's "is Pushya auspicious" answer. tests/test_learn_pushya_auspicious_answer_2212.py."""

_T = "src/astro_ai/templates/learn/pushya-nakshatra.html"

MUTATIONS = [
    ("#2212: the answer h2 is renamed",
     _T, "<h2>Is Pushya nakshatra auspicious?</h2>", "<h2>About Pushya</h2>",
     "test_the_answer_h2_exists_once_and_precedes_the_glance_h2"),
    ("#2212: the block drops Brihaspati",
     _T, "and its deity is Brihaspati.", "and its deity is a guru.",
     "test_the_block_states_the_sourced_claims"),
    ("#2212: the section anchor id is removed",
     _T, '<h2 id="why-pushya-is-called-the-most-auspicious">', "<h2>",
     "test_the_block_links_to_an_anchor_that_exists"),
    ("#2212: the block gains an unsourced wedding claim",
     _T, "Yes. Classical tradition", "Yes, even for a wedding. Classical tradition",
     "test_the_block_makes_no_unsourced_claim"),
]
