"""#2048 (slice 28): /learn/sharad-purnima-2027/ -- TWO dates and no choice between them (Thursday, 14 October 2027, Drik
Panchang, the registry's sharad-purnima row, "Kojagara Puja / Sharad Purnima"; Friday, 15 October 2027, this site's sunrise
reckoning at New Delhi, which Drik lists separately as "Ashwina Purnima"), how the sunrise rule is applied (Chaturdashi at
Thursday's sunrise, Purnima at Friday's, exactly one sunrise inside), and nothing else.

Each row breaks one claim the page or its registry entry makes (either date moved or its weekday or source dropped, the dated
lines' key phrases dropped so the date gate can no longer attribute them, the registry row's dates, rule, window and comment,
the tithi's degree or ordinal changed, the sunrise tithis moved, the window words moved off the ephemeris, the "does not
choose" and "does not say why" sentences turned into a verdict or a rule for Drik, a rite / kheer / moonlight / night /
vigil / Lakshmi / Krishna / Braj / snan-daan / ayurveda / Navratri / Dussehra / Diwali / Karwa Chauth / Pratipada /
Kaumudi / Anvadhan / Ishti / Chaturmasa / purnimanta / auspicious / clock time / Saturday / city / lord injected into the
closing callout, the registry entry's FAQ and SEO and related slugs and hero, the LLM path opened, Mahalaya's `related`
losing or doubling this slug, the corpus given a source for the festival, the panchang box copy, the hero, the date gate's
own resolver) and names the test in tests/test_sharad_purnima_2027_claims.py that must go red. Written with the page so the
gate is proven able to fail, not assumed. The rows are the key rows per group; every test in the claims file is named by at
least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Karva Chauth 2027 entry
(scripts/mutations/2026_12_22_2048_karva_chauth_2027.py, slice 29) now owns that anchor and this file's row ends at that slug
instead (the same hand-over slices 17 to 28 made). This entry's `related` gained the karva-chauth-2027 inbound edge in slice 29,
so the four related rows carry it. The festival_registry.py
rows only mutate the sandbox copy; the slice does not edit that file (#1764). The article count (108 since slice 29) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. The date gate's own
resolver is covered by 2026_12_22_2048_sunrise_purnima_date_source.py; the rows on it here name THIS file's tests, so a
resolver that moves the Friday date turns the page's claims red as well."""

_T = "src/astro_ai/templates/learn/sharad-purnima-2027.html"
_MAT = "src/astro_ai/templates/learn/mahalaya-amavasya-2027.html"
_DST = "src/astro_ai/templates/learn/dussehra-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_GATE = "scripts/verify_learn_article_dates.py"
_H = "src/astro_ai/static/learn/sharad-purnima-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_sp_registry_row_the_weekdays_the_ephemeris_and_the_night_before_convention_in_every_year"
_TAB = "test_sp_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_purnima_and_other_cities_agree"
_WIN = "test_sp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_sp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_LINES = "test_sp_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique"
_GT = "test_sp_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red"
_RULE = "test_sp_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik"
_DIG = "test_sp_only_14_and_15_october_2027_and_these_digits_are_printed"
_CNT = "test_sp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_sp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_sp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_sp_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_sp_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_sp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_sp_mahalaya_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip"
_PAN = "test_sp_the_panchang_pages_show_thursday_as_chaturdashi_and_friday_as_purnima_and_the_registry_copy_as_it_ships"
_HERO = "test_sp_the_hero_is_two_gold_ticks_and_one_dark_bar_lying_across_only_the_second"
_COR = "test_sp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_CI1 = ('<p>Drik Panchang (New Delhi) lists Sharad Purnima on <strong>Thursday, 14 October 2027</strong>, in Ashwina, '
        'Shukla Purnima.</p>')
_CI2 = ('<p>This site&rsquo;s sunrise reckoning places the Purnima tithi on <strong>Friday, 15 October 2027</strong>, in '
        'New Delhi.</p>')
_CI3 = ('<p>Drik Panchang lists a Purnima on each of these two days, and the sunrise rule gives Friday; this page does not '
        'choose between them.</p>')
_D2 = '<p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the Thursday as Sharad Purnima, as Drik Panchang does.</p>'
_W1 = ('This site&rsquo;s ephemeris reads the Purnima as beginning on Thursday evening, after Thursday&rsquo;s sunset in New '
       'Delhi, and ending on Friday evening, after Friday&rsquo;s sunset, so it lasts a little over 24 hours.')
_T1B = "Drik Panchang lists Sharad Purnima on the Thursday and Ashwina Purnima on the Friday, and the sunrise rule gives Friday."
_T1C = "This page does not say why Drik Panchang lists these on two days and does not choose between the two days."
_N1_P = '<p>This page reads New Delhi only; for another city, use the <a href="/panchang">Panchang</a>.</p>\n\n'
_CLOSING_ANCHOR = "and it does not say which of the two days to keep."
_CLOSE_END = 'see the <a href="/festivals">festivals page</a>.</p>'
_HERO_T1 = '    <path d="M110 70L110 250"/>\n'
_HERO_T2 = '    <path d="M210 70L210 250"/>\n'
_HERO_BAR = '  <rect x="150" y="150" width="110" height="20" rx="10" ry="10" fill="#140F1C"/>'
_REG_D = 'dates={2026: "2026-10-25", 2027: "2027-10-14", 2028: "2028-10-02"},'
_REG_RULE = 'rule="Ashwina Purnima",'
_REG_OBS = 'observance_window="moonrise to nishita",'
_REG_NAME = 'name_en="Sharad Purnima (Kojagari)",'
_REG_NOTE = 'note_en="The Ashwina full moon night; by custom kheer is left in the moonlight,'
_MA_REL = ('related=("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027", '
           '"sharad-purnima-2027"),')
