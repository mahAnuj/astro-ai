"""#2294: the kalabhairav-jayanti row and page stop naming a deity ("Bhairava, a fierce form of Shiva"): 0 hits for Bhairava in
knowledge/*.md. Each row restores one removed wording and names the test that must go red. The first three rows name the registry
test in tests/test_festival_copy_2048_kalabhairav_jayanti.py; the last names the page test in
tests/test_kalabhairav_jayanti_2027_claims.py. The row copy that the 2048 file's anchors now point at is the new wording."""

_REG = "src/astro_ai/festival_registry.py"
_PAGE = "src/astro_ai/templates/learn/kalabhairav-jayanti-2027.html"
_ROW = "test_no_deity_identification_in_the_row_kalabhairav_jayanti"
_PAGE_TEST = "test_kb_the_page_names_no_deity"

_NOTE = 'note_en="The date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",'
_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",'
_SIG = '"Kalabhairav Jayanti falls on the eighth tithi (Ashtami) of the waning fortnight that "'
_SENTENCE = "  We cite no source for the customs of this day, so this page gives none."

MUTATIONS = [
    ("#2294: kalabhairav-jayanti note_en names Bhairava as a fierce form of Shiva again",
     _REG, _NOTE,
     'note_en="Observed as the day of Bhairava, a fierce form of Shiva; the date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",',
     _ROW),
    ("#2294: kalabhairav-jayanti note_hi names Bhairava as a fierce form of Shiva again",
     _REG, _NOTE_HI,
     'note_hi="भैरव का दिन माना जाता है, शिव का एक उग्र रूप — दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",',
     _ROW),
    ("#2294: kalabhairav-jayanti significance opens with the deity sentence again",
     _REG, _SIG,
     '"Kalabhairav Jayanti is observed as the day of Bhairava, a fierce form of Shiva. "\n            "It falls on the eighth tithi (Ashtami) of the waning fortnight that "',
     _ROW),
    ("#2294: kalabhairav-jayanti-2027 page carries the deity sentence again",
     _PAGE, _SENTENCE,
     "  The day is observed as the day of Bhairava, a fierce form of Shiva.\n" + _SENTENCE,
     _PAGE_TEST),
]
