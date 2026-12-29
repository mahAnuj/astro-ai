"""#2048 (slice 26): /learn/pitru-paksha-2027/ -- one date and one source (Thursday, 16 September 2027, Drik Panchang),
against Ashwina Krishna Pratipada, how the Pratipada is reckoned, that the sunrise rule gives the SAME Thursday IN NEW DELHI
(with the narrow Friday margin and the other-city disclosure), the purnimanta/amanta month naming, and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the registry
rows' dates and rule, the tithi's degree or ordinal changed, the sunrise tithis moved, the "in New Delhi" qualifier dropped,
the sunrise rule turned into a Drik rule or a verdict, the window words moved off the ephemeris, the narrow-margin sentence
dropped or turned into a city, the month paragraph turned into a "this site follows" claim, a closing day / shraddha /
aparahna / 16-day / Mahalaya / Purnima Shraddha injected into the closing callout, a 15, 17, 29 or 30 September date, a clock
time, the registry entry's FAQ and SEO and related slugs and hero, the LLM path opened, Anant Chaturdashi's `related` losing
this slug, the corpus given a source for the festival, the hero) and names the test in
tests/test_pitru_paksha_2027_claims.py that must go red. Written with the page so the gate is proven able to fail, not
assumed. The rows are the key rows per group; every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Sarva Pitru Amavasya
2027 file (2026_12_22_2048_mahalaya_amavasya_2027.py) owns that anchor now and this file's row ends at that slug instead (the
Anant Chaturdashi 2027 file made the same hand-over to this one, the same hand-over slices 17 to 26 made). This entry's
`related` tuple gained the mahalaya-amavasya-2027 inbound edge, so the related rows carry it. The festival_registry.py
rows only mutate the sandbox copy; the slice does not edit that file (#1764). The 105-article count in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate source
was added for this page (the dates are the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/pitru-paksha-2027.html"
_ACT = "src/astro_ai/templates/learn/anant-chaturdashi-2027.html"
_PDT = "src/astro_ai/templates/learn/pitru-dosh.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/pitru-paksha-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_pp_registry_row_the_weekdays_and_the_ephemeris_agree"
_TAB = "test_pp_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_pratipada_and_further_east_two_do"
_WIN = "test_pp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_pp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RULE = "test_pp_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik"
_DIG = "test_pp_only_16_september_2027_and_these_digits_are_printed"
_CNT = "test_pp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_pp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_pp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_pp_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_pp_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_pp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_pp_anant_chaturdashi_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip"
_HERO = "test_pp_the_hero_is_one_gold_tick_and_one_dark_bar_lying_wholly_across_it"
_COR = "test_pp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = ("<p>Pitru Paksha 2027 begins on <strong>Thursday, 16 September 2027 (Drik Panchang, New Delhi)</strong>, on Krishna "
       "Pratipada, the first tithi of the waning fortnight.")
_S1B = "This page gives the date, how it is reckoned, and which day the Pratipada belongs to.</p>"
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S3 = "<p>Pitru Paksha 2027 begins on <strong>Thursday, 16 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S5_P = "<p>The sunrise rule explained below gives the same Thursday in New Delhi.</p>\n\n"
_S6 = ("<p>Krishna Pratipada is the sixteenth tithi, the first of the waning, Krishna, fortnight, which runs from the "
       "sixteenth tithi to the thirtieth.")
_S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
        "degrees.</p>")
_M_P = ("<p>Drik Panchang prints the day as Ashwina, Krishna Pratipada. That is the purnimanta count, in which a month ends "
        "with the end of the waxing fortnight, so the waning fortnight takes the next month&rsquo;s name. The amanta count, "
        "which opens the month at the new moon, calls the same day Bhadrapada, Krishna Pratipada. The day is the same under "
        "both; only the month&rsquo;s name differs. This page uses the name Drik prints, Ashwina.</p>\n\n")
_S7 = "<p>A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
_S7C = "Thursday is the only day on which the Pratipada is running at sunrise in New Delhi.</p>"
_S8 = ("<p>This site&rsquo;s ephemeris reads the Pratipada as beginning in the early hours of Thursday, before sunrise, and "
       "ending early on Friday morning, about a quarter of an hour before Friday&rsquo;s sunrise in New Delhi, after a little "
       "over 25 hours.")
_S8C_P = ("<p>The margin at Friday&rsquo;s sunrise is narrow, and sunrise comes earlier in cities further east, so the answer "
          "for another city can differ; use the Panchang for your city.</p>\n\n")
_S9_P = ("<p>The Purnima, the last tithi of the waxing fortnight, is the one running at Wednesday&rsquo;s sunrise; it ends in "
         "the early hours of Thursday, so Wednesday does not carry the Krishna Pratipada by the sunrise rule.</p>\n\n")
_S9B_P = ("<p>The Pratipada also runs on into early Friday morning, before sunrise; for which day a tithi belongs to, this "
          "page uses the sunrise rule and no other.</p>\n\n")
_CLOSING_ANCHOR = "It does not say which hours of Thursday or of any other day suit any rite."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_TICK = "    <path d=\"M160 70L160 250\"/>\n"
_HERO_BAR = "  <rect x=\"70\" y=\"150\" width=\"180\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#151A3B\"/>"
_REG_D = "dates={2026: \"2026-09-27\", 2027: \"2027-09-16\", 2028: \"2028-09-04\"},"
_REG_RULE = "rule=\"Ashwina Krishna Pratipada (purnimanta), the tithi that opens the shraddha fortnight\","
_REG_OBS = "observance_window=\"aparahna, Pratipada prevailing\","
_MAH_D = "dates={2026: \"2026-10-10\", 2027: \"2027-09-29\", 2028: \"2028-09-18\"},"
_AC_REL = ("related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"rishi-panchami-2027\", \"pitru-paksha-2027\"),")
_PP_REL = ("related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"navratri-2027\", "
           "\"mahalaya-amavasya-2027\"),")
_FAQ1_A = ("the purnimanta naming, in which a month ends with the waxing fortnight; the amanta count calls the same day "
           "Bhadrapada, Krishna Pratipada, so the day is the same under both.")
_FAQ2_WIN = ("the Pratipada begins in the early hours of Thursday, before sunrise, and ends early on Friday morning, about a "
             "quarter of an hour before Friday's sunrise in New Delhi, after a little over 25 hours (computed here, not taken "
             "from Drik Panchang; another almanac may differ by a few minutes)")
_FAQ2_TITH = ("so exactly one New Delhi sunrise falls within it, Thursday's: the tithi at Wednesday's sunrise is Purnima, at "
              "Thursday's it is Pratipada, and at Friday's it is Dwitiya.")
_FAQ2_END = ("The margin at Friday's sunrise is narrow, and sunrise comes earlier in cities further east, so the answer for "
             "another city can differ; use the Panchang for your city.")
_FAQ3_A = ("It does not describe the fortnight, the rites kept in it, who they are for, how long it lasts, how its days are "
           "assigned, or its closing day, and it gives no clock time and no time window for any rite, because this site has "
           "no sourced statement of any of these.")
_PP_TAIL = ("        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
           "        slug=\"mahalaya-amavasya-2027\"")


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's hours sentence."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


MUTATIONS = [
    # --- the callout, the tip, the date paragraph -------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S1 moves the date to Friday 17 September", _T, _S1,
         _S1.replace("Thursday, 16 September", "Friday, 17 September"), _SENT),
    ("#2048 pitru-paksha-2027: S1 moves the date to Wednesday 15 September", _T, _S1,
         _S1.replace("Thursday, 16 September", "Wednesday, 15 September"), _SENT),
    ("#2048 pitru-paksha-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Thursday,", "Friday,"), _SENT),
    ("#2048 pitru-paksha-2027: S1 drops the source", _T, _S1, _S1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#2048 pitru-paksha-2027: S1 moves the tithi to the bright half", _T, _S1, _S1.replace("on Krishna Pratipada", "on Shukla Pratipada"), _SENT),
    ("#2048 pitru-paksha-2027: S1 moves the fortnight to the waxing half", _T, _S1, _S1.replace("waning fortnight", "waxing fortnight"), _SENT),
    ("#2048 pitru-paksha-2027: S1 says the fortnight ends on the date", _T, _S1, _S1.replace("begins on", "ends on"), _SENT),
    ("#2048 pitru-paksha-2027: S1B says which day the fortnight closes", _T, _S1B,
         _S1B.replace("which day the Pratipada belongs to", "which day the fortnight closes"), _SENT),
    ("#2048 pitru-paksha-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#2048 pitru-paksha-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LNK),
    ("#2048 pitru-paksha-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:06 IST.</p>", _DIG),
    ("#2048 pitru-paksha-2027: S3 moves the date to 17 September", _T, _S3, _S3.replace("Thursday, 16 September", "Friday, 17 September"), _SENT),
    ("#2048 pitru-paksha-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Thursday,", "Friday,"), _SENT),
    ("#2048 pitru-paksha-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#2048 pitru-paksha-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#2048 pitru-paksha-2027: S3 drops the festival name (the date gate can no longer attribute it)", _T, _S3,
         _S3.replace("Pitru Paksha 2027 begins on", "The fortnight begins on"), _SENT),
    ("#2048 pitru-paksha-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LNK),
    # --- S5: the sunrise rule agrees, in New Delhi ------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S5 drops the New Delhi qualifier", _T, _S5_P, _S5_P.replace(" in New Delhi", ""), _SENT),
    ("#2048 pitru-paksha-2027: S5 says the sunrise rule gives Thursday", _T, _S5_P,
         "<p>The sunrise rule gives Thursday in New Delhi.</p>\n\n", _RULE),
    ("#2048 pitru-paksha-2027: S5 points to Friday", _T, _S5_P, _S5_P.replace("the same Thursday", "the next day, Friday"), _SENT),
    ("#2048 pitru-paksha-2027: S5 is removed", _T, _S5_P, "", _SENT),
    # --- S6: the tithi, the degree, the ordinal --------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S6 calls Krishna Pratipada the fifteenth tithi", _T, "is the sixteenth tithi", "is the fifteenth tithi", _SENT),
    ("#2048 pitru-paksha-2027: S6 makes the fortnight the waxing half", _T, "the first of the waning, Krishna, fortnight",
         "the first of the waxing, Shukla, fortnight", _SENT),
    ("#2048 pitru-paksha-2027: S6 says the fortnight runs to the fifteenth", _T, "from the sixteenth tithi to the thirtieth",
         "from the sixteenth tithi to the fifteenth", _SENT),
    ("#2048 pitru-paksha-2027: S6B says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 pitru-paksha-2027: S6B measures the tithi between the Moon and the Ascendant", _T,
         "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 pitru-paksha-2027: S6 gives the ordinal in digits", _T, "is the sixteenth tithi", "is the 16th tithi", _DIG),
    # --- the month paragraph ----------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the month paragraph names Bhadrapada as Drik's month", _T, "Drik Panchang prints the day as Ashwina,",
         "Drik Panchang prints the day as Bhadrapada,", _SENT),
    ("#2048 pitru-paksha-2027: the month paragraph is removed", _T, _M_P, "", _SENT),
    ("#2048 pitru-paksha-2027: the month paragraph calls Drik's naming the amanta count", _T, "That is the purnimanta count",
         "That is the amanta count", _SENT),
    ("#2048 pitru-paksha-2027: the month paragraph gives the amanta count Ashwina", _T, "calls the same day Bhadrapada, Krishna Pratipada",
         "calls the same day Ashwina, Krishna Pratipada", _SENT),
    ("#2048 pitru-paksha-2027: the month paragraph says the day differs under the two counts", _T, "The day is the same under both; only the month&rsquo;s name differs.",
         "The day differs under the two counts.", _SENT),
    ("#2048 pitru-paksha-2027: the month paragraph says the site follows the amanta month", _T, "This page uses the name Drik prints, Ashwina.",
         "This site&rsquo;s calendar follows the amanta month.", _RULE),
    ("#2048 pitru-paksha-2027: the month paragraph quotes 'more important for spiritual matters'", _T, "This page uses the name Drik prints, Ashwina.",
         "This page uses the name Drik prints, Ashwina; the full-moon count is more important for spiritual matters.", _RULE),
    ("#2048 pitru-paksha-2027: the month paragraph keeps the same month name for the waning fortnight", _T,
         "so the waning fortnight takes the next month&rsquo;s name", "so the waning fortnight keeps the month&rsquo;s name", _SENT),
    # --- S7: the sunrise rule and the New Delhi sunrises --------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S7 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 pitru-paksha-2027: S7 says a tithi never spans two days", _T, "and a tithi can span two civil days", "and a tithi never spans two civil days", _SENT),
    ("#2048 pitru-paksha-2027: S7B puts Pratipada at Wednesday's sunrise", _T, "at Wednesday&rsquo;s sunrise is Purnima", "at Wednesday&rsquo;s sunrise is Pratipada", _SENT),
    ("#2048 pitru-paksha-2027: S7B puts Dwitiya at Thursday's sunrise", _T, "at Thursday&rsquo;s sunrise it is Pratipada", "at Thursday&rsquo;s sunrise it is Dwitiya", _SENT),
    ("#2048 pitru-paksha-2027: S7B puts Pratipada at Friday's sunrise (the Kolkata value, said for New Delhi)", _T,
         "at Friday&rsquo;s sunrise it is Dwitiya", "at Friday&rsquo;s sunrise it is Pratipada", _SENT),
    ("#2048 pitru-paksha-2027: S7B names Amavasya for Friday", _T, "it is Dwitiya", "it is Amavasya", _SENT),
    ("#2048 pitru-paksha-2027: S7B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 pitru-paksha-2027: S7C gives the first sunrise instead of the only one", _T, "Thursday is the only day", "Thursday is the first day", _SENT),
    ("#2048 pitru-paksha-2027: S7C drops the New Delhi qualifier", _T, _S7C, _S7C.replace(" in New Delhi.", "."), _SENT),
    ("#2048 pitru-paksha-2027: S7C says Friday is also a day the Pratipada runs at sunrise", _T, _S7C,
         _S7C.replace("Thursday is the only day", "Thursday and Friday are the days"), _SENT),
    ("#2048 pitru-paksha-2027: S7 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 pitru-paksha-2027: S9B gives Drik a rule", _T, "this page uses the sunrise rule and no other.", "Drik Panchang applies the sunrise rule.", _BAN),
    ("#2048 pitru-paksha-2027: S9B drops the sunrise-rule-only disclosure", _T, _S9B_P, "", _SENT),
    ("#2048 pitru-paksha-2027: S9B drops 'and no other'", _T, "this page uses the sunrise rule and no other.", "this page uses the sunrise rule.", _SENT),
    # --- S8: the window words ----------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S8 moves the start to Thursday morning", _T, "beginning in the early hours of Thursday, before sunrise",
         "beginning on Thursday morning, after sunrise", _SENT),
    ("#2048 pitru-paksha-2027: S8 moves the start to Wednesday", _T, "early hours of Thursday, before sunrise, and", "early hours of Wednesday, before sunrise, and", _SENT),
    ("#2048 pitru-paksha-2027: S8 moves the end to Friday afternoon", _T, "ending early on Friday morning, about a quarter of an hour before Friday&rsquo;s sunrise in New Delhi",
         "ending on Friday afternoon, after Friday&rsquo;s sunrise in New Delhi", _SENT),
    ("#2048 pitru-paksha-2027: S8 moves the end to Saturday", _T, "ending early on Friday morning", "ending early on Saturday morning", _SENT),
    ("#2048 pitru-paksha-2027: S8 says a little over 30 hours", _T, "after a little over 25 hours", "after a little over 30 hours", _DIG),
    ("#2048 pitru-paksha-2027: S8 says nearly 24 hours", _T, "after a little over 25 hours", "after nearly 24 hours", _SENT),
    ("#2048 pitru-paksha-2027: S8 prints the start as a clock time", _T, "beginning in the early hours of Thursday, before sunrise", "beginning at 04:33 on Thursday", _DIG),
    ("#2048 pitru-paksha-2027: S8 says aparahna", _T, "beginning in the early hours of Thursday, before sunrise", "beginning in the Thursday aparahna", _BAN),
    ("#2048 pitru-paksha-2027: S8 says the end is two hours before Friday's sunrise", _T, "about a quarter of an hour before Friday&rsquo;s sunrise",
         "about two hours before Friday&rsquo;s sunrise", _SENT),
    ("#2048 pitru-paksha-2027: S8 says the end is after Friday's sunrise", _T, "about a quarter of an hour before Friday&rsquo;s sunrise",
         "about a quarter of an hour after Friday&rsquo;s sunrise", _SENT),
    ("#2048 pitru-paksha-2027: S8 drops the New Delhi qualifier on the end", _T, "Friday&rsquo;s sunrise in New Delhi, after a little", "Friday&rsquo;s sunrise, after a little", _SENT),
    ("#2048 pitru-paksha-2027: S8B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#2048 pitru-paksha-2027: S8B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 pitru-paksha-2027: S8B says another almanac may differ by an hour", _T, "may differ by a few minutes.", "may differ by an hour.", _SENT),
    ("#2048 pitru-paksha-2027: S8 is merged into the S7 paragraph", _T, "in New Delhi.</p>\n\n<p>This site&rsquo;s ephemeris",
         "in New Delhi. This site&rsquo;s ephemeris", _SENT),
    # --- S8C: the narrow margin and the other-city disclosure ---------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S8C, the narrow-margin sentence, is removed", _T, _S8C_P, "", _SENT),
    ("#2048 pitru-paksha-2027: S8C calls the margin wide", _T, "The margin at Friday&rsquo;s sunrise is narrow", "The margin at Friday&rsquo;s sunrise is wide", _SENT),
    ("#2048 pitru-paksha-2027: S8C says sunrise comes earlier further west", _T, "cities further east", "cities further west", _SENT),
    ("#2048 pitru-paksha-2027: S8C says the answer is the same in another city", _T, "so the answer for another city can differ", "so the answer for another city is the same", _SENT),
    ("#2048 pitru-paksha-2027: S8C names Kolkata", _T, "cities further east, so", "cities further east, such as Kolkata, so", _BAN),
    ("#2048 pitru-paksha-2027: S8C drops the Panchang pointer", _T, "; use the Panchang for your city.", ".", _SENT),
    # --- S9: the Purnima -----------------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: S9 names Amavasya for the tithi at Wednesday's sunrise", _T, "The Purnima, the last tithi of the waxing fortnight,",
         "The Amavasya, the last tithi of the waning fortnight,", _SENT),
    ("#2048 pitru-paksha-2027: S9 says Wednesday carries the Krishna Pratipada", _T, "so Wednesday does not carry the Krishna Pratipada",
         "so Wednesday carries the Krishna Pratipada", _SENT),
    ("#2048 pitru-paksha-2027: S9 says the Purnima ends on Wednesday evening", _T, "it ends in the early hours of Thursday", "it ends on Wednesday evening", _SENT),
    ("#2048 pitru-paksha-2027: S9 is removed", _T, _S9_P, "", _SENT),
    # --- banned content injected into the closing callout --------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the closing callout adds shraddha and tarpan", _T, *_add("Tarpan is offered for the shraddha.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds sesame and kusha grass", _T, *_add("Black sesame and kusha grass are used.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds the crow, the cow and the dog", _T, *_add("A portion is set aside for the crow, the cow and the dog.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds facing south and Gaya", _T, *_add("It is offered facing south, at Gaya.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds Brahmins and feeding", _T, *_add("Brahmins are fed.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds ancestors", _T, *_add("It is the time for remembering the ancestors.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds mourning and obligation", _T, *_add("The tone is obligation, not mourning.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds Mahalaya", _T, *_add("It closes with Mahalaya.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds Sarva Pitru Amavasya with a date", _T, *_add("Sarva Pitru Amavasya is on 29 September.", _DIG)),
    ("#2048 pitru-paksha-2027: the closing callout adds the closing day by the sunrise rule", _T, *_add("By the sunrise rule the closing day is 30 September.", _DIG)),
    ("#2048 pitru-paksha-2027: the closing callout adds Purnima Shraddha and 'a day earlier'", _T, *_add("It is often said to begin a day earlier, on Purnima Shraddha.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds Ashwina Begins", _T, *_add("Drik Panchang also lists Ashwina Begins.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds aparahna", _T, *_add("The window is aparahna.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds the afternoon", _T, *_add("The rites are kept in the afternoon.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds a 16-day length", _T, *_add("It is a 16-day period.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds a 15-day length", _T, *_add("It is a 15-day period.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds a marriage verdict", _T, *_add("No marriage or griha pravesh in these days.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds onion and garlic", _T, *_add("Many avoid onion and garlic.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds hair and nails", _T, *_add("Hair and nails are not cut.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds Navratri", _T, *_add("Navratri follows it.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Pratipada is not auspicious.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 04:33 IST.", _DIG)),
    ("#2048 pitru-paksha-2027: the closing callout adds another year", _T, *_add("In 2028 it begins on 4 September.", _DIG)),
    ("#2048 pitru-paksha-2027: the closing callout adds 'always'", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout gives Drik a rule", _T, *_add("Drik Panchang follows the sunrise rule.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout dates the Friday", _T, *_add("Friday is 17 September.", _DIG)),
    ("#2048 pitru-paksha-2027: the closing callout adds Pitru Dosh", _T, *_add("Pitru Dosh is a separate matter.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout says which tithi is for which ancestor", _T, *_add("Each ancestor has a tithi.", _BAN)),
    ("#2048 pitru-paksha-2027: the closing callout names Pitru Paksha a third time", _T, *_add("Pitru Paksha is the fortnight.", _CNT)),
    ("#2048 pitru-paksha-2027: the closing callout drops its closing-day sentence", _T,
         "It does not describe the fortnight, the rites kept in it, who they are for, how long it lasts, how its days are assigned, or its closing day. ",
         "", _SENT),
    ("#2048 pitru-paksha-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 pitru-paksha-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 pitru-paksha-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/navratri-2027/\">Navratri</a>.</p>", _LNK),
    ("#2048 pitru-paksha-2027: the closing callout links the pitru-dosh page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/pitru-dosh/\">Pitru Dosh</a>.</p>", _LNK),
    ("#2048 pitru-paksha-2027: the date-source stamp comment is removed", _T,
         "(geoname-id 1261481), IST, re-fetched 2026-12-21 by\n   backend-engineer", "IST, by\n   someone", _SENT),
    ("#2048 pitru-paksha-2027: the HTTP 404 note on the festival page is removed", _T,
         "returned HTTP 404 (\"Not Found!\"), so\n   Drik's OWN rule for the day was NOT read and this page claims none for Drik",
         "returned HTTP 200, so\n   Drik's rule was read", _SENT),
    ("#2048 pitru-paksha-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-21 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry rows --------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the festival registry row's date moves to 17 September", _FR, _REG_D,
         _REG_D.replace("2027-09-16", "2027-09-17"), _ROW),
    ("#2048 pitru-paksha-2027: the festival registry row's date moves to 17 September (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-09-16", "2027-09-17"), _TAB),
    ("#2048 pitru-paksha-2027: the festival registry row's date moves to 15 September (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-09-16", "2027-09-15"), _WIN),
    ("#2048 pitru-paksha-2027: the festival registry row's rule is no longer Krishna Pratipada", _FR, _REG_RULE,
         _REG_RULE.replace("Krishna Pratipada", "Shukla Purnima"), _ROW),
    ("#2048 pitru-paksha-2027: the festival registry row's rule is no longer purnimanta", _FR, _REG_RULE,
         _REG_RULE.replace("(purnimanta)", "(amanta)"), _ROW),
    ("#2048 pitru-paksha-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         "observance_window=\"sunrise\",", _ROW),
    ("#2048 pitru-paksha-2027: the Mahalaya registry row's 2027 date moves (the closing-day datum)", _FR, _MAH_D,
         _MAH_D.replace("2027-09-29", "2027-09-30"), _ROW),
    ("#2048 pitru-paksha-2027: the Mahalaya registry row's 2026 date moves (the 14-civil-day datum)", _FR, _MAH_D,
         _MAH_D.replace("2026-10-10", "2026-10-11"), _ROW),
    ("#2048 pitru-paksha-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"pitru-paksha\",\n        name_en=\"Pitru Paksha (begins)\",",
         "        slug=\"pitru\",\n        name_en=\"Pitru Paksha (begins)\",", _INB),
    # --- the registry entry --------------------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 1 moves the date to 17 September", _R,
         "Pitru Paksha 2027 begins on Thursday, 16 September 2027, as listed by Drik Panchang for New Delhi",
         "Pitru Paksha 2027 begins on Friday, 17 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 1 swaps the two counts", _R, _FAQ1_A,
         _FAQ1_A.replace("the purnimanta naming", "the amanta naming"), _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 1 says the day differs under the counts", _R, _FAQ1_A,
         _FAQ1_A.replace("so the day is the same under both", "so the day differs"), _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 1 says the site follows the amanta count", _R, _FAQ1_A,
         _FAQ1_A + " This site's calendar follows the amanta count.", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 1 pastes the registry's tarpan copy", _R, _FAQ1_A,
         _FAQ1_A + " Tarpan with water, black sesame and kusha grass is offered facing south.", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 moves the start to Thursday morning", _R,
         "Pratipada begins in the early hours of Thursday, before sunrise, and ends", "Pratipada begins on Thursday morning, after sunrise, and ends", _WIN),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 moves the end to Friday afternoon", _R,
         "ends early on Friday morning, about a quarter of an hour before Friday's sunrise in New Delhi, after a little over 25 hours",
         "ends on Friday afternoon, after a little over 25 hours", _WIN),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 drops the disclosure", _R,
         "after a little over 25 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)",
         "after a little over 25 hours", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 puts Pratipada at Friday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("at Friday's it is Dwitiya", "at Friday's it is Pratipada"), _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 drops New Delhi from the sunrise count", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("exactly one New Delhi sunrise", "exactly one sunrise"), _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 drops the narrow-margin sentence", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 gives Drik a rule", _R,
         "That gives the same Thursday that Drik Panchang lists.", "Drik Panchang applies the sunrise rule.", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 2 dates the Friday", _R, "ends early on Friday morning, about",
         "ends early on Friday 17 September morning, about", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_A,
         _FAQ3_A.replace("It does not describe the fortnight, the rites kept in it", "It describes the fortnight and the rites kept in it"), _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's FAQ 3 question changes", _R,
         "\"q\": \"What does this page not give?\",\n                \"a\": \"It does not describe the fortnight",
         "\"q\": \"What does this page leave out?\",\n                \"a\": \"It does not describe the fortnight", _FAQ),
    ("#2048 pitru-paksha-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Pitru Paksha 2027 begins on Thursday, 16 September (Drik", "seo_description=\"Pitru Paksha 2027 begins on Friday, 17 September (Drik", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Pitru Paksha 2027: Date, 16 September\",",
         "seo_title=\"Pitru Paksha 2027: Date, 17 September\",", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's title claims the shraddha", _R,
         "title=\"Pitru Paksha 2027: Date and How It Is Reckoned\",", "title=\"Pitru Paksha 2027: Date and the Shraddha Days\",", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's title grows past 60 characters", _R,
         "title=\"Pitru Paksha 2027: Date and How It Is Reckoned\",",
         "title=\"Pitru Paksha 2027: Date and How It Is Reckoned by Almanacs and Panchangs\",", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's summary gains a rite time", _R,
         "with no clock time and no window for any rite.\",\n        seo_title=\"Pitru",
         "with the rite at 04:33 IST.\",\n        seo_title=\"Pitru", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's related slugs gain the pitru-dosh page", _R,
         _PP_REL,
         "related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"navratri-2027\", \"mahalaya-amavasya-2027\", \"pitru-dosh\"),", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's related slugs lose Navratri", _R,
         _PP_REL,
         "related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"mahalaya-amavasya-2027\"),", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/pitru-paksha-2027/hero.svg\",",
         "hero_image=\"/static/learn/dussehra-2027/hero.svg\",", _HYG),
    ("#2048 pitru-paksha-2027: the registry entry opens the LLM path with a summary", _R, _PP_TAIL,
         "        llm_summary=\"Keypoints:\\n• Pitru Paksha 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"mahalaya-amavasya-2027\"", _HYG),
    ("#2048 pitru-paksha-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Anant Chaturdashi's page, the sitemap, the index and the festivals card ----------------------------
    ("#2048 pitru-paksha-2027: Anant Chaturdashi's related slugs lose pitru-paksha-2027", _R, _AC_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"rishi-panchami-2027\"),", _INB),
    ("#2048 pitru-paksha-2027: Anant Chaturdashi's related slugs gain pitru-paksha-2027 twice", _R, _AC_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"rishi-panchami-2027\", \"pitru-paksha-2027\", \"pitru-paksha-2027\"),", _INB),
    ("#2048 pitru-paksha-2027: Anant Chaturdashi's template is given a body link to Pitru Paksha", _ACT,
         "see the <a href=\"/festivals\">festivals page</a>.</p>",
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/pitru-paksha-2027/\">Pitru Paksha 2027</a>.</p>", _INB),
    ("#2048 pitru-paksha-2027: Anant Chaturdashi's template lastmod is bumped", _ACT, "{# lastmod: 2026-12-25 #}", "{# lastmod: 2026-12-26 #}", _INB),
    ("#2048 pitru-paksha-2027: the pitru-dosh page is given a link to this page", _PDT, "{# lastmod:",
         "<a href=\"/learn/pitru-paksha-2027/\">Pitru Paksha 2027</a>{# lastmod:", _INB),
    # --- the corpus and the reference lines the page rests on ---------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the corpus gains a source for the festival", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Pitru Paksha is the shraddha fortnight of Ashwina Krishna Pratipada.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 pitru-paksha-2027: the corpus Pratipada row changes", _K, "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |",
         "| 1st | 15th | Pratipat / Pratipada / Padyami | Sun |", _RULE),
    ("#2048 pitru-paksha-2027: the corpus Krishna column header changes", _K, "| Shukla | Krishna | Name (Rao's spellings) | Lord |",
         "| Krishna | Shukla | Name (Rao's spellings) | Lord |", _RULE),
    ("#2048 pitru-paksha-2027: the corpus Purnima row is renamed", _K, "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |",
         "| 15th | — | Paurnami / Paurnimasya / Poornima | Saturn |", _RULE),
    ("#2048 pitru-paksha-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RULE),
    ("#2048 pitru-paksha-2027: the corpus tithi definition changes", _K, "changes by exactly 12°.\"", "changes by exactly 10°.\"", _RULE),
    ("#2048 pitru-paksha-2027: the corpus paksha line changes", _K, "paksha is waning, Moon ahead by 180°–360°.",
         "paksha is waxing, Moon ahead by 180°–360°.", _RULE),
    ("#2048 pitru-paksha-2027: the corpus amanta line changes", _K, "> AMANTA, new months starts just after AMAVASYA.",
         "> AMANTA, new months starts just after PURNIMA.", _RULE),
    ("#2048 pitru-paksha-2027: the corpus gains a Mahalaya line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Mahalaya is the new moon of Ashwina.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    # --- the hero ---------------------------------------------------------------------------------------------------------------------
    ("#2048 pitru-paksha-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C99A3E\"/>", _HERO),
    ("#2048 pitru-paksha-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Pitru</text>", _HERO),
    ("#2048 pitru-paksha-2027: the hero loses its tick", _H, _HERO_TICK, "", _HERO),
    ("#2048 pitru-paksha-2027: the hero gains a second tick", _H, _HERO_TICK, _HERO_TICK + "    <path d=\"M230 70L230 250\"/>\n", _HERO),
    ("#2048 pitru-paksha-2027: the hero's tick is not vertical", _H, "M160 70L160 250", "M160 70L170 250", _HERO),
    ("#2048 pitru-paksha-2027: the hero's bar begins on the tick", _H, "<rect x=\"70\" y=\"150\"", "<rect x=\"158\" y=\"150\"", _HERO),
    ("#2048 pitru-paksha-2027: the hero's bar ends before the tick", _H, "width=\"180\" height=\"20\"", "width=\"60\" height=\"20\"", _HERO),
    ("#2048 pitru-paksha-2027: the hero's bar is a square", _H, "width=\"180\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#2048 pitru-paksha-2027: the hero's tick is no longer gold", _H, "stroke=\"#C99A3E\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#2048 pitru-paksha-2027: the hero's bar is gold, not dark", _H, "fill=\"#151A3B\"/>", "fill=\"#C99A3E\"/>", _HERO),
    ("#2048 pitru-paksha-2027: the hero's tick is thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#2048 pitru-paksha-2027: the hero's bar pokes out of the tick's span", _H, "<rect x=\"70\" y=\"150\"", "<rect x=\"70\" y=\"60\"", _HERO),
    ("#2048 pitru-paksha-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "it states no\n     date, time or verdict.", "it states\n     nothing.", _HERO),
    ("#2048 pitru-paksha-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-pp27\">", "<title id=\"title-pp26\">", _HERO),
]