_SP_REL = 'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027"),'
_SP_TAIL = ('        llm_summary="",\n        qa_status="unaudited",\n    ),\n    Article(\n'
            '        slug="karva-chauth-2027"')
_FAQ1_A = ("Drik Panchang lists a Purnima on each of these two days, and the sunrise rule gives Friday; this page does not "
           "choose between them.")
_FAQ2_WIN = ("reads the Purnima as beginning on Thursday evening, after Thursday's sunset in New Delhi, and ending on Friday "
             "evening, after Friday's sunset, so it lasts a little over 24 hours (computed here, not taken from Drik Panchang)")
_FAQ2_TITH = ("By that rule, in New Delhi the tithi at Thursday's sunrise is Shukla Chaturdashi, the 14th tithi, and at "
              "Friday's sunrise it is Purnima.")
_FAQ2_END = "This page does not say why Drik Panchang lists these on two days and does not choose between the two days."
_FAQ3_A = ("It does not describe what is kept on this day, who keeps it, or how it relates to any other day. It does not say "
           "which hours of any day suit any rite, and it does not say which of the two days to keep. This site has no sourced "
           "statement of any of these.")
# FAQ 3 of this entry and of Karva Chauth 2027 (slice 29) open with the same sentences; the tail names this entry's Thursday.
_FAQ3_UNIQ = _FAQ3_A + " The Thursday date"


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's "which of the two days to keep" clause."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


