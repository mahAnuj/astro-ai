"""#2048 slice 39: the vivah-panchami registry row and the vivah-panchami-2027 Article entry.

Each row restores one pre-fix string, adds a word the ruling bans, moves a date, edits a clock time or drops a pinned card, and names
the test that must go red. Copy rows name tests in tests/test_festival_copy_2048_vivah_panchami.py; Article rows name tests in
tests/test_vivah_panchami_2027_claims.py. No row targets the page template or the hero: neither existed when this file landed (the
frontend dispatch adds them); page rows belong in a follow-up file. The kalabhairav related-tuple row is in this file because the
edge to this page is this slice's; the kalabhairav file's own row anchors the same tuple and moved with it."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_COPY = "test_the_row_carries_the_exact_new_english_copy_vivah_panchami"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_vivah_panchami"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field_vivah_panchami"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged_vivah_panchami"
_CLOCK = "test_the_clock_times_the_significance_prints_are_the_ephemeris_vivah_panchami"
_DATE = "test_vp_registry_row_is_3_december_2027_and_the_ephemeris_agrees"
_HYG = "test_vp_the_registry_entry_hygiene"
_FAQS = "test_vp_faqs_state_the_date_the_which_day_answer_and_what_the_page_does_not_give"
_EDGE = "test_vp_kalabhairav_links_here_through_its_fourth_related_card_and_this_page_links_back"

_NOTE = 'note_en="Observed as the day of the wedding of Rama and Sita; the date is the Margashirsha Shukla Panchami (fifth tithi) running at midday, listed by Drik Panchang (New Delhi).",'
_NOTE_HI = 'note_hi="राम और सीता के विवाह का दिन माना जाता है — दृक पंचांग (नई दिल्ली) के अनुसार मध्याह्न में चल रही मार्गशीर्ष शुक्ल पक्ष की पञ्चमी तिथि।",'
_SIG_HEAD = '"Vivah Panchami is observed as the day of the wedding of Rama and Sita, on the "'
_TIMES = 'Panchami begins on the afternoon of 2 December (about 13:45 "'
_OBS = 'observance="We cite no source for how this day is observed, so this card does not say.",\n    ),\n    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n    # agree on all three dates ("Mokshada'
_NAME_HI = 'name_en="Vivah Panchami",\n        name_hi="विवाह पञ्चमी",'
_DATES = 'dates={2026: "2026-12-14", 2027: "2027-12-03", 2028: "2028-11-21"},\n        rule="Margashirsha Shukla Panchami",'
_KB_REL = 'related=("kartika-purnima-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "vivah-panchami-2027"),'
_RELATED = 'related=("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "gita-jayanti-2027"),'
_SUMMARY = "Vivah Panchami 2027 is on Friday, 3 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Panchami."
_FAQ2 = "on Thursday it begins only after midday; this page does not say which reckoning a given almanac follows."

MUTATIONS = [
    ("#2048 s39: vivah-panchami note_en restores the pre-fix Ramcharitmanas copy",
     _REG, _NOTE,
     'note_en="Commemorates the marriage of Rama and Sita — observed with Ramcharitmanas recital, especially at Janakpur and Ayodhya.",', _COPY),
    ("#2048 s39: vivah-panchami note_en names Janakpur in a new wording",
     _REG, _NOTE,
     'note_en="Observed as the day of the wedding of Rama and Sita, kept most fully at Janakpur; the date is the Shukla Panchami running at midday.",', _BANNED),
    ("#2048 s39: vivah-panchami note_hi restores the pre-fix Hindi Ramcharitmanas copy",
     _REG, _NOTE_HI,
     'note_hi="राम-सीता विवाह की स्मृति — रामचरितमानस पाठ के साथ, विशेषकर जनकपुर और अयोध्या में।",', _HI),
    ("#2048 s39: vivah-panchami note_hi writes an astrology term in English letters",
     _REG, _NOTE_HI,
     'note_hi="राम और सीता के विवाह का दिन माना जाता है — Drik Panchang के अनुसार मध्याह्न में चल रही पञ्चमी तिथि।",', _HI),
    ("#2048 s39: vivah-panchami significance says tradition places the wedding on the day again",
     _REG, _SIG_HEAD,
     '"Vivah Panchami commemorates the wedding of Rama and Sita, which tradition places on the "', _BANNED),
    ("#2048 s39: vivah-panchami significance moves the Panchami start by two hours",
     _REG, _TIMES, 'Panchami begins on the afternoon of 2 December (about 15:45 "', _CLOCK),
    ("#2048 s39: vivah-panchami observance names the procession and prasad again",
     _REG, _OBS,
     'observance="Temples of Rama and Sita hold a procession in the day and prasad is shared.",\n    ),\n    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n    # agree on all three dates ("Mokshada', _BANNED),
    ("#2048 s39: vivah-panchami renames the card in Hindi",
     _REG, _NAME_HI,
     'name_en="Vivah Panchami",\n        name_hi="विवाह पंचमी उत्सव",', _FROZEN),
    ("#2048 s39: vivah-panchami moves the 2027 date to the Thursday",
     _REG, _DATES,
     'dates={2026: "2026-12-14", 2027: "2027-12-02", 2028: "2028-11-21"},\n        rule="Margashirsha Shukla Panchami",', _DATE),
    ("#2048 s39: kalabhairav-jayanti-2027 drops the inbound edge to vivah-panchami-2027",
     _LEARN, _KB_REL, 'related=("kartika-purnima-2027", "tulsi-vivah-2027", "vivah-muhurat-2027"),', _EDGE),
    ("#2048 s39: vivah-panchami-2027 Article swaps a related card",
     _LEARN, _RELATED, 'related=("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "gita-jayanti-2026", "gita-jayanti-2027"),', _HYG),
    ("#2048 s39: vivah-panchami-2027 summary names Thursday",
     _LEARN, _SUMMARY,
     "Vivah Panchami 2027 is on Thursday, 2 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Panchami.", _HYG),
    ("#2048 s39: vivah-panchami-2027 FAQ claims which reckoning a temple follows",
     _LEARN, _FAQ2, "on Thursday it begins only after midday; this page says a temple at Janakpur follows the sunrise tithi.", _FAQS),
]
