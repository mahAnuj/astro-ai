"""#2048 slice 38: the kalabhairav-jayanti registry row and the kalabhairav-jayanti-2027 Article entry.

Each row restores one pre-fix string, adds a word the ruling bans, moves a date or drops a pinned card, and names the test that must
go red. Copy rows name tests in tests/test_festival_copy_2048_kalabhairav_jayanti.py; Article rows name tests in
tests/test_kalabhairav_jayanti_2027_claims.py. No row targets the page template or the hero: neither existed when this file landed
(the frontend dispatch adds them); page rows belong in a follow-up file. No row anchors on the kartika-purnima related tuple: its
own mutation file already does."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_COPY = "test_the_row_carries_the_exact_new_english_copy_kalabhairav_jayanti"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_kalabhairav_jayanti"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field_kalabhairav_jayanti"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged_kalabhairav_jayanti"
_HYG = "test_kb_the_registry_entry_hygiene"
_FAQS = "test_kb_faqs_state_the_date_the_which_day_answer_and_what_the_page_does_not_give"

_NOTE = 'note_en="Observed as the day of Bhairava, a fierce form of Shiva; the date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",'
_NOTE_HI = 'note_hi="भैरव का दिन माना जाता है, शिव का एक उग्र रूप — दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",'
_SIG_HEAD = '"Kalabhairav Jayanti is observed as the day of Bhairava, a fierce form of Shiva. "'
_OBS = 'observance="We cite no source for how this day is observed, so this card does not say.",\n    ),\n    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n    # agree on all three dates (Margashirsha Shukla Panchami)'
_NAME_HI = 'name_en="Kalabhairav Jayanti",\n        name_hi="कालभैरव जयन्ती",'
_RELATED = 'related=("kartika-purnima-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "vivah-panchami-2027"),'
_SUMMARY = "Kalabhairav Jayanti 2027 is on Saturday, 20 November 2027 (Drik Panchang, New Delhi), Margashirsha Krishna Ashtami."
_FAQ2 = "may list Sunday; this page does not say which reckoning a given almanac follows."

MUTATIONS = [
    ("#2048 s38: kalabhairav-jayanti note_en restores the pre-fix night-worship copy",
     _REG, _NOTE,
     'note_en="Bhairava\'s appearance day — the deity is worshipped at night, with a lamp and a vigil.",', _COPY),
    ("#2048 s38: kalabhairav-jayanti note_en names the Ujjain temple in a new wording",
     _REG, _NOTE,
     'note_en="Observed at the Kal Bhairav temple at Ujjain; the date is the Krishna Ashtami running after sunset.",', _BANNED),
    ("#2048 s38: kalabhairav-jayanti note_hi restores the pre-fix Hindi night-worship copy",
     _REG, _NOTE_HI,
     'note_hi="भैरव प्राकट्य दिवस — रात्रि में भैरव की पूजा, दीप और जागरण के साथ।",', _HI),
    ("#2048 s38: kalabhairav-jayanti note_hi writes an astrology term in English letters",
     _REG, _NOTE_HI,
     'note_hi="भैरव का दिन माना जाता है — Drik Panchang के अनुसार सूर्यास्त के बाद चल रही अष्टमी तिथि।",', _HI),
    ("#2048 s38: kalabhairav-jayanti significance opens with a vigil-and-lamp custom again",
     _REG, _SIG_HEAD,
     '"Kalabhairav Jayanti is kept with a night vigil and a lamp at the Ujjain temple. "', _BANNED),
    ("#2048 s38: kalabhairav-jayanti observance names the fast and the Bhairava Ashtakam again",
     _REG, _OBS,
     'observance="Devotees keep a fast through the day and recite the Bhairava Ashtakam.",\n    ),\n    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n    # agree on all three dates (Margashirsha Shukla Panchami)', _BANNED),
    ("#2048 s38: kalabhairav-jayanti renames the card in Hindi",
     _REG, _NAME_HI,
     'name_en="Kalabhairav Jayanti",\n        name_hi="भैरव जयन्ती",', _FROZEN),
    ("#2048 s38: kalabhairav-jayanti-2027 Article drops the kartika-purnima related card",
     _LEARN, _RELATED, 'related=("tulsi-vivah-2027", "vivah-muhurat-2027", "vivah-panchami-2027"),', _HYG),
    ("#2048 s38: kalabhairav-jayanti-2027 summary names Sunday",
     _LEARN, _SUMMARY,
     "Kalabhairav Jayanti 2027 is on Sunday, 21 November 2027 (Drik Panchang, New Delhi), Margashirsha Krishna Ashtami.", _HYG),
    ("#2048 s38: kalabhairav-jayanti-2027 FAQ claims which reckoning a temple follows",
     _LEARN, _FAQ2, "may list Sunday; this page says a temple at Ujjain follows the sunrise tithi.", _FAQS),
]
