"""#1953: the Pongal and Makar Sankranti copy stops asserting the Thai month, the regional-names list, the "Pongalo
Pongal" cry and the Pongal household customs, none of which knowledge/*.md holds.

Each row restores one deleted claim (or breaks the Drik Panchang attribution that replaced it) and names the test in
tests/test_festival_copy_1953.py that must go red. The 2026-12-09 slice-1 and 2026-12-11 slice-5 files carry the
older rows for the same two registry entries, re-anchored on this text; this file covers what #1953 added."""

_REG = "src/astro_ai/festival_registry.py"
_HOST = "src/astro_ai/templates/learn/makar-sankranti-2027.html"
_FIX = "tests/festival_dates_expected.json"
_REGISTRY = "test_the_registry_asserts_no_unsourced_pongal_or_sankranti_term"
_FIXTURE = "test_the_fixture_asserts_no_unsourced_pongal_or_sankranti_term"
_HOSTPAGE = "test_the_host_page_source_carries_no_pongal_custom_or_regional_name"
_ATTRIB = "test_the_pongal_row_keeps_its_drik_attribution_and_discloses_the_gap"
_NAME = "test_the_pongal_note_does_not_repeat_the_festival_name"
_PAGE = "test_the_makar_sankranti_page_matches_the_registry"

_RULE = 'rule="solar — listed by Drik Panchang on Makara Sankranti day",'
_END = '"here; a Tamil almanac or temple is the place to read one."'
_WHY = ("Drik Panchang prints Pongal 'on Makara Sankranti day' for 2026, 2027 and 2028. Both are solar, so this pair "
        "cannot drift apart.")
_PARA = ('<p>The same festival goes by other names in other regions, among them Magh Bihu in Assam.</p>\n\n')
_BULLET = ('  <li><strong>Pongal.</strong> New rice is cooked with milk and jaggery in a clay pot set outdoors, and the '
           'moment it boils over the household calls out &ldquo;Pongalo Pongal&rdquo;.</li>\n')

MUTATIONS = [
    ("#1953: the Pongal rule gives the first day of Thai as a month again",
     _REG,
     _RULE,
     'rule="solar — first day of Thai, the month that opens at Makar Sankranti",',
     _REGISTRY),
    ("#1953: the Makar Sankranti significance lists the regional names again",
     _REG,
     '"drift."\n',
     '"drift. It is kept under many names across the country: Pongal in the south, Uttarayan "\n'
     '            "in Gujarat, Magh Bihu in Assam."\n',
     _REGISTRY),
    ("#1953: the Pongal observance has the Pongalo Pongal cry again",
     _REG,
     _END,
     '"here; a Tamil almanac or temple is the place to read one. The family calls out Pongalo Pongal."',
     _REGISTRY),
    ("#1953: the Pongal observance has the clay pot and banana leaf again",
     _REG,
     _END,
     '"here; a Tamil almanac or temple is the place to read one. Rice is cooked in a clay pot and served on a '
     'banana leaf."',
     _REGISTRY),
    ("#1953: the Pongal significance says the two are one event under two names again",
     _REG,
     '"festivals drift."',
     '"festivals drift. The two are one event under two names."',
     _REGISTRY),
    ("#1953: the Pongal rule is no longer solar",
     _REG,
     _RULE,
     _RULE.replace("solar", "lunar"),
     _ATTRIB),
    ("#1953: the Pongal significance drops the Drik Panchang attribution",
     _REG,
     '"Drik Panchang lists Pongal on Makara Sankranti day in 2026, 2027 and 2028, so the "',
     '"Pongal falls on Makara Sankranti day in 2026, 2027 and 2028, so the "',
     _ATTRIB),
    ("#1953: the Pongal note repeats the festival name again (#1794 item 1)",
     _REG,
     'note_en="Listed by Drik Panchang on Makara Sankranti day."',
     'note_en="Pongal — listed by Drik Panchang on Makara Sankranti day."',
     _NAME),
    ("#1953: the fixture's Pongal rule gives the Thai month again",
     _FIX,
     '"solar - listed by Drik Panchang on Makara Sankranti day"',
     '"solar - first day of Thai, the month opening at Makar Sankranti"',
     _FIXTURE),
    ("#1953: the fixture's shared-date reason says the first day of Thai again",
     _FIX,
     _WHY,
     "Thai Pongal is the first day of Thai, the solar month that opens at Makar Sankranti. Both are solar, so this "
     "pair cannot drift apart.",
     _FIXTURE),
    ("#1953: the host page has the Magh Bihu paragraph again",
     _HOST,
     '</ul>\n\n<div class="callout callout-classic">',
     '</ul>\n\n' + _PARA + '<div class="callout callout-classic">',
     _HOSTPAGE),
    ("#1953: the host page has the Pongal bullet with the Pongalo cry again",
     _HOST,
     '  <li><strong>Kites.</strong>',
     _BULLET + '  <li><strong>Kites.</strong>',
     _HOSTPAGE),
    ("#1953: the rendered host page has the Pongal household-custom bullet again",
     _HOST,
     '  <li><strong>Kites.</strong>',
     '  <li><strong>Pongal.</strong> By household custom the first serving is offered to Surya.</li>\n'
     '  <li><strong>Kites.</strong>',
     _PAGE),
]
