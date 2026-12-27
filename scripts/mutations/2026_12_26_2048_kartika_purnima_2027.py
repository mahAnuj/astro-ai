"""#2048 slice 37: the kartika-purnima registry row and the kartika-purnima-2027 Article entry.

Each row restores one pre-fix string, adds a word the ruling bans, moves a date or the window, or drops a pinned card, and names the
test that must go red. Copy rows name tests in tests/test_festival_copy_2048_kartika_purnima.py; Article rows name tests in
tests/test_kartika_purnima_2027_claims.py. No row targets the page template or the hero: neither existed when this file landed (the
frontend dispatch adds them); page rows belong in a follow-up file."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_COPY = "test_the_row_carries_the_exact_new_english_copy_kartika_purnima"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_kartika_purnima"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field_kartika_purnima"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged_kartika_purnima"
_RULE = "test_the_rule_and_the_window_are_unchanged_kartika_purnima"
_HYG = "test_kp_the_registry_entry_hygiene"
_FAQS = "test_kp_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give"
_INBOUND = "test_kp_tulsi_vivah_links_here_through_its_fourth_related_card_and_this_page_links_back"
_ROW = "test_kp_registry_row_is_14_november_2027_and_the_ephemeris_agrees"

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Purnima (full-moon, 15th) tithi of the Shukla paksha of Kartika.",'
_DATES = 'dates={2026: "2026-11-24", 2027: "2027-11-14", 2028: "2028-11-02"},'
_WIN = _DATES + '\n        rule="Kartika Shukla Purnima",\n        observance_window="sunrise, Purnima prevailing",'
_RELATED = 'related=("tulsi-vivah-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "kalabhairav-jayanti-2027"),'
_FAQ2 = "It is running at Sunday's sunrise, and at neither Saturday's (Chaturdashi) nor Monday's (Pratipada)."

MUTATIONS = [
    ("#2048 s37: kartika-purnima note_en restores the pre-fix river-dip copy",
     _REG, _NOTE,
     'note_en="Full moon of Kartika — a day for a holy river dip, deepdaan and lamps at the water\'s edge.",', _COPY),
    ("#2048 s37: kartika-purnima note_en names Guru Nanak in a new wording",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Purnima tithi, when Guru Nanak is remembered.",', _BANNED),
    ("#2048 s37: kartika-purnima note_en calls the day auspicious",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the auspicious Purnima (full-moon, 15th) tithi of Kartika.",', _BANNED),
    ("#2048 s37: kartika-purnima Hindi note restores the snan copy",
     _REG, 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कार्तिक के शुक्ल पक्ष की पूर्णिमा (पंद्रहवीं) तिथि।",',
     'note_hi="कार्तिक की पूर्णिमा — पवित्र नदी में स्नान, दीपदान और जल के किनारे दीप जलाने का दिन।",', _HI),
    ("#2048 s37: kartika-purnima Hindi note loses its closing danda",
     _REG, 'पूर्णिमा (पंद्रहवीं) तिथि।",', 'पूर्णिमा (पंद्रहवीं) तिथि",', _HI),
    ("#2048 s37: kartika-purnima 2027 date moves a day",
     _REG, _DATES, 'dates={2026: "2026-11-24", 2027: "2027-11-15", 2028: "2028-11-02"},', _FROZEN),
    ("#2048 s37: kartika-purnima window moves to pradosh",
     _REG, _WIN, _DATES + '\n        rule="Kartika Shukla Purnima",\n        observance_window="pradosh",', _RULE),
    ("#2048 s37: kartika-purnima Article drops the tulsi-vivah related card",
     _LEARN, _RELATED, 'related=("devuthani-ekadashi-2027", "vivah-muhurat-2027"),', _HYG),
    ("#2048 s37: tulsi-vivah Article drops its fourth related card (the inbound edge)",
     _LEARN, '"devshayani-ekadashi-2027", "kartika-purnima-2027"),', '"devshayani-ekadashi-2027"),', _INBOUND),
    ("#2048 s37: kartika-purnima FAQ answer says Saturday",
     _LEARN, "Sunday. By this site's ephemeris the Purnima begins on Saturday morning and ends on Sunday morning", "Saturday. By this site's ephemeris the Purnima begins on Saturday morning and ends on Sunday morning", _FAQS),
    ("#2048 s37: kartika-purnima FAQ answer prints a clock time",
     _LEARN, _FAQ2, "It is running at Sunday's sunrise, and ends at 08:55.", _FAQS),
    ("#2048 s37: kartika-purnima Article summary names the river bath",
     _LEARN, "with no clock time and no window for any rite.\",\n        seo_title=\"Kartika Purnima 2027",
     "with a river bath at dawn.\",\n        seo_title=\"Kartika Purnima 2027", _HYG),
    ("#2048 s37: kartika-purnima 2027 FAQ date is the Saturday",
     _LEARN, "Kartika Purnima 2027 is on Sunday, 14 November 2027, as listed", "Kartika Purnima 2027 is on Saturday, 13 November 2027, as listed", _FAQS),
]
