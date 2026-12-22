"""#2048: the date gate's "sunrise reckoning places the Purnima" source = the first New Delhi sunrise-tithi
Purnima in registry-1 .. registry+1 of the sharad-purnima row (this site's own rule, NOT Drik's).

Seven rows on the gate edit itself. The tithi index (14 Purnima, 13 Shukla Chaturdashi) and the sampler (sunrise,
not madhyahna) decide which day it lands on; the window, the registry slug and the DATA_YEARS guard decide where it looks
and for which years; the phrase key and the resolver it is bound to decide which page sentence it answers for. Written
with the source so the new check is proven able to fail, not assumed."""

_GATE = "scripts/verify_learn_article_dates.py"
_PIN = "test_the_date_gate_resolves_the_sunrise_tithi_purnima_day"

MUTATIONS = [
    ("#2048 sunrise purnima: the resolver looks for Shukla Chaturdashi (index 13) instead of Purnima (14)",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 14:", "if lunar_dates._tithi_index_at_sunrise(day) == 13:",
     _PIN),
    ("#2048 sunrise purnima: the resolver reckons the tithi at madhyahna instead of sunrise",
     _GATE, "if lunar_dates._tithi_index_at_sunrise(day) == 14:", "if lunar_dates._tithi_index_at_madhyahna(day) == 14:",
     _PIN),
    ("#2048 sunrise purnima: the search window drops registry+1 (every DATA year sits one day after Drik's day)",
     _GATE, "for offset in range(-1, 2):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 14:",
     "for offset in range(-1, 1):\n        day = reg + timedelta(days=offset)\n        if lunar_dates._tithi_index_at_sunrise(day) == 14:",
     _PIN),
    ("#2048 sunrise purnima: the DATA_YEARS guard inverts, so it answers only for years the registry does not cover",
     _GATE, 'if year not in festival_registry.DATA_YEARS:\n        return None\n    iso = _BY_SLUG["sharad-purnima"]',
     'if year in festival_registry.DATA_YEARS:\n        return None\n    iso = _BY_SLUG["sharad-purnima"]',
     _PIN),
    ("#2048 sunrise purnima: the phrase key is shortened so it also matches ordinary prose about sunrise reckoning",
     _GATE, 'sources["sunrise reckoning places the purnima"] = ComputedSource(', 'sources["sunrise reckoning"] = ComputedSource(',
     "test_control_purnima_dropping_the_phrase_from_the_site_line_fails_gate_3"),
    ("#2048 sunrise purnima: the resolver reads another festival's registry row instead of sharad-purnima",
     _GATE, 'iso = _BY_SLUG["sharad-purnima"].dates.get(year)', 'iso = _BY_SLUG["diwali"].dates.get(year)',
     _PIN),
    ("#2048 sunrise purnima: the phrase is bound to the Amavasya resolver, so it prints the Amavasya day",
     _GATE, "\"Purnima at New Delhi sunrise (this site's rule)\", _sunrise_purnima_resolver)",
     "\"Purnima at New Delhi sunrise (this site's rule)\", _sunrise_amavasya_resolver)",
     _PIN),
]
