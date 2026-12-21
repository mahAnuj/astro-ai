"""#1749 (slice 23): /learn/hartalika-teej-2027/ -- one date and one source (Friday, 3 September 2027, Drik Panchang),
against Bhadrapada Shukla Tritiya, how a tithi and the sunrise rule are reckoned, this site's own Tritiya window in words,
and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the
registry row's date and rule and other years, the tithi's degree or the Shukla count or the ordinal changed, the sunrise
rule turned into a Drik rule or generalised, the window words moved off the ephemeris, Chaturthi moved to the same day,
the disclosure dropped, banned content injected into the closing callout (a fast, the husband and the long life, Parvati,
sand idols, Nepal, pradosh, a clock time, another year, "always"), the registry entry's FAQ and SEO and related slugs and
hero, the LLM path opened, Onam's `related` losing this slug, the corpus given a source for the festival, the hero) and
names the test in tests/test_hartalika_teej_2027_claims.py that must go red. Written with the page so the gate is proven
able to fail, not assumed. The rows are the key rows per group; every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Rishi Panchami
2027 entry (slice 24) now follows it and owns that anchor, so this row ends at that slug instead (the same hand-over
slices 17 to 23 made; the Rishi Panchami file's row anchors on `def all_articles`). The festival_registry.py rows
only mutate the sandbox copy; the slice does not edit that file (#1764). The article count (102 when this slice landed) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate
source was added for this page (the dates are the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/hartalika-teej-2027.html"
_OT = "src/astro_ai/templates/learn/onam-2027.html"
_GT = "src/astro_ai/templates/learn/ganesh-chaturthi-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/hartalika-teej-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_ht_registry_row_weekday_and_ephemeris_agree"
_WIN = "test_ht_tritiya_window_words_and_sunrise_arithmetic_are_the_ephemeris"
_SENT = "test_ht_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_DIG = "test_ht_only_these_dates_digits_and_years_are_printed"
_BAN = "test_ht_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_ht_registry_entry_hygiene_and_the_registry_copy_is_not_reused"
_FAQ = "test_ht_faqs_state_the_date_the_reckoning_and_what_is_left_off_and_json_ld_carries_them"
_INB = "test_ht_no_llm_or_storage_call_links_and_the_inbound_edge"
_HERO = "test_ht_the_hero_is_one_gold_tick_and_one_dark_bar_and_the_corpus_has_no_source_for_the_festival"

_H1 = ("<p>Drik Panchang lists Hartalika Teej for New Delhi on <strong>Friday, 3 September 2027</strong>, against "
       "Bhadrapada Shukla Tritiya.</p>")
_P1 = "<p>Hartalika Teej is on <strong>Friday, 3 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_H2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_P3 = ("<p>A tithi is one 12 degree step in the angle between the Moon and the Sun. The tithis 1 to 15 make the Shukla, "
       "or bright, half of the month, and Tritiya is the 3rd.</p>\n\n")
_P4 = "<p>A tithi can span two civil days, so the day is chosen by a sunrise rule: the tithi at sunrise decides.</p>\n\n"
_P5 = ("<p>By this site&rsquo;s own calculation Tritiya begins on Thursday afternoon and ends on Friday afternoon, "
       "3 September, after about 21 and a half hours.</p>")
_P6 = ("<p>At New Delhi, Friday&rsquo;s sunrise is the only sunrise inside it, so the sunrise rule gives Friday, the same "
       "day Drik Panchang lists.</p>\n\n")
_P7 = ("<p>Chaturthi begins on Friday afternoon and is the tithi at Saturday&rsquo;s sunrise; Drik Panchang lists Ganesh "
       "Chaturthi on Saturday, 4 September 2027.</p>")
_P8 = "<p>These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes.</p>\n\n"
_P9 = ("<p>This page does not say how Drik Panchang chooses its day; for 2027 this site&rsquo;s sunrise rule and Drik "
       "Panchang name the same day.</p>\n\n")
_P10 = ("<p>Drik Panchang names the month Bhadrapada in the purnimanta and in the amanta reckoning alike for this bright "
        "fortnight.</p>\n\n")
_STORY = "It tells no story of the day and describes no custom of it."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_TICK = "    <path d=\"M170 70L170 250\"/>\n"
_HERO_BAR = "  <rect x=\"90\" y=\"150\" width=\"130\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG = ("dates={2026: \"2026-09-14\", 2027: \"2027-09-03\", 2028: \"2028-08-22\"},\n"
        "        rule=\"Bhadrapada Shukla Tritiya\",\n"
        "        observance_window=\"pratah and pradosh, Tritiya prevailing\",")
_ON_REL = ("related=(\"dussehra-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"hartalika-teej-2027\"),")
_HT_REL = ("related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\", "
           "\"rishi-panchami-2027\"),")
_FAQ2 = "A tithi can span two civil days, so the day is chosen by a sunrise rule: the tithi at sunrise decides. By this site's own"
_FAQ3_A = "No clock time, no window for any rite, and nothing on what the day is good for; no story and no custom of the day"
_HT_TAIL = "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"rishi-panchami-2027\""


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + tail, test


MUTATIONS = [
    # --- the callout, the tip, the date paragraph -------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: H1 moves the date to Thursday 2 September", _T, _H1,
         _H1.replace("Friday, 3 September", "Thursday, 2 September"), _SENT),
    ("#1749 hartalika-teej-2027: H1 moves the date to Saturday 4 September", _T, _H1,
         _H1.replace("Friday, 3 September", "Saturday, 4 September"), _SENT),
    ("#1749 hartalika-teej-2027: H1 changes only the weekday", _T, _H1, _H1.replace("Friday,", "Saturday,"), _SENT),
    ("#1749 hartalika-teej-2027: H1 drops the source", _T, _H1, _H1.replace("Drik Panchang lists", "This site lists"), _SENT),
    ("#1749 hartalika-teej-2027: H1 drops the city", _T, _H1, _H1.replace(" for New Delhi", ""), _SENT),
    ("#1749 hartalika-teej-2027: H1 moves the tithi to Chaturthi", _T, _H1, _H1.replace("Shukla Tritiya", "Shukla Chaturthi"), _SENT),
    ("#1749 hartalika-teej-2027: H1 moves the fortnight to Krishna", _T, _H1, _H1.replace("Shukla Tritiya", "Krishna Tritiya"), _SENT),
    ("#1749 hartalika-teej-2027: H1 moves the month to Ashwina", _T, _H1, _H1.replace("Bhadrapada", "Ashwina"), _SENT),
    ("#1749 hartalika-teej-2027: H2, the no-window sentence, is removed", _T, _H2_P, "", _SENT),
    ("#1749 hartalika-teej-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _INB),
    ("#1749 hartalika-teej-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 05:59 IST.</p>", _DIG),
    ("#1749 hartalika-teej-2027: P1 moves the date to 2 September", _T, _P1, _P1.replace("Friday, 3 September", "Thursday, 2 September"), _SENT),
    ("#1749 hartalika-teej-2027: P1 changes only the weekday", _T, _P1, _P1.replace("Friday,", "Thursday,"), _SENT),
    ("#1749 hartalika-teej-2027: P1 drops the source", _T, _P1, _P1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 hartalika-teej-2027: P1 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#1749 hartalika-teej-2027: P1 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _INB),
    # --- the festival registry row ---------------------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: the festival registry row's date moves to 2 September", _FR, _REG,
         _REG.replace("2027-09-03", "2027-09-02"), _ROW),
    ("#1749 hartalika-teej-2027: the festival registry row's date moves to 4 September", _FR, _REG,
         _REG.replace("2027-09-03", "2027-09-04"), _WIN),
    ("#1749 hartalika-teej-2027: the festival registry row's rule is no longer Tritiya", _FR, _REG,
         _REG.replace("Shukla Tritiya", "Shukla Chaturthi"), _ROW),
    ("#1749 hartalika-teej-2027: the festival registry row's 2026 date moves (the control is pinned)", _FR, _REG,
         _REG.replace("2026-09-14", "2026-09-15"), _ROW),
    ("#1749 hartalika-teej-2027: the festival registry row's 2028 date moves (the control is pinned)", _FR, _REG,
         _REG.replace("2028-08-22", "2028-08-23"), _ROW),
    ("#1749 hartalika-teej-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG,
         _REG.replace("pratah and pradosh, Tritiya prevailing", "sunrise"), _ROW),
    ("#1749 hartalika-teej-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"hartalika-teej\",\n        name_en=\"Hartalika Teej\",",
         "        slug=\"hartalika\",\n        name_en=\"Hartalika Teej\",", _INB),
    # --- P3: the tithi, the degree, the Shukla count, the ordinal ---------------------------------------------------
    ("#1749 hartalika-teej-2027: P3 says a tithi is 10 degrees", _T, "one 12 degree step", "one 10 degree step", _DIG),
    ("#1749 hartalika-teej-2027: P3 measures the tithi between the Moon and the Ascendant", _T,
         "between the Moon and the Sun. The tithis", "between the Moon and the Ascendant. The tithis", _SENT),
    ("#1749 hartalika-teej-2027: P3 makes tithis 1 to 15 the Krishna half", _T, "make the Shukla, or bright, half", "make the Krishna, or dark, half", _SENT),
    ("#1749 hartalika-teej-2027: P3 says tithis 1 to 14", _T, "The tithis 1 to 15 make", "The tithis 1 to 14 make", _DIG),
    ("#1749 hartalika-teej-2027: P3 calls Tritiya the 4th", _T, "and Tritiya is the 3rd.", "and Tritiya is the 4th.", _DIG),
    ("#1749 hartalika-teej-2027: P3 is removed", _T, _P3, "", _SENT),
    # --- P4 and P6: the sunrise rule ------------------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: P4 chooses the day by sunset", _T, "so the day is chosen by a sunrise rule: the tithi at sunrise decides.",
         "so the day is chosen by a sunset rule: the tithi at sunset decides.", _SENT),
    ("#1749 hartalika-teej-2027: P4 says a tithi never spans two days", _T, "A tithi can span two civil days", "A tithi never spans two civil days", _SENT),
    ("#1749 hartalika-teej-2027: P4 generalises the rule to every year", _T, "the tithi at sunrise decides.</p>",
         "the tithi at sunrise decides, every year.</p>", _BAN),
    ("#1749 hartalika-teej-2027: P4 is removed", _T, _P4, "", _SENT),
    ("#1749 hartalika-teej-2027: P6 gives the first sunrise instead of the only one", _T, "is the only sunrise inside it", "is the first sunrise inside it", _SENT),
    ("#1749 hartalika-teej-2027: P6 gives Thursday", _T, "so the sunrise rule gives Friday,", "so the sunrise rule gives Thursday,", _SENT),
    ("#1749 hartalika-teej-2027: P6 drops the city", _T, "At New Delhi, Friday&rsquo;s sunrise", "Friday&rsquo;s sunrise", _SENT),
    ("#1749 hartalika-teej-2027: P6 says Drik Panchang uses the sunrise rule", _T, "the same day Drik Panchang lists.</p>",
         "the same day Drik Panchang uses the sunrise rule.</p>", _BAN),
    # --- P5 and P7: the window words, Chaturthi -------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: P5 moves the start to Thursday morning", _T, "begins on Thursday afternoon", "begins on Thursday morning", _SENT),
    ("#1749 hartalika-teej-2027: P5 moves the start to Wednesday", _T, "begins on Thursday afternoon", "begins on Wednesday afternoon", _SENT),
    ("#1749 hartalika-teej-2027: P5 moves the end to Friday morning", _T, "ends on Friday afternoon, 3 September", "ends on Friday morning, 3 September", _SENT),
    ("#1749 hartalika-teej-2027: P5 moves the end to Saturday", _T, "ends on Friday afternoon, 3 September", "ends on Saturday afternoon, 3 September", _SENT),
    ("#1749 hartalika-teej-2027: P5 says about 24 hours", _T, "after about 21 and a half hours", "after about 24 hours", _SENT),
    ("#1749 hartalika-teej-2027: P5 says about 30 hours", _T, "after about 21 and a half hours", "after about 30 and a half hours", _DIG),
    ("#1749 hartalika-teej-2027: P5 prints the start as a clock time", _T, "begins on Thursday afternoon", "begins on Thursday at 16:50", _DIG),
    ("#1749 hartalika-teej-2027: P7 puts Chaturthi at Friday's sunrise", _T, "is the tithi at Saturday&rsquo;s sunrise", "is the tithi at Friday&rsquo;s sunrise", _SENT),
    ("#1749 hartalika-teej-2027: P7 begins Chaturthi on Saturday", _T, "Chaturthi begins on Friday afternoon", "Chaturthi begins on Saturday afternoon", _SENT),
    ("#1749 hartalika-teej-2027: P7 moves Ganesh Chaturthi to Friday", _T, "Chaturthi on Saturday, 4 September 2027", "Chaturthi on Friday, 3 September 2027", _SENT),
    ("#1749 hartalika-teej-2027: P7 moves Ganesh Chaturthi to 5 September", _T, "Chaturthi on Saturday, 4 September 2027", "Chaturthi on Sunday, 5 September 2027", _DIG),
    ("#1749 hartalika-teej-2027: P7 is removed", _T, _P7 + "\n\n", "", _SENT),
    ("#1749 hartalika-teej-2027: P8 drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#1749 hartalika-teej-2027: P8 says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;",
         "taken from Drik Panchang;", _SENT),
    ("#1749 hartalika-teej-2027: P8 says another almanac may differ by an hour", _T, "may differ by a few minutes.", "may differ by an hour.", _SENT),
    # --- P9 and P10: what the page says of Drik's method and month ---------------------------------------------------
    ("#1749 hartalika-teej-2027: P9 gives Drik a method", _T, "does not say how Drik Panchang chooses its day;",
         "says Drik Panchang chooses its day by the sunrise rule;", _BAN),
    ("#1749 hartalika-teej-2027: P9 generalises to every year", _T, "for 2027 this site&rsquo;s sunrise rule", "every year this site&rsquo;s sunrise rule", _BAN),
    ("#1749 hartalika-teej-2027: P9 is removed", _T, _P9, "", _SENT),
    ("#1749 hartalika-teej-2027: P10 says the month is Ashwina", _T, "names the month Bhadrapada in", "names the month Ashwina in", _SENT),
    ("#1749 hartalika-teej-2027: P10 is removed", _T, _P10, "", _SENT),
    ("#1749 hartalika-teej-2027: P5 is merged into the P4 paragraph", _T, "the tithi at sunrise decides.</p>\n\n<p>By this site&rsquo;s",
         "the tithi at sunrise decides. By this site&rsquo;s", _SENT),
    # --- banned content injected into the closing callout --------------------------------------------------------------
    ("#1749 hartalika-teej-2027: the closing callout adds a nirjala fast", _T, *_add("The day is kept as a nirjala fast.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds the husband's long life", _T, *_add("It is kept for a husband's long life.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds a good marriage", _T, *_add("Unmarried women keep it for a good marriage.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds Parvati's penance", _T, *_add("It recalls the tapasya of Parvati.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds the friend and the forest", _T, *_add("Her friend carried her into the forest.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds sand idols", _T, *_add("Idols are shaped from river sand.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds the name's etymology", _T, *_add("The name comes from harat and alika.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds a region", _T, *_add("It is kept in Nepal and Bihar.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds the sibling Teejs", _T, *_add("It is one of the three Teejs, with Hariyali and Kajari.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds the pradosh window", _T, *_add("The rite is at pradosh, Tritiya prevailing.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds a clock time", _T, *_add("The tithi ends at 14:19 IST.", _DIG)),
    ("#1749 hartalika-teej-2027: the closing callout adds another year", _T, *_add("In 2028 it falls on 22 August.", _DIG)),
    ("#1749 hartalika-teej-2027: the closing callout adds 'always'", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds a night vigil", _T, *_add("The night is passed in a jagran.", _BAN)),
    ("#1749 hartalika-teej-2027: the closing callout adds Sunday", _T, *_add("Drik Panchang lists Sunday as well.", _DIG)),
    ("#1749 hartalika-teej-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#1749 hartalika-teej-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _INB),
    ("#1749 hartalika-teej-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/onam-2027/\">Onam</a>.</p>", _INB),
    ("#1749 hartalika-teej-2027: the date-source stamp comment is removed", _T,
         "(geoname-id 1261481), IST, read 2026-12-21 by astro-auditor", "IST", _SENT),
    ("#1749 hartalika-teej-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-21 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the registry entry -----------------------------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 1 moves the date to 2 September", _R,
         "Hartalika Teej 2027 is on Friday, 3 September 2027, as listed by Drik Panchang for New Delhi",
         "Hartalika Teej 2027 is on Thursday, 2 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 1 drops the tithi", _R, ", against Bhadrapada Shukla Tritiya.\",\n            },",
         ".\",\n            },", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 1 pastes the registry's nirjala copy", _R,
         "as listed by Drik Panchang for New Delhi, against Bhadrapada Shukla Tritiya.\",\n            },\n            {\n                \"q\": \"How is the date of Hartalika",
         "as listed by Drik Panchang for New Delhi, against Bhadrapada Shukla Tritiya. A nirjala fast for a husband's long life.\",\n            },\n            {\n                \"q\": \"How is the date of Hartalika", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 2 says a 10 degree step", _R, "A tithi is one 12 degree step in the angle between the Moon and the Sun, and",
         "A tithi is one 10 degree step in the angle between the Moon and the Sun, and", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 2 chooses the day by sunset", _R, _FAQ2,
         _FAQ2.replace("sunrise rule: the tithi at sunrise decides", "sunset rule: the tithi at sunset decides"), _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 2 moves the end to Saturday", _R,
         "begins on Thursday afternoon and ends on Friday afternoon, after about", "begins on Thursday afternoon and ends on Saturday afternoon, after about", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 2 attributes the sunrise rule to Drik", _R,
         "the sunrise rule gives Friday, the same day Drik Panchang lists (computed", "the sunrise rule gives Friday, the same rule Drik Panchang uses (computed", _BAN),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 2 drops the disclosure", _R,
         " (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes).\",", ".\",", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 3 tells the story", _R, _FAQ3_A,
         _FAQ3_A.replace("no story and no custom", "the story and the custom"), _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's FAQ 3 question changes", _R, "\"q\": \"What does this page leave out?\"",
         "\"q\": \"What does this page not give?\"", _FAQ),
    ("#1749 hartalika-teej-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Hartalika Teej 2027 is on Friday, 3 September (Drik", "seo_description=\"Hartalika Teej 2027 is on Thursday, 2 September (Drik", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Hartalika Teej 2027: Date, 3 September\",",
         "seo_title=\"Hartalika Teej 2027: Date, 4 September\",", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's title claims a fast", _R,
         "title=\"Hartalika Teej 2027: Date, and the Tithi That Fixes It\",", "title=\"Hartalika Teej 2027: Date, and the Nirjala Fast\",", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's summary gains a rite time", _R,
         "with no clock time and no window for any rite.\",\n        seo_title=\"Hartalika",
         "with the rite at 05:59 IST.\",\n        seo_title=\"Hartalika", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's related slugs gain the vivah page", _R, _HT_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\", \"rishi-panchami-2027\", "
         "\"vivah-muhurat-2027\"),", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's related slugs lose Ganesh Chaturthi", _R, _HT_REL,
         "related=(\"onam-2027\", \"krishna-janmashtami-2027\", \"rishi-panchami-2027\"),", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's related slugs lose rishi-panchami-2027", _R, _HT_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\"),", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/hartalika-teej-2027/hero.svg\",",
         "hero_image=\"/static/learn/onam-2027/hero.svg\",", _HYG),
    ("#1749 hartalika-teej-2027: the registry entry opens the LLM path with a summary", _R, _HT_TAIL,
         "        llm_summary=\"Keypoints:\\n• Hartalika Teej 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"rishi-panchami-2027\"", _HYG),
    ("#1749 hartalika-teej-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _INB),
    # --- the inbound edge on Onam's page, the sitemap, the index and the festivals card ------------------------------
    ("#1749 hartalika-teej-2027: Onam's related slugs lose hartalika-teej-2027", _R, _ON_REL,
         "related=(\"dussehra-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\"),", _INB),
    ("#1749 hartalika-teej-2027: Onam's related slugs gain hartalika-teej-2027 twice", _R, _ON_REL,
         "related=(\"dussehra-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"hartalika-teej-2027\", "
         "\"hartalika-teej-2027\"),", _INB),
    ("#1749 hartalika-teej-2027: Onam's template is given a body link to Hartalika Teej", _OT, "and this page follows that rule.</p>",
         "and this page follows that rule. Read <a href=\"/learn/hartalika-teej-2027/\">Hartalika Teej 2027</a>.", _INB),
    ("#1749 hartalika-teej-2027: Onam's template lastmod is bumped", _OT, "{# lastmod: 2026-12-20 #}", "{# lastmod: 2026-12-21 #}", _INB),
    ("#1749 hartalika-teej-2027: Ganesh Chaturthi's page is given a link to this page", _GT, "{# lastmod:",
         "<a href=\"/learn/hartalika-teej-2027/\">Hartalika Teej</a>{# lastmod:", _INB),
    # --- the corpus and the reference lines the page rests on -------------------------------------------------------
    ("#1749 hartalika-teej-2027: the corpus gains a source for the festival", _K, "Nakshatras are the **27 divisions of the 360° zodiac**",
         "Hartalika Teej is a nirjala fast on Bhadrapada Shukla Tritiya.\nNakshatras are the **27 divisions of the 360° zodiac**", _HERO),
    ("#1749 hartalika-teej-2027: the corpus Tritiya row changes", _K, "| 3rd | 18th | Tritiya / Tadiya | Mars |",
         "| 3rd | 18th | Tritiya / Tadiya | Venus |", _HERO),
    ("#1749 hartalika-teej-2027: the corpus Chaturthi row changes", _K, "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |",
         "| 5th | 19th | Chaturthi / Chaviti / Chauth | Mercury |", _HERO),
    ("#1749 hartalika-teej-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _HERO),
    ("#1749 hartalika-teej-2027: the corpus tithi definition changes", _K, "changes by exactly 12°.\"", "changes by exactly 10°.\"", _HERO),
    # --- the hero ----------------------------------------------------------------------------------------------------
    ("#1749 hartalika-teej-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#1749 hartalika-teej-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Teej</text>", _HERO),
    ("#1749 hartalika-teej-2027: the hero gains a second tick", _H, _HERO_TICK, _HERO_TICK + "    <path d=\"M240 70L240 250\"/>\n", _HERO),
    ("#1749 hartalika-teej-2027: the hero loses its tick", _H, _HERO_TICK, "", _HERO),
    ("#1749 hartalika-teej-2027: the hero's tick is not vertical", _H, "M170 70L170 250", "M170 70L180 250", _HERO),
    ("#1749 hartalika-teej-2027: the hero's bar begins on the tick", _H, "<rect x=\"90\" y=\"150\"", "<rect x=\"168\" y=\"150\"", _HERO),
    ("#1749 hartalika-teej-2027: the hero's bar ends before the tick", _H, "width=\"130\" height=\"20\"", "width=\"40\" height=\"20\"", _HERO),
    ("#1749 hartalika-teej-2027: the hero's bar is a square", _H, "width=\"130\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#1749 hartalika-teej-2027: the hero's tick is no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#1749 hartalika-teej-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#1749 hartalika-teej-2027: the hero's tick is thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#1749 hartalika-teej-2027: the hero's bar pokes out of the tick's span", _H, "<rect x=\"90\" y=\"150\"", "<rect x=\"90\" y=\"60\"", _HERO),
    ("#1749 hartalika-teej-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "Purely illustrative: it states no date, time or verdict.", "Purely illustrative.", _HERO),
    ("#1749 hartalika-teej-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-ht27\">", "<title id=\"title-ht26\">", _HERO),
]
