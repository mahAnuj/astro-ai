"""#2048 (slice 29): /learn/karva-chauth-2027/ -- TWO dates and no choice between them (Monday, 18 October 2027, Drik
Panchang, the registry's karva-chauth row, "Kartika Krishna Chaturthi"; Tuesday, 19 October 2027, this site's sunrise reckoning
at New Delhi), how the sunrise rule is applied (Tritiya at Monday's sunrise, Chaturthi at Tuesday's, exactly one sunrise
inside), the two month names Drik prints (Kartika, Ashwina), and nothing else.

Each row breaks one claim the page or its registry entry makes (either date moved or its weekday or source dropped, the dated
lines' key phrases dropped so the date gate can no longer attribute them, the registry row's dates, rule and window, the
tithi's degree or ordinal changed, the sunrise tithis moved, the window words moved off the ephemeris, the "does not choose"
and "does not say why" sentences turned into a verdict or a rule for Drik, the month sentences stripped of Drik or given a
classical voice, a fast / husband / sargi / katha / sieve / arghya / pot / Shiva / Parvati / Ganesha / Kartikeya / Sankashti /
Ahoi / Karak / puja / Diwali / Dhanteras / Navratri / moonrise / auspicious / clock time / Wednesday / city / lord injected into
the closing callout, the registry entry's FAQ and SEO and related slugs and hero, the LLM path opened, Sharad Purnima's
`related` losing or doubling this slug, the festivals-card shadow flipped, the corpus given a source for the festival, the
panchang box copy, the hero, the date gate's own resolver) and names the test in tests/test_karva_chauth_2027_claims.py that
must go red. Written with the page so the gate is proven able to fail, not assumed. The rows are the key rows per group;
every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Dhanteras 2027 entry
(scripts/mutations/2026_12_23_2048_dhanteras_2027.py, slice 30) now owns that anchor and this file's row ends at that slug
instead (the same hand-over slices 17 to 29 made). This entry's `related` is also the host of the slice-30 inbound edge: it
gained dhanteras-2027 as its fourth card, so the five related rows carry it. The festival_registry.py
rows only mutate the sandbox copy; the slice does not edit that file (#1764). The article count (109 since slice 30) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. The date gate's own
resolver is covered by 2026_12_22_2048_sunrise_chaturthi_date_source.py; the rows on it here name THIS file's tests, so a
resolver that moves the Tuesday date turns the page's claims red as well."""

_T = "src/astro_ai/templates/learn/karva-chauth-2027.html"
_SPT = "src/astro_ai/templates/learn/sharad-purnima-2027.html"
_DST = "src/astro_ai/templates/learn/diwali-2027.html"
_OLD = "src/astro_ai/templates/learn/karva-chauth-2026.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_GATE = "scripts/verify_learn_article_dates.py"
_H = "src/astro_ai/static/learn/karva-chauth-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_kc_registry_row_the_weekdays_the_ephemeris_and_the_one_year_finding_in_every_year"
_TAB = "test_kc_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_chaturthi_and_other_cities_agree"
_WIN = "test_kc_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_kc_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_LINES = "test_kc_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique"
_GT = "test_kc_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red"
_RULE = "test_kc_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik"
_DIG = "test_kc_only_18_and_19_october_2027_and_these_digits_are_printed"
_CNT = "test_kc_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_kc_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_MON = "test_kc_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus"
_HYG = "test_kc_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_kc_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_kc_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_kc_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_kc_sharad_links_here_the_edge_reaches_the_sitemap_the_index_and_the_card_still_links_the_2026_page"
_PAN = "test_kc_the_panchang_pages_show_monday_as_tritiya_and_tuesday_as_chaturthi_and_the_registry_copy_as_it_ships"
_HERO = "test_kc_the_hero_is_two_gold_ticks_and_one_short_dark_bar_lying_across_only_the_second"
_COR = "test_kc_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_CI1 = ('<p>Drik Panchang (New Delhi) lists Karva Chauth on <strong>Monday, 18 October 2027</strong>, in Kartika, '
        'Krishna Chaturthi.</p>')
_CI2 = ('<p>This site&rsquo;s sunrise reckoning places the Chaturthi tithi on <strong>Tuesday, 19 October 2027</strong>, in '
        'New Delhi.</p>')
_CI3 = ('<p>The two sources name different days, and the sunrise rule gives Tuesday; this page does not choose between '
        'them.</p>')
_D2 = ('<p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the Monday as Karva Chauth, as Drik Panchang does; '
       'Drik Panchang spells the name Karwa Chauth.</p>')
_W1 = ('This site&rsquo;s ephemeris reads the Chaturthi as beginning on Monday evening, just after Monday&rsquo;s sunset in New '
       'Delhi, and ending on Tuesday afternoon, about an hour before Tuesday&rsquo;s sunset, so it lasts a little under 23 hours.')
_T1B = "Drik Panchang lists Karva Chauth on the Monday, and the sunrise rule gives Tuesday."
_T1C = "This page does not say why Drik Panchang lists Monday and does not choose between the two days."
_M1B = ('In the amanta reckoning a month begins just after the New Moon; in the other, which the classical text calls suklanta '
        'and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.')
_M1C = ('Drik Panchang names the month of this day Kartika, and says that the amanta reckoning, followed in Gujarat, '
        'Maharashtra and southern India, calls the same month Ashwina, and that the day is the same in every state.')
_M1D = ('These are Drik Panchang&rsquo;s names, not a classical statement, and this page does not say which reckoning to '
        'follow.')
_N1_P = '<p>This page reads New Delhi only; for another city, use the <a href="/panchang">Panchang</a>.</p>\n\n'
_CLOSING_ANCHOR = "and it does not say which of the two days to keep."
_CLOSE_END = 'see the <a href="/festivals">festivals page</a>.</p>'
_HERO_T1 = '    <path d="M110 70L110 250"/>\n'
_HERO_T2 = '    <path d="M210 70L210 250"/>\n'
_HERO_BAR = '  <rect x="145" y="150" width="80" height="20" rx="10" ry="10" fill="#140F1C"/>'
_REG_D = 'dates={2026: "2026-10-29", 2027: "2027-10-18", 2028: "2028-10-07"},'
_REG_RULE = 'rule="Kartika Krishna Chaturthi (purnimanta)",'
_REG_OBS = 'observance_window="moonrise",'
_REG_NAME = 'name_en="Karva Chauth",\n        name_hi="करवा चौथ",'
_REG_NOTE = 'note_en="Married women fast for the long life of their husband. Sight the moon, then break the fast.",'
_SP_REL = 'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027"),'
_KC_REL = 'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),'
_KC_TAIL = ('        llm_summary="",\n        qa_status="unaudited",\n    ),\n    Article(\n'
            '        slug="dhanteras-2027"')
