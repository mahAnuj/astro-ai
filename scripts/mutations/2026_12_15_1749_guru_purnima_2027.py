"""#1749 (slice 16): /learn/guru-purnima-2027/ -- one date, one source, a Purnima window in words, the sunrise rule that
gives Sunday, and one disclosed Saturday sentence.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, an
auditor sentence S1-S9 changed or removed or merged, the tithi order swapped, S5's "after sunset" moved onto the
Saturday start, S7 removed or given a reason or "after sunset" or duplicated or merged into S6, a clock time or a
duration or a second July date or a year added, the name or the month printed once too often, a Vyasa clause, a fast, a
Jupiter or Chaturmas clause, the registry copy pasted onto the page, an outbound link added or removed, the registry
copy and SEO and related slugs, the LLM path, the inbound sentence removed or given a date, the festival registry row's
date and slug and 2028 date, the hero) and names the test in tests/test_guru_purnima_2027_claims.py that must go red.
Written with the page so the gate is proven able to fail, not assumed.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Nag Panchami
2027 entry now follows it and owns that anchor, so this row ends at that slug instead (the Dattatreya Jayanti file's
row ends at this slug). The inbound sentence on the Devshayani Ekadashi 2027 page is
pinned by test_gp_devshayani_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index, and by the widened
test_de_* tests, and has rows here. The festival_registry.py rows only mutate the sandbox copy; the slice does not edit
that file (#1764). The 94-article count in tests/test_learn_inbound_links.py is pinned by a test file the harness does
not mutate."""

_T = "src/astro_ai/templates/learn/guru-purnima-2027.html"
_HT = "src/astro_ai/templates/learn/devshayani-ekadashi-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/guru-purnima-2027/hero.svg"

_ROW = "test_gp_registry_row_is_18_july_2027_and_the_ephemeris_places_one_sunrise_inside_the_purnima"
_SENT = "test_gp_page_states_each_auditor_sentence_once_and_s1_and_s7_stand_alone"
_SAT = "test_gp_the_saturday_disclosure_is_one_sentence_with_no_reason_and_no_sunset"
_DIG = "test_gp_only_18_july_and_2027_and_no_clock_time_or_duration_is_printed"
_CNT = "test_gp_the_exact_name_and_the_month_are_counted"
_BAN = "test_gp_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_LINKS = "test_gp_body_links_exactly_the_hub_the_panchang_and_devshayani_and_nothing_electional"
_HYG = "test_gp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_HOST = "test_gp_devshayani_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_gp_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned"
_HERO = "test_gp_the_hero_is_abstract_fourteen_ticks_and_one_gold"

_S1_OPEN = "<p>Guru Purnima 2027 is on <strong>Sunday, 18 July 2027 (Drik Panchang, New Delhi)</strong>"
_S6_P = ("<p>So the Purnima began after Saturday&rsquo;s sunrise, was running at Sunday&rsquo;s, and had ended before "
         "Monday&rsquo;s; Sunday is the only day on which it is running at sunrise.</p>\n\n")
_S7 = "The Purnima also begins on Saturday, in the evening; this page uses the sunrise rule and no other."
_S7_P = "<p>" + _S7 + "</p>\n\n"
_S5_END = "beginning in the evening on Saturday and ending in the evening on Sunday, after sunset."
_S9_STORY = "It tells no story of the day."
_CLOSE_END = "given in words, and the page carries 2027 only."
_HOST_P = (" For the Purnima of the same bright fortnight, read <a href=\"/learn/guru-purnima-2027/\">Guru Purnima 2027</a>.")
_REG_DATES = "dates={2026: \"2026-07-29\", 2027: \"2027-07-18\", 2028: \"2028-07-06\"}"
_REG_SLUG = "        slug=\"guru-purnima\",\n        name_en=\"Guru Purnima\","
_REG_SUMMARY = "Guru Purnima 2027 is on Sunday, 18 July (Drik Panchang, New Delhi), against a Purnima."

