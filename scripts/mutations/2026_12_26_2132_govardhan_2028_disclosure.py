"""#2132: the govardhan-puja card says, in its significance, that Drik's 2028 date has no sunrise inside its Pratipada.

The row keeps Drik Panchang's 2028-10-18 (chief ruled 2026-12-26) and says, as computed facts only, that this site's New Delhi
sunrise count finds Amavasya at sunrise on 18 October 2028 and Dwitiya on 19 October. Each row drops the clause, moves a date or a
tithi in it, adds a word the ruling forbids, lets Dwitiya leak out of the significance, moves the registry date, or reverts the
expected table's note, and names the test in tests/test_festival_copy_2048_govardhan.py that must go red. The anchors are the
multi-line literals of the significance as it wraps in festival_registry.py; the sibling file
2026_12_23_2048_govardhan_registry_copy.py carries the same text as `_SIG_HERE`, so a rewrap changes both."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_T = "tests/test_festival_copy_2048_govardhan.py"
_CLAUSE_T = "test_the_2028_clause_matches_the_sites_own_sunrise_count"
_BANNED = "test_the_2028_clause_gives_no_account_of_drik_rule_or_a_custom"
_DWITIYA = "test_dwitiya_is_named_once_and_only_in_the_significance"
_JSON_T = "test_the_expected_table_records_the_2132_ruling_as_a_closed_disagreement"

_CLAUSE = (
    '"here and the day on which the tithi is running at sunrise need not be the same: "\n'
    '            "Drik Panchang (New Delhi) lists this day on 18 October 2028, while this site\'s New "\n'
    '            "Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 and Dwitiya "\n'
    '            "on 19 October, with no sunrise inside the Pratipada between them. "\n'
)
_LISTS = '"Drik Panchang (New Delhi) lists this day on 18 October 2028, while this site\'s New "\n'
_FINDS = '"Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 and Dwitiya "\n'
_NEXT = '"on 19 October, with no sunrise inside the Pratipada between them. "\n'
_DATES = 'dates={2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-18"},\n        rule="Kartika Shukla Pratipada'
_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",'
_JSON_RULING = "#2132: chief ruled 2026-12-26 to keep Drik's 2028-10-18"

MUTATIONS = [
    ("#2132: govardhan significance drops the whole 2028 clause (back to the bare 'need not be the same')",
     _REG,
     _CLAUSE,
     '"here and the day on which the tithi is running at sunrise need not be the same. "\n',
     _CLAUSE_T),
    ("#2132: govardhan clause lists Drik's day as 19 October 2028 (the sunrise day, not Drik's)",
     _REG,
     _LISTS,
     '"Drik Panchang (New Delhi) lists this day on 19 October 2028, while this site\'s New "\n',
     _CLAUSE_T),
    ("#2132: govardhan clause says Pratipada, not Amavasya, is running at sunrise on the 18th",
     _REG,
     _FINDS,
     '"Delhi sunrise count finds Pratipada running at sunrise on 18 October 2028 and Dwitiya "\n',
     _CLAUSE_T),
    ("#2132: govardhan clause says Dwitiya falls on 20 October, not the 19th",
     _REG,
     _NEXT,
     '"on 20 October, with no sunrise inside the Pratipada between them. "\n',
     _CLAUSE_T),
    ("#2132: govardhan clause says the Pratipada has a sunrise in it (the opposite of the measured fact)",
     _REG,
     _NEXT,
     '"on 19 October, with a sunrise inside the Pratipada between them. "\n',
     _CLAUSE_T),
    ("#2132: govardhan clause gives an account of Drik's rule ('midday') the ruling cut as unsourced",
     _REG,
     _NEXT,
     '"on 19 October, with no sunrise inside the Pratipada between them, which Drik reads at midday. "\n',
     _BANNED),
    ("#2132: govardhan 2028 date moves to the sunrise day 2028-10-19 while the clause still says the listed day is Amavasya's",
     _REG,
     _DATES,
     'dates={2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-19"},\n        rule="Kartika Shukla Pratipada',
     _CLAUSE_T),
    ("#2132: govardhan note_en names Dwitiya (the clause's tithi leaks out of the significance)",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi before Dwitiya.",',
     _DWITIYA),
    ("#2132: the expected table's govardhan note stops recording the chief ruling and calls it a product call again",
     _JSON,
     _JSON_RULING,
     "which reckoning the site follows is a product call: Drik's 2028-10-18",
     _JSON_T),
]
