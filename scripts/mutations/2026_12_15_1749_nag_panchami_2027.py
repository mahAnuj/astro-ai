"""#1749 (slice 17): /learn/nag-panchami-2027/ -- one date, one source, a Panchami window in words, the sunrise rule that
gives Friday, one disclosed Saturday sentence and one disclosed Gujarat sentence.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, an
auditor sentence S1-S9 changed or removed or merged, the tithi order swapped, S5 given a clock time or a sunset or a
"most of", S6 given a leading "So" or a reason, S7 removed or given a reason or a connective or duplicated or merged,
S8 removed or moved to a second line or given the sunrise rule, a clock time or an hour or a second August date or a
year added, the name or the month printed once too often, a snake, milk, Jupiter, Krishna, Onam or monsoon clause, the
registry copy pasted onto the page, an outbound link added or removed or dated, the registry copy and SEO and related
slugs, the LLM path, the inbound sentence removed or given a date, the festival registry row's date and slug and 2028
date, the hero) and names the test in tests/test_nag_panchami_2027_claims.py that must go red. Written with the page so
the gate is proven able to fail, not assumed.

The Krishna Janmashtami 2027 entry now follows this one and is the last Article, so the LLM-path row below ends at
that slug and the Janmashtami file owns the `def all_articles` anchor (the same hand-over slice 17 made from the Guru
Purnima 2027 file). The inbound sentence on the Raksha Bandhan 2027 page is pinned
by test_np_raksha_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index, and by the widened test_rb_*
tests, and has rows here. The festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file
(#1764). The 95-article count in tests/test_learn_inbound_links.py is pinned by a test file the harness does not mutate.
The date gate's Gujarat source has its own rows in 2026_12_15_1749_gujarat_date_source.py."""

_T = "src/astro_ai/templates/learn/nag-panchami-2027.html"
_HT = "src/astro_ai/templates/learn/raksha-bandhan-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/nag-panchami-2027/hero.svg"

_ROW = "test_np_registry_row_is_6_august_2027_and_the_ephemeris_places_one_sunrise_inside_the_panchami"
_SENT = "test_np_page_states_each_auditor_sentence_once_and_s1_s7_and_s8_stand_alone"
_REAS = "test_np_the_saturday_and_gujarat_sentences_carry_no_reason_and_no_sunset"
_DIG = "test_np_only_6_and_22_august_and_2027_and_no_clock_time_or_duration_is_printed"
_CNT = "test_np_the_exact_name_and_the_month_and_the_words_are_counted"
_BAN = "test_np_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_LINKS = "test_np_body_links_exactly_the_hub_the_panchang_and_raksha_and_nothing_electional"
_HYG = "test_np_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_HOST = "test_np_raksha_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_np_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned"
_HERO = "test_np_the_hero_is_abstract_fourteen_ticks_and_one_gold_fifth"
_LINE = "test_np_the_gujarat_sentence_sits_on_one_physical_line_for_the_date_gate"

_S1_OPEN = "<p>Nag Panchami 2027 is on <strong>Friday, 6 August 2027 (Drik Panchang, New Delhi)</strong>"
_S6_P = ("<p>The Panchami began after Thursday&rsquo;s sunrise, was running at Friday&rsquo;s, and had ended before "
         "Saturday&rsquo;s; Friday is the only day on which it is running at sunrise.</p>\n\n")
_S7 = ("The Panchami also runs into the early hours of Saturday, before Saturday&rsquo;s sunrise; this page uses the "
       "sunrise rule and no other.")
_S7_P = "<p>" + _S7 + "</p>\n\n"
_S8 = ("Drik Panchang also prints Sunday, 22 August 2027 as the date for Gujarat, where it counts the month from new moon "
       "to new moon and gives the day as the fifth tithi of the waning fortnight of Shravana; this page gives the New "
       "Delhi date.")
_S8_P = "<p>" + _S8 + "</p>\n\n"
_S5_END = "ending in the early hours of Saturday, before sunrise;"
_STORY = "It tells no story of the day."
_CLOSE_END = "given in words, and the page carries 2027 only."
_HOST_P = (" For the Panchami of the same bright fortnight, read <a href=\"/learn/nag-panchami-2027/\">Nag Panchami "
           "2027</a>.")
