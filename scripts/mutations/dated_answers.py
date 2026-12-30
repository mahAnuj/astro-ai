"""The dated sentence that opens the home page, the rashifal pages and the 2027 transits article. tests/test_dated_answers.py."""

_D = "src/astro_ai/dated_answers.py"
_T = "src/astro_ai/templates/"
_R = "src/astro_ai/routes/rashifal.py"

MUTATIONS = [
    ("dated answers: the nakshatra is read at sunrise and not now, so by evening it is the one that ended",
     _D, '_until("nakshatra", now, zone)', '_until("nakshatra", panchang.sunrise, zone)',
     "test_the_tithi_and_the_nakshatra_hold_to_the_minute_named_and_not_after"),
    ("dated answers: the end of the tithi is said on the server's clock",
     _D, "return Until(name, paksha, end.astimezone(zone), after, after_paksha)", "return Until(name, paksha, end, after, after_paksha)",
     "test_the_tithi_and_the_nakshatra_hold_to_the_minute_named_and_not_after"),
    ("dated answers: a polar day gets times it does not have",
     _D, "if not panchang or not panchang.daylight_ordinary:", "if not panchang:",
     "test_a_day_with_no_ordinary_daylight_gets_no_sentence"),
    ("dated answers: Ketu is put in Rahu's sign",
     _D, '("Ketu", c.swe.TRUE_NODE, 180)', '("Ketu", c.swe.TRUE_NODE, 0)',
     "test_the_slow_planets_stand_where_the_scan_put_them"),
    ("dated answers: the date of the next change is the UTC one",
     _D, "moment.astimezone(INDIA).date()", "moment.date()",
     "test_the_slow_planets_stand_where_the_scan_put_them"),
    ("dated answers: every planet reads as going forward",
     _D, 'speed < 0 and name in ("Jupiter", "Saturn")', 'speed < 0 and name in ("Mars",)',
     "test_the_slow_planets_stand_where_the_scan_put_them"),
    ("dated answers: the home page's band loses its date",
     _T + "_panchang_strip.html", "{% if home_day %}<span class=\"hidden lg:inline\">", "{% if false %}<span class=\"hidden lg:inline\">",
     "test_the_home_page_dates_its_panchang_and_says_until_when"),
    ("dated answers: a sign's sentence counts the house one sign off",
     _R, "RASHI_CANONICAL_SLUGS[(idx + bala[0] - 1) % 12]", "RASHI_CANONICAL_SLUGS[(idx + bala[0]) % 12]",
     "test_a_signs_page_opens_with_its_day_and_the_panel_agrees"),
    ("dated answers: the hub names the weak signs as the strong ones",
     _R, 'if verdict == "strong"]', 'if verdict == "weak"]',
     "test_the_hub_names_the_six_signs_the_moon_is_strong_for"),
    ("dated answers: the transits article no longer opens with today",
     _T + "learn/gochar-2027-planetary-transits.html", "{% block hero_extra %}{% set sky", "{% block hero_unused %}{% set sky",
     "test_the_transits_article_opens_with_where_the_planets_are_today"),
    ("dated answers: a failed ephemeris call takes the transits article down",
     "src/astro_ai/routes/deps.py", 'templates.env.globals["slow_planets"] = _slow_planets', 'templates.env.globals["slow_planets"] = lambda: dated_answers.slow_planets()',
     "test_the_transits_article_stands_when_the_sky_cannot_be_worked_out"),
]
