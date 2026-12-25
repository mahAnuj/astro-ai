"""#2048 (slice 27): /learn/mahalaya-amavasya-2027/ -- TWO dates and no choice between them (Wednesday, 29 September 2027,
Drik Panchang, the registry's mahalaya-amavasya row; Thursday, 30 September 2027, this site's sunrise reckoning at New Delhi),
how the sunrise rule is applied (Chaturdashi at Wednesday's sunrise, Amavasya at Thursday's, exactly one sunrise inside), the
purnimanta/amanta month naming, and nothing else.

Each row breaks one claim the page or its registry entry makes (either date moved or its weekday or source dropped, the dated
lines' key phrases dropped so the date gate can no longer attribute them, the registry rows' dates and rule, the tithi's degree
or ordinal changed, the sunrise tithis moved, the window words moved off the ephemeris, the "does not choose" and "does not say
why" sentences turned into a verdict or a rule for Drik, the month paragraph turned into a "this site follows" claim, a rite /
person / Pitru Paksha / Navratri / Pratipada / Darsha / Anvadhan / Somavati / Chaturmasa / Ishti / Ghatasthapana / aparahna /
clock time / auspicious / kshaya / Rahu / city / school / Friday injected into the closing callout, the registry entry's FAQ and
SEO and related slugs and hero, the LLM path opened, Pitru Paksha's `related` losing or doubling this slug, the corpus given a
source for the festival, the hero, the date gate's own resolver) and names the test in tests/test_mahalaya_amavasya_2027_claims.py
that must go red. Written with the page so the gate is proven able to fail, not assumed. The rows are the key rows per group;
every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Sharad Purnima 2027
entry (scripts/mutations/2026_12_22_2048_sharad_purnima_2027.py) now owns that anchor and this file's row ends at that slug
instead (the same hand-over slices 17 to 27 made). Mahalaya's `related` gained the sharad-purnima-2027 inbound edge in slice 28,
so the three related rows and the FAQ 3 question row carry it / a longer anchor. The festival_registry.py rows
only mutate the sandbox copy; the slice does not edit that file (#1764). The article count (107 since slice 28) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. The date gate's own resolver is covered by
2026_12_22_2048_sunrise_amavasya_date_source.py; the three rows on it here name THIS file's tests, so a resolver that moves the
Thursday date turns the page's claims red as well."""

_T = "src/astro_ai/templates/learn/mahalaya-amavasya-2027.html"
_PPT = "src/astro_ai/templates/learn/pitru-paksha-2027.html"
_NVT = "src/astro_ai/templates/learn/navratri-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_GATE = "scripts/verify_learn_article_dates.py"
_H = "src/astro_ai/static/learn/mahalaya-amavasya-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_ma_registry_row_the_weekdays_the_ephemeris_and_the_one_year_disagreement"
_TAB = "test_ma_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_amavasya_and_other_cities_agree"
_WIN = "test_ma_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_ma_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_LINES = "test_ma_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique"
_GT = "test_ma_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red"
_RULE = "test_ma_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik"
_DIG = "test_ma_only_29_and_30_september_2027_and_these_digits_are_printed"
_CNT = "test_ma_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_ma_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_ma_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_ma_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_ma_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_ma_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_ma_pitru_paksha_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip"
_HERO = "test_ma_the_hero_is_two_gold_ticks_and_one_dark_bar_lying_across_only_the_second"
_COR = "test_ma_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_CI1 = ("<p>Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on <strong>Wednesday, 29 September 2027</strong>, in Ashwina, "
        "Krishna Amavasya.</p>")
_CI2 = ("<p>This site&rsquo;s sunrise reckoning places the Amavasya tithi on <strong>Thursday, 30 September 2027</strong>, in "
        "New Delhi.</p>")
_CI3 = ("<p>The two dates differ by one day; this page shows which day the sunrise rule gives and does not choose between "
        "them.</p>")
_D1 = ("<p>This site&rsquo;s festival list files this day as Mahalaya Amavasya (Sarva Pitru); Drik Panchang prints it as Sarva "
       "Pitru Amavasya.</p>")
_D2 = "<p>This site&rsquo;s <a href=\"/festivals\">festivals page</a> lists the Wednesday, as Drik Panchang does.</p>"
_R2B = ("By that rule, in New Delhi the tithi at Wednesday&rsquo;s sunrise is Krishna Chaturdashi, the 29th tithi, and at "
        "Thursday&rsquo;s sunrise it is Amavasya.")
_W1 = ("This site&rsquo;s ephemeris reads the Amavasya as beginning in the late morning of Wednesday and ending early on Thursday "
       "morning, a little under two hours after Thursday&rsquo;s sunrise in New Delhi, after about 21 hours.")