MUTATIONS = [
    ("#1749 guru-purnima: the In-short sentence moves the date to 17 July",
     _T, _S1_OPEN, _S1_OPEN.replace("18 July", "17 July"), _SENT),
    ("#1749 guru-purnima: the In-short sentence changes only the weekday",
     _T, _S1_OPEN, _S1_OPEN.replace("Sunday,", "Monday,"), _SENT),
    ("#1749 guru-purnima: the In-short sentence drops the city from the source",
     _T, _S1_OPEN, _S1_OPEN.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 guru-purnima: the In-short sentence respells the festival",
     _T, _S1_OPEN, _S1_OPEN.replace("Guru Purnima", "Guru Poornima"), _SENT),
    ("#1749 guru-purnima: the festival registry row's date moves to 19 July",
     _FR, _REG_DATES, _REG_DATES.replace("2027-07-18", "2027-07-19"), _ROW),
    ("#1749 guru-purnima: S2 drops the Drik Panchang attribution of the label",
     _T, "<p>Drik Panchang prints the day against Ashadha, Shukla Purnima.</p>",
     "<p>The day is against Ashadha, Shukla Purnima.</p>", _SENT),
    ("#1749 guru-purnima: S2b, the sunrise-rule sentence, is removed",
     _T, "<p>The sunrise rule explained below gives the same Sunday.</p>\n\n", "", _SENT),
    ("#1749 guru-purnima: S3 changes the 12 degrees to 15",
     _T, "changes by exactly 12 degrees", "changes by exactly 15 degrees", _SENT),
    ("#1749 guru-purnima: S4 swaps the tithi at Saturday's and Sunday's sunrise",
     _T, "at Saturday&rsquo;s sunrise is Chaturdashi, at Sunday&rsquo;s sunrise it is Purnima",
     "at Saturday&rsquo;s sunrise is Purnima, at Sunday&rsquo;s sunrise it is Chaturdashi", _SENT),
    ("#1749 guru-purnima: S4 names Pratipada for Monday's tithi",
     _T, "it is the first tithi of the waning fortnight.", "it is Pratipada of the waning fortnight.", _BAN),
    ("#1749 guru-purnima: S5 starts the Purnima at night on Saturday",
     _T, "beginning in the evening on Saturday", "beginning at night on Saturday", _SENT),
    ("#1749 guru-purnima: S5 gains a clock time",
     _T, _S5_END, "beginning in the evening on Saturday and ending in the evening on Sunday, after sunset (21:14).",
     _DIG),
    ("#1749 guru-purnima: S5 moves 'after sunset' onto the Saturday start",
     _T, _S5_END, "beginning in the evening on Saturday, after sunset, and ending in the evening on Sunday.", _SAT),
    ("#1749 guru-purnima: S6, the one-day sentence, is removed",
     _T, _S6_P, "", _SENT),
    ("#1749 guru-purnima: S6 gains 'most of Saturday'",
     _T, "had ended before Monday&rsquo;s; Sunday", "had ended before Monday&rsquo;s, covering most of Saturday; Sunday",
     _BAN),
    ("#1749 guru-purnima: S7, the Saturday disclosure, is removed",
     _T, _S7_P, "", _SENT),
    ("#1749 guru-purnima: S7 is given a reason",
     _T, "begins on Saturday, in the evening;", "begins on Saturday, in the evening, because it is a Purnima;", _SAT),
    ("#1749 guru-purnima: S7 says the Purnima begins after sunset",
     _T, "begins on Saturday, in the evening;", "begins on Saturday, after sunset;", _SAT),
    ("#1749 guru-purnima: S7 is merged into the S6 paragraph",
     _T, "running at sunrise.</p>\n\n<p>The Purnima also begins", "running at sunrise. The Purnima also begins", _SENT),
    ("#1749 guru-purnima: S7 is printed twice",
     _T, _S7_P, _S7_P + _S7_P, _SENT),
    ("#1749 guru-purnima: S8 says the month is the same under every school",
     _T, "so Ashadha Purnima is the same day under either;", "so Ashadha Purnima is the same day under every school;",
     _SENT),
    ("#1749 guru-purnima: S9 gains a second city",
     _T, "The date is Drik Panchang&rsquo;s for New Delhi.", "The date is Drik Panchang&rsquo;s for New Delhi and Mumbai.",
     _SENT),
    ("#1749 guru-purnima: S9 gains a Vyasa clause",
     _T, _S9_STORY, "It tells no story of the day of Vyasa.", _BAN),
    ("#1749 guru-purnima: S9 gains a fast",
     _T, "or what keeping it achieves.", "or what keeping it achieves, nor the fast.", _BAN),
    ("#1749 guru-purnima: S9 gains a Jupiter clause",
     _T, _S9_STORY, "It tells no story of the day. Jupiter is the planet of gurus.", _BAN),
    ("#1749 guru-purnima: S9 gains a Chaturmas clause",
     _T, _S9_STORY, "It tells no story of the day. The day opens Chaturmas.", _BAN),
    ("#1749 guru-purnima: the registry copy sentence 'Pay reverence to your gurus' is pasted onto the page",
     _T, _S9_STORY, "It tells no story of the day. Pay reverence to your gurus.", _BAN),
    ("#1749 guru-purnima: a second July date (14 July) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 14 July is the earlier date.", _DIG),
    ("#1749 guru-purnima: a second July date (19 July) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 19 July is the next day.", _DIG),
    ("#1749 guru-purnima: a second year is added",
     _T, "and the page carries 2027 only.", "and the page carries 2027 and 2028.", _DIG),
    ("#1749 guru-purnima: the tip regains 'and sunset'",
     _T, "to see sunrise for your city", "to see sunrise and sunset for your city", _SAT),
    ("#1749 guru-purnima: the festival's name is printed a second time",
     _T, "Sunrise in YOUR city</div>", "Sunrise in YOUR city for Guru Purnima</div>", _CNT),
    ("#1749 guru-purnima: the month is named a fourth time",
     _T, "<p>A tithi starts and ends at a clock time", "<p>An Ashadha tithi starts and ends at a clock time", _CNT),
    ("#1749 guru-purnima: the closing callout links another article",
     _T, "see the <a href=\"/festivals\">festivals page</a>.",
     "see the <a href=\"/learn/vivah-muhurat-2027/\">wedding page</a>.", _LINKS),
    ("#1749 guru-purnima: the Panchang link is removed",
     _T, "<a href=\"/panchang\">Open the Panchang</a>", "Open the Panchang", _LINKS),
    ("#1749 guru-purnima: the Devshayani sentence is given a date",
     _T, "For an earlier festival of the same bright fortnight, read",
     "For an earlier festival of the same bright fortnight, on 14 July, read", _LINKS),
    ("#1749 guru-purnima: the registry SEO title moves the date",
     _R, "seo_title=\"Guru Purnima 2027: Date, 18 July\"", "seo_title=\"Guru Purnima 2027: Date, 17 July\"", _HYG),
    ("#1749 guru-purnima: the registry SEO description names Ashadha",
     _R, _REG_SUMMARY, _REG_SUMMARY.replace("against a Purnima.", "against Ashadha Purnima."), _HYG),
    ("#1749 guru-purnima: the registry FAQ states the wrong tithi at Saturday's sunrise",
     _R, "the tithi at Saturday's sunrise is Chaturdashi", "the tithi at Saturday's sunrise is Purnima", _HYG),
    ("#1749 guru-purnima: the registry FAQ gains a clock time",
     _R, _S5_END,
     "beginning in the evening on Saturday and ending in the evening on Sunday, after sunset, at 21:14.", _DIG),
    ("#1749 guru-purnima: the related slugs drop the Devshayani page",
     _R, "related=(\"devshayani-ekadashi-2027\", \"raksha-bandhan-2027\", \"vivah-muhurat-2027\")",
     "related=(\"raksha-bandhan-2027\", \"vivah-muhurat-2027\")", _HYG),
    ("#1749 guru-purnima: the registry entry is dropped from the registry (the article count falls to 93)",
     _R, "        slug=\"guru-purnima-2027\",", "        slug=\"guru-purnima-2027-draft\",", _HOST),
    ("#1749 guru-purnima: the inbound sentence is removed from the Devshayani Ekadashi page",
     _HT, _HOST_P, "", _HOST),
    ("#1749 guru-purnima: the inbound sentence is given a digit date",
     _HT, "For the Purnima of the same bright fortnight, read <a href=\"/learn/guru-purnima-2027/\">",
     "For the Purnima of the same bright fortnight, on 18 July, read <a href=\"/learn/guru-purnima-2027/\">", _HOST),
    ("#1749 guru-purnima: the festival registry row's slug no longer matches the article",
     _FR, _REG_SLUG, _REG_SLUG.replace("\"guru-purnima\"", "\"guru-purnima-festival\""), _CARD),
    ("#1749 guru-purnima: the festival registry row's 2028 date moves (the year-blind shadow is pinned)",
     _FR, _REG_DATES, _REG_DATES.replace("2028-07-06", "2028-07-07"), _CARD),
    ("#1749 guru-purnima: the hero gains a moon",
     _H, "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n",
     "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n"
     "  <circle cx=\"160\" cy=\"160\" r=\"20\" id=\"moon\"/>\n", _HERO),
    ("#1749 guru-purnima: the hero loses a tick",
     _H, "    <path d=\"M82.7 90.4L73.8 82.4\"/>\n", "", _HERO),
    ("#1749 guru-purnima: the hero's fifteenth tick is no longer gold",
     _H, "<path d=\"M117.7 65.0L106.3 39.4\" fill=\"none\" stroke=\"#C8A44D\"",
     "<path d=\"M117.7 65.0L106.3 39.4\" fill=\"none\" stroke=\"#9E2B25\"", _HERO),
    ("#1749 guru-purnima: the registry entry opens the LLM path with a summary",
     _R,
     "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"nag-panchami-2027\"",
     "        llm_summary=\"Keypoints:\\n• Guru Purnima 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"nag-panchami-2027\"",
     _HYG),
]