MUTATIONS = [
    # --- the callout: the two dates, their weekdays and their sources ----------------------------------------------------
    ("#2048 sharad-purnima-2027: CI1 moves Drik's date to 15 October", _T, _CI1,
         _CI1.replace("Thursday, 14 October", "Friday, 15 October"), _SENT),
    ("#2048 sharad-purnima-2027: CI1 moves Drik's date to 13 October", _T, _CI1,
         _CI1.replace("Thursday, 14 October", "Wednesday, 13 October"), _DIG),
    ("#2048 sharad-purnima-2027: CI1 changes only Drik's weekday (the date gate reads Gate 2 red)", _T, _CI1,
         _CI1.replace("Thursday,", "Friday,"), _GT),
    ("#2048 sharad-purnima-2027: CI1 drops the festival name (the date gate can no longer attribute it)", _T, _CI1,
         _CI1.replace("lists Sharad Purnima on", "lists the day on"), _GT),
    ("#2048 sharad-purnima-2027: CI1 drops the festival name (the one-source-per-line pin)", _T, _CI1,
         _CI1.replace("lists Sharad Purnima on", "lists the day on"), _LINES),
    ("#2048 sharad-purnima-2027: CI1 drops the source", _T, _CI1, _CI1.replace("Drik Panchang (New Delhi) lists", "It lists"), _SENT),
    ("#2048 sharad-purnima-2027: CI1 drops New Delhi", _T, _CI1, _CI1.replace(" (New Delhi)", ""), _SENT),
    ("#2048 sharad-purnima-2027: CI1 moves the tithi to the waning half", _T, _CI1, _CI1.replace("Shukla Purnima", "Krishna Purnima"), _SENT),
    ("#2048 sharad-purnima-2027: CI1 names Kartika as Drik's month", _T, _CI1, _CI1.replace("in Ashwina,", "in Kartika,"), _SENT),
    ("#2048 sharad-purnima-2027: CI1 carries a second date on its line", _T, _CI1,
         _CI1.replace("Shukla Purnima.</p>", "Shukla Purnima; and <strong>Friday, 15 October 2027</strong>.</p>"), _LINES),
    ("#2048 sharad-purnima-2027: CI2 moves the site's date to 14 October (the date gate reads Gate 1 red)", _T, _CI2,
         _CI2.replace("Friday, 15 October", "Thursday, 14 October"), _GT),
    ("#2048 sharad-purnima-2027: CI2 moves the site's date to 16 October", _T, _CI2,
         _CI2.replace("Friday, 15 October", "Saturday, 16 October"), _DIG),
    ("#2048 sharad-purnima-2027: CI2 changes only the weekday to Saturday", _T, _CI2, _CI2.replace("Friday,", "Saturday,"), _SENT),
    ("#2048 sharad-purnima-2027: CI2 drops the sunrise-reckoning phrase (Gate 3 can no longer attribute the date)", _T, _CI2,
         _CI2.replace("sunrise reckoning places the Purnima tithi", "sunrise reckoning places the full moon"), _GT),
    ("#2048 sharad-purnima-2027: CI2 rewords the key phrase so no page carries it", _T, _CI2,
         _CI2.replace("sunrise reckoning places", "sunrise count places"), _LINES),
    ("#2048 sharad-purnima-2027: CI2 drops New Delhi", _T, _CI2, _CI2.replace(", in New Delhi", ""), _SENT),
    ("#2048 sharad-purnima-2027: CI2 says this site's calendar follows the sunrise count", _T, _CI2,
         _CI2.replace("This site&rsquo;s sunrise reckoning places", "This site&rsquo;s calendar follows the sunrise count and places"), _RULE),
    ("#2048 sharad-purnima-2027: CI3 says Drik lists one of the two days", _T, _CI3, _CI3.replace("each of these two days", "one of these two days"), _SENT),
    ("#2048 sharad-purnima-2027: CI3 chooses Friday", _T, _CI3,
         _CI3.replace("this page does not choose between them", "this page chooses Friday"), _SENT),
    ("#2048 sharad-purnima-2027: CI3 calls Drik wrong", _T, _CI3, _CI3.replace("them.</p>", "them, since Drik is wrong.</p>"), _RULE),
    ("#2048 sharad-purnima-2027: CI3 says the sunrise rule gives Thursday", _T, _CI3, _CI3.replace("gives Friday", "gives Thursday"), _SENT),
    ("#2048 sharad-purnima-2027: the labelled callout loses its label", _T, '<div class="callout-label">In short</div>',
         '<div class="callout-label">Summary</div>', _SENT),
    ("#2048 sharad-purnima-2027: the tip callout loses its Panchang link", _T, '<a href="/panchang">Open the Panchang</a>',
         "Open the Panchang", _LNK),
    ("#2048 sharad-purnima-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:21 IST.</p>", _DIG),
    # --- the date paragraph -------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: D2 says the festivals page lists the Friday", _T, _D2, _D2.replace("the Thursday", "the Friday"), _SENT),
    ("#2048 sharad-purnima-2027: D2 unlinks the festivals page", _T, _D2, _D2.replace('<a href="/festivals">festivals page</a>', "festivals page"), _LNK),
    ("#2048 sharad-purnima-2027: D2 says the festivals page follows Drik", _T, _D2, _D2.replace("as Drik Panchang does", "because it follows Drik Panchang"), _RULE),
    ("#2048 sharad-purnima-2027: D2 links a /learn page", _T, _D2, _D2.replace("does.</p>", 'does. See <a href="/learn/diwali-2027/">Diwali</a>.</p>'), _LNK),
    ("#2048 sharad-purnima-2027: D2 names Sharad Purnima a fourth time", _T, _D2, _D2.replace("does.</p>", "does, as Sharad Purnima.</p>"), _CNT),
    # --- the tithi: the ordinal, the degree, the paksha ----------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: R1 calls Purnima the fourteenth tithi", _T, "is the fifteenth and last tithi", "is the fourteenth and last tithi", _SENT),
    ("#2048 sharad-purnima-2027: R1 makes the fortnight the waning half", _T, "of the waxing, Shukla, fortnight", "of the waning, Krishna, fortnight", _SENT),
    ("#2048 sharad-purnima-2027: R1 calls the Purnima the New Moon", _T, "labels it the Full Moon", "labels it the New Moon", _SENT),
    ("#2048 sharad-purnima-2027: R1 drops 'classical'", _T, "and the classical table labels it", "and the table labels it", _CNT),
    ("#2048 sharad-purnima-2027: R1B says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 sharad-purnima-2027: R1B measures the tithi between the Moon and the Ascendant", _T, "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 sharad-purnima-2027: R2 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 sharad-purnima-2027: R2 says a tithi never spans two days", _T, "and a tithi can span two civil days.", "and a tithi never spans two civil days.", _SENT),
    ("#2048 sharad-purnima-2027: R2 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 sharad-purnima-2027: R2B puts Purnima at Thursday's sunrise", _T, "at Thursday&rsquo;s sunrise is Shukla Chaturdashi", "at Thursday&rsquo;s sunrise is Shukla Purnima", _SENT),
    ("#2048 sharad-purnima-2027: R2B puts Chaturdashi at Friday's sunrise", _T, "at Friday&rsquo;s sunrise it is Purnima.", "at Friday&rsquo;s sunrise it is Shukla Chaturdashi.", _SENT),
    ("#2048 sharad-purnima-2027: R2B moves Thursday's tithi to the waning half", _T, "is Shukla Chaturdashi, the 14th tithi", "is Krishna Chaturdashi, the 14th tithi", _SENT),
    ("#2048 sharad-purnima-2027: R2B calls the Chaturdashi the 29th tithi (an ordinal the page may not print)", _T, "the 14th tithi, and at Friday", "the 29th tithi, and at Friday", _DIG),
    ("#2048 sharad-purnima-2027: R2B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 sharad-purnima-2027: R2B prints the tithi indices", _T, "the 14th tithi, and at", "the 14th tithi (index 13), and at", _BAN),
    ("#2048 sharad-purnima-2027: R2C says Thursday", _T, "the Purnima tithi falls on Friday in New Delhi", "the Purnima tithi falls on Thursday in New Delhi", _SENT),
    ("#2048 sharad-purnima-2027: R2C drops the New Delhi qualifier", _T, "falls on Friday in New Delhi.", "falls on Friday.", _SENT),
    ("#2048 sharad-purnima-2027: R2C says the rule decides", _T, "So by the sunrise rule, the Purnima tithi falls on Friday in New Delhi.",
         "So the sunrise rule decides: the Purnima tithi falls on Friday in New Delhi.", _RULE),
    ("#2048 sharad-purnima-2027: R2C is removed", _T, " So by the sunrise rule, the Purnima tithi falls on Friday in New Delhi.", "", _SENT),
    # --- W1: the window words ----------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: W1 moves the start to Thursday morning", _T, "beginning on Thursday evening, after Thursday&rsquo;s sunset in New Delhi",
         "beginning on Thursday morning, after Thursday&rsquo;s sunrise in New Delhi", _SENT),
    ("#2048 sharad-purnima-2027: W1 moves the start to Thursday night", _T, "beginning on Thursday evening,", "beginning on Thursday night,", _BAN),
    ("#2048 sharad-purnima-2027: W1 moves the start to Wednesday", _T, "beginning on Thursday evening, after Thursday&rsquo;s sunset",
         "beginning on Wednesday evening, after Wednesday&rsquo;s sunset", _SENT),
    ("#2048 sharad-purnima-2027: W1 moves the end to Friday afternoon", _T, "ending on Friday evening, after Friday&rsquo;s sunset",
         "ending on Friday afternoon, before Friday&rsquo;s sunset", _SENT),
    ("#2048 sharad-purnima-2027: W1 says the end is before Friday's sunset", _T, "after Friday&rsquo;s sunset, so it lasts",
         "before Friday&rsquo;s sunset, so it lasts", _SENT),
    ("#2048 sharad-purnima-2027: W1 moves the end to Saturday", _T, "ending on Friday evening", "ending on Saturday evening", _SENT),
    ("#2048 sharad-purnima-2027: W1 says it lasts 25 hours", _T, "a little over 24 hours", "a little over 25 hours", _DIG),
    ("#2048 sharad-purnima-2027: W1 says it lasts nearly a day", _T, "so it lasts a little over 24 hours", "so it lasts nearly a day", _SENT),
    ("#2048 sharad-purnima-2027: W1 prints the start as a clock time", _T, "beginning on Thursday evening,", "beginning at 18:49 on Thursday,", _DIG),
    ("#2048 sharad-purnima-2027: W1 drops the New Delhi qualifier on the start", _T, "Thursday&rsquo;s sunset in New Delhi, and ending", "Thursday&rsquo;s sunset, and ending", _SENT),
    ("#2048 sharad-purnima-2027: W1B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; the times", "The times", _SENT),
    ("#2048 sharad-purnima-2027: W1B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 sharad-purnima-2027: W1B says the times agree to within two hours", _T, "to within about two minutes", "to within about two hours", _SENT),
    ("#2048 sharad-purnima-2027: W1B prints the minutes as digits", _T, "to within about two minutes", "to within about 2 minutes", _DIG),
    ("#2048 sharad-purnima-2027: W1B prints Drik's own clock time", _T, "agree with them to within about two minutes", "agree with them (Drik prints 07:16 PM) to within about two minutes", _DIG),
    ("#2048 sharad-purnima-2027: W1 is merged into the R2 paragraph", _T, "in New Delhi.</p>\n\n<p>This site&rsquo;s ephemeris", "in New Delhi. This site&rsquo;s ephemeris", _SENT),
    # --- T1: two days, no choice, no why ---------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: T1 says the Purnima spans one day", _T, "The Purnima spans two civil days, Thursday and Friday.", "The Purnima spans one civil day, Thursday.", _SENT),
    ("#2048 sharad-purnima-2027: T1 spans Friday and Saturday", _T, "two civil days, Thursday and Friday.", "two civil days, Friday and Saturday.", _SENT),
    ("#2048 sharad-purnima-2027: T1B swaps the two sources", _T, _T1B, "Drik Panchang lists Sharad Purnima on the Friday and Ashwina Purnima on the Thursday, and the sunrise rule gives Thursday.", _SENT),
    ("#2048 sharad-purnima-2027: T1B says Drik lists Ashwina Purnima on the Thursday too", _T, _T1B,
         "Drik Panchang lists Sharad Purnima and Ashwina Purnima on the Thursday, and the sunrise rule gives Friday.", _SENT),
    ("#2048 sharad-purnima-2027: T1B says why (because Drik follows moonrise)", _T, _T1B,
         "Drik Panchang lists Sharad Purnima on the Thursday because Drik Panchang follows moonrise, and the sunrise rule gives Friday.", _RULE),
    ("#2048 sharad-purnima-2027: T1B names Ashwina Purnima as the night one", _T, _T1B, _T1B.replace("Ashwina Purnima on the Friday", "the night one on the Friday"), _RULE),
    ("#2048 sharad-purnima-2027: T1C is removed", _T, " " + _T1C, "", _SENT),
    ("#2048 sharad-purnima-2027: T1C says why Drik lists the Thursday (moonrise to nishita)", _T, _T1C,
         "Drik Panchang lists the Thursday because the Purnima prevails from moonrise to nishita.", _BAN),
    ("#2048 sharad-purnima-2027: T1C calls Drik wrong", _T, _T1C, "Drik is wrong to list the Thursday.", _RULE),
    ("#2048 sharad-purnima-2027: T1C calls Drik right", _T, _T1C, "Drik is right to list the Thursday.", _RULE),
    ("#2048 sharad-purnima-2027: T1C explains the gap as a calendar that uses another test", _T, _T1C,
         "A calendar that uses another test lists the Thursday.", _RULE),
    ("#2048 sharad-purnima-2027: T1C says Drik uses a different rule", _T, _T1C, "Drik Panchang uses a different rule.", _RULE),
    ("#2048 sharad-purnima-2027: T1C says Drik follows the night", _T, _T1C, "Drik Panchang follows the night.", _BAN),
    ("#2048 sharad-purnima-2027: T1C chooses Thursday", _T, "and does not choose between the two days.", "and chooses Thursday.", _SENT),
    # --- N1 and the closing callout -------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: N1 names Kolkata", _T, "This page reads New Delhi only;", "This page reads Kolkata only;", _BAN),
    ("#2048 sharad-purnima-2027: N1 drops its Panchang link", _T, _N1_P, _N1_P.replace('<a href="/panchang">Panchang</a>', "Panchang"), _LNK),
    ("#2048 sharad-purnima-2027: N1 is removed", _T, _N1_P, "", _SENT),
    ("#2048 sharad-purnima-2027: the closing callout carries another year", _T, "and the page carries 2027 only", "and the page carries 2027 and 2028", _DIG),
    ("#2048 sharad-purnima-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 sharad-purnima-2027: the closing callout calls the Thursday date this site's own", _T, "The Thursday date is Drik Panchang&rsquo;s for New Delhi.",
         "The Thursday date is this site&rsquo;s own for New Delhi.", _SENT),
    ("#2048 sharad-purnima-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 sharad-purnima-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/diwali-2027/">Diwali</a>.</p>', _LNK),
    ("#2048 sharad-purnima-2027: the closing callout links Karva Chauth", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/karva-chauth-2026/">Karva Chauth</a>.</p>', _LNK),
    ("#2048 sharad-purnima-2027: the closing callout adds kheer in the moonlight", _T, *_add("Kheer is left in the moonlight.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds the Kojagari vigil", _T, *_add("Many keep the Kojagari vigil (jagaran).", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Lakshmi", _T, *_add("Lakshmi is said to move about.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Krishna and the gopis", _T, *_add("Krishna and the gopis are remembered.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Braj and the Maharaas", _T, *_add("In Braj it is the Maharaas.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds ayurveda", _T, *_add("Ayurveda uses the practice for pitta complaints.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds the medicinal rays", _T, *_add("The rays are medicinal.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds snan and daan", _T, *_add("Snan and daan are done.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds 'the night one'", _T, *_add("This is the night one.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds the night", _T, *_add("It is the night of the full moon.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds moonrise", _T, *_add("The window is from moonrise.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds nishita", _T, *_add("The window ends at nishita.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds midnight", _T, *_add("The Purnima is running at midnight.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a rite", _T, *_add("The rite is kept on the Thursday.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a puja and a vrat", _T, *_add("A puja and a vrat are kept.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a fast", _T, *_add("A fast is kept through the day.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds lamps and worship", _T, *_add("Lamps are lit and Lakshmi is worshipped.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Navratri", _T, *_add("Navratri ends before it.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Dussehra", _T, *_add("Dussehra comes five days before.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Diwali", _T, *_add("Diwali follows it.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Karwa Chauth", _T, *_add("Karwa Chauth is four days on.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Pratipada", _T, *_add("The Pratipada follows it.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Kaumudi", _T, *_add("Kaumudi is another name.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Anvadhan and Ishti", _T, *_add("Anvadhan and Ishti are also listed.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Chaturmasa", _T, *_add("It falls in Chaturmasa.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds purnimanta and amanta", _T, *_add("That is the purnimanta count; the amanta count differs.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds Sharad as a season", _T, *_add("Sharad is the season of clear skies.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds autumn", _T, *_add("It falls in the autumn.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds 'opposite the Sun'", _T, *_add("The Moon is opposite the Sun.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Purnima is auspicious.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds favourable", _T, *_add("It is a favourable day.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds an avoid-list", _T, *_add("Avoid a wedding on the Purnima.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 18:49 IST.", _DIG)),
    ("#2048 sharad-purnima-2027: the closing callout adds an hour count", _T, *_add("It lasts 25 hours.", _DIG)),
    ("#2048 sharad-purnima-2027: the closing callout adds Saturday", _T, *_add("Saturday is the day after.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout dates the Wednesday", _T, *_add("Wednesday is 13 October.", _DIG)),
    ("#2048 sharad-purnima-2027: the closing callout adds Kolkata", _T, *_add("In Kolkata the tithi is the same.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a region", _T, *_add("In South India it is the same day.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds the lord", _T, *_add("Saturn is the lord of the tithi.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds the tithi index", _T, *_add("The tithi index is 14.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a nakshatra", _T, *_add("The Moon is in Revati nakshatra.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout names Drik's rule", _T, *_add("Drik Panchang follows the sunrise rule.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout says Drik uses moonrise", _T, *_add("Drik Panchang uses moonrise.", _RULE)),
    ("#2048 sharad-purnima-2027: the closing callout says it always gives the day", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a tithi after the Purnima", _T, *_add("The Pratipada then begins the waning fortnight.", _BAN)),
    ("#2048 sharad-purnima-2027: the closing callout adds a fifth Sharad Purnima", _T, *_add("Sharad Purnima is the name.", _CNT)),
    ("#2048 sharad-purnima-2027: the closing callout adds a third Ashwina", _T, *_add("Ashwina is the month.", _CNT)),
    # --- the template's audit comment ------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the date-source stamp comment is removed", _T, "re-fetched 2026-12-22 by frontend-engineer", "fetched by someone", _SENT),
    ("#2048 sharad-purnima-2027: the not-read note is removed", _T, "OWN festival rule page was NOT read, so Drik's rule", "OWN festival rule page was read, so Drik's rule", _SENT),
    ("#2048 sharad-purnima-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-22 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry row ---------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves to 15 October (the row test)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-15"), _ROW),
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves to 15 October (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-15"), _TAB),
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves to 13 October (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-13"), _WIN),
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves (the strip order)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-13"), _INB),
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves (the date gate)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-13"), _GT),
    ("#2048 sharad-purnima-2027: the festival registry row's 2027 date moves (the panchang box)", _FR, _REG_D,
         _REG_D.replace("2027-10-14", "2027-10-15"), _PAN),
    ("#2048 sharad-purnima-2027: the festival registry row's 2026 date moves to the sunrise-Purnima day (the night-before datum)", _FR, _REG_D,
         _REG_D.replace("2026-10-25", "2026-10-26"), _ROW),
    ("#2048 sharad-purnima-2027: the festival registry row's 2028 date moves (the year-blind shadow)", _FR, _REG_D,
         _REG_D.replace("2028-10-02", "2028-10-03"), _INB),
    ("#2048 sharad-purnima-2027: the festival registry row's rule is no longer Ashwina Purnima", _FR, _REG_RULE,
         _REG_RULE.replace("Ashwina Purnima", "Kartika Purnima"), _ROW),
    ("#2048 sharad-purnima-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         'observance_window="sunrise",', _ROW),
    ("#2048 sharad-purnima-2027: the festival registry row's name no longer matches the page's registry source", _FR, _REG_NAME,
         'name_en="Sharad Purnima",', _ROW),
    ("#2048 sharad-purnima-2027: the festival registry row's slug no longer matches the article", _FR,
         '        slug="sharad-purnima",\n        name_en="Sharad Purnima (Kojagari)",',
         '        slug="kojagari-purnima",\n        name_en="Sharad Purnima (Kojagari)",', _INB),
    ("#2048 sharad-purnima-2027: the festival registry row's note_en loses the moonlight (the panchang box ships it)", _FR, _REG_NOTE,
         'note_en="The Ashwina full moon night; by custom kheer is left in the sun,', _PAN),
    ("#2048 sharad-purnima-2027: the card lookup requires another year", _FR, '    prefix = fest.slug + "-"\n',
         '    prefix = fest.slug + "-2026"\n', _INB),
    # --- the date gate's resolver (named here so the page's claims are red too) ------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the date gate's resolver looks for Shukla Chaturdashi (index 13) instead of Purnima", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 14:", "if lunar_dates._tithi_index_at_sunrise(day) == 13:", _GT),
    ("#2048 sharad-purnima-2027: the date gate's resolver reads the registry day instead of the sunrise day", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 14:", "if True:", _ROW),
    ("#2048 sharad-purnima-2027: the date gate's phrase key is shortened to ordinary prose", _GATE,
         'sources["sunrise reckoning places the purnima"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(', _ROW),
    # --- the registry entry ---------------------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 1 moves Drik's date to 15 October", _R,
         "Drik Panchang (New Delhi) lists Sharad Purnima on Thursday, 14 October 2027, in Ashwina, Shukla Purnima. This site's",
         "Drik Panchang (New Delhi) lists Sharad Purnima on Friday, 15 October 2027, in Ashwina, Shukla Purnima. This site's", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 1 chooses a day", _R, _FAQ1_A,
         _FAQ1_A.replace("this page does not choose between them", "this page chooses the Friday"), _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 1 calls Drik wrong", _R, _FAQ1_A, _FAQ1_A + " Drik is wrong.", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 1 pastes the registry's kheer copy", _R, _FAQ1_A,
         _FAQ1_A + " Kheer is left in the moonlight.", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 moves the start to Thursday morning", _R,
         "beginning on Thursday evening, after Thursday's sunset in New Delhi, and ending",
         "beginning on Thursday morning, after Thursday's sunrise in New Delhi, and ending", _WIN),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 moves the end to Friday afternoon", _R,
         "ending on Friday evening, after Friday's sunset, so it lasts a little over 24 hours (computed here",
         "ending on Friday afternoon, so it lasts a little over 24 hours (computed here", _WIN),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 says over 25 hours", _R, "so it lasts a little over 24 hours (computed here",
         "so it lasts a little over 25 hours (computed here", _WIN),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 drops the computed-here disclosure", _R,
         _FAQ2_WIN, _FAQ2_WIN.replace(" (computed here, not taken from Drik Panchang)", ""), _WIN),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 puts Purnima at Thursday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("Shukla Chaturdashi", "Shukla Purnima"), _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 puts Chaturdashi at Friday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("it is Purnima", "it is Shukla Chaturdashi"), _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 gives Drik the sunrise rule", _R,
         "Drik Panchang lists Sharad Purnima on the Thursday and Ashwina Purnima on the Friday, and the sunrise rule gives Friday. This page",
         "Drik Panchang lists Sharad Purnima on the Thursday and Ashwina Purnima on the Friday, and applies the same rule. This page", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 says why Drik lists the Thursday", _R, _FAQ2_END,
         "Drik Panchang lists the Thursday because the Purnima prevails at moonrise.", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 drops its final disclaimer", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 2 dates the Saturday", _R, "so it lasts a little over 24 hours (computed here",
         "so it lasts a little over 24 hours (Saturday 16 October follows) (computed here", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_UNIQ,
         _FAQ3_UNIQ.replace("It does not describe what is kept on this day, who keeps it", "It describes the kheer kept on this day, and who keeps it"), _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 3 drops the Thursday attribution", _R,
         "The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Friday",
         "The Thursday date is correct. The sunrise-rule placement on Friday", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 3 question changes", _R,
         '"q": "What does this page not give?",\n                "a": "' + _FAQ3_UNIQ,
         '"q": "What does this page leave out?",\n                "a": "' + _FAQ3_UNIQ, _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's FAQ 3 gains a because", _R, "This site has no sourced statement of any of these. The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Friday",
         "This site has no sourced statement of any of these, because none exists. The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Friday", _FAQ),
    ("#2048 sharad-purnima-2027: the registry entry's SEO description moves a date", _R,
         "Drik Panchang lists Thursday, 14 October; the sunrise rule in New Delhi gives Friday, 15 October. Why the two days differ.",
         "Drik Panchang lists Wednesday, 13 October; the sunrise rule in New Delhi gives Friday, 15 October. Why the two days differ.", _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's SEO title moves a date", _R, 'seo_title="Sharad Purnima 2027: 14 or 15 October",',
         'seo_title="Sharad Purnima 2027: 14 or 16 October",', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's title names Kojagari", _R,
         'title="Sharad Purnima 2027: Two Dates and How They Are Reckoned",', 'title="Kojagari Purnima 2027: Two Dates and How They Are Reckoned",', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's title claims the kheer", _R,
         'title="Sharad Purnima 2027: Two Dates and How They Are Reckoned",', 'title="Sharad Purnima 2027: Date and the Kheer",', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's summary gains a rite time", _R,
         'with no clock time and no window for any rite.",\n        seo_title="Sharad',
         'with the rite at 18:49 IST.",\n        seo_title="Sharad', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's related slugs gain Karva Chauth", _R,
         _SP_REL, 'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027", "karva-chauth-2026"),', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's related slugs gain Navratri", _R,
         _SP_REL, 'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027", "navratri-2027"),', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's related slugs lose Diwali", _R,
         _SP_REL, 'related=("mahalaya-amavasya-2027", "dussehra-2027", "karva-chauth-2027"),', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry's related slugs lose Mahalaya (the page no longer links back)", _R,
         _SP_REL, 'related=("dussehra-2027", "diwali-2027", "karva-chauth-2027"),', _INB),
    ("#2048 sharad-purnima-2027: the registry entry's hero path changes", _R, 'hero_image="/static/learn/sharad-purnima-2027/hero.svg",',
         'hero_image="/static/learn/dussehra-2027/hero.svg",', _HYG),
    ("#2048 sharad-purnima-2027: the registry entry opens the LLM path with a summary", _R, _SP_TAIL,
         _SP_TAIL.replace('llm_summary=""', 'llm_summary="Keypoints:\\n• Sharad Purnima 2027"'), _HYG),
    ("#2048 sharad-purnima-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Mahalaya's page, the sitemap, the index and the festivals card ---------------------------------------------------
    ("#2048 sharad-purnima-2027: Mahalaya's related slugs lose sharad-purnima-2027", _R, _MA_REL,
         'related=("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027"),', _INB),
    ("#2048 sharad-purnima-2027: Mahalaya's related slugs gain sharad-purnima-2027 twice", _R, _MA_REL,
         _MA_REL.replace('"sharad-purnima-2027"),', '"sharad-purnima-2027", "sharad-purnima-2027"),'), _INB),
    ("#2048 sharad-purnima-2027: Mahalaya's template is given a body link to this page", _MAT, "{# lastmod:",
         '<a href="/learn/sharad-purnima-2027/">Sharad Purnima 2027</a>{# lastmod:', _INB),
    ("#2048 sharad-purnima-2027: Mahalaya's template names Sharad Purnima", _MAT, _CLOSING_ANCHOR,
         _CLOSING_ANCHOR + " It is followed by Sharad Purnima.", _INB),
    ("#2048 sharad-purnima-2027: Mahalaya's template lastmod is bumped", _MAT, "{# lastmod: 2026-12-22 #}", "{# lastmod: 2026-12-23 #}", _INB),
    ("#2048 sharad-purnima-2027: Dussehra's template is given a body link to this page", _DST, "{# lastmod:",
         '<a href="/learn/sharad-purnima-2027/">Sharad Purnima 2027</a>{# lastmod:', _INB),
    # --- the corpus and the reference lines the page rests on -----------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the corpus gains a Sharad Purnima line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Sharad Purnima is the Ashwina full moon.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus gains a Kojagara line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Kojagara is the night of the vigil.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus gains a moonrise line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Moonrise decides the Purnima day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus gains a nishita line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Nishita is the midnight window.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus gains an Ashwina line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Ashwina is the month of the Sharad full moon.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus gains a kheer line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Kheer is set out in the moonlight.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 sharad-purnima-2027: the corpus Chaturdashi row changes", _K, "| 14th | 29th | Chaturdasi | Venus |", "| 14th | 28th | Chaturdasi | Venus |", _RULE),
    ("#2048 sharad-purnima-2027: the corpus Purnima row changes", _K, "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |",
         "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Moon |", _RULE),
    ("#2048 sharad-purnima-2027: the corpus Purnima row loses 'Full Moon'", _K, "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |",
         "| 15th | — | Paurnami / Paurnimasya / Poornima | Saturn |", _COR),
    ("#2048 sharad-purnima-2027: the corpus Shukla column header changes", _K, "| Shukla | Krishna | Name (Rao's spellings) | Lord |",
         "| Krishna | Shukla | Name (Rao's spellings) | Lord |", _RULE),
    ("#2048 sharad-purnima-2027: the corpus sunrise-rule line changes", _K, '> "Look at the sunrise to determine a Tithi.',
         '> "Look at the moonrise to determine a Tithi.', _RULE),
    ("#2048 sharad-purnima-2027: the corpus tithi definition changes", _K, 'changes by exactly 12°."', 'changes by exactly 10°."', _RULE),
    ("#2048 sharad-purnima-2027: the corpus paksha line changes", _K, "Sukla/Suddha paksha is waxing, Moon ahead of Sun by 0°–180°;",
         "Sukla/Suddha paksha is waning, Moon ahead of Sun by 0°–180°;", _RULE),
    # --- the hero ----------------------------------------------------------------------------------------------------------------------------------------
    ("#2048 sharad-purnima-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + '\n  <circle cx="160" cy="160" r="20" fill="#C8A44D"/>', _HERO),
    ("#2048 sharad-purnima-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + '\n  <text x="160" y="300">Kojagari</text>', _HERO),
    ("#2048 sharad-purnima-2027: the hero loses its first tick", _H, _HERO_T1, "", _HERO),
    ("#2048 sharad-purnima-2027: the hero loses its second tick", _H, _HERO_T2, "", _HERO),
    ("#2048 sharad-purnima-2027: the hero gains a third tick", _H, _HERO_T2, _HERO_T2 + '    <path d="M260 70L260 250"/>\n', _HERO),
    ("#2048 sharad-purnima-2027: the hero's first tick is not vertical", _H, "M110 70L110 250", "M110 70L120 250", _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar begins on the first tick", _H, '<rect x="150" y="150" width="110"', '<rect x="108" y="150" width="152"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar begins on the second tick", _H, '<rect x="150" y="150" width="110"', '<rect x="208" y="150" width="110"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar begins before the first tick", _H, '<rect x="150" y="150" width="110"', '<rect x="60" y="150" width="200"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar stops before the second tick", _H, 'width="110" height="20"', 'width="40" height="20"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar ends on the second tick", _H, 'width="110" height="20"', 'width="62" height="20"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar is a square", _H, 'width="110" height="20"', 'width="20" height="20"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's ticks are no longer gold", _H, 'stroke="#C8A44D" stroke-width="4"', 'stroke="#9E2B25" stroke-width="4"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar is gold, not dark", _H, 'fill="#140F1C"/>', 'fill="#C8A44D"/>', _HERO),
    ("#2048 sharad-purnima-2027: the hero's ticks are thick", _H, 'stroke-width="4" stroke-linecap', 'stroke-width="14" stroke-linecap', _HERO),
    ("#2048 sharad-purnima-2027: the hero's bar pokes out of the ticks' span", _H, '<rect x="150" y="150"', '<rect x="150" y="60"', _HERO),
    ("#2048 sharad-purnima-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "states no date, time or verdict", "states the date", _HERO),
    ("#2048 sharad-purnima-2027: the hero's title and description ids no longer match", _H, '<title id="title-sp27">', '<title id="title-sp26">', _HERO),
    ("#2048 sharad-purnima-2027: the hero's title names Kojagari", _H, '<title id="title-sp27">Sharad Purnima 2027</title>',
         '<title id="title-sp27">Kojagari Purnima 2027</title>', _HERO),
]
