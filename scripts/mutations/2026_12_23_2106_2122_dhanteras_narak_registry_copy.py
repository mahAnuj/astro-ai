"""#2106 + #2122 (follow-up to #2048 / #2087): the dhanteras and narak-chaturdashi registry rows stop asserting what no held
source carries.

Each row restores one pre-fix string, or deletes one kept sentence or attribution, or moves a date, and names the test in
tests/test_festival_copy_2122.py that must go red. The note_en / note_hi rows are the ones that reach the rashifal prompt, the
daily email and /panchang/<date> (llm.py reads only those); the last row breaks the panchang template that prints note_en to the
visitor. The two rows are mutated separately: a single shared anchor would match once for each festival and fail the preflight."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_PANCHANG = "src/astro_ai/templates/panchang.html"
_COPY = "test_the_row_carries_the_exact_new_english_copy"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry"
_WINDOW = "test_the_window_is_not_a_date_selector_and_not_a_worship_time"
_PAGE = "test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old"
_TABLE = "test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates"

_DH_NOTE = ('note_en="Listed by Drik Panchang (New Delhi): the Trayodashi (13th) tithi of the Krishna paksha.",')
_DH_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की त्रयोदशी तिथि।",'
_DH_WIN = 'observance_window="Trayodashi tithi, as listed by Drik Panchang (New Delhi)",'
_DH_OBS = 'observance="We cite no source for how this day is observed, so this card does not say.",\n    ),\n    Festival(\n        slug="diwali",'
_DH_SIG_HEAD = '"Trayodashi is the thirteenth tithi, the 28th of the lunar month, in the waning "\n'
_DH_CONVENTION = (
    '"Krishna paksha. A tithi can begin partway through one civil day and end partway "\n'
    '            "through the next, so the day listed here and the day the tithi is at sunrise can "\n'
    '            "differ by one. We cite no source for the customs of this day, so this card gives none."\n'
)
_DH_DATES = 'dates={2026: "2026-11-06", 2027: "2027-10-27", 2028: "2028-10-15"},\n        rule="Kartika Krishna Trayodashi'

_NK_NOTE = ('note_en="Listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before '
            'Amavasya.",')
_NK_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले।",'
_NK_WIN = 'observance_window="Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",'
_NK_OBS = 'observance="We cite no source for how this day is observed, so this card does not say.",\n        # Behind Diwali'
_NK_SIG_HEAD = '"Chaturdashi is the fourteenth tithi, the 29th of the lunar month, in the waning "\n'
_NK_NO_SOURCE = (
    '"is at sunrise can differ by one. We cite no source for the customs of this day, so "\n'
    '            "this card gives none."\n'
)
_NK_DATES = 'dates={2026: "2026-11-08", 2027: "2027-10-28", 2028: "2028-10-17"},\n        rule="Kartika Krishna Chaturdashi'

_JSON_DH_WIN = '"observance_window": "Trayodashi tithi, as listed by Drik Panchang (New Delhi)",'
_JSON_NK_WIN = '"observance_window": "Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",'
_NOTE_P = "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.note_en }}</p>"

MUTATIONS = [
    ("#2106: dhanteras note_en says 'Dhanvantari's day. Buy metal, light the yama deepam' again",
     _REG,
     _DH_NOTE,
     "note_en=\"First day of the Diwali sequence — Dhanvantari's day. Buy metal, light the yama deepam, and do Kubera-Lakshmi "
     "puja at pradosh.\",",
     _COPY),
    ("#2106: dhanteras note_en claims 'the first of the five Diwali days' again (QA of #2124: no source, the learn page refuses it)",
     _REG,
     _DH_NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Trayodashi (13th) tithi of the Krishna paksha, the first of the five Diwali days.",',
     _COPY),
    ("#2106: dhanteras note_hi says 'Dhanvantari jayanti, buy metal, yama deepak' again",
     _REG,
     _DH_NOTE_HI,
     "note_hi=\"दीपावली पर्व का प्रथम दिन — धन्वन्तरि जयन्ती। धातु खरीदें, यम दीपक जलाएँ, प्रदोष काल में कुबेर-लक्ष्मी पूजन करें।\",",
     _HI),
    ("#2122: narak-chaturdashi note_en says 'The pre-dawn oil bath, and one lamp facing south for Yama' again",
     _REG,
     _NK_NOTE,
     "note_en=\"The pre-dawn oil bath, and one lamp facing south for Yama. Some years it falls on Diwali itself.\",",
     _COPY),
    ("#2122: narak-chaturdashi note_hi says 'abhyanga snan, dakshinmukhi yama deepak' again",
     _REG,
     _NK_NOTE_HI,
     "note_hi=\"प्रातःकाल अभ्यंग स्नान और द्वार पर दक्षिणमुखी यम दीपक। कुछ वर्षों में यह दीपावली के दिन ही पड़ती है।\",",
     _HI),
    ("#2106: dhanteras significance has the Dhanvantari / churning-of-the-ocean opening again",
     _REG,
     _DH_SIG_HEAD,
     "\"Dhanteras is Dhanvantari Jayanti, the physician rising from the churning of the ocean with the pot of amrita. \"\n",
     _BANNED),
    ("#2122: narak-chaturdashi significance has the Narakasura / Satyabhama story again",
     _REG,
     _NK_SIG_HEAD,
     "\"Chaturdashi remembers Krishna and Satyabhama killing Narakasura, in the waning \"\n",
     _BANNED),
    ("#2106: dhanteras observance has 'Buying metal is the day's best-known custom' again",
     _REG,
     _DH_OBS,
     "observance=\"Buying metal is the day's best-known custom, and a lamp is lit for Yama.\",\n    ),\n    Festival(\n"
     "        slug=\"diwali\",",
     _BANNED),
    ("#2122: narak-chaturdashi observance has the abhyanga snan 'central act' again",
     _REG,
     _NK_OBS,
     "observance=\"The abhyanga snan is the central act, done in the dark.\",\n        # Behind Diwali",
     _BANNED),
    ("#2106: dhanteras window is 'pradosh (dusk)' again (an unsourced term)",
     _REG,
     _DH_WIN,
     "observance_window=\"pradosh (dusk)\",",
     _COPY),
    ("#2122: narak-chaturdashi window is 'pre-dawn, Chaturdashi prevailing' again (an unsourced term)",
     _REG,
     _NK_WIN,
     "observance_window=\"pre-dawn, Chaturdashi prevailing\",",
     _COPY),
    ("#2106: dhanteras window starts 'sunrise' (Gate B would then demand the day after for 2026 and 2028)",
     _REG,
     _DH_WIN,
     "observance_window=\"sunrise, Trayodashi prevailing\",",
     _WINDOW),
    ("#2106: dhanteras significance drops the sentence that the listed day and the sunrise day can differ",
     _REG,
     _DH_CONVENTION,
     "\"Krishna paksha. We cite no source for the customs of this day, so this card gives none.\"\n",
     _COPY),
    ("#2122: narak-chaturdashi significance drops the 'we cite no source' sentence",
     _REG,
     _NK_NO_SOURCE,
     "\"is at sunrise can differ by one.\"\n",
     _COPY),
    ("#2106: dhanteras 2028 date moves to the sunrise day 2028-10-16 (the product call, not made here)",
     _REG,
     _DH_DATES,
     "dates={2026: \"2026-11-06\", 2027: \"2027-10-27\", 2028: \"2028-10-16\"},\n        rule=\"Kartika Krishna Trayodashi",
     _FROZEN),
    ("#2122: narak-chaturdashi 2027 date moves to Diwali's day 2027-10-29",
     _REG,
     _NK_DATES,
     "dates={2026: \"2026-11-08\", 2027: \"2027-10-29\", 2028: \"2028-10-17\"},\n        rule=\"Kartika Krishna Chaturdashi",
     _FROZEN),
    ("#2106: the expected table keeps the old dhanteras window, so JSON and registry diverge",
     _JSON,
     _JSON_DH_WIN,
     "\"observance_window\": \"pradosh (dusk)\",",
     _JSON_T),
    ("#2122: the expected table keeps the old narak-chaturdashi window, so JSON and registry diverge",
     _JSON,
     _JSON_NK_WIN,
     "\"observance_window\": \"pre-dawn, Chaturdashi prevailing\",",
     _JSON_T),
    ("#2106 / #2122: the panchang date page prints the festival name instead of its note_en",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_en }}</p>",
     _PAGE),
]
