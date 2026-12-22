"""#2048 (slice 27): the date gate's "sunrise reckoning places the Amavasya" source = the first New Delhi sunrise-tithi
Amavasya in registry-1 .. registry+1 of the mahalaya-amavasya row (this site's own rule, NOT Drik's).

Five rows on the gate edit itself. The tithi index (29 Amavasya, 28 Krishna Chaturdashi) and the sampler (sunrise, not
madhyahna) decide which day it lands on; the window and the registry slug decide where it looks; the phrase key decides
which page sentence it answers for. Written with the source so the new check is proven able to fail, not assumed."""

_GATE = "scripts/verify_learn_article_dates.py"
_PIN = "test_the_date_gate_resolves_the_sunrise_tithi_amavasya_day"

MUTATIONS = [
    ("#2048 sunrise amavasya: the resolver looks for Krishna Chaturdashi (index 28) instead of Amavasya (29)",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 29:", "if lunar_dates._tithi_index_at_sunrise(day) == 28:",
     _PIN),
    ("#2048 sunrise amavasya: the resolver reckons the tithi at madhyahna instead of sunrise",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 29:", "if lunar_dates._tithi_index_at_madhyahna(day) == 29:",
     _PIN),
    ("#2048 sunrise amavasya: the search window shrinks to the registry day alone (2027 sits one day after it)",
     # The anchor runs on to the tithi line because the Purnima resolver beside it carries the same loop header.
     _GATE, "for offset in range(-1, 2):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 29:",
     "for offset in range(0, 1):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 29:",
     _PIN),
    ("#2048 sunrise amavasya: the phrase key is shortened so it also matches ordinary prose about sunrise reckoning",
     _GATE, 'sources["sunrise reckoning places the amavasya"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(',
     "test_control_dropping_the_phrase_from_the_site_line_fails_gate_3"),
    ("#2048 sunrise amavasya: the resolver reads another festival's registry row instead of mahalaya-amavasya",
     _GATE, 'iso = _BY_SLUG["mahalaya-amavasya"].dates.get(year)', 'iso = _BY_SLUG["diwali"].dates.get(year)',
     _PIN),
]
