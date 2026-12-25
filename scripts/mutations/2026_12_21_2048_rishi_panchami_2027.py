"""#2048 (slice 24): /learn/rishi-panchami-2027/ -- one date and one source (Saturday, 4 September 2027, Drik Panchang),
against Bhadrapada Shukla Panchami, how the Panchami is reckoned, why the sunrise rule points to the day after it
(Sunday), the amanta/purnimanta convention, Ganesh Chaturthi named once as a second Drik listing, and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the
registry rows' dates and rule, the tithi's degree or the Shukla count or the ordinal changed, the sunrise tithis moved,
the sunrise rule turned into a Drik rule or into a rule of the page's own, the window words moved off the ephemeris, the
Sunday dated, a midday claim or a clock time or a count of days after Ganesh Chaturthi injected, the disclosure dropped,
banned content injected into the closing callout (the Sapta Rishi, a fast, a bath, Nepal, Hartalika, Nag Panchami,
madhyahna), the registry entry's FAQ and SEO and related slugs and hero, the LLM path opened, Hartalika Teej's `related`
losing this slug, the corpus given a source for the festival, the hero) and names the test in
tests/test_rishi_panchami_2027_claims.py that must go red. Written with the page so the gate is proven able to fail, not
assumed. The rows are the key rows per group; every test in the claims file is named by at least one.

This entry is no longer the last Article (Anant Chaturdashi 2027 is), so the LLM-path row now ends at that slug and the
`def all_articles` anchor passed to scripts/mutations/2026_12_21_2048_anant_chaturdashi_2027.py (the same hand-over slices 17
to 24 made). The
festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file (#1764). The 103-article count in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate
source was added for this page (the dates are the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/rishi-panchami-2027.html"
_HT = "src/astro_ai/templates/learn/hartalika-teej-2027.html"
_GT = "src/astro_ai/templates/learn/ganesh-chaturthi-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/rishi-panchami-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_rp_registry_row_the_weekdays_and_the_ephemeris_agree"
_TAB = "test_rp_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_panchami"
_WIN = "test_rp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_rp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RULE = "test_rp_the_page_attributes_the_date_to_drik_claims_no_rule_and_makes_no_midday_claim"
_DIG = "test_rp_only_4_september_2027_and_these_digits_are_printed"
_CNT = "test_rp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_rp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_rp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_rp_faqs_state_the_date_the_sunday_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_rp_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_rp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_rp_hartalika_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip"
_HERO = "test_rp_the_hero_is_two_gold_ticks_and_one_dark_bar_that_begins_between_them_and_ends_past_the_second"
_COR = "test_rp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = ("<p>Drik Panchang lists Rishi Panchami for New Delhi on <strong>Saturday, 4 September 2027</strong>, against "
       "Bhadrapada Shukla Panchami.")
_S1B = "This page gives the date, how it is reckoned, and why the sunrise rule points to the day after it.</p>"
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S3 = "<p>Rishi Panchami is on <strong>Saturday, 4 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S4_P = "<p>Drik Panchang lists it on this day and does not list it on the Sunday.</p>\n\n"
_S5_P = ("<p>The sunrise rule explained below points to the next day, so this page cites Drik Panchang for this date and "
         "states no rule of its own.</p>\n\n")
_S6_P = ("<p>A tithi is one 12 degree step in the angle between the Moon and the Sun. The tithis 1 to 15 make the Shukla, "
         "or bright, half of the month, and Panchami is the 5th.</p>\n\n")
_S7 = "<p>A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
_S7B = ("By that rule the tithi at Saturday&rsquo;s sunrise is Chaturthi, at Sunday&rsquo;s sunrise it is Panchami, and at "
        "Monday&rsquo;s sunrise it is Shashti.</p>")
_S8 = ("<p>This site&rsquo;s ephemeris reads the Panchami as beginning a little after noon on Saturday and ending late on "
       "Sunday morning, after nearly 23 hours.")
_S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes.</p>"
_S9 = ("<p>So exactly one sunrise falls within the Panchami, Sunday&rsquo;s, and counting the tithi that is running at "
       "sunrise gives it to Sunday, the day after the date Drik Panchang lists.")
_S9B = ("This page does not choose between the two days by a rule of its own, and does not say what rule Drik Panchang "
        "applies.</p>")
_S10_P = "<p>Drik Panchang also lists Ganesh Chaturthi on Saturday, 4 September 2027.</p>\n\n"
_S11 = ("<p>This site&rsquo;s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
        "other way, purnimanta, in which a month ends with the end of the waxing fortnight. On this site&rsquo;s reading of the two "
        "month-end conventions, the waxing fortnight carries the same month name under both counts, so Bhadrapada Shukla Panchami is the same day under either; this page "
        "follows the amanta count.</p>\n\n")
_STORY = "It tells no story of the day."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_TICK = "    <path d=\"M90 70L90 250\"/>\n"
_HERO_BAR = "  <rect x=\"150\" y=\"150\" width=\"110\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG = ("dates={2026: \"2026-09-15\", 2027: \"2027-09-04\", 2028: \"2028-08-24\"},\n"
        "        rule=\"Bhadrapada Shukla Panchami\",\n"
        "        observance_window=\"madhyahna\",")
_GREG = ("dates={2026: \"2026-09-14\", 2027: \"2027-09-04\", 2028: \"2028-08-23\"},\n"
         "        rule=\"Bhadrapada Shukla Chaturthi\",")
_HT_REL = ("related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\", "
           "\"rishi-panchami-2027\"),")
_RP_REL = ("related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\", "
          "\"anant-chaturdashi-2027\"),")
_FAQ1 = "against Bhadrapada Shukla Panchami. Drik Panchang lists it on this day and does not list it on the Sunday. This site's"
_FAQ2_WIN = ("the Panchami begins a little after noon on Saturday and ends late on Sunday morning, after nearly 23 hours "
             "(computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)")
_FAQ2_TITH = ("the tithi at Saturday's sunrise is Chaturthi, at Sunday's it is Panchami, and at Monday's it is Shashti.")
_FAQ3_A = ("tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement "
           "of any of these. The date is Drik Panchang's for New Delhi, and the Panchami")
_RP_TAIL = ("        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"anant-chaturdashi-2027\"")


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + tail, test


MUTATIONS = [
    # --- the callout, the tip, the date paragraph -------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: S1 moves the date to Sunday 5 September", _T, _S1,
         _S1.replace("Saturday, 4 September", "Sunday, 5 September"), _SENT),
    ("#2048 rishi-panchami-2027: S1 moves the date to Friday 3 September", _T, _S1,
         _S1.replace("Saturday, 4 September", "Friday, 3 September"), _SENT),
    ("#2048 rishi-panchami-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Saturday,", "Sunday,"), _SENT),
    ("#2048 rishi-panchami-2027: S1 drops the source", _T, _S1, _S1.replace("Drik Panchang lists", "This site lists"), _SENT),
    ("#2048 rishi-panchami-2027: S1 drops the city", _T, _S1, _S1.replace(" for New Delhi", ""), _SENT),
    ("#2048 rishi-panchami-2027: S1 moves the tithi to Chaturthi", _T, _S1, _S1.replace("Shukla Panchami", "Shukla Chaturthi"), _SENT),
    ("#2048 rishi-panchami-2027: S1 moves the fortnight to Krishna", _T, _S1, _S1.replace("Shukla Panchami", "Krishna Panchami"), _SENT),
    ("#2048 rishi-panchami-2027: S1 moves the month to Shravana", _T, _S1, _S1.replace("Bhadrapada", "Shravana"), _SENT),
    ("#2048 rishi-panchami-2027: S1B says the sunrise rule points to the same day", _T, _S1B,
         _S1B.replace("points to the day after it", "points to the same day"), _SENT),
    ("#2048 rishi-panchami-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#2048 rishi-panchami-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LNK),
    ("#2048 rishi-panchami-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:00 IST.</p>", _DIG),
    ("#2048 rishi-panchami-2027: S3 moves the date to 5 September", _T, _S3, _S3.replace("Saturday, 4 September", "Sunday, 5 September"), _SENT),
    ("#2048 rishi-panchami-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Saturday,", "Sunday,"), _SENT),
    ("#2048 rishi-panchami-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#2048 rishi-panchami-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#2048 rishi-panchami-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LNK),
    # --- S4 and S5: Drik's two listings and the page's no-rule stance ---------------------------------------------------
    ("#2048 rishi-panchami-2027: S4 says Drik lists it on the Sunday too", _T, _S4_P, _S4_P.replace("does not list it on", "also lists it on"), _SENT),
    ("#2048 rishi-panchami-2027: S4 is removed", _T, _S4_P, "", _SENT),
    ("#2048 rishi-panchami-2027: S5 gives the page a rule of its own", _T, "states no rule of its own.", "gives Saturday by the sunrise rule.", _RULE),
    ("#2048 rishi-panchami-2027: S5 says the rule points to the same day", _T, "points to the next day, so", "points to the same day, so", _SENT),
    ("#2048 rishi-panchami-2027: S5 is removed", _T, _S5_P, "", _SENT),
    # --- S6: the tithi, the degree, the Shukla count, the ordinal -----------------------------------------------------------
    ("#2048 rishi-panchami-2027: S6 says a tithi is 10 degrees", _T, "one 12 degree step", "one 10 degree step", _DIG),
    ("#2048 rishi-panchami-2027: S6 measures the tithi between the Moon and the Ascendant", _T,
         "between the Moon and the Sun. The tithis", "between the Moon and the Ascendant. The tithis", _SENT),
    ("#2048 rishi-panchami-2027: S6 makes tithis 1 to 15 the Krishna half", _T, "make the Shukla, or bright, half", "make the Krishna, or dark, half", _SENT),
    ("#2048 rishi-panchami-2027: S6 says tithis 1 to 14", _T, "The tithis 1 to 15 make", "The tithis 1 to 14 make", _DIG),
    ("#2048 rishi-panchami-2027: S6 calls Panchami the 6th", _T, "and Panchami is the 5th.", "and Panchami is the 6th.", _DIG),
    ("#2048 rishi-panchami-2027: S6 is removed", _T, _S6_P, "", _SENT),
    # --- S7 and S9: the sunrise rule and the one sunrise ----------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: S7 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 rishi-panchami-2027: S7 says a tithi never spans two days", _T, "and a tithi can span two civil days", "and a tithi never spans two civil days", _SENT),
    ("#2048 rishi-panchami-2027: S7B puts Panchami at Saturday's sunrise", _T, "at Saturday&rsquo;s sunrise is Chaturthi", "at Saturday&rsquo;s sunrise is Panchami", _SENT),
    ("#2048 rishi-panchami-2027: S7B puts Chaturthi at Sunday's sunrise", _T, "at Sunday&rsquo;s sunrise it is Panchami", "at Sunday&rsquo;s sunrise it is Chaturthi", _SENT),
    ("#2048 rishi-panchami-2027: S7B puts Panchami at Monday's sunrise", _T, "at Monday&rsquo;s sunrise it is Shashti", "at Monday&rsquo;s sunrise it is Panchami", _SENT),
    ("#2048 rishi-panchami-2027: S7B names Saptami for Monday", _T, "it is Shashti", "it is Saptami", _SENT),
    ("#2048 rishi-panchami-2027: S9 gives the first sunrise instead of the only one", _T, "exactly one sunrise falls", "the first sunrise falls", _SENT),
    ("#2048 rishi-panchami-2027: S9 gives the Panchami to Saturday", _T, "gives it to Sunday, the day after", "gives it to Saturday, the day after", _SENT),
    ("#2048 rishi-panchami-2027: S9 generalises to every year", _T, "the day after the date Drik Panchang lists.",
         "the day after the date Drik Panchang lists, every year.", _BAN),
    ("#2048 rishi-panchami-2027: S9B gives Drik a rule", _T, "and does not say what rule Drik Panchang applies.",
         "and says Drik Panchang applies the sunrise rule.", _BAN),
    ("#2048 rishi-panchami-2027: S9B drops the no-rule-of-its-own clause", _T, "by a rule of its own, and does not say", "by Drik Panchang, and does not say", _SENT),
    ("#2048 rishi-panchami-2027: S9 says the sunrise rule gives Saturday", _T, _S9, _S9.replace("gives it to Sunday", "gives Saturday by the sunrise rule"), _RULE),
    # --- S8: the window words ---------------------------------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: S8 moves the start to Saturday morning", _T, "beginning a little after noon on Saturday",
         "beginning on Saturday morning, after sunrise", _SENT),
    ("#2048 rishi-panchami-2027: S8 moves the start to Friday", _T, "beginning a little after noon on Saturday", "beginning a little after noon on Friday", _SENT),
    ("#2048 rishi-panchami-2027: S8 moves the end to Sunday afternoon", _T, "ending late on Sunday morning", "ending on Sunday afternoon", _SENT),
    ("#2048 rishi-panchami-2027: S8 moves the end to Monday", _T, "ending late on Sunday morning", "ending late on Monday morning", _SENT),
    ("#2048 rishi-panchami-2027: S8 says nearly 24 hours", _T, "after nearly 23 hours", "after nearly 24 hours", _SENT),
    ("#2048 rishi-panchami-2027: S8 says about 30 hours", _T, "after nearly 23 hours", "after about 30 hours", _DIG),
    ("#2048 rishi-panchami-2027: S8 prints the start as a clock time", _T, "beginning a little after noon on Saturday", "beginning on Saturday at 12:26", _DIG),
    ("#2048 rishi-panchami-2027: S8 says madhyahna", _T, "beginning a little after noon on Saturday", "beginning in the Saturday madhyahna", _BAN),
    ("#2048 rishi-panchami-2027: S8B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#2048 rishi-panchami-2027: S8B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 rishi-panchami-2027: S8B says another almanac may differ by an hour", _T, "may differ by a few minutes.", "may differ by an hour.", _SENT),
    # --- S10 and S11 -------------------------------------------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: S10 moves Ganesh Chaturthi to Sunday", _T, _S10_P, _S10_P.replace("Saturday, 4 September", "Sunday, 5 September"), _DIG),
    ("#2048 rishi-panchami-2027: S10 moves Ganesh Chaturthi to Friday", _T, _S10_P, _S10_P.replace("Saturday, 4 September", "Friday, 3 September"), _SENT),
    ("#2048 rishi-panchami-2027: S10 drops the Drik attribution", _T, _S10_P, _S10_P.replace("Drik Panchang also lists", "This site also lists"), _SENT),
    ("#2048 rishi-panchami-2027: S10 is removed", _T, _S10_P, "", _SENT),
    ("#2048 rishi-panchami-2027: the closing callout says Rishi Panchami is two days after Ganesh Chaturthi", _T,
         *_add("Rishi Panchami is two days after Ganesh Chaturthi.", _BAN)),
    ("#2048 rishi-panchami-2027: S10 gains a day-count relation to Ganesh Chaturthi", _T, "lists Ganesh Chaturthi on Saturday, 4 September 2027.",
         "lists Ganesh Chaturthi on Saturday, 4 September 2027, the day after Ganesh Chaturthi.", _RULE),
    ("#2048 rishi-panchami-2027: S11 says the month is Ashwina", _T, "so Bhadrapada Shukla Panchami is the same day", "so Ashwina Shukla Panchami is the same day", _SENT),
    ("#2048 rishi-panchami-2027: S11 is removed", _T, _S11, "", _SENT),
    ("#2048 rishi-panchami-2027: S8 is merged into the S7 paragraph", _T, "sunrise it is Shashti.</p>\n\n<p>This site&rsquo;s ephemeris",
         "sunrise it is Shashti. This site&rsquo;s ephemeris", _SENT),
    # --- banned content injected into the closing callout --------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: the closing callout adds the Sapta Rishi", _T, *_add("The day is given to the Sapta Rishi.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds the seven sages by name", _T, *_add("Kashyapa, Atri and Vasishtha are honoured.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds Arundhati", _T, *_add("Arundhati is honoured alongside them.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds a ritual bath with datiwan", _T, *_add("It opens with a bath using the apamarga twig, datiwan.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds a vrat", _T, *_add("The vrat is kept by women.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds food grown without the plough", _T, *_add("Food grown without the plough is eaten.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds a fast", _T, *_add("Many keep a fast.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds worship at midday", _T, *_add("Worship is at midday.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds madhyahna", _T, *_add("The window is madhyahna.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds Nepal and Teej", _T, *_add("In Nepal it closes the Teej sequence.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds Hartalika", _T, *_add("It follows Hartalika Teej.", _CNT)),
    ("#2048 rishi-panchami-2027: the closing callout adds Nag Panchami", _T, *_add("It is not Nag Panchami.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 12:26 IST.", _DIG)),
    ("#2048 rishi-panchami-2027: the closing callout adds Drik's puja muhurat", _T, *_add("Drik Panchang prints a Puja Muhurat.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout adds another year", _T, *_add("In 2028 it falls on 24 August.", _DIG)),
    ("#2048 rishi-panchami-2027: the closing callout adds 'always'", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout dates the Sunday", _T, *_add("Sunday is 5 September.", _DIG)),
    ("#2048 rishi-panchami-2027: the closing callout says which day to keep", _T, *_add("You should keep the Saturday.", _BAN)),
    ("#2048 rishi-panchami-2027: the closing callout says which tithi holds midday", _T, *_add("Chaturthi holds more of Saturday's midday.", _RULE)),
    ("#2048 rishi-panchami-2027: the closing callout names Ganesh Chaturthi again", _T, *_add("Ganesh Chaturthi is the same day.", _CNT)),
    ("#2048 rishi-panchami-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 rishi-panchami-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 rishi-panchami-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/hartalika-teej-2027/\">Hartalika</a>.</p>", _LNK),
    ("#2048 rishi-panchami-2027: the date-source stamp comment is removed", _T,
         "(geoname-id 1261481), IST, read 2026-12-21 by\n   astro-auditor", "IST, by\n   someone", _SENT),
    ("#2048 rishi-panchami-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-25 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry rows --------------------------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: the festival registry row's date moves to 5 September", _FR, _REG,
         _REG.replace("2027-09-04", "2027-09-05"), _ROW),
    ("#2048 rishi-panchami-2027: the festival registry row's date moves to 5 September (the sunrise table)", _FR, _REG,
         _REG.replace("2027-09-04", "2027-09-05"), _TAB),
    ("#2048 rishi-panchami-2027: the festival registry row's date moves to 3 September (the window test)", _FR, _REG,
         _REG.replace("2027-09-04", "2027-09-03"), _WIN),
    ("#2048 rishi-panchami-2027: the festival registry row's rule is no longer Panchami", _FR, _REG,
         _REG.replace("Shukla Panchami", "Shukla Shashti"), _ROW),
    ("#2048 rishi-panchami-2027: the festival registry row's rule is no longer Shukla", _FR, _REG,
         _REG.replace("Bhadrapada Shukla", "Bhadrapada Krishna"), _ROW),
    ("#2048 rishi-panchami-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG,
         _REG.replace("madhyahna", "sunrise"), _ROW),
    ("#2048 rishi-panchami-2027: the Ganesh Chaturthi registry row's date moves off the Saturday", _FR, _GREG,
         _GREG.replace("2027-09-04", "2027-09-05"), _ROW),
    ("#2048 rishi-panchami-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"rishi-panchami\",\n        name_en=\"Rishi Panchami\",",
         "        slug=\"rishi\",\n        name_en=\"Rishi Panchami\",", _INB),
    # --- the registry entry --------------------------------------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 1 moves the date to 5 September", _R,
         "Rishi Panchami 2027 is on Saturday, 4 September 2027, as listed by Drik Panchang for New Delhi",
         "Rishi Panchami 2027 is on Sunday, 5 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 1 drops the Sunday's silence", _R, _FAQ1,
         "against Bhadrapada Shukla Panchami. This site's", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 1 pastes the registry's vrat copy", _R, _FAQ1,
         "against Bhadrapada Shukla Panchami. The Sapta Rishi vrat, kept two days after Ganesh Chaturthi. This site's", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 moves the start to Saturday morning", _R,
         "begins a little after noon on Saturday and ends", "begins on Saturday morning, after sunrise and ends", _WIN),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 moves the end to Sunday afternoon", _R,
         "ends late on Sunday morning, after nearly 23 hours", "ends on Sunday afternoon, after nearly 23 hours", _WIN),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 drops the disclosure", _R,
         "after nearly 23 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)",
         "after nearly 23 hours", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 puts Panchami at Saturday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("sunrise is Chaturthi", "sunrise is Panchami"), _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 claims a rule of its own", _R,
         "gives the Panchami to Sunday, and this page does not choose between the two days by a rule of its own. It does not say what rule Drik Panchang applies.",
         "gives the Panchami to Sunday, and this page chooses Saturday by a rule of its own. It does not say what rule Drik Panchang applies.", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 gives Drik a rule", _R, "gives the Panchami to Sunday, and this page does not choose between the two days by a rule of its own. It does not say what rule Drik Panchang applies.",
         "gives the Panchami to Sunday, and this page does not choose between the two days by a rule of its own. Drik Panchang applies the sunrise rule.", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 2 dates the Sunday", _R, "ends late on Sunday morning, after nearly 23 hours",
         "ends late on Sunday 5 September, after nearly 23 hours", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 3 tells the story", _R, _FAQ3_A,
         _FAQ3_A.replace("tells no story of it", "tells the story of it"), _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's FAQ 3 question changes", _R,
         "\"q\": \"What does this page not give?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Panchami",
         "\"q\": \"What does this page leave out?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Panchami", _FAQ),
    ("#2048 rishi-panchami-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Rishi Panchami 2027 is on Saturday, 4 September (Drik", "seo_description=\"Rishi Panchami 2027 is on Sunday, 5 September (Drik", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Rishi Panchami 2027: Date, 4 September\",",
         "seo_title=\"Rishi Panchami 2027: Date, 5 September\",", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's title claims the sages", _R,
         "title=\"Rishi Panchami 2027: Date, and Why Two Days Are Named\",", "title=\"Rishi Panchami 2027: Date, and the Sapta Rishi\",", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's title grows past 60 characters", _R,
         "title=\"Rishi Panchami 2027: Date, and Why Two Days Are Named\",",
         "title=\"Rishi Panchami 2027: Date, and Why Two Different Days Are Named by Almanacs\",", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's summary gains a rite time", _R,
         "with no clock time and no window for any rite.\",\n        seo_title=\"Rishi",
         "with the rite at 12:30 IST.\",\n        seo_title=\"Rishi", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's related slugs gain the vivah page", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\", "
         "\"anant-chaturdashi-2027\", \"vivah-muhurat-2027\"),", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's related slugs lose Hartalika Teej", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"krishna-janmashtami-2027\", \"anant-chaturdashi-2027\"),", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/rishi-panchami-2027/hero.svg\",",
         "hero_image=\"/static/learn/dussehra-2027/hero.svg\",", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry opens the LLM path with a summary", _R, _RP_TAIL,
         "        llm_summary=\"Keypoints:\\n• Rishi Panchami 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"anant-chaturdashi-2027\"", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's related slugs lose anant-chaturdashi-2027", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\"),", _HYG),
    ("#2048 rishi-panchami-2027: the registry entry's related slugs gain anant-chaturdashi-2027 twice", _R, _RP_REL,
         "related=(\"ganesh-chaturthi-2027\", \"hartalika-teej-2027\", \"krishna-janmashtami-2027\", "
         "\"anant-chaturdashi-2027\", \"anant-chaturdashi-2027\"),", _HYG),
    ("#2048 rishi-panchami-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Hartalika Teej's page, the sitemap, the index and the festivals card -----------------------------
    ("#2048 rishi-panchami-2027: Hartalika Teej's related slugs lose rishi-panchami-2027", _R, _HT_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\"),", _INB),
    ("#2048 rishi-panchami-2027: Hartalika Teej's related slugs gain rishi-panchami-2027 twice", _R, _HT_REL,
         "related=(\"ganesh-chaturthi-2027\", \"onam-2027\", \"krishna-janmashtami-2027\", \"rishi-panchami-2027\", "
         "\"rishi-panchami-2027\"),", _INB),
    ("#2048 rishi-panchami-2027: Hartalika Teej's template is given a body link to Rishi Panchami", _HT, "see the <a href=\"/festivals\">festivals page</a>.</p>",
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/rishi-panchami-2027/\">Rishi Panchami 2027</a>.</p>", _INB),
    ("#2048 rishi-panchami-2027: Hartalika Teej's template lastmod is bumped", _HT, "{# lastmod: 2026-12-21 #}", "{# lastmod: 2026-12-22 #}", _INB),
    ("#2048 rishi-panchami-2027: Ganesh Chaturthi's page is given a link to this page", _GT, "{# lastmod:",
         "<a href=\"/learn/rishi-panchami-2027/\">Rishi Panchami</a>{# lastmod:", _INB),
    # --- the corpus and the reference lines the page rests on ---------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: the corpus gains a source for the festival", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Rishi Panchami is the Sapta Rishi vrat on Bhadrapada Shukla Panchami.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 rishi-panchami-2027: the corpus Panchami row changes", _K, "| 5th | 20th | Panchami | Jupiter |", "| 5th | 20th | Panchami | Venus |", _RULE),
    ("#2048 rishi-panchami-2027: the corpus Chaturthi row changes", _K, "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |",
         "| 5th | 19th | Chaturthi / Chaviti / Chauth | Mercury |", _RULE),
    ("#2048 rishi-panchami-2027: the corpus Shashti row changes", _K, "| 6th | 21st | Shashti | Venus |", "| 6th | 21st | Shashti | Mars |", _COR),
    ("#2048 rishi-panchami-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RULE),
    ("#2048 rishi-panchami-2027: the corpus tithi definition changes", _K, "changes by exactly 12°.\"", "changes by exactly 10°.\"", _RULE),
    # --- the hero ---------------------------------------------------------------------------------------------------------------------
    ("#2048 rishi-panchami-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#2048 rishi-panchami-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Rishi</text>", _HERO),
    ("#2048 rishi-panchami-2027: the hero loses a tick", _H, _HERO_TICK, "", _HERO),
    ("#2048 rishi-panchami-2027: the hero's second tick is not vertical", _H, "M230 70L230 250", "M230 70L240 250", _HERO),
    ("#2048 rishi-panchami-2027: the hero's bar begins on the left tick", _H, "<rect x=\"150\" y=\"150\"", "<rect x=\"88\" y=\"150\"", _HERO),
    ("#2048 rishi-panchami-2027: the hero's bar ends before the right tick", _H, "width=\"110\" height=\"20\"", "width=\"60\" height=\"20\"", _HERO),
    ("#2048 rishi-panchami-2027: the hero's bar is a square", _H, "width=\"110\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#2048 rishi-panchami-2027: the hero's ticks are no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#2048 rishi-panchami-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#2048 rishi-panchami-2027: the hero's ticks are thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#2048 rishi-panchami-2027: the hero's bar pokes out of the ticks' span", _H, "<rect x=\"150\" y=\"150\"", "<rect x=\"150\" y=\"60\"", _HERO),
    ("#2048 rishi-panchami-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "Purely illustrative: it states no date, time or verdict.", "Purely illustrative.", _HERO),
    ("#2048 rishi-panchami-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-rp27\">", "<title id=\"title-rp26\">", _HERO),
]