_REG_DATES = "dates={2026: \"2026-08-17\", 2027: \"2027-08-06\", 2028: \"2028-07-26\"}"
_REG_SLUG = "        slug=\"nag-panchami\",\n        name_en=\"Nag Panchami\","
_REG_SUMMARY = "Nag Panchami 2027 is on Friday, 6 August (Drik Panchang, New Delhi), against a Panchami."

MUTATIONS = [
    ("#1749 nag-panchami: the In-short sentence moves the date to 7 August",
     _T, _S1_OPEN, _S1_OPEN.replace("6 August", "7 August"), _SENT),
    ("#1749 nag-panchami: the In-short sentence changes only the weekday",
     _T, _S1_OPEN, _S1_OPEN.replace("Friday,", "Saturday,"), _SENT),
    ("#1749 nag-panchami: the In-short sentence drops the city from the source",
     _T, _S1_OPEN, _S1_OPEN.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 nag-panchami: the In-short sentence respells the festival",
     _T, _S1_OPEN, _S1_OPEN.replace("Nag Panchami", "Naag Panchami"), _SENT),
    ("#1749 nag-panchami: the festival registry row's date moves to 7 August",
     _FR, _REG_DATES, _REG_DATES.replace("2027-08-06", "2027-08-07"), _ROW),
    ("#1749 nag-panchami: S2 drops the Drik Panchang attribution of the label",
     _T, "<p>Drik Panchang prints the day against Shravana, Shukla Panchami.</p>",
     "<p>The day is against Shravana, Shukla Panchami.</p>", _SENT),
    ("#1749 nag-panchami: S2b, the sunrise-rule sentence, is removed",
     _T, "<p>The sunrise rule explained below gives the same Friday.</p>\n\n", "", _SENT),
    ("#1749 nag-panchami: S3a calls Panchami the fourth tithi",
     _T, "Panchami is the fifth tithi of the waxing", "Panchami is the fourth tithi of the waxing", _SENT),
    ("#1749 nag-panchami: S3b changes the 12 degrees to 15",
     _T, "changes by exactly 12 degrees", "changes by exactly 15 degrees", _SENT),
    ("#1749 nag-panchami: S4 swaps the tithi at Thursday's and Friday's sunrise",
     _T, "at Thursday&rsquo;s sunrise is Chaturthi, at Friday&rsquo;s sunrise it is Panchami",
     "at Thursday&rsquo;s sunrise is Panchami, at Friday&rsquo;s sunrise it is Chaturthi", _SENT),
    ("#1749 nag-panchami: S4 names the Krishna Shashti for Saturday's tithi",
     _T, "at Saturday&rsquo;s sunrise it is Shashti.", "at Saturday&rsquo;s sunrise it is Krishna Shashti.", _BAN),
    ("#1749 nag-panchami: S5 gains a clock time at the Saturday end",
     _T, _S5_END, "ending in the early hours of Saturday (00:23), before sunrise;", _DIG),
    ("#1749 nag-panchami: S5 gains 'after sunset'",
     _T, "it is running through all of Friday&rsquo;s daylight.",
     "it is running through all of Friday&rsquo;s daylight, after sunset.", _REAS),
    ("#1749 nag-panchami: S5 says 'most of Friday's daylight'",
     _T, "running through all of Friday&rsquo;s daylight", "running through most of Friday&rsquo;s daylight", _BAN),
    ("#1749 nag-panchami: S5's 'a few minutes' becomes 'a few hours'",
     _T, "may differ by a few minutes.", "may differ by a few hours.", _DIG),
    ("#1749 nag-panchami: S6, the one-day sentence, is removed",
     _T, _S6_P, "", _SENT),
    ("#1749 nag-panchami: S6 gains a leading 'So'",
     _T, "<p>The Panchami began after Thursday", "<p>So the Panchami began after Thursday", _REAS),
    ("#1749 nag-panchami: S6 is given a reason",
     _T, "before Saturday&rsquo;s; Friday is the only", "before Saturday&rsquo;s, since Friday is the only", _REAS),
    ("#1749 nag-panchami: S7, the Saturday disclosure, is removed",
     _T, _S7_P, "", _SENT),
    ("#1749 nag-panchami: S7 is given a reason",
     _T, "before Saturday&rsquo;s sunrise; this page", "before Saturday&rsquo;s sunrise, because it is Panchami; this page",
     _REAS),
    ("#1749 nag-panchami: S7 gains a leading connective",
     _T, "<p>The Panchami also runs into", "<p>So the Panchami also runs into", _SENT),
    ("#1749 nag-panchami: S7 is merged into the S6 paragraph",
     _T, "running at sunrise.</p>\n\n<p>The Panchami also runs", "running at sunrise. The Panchami also runs", _SENT),
    ("#1749 nag-panchami: S7 is merged into the S8 paragraph",
     _T, "and no other.</p>\n\n<p>Drik Panchang also prints", "and no other. Drik Panchang also prints", _SENT),
    ("#1749 nag-panchami: S7 is printed twice",
     _T, _S7_P, _S7_P + _S7_P, _SENT),
    ("#1749 nag-panchami: S8, the Gujarat disclosure, is removed",
     _T, _S8_P, "", _SENT),
    ("#1749 nag-panchami: S8 moves the Gujarat date to 23 August",
     _T, "Sunday, 22 August 2027", "Sunday, 23 August 2027", _SENT),
    ("#1749 nag-panchami: S8 is split across two physical lines, so the gate's line tier no longer sees 'for Gujarat'",
     _T, "as the date for Gujarat, where", "as the date\nfor Gujarat, where", _LINE),
    ("#1749 nag-panchami: S8 says Gujarat also follows the sunrise rule",
     _T, "this page gives the New Delhi date.", "this page gives the New Delhi date, and Gujarat follows the sunrise rule.",
     _REAS),
    ("#1749 nag-panchami: S8 names the Krishna Panchami",
     _T, "of the waning fortnight of Shravana;", "of the waning fortnight of Shravana, the Krishna Panchami;", _BAN),
    ("#1749 nag-panchami: S9b says the month is the same under every school",
     _T, "so Shravana Shukla Panchami is the same day under either;",
     "so Shravana Shukla Panchami is the same day under every school;", _SENT),
    ("#1749 nag-panchami: S9a drops the amanta month",
     _T, "follows the amanta month, which opens", "follows the lunar month, which opens", _SENT),
    ("#1749 nag-panchami: the closing callout gains a second city",
     _T, "The date is Drik Panchang&rsquo;s for New Delhi.", "The date is Drik Panchang&rsquo;s for New Delhi and Mumbai.",
     _SENT),
    ("#1749 nag-panchami: the closing callout gains a snake clause",
     _T, _STORY, "It tells no story of the day of the snake.", _BAN),
    ("#1749 nag-panchami: the closing callout gains a milk clause",
     _T, "or what keeping it achieves.", "or what keeping it achieves, nor the milk.", _BAN),
    ("#1749 nag-panchami: the closing callout gains a Jupiter clause",
     _T, _STORY, "It tells no story of the day. Jupiter is the lord of the fifth tithi.", _BAN),
    ("#1749 nag-panchami: the closing callout gains the Krishna and Kaliya story",
     _T, _STORY, "It tells no story of the day. Krishna danced on Kaliya.", _BAN),
    ("#1749 nag-panchami: the closing callout gains an Onam clause",
     _T, _STORY, "It tells no story of the day. Onam falls close to it.", _BAN),
    ("#1749 nag-panchami: the closing callout gains the monsoon rationale",
     _T, _STORY, "It tells no story of the day. The monsoon drives snakes from burrows.", _BAN),
    ("#1749 nag-panchami: the registry copy sentence 'Offer milk, water, haldi, durva and lotus' is pasted onto the page",
     _T, _STORY, "It tells no story of the day. Offer milk, water, haldi, durva and lotus at an anthill.", _BAN),
    ("#1749 nag-panchami: a second August date (17 August, the Purnima) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 17 August is the Purnima.", _DIG),
    ("#1749 nag-panchami: a second August date (20 August) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 20 August is the Purnima.", _DIG),
    ("#1749 nag-panchami: a second year is added",
     _T, "and the page carries 2027 only.", "and the page carries 2027 and 2028.", _DIG),
    ("#1749 nag-panchami: the tip regains 'and sunset'",
     _T, "to see sunrise for your city", "to see sunrise and sunset for your city", _REAS),
    ("#1749 nag-panchami: the festival's name is printed a second time",
     _T, "Sunrise in YOUR city</div>", "Sunrise in YOUR city for Nag Panchami</div>", _CNT),
    ("#1749 nag-panchami: the month is named a fifth time",
     _T, "<p>A tithi starts and ends at a clock time", "<p>A Shravana tithi starts and ends at a clock time", _CNT),
    ("#1749 nag-panchami: Gujarat is named a second time",
     _T, "<p>The sunrise rule explained below gives the same Friday.</p>",
     "<p>The sunrise rule explained below gives the same Friday, not Gujarat's.</p>", _CNT),
    ("#1749 nag-panchami: the closing callout links another article",
     _T, "see the <a href=\"/festivals\">festivals page</a>.",
     "see the <a href=\"/learn/vivah-muhurat-2027/\">wedding page</a>.", _LINKS),
    ("#1749 nag-panchami: the Panchang link is removed",
     _T, "<a href=\"/panchang\">Open the Panchang</a>", "Open the Panchang", _LINKS),
    ("#1749 nag-panchami: the Raksha Bandhan link points at another festival page",
     _T, "<a href=\"/learn/raksha-bandhan-2027/\">", "<a href=\"/learn/guru-purnima-2027/\">", _LINKS),
    ("#1749 nag-panchami: the Raksha Bandhan sentence is given a date",
     _T, "For the Purnima that closes the same bright fortnight, read",
     "For the Purnima that closes the same bright fortnight, on 17 August, read", _LINKS),
    ("#1749 nag-panchami: the registry SEO title moves the date",
     _R, "seo_title=\"Nag Panchami 2027: Date, 6 August\"", "seo_title=\"Nag Panchami 2027: Date, 7 August\"", _HYG),
    ("#1749 nag-panchami: the registry SEO description names Shravana",
     _R, _REG_SUMMARY, _REG_SUMMARY.replace("against a Panchami.", "against Shravana Panchami."), _CNT),
    ("#1749 nag-panchami: the registry FAQ states the wrong tithi at Thursday's sunrise",
     _R, "the tithi at Thursday's sunrise is Chaturthi", "the tithi at Thursday's sunrise is Panchami", _HYG),
    ("#1749 nag-panchami: the registry FAQ gains a clock time",
     _R, "ending in the early hours of Saturday, before sunrise;",
     "ending in the early hours of Saturday, at 00:23, before sunrise;", _DIG),
    ("#1749 nag-panchami: the registry FAQ names Gujarat",
     _R, "The date is Drik Panchang's for New Delhi. The Panchami start",
     "The date is Drik Panchang's for New Delhi, not Gujarat. The Panchami start", _HYG),
    ("#1749 nag-panchami: the related slugs drop the Raksha Bandhan page",
     _R, "related=(\"raksha-bandhan-2027\", \"guru-purnima-2027\", \"vivah-muhurat-2027\")",
     "related=(\"guru-purnima-2027\", \"vivah-muhurat-2027\")", _HYG),
    ("#1749 nag-panchami: the registry entry is dropped from the registry (the article count falls to 94)",
     _R, "        slug=\"nag-panchami-2027\",", "        slug=\"nag-panchami-2027-draft\",", _HOST),
    ("#1749 nag-panchami: the inbound sentence is removed from the Raksha Bandhan page",
     _HT, _HOST_P, "", _HOST),
    ("#1749 nag-panchami: the inbound sentence is given a digit date",
     _HT, "For the Panchami of the same bright fortnight, read <a href=\"/learn/nag-panchami-2027/\">",
     "For the Panchami of the same bright fortnight, on 6 August, read <a href=\"/learn/nag-panchami-2027/\">", _HOST),
    ("#1749 nag-panchami: the festival registry row's slug no longer matches the article",
     _FR, _REG_SLUG, _REG_SLUG.replace("\"nag-panchami\"", "\"nag-panchami-festival\""), _CARD),
    ("#1749 nag-panchami: the festival registry row's 2028 date moves (the year-blind shadow is pinned)",
     _FR, _REG_DATES, _REG_DATES.replace("2028-07-26", "2028-07-27"), _CARD),
    ("#1749 nag-panchami: the hero gains a moon",
     _H, "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n",
     "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n"
     "  <circle cx=\"160\" cy=\"160\" r=\"20\" id=\"moon\"/>\n", _HERO),
    ("#1749 nag-panchami: the hero loses a tick",
     _H, "    <path d=\"M202.3 65.0L207.2 54.0\"/>\n", "", _HERO),
    ("#1749 nag-panchami: the hero's fifth tick is no longer gold",
     _H, "fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"4\"", "fill=\"none\" stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#1749 nag-panchami: the registry entry opens the LLM path with a summary",
     _R,
     "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"krishna-janmashtami-2027\"",
     "        llm_summary=\"Keypoints:\\n• Nag Panchami 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"krishna-janmashtami-2027\"",
     _HYG),
]
