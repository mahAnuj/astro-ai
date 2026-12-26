"""#2267: the Sade Sati "which signs right now" answer. tests/test_learn_sade_sati_dates.py."""

_T = "src/astro_ai/templates/learn/sade-sati.html"

MUTATIONS = [
    ("#2267: the answer h2 is renamed",
     _T, "<h2>Which signs have Sade Sati right now?</h2>", "<h2>About Sade Sati today</h2>",
     "test_the_now_h2_appears_once_after_the_tip_and_before_what_is_sade_sati"),
    ("#2267: the block names Taurus instead of Aquarius",
     _T, "and Aquarius (Saturn in the 2nd from the Moon", "and Taurus (Saturn in the 2nd from the Moon",
     "test_the_now_block_names_exactly_the_signs_the_oracle_says_are_in_sade_sati"),
    ("#2267: the block's as-of date moves",
     _T, "<p>As of 24 December 2026, Saturn is in Pisces", "<p>As of 24 December 2025, Saturn is in Pisces",
     "test_the_now_block_carries_the_oracle_dates_and_the_method"),
    ("#2267: the dates h2 loses its anchor id",
     _T, '<h2 id="sade-sati-dates-by-moon-sign">', "<h2>",
     "test_the_now_block_links_to_the_dates_table_and_the_checker"),
    ("#2267: the block names an unsourced phase",
     _T, "so Sade Sati is active for three Moon signs", "so Sade Sati is in its Rising phase for three Moon signs",
     "test_the_now_block_names_no_unsourced_phase"),
    ("#2267: the block drops the checker link",
     _T, '<a href="/sade-sati-check">check your own Moon sign</a>', "check your own Moon sign",
     "test_the_now_block_links_to_the_dates_table_and_the_checker"),
]
