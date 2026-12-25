"""#2048 (slice 25): /learn/anant-chaturdashi-2027/ -- one date and one source (Tuesday, 14 September 2027, Drik Panchang),
against Bhadrapada Shukla Chaturdashi, how the Chaturdashi is reckoned, that the sunrise rule gives the SAME Tuesday, the
amanta/purnimanta convention, Ganesh Visarjan named once as a second Drik listing, and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the registry
rows' dates and rule, the tithi's degree or ordinal changed, the sunrise tithis moved, the sunrise rule turned into a Drik rule
or a verdict, the window words moved off the ephemeris, Wednesday dated, a midday claim or a clock time or a day count after
Ganesh Chaturthi injected, the Rikta verdict injected, the disclosure dropped, banned content injected into the closing callout
(Ananta Vishnu, Shesha, the thread of fourteen knots, the Mahabharata, Kshamavani, the procession, a vrat, madhyahna), the
registry entry's FAQ and SEO and related slugs and hero, the LLM path opened, Rishi Panchami's `related` losing this slug, the
corpus given a source for the festival, the hero) and names the test in tests/test_anant_chaturdashi_2027_claims.py that must
go red. Written with the page so the gate is proven able to fail, not assumed. The rows are the key rows per group; every test
in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Pitru Paksha 2027
file (2026_12_21_2048_pitru_paksha_2027.py) owns that anchor now and this file's row ends at that slug instead (the Rishi
Panchami 2027 file made the same hand-over to this one in slice 25). This entry's `related` tuple gained the pitru-paksha-2027
inbound edge, so the related rows carry it. The festival_registry.py rows only mutate the sandbox copy; the slice does not
edit that file (#1764). The 105-article count in tests/test_learn_inbound_links.py and the og card are pinned by test files
the harness does not mutate. No date-gate source was
added for this page (the dates are the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/anant-chaturdashi-2027.html"
_RPT = "src/astro_ai/templates/learn/rishi-panchami-2027.html"
_GT = "src/astro_ai/templates/learn/ganesh-chaturthi-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/anant-chaturdashi-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_ac_registry_row_the_weekdays_and_the_ephemeris_agree"
_TAB = "test_ac_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_chaturdashi"
_WIN = "test_ac_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_ac_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RULE = "test_ac_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_makes_no_midday_claim"
_DIG = "test_ac_only_14_september_2027_and_these_digits_are_printed"
_CNT = "test_ac_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_ac_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_ac_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_ac_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_ac_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_ac_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_ac_rishi_panchami_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip"
_HERO = "test_ac_the_hero_is_one_gold_tick_and_one_dark_bar_lying_wholly_across_it"
_COR = "test_ac_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = ("<p>Anant Chaturdashi 2027 is on <strong>Tuesday, 14 September 2027 (Drik Panchang, New Delhi)</strong>, the "
       "Chaturdashi of Bhadrapada&rsquo;s bright fortnight.")
_S1B = "This page gives the date, how it is reckoned, and which day the Chaturdashi belongs to.</p>"
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S3 = "<p>Anant Chaturdashi is on <strong>Tuesday, 14 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S4_P = "<p>Drik Panchang prints the day against Bhadrapada, Shukla Chaturdashi.</p>\n\n"
_S4B_P = "<p>Drik Panchang also lists Ganesh Visarjan on this day.</p>\n\n"
_S5_P = "<p>The sunrise rule explained below gives the same Tuesday.</p>\n\n"
_S6 = "<p>Chaturdashi is the fourteenth tithi of the waxing, Shukla, fortnight."
_S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
        "degrees.</p>")
_S7 = "<p>A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
_S8 = ("<p>This site&rsquo;s ephemeris reads the Chaturdashi as beginning a little after midnight at the start of Tuesday "
       "and ending in the small hours of Wednesday, after more than 26 hours.")
_S9_P = ("<p>So the Chaturdashi was not yet running at Monday&rsquo;s sunrise, was running at Tuesday&rsquo;s, and had ended "
         "before Wednesday&rsquo;s; Tuesday is the only day on which it is running at sunrise.</p>\n\n")
_S9B_P = ("<p>The Chaturdashi also runs on into the small hours of Wednesday, before sunrise; this page uses the sunrise rule "
          "and no other.</p>\n\n")
_S11 = ("<p>This site&rsquo;s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
        "other way, purnimanta, in which a month ends with the end of the waxing fortnight. On this site&rsquo;s reading of the two "
        "month-end conventions, the waxing fortnight carries the same month name under both counts, so Bhadrapada Shukla Chaturdashi is the same day under either; this page "
        "follows the amanta count.</p>\n\n")
_STORY = "It tells no story of the day."
_VIS = "It does not describe Ganesh Visarjan beyond the date Drik Panchang lists for it."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_TICK = "    <path d=\"M160 70L160 250\"/>\n"
_HERO_BAR = "  <rect x=\"70\" y=\"150\" width=\"180\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG = ("dates={2026: \"2026-09-25\", 2027: \"2027-09-14\", 2028: \"2028-09-02\"},\n"
        "        rule=\"Bhadrapada Shukla Chaturdashi\",\n"
        "        observance_window=\"madhyahna, Chaturdashi prevailing\",")
_GREG = ("dates={2026: \"2026-09-14\", 2027: \"2027-09-04\", 2028: \"2028-08-23\"},\n"
         "        rule=\"Bhadrapada Shukla Chaturthi\",")
_RP_REL = ("related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\", "
           "\"anant-chaturdashi-2027\"),")
_AC_REL = ("related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"rishi-panchami-2027\", "
           "\"pitru-paksha-2027\"),")
_FAQ1 = ("against Bhadrapada Shukla Chaturdashi. Drik Panchang also lists Ganesh Visarjan on this day. This site's")
_FAQ2_WIN = ("the Chaturdashi begins a little after midnight at the start of Tuesday and ends in the small hours of "
             "Wednesday, after more than 26 hours (computed here, not taken from Drik Panchang; another almanac may "
             "differ by a few minutes)")
_FAQ2_TITH = "the tithi at Monday's sunrise is Trayodashi, at Tuesday's it is Chaturdashi, and at Wednesday's it is Purnima."
_FAQ3_A = ("tells no story of it, and does not describe Ganesh Visarjan beyond the date Drik Panchang lists for it, because "
           "this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the "
           "Chaturdashi")
_AC_TAIL = ("        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
           "        slug=\"pitru-paksha-2027\"")


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + tail, test


MUTATIONS = [
    # --- the callout, the tip, the date paragraph -------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: S1 moves the date to Wednesday 15 September", _T, _S1,
         _S1.replace("Tuesday, 14 September", "Wednesday, 15 September"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 moves the date to Monday 13 September", _T, _S1,
         _S1.replace("Tuesday, 14 September", "Monday, 13 September"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Tuesday,", "Wednesday,"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 drops the source", _T, _S1, _S1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 moves the tithi to Trayodashi", _T, _S1, _S1.replace("the Chaturdashi of", "the Trayodashi of"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 moves the fortnight to the dark half", _T, _S1, _S1.replace("bright fortnight", "dark fortnight"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1 moves the month to Shravana", _T, _S1, _S1.replace("Bhadrapada", "Shravana"), _SENT),
    ("#2048 anant-chaturdashi-2027: S1B says which day the Ganesh festival closes", _T, _S1B,
         _S1B.replace("which day the Chaturdashi belongs to", "which day the Ganesh festival closes"), _SENT),
    ("#2048 anant-chaturdashi-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#2048 anant-chaturdashi-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LNK),
    ("#2048 anant-chaturdashi-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:05 IST.</p>", _DIG),
    ("#2048 anant-chaturdashi-2027: S3 moves the date to 15 September", _T, _S3, _S3.replace("Tuesday, 14 September", "Wednesday, 15 September"), _SENT),
    ("#2048 anant-chaturdashi-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Tuesday,", "Wednesday,"), _SENT),
    ("#2048 anant-chaturdashi-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#2048 anant-chaturdashi-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#2048 anant-chaturdashi-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LNK),
    # --- S4, S4B and S5: Drik's listings and the page's agreement with the sunrise rule ----------------------------------
    ("#2048 anant-chaturdashi-2027: S4 moves the tithi to Trayodashi", _T, _S4_P, _S4_P.replace("Shukla Chaturdashi", "Shukla Trayodashi"), _SENT),
    ("#2048 anant-chaturdashi-2027: S4 is removed", _T, _S4_P, "", _SENT),
    ("#2048 anant-chaturdashi-2027: S4B gives Ganesh Visarjan its own date", _T, _S4B_P,
         _S4B_P.replace("on this day", "on Tuesday, 14 September 2027"), _SENT),
    ("#2048 anant-chaturdashi-2027: S4B drops the Drik attribution", _T, _S4B_P, _S4B_P.replace("Drik Panchang also lists", "This site also lists"), _SENT),
    ("#2048 anant-chaturdashi-2027: S4B says Visarjan closes the ten days of Ganesh Chaturthi", _T, _S4B_P,
         _S4B_P.replace("on this day", "on this day, closing the ten days of Ganesh Chaturthi"), _BAN),
    ("#2048 anant-chaturdashi-2027: S4B is removed", _T, _S4B_P, "", _SENT),
    ("#2048 anant-chaturdashi-2027: S5 says the rule points to the next day", _T, "gives the same Tuesday.", "points to the next day.", _SENT),
    ("#2048 anant-chaturdashi-2027: S5 says the sunrise rule gives Tuesday", _T, _S5_P, _S5_P.replace("gives the same Tuesday", "gives Tuesday"), _RULE),
    ("#2048 anant-chaturdashi-2027: S5 is removed", _T, _S5_P, "", _SENT),
    # --- S6: the tithi, the degree, the ordinal --------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: S6 says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 anant-chaturdashi-2027: S6 measures the tithi between the Moon and the Ascendant", _T,
         "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 anant-chaturdashi-2027: S6 calls Chaturdashi the fifteenth tithi", _T, "is the fourteenth tithi", "is the fifteenth tithi", _SENT),
    ("#2048 anant-chaturdashi-2027: S6 makes the fortnight the Krishna half", _T, "of the waxing, Shukla, fortnight", "of the waning, Krishna, fortnight", _SENT),
    ("#2048 anant-chaturdashi-2027: S6 gives the ordinal in digits", _T, "is the fourteenth tithi", "is the 14th tithi", _DIG),
    # --- S7 and S9: the sunrise rule and the one sunrise ----------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: S7 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 anant-chaturdashi-2027: S7 says a tithi never spans two days", _T, "and a tithi can span two civil days", "and a tithi never spans two civil days", _SENT),
    ("#2048 anant-chaturdashi-2027: S7B puts Chaturdashi at Monday's sunrise", _T, "at Monday&rsquo;s sunrise is Trayodashi", "at Monday&rsquo;s sunrise is Chaturdashi", _SENT),
    ("#2048 anant-chaturdashi-2027: S7B puts Trayodashi at Tuesday's sunrise", _T, "at Tuesday&rsquo;s sunrise it is Chaturdashi", "at Tuesday&rsquo;s sunrise it is Trayodashi", _SENT),
    ("#2048 anant-chaturdashi-2027: S7B puts Chaturdashi at Wednesday's sunrise", _T, "at Wednesday&rsquo;s sunrise it is Purnima", "at Wednesday&rsquo;s sunrise it is Chaturdashi", _SENT),
    ("#2048 anant-chaturdashi-2027: S7B names Amavasya for Wednesday", _T, "it is Purnima", "it is Amavasya", _SENT),
    ("#2048 anant-chaturdashi-2027: S9 says the Chaturdashi was running at Monday's sunrise", _T, "was not yet running at Monday", "was running at Monday", _SENT),
    ("#2048 anant-chaturdashi-2027: S9 says it had not ended by Wednesday's sunrise", _T, "had ended before Wednesday&rsquo;s", "had not ended before Wednesday&rsquo;s", _SENT),
    ("#2048 anant-chaturdashi-2027: S9 gives the first sunrise instead of the only one", _T, "Tuesday is the only day", "Tuesday is the first day", _SENT),
    ("#2048 anant-chaturdashi-2027: S9 generalises to every year", _T, "the only day on which it is running at sunrise.",
         "the only day on which it is running at sunrise, every year.", _BAN),
    ("#2048 anant-chaturdashi-2027: S9B gives Drik a rule", _T, "this page uses the sunrise rule and no other.", "Drik Panchang applies the sunrise rule.", _BAN),
    ("#2048 anant-chaturdashi-2027: S9B drops the sunrise-rule-only disclosure", _T, _S9B_P, "", _SENT),
    # --- S8: the window words --------------------------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: S8 moves the start to Tuesday morning", _T, "beginning a little after midnight at the start of Tuesday",
         "beginning on Tuesday morning, after sunrise", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 moves the start to Monday", _T, "at the start of Tuesday and", "at the start of Monday and", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 moves the end to Wednesday afternoon", _T, "in the small hours of Wednesday, after", "on Wednesday afternoon, after", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 moves the end to Thursday", _T, "in the small hours of Wednesday, after", "in the small hours of Thursday, after", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 says more than 30 hours", _T, "after more than 26 hours", "after more than 30 hours", _DIG),
    ("#2048 anant-chaturdashi-2027: S8 says nearly 24 hours", _T, "after more than 26 hours", "after nearly 24 hours", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 prints the start as a clock time", _T, "beginning a little after midnight at the start of Tuesday", "beginning at 00:40 on Tuesday", _DIG),
    ("#2048 anant-chaturdashi-2027: S8 says madhyahna", _T, "beginning a little after midnight at the start of Tuesday", "beginning in the Tuesday madhyahna", _BAN),
    ("#2048 anant-chaturdashi-2027: S8B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#2048 anant-chaturdashi-2027: S8B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 anant-chaturdashi-2027: S8B says another almanac may differ by an hour", _T, "may differ by a few minutes.", "may differ by an hour.", _SENT),
    # --- S11 -----------------------------------------------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: S11 says the month is Ashwina", _T, "so Bhadrapada Shukla Chaturdashi is the same day", "so Ashwina Shukla Chaturdashi is the same day", _SENT),
    ("#2048 anant-chaturdashi-2027: S11 is removed", _T, _S11, "", _SENT),
    ("#2048 anant-chaturdashi-2027: S8 is merged into the S7 paragraph", _T, "at Wednesday&rsquo;s sunrise it is Purnima.</p>\n\n<p>This site&rsquo;s ephemeris",
         "at Wednesday&rsquo;s sunrise it is Purnima. This site&rsquo;s ephemeris", _SENT),
    # --- banned content injected into the closing callout --------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: the closing callout adds Ananta Vishnu", _T, *_add("The day is the vrat of Ananta Vishnu.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds Shesha", _T, *_add("Ananta rests on Shesha.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds the thread of fourteen knots", _T, *_add("A thread of fourteen knots is tied.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds Yudhishthira and the Mahabharata", _T, *_add("Krishna told Yudhishthira in the Mahabharata.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds Kshamavani", _T, *_add("The Jain Kshamavani falls on it.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds the visarjan procession", _T, *_add("The murti goes in a procession for immersion.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds a fast", _T, *_add("Many keep a fast.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds worship at midday", _T, *_add("Worship is at midday.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds madhyahna", _T, *_add("The window is madhyahna.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds the Rikta verdict", _T, *_add("Chaturdashi is Rikta and not considered auspicious.", _RULE)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds Maharashtra", _T, *_add("In Maharashtra it ends the Ganesh utsav.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 00:40 IST.", _DIG)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds Drik's puja muhurat", _T, *_add("Drik Panchang prints a Puja Muhurat.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds another year", _T, *_add("In 2028 it falls on 2 September.", _DIG)),
    ("#2048 anant-chaturdashi-2027: the closing callout adds 'always'", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout dates the Wednesday", _T, *_add("Wednesday is 15 September.", _DIG)),
    ("#2048 anant-chaturdashi-2027: the closing callout says which day to keep", _T, *_add("You should keep the Tuesday.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout says which tithi holds midday", _T, *_add("Chaturdashi holds more of Tuesday's midday.", _RULE)),
    ("#2048 anant-chaturdashi-2027: the closing callout counts days after Ganesh Chaturthi", _T, *_add("It is ten days after Ganesh Chaturthi.", _BAN)),
    ("#2048 anant-chaturdashi-2027: the closing callout names Ganesh Visarjan a third time", _T, *_add("Ganesh Visarjan is the same day.", _CNT)),
    ("#2048 anant-chaturdashi-2027: the closing callout drops its Visarjan sentence", _T, " " + _VIS, "", _SENT),
    ("#2048 anant-chaturdashi-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 anant-chaturdashi-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 anant-chaturdashi-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/onam-2027/\">Onam</a>.</p>", _LNK),
    ("#2048 anant-chaturdashi-2027: the date-source stamp comment is removed", _T,
         "(geoname-id 1261481), IST, re-fetched 2026-12-21 by\n   backend-engineer", "IST, by\n   someone", _SENT),
    ("#2048 anant-chaturdashi-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-25 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry rows --------------------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: the festival registry row's date moves to 15 September", _FR, _REG,
         _REG.replace("2027-09-14", "2027-09-15"), _ROW),
    ("#2048 anant-chaturdashi-2027: the festival registry row's date moves to 15 September (the sunrise table)", _FR, _REG,
         _REG.replace("2027-09-14", "2027-09-15"), _TAB),
    ("#2048 anant-chaturdashi-2027: the festival registry row's date moves to 13 September (the window test)", _FR, _REG,
         _REG.replace("2027-09-14", "2027-09-13"), _WIN),
    ("#2048 anant-chaturdashi-2027: the festival registry row's rule is no longer Chaturdashi", _FR, _REG,
         _REG.replace("Shukla Chaturdashi", "Shukla Purnima"), _ROW),
    ("#2048 anant-chaturdashi-2027: the festival registry row's rule is no longer Shukla", _FR, _REG,
         _REG.replace("Bhadrapada Shukla", "Bhadrapada Krishna"), _ROW),
    ("#2048 anant-chaturdashi-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG,
         _REG.replace("madhyahna, Chaturdashi prevailing", "sunrise"), _ROW),
    ("#2048 anant-chaturdashi-2027: the Ganesh Chaturthi registry row's date moves (the ten-day datum)", _FR, _GREG,
         _GREG.replace("2027-09-04", "2027-09-05"), _ROW),
    ("#2048 anant-chaturdashi-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"anant-chaturdashi\",\n        name_en=\"Anant Chaturdashi\",",
         "        slug=\"anant\",\n        name_en=\"Anant Chaturdashi\",", _INB),
    # --- the registry entry --------------------------------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 1 moves the date to 15 September", _R,
         "Anant Chaturdashi 2027 is on Tuesday, 14 September 2027, as listed by Drik Panchang for New Delhi",
         "Anant Chaturdashi 2027 is on Wednesday, 15 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 1 drops the Visarjan listing", _R, _FAQ1,
         "against Bhadrapada Shukla Chaturdashi. This site's", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 1 pastes the registry's vrat copy", _R, _FAQ1,
         "against Bhadrapada Shukla Chaturdashi. The vrat of Ananta Vishnu, closing the ten days of Ganesh Chaturthi. This site's", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 moves the start to Tuesday morning", _R,
         "begins a little after midnight at the start of Tuesday and ends", "begins on Tuesday morning, after sunrise and ends", _WIN),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 moves the end to Wednesday afternoon", _R,
         "ends in the small hours of Wednesday, after more than 26 hours", "ends on Wednesday afternoon, after more than 26 hours", _WIN),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 drops the disclosure", _R,
         "after more than 26 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)",
         "after more than 26 hours", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 puts Chaturdashi at Monday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("sunrise is Trayodashi", "sunrise is Chaturdashi"), _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 gives Drik a rule", _R,
         "That gives the same Tuesday that Drik Panchang lists.", "Drik Panchang applies the sunrise rule.", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 2 dates the Wednesday", _R, "ends in the small hours of Wednesday, after",
         "ends in the small hours of Wednesday 15 September, after", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 3 tells the story", _R, _FAQ3_A,
         _FAQ3_A.replace("tells no story of it", "tells the story of it"), _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's FAQ 3 question changes", _R,
         "\"q\": \"What does this page not give?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not describe Ganesh Visarjan",
         "\"q\": \"What does this page leave out?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not describe Ganesh Visarjan", _FAQ),
    ("#2048 anant-chaturdashi-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Anant Chaturdashi 2027 is on Tuesday, 14 September (Drik", "seo_description=\"Anant Chaturdashi 2027 is on Wednesday, 15 September (Drik", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Anant Chaturdashi 2027: Date, 14 September\",",
         "seo_title=\"Anant Chaturdashi 2027: Date, 15 September\",", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's title claims the vrat", _R,
         "title=\"Anant Chaturdashi 2027: Date and How It Is Reckoned\",", "title=\"Anant Chaturdashi 2027: Date and the Vrat of Ananta\",", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's title grows past 60 characters", _R,
         "title=\"Anant Chaturdashi 2027: Date and How It Is Reckoned\",",
         "title=\"Anant Chaturdashi 2027: Date and How It Is Reckoned by Almanacs\",", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's summary gains a rite time", _R,
         "with no clock time and no window for any rite.\",\n        seo_title=\"Anant",
         "with the rite at 00:40 IST.\",\n        seo_title=\"Anant", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's related slugs gain the vivah page", _R, _AC_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"rishi-panchami-2027\", \"pitru-paksha-2027\", "
         "\"vivah-muhurat-2027\"),", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's related slugs lose Onam", _R, _AC_REL,
         "related=(\"ganesh-chaturthi-2027\", \"rishi-panchami-2027\", \"pitru-paksha-2027\"),", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/anant-chaturdashi-2027/hero.svg\",",
         "hero_image=\"/static/learn/dussehra-2027/hero.svg\",", _HYG),
    ("#2048 anant-chaturdashi-2027: the registry entry opens the LLM path with a summary", _R, _AC_TAIL,
         "        llm_summary=\"Keypoints:\\n• Anant Chaturdashi 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"pitru-paksha-2027\"", _HYG),
    ("#2048 anant-chaturdashi-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Rishi Panchami's page, the sitemap, the index and the festivals card ---------------------------
    ("#2048 anant-chaturdashi-2027: Rishi Panchami's related slugs lose anant-chaturdashi-2027", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\"),", _INB),
    ("#2048 anant-chaturdashi-2027: Rishi Panchami's related slugs gain anant-chaturdashi-2027 twice", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\", "
         "\"anant-chaturdashi-2027\", \"anant-chaturdashi-2027\"),", _INB),
    ("#2048 anant-chaturdashi-2027: Rishi Panchami's template is given a body link to Anant Chaturdashi", _RPT,
         "see the <a href=\"/festivals\">festivals page</a>.</p>",
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/anant-chaturdashi-2027/\">Anant Chaturdashi 2027</a>.</p>", _INB),
    ("#2048 anant-chaturdashi-2027: Rishi Panchami's template lastmod is bumped", _RPT, "{# lastmod: 2026-12-25 #}", "{# lastmod: 2026-12-26 #}", _INB),
    ("#2048 anant-chaturdashi-2027: Ganesh Chaturthi's page is given a link to this page", _GT, "{# lastmod:",
         "<a href=\"/learn/anant-chaturdashi-2027/\">Anant Chaturdashi</a>{# lastmod:", _INB),
    # --- the corpus and the reference lines the page rests on ---------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: the corpus gains a source for the festival", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Anant Chaturdashi is the vrat of Ananta Vishnu on Bhadrapada Shukla Chaturdashi.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 anant-chaturdashi-2027: the corpus Chaturdashi row changes", _K, "| 14th | 29th | Chaturdasi | Venus |", "| 14th | 29th | Chaturdasi | Mars |", _RULE),
    ("#2048 anant-chaturdashi-2027: the corpus Trayodashi row changes", _K, "| 13th | 28th | Trayodasi | Jupiter |", "| 13th | 28th | Trayodasi | Venus |", _RULE),
    ("#2048 anant-chaturdashi-2027: the corpus Purnima row is renamed", _K, "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |",
         "| 15th | — | Paurnami / Paurnimasya / Poornima | Saturn |", _RULE),
    ("#2048 anant-chaturdashi-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RULE),
    ("#2048 anant-chaturdashi-2027: the corpus tithi definition changes", _K, "changes by exactly 12°.\"", "changes by exactly 10°.\"", _RULE),
    # --- the hero ---------------------------------------------------------------------------------------------------------------------
    ("#2048 anant-chaturdashi-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Anant</text>", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero loses its tick", _H, _HERO_TICK, "", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero gains a second tick", _H, _HERO_TICK, _HERO_TICK + "    <path d=\"M230 70L230 250\"/>\n", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's tick is not vertical", _H, "M160 70L160 250", "M160 70L170 250", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's bar begins on the tick", _H, "<rect x=\"70\" y=\"150\"", "<rect x=\"158\" y=\"150\"", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's bar ends before the tick", _H, "width=\"180\" height=\"20\"", "width=\"60\" height=\"20\"", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's bar is a square", _H, "width=\"180\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's tick is no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's tick is thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's bar pokes out of the tick's span", _H, "<rect x=\"70\" y=\"150\"", "<rect x=\"70\" y=\"60\"", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "it states no\n     date, time or verdict.", "it states\n     nothing.", _HERO),
    ("#2048 anant-chaturdashi-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-ac27\">", "<title id=\"title-ac26\">", _HERO),
]
