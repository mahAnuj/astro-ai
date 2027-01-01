"""Rows for tests/test_about_page_truth.py: who runs the site, and the books it holds (2027-01-01)."""

_T = "src/astro_ai/templates/"
MUTATIONS = [
    ("about-truth: the editorial team comes back", _T + "about.html",
     "It is not a separate team.", "It is a small editorial team.",
     "test_about_names_who_runs_the_site_and_claims_no_team"),
    ("about-truth: BPHS is listed as a book we hold", _T + "about.html",
     "<li><strong>Astrology</strong>, Chennareddy Vasudev.",
     "<li><strong>Brihat Parashara Hora Shastra</strong>, Chennareddy Vasudev.",
     "test_every_book_about_lists_is_one_the_site_holds"),
    ("about-truth: the page no longer says it does not hold the old texts", _T + "about.html",
     "We do not hold Brihat Parashara Hora Shastra", "We cite Brihat Parashara Hora Shastra",
     "test_a_book_the_site_does_not_hold_is_named_only_where_about_says_so"),
    ("about-truth: the home page cites classical sources again", _T + "index.html",
     "Rules mainly from Jyotish textbooks", "Cited to classical sources",
     "test_home_and_footer_match_about_in_both_languages"),
    ("about-truth: the Hindi footer cites classical sources again", _T + "base.html",
     "हम अपनी स्रोत पुस्तकों के नाम बताते हैं", "शास्त्रीय स्रोतों का हवाला",
     "test_home_and_footer_match_about_in_both_languages"),
]
