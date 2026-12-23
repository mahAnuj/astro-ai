"""#2048 slice 29: the date gate's "sunrise reckoning places the Chaturthi" source = the first New Delhi sunrise-tithi
Krishna Chaturthi in registry-1 .. registry+1 of the karva-chauth row (this site's own rule, NOT Drik's).

Seven rows on the gate edit itself. (A madhyahna-sampler row was tried and ESCAPED: Chaturthi holds at madhyahna on the same
three days, so that mutant is equivalent here and is not a row.) The tithi index (18 Krishna Chaturthi, 17 Krishna Tritiya) and the sampled day (this day's
sunrise, not the next day's) decide which day it lands on; the window, the registry slug and the DATA_YEARS guard decide where it looks
and for which years; the phrase key and the resolver it is bound to decide which page sentence it answers for. Unlike
Purnima the sunrise day is the registry day in 2026 and 2028 and one day later only in 2027, so the pin names all three
years. Written with the source so the new check is proven able to fail, not assumed."""

_GATE = "scripts/verify_learn_article_dates.py"
_PIN = "test_the_date_gate_resolves_the_sunrise_tithi_chaturthi_day"

MUTATIONS = [
    ("#2048 sunrise chaturthi: the resolver looks for Krishna Tritiya (index 17) instead of Chaturthi (18)",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 18:", "if lunar_dates._tithi_index_at_sunrise(day) == 17:",
     _PIN),
    ("#2048 sunrise chaturthi: the resolver reads the NEXT day's sunrise tithi, so 2027 lands on Drik's Monday",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 18:",
     "if lunar_dates._tithi_index_at_sunrise(day + timedelta(days=1)) == 18:", _PIN),
    ("#2048 sunrise chaturthi: the search window drops registry+1 (the 2027 sunrise day sits one day after Drik's day)",
     _GATE, "for offset in range(-1, 2):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 18:",
     "for offset in range(-1, 1):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 18:",
     _PIN),
    ("#2048 sunrise chaturthi: the DATA_YEARS guard inverts, so it answers only for years the registry does not cover",
     _GATE, 'if year not in festival_registry.DATA_YEARS:\n        return None\n    iso = _BY_SLUG["karva-chauth"]',
     'if year in festival_registry.DATA_YEARS:\n        return None\n    iso = _BY_SLUG["karva-chauth"]',
     _PIN),
    ("#2048 sunrise chaturthi: the phrase key is shortened so it also matches ordinary prose about sunrise reckoning",
     _GATE, 'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(',
     "test_control_chaturthi_dropping_the_phrase_from_the_site_line_fails_gate_3"),
    ("#2048 sunrise chaturthi: the resolver reads another festival's registry row instead of karva-chauth",
     _GATE, 'iso = _BY_SLUG["karva-chauth"].dates.get(year)', 'iso = _BY_SLUG["diwali"].dates.get(year)',
     _PIN),
    ("#2048 sunrise chaturthi: the phrase is bound to the Purnima resolver, so it prints the Purnima day",
     _GATE, "\"Chaturthi at New Delhi sunrise (this site's rule)\", _sunrise_chaturthi_resolver)",
     "\"Chaturthi at New Delhi sunrise (this site's rule)\", _sunrise_purnima_resolver)",
     _PIN),
]
