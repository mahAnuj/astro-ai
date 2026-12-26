"""#2087 (follow-up to #2048 / #1764): the mahalaya-amavasya registry row stops asserting what no held source carries.

Each row restores one pre-fix string, or deletes one kept sentence or attribution, and names the test in
tests/test_festival_copy_2087.py that must go red. The note_en / note_hi rows are the ones that reach the rashifal
prompt, the daily email and /panchang/<date> (llm.py reads only those); the last row breaks the panchang template that
prints note_en to the visitor."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_PANCHANG = "src/astro_ai/templates/panchang.html"
_COPY = "test_the_row_carries_the_exact_new_english_copy"
_HI = "test_the_hindi_note_is_devanagari_attributed_and_ends_in_a_danda"
_BANNED = "test_no_banned_phrase_survives_in_any_text_field"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry"
_WINDOW = "test_the_window_is_not_a_date_selector_and_not_a_worship_time"
_GAP_PAGE = "test_2093_the_panchang_box_says_the_listed_day_and_the_sunrise_day_can_differ_by_one"
_GAP_HI = "test_2093_the_hindi_note_carries_the_same_sentence"
_PAGE = "test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old"

_NOTE_EN = "note_en=\"Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha. A tithi can begin partway through one civil day and end partway through the next; the day Drik Panchang lists and the day the tithi is running at sunrise can differ by one day.\","
_NOTE_HI = "note_hi=\"दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की अमावस्या तिथि। एक तिथि किसी नागरिक दिन के बीच में आरम्भ होकर अगले दिन के बीच में समाप्त हो सकती है; दृक पंचांग जिस दिन को सूचीबद्ध करता है और जिस दिन सूर्योदय के समय तिथि चल रही होती है, उनमें एक दिन का अन्तर हो सकता है।\","
_RULE = "rule=\"Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi)\","
_WIN = "observance_window=\"Amavasya tithi, as listed by Drik Panchang (New Delhi)\","
# Anchored on the mahalaya significance's closing line: since #2122 two more rows carry the same observance sentence.
_MAH_SIG_END = "\"so this card gives none.\"\n        ),\n        "
_OBS = _MAH_SIG_END + "observance=\"We cite no source for how this day is observed, so this card does not say.\","
_SIG_HEAD = "\"Amavasya is the thirtieth and last tithi of the waning Krishna paksha, the New Moon. \"\n"
_CONVENTION = (
    "\"A tithi can begin partway through one civil day and end partway through the next, so \"\n"
    "            \"the day listed here and the day the tithi is at sunrise can differ by one. Amavasya \"\n"
)
_NO_SOURCE = (
    "\"is widely kept as a day for ancestral rites; we cite no source that describes them, \"\n"
    "            \"so this card gives none.\"\n"
)
_DATES = "dates={2026: \"2026-10-10\", 2027: \"2027-09-29\", 2028: \"2028-09-18\"},\n        rule=\"Ashwina Krishna Amavasya"
_JSON_WIN = "\"observance_window\": \"Amavasya tithi, as listed by Drik Panchang (New Delhi)\","
_NOTE_P = "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.note_en }}</p>"

MUTATIONS = [
    ("#2087: mahalaya-amavasya note_en says 'Last day of Pitru Paksha — shraddha for every ancestor' again",
     _REG,
     _NOTE_EN,
     "note_en=\"Last day of Pitru Paksha — shraddha for every ancestor, including those whose tithi is not known.\",",
     _COPY),
    ("#2087: mahalaya-amavasya note_hi says 'last day of Pitru Paksha, shraddha for all the pitrs' again",
     _REG,
     _NOTE_HI,
     "note_hi=\"पितृ पक्ष का अन्तिम दिन — सभी पितरों का श्राद्ध, उनका भी जिनकी तिथि ज्ञात नहीं।\",",
     _HI),
    ("#2087: mahalaya-amavasya rule says it closes Pitru Paksha again",
     _REG,
     _RULE,
     "rule=\"Ashwina Krishna Amavasya (purnimanta), closing Pitru Paksha\",",
     _COPY),
    ("#2087: mahalaya-amavasya significance has the Shraddha-for-every-ancestor opening again",
     _REG,
     _SIG_HEAD,
     "\"The amavasya that closes the fortnight of Pitru Paksha. Shraddha through that fortnight is offered on the \"\n"
     "            \"tithi an ancestor died. \"\n",
     _BANNED),
    ("#2087: mahalaya-amavasya observance has tarpan with sesame and kusha, facing south, again",
     _REG,
     _OBS,
     _MAH_SIG_END + "observance=\"By common practice, tarpan is offered with water, black sesame and kusha grass, facing south, in the "
     "afternoon (aparahna) hours.\",",
     _BANNED),
    ("#2087: mahalaya-amavasya window is 'aparahna, Amavasya prevailing' again (an unsourced term)",
     _REG,
     _WIN,
     "observance_window=\"aparahna, Amavasya prevailing\",",
     _COPY),
    ("#2087: mahalaya-amavasya window starts 'sunrise' (Gate B would then demand Thursday for 2027)",
     _REG,
     _WIN,
     "observance_window=\"sunrise, Amavasya prevailing\",",
     _WINDOW),
    ("#2087: mahalaya-amavasya significance drops the sentence that the listed day and the sunrise day can differ",
     _REG,
     _CONVENTION,
     "\"Amavasya \"\n",
     _COPY),
    ("#2087: mahalaya-amavasya significance drops the 'we cite no source' sentence",
     _REG,
     _NO_SOURCE,
     "\"is widely kept as a day for ancestral rites.\"\n",
     _COPY),
    ("#2087: mahalaya-amavasya 2027 date moves to Thursday 2027-09-30 (the product call, not made here)",
     _REG,
     _DATES,
     "dates={2026: \"2026-10-10\", 2027: \"2027-09-30\", 2028: \"2028-09-18\"},\n        rule=\"Ashwina Krishna Amavasya",
     _FROZEN),
    ("#2087: the expected table keeps the old mahalaya-amavasya window, so JSON and registry diverge",
     _JSON,
     _JSON_WIN,
     "\"observance_window\": \"aparahna, Amavasya prevailing\",",
     _JSON_T),
    ("#2087: the panchang date page prints the festival name instead of its note_en",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_en }}</p>",
     _PAGE),
    ("#2093: mahalaya-amavasya note_en drops the listed-day / sunrise-day sentence (back to the one-sentence note)",
     _REG,
     _NOTE_EN,
     "note_en=\"Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha.\",",
     _GAP_PAGE),
    ("#2093: mahalaya-amavasya note_hi drops the listed-day / sunrise-day clause (back to the one-sentence note)",
     _REG,
     _NOTE_HI,
     "note_hi=\"दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की अमावस्या तिथि।\",",
     _GAP_HI),
    ("#2093: mahalaya-amavasya note_en says the days 'can differ by two days' (the claim is one)",
     _REG,
     "can differ by one day.\",\n        note_hi",
     "can differ by two days.\",\n        note_hi",
     _GAP_PAGE),
]
