"""#2048 slice 40: the gita-jayanti-2027 Article entry and its edges.

Each row moves a date, a rule, a window word or a related card, or adds a word the ruling bans, and names the test that must go red.
Article rows name tests in tests/test_gita_jayanti_2027_claims.py; the dates[2026] row names the 2026 page's own date test. The
page rows (frontend half) edit templates/learn/gita-jayanti-2027.html and static/learn/gita-jayanti-2027/hero.svg, one row per
concern: a clock time, the word midnight, a Wednesday/Thursday tithi swap, a Gita narrative sentence, an outbound link, the hero bar,
the hero title id and a deity-identification sentence. The festival_registry.py row is unchanged by this slice apart from a comment, so every festival row here moves a
field the new tests pin. The vivah-panchami related-tuple row is in this file because the edge to this page is this slice's."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_DATE = "test_gj27_registry_row_is_9_december_2027_and_the_ephemeris_agrees"
_DATE26 = "test_gj_registry_row_is_20_december_2026_and_the_ephemeris_agrees"
_HYG = "test_gj27_the_registry_entry_hygiene"
_FAQS = "test_gj27_faqs_state_the_date_the_which_day_answer_the_friday_sunrise_tithi_and_what_the_page_does_not_give"
_EDGE = "test_gj27_vivah_panchami_links_here_through_its_fourth_related_card_and_this_page_links_back"
_REUSE = "test_gj27_the_registry_article_reuses_no_sentence_of_the_festival_row"

_DATES = 'dates={2026: "2026-12-20", 2027: "2027-12-09", 2028: "2028-11-27"},\n        rule="Margashirsha Shukla Ekadashi",\n        observance_window="sunrise",'
_VP_REL = 'related=("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "gita-jayanti-2027"),'
_RELATED = 'related=("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "dattatreya-jayanti-2027"),'
_SUMMARY = "Gita Jayanti 2027 is on Thursday, 9 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Ekadashi."
_FAQ2 = "It is running at Thursday's sunrise; this page does not say which reckoning a given almanac follows."
_WINDOW = "Dashami, the tithi before the Ekadashi. By this site's ephemeris the Ekadashi begins in the early hours of Thursday, before sunrise, and ends"
_WED = "Wednesday's sunrise falls in Dashami, the tithi before the Ekadashi."
_FAQ3 = "the Ekadashi is over before that sunrise; this page states the tithi and passes no judgement on it."
_TPL = "src/astro_ai/templates/learn/gita-jayanti-2027.html"
_HERO = "src/astro_ai/static/learn/gita-jayanti-2027/hero.svg"
_WIN = "test_gj27_the_window_words_are_the_ephemeris"
_BAN = "test_gj27_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template"
_ROUTE = "test_gj27_route_is_200_with_the_date_weekday_source_and_speakable_body"
_LINKS = "test_gj27_links_are_the_hub_the_panchang_and_the_vivah_muhurat_page_only"
_HEROT = "test_gj27_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one"
_FAQ4 = "how Gita Jayanti is kept. The date is Drik Panchang's for New Delhi, and the Ekadashi start and end are this site's own computation, given in words."

MUTATIONS = [
    ("#2048 s40: gita-jayanti registry row moves the 2027 date to the Wednesday",
     _REG, _DATES,
     'dates={2026: "2026-12-20", 2027: "2027-12-08", 2028: "2028-11-27"},\n        rule="Margashirsha Shukla Ekadashi",\n        observance_window="sunrise",', _DATE),
    ("#2048 s40: gita-jayanti registry row moves the 2026 date to the Monday",
     _REG, _DATES,
     'dates={2026: "2026-12-21", 2027: "2027-12-09", 2028: "2028-11-27"},\n        rule="Margashirsha Shukla Ekadashi",\n        observance_window="sunrise",', _DATE26),
    ("#2048 s40: gita-jayanti registry row changes the rule to the Krishna Ekadashi",
     _REG, _DATES,
     'dates={2026: "2026-12-20", 2027: "2027-12-09", 2028: "2028-11-27"},\n        rule="Margashirsha Krishna Ekadashi",\n        observance_window="sunrise",', _DATE),
    ("#2048 s40: gita-jayanti registry row changes the window to madhyahna",
     _REG, _DATES,
     'dates={2026: "2026-12-20", 2027: "2027-12-09", 2028: "2028-11-27"},\n        rule="Margashirsha Shukla Ekadashi",\n        observance_window="madhyahna",', _DATE),
    ("#2048 s40: vivah-panchami-2027 drops the inbound edge to gita-jayanti-2027",
     _LEARN, _VP_REL, 'related=("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "vivah-muhurat-2027"),', _EDGE),
    ("#2048 s40: gita-jayanti-2027 Article swaps a related card",
     _LEARN, _RELATED, 'related=("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "diwali-muhurat-2026"),', _HYG),
    ("#2048 s40: gita-jayanti-2027 summary names Wednesday",
     _LEARN, _SUMMARY,
     "Gita Jayanti 2027 is on Wednesday, 8 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Ekadashi.", _HYG),
    ("#2048 s40: gita-jayanti-2027 FAQ claims which reckoning a temple follows",
     _LEARN, _FAQ2, "It is running at Thursday's sunrise; this page says a temple at Ujjain follows the sunrise tithi.", _FAQS),
    ("#2048 s40: gita-jayanti-2027 FAQ claims the Smarta reckoning",
     _LEARN, _FAQ2, "It is running at Thursday's sunrise; this page says the Smarta reckoning follows it.", _HYG),
    ("#2048 s40: gita-jayanti-2027 FAQ moves the Ekadashi start to the evening",
     _LEARN, _WINDOW, "Dashami, the tithi before the Ekadashi. By this site's ephemeris the Ekadashi begins in the evening of Thursday, after sunset, and ends", _FAQS),
    ("#2048 s40: gita-jayanti-2027 FAQ prints the word midnight",
     _LEARN, _WINDOW, "Dashami, the tithi before the Ekadashi. By this site's ephemeris the Ekadashi begins just after midnight on Thursday, before sunrise, and ends", _HYG),
    ("#2048 s40: gita-jayanti-2027 FAQ puts Dwadashi at Wednesday's sunrise",
     _LEARN, _WED, "Wednesday's sunrise falls in Dwadashi, the tithi after the Ekadashi.", _FAQS),
    ("#2048 s40: gita-jayanti-2027 FAQ judges the Friday sunrise tithi",
     _LEARN, _FAQ3, "the Ekadashi is over before that sunrise; this page states the tithi and calls it the day to break the fast.", _FAQS),
    ("#2048 s40: gita-jayanti-2027 FAQ reuses the festival row's note sentence",
     _LEARN, _FAQ4, _FAQ4 + " The 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day.", _REUSE),
    ("#2048 s40: gita-jayanti-2027 page prints a clock time for the Ekadashi start",
     _TPL, "beginning in the early hours of Thursday, before sunrise,", "beginning at 2:59 on Thursday, before sunrise,", _WIN),
    ("#2048 s40: gita-jayanti-2027 page prints the word midnight",
     _TPL, "A tithi can span two civil days.", "A tithi can span two civil days, midnight to midnight.", _BAN),
    ("#2048 s40: gita-jayanti-2027 page swaps the tithi at Wednesday's sunrise to Ekadashi",
     _TPL, "the tithi at Wednesday&rsquo;s sunrise is Dashami", "the tithi at Wednesday&rsquo;s sunrise is Ekadashi", _ROUTE),
    ("#2048 s40: gita-jayanti-2027 page adds a Kurukshetra narrative sentence",
     _TPL, "We cite no source for the customs of this day, so this page gives none.",
     "We cite no source for the customs of this day, so this page gives none. The day recalls the teaching at Kurukshetra.", _BAN),
    ("#2048 s40: gita-jayanti-2027 page adds an outbound link",
     _TPL, '<a href="/festivals">festivals page</a> carry.', '<a href="https://www.drikpanchang.com/">festivals page</a> carry.', _LINKS),
    ("#2048 s40: gita-jayanti-2027 hero moves the bar to the first day",
     _HERO, '<rect x="153.2" y="150" width="101.5"', '<rect x="98.3" y="150" width="101.5"', _HEROT),
    ("#2048 s40: gita-jayanti-2027 hero renames the title id",
     _HERO, 'id="title-gj27"', 'id="title-gj"', _HEROT),
    ("#2048 s40: gita-jayanti-2027 page identifies the deity the day honours",
     _TPL, "We cite no source for the customs of this day, so this page gives none.",
     "We cite no source for the customs of this day, so this page gives none. The day honours Vishnu.", _BAN),
]
