"""#1749 (slice 15): /learn/dattatreya-jayanti-2026/ -- one date, one source, a Purnima window in words, and the
statement that no New Delhi sunrise falls inside it.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, an
auditor sentence S1-S6 changed or removed or given a leading connective or merged into another paragraph, the sunrise
rule made to pick Wednesday, a clock time or a duration or a second December date or a year added, the month named a
third time or Agrahayana put in S6, the name printed twice, a story, a guru claim, a rite word or sunset added, an
outbound link added or removed, the registry copy and SEO and related slugs, the LLM path opened, the inbound
sentence removed or given a date, the festival registry row's date, slug and 2027 date, the hero) and names the test
in tests/test_dattatreya_jayanti_2026_claims.py that must go red. Written with the page so the gate is proven able to
fail, not assumed.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Guru Purnima
2027 entry now follows it and owns that anchor, so this row ends at that slug instead (the Gita Jayanti file's row ends
at this slug). The inbound sentence on the Diwali Muhurat 2026 page is pinned by
test_dj_diwali_muhurat_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index and has rows here. The
festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file. The 93-article count in
tests/test_learn_inbound_links.py is pinned by a test file the harness does not mutate."""

_T = "src/astro_ai/templates/learn/dattatreya-jayanti-2026.html"
_HT = "src/astro_ai/templates/learn/diwali-muhurat-2026.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/dattatreya-jayanti-2026/hero.svg"

_ROW = "test_dj_registry_row_is_23_december_2026_and_the_ephemeris_places_the_purnima_between_two_sunrises"
_SENT = "test_dj_page_states_each_auditor_sentence_once_and_s4_alone_in_its_own_paragraph"
_RULE = "test_dj_the_sunrise_rule_never_names_wednesday_or_thursday_for_delhi"
_DIG = "test_dj_only_23_december_and_only_2026_and_no_clock_time_or_duration_is_printed"
_CNT = "test_dj_the_exact_name_and_the_month_are_counted"
_BAN = "test_dj_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_LINKS = "test_dj_body_links_exactly_the_hub_and_the_panchang_and_nothing_electional"
_HYG = "test_dj_registry_entry_hygiene_and_the_registry_copy_is_not_reused"
_HOST = "test_dj_diwali_muhurat_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_dj_the_festivals_card_links_here_even_after_the_date_and_the_hero_is_fifteen_dots"

_S1 = "<p>Drik Panchang (New Delhi) prints Dattatreya Jayanti on Wednesday, 23 December 2026, against Margashirsha Purnima.</p>"
_S4_P = ("<p>No sunrise in New Delhi falls inside this Purnima, because it begins after Wednesday&rsquo;s sunrise and "
         "ends before Thursday&rsquo;s, so this site&rsquo;s sunrise rule does not place the day, and 23 December is "
         "Drik Panchang&rsquo;s date, not one this site derives.</p>\n\n")
_S5_P = ("<p>A tithi begins and ends at the same instant everywhere, but the sunrise that picks its day is local, so "
         "where the sun rises early enough on Thursday to fall inside this Purnima, the sunrise rule itself gives "
         "Thursday; this page is for New Delhi.</p>\n\n")
_S4B_END = "Pratipada of the waning fortnight.</p>"
_CLOSE_END = "given in words. The page carries 2026 only."
_HOST_P = ("  <p>For the Purnima of Margashirsha, read <a href=\"/learn/dattatreya-jayanti-2026/\">Dattatreya Jayanti "
           "2026</a>.</p>\n")
_REG_DATES = "dates={2026: \"2026-12-23\", 2027: \"2027-12-13\", 2028: \"2028-12-01\"}"
_REG_SLUG = "        slug=\"dattatreya-jayanti\",\n        name_en=\"Dattatreya Jayanti (Margashirsha Purnima)\","

