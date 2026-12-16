"""#1749 (slice 18): /learn/krishna-janmashtami-2027/ -- one date, one source, an Ashtami window in words, the sunrise
rule that gives Wednesday, one disclosed Tuesday-night sentence and one disclosed other-almanac sentence.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, an
auditor sentence S1-S9b changed or removed or merged, the tithi order swapped, S5 given a clock time or its sunset words
dropped or a "most of", S6 given a leading "So" or a reason, S7 removed or given a reason or a connective or duplicated
or merged or "midnight" swapped out or a third "midnight" added, S8 removed or given a tradition or merged, S9b's two
month names swapped or given a date, a second August date or year added, the name or a month printed once too often, a
Smarta, Vaishnava, ISKCON, Rohini, flute, butter, cradle, Mathura, fast, puja, bhajan, Nishita Puja or auspicious clause,
a Ganesh Chaturthi or Raksha Bandhan date, the registry copy pasted onto the page, an outbound link added or removed or
dated, the registry entry's copy and SEO and related slugs and FAQ, the LLM path, the inbound sentence on the Ganesh
Chaturthi 2027 page removed or given a date or pointed elsewhere, the festival registry row's date and rule and slug and
other years, the hero) and names the test in tests/test_krishna_janmashtami_2027_claims.py that must go red. Written with
the page so the gate is proven able to fail, not assumed.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Pongal 2027 entry
now follows it and is the last Article, so the LLM-path row below ends at that slug and the Pongal file owns the
`def all_articles` anchor (the same hand-over slice 18 made from the Nag Panchami 2027 file). The inbound sentence on the Ganesh Chaturthi 2027 page is
pinned by test_jm_ganesh_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index, and by the widened test_gc_*
tests, and has rows here. The festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file
(#1764). The 96-article count in tests/test_learn_inbound_links.py is pinned by a test file the harness does not
mutate. No date-gate source was added for this page (one date, the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/krishna-janmashtami-2027.html"
_GT = "src/astro_ai/templates/learn/ganesh-chaturthi-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/krishna-janmashtami-2027/hero.svg"

_ROW = "test_jm_registry_row_is_25_august_2027_and_the_ephemeris_places_one_sunrise_inside_the_ashtami"
_SENT = "test_jm_page_states_each_auditor_sentence_once_and_s1_s7_and_s8_stand_alone"
_REAS = "test_jm_no_sentence_naming_tuesday_or_thursday_carries_a_reason_and_the_page_has_none"
_DIG = "test_jm_only_25_august_and_2027_and_the_four_numbers_and_no_clock_time_or_duration_are_printed"
_CNT = "test_jm_the_exact_name_and_the_month_names_and_the_words_are_counted"
_BAN = "test_jm_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_PINS = "test_jm_s5_s6_and_s7_carry_the_pins_that_keep_the_evening_claim_true"
_HYG = "test_jm_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_HOST = "test_jm_ganesh_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_jm_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned"
_HERO = "test_jm_the_hero_is_abstract_fourteen_ticks_and_one_gold_eighth"
_LINKS = "test_jm_body_links_exactly_the_hub_the_panchang_and_raksha_and_nothing_electional"

_S1_OPEN = "<p>Krishna Janmashtami 2027 is on <strong>Wednesday, 25 August 2027 (Drik Panchang, New Delhi)</strong>"
_S2B_P = "<p>The sunrise rule explained below gives the same Wednesday.</p>\n\n"
_S6_P = ("<p>The Ashtami began after Tuesday&rsquo;s sunrise, was running at Wednesday&rsquo;s, and had ended before "
         "Thursday&rsquo;s; Wednesday is the only day on which it is running at sunrise.</p>\n\n")
_S7 = ("On the night that begins on Tuesday evening the Ashtami is running through midnight; on the night that begins on "
       "Wednesday evening it has ended before midnight; this page uses the sunrise rule and no other.")
_S7_P = "<p>" + _S7 + "</p>\n\n"
_S8 = ("An almanac that does not use the sunrise rule may print a different day; this page has read Drik Panchang "
       "only, and gives its date for New Delhi.")
_S8_P = "<p>" + _S8 + "</p>\n\n"
_STORY = "It tells no story of the day."
_CLOSE_END = "given in words, and the page carries 2027 only."
_RB_OUT = "read <a href=\"/learn/raksha-bandhan-2027/\">Raksha Bandhan 2027</a>.</p>"
_GC_JM = ("For an earlier festival of the same year, read <a href=\"/learn/krishna-janmashtami-2027/\">Krishna "
          "Janmashtami 2027</a>.")
_GC_JM_P = " " + _GC_JM
_REG_DATES = "dates={2026: \"2026-09-04\", 2027: \"2027-08-25\", 2028: \"2028-08-13\"}"
_REG_RULE = "rule=\"Bhadrapada Krishna Ashtami\","
_REG_SLUG = "        slug=\"krishna-janmashtami\",\n        name_en=\"Krishna Janmashtami\","
_REG_SEO = ("Krishna Janmashtami 2027 is on Wednesday, 25 August (Drik Panchang, New Delhi), the Ashtami of the waning "
            "fortnight. How the date is reckoned.")
_REG_Q2 = "the tithi at Tuesday's sunrise is Saptami, at Wednesday's sunrise it is Ashtami"
_REG_S7 = (" On the night that begins on Tuesday evening the Ashtami is running through midnight; on the night that "
           "begins on Wednesday evening it has ended before midnight; this page uses the sunrise rule and no other.")
_HERO_RIM = "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n"
_HERO_GOLD = "<path d=\"M181.6 261.7L187.4 289.1\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"4\""

MUTATIONS = [
    ("#1749 krishna-janmashtami: the In-short sentence moves the date to 24 August",
     _T, _S1_OPEN, _S1_OPEN.replace("25 August", "24 August"), _SENT),
    ("#1749 krishna-janmashtami: the In-short sentence moves the date to 26 August",
     _T, _S1_OPEN, _S1_OPEN.replace("25 August", "26 August"), _SENT),
    ("#1749 krishna-janmashtami: the In-short sentence changes only the weekday",
     _T, _S1_OPEN, _S1_OPEN.replace("Wednesday,", "Tuesday,"), _SENT),
    ("#1749 krishna-janmashtami: the In-short sentence drops the city from the source",
     _T, _S1_OPEN, _S1_OPEN.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 krishna-janmashtami: the In-short sentence drops the source",
     _T, _S1_OPEN, _S1_OPEN.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 krishna-janmashtami: the In-short sentence respells the festival",
     _T, _S1_OPEN, _S1_OPEN.replace("Janmashtami", "Janmashtmi"), _SENT),
    ("#1749 krishna-janmashtami: the festival registry row's date moves to 26 August",
     _FR, _REG_DATES, _REG_DATES.replace("2027-08-25", "2027-08-26"), _ROW),
    ("#1749 krishna-janmashtami: the festival registry row's rule names the waxing fortnight",
     _FR, _REG_RULE, _REG_RULE.replace("Krishna", "Shukla"), _ROW),
    ("#1749 krishna-janmashtami: S2 drops the Drik Panchang attribution of the label",
     _T, "<p>Drik Panchang prints the day against Bhadrapada, the eighth tithi",
     "<p>The day is against Bhadrapada, the eighth tithi", _SENT),
    ("#1749 krishna-janmashtami: S2 prints Shravana for Drik's label",
     _T, "prints the day against Bhadrapada,", "prints the day against Shravana,", _SENT),
    ("#1749 krishna-janmashtami: S2b, the sunrise-rule sentence, is removed",
     _T, _S2B_P, "", _SENT),
    ("#1749 krishna-janmashtami: S3a calls it the 22nd tithi",
     _T, "it is the 23rd tithi of the lunar month", "it is the 22nd tithi of the lunar month", _SENT),
    ("#1749 krishna-janmashtami: S3a calls Ashtami the seventh tithi",
     _T, "<p>Ashtami is the eighth tithi of a fortnight", "<p>Ashtami is the seventh tithi of a fortnight", _SENT),
    ("#1749 krishna-janmashtami: S3b changes the 12 degrees to 15",
     _T, "changes by exactly 12 degrees", "changes by exactly 15 degrees", _SENT),
    ("#1749 krishna-janmashtami: S4 swaps the tithi at Tuesday's and Thursday's sunrise",
     _T, "at Tuesday&rsquo;s sunrise is Saptami, at Wednesday&rsquo;s sunrise it is Ashtami, and at Thursday&rsquo;s "
         "sunrise it is Navami",
     "at Tuesday&rsquo;s sunrise is Navami, at Wednesday&rsquo;s sunrise it is Ashtami, and at Thursday&rsquo;s "
     "sunrise it is Saptami", _SENT),
    ("#1749 krishna-janmashtami: S4 names the Krishna Navami for Thursday's tithi",
     _T, "at Thursday&rsquo;s sunrise it is Navami.", "at Thursday&rsquo;s sunrise it is Krishna Navami.", _BAN),
    ("#1749 krishna-janmashtami: S5 starts the Ashtami on Wednesday evening",
     _T, "as beginning on Tuesday evening, after", "as beginning on Wednesday evening, after", _SENT),
    ("#1749 krishna-janmashtami: S5 ends the Ashtami on Thursday evening",
     _T, "and ending on Wednesday evening, after", "and ending on Thursday evening, after", _SENT),
    ("#1749 krishna-janmashtami: S5 gains a clock time at the Tuesday start",
     _T, "beginning on Tuesday evening, after Tuesday&rsquo;s sunset,",
     "beginning on Tuesday evening (20:25), after Tuesday&rsquo;s sunset,", _DIG),
    ("#1749 krishna-janmashtami: S5 loses its 'after Tuesday's sunset'",
     _T, "on Tuesday evening, after Tuesday&rsquo;s sunset, and ending", "on Tuesday evening, and ending", _PINS),
    ("#1749 krishna-janmashtami: S5 loses its 'after Wednesday's sunset'",
     _T, "on Wednesday evening, after Wednesday&rsquo;s sunset; it is", "on Wednesday evening; it is", _PINS),
    ("#1749 krishna-janmashtami: S5 says 'most of Wednesday's daylight'",
     _T, "running through all of Wednesday&rsquo;s daylight", "running through most of Wednesday&rsquo;s daylight",
     _PINS),
    ("#1749 krishna-janmashtami: S5's 'a few minutes' becomes 'a few hours'",
     _T, "may differ by a few minutes.", "may differ by a few hours.", _DIG),
    ("#1749 krishna-janmashtami: S5 is given a reason",
     _T, "reads the Ashtami as beginning", "reads the Ashtami, because it is Ashtami, as beginning", _REAS),
    ("#1749 krishna-janmashtami: S6, the one-day sentence, is removed",
     _T, _S6_P, "", _SENT),
    ("#1749 krishna-janmashtami: S6 gains a leading 'So'",
     _T, "<p>The Ashtami began after Tuesday", "<p>So the Ashtami began after Tuesday", _REAS),
    ("#1749 krishna-janmashtami: S6 is given a reason",
     _T, "before Thursday&rsquo;s; Wednesday is the only", "before Thursday&rsquo;s, since Wednesday is the only", _REAS),
    ("#1749 krishna-janmashtami: S7, the Tuesday-night disclosure, is removed",
     _T, _S7_P, "", _SENT),
    ("#1749 krishna-janmashtami: S7 is given a reason",
     _T, "running through midnight; on the night", "running through midnight, because it is Ashtami; on the night",
     _REAS),
    ("#1749 krishna-janmashtami: S7 gains a leading connective",
     _T, "<p>On the night that begins on Tuesday evening", "<p>So on the night that begins on Tuesday evening", _SENT),
    ("#1749 krishna-janmashtami: S7 is merged into the S6 paragraph",
     _T, "running at sunrise.</p>\n\n<p>On the night", "running at sunrise. On the night", _SENT),
    ("#1749 krishna-janmashtami: S7 is merged into the S8 paragraph",
     _T, "and no other.</p>\n\n<p>An almanac that", "and no other. An almanac that", _SENT),
    ("#1749 krishna-janmashtami: S7 is printed twice",
     _T, _S7_P, _S7_P + _S7_P, _SENT),
    ("#1749 krishna-janmashtami: S7's midnight is replaced by 'the night'",
     _T, "is running through midnight;", "is running through the night;", _CNT),
    ("#1749 krishna-janmashtami: S7 is given a nishita clause",
     _T, "is running through midnight;", "is running through nishita midnight;", _BAN),
    ("#1749 krishna-janmashtami: midnight is printed a third time in the closing callout",
     _T, _STORY, "It tells no story of the day. It gives nothing at midnight.", _CNT),
    ("#1749 krishna-janmashtami: S8, the other-almanac disclosure, is removed",
     _T, _S8_P, "", _SENT),
    ("#1749 krishna-janmashtami: S8 is given a tradition",
     _T, "may print a different day;", "may print a different day in the Smarta tradition;", _BAN),
    ("#1749 krishna-janmashtami: S8 is merged into the S9a paragraph",
     _T, "date for New Delhi.</p>\n\n<p>This site&rsquo;s calendar follows", "date for New Delhi. This site&rsquo;s "
                                                                             "calendar follows", _SENT),
    ("#1749 krishna-janmashtami: S8 says other almanacs have been read too",
     _T, "has read Drik Panchang only,", "has read Drik Panchang and others,", _SENT),
    ("#1749 krishna-janmashtami: S9a, the amanta sentences, are removed",
     _T, "<p>This site&rsquo;s calendar follows the amanta month, which opens at the new moon. Some books count the "
         "month the other way, purnimanta, in which a month ends with the end of the waxing fortnight. The waning",
     "<p>The waning", _SENT),
    ("#1749 krishna-janmashtami: S9b swaps Shravana and Bhadrapada",
     _T, "names the day Shravana, the amanta name, and Drik Panchang names the same day Bhadrapada, the purnimanta name",
     "names the day Bhadrapada, the amanta name, and Drik Panchang names the same day Shravana, the purnimanta name",
     _SENT),
    ("#1749 krishna-janmashtami: S9b is given a date",
     _T, "this page follows the amanta count.</p>", "this page follows the amanta count, as on 25 August.</p>", _DIG),
    ("#1749 krishna-janmashtami: a second August date (17 August, the Purnima) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 17 August is the Purnima.", _DIG),
    ("#1749 krishna-janmashtami: a second August date (24 August) is added",
     _T, _CLOSE_END, "given in words, and the page carries 2027 only, and 24 August is the Smarta day.", _DIG),
    ("#1749 krishna-janmashtami: a second year is added",
     _T, "and the page carries 2027 only.", "and the page carries 2027 and 2028.", _DIG),
    ("#1749 krishna-janmashtami: the closing callout names Krishna a second time",
     _T, _STORY, "It tells no story of Krishna.", _CNT),
    ("#1749 krishna-janmashtami: the closing callout gains a Smarta clause",
     _T, _STORY, "It tells no story of the day. Smarta households keep Tuesday.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a Vaishnava and ISKCON clause",
     _T, _STORY, "It tells no story of the day. Vaishnava ISKCON temples keep Thursday.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a Rohini clause",
     _T, _STORY, "It tells no story of the day. The Moon is in Rohini.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a flute clause",
     _T, _STORY, "It tells no story of the day. The flute is played.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a butter clause",
     _T, _STORY, "It tells no story of the day. Butter is offered.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a cradle clause",
     _T, _STORY, "It tells no story of the day. A cradle is rocked.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a Mathura clause",
     _T, _STORY, "It tells no story of the day. Mathura keeps it grandly.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a fast clause",
     _T, _STORY, "It tells no story of the day. A fast is kept until the evening.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a puja clause",
     _T, _STORY, "It tells no story of the day. A puja is held.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a bhajan clause",
     _T, _STORY, "It tells no story of the day. Bhajans are sung.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout gains a Nishita Puja time",
     _T, _STORY, "It tells no story of the day. Nishita Puja is at 23:57.", _DIG),
    ("#1749 krishna-janmashtami: the closing callout calls the day auspicious",
     _T, "or what keeping it achieves.", "or what keeping it achieves, though it is auspicious.", _BAN),
    ("#1749 krishna-janmashtami: the closing callout names Ganesh Chaturthi with its September date",
     _T, _STORY, "It tells no story of the day. Ganesh Chaturthi follows on 4 September.", _BAN),
    ("#1749 krishna-janmashtami: the registry copy sentence 'The tone of the day is affectionate rather than solemn' is "
     "pasted onto the page",
     _T, _STORY, "It tells no story of the day. The tone of the day is affectionate rather than solemn \u2014 and so on.", _HYG),
    ("#1749 krishna-janmashtami: the registry copy sentence 'The fast runs from sunrise to midnight' is pasted onto "
     "the page",
     _T, _STORY, "It tells no story of the day. The fast runs from sunrise to midnight, kept nirjala or on fruit and "
                 "milk, and is broken after the midnight puja.", _HYG),
    ("#1749 krishna-janmashtami: the tip regains 'and sunset'",
     _T, "to see sunrise for your city", "to see sunrise and sunset for your city", _CNT),
    ("#1749 krishna-janmashtami: the festival's name is printed a second time",
     _T, "Sunrise in YOUR city</div>", "Sunrise in YOUR city for Krishna Janmashtami</div>", _CNT),
    ("#1749 krishna-janmashtami: Bhadrapada is named a third time",
     _T, "<p>A tithi starts and ends at a clock time", "<p>A Bhadrapada tithi starts and ends at a clock time", _CNT),
    ("#1749 krishna-janmashtami: Shravana is named a second time",
     _T, "<p>The sunrise rule explained below gives the same Wednesday.</p>",
     "<p>The sunrise rule explained below gives the same Wednesday in Shravana.</p>", _CNT),
    ("#1749 krishna-janmashtami: the closing callout links another article",
     _T, "see the <a href=\"/festivals\">festivals page</a>.",
     "see the <a href=\"/learn/vivah-muhurat-2027/\">wedding page</a>.", _LINKS),
    ("#1749 krishna-janmashtami: the closing callout links the Ganesh Chaturthi page",
     _T, "see the <a href=\"/festivals\">festivals page</a>.",
     "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/ganesh-chaturthi-2027/\">the next page</a>.",
     _LINKS),
    ("#1749 krishna-janmashtami: the Panchang link is removed",
     _T, "<a href=\"/panchang\">Open the Panchang</a>", "Open the Panchang", _LINKS),
    ("#1749 krishna-janmashtami: the Raksha Bandhan link points at another festival page",
     _T, "<a href=\"/learn/raksha-bandhan-2027/\">", "<a href=\"/learn/nag-panchami-2027/\">", _LINKS),
    ("#1749 krishna-janmashtami: the Raksha Bandhan sentence is given a date",
     _T, "For an earlier festival of the same year, read <a href=\"/learn/raksha-bandhan-2027/\">",
     "For an earlier festival of the same year, on 17 August, read <a href=\"/learn/raksha-bandhan-2027/\">", _LINKS),
    ("#1749 krishna-janmashtami: the Raksha Bandhan link is dropped",
     _T, _RB_OUT, "read Raksha Bandhan 2027.</p>", _LINKS),
    ("#1749 krishna-janmashtami: the registry SEO title moves the date",
     _R, "seo_title=\"Krishna Janmashtami 2027: Date, 25 August\"",
     "seo_title=\"Krishna Janmashtami 2027: Date, 24 August\"", _HYG),
    ("#1749 krishna-janmashtami: the registry SEO description moves the date",
     _R, _REG_SEO, _REG_SEO.replace("25 August", "24 August"), _HYG),
    ("#1749 krishna-janmashtami: the registry SEO description names Smarta",
     _R, _REG_SEO, _REG_SEO.replace("How the date", "The Smarta date and how the date"), _BAN),
    ("#1749 krishna-janmashtami: the registry FAQ states the wrong tithi at Tuesday's sunrise",
     _R, _REG_Q2, _REG_Q2.replace("is Saptami", "is Ashtami"), _HYG),
    ("#1749 krishna-janmashtami: the registry FAQ loses the Tuesday-night sentence",
     _R, _REG_S7, "", _HYG),
    ("#1749 krishna-janmashtami: the registry FAQ gains a clock time",
     _R, "ending on Wednesday evening, after Wednesday's sunset; it is running",
     "ending on Wednesday evening, at 19:20, after Wednesday's sunset; it is running", _DIG),
    ("#1749 krishna-janmashtami: the registry FAQ names Rohini",
     _R, "It tells no story of the day. This site has no sourced statement of any of these, and a time that differs "
         "by city is better read from a local panchang than from a general page. The date is Drik Panchang's for "
         "New Delhi. The Ashtami start",
     "It tells no story of the day. Rohini is not given. This site has no sourced statement of any of these, and a "
     "time that differs by city is better read from a local panchang than from a general page. The date is Drik "
     "Panchang's for New Delhi. The Ashtami start", _BAN),
    ("#1749 krishna-janmashtami: the related slugs drop the Raksha Bandhan page",
     _R, "related=(\"raksha-bandhan-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\")",
     "related=(\"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\")", _HYG),
    ("#1749 krishna-janmashtami: the registry title drops the reckoning words",
     _R, "title=\"Krishna Janmashtami 2027: Date, How It Is Reckoned, Which Day\"",
     "title=\"Krishna Janmashtami 2027: Date\"", _HYG),
    ("#1749 krishna-janmashtami: the registry entry is dropped from the registry (the article count falls to 95)",
     _R, "        slug=\"krishna-janmashtami-2027\",", "        slug=\"krishna-janmashtami-2027-draft\",", _HOST),
    ("#1749 krishna-janmashtami: the inbound sentence is removed from the Ganesh Chaturthi page",
     _GT, _GC_JM_P, "", _HOST),
    ("#1749 krishna-janmashtami: the inbound sentence is given a digit date",
     _GT, "For an earlier festival of the same year, read <a href=\"/learn/krishna-janmashtami-2027/\">",
     "For an earlier festival of the same year, on 25 August, read <a href=\"/learn/krishna-janmashtami-2027/\">",
     _HOST),
    ("#1749 krishna-janmashtami: the inbound sentence is given a reason",
     _GT, "For an earlier festival of the same year, read <a href=\"/learn/krishna-janmashtami-2027/\">",
     "Because it came first, for an earlier festival of the same year, read <a href=\"/learn/krishna-janmashtami-2027/\">",
     _HOST),
    ("#1749 krishna-janmashtami: the inbound link points at another festival page",
     _GT, "<a href=\"/learn/krishna-janmashtami-2027/\">", "<a href=\"/learn/nag-panchami-2027/\">", _HOST),
    ("#1749 krishna-janmashtami: the festival registry row's slug no longer matches the article",
     _FR, _REG_SLUG, _REG_SLUG.replace("\"krishna-janmashtami\"", "\"krishna-janmashtami-festival\""), _CARD),
    ("#1749 krishna-janmashtami: the festival registry row's 2028 date moves (the year-blind shadow is pinned)",
     _FR, _REG_DATES, _REG_DATES.replace("2028-08-13", "2028-08-14"), _CARD),
    ("#1749 krishna-janmashtami: the festival registry row's 2026 date moves",
     _FR, _REG_DATES, _REG_DATES.replace("2026-09-04", "2026-09-05"), _CARD),
    ("#1749 krishna-janmashtami: the hero gains a moon",
     _H, _HERO_RIM, _HERO_RIM + "  <circle cx=\"160\" cy=\"160\" r=\"20\" id=\"moon\"/>\n", _HERO),
    ("#1749 krishna-janmashtami: the hero loses a tick",
     _H, "    <path d=\"M202.3 65.0L207.2 54.0\"/>\n", "", _HERO),
    ("#1749 krishna-janmashtami: the hero's eighth tick is no longer gold",
     _H, _HERO_GOLD, _HERO_GOLD.replace("#C8A44D", "#9E2B25"), _HERO),
    ("#1749 krishna-janmashtami: the hero's gold tick moves to the seventh position",
     _H, "M181.6 261.7L187.4 289.1", "M221.1 244.1L233.3 270.6", _HERO),
    ("#1749 krishna-janmashtami: the hero's gold tick is no longer longer than the others",
     _H, "M181.6 261.7L187.4 289.1", "M181.6 261.7L184.1 273.5", _HERO),
    ("#1749 krishna-janmashtami: the registry entry opens the LLM path with a summary",
     _R,
     "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"pongal-2027\"",
     "        llm_summary=\"Keypoints:\\n• Krishna Janmashtami 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
     "        slug=\"pongal-2027\"",
     _HYG),
]