_FAQ1_A = ("The two sources name different days, and the sunrise rule gives Tuesday; this page does not choose between them.")
_FAQ2_WIN = ("reads the Chaturthi as beginning on Monday evening, just after Monday's sunset in New Delhi, and ending on "
             "Tuesday afternoon, about an hour before Tuesday's sunset, so it lasts a little under 23 hours (computed here, not "
             "taken from Drik Panchang)")
_FAQ2_TITH = ("By that rule, in New Delhi the tithi at Monday's sunrise is Krishna Tritiya, the third tithi of the waning "
              "fortnight, and at Tuesday's sunrise it is Krishna Chaturthi, the fourth.")
_FAQ2_END = "This page does not say why Drik Panchang lists Monday and does not choose between the two days."
# FAQ 3 of this entry and of Sharad Purnima 2027 open with the same sentences; the tail names this entry's Monday.
_FAQ3_A = ("It does not describe what is kept on this day, who keeps it, or how it relates to any other day. It does not say "
           "which hours of any day suit any rite, and it does not say which of the two days to keep. This site has no sourced "
           "statement of any of these.")
_FAQ3_UNIQ = _FAQ3_A + " The Monday date"


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's "which of the two days to keep" clause."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


MUTATIONS = [
    # --- the callout: the two dates, their weekdays and their sources ----------------------------------------------------
    ("#2048 karva-chauth-2027: CI1 moves Drik's date to 19 October", _T, _CI1,
         _CI1.replace("Monday, 18 October", "Tuesday, 19 October"), _SENT),
    ("#2048 karva-chauth-2027: CI1 moves Drik's date to 17 October", _T, _CI1,
         _CI1.replace("Monday, 18 October", "Sunday, 17 October"), _DIG),
    ("#2048 karva-chauth-2027: CI1 changes only Drik's weekday (the date gate reads Gate 2 red)", _T, _CI1,
         _CI1.replace("Monday,", "Tuesday,"), _GT),
    ("#2048 karva-chauth-2027: CI1 drops the festival name (the date gate can no longer attribute it)", _T, _CI1,
         _CI1.replace("lists Karva Chauth on", "lists the day on"), _GT),
    ("#2048 karva-chauth-2027: CI1 drops the festival name (the one-source-per-line pin)", _T, _CI1,
         _CI1.replace("lists Karva Chauth on", "lists the day on"), _LINES),
    ("#2048 karva-chauth-2027: CI1 drops the source", _T, _CI1, _CI1.replace("Drik Panchang (New Delhi) lists", "It lists"), _SENT),
    ("#2048 karva-chauth-2027: CI1 drops New Delhi", _T, _CI1, _CI1.replace(" (New Delhi)", ""), _SENT),
    ("#2048 karva-chauth-2027: CI1 moves the tithi to the waxing half", _T, _CI1, _CI1.replace("Krishna Chaturthi", "Shukla Chaturthi"), _SENT),
    ("#2048 karva-chauth-2027: CI1 names Ashwina as Drik's month", _T, _CI1, _CI1.replace("in Kartika,", "in Ashwina,"), _SENT),
    ("#2048 karva-chauth-2027: CI1 names the month Kartik (a bare month the corpus has no word for)", _T, _CI1,
         _CI1.replace("in Kartika,", "in Kartik,"), _BAN),
    ("#2048 karva-chauth-2027: CI1 carries a second date on its line", _T, _CI1,
         _CI1.replace("Krishna Chaturthi.</p>", "Krishna Chaturthi; and <strong>Tuesday, 19 October 2027</strong>.</p>"), _LINES),
    ("#2048 karva-chauth-2027: CI2 moves the site's date to 18 October (the date gate reads Gate 1 red)", _T, _CI2,
         _CI2.replace("Tuesday, 19 October", "Monday, 18 October"), _GT),
    ("#2048 karva-chauth-2027: CI2 moves the site's date to 20 October", _T, _CI2,
         _CI2.replace("Tuesday, 19 October", "Wednesday, 20 October"), _DIG),
    ("#2048 karva-chauth-2027: CI2 changes only the weekday to Wednesday", _T, _CI2, _CI2.replace("Tuesday,", "Wednesday,"), _SENT),
    ("#2048 karva-chauth-2027: CI2 drops the sunrise-reckoning phrase (Gate 3 can no longer attribute the date)", _T, _CI2,
         _CI2.replace("sunrise reckoning places the Chaturthi tithi", "sunrise reckoning places the fourth tithi"), _GT),
    ("#2048 karva-chauth-2027: CI2 rewords the key phrase so no page carries it", _T, _CI2,
         _CI2.replace("sunrise reckoning places", "sunrise count places"), _LINES),
    ("#2048 karva-chauth-2027: CI2 drops New Delhi", _T, _CI2, _CI2.replace(", in New Delhi", ""), _SENT),
    ("#2048 karva-chauth-2027: CI2 says this site's calendar follows the sunrise count", _T, _CI2,
         _CI2.replace("This site&rsquo;s sunrise reckoning places", "This site&rsquo;s calendar follows the sunrise count and places"), _RULE),
    ("#2048 karva-chauth-2027: CI3 says the sources agree", _T, _CI3, _CI3.replace("name different days", "name the same day"), _SENT),
    ("#2048 karva-chauth-2027: CI3 chooses Tuesday", _T, _CI3,
         _CI3.replace("this page does not choose between them", "this page chooses Tuesday"), _SENT),
    ("#2048 karva-chauth-2027: CI3 calls Drik wrong", _T, _CI3, _CI3.replace("them.</p>", "them, since Drik is wrong.</p>"), _RULE),
    ("#2048 karva-chauth-2027: CI3 says the sunrise rule gives Monday", _T, _CI3, _CI3.replace("gives Tuesday", "gives Monday"), _SENT),
    ("#2048 karva-chauth-2027: CI3 names Drik beside the sunrise rule", _T, _CI3,
         _CI3.replace("The two sources", "Drik Panchang and the sunrise rule"), _RULE),
    ("#2048 karva-chauth-2027: the labelled callout loses its label", _T, '<div class="callout-label">In short</div>',
         '<div class="callout-label">Summary</div>', _SENT),
    ("#2048 karva-chauth-2027: the tip callout loses its Panchang link", _T, '<a href="/panchang">Open the Panchang</a>',
         "Open the Panchang", _LNK),
    ("#2048 karva-chauth-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:23 IST.</p>", _DIG),
    # --- the date paragraph -------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: D2 says the festivals page lists the Tuesday", _T, _D2, _D2.replace("the Monday", "the Tuesday"), _SENT),
    ("#2048 karva-chauth-2027: D2 unlinks the festivals page", _T, _D2, _D2.replace('<a href="/festivals">festivals page</a>', "festivals page"), _LNK),
    ("#2048 karva-chauth-2027: D2 says the festivals page follows Drik", _T, _D2, _D2.replace("as Drik Panchang does;", "because it follows Drik Panchang;"), _RULE),
    ("#2048 karva-chauth-2027: D2 links a /learn page", _T, _D2, _D2.replace("Karwa Chauth.</p>", 'Karwa Chauth. See <a href="/learn/diwali-2027/">Diwali</a>.</p>'), _LNK),
    ("#2048 karva-chauth-2027: D2 names Karva Chauth a fourth time", _T, _D2, _D2.replace("Karwa Chauth.</p>", "Karwa Chauth, as Karva Chauth.</p>"), _CNT),
    ("#2048 karva-chauth-2027: D2 drops Drik's spelling note", _T, _D2, _D2.replace("; Drik Panchang spells the name Karwa Chauth", ""), _SENT),
    ("#2048 karva-chauth-2027: D2 prints Drik's spelling as the page's own name", _T, _D2, _D2.replace("lists the Monday as Karva Chauth", "lists the Monday as Karwa Chauth"), _CNT),
    # --- the tithi: the ordinal, the degree, the paksha ----------------------------------------------------------------------
    ("#2048 karva-chauth-2027: R1 calls Chaturthi the third tithi", _T, "Chaturthi is the fourth tithi of a fortnight.", "Chaturthi is the third tithi of a fortnight.", _SENT),
    ("#2048 karva-chauth-2027: R1B makes the fortnight the waxing half", _T, "In the waning, Krishna, fortnight", "In the waxing, Shukla, fortnight", _SENT),
    ("#2048 karva-chauth-2027: R1B calls Chaturthi the 4th tithi of the month", _T, "it is the 19th of the lunar month", "it is the 4th of the lunar month", _DIG),
    ("#2048 karva-chauth-2027: R1B calls Chaturthi the 18th tithi of the month", _T, "it is the 19th of the lunar month", "it is the 18th of the lunar month", _SENT),
    ("#2048 karva-chauth-2027: R1B counts 29 tithis in the month", _T, "month&rsquo;s 30 tithis", "month&rsquo;s 29 tithis", _DIG),
    ("#2048 karva-chauth-2027: R1B drops 'classical'", _T, "and the classical table gives it as", "and the table gives it as", _CNT),
    ("#2048 karva-chauth-2027: R1B drops the Chaviti spelling", _T, "Chaturthi, Chaviti or Chauth.", "Chaturthi or Chauth.", _SENT),
    ("#2048 karva-chauth-2027: R1B names the lord of the tithi", _T, "Chaturthi, Chaviti or Chauth.", "Chaturthi, Chaviti or Chauth, with Mercury as its lord.", _BAN),
    ("#2048 karva-chauth-2027: R1C says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 karva-chauth-2027: R1C measures the tithi between the Moon and the Ascendant", _T, "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 karva-chauth-2027: R2 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 karva-chauth-2027: R2 says a tithi never spans two days", _T, "and a tithi can span two civil days.", "and a tithi never spans two civil days.", _SENT),
    ("#2048 karva-chauth-2027: R2 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 karva-chauth-2027: R2B puts Chaturthi at Monday's sunrise", _T, "at Monday&rsquo;s sunrise is Krishna Tritiya", "at Monday&rsquo;s sunrise is Krishna Chaturthi", _SENT),
    ("#2048 karva-chauth-2027: R2B puts Tritiya at Tuesday's sunrise", _T, "at Tuesday&rsquo;s sunrise it is Krishna Chaturthi.", "at Tuesday&rsquo;s sunrise it is Krishna Tritiya.", _SENT),
    ("#2048 karva-chauth-2027: R2B moves Monday's tithi to the waxing half", _T, "is Krishna Tritiya, the third tithi", "is Shukla Tritiya, the third tithi", _SENT),
    ("#2048 karva-chauth-2027: R2B calls the Tritiya the second tithi", _T, "Krishna Tritiya, the third tithi of the waning", "Krishna Tritiya, the second tithi of the waning", _SENT),
    ("#2048 karva-chauth-2027: R2B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 karva-chauth-2027: R2B prints the tithi indices", _T, "the third tithi of the waning fortnight,", "the third tithi (index 17) of the waning fortnight,", _BAN),
    ("#2048 karva-chauth-2027: R2B prints the Chaturthi's lord", _T, "and at Tuesday&rsquo;s sunrise it is Krishna Chaturthi.", "and at Tuesday&rsquo;s sunrise it is Krishna Chaturthi, ruled by Mercury.", _BAN),
    ("#2048 karva-chauth-2027: R2C says Monday", _T, "the Chaturthi tithi falls on Tuesday in New Delhi", "the Chaturthi tithi falls on Monday in New Delhi", _SENT),
    ("#2048 karva-chauth-2027: R2C drops the New Delhi qualifier", _T, "falls on Tuesday in New Delhi.", "falls on Tuesday.", _SENT),
    ("#2048 karva-chauth-2027: R2C says the rule decides", _T, "So by the sunrise rule, the Chaturthi tithi falls on Tuesday in New Delhi.",
         "So the sunrise rule decides: the Chaturthi tithi falls on Tuesday in New Delhi.", _RULE),
    ("#2048 karva-chauth-2027: R2C is removed", _T, " So by the sunrise rule, the Chaturthi tithi falls on Tuesday in New Delhi.", "", _SENT),
    # --- W1: the window words ----------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: W1 moves the start to Monday morning", _T, "beginning on Monday evening, just after Monday&rsquo;s sunset in New Delhi",
         "beginning on Monday morning, just after Monday&rsquo;s sunrise in New Delhi", _SENT),
    ("#2048 karva-chauth-2027: W1 moves the start to Monday night", _T, "beginning on Monday evening,", "beginning on Monday night,", _BAN),
    ("#2048 karva-chauth-2027: W1 moves the start to Sunday", _T, "beginning on Monday evening, just after Monday&rsquo;s sunset",
         "beginning on Sunday evening, just after Sunday&rsquo;s sunset", _DIG),
    ("#2048 karva-chauth-2027: W1 says the start is a long time after Monday's sunset (the window pin)", _T,
         "just after Monday&rsquo;s sunset in New Delhi", "late on Monday evening, hours after Monday&rsquo;s sunset in New Delhi", _SENT),
    ("#2048 karva-chauth-2027: W1 says the start is before Monday's sunset", _T, "just after Monday&rsquo;s sunset in New Delhi",
         "just before Monday&rsquo;s sunset in New Delhi", _SENT),
    ("#2048 karva-chauth-2027: W1 moves the end to Tuesday evening", _T, "ending on Tuesday afternoon, about an hour before Tuesday&rsquo;s sunset",
         "ending on Tuesday evening, about an hour after Tuesday&rsquo;s sunset", _SENT),
    ("#2048 karva-chauth-2027: W1 moves the end to Tuesday morning", _T, "ending on Tuesday afternoon, about an hour before Tuesday&rsquo;s sunset",
         "ending on Tuesday morning, about an hour before Tuesday&rsquo;s sunrise", _SENT),
    ("#2048 karva-chauth-2027: W1 says the end is hours before Tuesday's sunset", _T, "about an hour before Tuesday&rsquo;s sunset",
         "about three hours before Tuesday&rsquo;s sunset", _BAN),
    ("#2048 karva-chauth-2027: W1 says the end is minutes before Tuesday's sunset", _T, "about an hour before Tuesday&rsquo;s sunset",
         "a few minutes before Tuesday&rsquo;s sunset", _BAN),
    ("#2048 karva-chauth-2027: W1 moves the end to Wednesday", _T, "ending on Tuesday afternoon", "ending on Wednesday afternoon", _SENT),
    ("#2048 karva-chauth-2027: W1 says it lasts 24 hours", _T, "a little under 23 hours", "a little under 24 hours", _DIG),
    ("#2048 karva-chauth-2027: W1 says it lasts a little over 23 hours", _T, "a little under 23 hours", "a little over 23 hours", _SENT),
    ("#2048 karva-chauth-2027: W1 says it lasts nearly a day", _T, "so it lasts a little under 23 hours", "so it lasts nearly a day", _SENT),
    ("#2048 karva-chauth-2027: W1 prints the start as a clock time", _T, "beginning on Monday evening,", "beginning at 17:52 on Monday,", _DIG),
    ("#2048 karva-chauth-2027: W1 drops the New Delhi qualifier on the start", _T, "Monday&rsquo;s sunset in New Delhi, and ending", "Monday&rsquo;s sunset, and ending", _SENT),
    ("#2048 karva-chauth-2027: W1B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; the times", "The times", _SENT),
    ("#2048 karva-chauth-2027: W1B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;", "taken from Drik Panchang;", _SENT),
    ("#2048 karva-chauth-2027: W1B says the times agree to within two hours", _T, "to within about two minutes", "to within about two hours", _SENT),
    ("#2048 karva-chauth-2027: W1B prints the minutes as digits", _T, "to within about two minutes", "to within about 2 minutes", _DIG),
    ("#2048 karva-chauth-2027: W1B prints Drik's own clock time", _T, "agree with them to within about two minutes", "agree with them (Drik prints 04:42 PM) to within about two minutes", _DIG),
    ("#2048 karva-chauth-2027: W1B drops the Tritiya", _T, "for the end of the Tritiya and of the Chaturthi", "for the end of the Chaturthi", _CNT),
    ("#2048 karva-chauth-2027: W1 is merged into the R2 paragraph", _T, "in New Delhi.</p>\n\n<p>This site&rsquo;s ephemeris", "in New Delhi. This site&rsquo;s ephemeris", _SENT),
    # --- T1: two days, no choice, no why ---------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: T1 says the Chaturthi spans one day", _T, "The Chaturthi spans two civil days, Monday and Tuesday.", "The Chaturthi spans one civil day, Monday.", _SENT),
    ("#2048 karva-chauth-2027: T1 spans Tuesday and Wednesday", _T, "two civil days, Monday and Tuesday.", "two civil days, Tuesday and Wednesday.", _SENT),
    ("#2048 karva-chauth-2027: T1B swaps the days", _T, _T1B, "Drik Panchang lists Karva Chauth on the Tuesday, and the sunrise rule gives Monday.", _SENT),
    ("#2048 karva-chauth-2027: T1B says why (because Drik follows moonrise)", _T, _T1B,
         "Drik Panchang lists Karva Chauth on the Monday because Drik Panchang follows moonrise, and the sunrise rule gives Tuesday.", _RULE),
    ("#2048 karva-chauth-2027: T1B gives Drik the sunrise rule", _T, _T1B, "Drik Panchang lists Karva Chauth on the Monday and applies the sunrise rule, which gives Tuesday.", _RULE),
    ("#2048 karva-chauth-2027: T1C is removed", _T, " " + _T1C, "", _SENT),
    ("#2048 karva-chauth-2027: T1C says why Drik lists the Monday (the moonrise rule of the registry)", _T, _T1C,
         "Drik Panchang lists Monday because the Chaturthi is set by moonrise rather than sunrise.", _BAN),
    ("#2048 karva-chauth-2027: T1C says why Drik lists the Monday (a rule claim)", _T, _T1C, "Drik Panchang lists Monday because Drik Panchang uses another rule.", _RULE),
    ("#2048 karva-chauth-2027: T1C calls Drik wrong", _T, _T1C, "Drik is wrong to list Monday.", _RULE),
    ("#2048 karva-chauth-2027: T1C calls Drik right", _T, _T1C, "Drik is right to list Monday.", _RULE),
    ("#2048 karva-chauth-2027: T1C explains the gap as a calendar that uses another test", _T, _T1C, "A calendar that uses another test lists Monday.", _RULE),
    ("#2048 karva-chauth-2027: T1C chooses Monday", _T, "and does not choose between the two days.", "and chooses Monday.", _SENT),
    ("#2048 karva-chauth-2027: T1C chooses Tuesday", _T, "and does not choose between the two days.", "and chooses Tuesday, which is correct.", _RULE),
    # --- the month paragraph: Drik's names and the corpus's one fork ---------------------------------------------------------------
    ("#2048 karva-chauth-2027: M1 says there are three ways to reckon a month", _T, "A lunar month can be reckoned in two ways.", "A lunar month can be reckoned in three ways.", _SENT),
    ("#2048 karva-chauth-2027: M1B makes the amanta month begin at the Full Moon", _T, "a month begins just after the New Moon;", "a month begins just after the Full Moon;", _SENT),
    ("#2048 karva-chauth-2027: M1B gives suklanta to Drik instead of the classical text", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta",
         "which Drik Panchang calls suklanta and the classical text calls purnimanta", _MON),
    ("#2048 karva-chauth-2027: M1B gives purnimanta a classical voice", _T, "and Drik Panchang calls purnimanta,", "and the classical text calls purnimanta,", _MON),
    ("#2048 karva-chauth-2027: M1B drops Drik from the purnimanta name", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta,",
         "which the classical text calls suklanta,", _CNT),
    ("#2048 karva-chauth-2027: M1B ends the month with the Krishna fortnight", _T, "a month ends with the Shukla fortnight, at the Full Moon.", "a month ends with the Krishna fortnight, at the New Moon.", _SENT),
    ("#2048 karva-chauth-2027: M1B calls the other reckoning vedic", _T, "in the other, which the classical text calls", "in the other, which the vedic text calls", _SENT),
    ("#2048 karva-chauth-2027: M1C gives the month names a classical voice", _T, "Drik Panchang names the month of this day Kartika", "The classical text names the month of this day Kartika", _MON),
    ("#2048 karva-chauth-2027: M1C names the month Kartik", _T, "names the month of this day Kartika,", "names the month of this day Kartik,", _BAN),
    ("#2048 karva-chauth-2027: M1C names the amanta month Ashwin", _T, "calls the same month Ashwina,", "calls the same month Ashwin,", _BAN),
    ("#2048 karva-chauth-2027: M1C drops Maharashtra from Drik's list", _T, "followed in Gujarat, Maharashtra and southern India,", "followed in Gujarat and southern India,", _SENT),
    ("#2048 karva-chauth-2027: M1C adds Punjab to Drik's list", _T, "followed in Gujarat, Maharashtra and southern India,", "followed in Gujarat, Punjab and southern India,", _BAN),
    ("#2048 karva-chauth-2027: M1C says south India", _T, "Maharashtra and southern India,", "Maharashtra and south India,", _BAN),
    ("#2048 karva-chauth-2027: M1C makes the day different in the amanta states", _T, "and that the day is the same in every state.", "and that the day differs in every state.", _SENT),
    ("#2048 karva-chauth-2027: M1C says the day is the same every year", _T, "and that the day is the same in every state.", "and that the day is the same every year.", _BAN),
    ("#2048 karva-chauth-2027: M1C names a third month", _T, "calls the same month Ashwina,", "calls the same month Ashwina or Bhadrapada,", _BAN),
    ("#2048 karva-chauth-2027: M1D drops 'not a classical statement'", _T, "These are Drik Panchang&rsquo;s names, not a classical statement, and", "These are Drik Panchang&rsquo;s names, and", _MON),
    ("#2048 karva-chauth-2027: M1D says which reckoning to follow", _T, "and this page does not say which reckoning to follow.", "and this page follows the amanta reckoning.", _RULE),
    ("#2048 karva-chauth-2027: M1D chooses the purnimanta reckoning", _T, "and this page does not say which reckoning to follow.", "and this page chooses the purnimanta reckoning.", _SENT),
    ("#2048 karva-chauth-2027: M1D names the names as the classical text's own", _T, "These are Drik Panchang&rsquo;s names,", "These are the classical text&rsquo;s names,", _MON),
    ("#2048 karva-chauth-2027: the month paragraph is removed", _T, "<p>A lunar month can be reckoned in two ways.", "<p>A lunar month can be reckoned in one way, but this page names no month.", _SENT),
    ("#2048 karva-chauth-2027: the month heading changes", _T, "<h2>Purnimanta and amanta are two reckonings</h2>", "<h2>The month of the day</h2>", _SENT),
    # --- N1 and the closing callout -------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: N1 names Kolkata", _T, "This page reads New Delhi only;", "This page reads Kolkata only;", _BAN),
    ("#2048 karva-chauth-2027: N1 drops its Panchang link", _T, _N1_P, _N1_P.replace('<a href="/panchang">Panchang</a>', "Panchang"), _LNK),
    ("#2048 karva-chauth-2027: N1 is removed", _T, _N1_P, "", _SENT),
    ("#2048 karva-chauth-2027: the closing callout carries another year", _T, "and the page carries 2027 only", "and the page carries 2027 and 2028", _DIG),
    ("#2048 karva-chauth-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 karva-chauth-2027: the closing callout calls the Monday date this site's own", _T, "The Monday date is Drik Panchang&rsquo;s for New Delhi.",
         "The Monday date is this site&rsquo;s own for New Delhi.", _SENT),
    ("#2048 karva-chauth-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 karva-chauth-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/diwali-2027/">Diwali</a>.</p>', _LNK),
    ("#2048 karva-chauth-2027: the closing callout links the older Karva Chauth page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/karva-chauth-2026/">Karva Chauth</a>.</p>', _LNK),
    ("#2048 karva-chauth-2027: the closing callout adds the fast for a husband's long life", _T, *_add("Married women fast for the long life of their husband.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds moon sighting", _T, *_add("Sight the moon, then break the fast.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the sieve", _T, *_add("The moon is viewed through a sieve.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds arghya", _T, *_add("Arghya is offered.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds sargi", _T, *_add("The day begins with sargi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds nirjala", _T, *_add("Strict observers keep it nirjala.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the katha", _T, *_add("The Karva Chauth katha is heard.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Veeravati", _T, *_add("The story of Veeravati is told.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the clay pot", _T, *_add("The clay pot is passed in the customary circle.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the karwa as a pot", _T, *_add("The karwa is a pot.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Shiva and Parvati", _T, *_add("Shiva and Parvati are worshipped.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Ganesha", _T, *_add("Ganesha is remembered on the Chaturthi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Kartikeya", _T, *_add("Kartikeya is remembered.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Sankashti", _T, *_add("It is also Sankashti Chaturthi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Ahoi Ashtami", _T, *_add("Ahoi Ashtami follows.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Karak Chaturthi", _T, *_add("It is also called Karak Chaturthi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a puja and a vrat", _T, *_add("A puja and a vrat are kept.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a rite", _T, *_add("The rite is kept on the Monday.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds lamps", _T, *_add("Lamps are lit.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a mantra", _T, *_add("A mantra is recited.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds henna and bangles", _T, *_add("Henna is applied and bangles are worn.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds water", _T, *_add("A sip of water ends it.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Lakshmi", _T, *_add("Lakshmi is said to move about.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Krishna as a deity", _T, *_add("Krishna is remembered.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Diwali", _T, *_add("Diwali follows it.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a count of tithis to Diwali", _T, *_add("It is eleven tithis to Diwali.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Dhanteras", _T, *_add("Dhanteras comes after it.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Navratri", _T, *_add("Navratri ends before it.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Dussehra", _T, *_add("Dussehra comes earlier.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Sharad Purnima", _T, *_add("Sharad Purnima comes earlier.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Purnima", _T, *_add("Purnima comes earlier.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds four days after the full moon", _T, *_add("It falls four days after the full moon.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Kartik", _T, *_add("Kartik is the month.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Ashwin", _T, *_add("Ashwin is the month.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a third Kartika", _T, *_add("Kartika is the month.", _CNT)),
    ("#2048 karva-chauth-2027: the closing callout adds a second Ashwina", _T, *_add("Ashwina is the month.", _CNT)),
    ("#2048 karva-chauth-2027: the closing callout adds a fourth Karva Chauth", _T, *_add("Karva Chauth is the name.", _CNT)),
    ("#2048 karva-chauth-2027: the closing callout adds the tithi after the Chaturthi", _T, *_add("Panchami follows.", _CNT)),
    ("#2048 karva-chauth-2027: the closing callout adds moonrise", _T, *_add("The window is from moonrise.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds moonlight", _T, *_add("The moonlight decides.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the night", _T, *_add("It is the night of the Chaturthi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the morning", _T, *_add("In the morning the Tritiya is running.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds dusk", _T, *_add("It begins at dusk.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a muhurat", _T, *_add("The muhurat is short.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Chaturthi is auspicious.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds favourable", _T, *_add("It is a favourable day.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds an avoid-list", _T, *_add("Avoid a wedding on the Chaturthi.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the Punjabi custom", _T, *_add("This is the Punjabi custom.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a popularity claim", _T, *_add("It is a popular day.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 17:52 IST.", _DIG)),
    ("#2048 karva-chauth-2027: the closing callout adds an hour count", _T, *_add("It lasts 22 hours.", _DIG)),
    ("#2048 karva-chauth-2027: the closing callout adds Wednesday", _T, *_add("Wednesday is the day after.", _DIG)),
    ("#2048 karva-chauth-2027: the closing callout dates the Sunday", _T, *_add("Sunday is 17 October.", _DIG)),
    ("#2048 karva-chauth-2027: the closing callout adds the year 2026", _T, *_add("It fell on 29 October in 2026.", _DIG)),
    ("#2048 karva-chauth-2027: the closing callout adds Kolkata", _T, *_add("In Kolkata the tithi is the same.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds Punjab", _T, *_add("In Punjab it is the same day.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the lord", _T, *_add("Mars is the lord of the Tritiya.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds the tithi index", _T, *_add("The tithi index is 18.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds a nakshatra", _T, *_add("The Moon is in Rohini nakshatra.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout names Drik's rule", _T, *_add("Drik Panchang follows the moonrise rule.", _RULE)),
    ("#2048 karva-chauth-2027: the closing callout says Drik uses moonrise", _T, *_add("Drik Panchang uses moonrise.", _RULE)),
    ("#2048 karva-chauth-2027: the closing callout calls Drik wrong", _T, *_add("Drik Panchang is wrong.", _RULE)),
    ("#2048 karva-chauth-2027: the closing callout says it always gives the day", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout says every year", _T, *_add("It is the same every year.", _BAN)),
    ("#2048 karva-chauth-2027: the closing callout adds because", _T, *_add("This is because the page has no source.", _RULE)),
    # --- the template's audit comment ------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: the date-source stamp comment is removed", _T, "Re-fetched 2026-12-23 by frontend-engineer", "Fetched by someone", _SENT),
    ("#2048 karva-chauth-2027: the HTTP 200 record is removed", _T, "returned HTTP 200:", "returned HTTP 403:", _SENT),
    ("#2048 karva-chauth-2027: the not-claimed note is removed", _T, "so this page does not say why", "so this page says why", _SENT),
    ("#2048 karva-chauth-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-23 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry row ---------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves to 19 October (the row test)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-19"), _ROW),
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves to 19 October (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-19"), _TAB),
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves to 17 October (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-17"), _WIN),
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves (the strip order)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-17"), _INB),
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves (the date gate)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-17"), _GT),
    ("#2048 karva-chauth-2027: the festival registry row's 2027 date moves (the panchang box)", _FR, _REG_D,
         _REG_D.replace("2027-10-18", "2027-10-19"), _PAN),
    ("#2048 karva-chauth-2027: the festival registry row's 2026 date moves to the day after (the not-systematic datum)", _FR, _REG_D,
         _REG_D.replace("2026-10-29", "2026-10-28"), _ROW),
    ("#2048 karva-chauth-2027: the festival registry row's 2028 date moves (the year-blind shadow)", _FR, _REG_D,
         _REG_D.replace("2028-10-07", "2028-10-08"), _INB),
    ("#2048 karva-chauth-2027: the festival registry row's rule is no longer Kartika Krishna Chaturthi", _FR, _REG_RULE,
         _REG_RULE.replace("Kartika Krishna Chaturthi", "Ashwina Krishna Chaturthi"), _ROW),
    ("#2048 karva-chauth-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         'observance_window="sunrise",', _ROW),
    ("#2048 karva-chauth-2027: the festival registry row's name no longer matches the page's registry source", _FR, _REG_NAME,
         'name_en="Karwa Chauth",\n        name_hi="करवा चौथ",', _ROW),
    ("#2048 karva-chauth-2027: the festival registry row's slug no longer matches the article", _FR,
         '        slug="karva-chauth",\n        name_en="Karva Chauth",',
         '        slug="karwa-chauth",\n        name_en="Karva Chauth",', _INB),
    ("#2048 karva-chauth-2027: the festival registry row's note_en loses the fast (the panchang box ships it)", _FR, _REG_NOTE,
         'note_en="Married women keep the day. Sight the moon, then break the fast.",', _PAN),
    ("#2048 karva-chauth-2027: the card lookup requires another year", _FR, '    prefix = fest.slug + "-"\n',
         '    prefix = fest.slug + "-2026"\n', _INB),
    ("#2048 karva-chauth-2027: the card lookup returns the LAST matching article (the shadow flips to this page)", _FR,
         "    for article in learn_registry.all_articles():\n        if article.slug == fest.slug or article.slug.startswith(prefix):",
         "    for article in reversed(learn_registry.all_articles()):\n        if article.slug == fest.slug or article.slug.startswith(prefix):", _INB),
    # --- the date gate's resolver (named here so the page's claims are red too) ------------------------------------------------------------
    ("#2048 karva-chauth-2027: the date gate's resolver looks for Krishna Tritiya (index 17) instead of Chaturthi", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 18:", "if lunar_dates._tithi_index_at_sunrise(day) == 17:", _GT),
    ("#2048 karva-chauth-2027: the date gate's resolver reads the registry-1 day instead of the sunrise day", _GATE,
         "if lunar_dates._tithi_index_at_sunrise(day) == 18:", "if True:", _ROW),
    ("#2048 karva-chauth-2027: the date gate's phrase key is shortened to ordinary prose", _GATE,
         'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(', _ROW),
    # --- the registry entry ---------------------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: the registry entry's FAQ 1 moves Drik's date to 19 October", _R,
         "Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027, in Kartika, Krishna Chaturthi. This site's",
         "Drik Panchang (New Delhi) lists Karva Chauth on Tuesday, 19 October 2027, in Kartika, Krishna Chaturthi. This site's", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 1 chooses a day", _R, _FAQ1_A,
         _FAQ1_A.replace("this page does not choose between them", "this page chooses Tuesday"), _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 1 calls Drik wrong", _R, _FAQ1_A, _FAQ1_A + " Drik is wrong.", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 1 pastes the registry's fast copy", _R, _FAQ1_A,
         _FAQ1_A + " Married women fast for the long life of their husband.", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 moves the start to Monday morning", _R,
         "beginning on Monday evening, just after Monday's sunset in New Delhi, and ending",
         "beginning on Monday morning, just after Monday's sunrise in New Delhi, and ending", _WIN),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 moves the end to Tuesday evening", _R,
         "ending on Tuesday afternoon, about an hour before Tuesday's sunset, so it lasts a little under 23 hours (computed here",
         "ending on Tuesday evening, about an hour after Tuesday's sunset, so it lasts a little under 23 hours (computed here", _WIN),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 says under 24 hours", _R, "so it lasts a little under 23 hours (computed here",
         "so it lasts a little under 24 hours (computed here", _WIN),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 says three hours before sunset", _R, "about an hour before Tuesday's sunset, so it lasts",
         "about three hours before Tuesday's sunset, so it lasts", _WIN),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 drops the computed-here disclosure", _R,
         _FAQ2_WIN, _FAQ2_WIN.replace(" (computed here, not taken from Drik Panchang)", ""), _WIN),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 puts Chaturthi at Monday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("Krishna Tritiya", "Krishna Chaturthi"), _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 puts Tritiya at Tuesday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("it is Krishna Chaturthi, the fourth", "it is Krishna Tritiya, the third"), _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 gives Drik the sunrise rule", _R,
         "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Monday's",
         "Drik Panchang follows the rule that a tithi belongs to the day on which it is running at sunrise. By that rule, in New Delhi the tithi at Monday's", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 says why Drik lists the Monday", _R, _FAQ2_END,
         "Drik Panchang lists Monday because the Chaturthi is set by moonrise.", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 drops its final disclaimer", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 dates the Wednesday", _R, "so it lasts a little under 23 hours (computed here",
         "so it lasts a little under 23 hours (Wednesday 20 October follows) (computed here", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_UNIQ,
         _FAQ3_UNIQ.replace("It does not describe what is kept on this day, who keeps it", "It describes the fast kept on this day, and who keeps it"), _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 3 drops the Monday attribution", _R,
         "The Monday date is Drik Panchang's for New Delhi. The sunrise-rule placement",
         "The Monday date is correct. The sunrise-rule placement", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 3 question changes", _R,
         '"q": "What does this page not give?",\n                "a": "' + _FAQ3_UNIQ,
         '"q": "What does this page leave out?",\n                "a": "' + _FAQ3_UNIQ, _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 3 gains a because", _R, "This site has no sourced statement of any of these. The Monday",
         "This site has no sourced statement of any of these, because none exists. The Monday", _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 3 copies Sharad Purnima's tail", _R, _FAQ3_UNIQ,
         _FAQ3_UNIQ.replace("The Monday date", "The Thursday date"), _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 1 question changes", _R, '"q": "When is Karva Chauth in 2027?",',
         '"q": "When is Karwa Chauth in 2027?",', _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's FAQ 2 question changes", _R, '"q": "Why does Karva Chauth 2027 fall on two days?",',
         '"q": "Why is Karva Chauth 2027 on two days?",', _FAQ),
    ("#2048 karva-chauth-2027: the registry entry's SEO description moves a date", _R,
         "Karva Chauth 2027: Drik Panchang lists Monday, 18 October; the sunrise rule in New Delhi gives Tuesday, 19 October. Why the two days differ.",
         "Karva Chauth 2027: Drik Panchang lists Sunday, 17 October; the sunrise rule in New Delhi gives Tuesday, 19 October. Why the two days differ.", _HYG),
    ("#2048 karva-chauth-2027: the registry entry's SEO description is too long", _R,
         "Karva Chauth 2027: Drik Panchang lists Monday, 18 October; the sunrise rule in New Delhi gives Tuesday, 19 October. Why the two days differ.",
         "Karva Chauth 2027: Drik Panchang lists Monday, 18 October; the sunrise rule in New Delhi gives Tuesday, 19 October. Why the two days differ, and what the older guide on this site says about the observance on the day.", _HYG),
    ("#2048 karva-chauth-2027: the registry entry's SEO title moves a date", _R, 'seo_title="Karva Chauth 2027: 18 or 19 October",',
         'seo_title="Karva Chauth 2027: 18 or 20 October",', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's SEO title is too long", _R, 'seo_title="Karva Chauth 2027: 18 or 19 October",',
         'seo_title="Karva Chauth 2027: 18 or 19 October, and how the two days are reckoned",', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's title names the vrat", _R,
         'title="Karva Chauth 2027: Two Dates and How They Are Reckoned",', 'title="Karva Chauth 2027: Vrat Date and Moonrise",', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's title drops the year", _R,
         'title="Karva Chauth 2027: Two Dates and How They Are Reckoned",', 'title="Karva Chauth: Two Dates and How They Are Reckoned",', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's summary gains a rite time", _R,
         'with no clock time and no window for any rite.",\n        seo_title="Karva',
         'with the rite at 20:29 IST.",\n        seo_title="Karva', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's summary moves Drik's date", _R,
         "Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027; this site's sunrise",
         "Drik Panchang (New Delhi) lists Karva Chauth on Tuesday, 19 October 2027; this site's sunrise", _HYG),
    ("#2048 karva-chauth-2027: the registry entry's category changes", _R,
         'hero_image="/static/learn/karva-chauth-2027/hero.svg",\n        read_time="3 min",\n        last_updated="2026-12",\n        related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),',
         'hero_image="/static/learn/karva-chauth-2027/hero.svg",\n        read_time="9 min",\n        last_updated="2026-12",\n        related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's last_updated moves", _R,
         'last_updated="2026-12",\n        related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),',
         'last_updated="2026-11",\n        related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's related slugs gain the older Karva Chauth page", _R,
         _KC_REL, 'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "karva-chauth-2026"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's related slugs gain Navratri", _R,
         _KC_REL, 'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "navratri-2027"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's related slugs lose Diwali", _R,
         _KC_REL, 'related=("sharad-purnima-2027", "dussehra-2027", "dhanteras-2027"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's related slugs lose Sharad Purnima", _R,
         _KC_REL, 'related=("diwali-2027", "dussehra-2027", "dhanteras-2027"),', _HYG),
    ("#2048 karva-chauth-2027: the registry entry's related slugs gain Sharad Purnima's page twice", _R,
         _KC_REL, 'related=("sharad-purnima-2027", "sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),', _INB),
    ("#2048 karva-chauth-2027: the registry entry's hero path changes", _R, 'hero_image="/static/learn/karva-chauth-2027/hero.svg",',
         'hero_image="/static/learn/sharad-purnima-2027/hero.svg",', _HYG),
    ("#2048 karva-chauth-2027: the registry entry opens the LLM path with a summary", _R, _KC_TAIL,
         _KC_TAIL.replace('llm_summary=""', 'llm_summary="Keypoints:\\n• Karva Chauth 2027"'), _HYG),
    ("#2048 karva-chauth-2027: the registry entry is marked audited", _R, _KC_TAIL,
         _KC_TAIL.replace('qa_status="unaudited"', 'qa_status="audited"'), _HYG),
    ("#2048 karva-chauth-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Sharad Purnima's page, the sitemap, the index and the festivals card ---------------------------------------------------
    ("#2048 karva-chauth-2027: Sharad Purnima's related slugs lose karva-chauth-2027", _R, _SP_REL,
         'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027"),', _INB),
    ("#2048 karva-chauth-2027: Sharad Purnima's related slugs gain karva-chauth-2027 twice", _R, _SP_REL,
         'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027", "karva-chauth-2027"),', _INB),
    ("#2048 karva-chauth-2027: Sharad Purnima's related slugs gain the older Karva Chauth page", _R, _SP_REL,
         'related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027", "karva-chauth-2026"),', _INB),
    ("#2048 karva-chauth-2027: Sharad Purnima's template is given a body link to this page", _SPT, "{# lastmod:",
         '<a href="/learn/karva-chauth-2027/">Karva Chauth 2027</a>{# lastmod:', _INB),
    ("#2048 karva-chauth-2027: Sharad Purnima's template names Karva Chauth", _SPT, _CLOSING_ANCHOR,
         _CLOSING_ANCHOR + " It is followed by Karva Chauth.", _INB),
    ("#2048 karva-chauth-2027: Sharad Purnima's template lastmod is bumped", _SPT, "{# lastmod: 2026-12-22 #}", "{# lastmod: 2026-12-23 #}", _INB),
    ("#2048 karva-chauth-2027: Diwali's template is given a body link to this page", _DST, "{# lastmod:",
         '<a href="/learn/karva-chauth-2027/">Karva Chauth 2027</a>{# lastmod:', _INB),
    ("#2048 karva-chauth-2027: the older Karva Chauth template is given a body link to this page", _OLD, "{# lastmod:",
         '<a href="/learn/karva-chauth-2027/">Karva Chauth 2027</a>{# lastmod:', _INB),
    # --- the corpus and the reference lines the page rests on -----------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: the corpus gains a Karva Chauth line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Karva Chauth is the Kartika Krishna Chaturthi fast.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a Karwa line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Karwa is the clay pot.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a moonrise line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Moonrise decides the Chaturthi day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a sargi line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Sargi is eaten before dawn.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a Veeravati line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Veeravati keeps the fast.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains an arghya line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Arghya is offered to the moon.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a Sankashti line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Sankashti is the Krishna Chaturthi vow.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains an Ashwina line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Ashwina is the amanta month of the day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus gains a Karak Chaturthi line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Karak Chaturthi is another name.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 karva-chauth-2027: the corpus Tritiya row changes", _K, "| 3rd | 18th | Tritiya / Tadiya | Mars |", "| 3rd | 17th | Tritiya / Tadiya | Mars |", _RULE),
    ("#2048 karva-chauth-2027: the corpus Chaturthi row changes", _K, "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |",
         "| 4th | 20th | Chaturthi / Chaviti / Chauth | Mercury |", _RULE),
    ("#2048 karva-chauth-2027: the corpus Chaturthi row loses 'Chauth'", _K, "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |",
         "| 4th | 19th | Chaturthi / Chaviti | Mercury |", _COR),
    ("#2048 karva-chauth-2027: the corpus Shukla column header changes", _K, "| Shukla | Krishna | Name (Rao's spellings) | Lord |",
         "| Krishna | Shukla | Name (Rao's spellings) | Lord |", _RULE),
    ("#2048 karva-chauth-2027: the corpus sunrise-rule line changes", _K, '> "Look at the sunrise to determine a Tithi.',
         '> "Look at the moonrise to determine a Tithi.', _RULE),
    ("#2048 karva-chauth-2027: the corpus tithi definition changes", _K, 'changes by exactly 12°."', 'changes by exactly 10°."', _RULE),
    ("#2048 karva-chauth-2027: the corpus paksha line changes", _K, "paksha is waning, Moon ahead by 180°–360°.",
         "paksha is waxing, Moon ahead by 180°–360°.", _RULE),
    ("#2048 karva-chauth-2027: the corpus amanta definition changes (the month-name test)", _K, "In\n> AMANTA, new months starts just after AMAVASYA.",
         "In\n> AMANTA, new months starts just after PURNIMA.", _MON),
    ("#2048 karva-chauth-2027: the corpus gains a second Kartika line (the month-name test)", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Kartika Krishna Chaturthi is Karwa Chauth.\n> "Look at the sunrise to determine a Tithi.', _MON),
    # --- the hero ----------------------------------------------------------------------------------------------------------------------------------------
    ("#2048 karva-chauth-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + '\n  <circle cx="160" cy="160" r="20" fill="#C8A44D"/>', _HERO),
    ("#2048 karva-chauth-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + '\n  <text x="160" y="300">Karwa</text>', _HERO),
    ("#2048 karva-chauth-2027: the hero loses its first tick", _H, _HERO_T1, "", _HERO),
    ("#2048 karva-chauth-2027: the hero loses its second tick", _H, _HERO_T2, "", _HERO),
    ("#2048 karva-chauth-2027: the hero gains a third tick", _H, _HERO_T2, _HERO_T2 + '    <path d="M260 70L260 250"/>\n', _HERO),
    ("#2048 karva-chauth-2027: the hero's first tick is not vertical", _H, "M110 70L110 250", "M110 70L120 250", _HERO),
    ("#2048 karva-chauth-2027: the hero's bar begins on the first tick", _H, '<rect x="145" y="150" width="80"', '<rect x="108" y="150" width="117"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar begins on the second tick", _H, '<rect x="145" y="150" width="80"', '<rect x="208" y="150" width="80"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar begins before the first tick", _H, '<rect x="145" y="150" width="80"', '<rect x="60" y="150" width="165"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar stops before the second tick", _H, 'width="80" height="20"', 'width="40" height="20"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar ends on the second tick", _H, 'width="80" height="20"', 'width="62" height="20"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar is as long as Sharad Purnima's (not visibly shorter)", _H, 'width="80" height="20"', 'width="110" height="20"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar is a square", _H, 'width="80" height="20"', 'width="20" height="20"', _HERO),
    ("#2048 karva-chauth-2027: the hero's ticks are no longer gold", _H, 'stroke="#C8A44D" stroke-width="4"', 'stroke="#9E2B25" stroke-width="4"', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar is gold, not dark", _H, 'fill="#140F1C"/>', 'fill="#C8A44D"/>', _HERO),
    ("#2048 karva-chauth-2027: the hero's ticks are thick", _H, 'stroke-width="4" stroke-linecap', 'stroke-width="14" stroke-linecap', _HERO),
    ("#2048 karva-chauth-2027: the hero's bar pokes out of the ticks' span", _H, '<rect x="145" y="150"', '<rect x="145" y="60"', _HERO),
    ("#2048 karva-chauth-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "states no date, time or verdict", "states the date", _HERO),
    ("#2048 karva-chauth-2027: the hero's title and description ids no longer match", _H, '<title id="title-kc27">', '<title id="title-kc26">', _HERO),
    ("#2048 karva-chauth-2027: the hero's title names Karwa", _H, '<title id="title-kc27">Karva Chauth 2027</title>',
         '<title id="title-kc27">Karwa Chauth 2027</title>', _HERO),
    ("#2048 karva-chauth-2027: the hero's title names Sharad Purnima", _H, '<title id="title-kc27">Karva Chauth 2027</title>',
         '<title id="title-kc27">Sharad Purnima 2027</title>', _HERO),
    ("#2048 karva-chauth-2027: the hero's palette gains a red", _H, '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#FAF6EF"/>',
         '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#9E2B25"/>', _HERO),
]