MUTATIONS = [
    ("#1749 dattatreya-jayanti: the In-short sentence moves the date to 22 December",
     _T, _S1, _S1.replace("23 December", "22 December"), _SENT),
    ("#1749 dattatreya-jayanti: the In-short sentence changes only the weekday",
     _T, _S1, _S1.replace("on Wednesday,", "on Thursday,"), _SENT),
    ("#1749 dattatreya-jayanti: the In-short sentence drops the city from the source",
     _T, _S1, _S1.replace("Drik Panchang (New Delhi)", "Drik Panchang"), _SENT),
    ("#1749 dattatreya-jayanti: the In-short sentence renames the festival",
     _T, _S1, _S1.replace("Dattatreya Jayanti", "Datta Jayanti"), _SENT),
    ("#1749 dattatreya-jayanti: the festival registry row's date moves to 24 December",
     _FR, _REG_DATES, _REG_DATES.replace("2026-12-23", "2026-12-24"), _ROW),
    ("#1749 dattatreya-jayanti: S3 says the Purnima ends after Thursday's sunrise",
     _T, "early on Thursday morning, before sunrise.", "early on Thursday morning, after sunrise.", _SENT),
    ("#1749 dattatreya-jayanti: S3 moves the start to early on Wednesday morning",
     _T, "begins late on Wednesday morning", "begins early on Wednesday morning", _SENT),
    ("#1749 dattatreya-jayanti: S3 drops the 'computed on this site' disclosure",
     _T, "This window is computed on this site, not taken from Drik Panchang, and",
     "This window is taken from Drik Panchang, and", _SENT),
    ("#1749 dattatreya-jayanti: S4, the mandatory sentence, is removed",
     _T, _S4_P, "", _SENT),
    ("#1749 dattatreya-jayanti: S4 is given a leading connective",
     _T, "<p>No sunrise in New Delhi falls", "<p>So no sunrise in New Delhi falls", _SENT),
    ("#1749 dattatreya-jayanti: S4 is merged into the S3 paragraph",
     _T, "a few minutes.</p>\n\n<p>No sunrise in New Delhi", "a few minutes. No sunrise in New Delhi", _SENT),
    ("#1749 dattatreya-jayanti: a sentence says the sunrise rule picks Wednesday",
     _T, _S4B_END, "Pratipada of the waning fortnight. By the sunrise rule the day is Wednesday.</p>", _RULE),
    ("#1749 dattatreya-jayanti: S5, the mandatory place sentence, is removed",
     _T, _S5_P, "", _SENT),
    ("#1749 dattatreya-jayanti: S5 names a second city",
     _T, "this page is for New Delhi.</p>", "this page is for New Delhi and Dibrugarh.</p>", _SENT),
    ("#1749 dattatreya-jayanti: S6 puts Agrahayana in the month sentence",
     _T, "so Margashirsha Purnima is the same tithi", "so Agrahayana Purnima is the same tithi", _SENT),
    ("#1749 dattatreya-jayanti: a clock window is added to the closing callout",
     _T, _CLOSE_END, "given in words (10:47 to 06:58). The page carries 2026 only.", _DIG),
    ("#1749 dattatreya-jayanti: a duration is added to the closing callout",
     _T, _CLOSE_END, "given in words, about 20 hours. The page carries 2026 only.", _DIG),
    ("#1749 dattatreya-jayanti: a second December date is added",
     _T, _CLOSE_END, "given in words. The page carries 2026 only, and 24 December is the next day.", _DIG),
    ("#1749 dattatreya-jayanti: a second year is added",
     _T, "The page carries 2026 only.", "The page carries 2026 and 2027.", _DIG),
    ("#1749 dattatreya-jayanti: the month is named a third time",
     _T, "<p>A tithi starts and ends at a clock time", "<p>A Margashirsha tithi starts and ends at a clock time", _CNT),
    ("#1749 dattatreya-jayanti: the festival's name is printed a second time",
     _T, "Sunrise in YOUR city</div>", "Sunrise in YOUR city for Dattatreya Jayanti</div>", _CNT),
    ("#1749 dattatreya-jayanti: a story of the deity is added",
     _T, "and it tells no story of it.", "and it tells the story of the avatar of Vishnu.", _BAN),
    ("#1749 dattatreya-jayanti: a rite word is added",
     _T, "a way of keeping the day", "a way of keeping the fast", _BAN),
    ("#1749 dattatreya-jayanti: the tip names sunset",
     _T, "to see sunrise for your city", "to see sunrise and sunset for your city", _BAN),
    ("#1749 dattatreya-jayanti: a guru and Jupiter claim is added",
     _T, _S4B_END, "Pratipada of the waning fortnight. Jupiter is the guru of the gods.</p>", _BAN),
    ("#1749 dattatreya-jayanti: the closing callout links another article",
     _T, "see the <a href=\"/festivals\">festivals page</a>.",
     "see the <a href=\"/learn/vivah-muhurat-2027/\">wedding page</a>.", _LINKS),
    ("#1749 dattatreya-jayanti: the Panchang link is removed",
     _T, "<a href=\"/panchang\">Open the Panchang</a>", "Open the Panchang", _LINKS),
    ("#1749 dattatreya-jayanti: the registry SEO title moves the date",
     _R, "seo_title=\"Dattatreya Jayanti 2026: Date, 23 December\"", "seo_title=\"Dattatreya Jayanti 2026: Date, 22 December\"",
     _HYG),
    ("#1749 dattatreya-jayanti: the registry SEO description names Margashirsha",
     _R, "23 December (Drik Panchang, New Delhi), against a Purnima. How the date is reckoned",
     "23 December (Drik Panchang, New Delhi), against Margashirsha Purnima. How the date is reckoned", _HYG),
    ("#1749 dattatreya-jayanti: the related slugs drop the Gita Jayanti page",
     _R, "related=(\"gita-jayanti-2026\", \"diwali-muhurat-2026\", \"vivah-muhurat-2027\")",
     "related=(\"diwali-muhurat-2026\", \"vivah-muhurat-2027\")", _HYG),
    ("#1749 dattatreya-jayanti: the registry entry is dropped from the registry (the article count falls to 92)",
     _R, "        slug=\"dattatreya-jayanti-2026\",", "        slug=\"dattatreya-jayanti-2026-draft\",", _HOST),
    ("#1749 dattatreya-jayanti: the inbound sentence is removed from the Diwali Muhurat page",
     _HT, _HOST_P, "", _HOST),
    ("#1749 dattatreya-jayanti: the inbound sentence is given a digit date",
     _HT, "<p>For the Purnima of Margashirsha, read", "<p>For the Purnima of Margashirsha on 23 December, read", _HOST),
    ("#1749 dattatreya-jayanti: the festival registry row's slug no longer matches the article",
     _FR, _REG_SLUG, _REG_SLUG.replace("\"dattatreya-jayanti\"", "\"dattatreya-jayanti-purnima\""), _CARD),
    ("#1749 dattatreya-jayanti: the festival registry row's 2027 date moves (the year-blind shadow is pinned)",
     _FR, _REG_DATES, _REG_DATES.replace("2027-12-13", "2027-12-14"), _CARD),
    ("#1749 dattatreya-jayanti: the hero gains a trident",
     _H, "  <circle cx=\"114.4\" cy=\"57.7\" r=\"4.5\" fill=\"#C8A44D\"/>",
     "  <path d=\"M130 160h60\" id=\"trident\"/>\n  <circle cx=\"114.4\" cy=\"57.7\" r=\"4.5\" fill=\"#C8A44D\"/>", _CARD),
    ("#1749 dattatreya-jayanti: the hero loses a dot",
     _H, "    <circle cx=\"205.6\" cy=\"57.7\" r=\"2.2\"/>\n", "", _CARD),
    ("#1749 dattatreya-jayanti: the hero's fifteenth dot is no larger than the rest",
     _H, "<circle cx=\"114.4\" cy=\"57.7\" r=\"4.5\" fill=\"#C8A44D\"/>",
     "<circle cx=\"114.4\" cy=\"57.7\" r=\"2.2\" fill=\"#C8A44D\"/>", _CARD),
    ("#1749 dattatreya-jayanti: the registry entry opens the LLM path with a summary",
     _R,
     "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"guru-purnima-2027\"",
     "        llm_summary=\"Keypoints:\\n• Dattatreya Jayanti 2026\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"guru-purnima-2027\"",
     _HYG),
]
