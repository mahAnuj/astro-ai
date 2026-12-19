"""#1987: the PR gates scripts/verify_panchang_angas.py and scripts/verify_token_budget.py must
build every chart at pinned coordinates, never through live Nominatim. Each row re-introduces ONE
live `compute_chart` (the exact shape that failed in run 50440354478) and names the test that
must go red. One area file, a literal list (test_mutation_tables.py requires it)."""

_ANGAS = "scripts/verify_panchang_angas.py"
_ANGAS_TEST = "test_the_whole_gate_runs_without_touching_the_geocoder"

MUTATIONS = [
    ("1987: the almanac gate's census chart geocodes New Delhi live again",
     _ANGAS,
     '    try:\n        chart = _delhi_chart()\n    except Exception as exc:',
     '    try:\n        chart = compute_chart("2000-01-01", "12:00", CITY)\n    except Exception as exc:',
     _ANGAS_TEST),
    ("1987: Gate 8 (Gulikai) geocodes New Delhi live again",
     _ANGAS,
     '    chart = _delhi_chart()\n    for iso, abbr, sr, ss, gs, ge in GULIKAI_ALMANAC:',
     '    chart = compute_chart("2000-01-01", "12:00", CITY)\n    for iso, abbr, sr, ss, gs, ge in GULIKAI_ALMANAC:',
     _ANGAS_TEST),
    ("1987: Gate 5 (single pada) geocodes inside its 130-date loop again",
     _ANGAS,
     '            c = _delhi_chart(d.isoformat(), "10:30")\n',
     '            c = compute_chart(d.isoformat(), "10:30", CITY)\n',
     _ANGAS_TEST),
    ("1987: Gate 7 (moon rise/set) geocodes New Delhi live again",
     _ANGAS,
     '        delhi = _delhi_chart()\n',
     '        delhi = compute_chart("2000-01-01", "12:00", CITY)\n',
     _ANGAS_TEST),
    ("1987: the token gate's rashifal chart geocodes Mumbai live again",
     "scripts/verify_token_budget.py",
     '    chart_mod.geocode_place = lambda place: _RASHIFAL_PINNED_PLACE\n',
     '    chart_mod.geocode_place = chart_mod.geocode_place\n',
     "test_no_measurement_reaches_the_geocoder"),
]