_T1B = "The sunrise rule gives Thursday and Drik Panchang prints Wednesday."
_T1C = "This page does not say why Drik Panchang prints Wednesday and does not choose between the two."
_M_P = ("<p>Drik Panchang prints the day as Ashwina, Krishna Amavasya. That is the purnimanta count, in which a month ends with "
        "the end of the waxing fortnight, so the waning fortnight takes the next month&rsquo;s name. The amanta count starts a "
        "new month just after the Amavasya, so there the Amavasya is the last tithi of the month, which Drik Panchang names "
        "Bhadrapada. The day is the same under both counts; only the month&rsquo;s name differs.</p>\n\n")
_N1_P = "<p>This page reads New Delhi only; for another city, use the <a href=\"/panchang\">Panchang</a>.</p>\n\n"
_CLOSING_ANCHOR = "and it does not say which of the two days to keep."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_T1 = "    <path d=\"M110 70L110 250\"/>\n"
_HERO_T2 = "    <path d=\"M210 70L210 250\"/>\n"
_HERO_BAR = "  <rect x=\"150\" y=\"150\" width=\"110\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG_D = "dates={2026: \"2026-10-10\", 2027: \"2027-09-29\", 2028: \"2028-09-18\"},"
_REG_RULE = "rule=\"Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi)\","
_REG_OBS = "observance_window=\"Amavasya tithi, as listed by Drik Panchang (New Delhi)\","
_REG_SLUG = "        slug=\"mahalaya-amavasya\",\n        name_en=\"Mahalaya Amavasya (Sarva Pitru)\","
_NAV_D = "dates={2026: \"2026-10-11\", 2027: \"2027-09-30\", 2028: \"2028-09-19\"},"
_PP_REL = ("related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"navratri-2027\", \"mahalaya-amavasya-2027\"),")
_FAQ1_A = ("The two dates differ by one day, and this page shows which day the sunrise rule gives and does not choose between "
           "them.")
_FAQ2_WIN = ("the Amavasya begins in the late morning of Wednesday and ends early on Thursday morning, a little under two hours "
             "after Thursday's sunrise in New Delhi, after about 21 hours (computed here, not taken from Drik Panchang)")
_FAQ2_TITH = ("The tithi at Wednesday's sunrise is Krishna Chaturdashi and at Thursday's sunrise it is Amavasya, so the sunrise "
              "rule gives Thursday and Drik Panchang prints Wednesday.")
_FAQ2_END = "This page does not say why Drik Panchang prints Wednesday and does not choose between the two."
_FAQ3_A = ("It does not describe what is kept on this day, who keeps it, or how it relates to any other day, and it gives no "
           "clock time and no time window for any rite, and does not say which of the two days to keep, because this site has "
           "no sourced statement of any of these.")
_MA_TAIL = ("        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
           "        slug=\"sharad-purnima-2027\"")
_MA_REL = ("related=(\"pitru-paksha-2027\", \"anant-chaturdashi-2027\", \"rishi-panchami-2027\", "
           "\"sharad-purnima-2027\"),")
_FAQ3_Q = ("\"q\": \"What does this page not give?\",\n                \"a\": \"It does not describe what is kept on this day, "
           "who keeps it, or how it relates to any other day, and it gives")


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's "which of the two days to keep" clause."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


MUTATIONS = [
    # --- the callout: the two dates, their weekdays and their sources ----------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: CI1 moves Drik's date to 30 September", _T, _CI1,
         _CI1.replace("Wednesday, 29 September", "Thursday, 30 September"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI1 moves Drik's date to 28 September", _T, _CI1,
         _CI1.replace("Wednesday, 29 September", "Tuesday, 28 September"), _DIG),
    ("#2048 mahalaya-amavasya-2027: CI1 changes only Drik's weekday (the date gate reads Gate 2 red)", _T, _CI1,
         _CI1.replace("Wednesday,", "Thursday,"), _GT),
    ("#2048 mahalaya-amavasya-2027: CI1 drops the festival name (the date gate can no longer attribute it)", _T, _CI1,
         _CI1.replace("lists Sarva Pitru Amavasya on", "lists the day on"), _GT),
    ("#2048 mahalaya-amavasya-2027: CI1 drops the festival name (the one-source-per-line pin)", _T, _CI1,
         _CI1.replace("lists Sarva Pitru Amavasya on", "lists the day on"), _LINES),
    ("#2048 mahalaya-amavasya-2027: CI1 drops the source", _T, _CI1, _CI1.replace("Drik Panchang (New Delhi) lists", "It lists"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI1 drops New Delhi", _T, _CI1, _CI1.replace(" (New Delhi)", ""), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI1 moves the tithi to the bright half", _T, _CI1, _CI1.replace("Krishna Amavasya", "Shukla Amavasya"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI1 names Bhadrapada as Drik's month", _T, _CI1, _CI1.replace("in Ashwina,", "in Bhadrapada,"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI1 carries a second date on its line", _T, _CI1,
         _CI1.replace("Krishna Amavasya.</p>", "Krishna Amavasya; and <strong>Thursday, 30 September 2027</strong>.</p>"), _LINES),
    ("#2048 mahalaya-amavasya-2027: CI2 moves the site's date to 29 September (the date gate reads Gate 1 red)", _T, _CI2,
         _CI2.replace("Thursday, 30 September", "Wednesday, 29 September"), _GT),
    ("#2048 mahalaya-amavasya-2027: CI2 moves the site's date to 1 October", _T, _CI2,
         _CI2.replace("Thursday, 30 September", "Friday, 1 October"), _DIG),
    ("#2048 mahalaya-amavasya-2027: CI2 changes only the weekday to Friday", _T, _CI2, _CI2.replace("Thursday,", "Friday,"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI2 drops the sunrise-reckoning phrase (Gate 3 can no longer attribute the date)", _T, _CI2,
         _CI2.replace("sunrise reckoning places the Amavasya tithi", "sunrise reckoning places the new moon"), _GT),
    ("#2048 mahalaya-amavasya-2027: CI2 rewords the key phrase so no page carries it", _T, _CI2,
         _CI2.replace("sunrise reckoning places", "sunrise count places"), _LINES),
    ("#2048 mahalaya-amavasya-2027: CI2 drops New Delhi", _T, _CI2, _CI2.replace(", in New Delhi", ""), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI2 says this site's calendar follows the sunrise count", _T, _CI2,
         _CI2.replace("This site&rsquo;s sunrise reckoning places", "This site&rsquo;s calendar follows the sunrise count and places"), _RULE),
    ("#2048 mahalaya-amavasya-2027: CI3 says the dates differ by two days", _T, _CI3, _CI3.replace("by one day", "by two days"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI3 chooses Thursday", _T, _CI3,
         _CI3.replace("and does not choose between them", "and chooses Thursday"), _SENT),
    ("#2048 mahalaya-amavasya-2027: CI3 calls Drik wrong", _T, _CI3, _CI3.replace("them.</p>", "them, since Drik is wrong.</p>"), _RULE),
    ("#2048 mahalaya-amavasya-2027: the labelled callout loses its label", _T, "<div class=\"callout-label\">In short</div>",
         "<div class=\"callout-label\">Summary</div>", _SENT),
    ("#2048 mahalaya-amavasya-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LNK),
    ("#2048 mahalaya-amavasya-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:13 IST.</p>", _DIG),
    # --- the date paragraph -------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: D1 names Mahalaya a second time", _T, _D1,
         _D1.replace("Amavasya.</p>", "Amavasya, and Mahalaya in Bengal.</p>"), _CNT),
    ("#2048 mahalaya-amavasya-2027: D1 drops the Sarva Pitru label", _T, _D1, _D1.replace(" (Sarva Pitru)", ""), _SENT),
    ("#2048 mahalaya-amavasya-2027: D1 puts a date on its line (a third date the gate must attribute)", _T, _D1,
         _D1.replace("files this day as", "files 28 September 2027 as"), _DIG),
    ("#2048 mahalaya-amavasya-2027: D1 names Pitru Paksha", _T, _D1, _D1.replace("Sarva Pitru Amavasya.</p>", "Sarva Pitru Amavasya, closing Pitru Paksha.</p>"), _BAN),
    ("#2048 mahalaya-amavasya-2027: D2 says the festivals page lists the Thursday", _T, _D2, _D2.replace("the Wednesday", "the Thursday"), _SENT),
    ("#2048 mahalaya-amavasya-2027: D2 unlinks the festivals page", _T, _D2, _D2.replace("<a href=\"/festivals\">festivals page</a>", "festivals page"), _LNK),
    ("#2048 mahalaya-amavasya-2027: D2 says the festivals page follows Drik", _T, _D2, _D2.replace("as Drik Panchang does", "because it follows Drik Panchang"), _RULE),
    ("#2048 mahalaya-amavasya-2027: D2 links a /learn page", _T, _D2, _D2.replace("does.</p>", "does. See <a href=\"/learn/pitru-paksha-2027/\">Pitru Paksha</a>.</p>"), _LNK),
    # --- the tithi: the ordinal, the degree, the paksha ----------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: R1 calls Amavasya the fifteenth tithi", _T, "is the thirtieth and last tithi", "is the fifteenth and last tithi", _SENT),
    ("#2048 mahalaya-amavasya-2027: R1 makes the fortnight the waxing half", _T, "of the waning, Krishna, fortnight", "of the waxing, Shukla, fortnight", _SENT),
    ("#2048 mahalaya-amavasya-2027: R1 calls the Amavasya the Full Moon", _T, "labels it the New Moon", "labels it the Full Moon", _SENT),
    ("#2048 mahalaya-amavasya-2027: R1 drops 'classical'", _T, "and the classical table labels it", "and the table labels it", _CNT),
    ("#2048 mahalaya-amavasya-2027: R1B says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 mahalaya-amavasya-2027: R1B measures the tithi between the Moon and the Ascendant", _T, "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2 says a tithi never spans two days", _T, "and a tithi can span two civil days.", "and a tithi never spans two civil days.", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 mahalaya-amavasya-2027: R2B puts Amavasya at Wednesday's sunrise", _T, "at Wednesday&rsquo;s sunrise is Krishna Chaturdashi", "at Wednesday&rsquo;s sunrise is Krishna Amavasya", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2B puts Chaturdashi at Thursday's sunrise", _T, "at Thursday&rsquo;s sunrise it is Amavasya.", "at Thursday&rsquo;s sunrise it is Krishna Chaturdashi.", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2B moves Wednesday's tithi to Purnima", _T, "is Krishna Chaturdashi, the 29th tithi", "is Krishna Purnima, the 29th tithi", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2B calls the Chaturdashi the 14th tithi (an ordinal the page may not print)", _T, "the 29th tithi", "the 14th tithi", _DIG),
    ("#2048 mahalaya-amavasya-2027: R2B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2B prints the tithi indices", _T, "the 29th tithi, and at", "the 29th tithi (index 28), and at", _BAN),
    ("#2048 mahalaya-amavasya-2027: R2C says Wednesday", _T, "the Amavasya falls on Thursday in New Delhi", "the Amavasya falls on Wednesday in New Delhi", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2C drops the New Delhi qualifier", _T, "falls on Thursday in New Delhi.", "falls on Thursday.", _SENT),
    ("#2048 mahalaya-amavasya-2027: R2C says the rule decides", _T, "So by the sunrise rule, the Amavasya falls on Thursday in New Delhi.",
         "So the sunrise rule decides: the Amavasya falls on Thursday in New Delhi.", _RULE),
    ("#2048 mahalaya-amavasya-2027: R2C is removed", _T, " So by the sunrise rule, the Amavasya falls on Thursday in New Delhi.", "", _SENT),
    # --- W1: the window words ----------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: W1 moves the start to the early hours of Wednesday", _T, "beginning in the late morning of Wednesday",
         "beginning in the early hours of Wednesday, before sunrise", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 moves the start to Wednesday afternoon", _T, "beginning in the late morning of Wednesday", "beginning on Wednesday afternoon", _BAN),
    ("#2048 mahalaya-amavasya-2027: W1 moves the start to Tuesday", _T, "late morning of Wednesday and ending", "late morning of Tuesday and ending", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 moves the end to Thursday afternoon", _T, "ending early on Thursday morning, a little under two hours after Thursday&rsquo;s sunrise in New Delhi",
         "ending on Thursday afternoon, after Thursday&rsquo;s sunrise in New Delhi", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 says the end is four hours after sunrise", _T, "a little under two hours after Thursday&rsquo;s sunrise",
         "about four hours after Thursday&rsquo;s sunrise", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 says the end is before Thursday's sunrise", _T, "a little under two hours after Thursday&rsquo;s sunrise",
         "a little under two hours before Thursday&rsquo;s sunrise", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 moves the end to Friday", _T, "ending early on Thursday morning", "ending early on Friday morning", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 says about 30 hours", _T, "after about 21 hours", "after about 30 hours", _DIG),
    ("#2048 mahalaya-amavasya-2027: W1 says nearly a day", _T, "after about 21 hours", "after nearly a day", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1 prints the start as a clock time", _T, "beginning in the late morning of Wednesday", "beginning at 10:55 on Wednesday", _DIG),
    ("#2048 mahalaya-amavasya-2027: W1 drops the New Delhi qualifier on the end", _T, "Thursday&rsquo;s sunrise in New Delhi, after about", "Thursday&rsquo;s sunrise, after about", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; the times", "The times", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1B says the times agree to within two hours", _T, "to within about two minutes", "to within about two hours", _SENT),
    ("#2048 mahalaya-amavasya-2027: W1B prints the minutes as digits", _T, "to within about two minutes", "to within about 2 minutes", _DIG),
    ("#2048 mahalaya-amavasya-2027: W1B prints Drik's own clock time", _T, "agree with them to within about two minutes", "agree with them (Drik prints 08:05) to within about two minutes", _DIG),
    ("#2048 mahalaya-amavasya-2027: W1 is merged into the R2 paragraph", _T, "in New Delhi.</p>\n\n<p>This site&rsquo;s ephemeris", "in New Delhi. This site&rsquo;s ephemeris", _SENT),
    # --- T1: two dates, no choice, no why ---------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: T1 says one date is possible", _T, "so two dates are possible", "so one date is possible", _SENT),
    ("#2048 mahalaya-amavasya-2027: T1 spans Thursday and Friday", _T, "Wednesday and Thursday, so", "Thursday and Friday, so", _SENT),
    ("#2048 mahalaya-amavasya-2027: T1B swaps the two sources", _T, _T1B, "Drik Panchang gives Thursday and the sunrise rule prints Wednesday.", _SENT),
    ("#2048 mahalaya-amavasya-2027: T1B says why (because Drik follows another tithi)", _T, _T1B,
         "The sunrise rule gives Thursday because Drik Panchang follows another tithi.", _RULE),
    ("#2048 mahalaya-amavasya-2027: T1C is removed", _T, " " + _T1C, "", _SENT),
    ("#2048 mahalaya-amavasya-2027: T1C says why Drik prints Wednesday (aparahna)", _T, _T1C,
         "Drik Panchang prints Wednesday because the Amavasya prevails through the aparahna window.", _BAN),
    ("#2048 mahalaya-amavasya-2027: T1C calls Drik wrong", _T, _T1C, "Drik is wrong to print Wednesday.", _RULE),
    ("#2048 mahalaya-amavasya-2027: T1C explains the gap as a calendar that uses another test", _T, _T1C,
         "A calendar that uses another test prints Wednesday.", _RULE),
    ("#2048 mahalaya-amavasya-2027: T1C says Drik uses a different rule", _T, _T1C, "Drik Panchang uses a different rule.", _RULE),
    ("#2048 mahalaya-amavasya-2027: T1C says Drik follows the afternoon", _T, _T1C, "Drik Panchang follows the afternoon.", _BAN),
    ("#2048 mahalaya-amavasya-2027: T1C chooses Wednesday", _T, "and does not choose between the two.", "and chooses Wednesday.", _SENT),
    # --- the month paragraph ----------------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the month paragraph names Bhadrapada as Drik's month", _T, "Drik Panchang prints the day as Ashwina,",
         "Drik Panchang prints the day as Bhadrapada,", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph is removed", _T, _M_P, "", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph calls Drik's naming the amanta count", _T, "That is the purnimanta count", "That is the amanta count", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph gives the amanta count Ashwina", _T, "which Drik Panchang names Bhadrapada", "which Drik Panchang names Ashwina", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph says the day differs under the two counts", _T,
         "The day is the same under both counts; only the month&rsquo;s name differs.", "The day differs under the two counts.", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph says the site follows the amanta count", _T,
         "The day is the same under both counts; only the month&rsquo;s name differs.", "This site&rsquo;s calendar follows the amanta count.", _RULE),
    ("#2048 mahalaya-amavasya-2027: the month paragraph quotes 'more important for spiritual matters'", _T,
         "only the month&rsquo;s name differs.", "only the month&rsquo;s name differs; the full-moon count is more important for spiritual matters.", _RULE),
    ("#2048 mahalaya-amavasya-2027: the month paragraph keeps the same month name for the waning fortnight", _T,
         "so the waning fortnight takes the next month&rsquo;s name", "so the waning fortnight keeps the month&rsquo;s name", _SENT),
    ("#2048 mahalaya-amavasya-2027: the month paragraph says the Amavasya begins the month", _T, "so there the Amavasya is the last tithi of the month",
         "so there the Amavasya is the first tithi of the month", _SENT),
    # --- N1 and the closing callout -------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: N1 names Kolkata", _T, "This page reads New Delhi only;", "This page reads Kolkata only;", _BAN),
    ("#2048 mahalaya-amavasya-2027: N1 drops its Panchang link", _T, _N1_P, _N1_P.replace("<a href=\"/panchang\">Panchang</a>", "Panchang"), _LNK),
    ("#2048 mahalaya-amavasya-2027: N1 is removed", _T, _N1_P, "", _SENT),
    ("#2048 mahalaya-amavasya-2027: the closing callout carries another year", _T, "and the page carries 2027 only", "and the page carries 2027 and 2028", _DIG),
    ("#2048 mahalaya-amavasya-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 mahalaya-amavasya-2027: the closing callout calls the Wednesday date this site's own", _T, "The Wednesday date is Drik Panchang&rsquo;s for New Delhi.",
         "The Wednesday date is this site&rsquo;s own for New Delhi.", _SENT),
    ("#2048 mahalaya-amavasya-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 mahalaya-amavasya-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/pitru-paksha-2027/\">Pitru Paksha</a>.</p>", _LNK),
    ("#2048 mahalaya-amavasya-2027: the closing callout links Navratri", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/navratri-2027/\">Navratri</a>.</p>", _LNK),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds shraddha and tarpan", _T, *_add("Tarpan is offered for the shraddha.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds sesame and kusha grass", _T, *_add("Black sesame and kusha grass are used.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the crow, the cow and the dog", _T, *_add("A portion is set aside for the crow, the cow and the dog.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Brahmins and feeding", _T, *_add("Brahmins are fed.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds ancestors", _T, *_add("It is the time for remembering the ancestors.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the dead and mourning", _T, *_add("The tone is obligation, not mourning.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Pitru Paksha", _T, *_add("It closes Pitru Paksha.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Navratri", _T, *_add("Navratri follows it.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Pratipada", _T, *_add("The Pratipada follows it.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Darsha Amavasya", _T, *_add("Drik Panchang also lists Darsha Amavasya.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Anvadhan", _T, *_add("Drik Panchang also lists Anvadhan.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Somavati and Shani Amavasya", _T, *_add("Somavati and Shani Amavasya are other names.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Chaturmasa and Ishti", _T, *_add("It falls in Chaturmasa, with an Ishti.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Ghatasthapana", _T, *_add("Ghatasthapana is on the Thursday.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the Bengal Mahalaya and the Devi", _T, *_add("In Bengal the Devi is invoked.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds aparahna", _T, *_add("The window is aparahna.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the afternoon", _T, *_add("The rites are kept in the afternoon.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 10:55 IST.", _DIG)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Amavasya is not auspicious.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds an avoid-list", _T, *_add("Avoid a wedding on the Amavasya.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds kshaya and vriddhi", _T, *_add("A kshaya or vriddhi tithi may differ.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Rahu, the lord", _T, *_add("Rahu is the lord of the tithi.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the tithi index", _T, *_add("The tithi index is 29.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a school", _T, *_add("The Smarta school keeps the Wednesday.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a region", _T, *_add("In South India it is the same day.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds Kolkata", _T, *_add("In Kolkata the tithi is the same.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout names Friday", _T, *_add("Friday is the day after.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout dates the Tuesday", _T, *_add("Tuesday is 28 September.", _DIG)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a second Mahalaya", _T, *_add("Mahalaya is its other name.", _CNT)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a fourth Sarva Pitru", _T, *_add("Sarva Pitru is the name.", _CNT)),
    ("#2048 mahalaya-amavasya-2027: the closing callout names Drik's rule", _T, *_add("Drik Panchang follows the sunrise rule.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout says it always gives the day", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds a tithi after the Amavasya", _T, *_add("The Pratipada then begins the next fortnight.", _BAN)),
    ("#2048 mahalaya-amavasya-2027: the closing callout adds the fortnight's length", _T, *_add("It closes a 15-day period.", _BAN)),
    # --- the template's audit comment ------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the date-source stamp comment is removed", _T, "re-fetched\n   2026-12-22 by frontend-engineer", "fetched\n   by someone", _SENT),
    ("#2048 mahalaya-amavasya-2027: the festival-rule 404 note is removed", _T, "Drik's OWN festival rule page 404s", "Drik's festival rule page returned 200", _SENT),
    ("#2048 mahalaya-amavasya-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-22 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry rows ----------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2027 date moves to 30 September (the row test)", _FR, _REG_D,
         _REG_D.replace("2027-09-29", "2027-09-30"), _ROW),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2027 date moves to 30 September (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-09-29", "2027-09-30"), _TAB),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2027 date moves to 28 September (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-09-29", "2027-09-28"), _WIN),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2027 date moves (the strip order)", _FR, _REG_D,
         _REG_D.replace("2027-09-29", "2027-09-28"), _INB),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2027 date moves (the date gate)", _FR, _REG_D,
         _REG_D.replace("2027-09-29", "2027-09-28"), _GT),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2026 date moves (the one-year-disagreement datum)", _FR, _REG_D,
         _REG_D.replace("2026-10-10", "2026-10-11"), _ROW),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's 2028 date moves (the year-blind shadow)", _FR, _REG_D,
         _REG_D.replace("2028-09-18", "2028-09-19"), _INB),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's rule is no longer Krishna Amavasya", _FR, _REG_RULE,
         _REG_RULE.replace("Krishna Amavasya", "Shukla Purnima"), _ROW),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's rule is no longer purnimanta", _FR, _REG_RULE,
         _REG_RULE.replace("(purnimanta)", "(amanta)"), _ROW),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         "observance_window=\"sunrise\",", _ROW),
    ("#2048 mahalaya-amavasya-2027: the festival registry row's slug no longer matches the article", _FR, _REG_SLUG,
         _REG_SLUG.replace("slug=\"mahalaya-amavasya\"", "slug=\"sarva-pitru\""), _INB),
    ("#2048 mahalaya-amavasya-2027: the Navratri registry row's 2027 date moves (the related datum)", _FR, _NAV_D,
         _NAV_D.replace("2027-09-30", "2027-10-01"), _ROW),
    ("#2048 mahalaya-amavasya-2027: the card lookup requires another year", _FR, "    prefix = fest.slug + \"-\"\n",
         "    prefix = fest.slug + \"-2026\"\n", _INB),
    ("#2048 mahalaya-amavasya-2027: the registry row's significance loses a sentence boundary (the sentence floor is eight)", _FR,
         "ancestral rites; we cite no source", "ancestral rites, we cite no source", _HYG),
    # --- the date gate's resolver (named here so the page's claims are red too) ----------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the date gate's resolver looks for Krishna Chaturdashi (index 28) instead of Amavasya", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 29:", "if lunar_dates._tithi_index_at_sunrise(day) == 28:", _GT),
    ("#2048 mahalaya-amavasya-2027: the date gate's resolver reads the registry day instead of the sunrise day", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 29:", "if True:", _ROW),
    ("#2048 mahalaya-amavasya-2027: the date gate's phrase key is shortened to ordinary prose", _GATE,
         'sources["sunrise reckoning places the amavasya"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(', _ROW),
    # --- the registry entry ---------------------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 1 moves Drik's date to 30 September", _R,
         "Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Wednesday, 29 September 2027, in Ashwina, Krishna Amavasya. This site's",
         "Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Thursday, 30 September 2027, in Ashwina, Krishna Amavasya. This site's", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 1 chooses a day", _R, _FAQ1_A,
         _FAQ1_A.replace("and does not choose between them", "and chooses the Thursday"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 1 calls Drik wrong", _R, _FAQ1_A, _FAQ1_A + " Drik is wrong.", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 1 pastes the registry's tarpan copy", _R, _FAQ1_A,
         _FAQ1_A + " Tarpan with water, black sesame and kusha grass is offered facing south.", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 moves the start to Wednesday morning", _R,
         "the Amavasya begins in the late morning of Wednesday and ends", "the Amavasya begins in the early hours of Wednesday and ends", _WIN),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 moves the end to Thursday afternoon", _R,
         "ends early on Thursday morning, a little under two hours after Thursday's sunrise in New Delhi, after about 21 hours",
         "ends on Thursday afternoon, after about 21 hours", _WIN),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 says about 30 hours", _R, "after about 21 hours (computed here", "after about 30 hours (computed here", _WIN),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 drops the computed-here disclosure", _R,
         " (computed here, not taken from Drik Panchang). The tithi at Wednesday's", ". The tithi at Wednesday's", _WIN),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 puts Purnima at Wednesday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("Krishna Chaturdashi", "Krishna Purnima"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 puts Chaturdashi at Thursday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("it is Amavasya", "it is Krishna Chaturdashi"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 gives Drik the sunrise rule", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("and Drik Panchang prints Wednesday", "and Drik Panchang applies the same rule"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 says why Drik prints Wednesday", _R, _FAQ2_END,
         "Drik Panchang prints Wednesday because the Amavasya prevails in the afternoon.", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 drops its final disclaimer", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 2 dates the Friday", _R, "ends early on Thursday morning, a little under two hours",
         "ends early on Thursday morning, a little under two hours (Friday 1 October follows),", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_A,
         _FAQ3_A.replace("It does not describe what is kept on this day, who keeps it", "It describes the shraddha kept on this day, and who keeps it"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 3 drops the Wednesday attribution", _R,
         "The Wednesday date is Drik Panchang's for New Delhi; the Thursday date", "The Wednesday date is correct; the Thursday date", _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's FAQ 3 question changes", _R,
         _FAQ3_Q, _FAQ3_Q.replace("What does this page not give?", "What does this page leave out?"), _FAQ),
    ("#2048 mahalaya-amavasya-2027: the registry entry's SEO description moves a date", _R,
         "Drik Panchang lists Wednesday, 29 September; the sunrise rule in New Delhi gives Thursday, 30 September.",
         "Drik Panchang lists Tuesday, 28 September; the sunrise rule in New Delhi gives Thursday, 30 September.", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's SEO title moves a date", _R, "seo_title=\"Sarva Pitru Amavasya 2027: 29 or 30 September\",",
         "seo_title=\"Sarva Pitru Amavasya 2027: 29 or 28 September\",", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's title names Mahalaya", _R,
         "title=\"Sarva Pitru Amavasya 2027: Two Dates and How They Are Reckoned\",", "title=\"Mahalaya Amavasya 2027: Two Dates and How They Are Reckoned\",", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's title claims the shraddha", _R,
         "title=\"Sarva Pitru Amavasya 2027: Two Dates and How They Are Reckoned\",", "title=\"Sarva Pitru Amavasya 2027: Date and the Shraddha\",", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's summary gains a rite time", _R,
         "with no clock time and no window for any rite.\",\n        seo_title=\"Sarva", "with the rite at 10:55 IST.\",\n        seo_title=\"Sarva", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's related slugs gain Navratri", _R,
         _MA_REL, _MA_REL.replace("\"sharad-purnima-2027\"),", "\"sharad-purnima-2027\", \"navratri-2027\"),"), _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's related slugs gain the pitru-dosh page", _R,
         _MA_REL, _MA_REL.replace("\"sharad-purnima-2027\"),", "\"sharad-purnima-2027\", \"pitru-dosh\"),"), _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry's related slugs lose Pitru Paksha", _R,
         _MA_REL, "related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"sharad-purnima-2027\"),", _INB),
    ("#2048 mahalaya-amavasya-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/mahalaya-amavasya-2027/hero.svg\",",
         "hero_image=\"/static/learn/dussehra-2027/hero.svg\",", _HYG),
    ("#2048 mahalaya-amavasya-2027: the registry entry opens the LLM path with a summary", _R, _MA_TAIL,
         "        llm_summary=\"Keypoints:\\n• Sarva Pitru Amavasya 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"sharad-purnima-2027\"", _HYG),
    ("#2048 mahalaya-amavasya-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Pitru Paksha's page, the sitemap, the index and the festivals card -------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: Pitru Paksha's related slugs lose mahalaya-amavasya-2027", _R, _PP_REL,
         "related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"navratri-2027\"),", _INB),
    ("#2048 mahalaya-amavasya-2027: Pitru Paksha's related slugs gain mahalaya-amavasya-2027 twice", _R, _PP_REL,
         "related=(\"anant-chaturdashi-2027\", \"rishi-panchami-2027\", \"navratri-2027\", \"mahalaya-amavasya-2027\", \"mahalaya-amavasya-2027\"),", _INB),
    ("#2048 mahalaya-amavasya-2027: Pitru Paksha's template is given a body link to this page", _PPT,
         "see the <a href=\"/festivals\">festivals page</a>.</p>",
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/mahalaya-amavasya-2027/\">Sarva Pitru Amavasya 2027</a>.</p>", _INB),
    ("#2048 mahalaya-amavasya-2027: Pitru Paksha's template names Mahalaya", _PPT, "It does not say which hours of Thursday or of any other day suit any rite.",
         "It does not say which hours of Thursday or of any other day suit any rite. It closes with Mahalaya.", _INB),
    ("#2048 mahalaya-amavasya-2027: Pitru Paksha's template lastmod is bumped", _PPT, "{# lastmod: 2026-12-21 #}", "{# lastmod: 2026-12-22 #}", _INB),
    ("#2048 mahalaya-amavasya-2027: Navratri's template is given a body link to this page", _NVT, "{# lastmod:",
         "<a href=\"/learn/mahalaya-amavasya-2027/\">Sarva Pitru Amavasya 2027</a>{# lastmod:", _INB),
    # --- the corpus and the reference lines the page rests on -----------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the corpus gains a Mahalaya line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Mahalaya is the new moon of Ashwina.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus gains a Sarva Pitru line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Sarva Pitru Amavasya is the day for every ancestor.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus gains a Darsha line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Darsha is the Amavasya seen with the Moon.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus gains a kshaya line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> A kshaya tithi is one that holds no sunrise.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus gains a shraddha line", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Shraddha is offered on the Amavasya.\n> \"Look at the sunrise to determine a Tithi.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus now says Amavasya-as-ancestral-rites is in these books", _K,
         "Amavasya-as-ancestral-rites are widely held but are not in these books.",
         "Amavasya-as-ancestral-rites are widely held and are in these books.", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus Chaturdashi row changes", _K, "| 14th | 29th | Chaturdasi | Venus |", "| 14th | 28th | Chaturdasi | Venus |", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus Amavasya row changes", _K, "| — | 30th | Amavasya (New Moon) | Rahu |", "| — | 29th | Amavasya (New Moon) | Rahu |", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus Amavasya row loses 'New Moon'", _K, "| — | 30th | Amavasya (New Moon) | Rahu |", "| — | 30th | Amavasya | Rahu |", _COR),
    ("#2048 mahalaya-amavasya-2027: the corpus Krishna column header changes", _K, "| Shukla | Krishna | Name (Rao's spellings) | Lord |",
         "| Krishna | Shukla | Name (Rao's spellings) | Lord |", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus tithi definition changes", _K, "changes by exactly 12°.\"", "changes by exactly 10°.\"", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus paksha line changes", _K, "paksha is waning, Moon ahead by 180°–360°.",
         "paksha is waxing, Moon ahead by 180°–360°.", _RULE),
    ("#2048 mahalaya-amavasya-2027: the corpus amanta line changes", _K, "> AMANTA, new months starts just after AMAVASYA.",
         "> AMANTA, new months starts just after PURNIMA.", _RULE),
    # --- the hero ----------------------------------------------------------------------------------------------------------------------------------------
    ("#2048 mahalaya-amavasya-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Mahalaya</text>", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero loses its first tick", _H, _HERO_T1, "", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero loses its second tick", _H, _HERO_T2, "", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero gains a third tick", _H, _HERO_T2, _HERO_T2 + "    <path d=\"M260 70L260 250\"/>\n", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's first tick is not vertical", _H, "M110 70L110 250", "M110 70L120 250", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar begins on the first tick", _H, "<rect x=\"150\" y=\"150\" width=\"110\"", "<rect x=\"108\" y=\"150\" width=\"152\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar begins on the second tick", _H, "<rect x=\"150\" y=\"150\" width=\"110\"", "<rect x=\"208\" y=\"150\" width=\"110\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar begins before the first tick", _H, "<rect x=\"150\" y=\"150\" width=\"110\"", "<rect x=\"60\" y=\"150\" width=\"200\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar stops before the second tick", _H, "width=\"110\" height=\"20\"", "width=\"40\" height=\"20\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar ends on the second tick", _H, "width=\"110\" height=\"20\"", "width=\"62\" height=\"20\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar is a square", _H, "width=\"110\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's ticks are no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's ticks are thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's bar pokes out of the ticks' span", _H, "<rect x=\"150\" y=\"150\"", "<rect x=\"150\" y=\"60\"", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "states no date, time or verdict", "states the date", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-ma27\">", "<title id=\"title-ma26\">", _HERO),
    ("#2048 mahalaya-amavasya-2027: the hero's title names Pitru Paksha", _H, "<title id=\"title-ma27\">Sarva Pitru Amavasya 2027</title>",
         "<title id=\"title-ma27\">Pitru Paksha 2027</title>", _HERO),
]
