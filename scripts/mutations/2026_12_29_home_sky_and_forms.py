"""Redesign, step 2: the sky, the coins and the forms that stay on the first screen (tests/test_home_sky_and_forms.py)."""

_SKY = "src/astro_ai/home_sky.py"
_HOME = "src/astro_ai/routes/home.py"
_INDEX = "src/astro_ai/templates/index.html"
_BAND = "src/astro_ai/templates/_panchang_strip.html"
_COINS = "src/astro_ai/templates/_rashi_coins.html"
_JS = "src/astro_ai/static/js/sky.js"

MUTATIONS = [
    ("sky: Rahu is drawn where another planet is", _SKY,
     "swe.SATURN, swe.TRUE_NODE)", "swe.SATURN, swe.MARS)",
     "test_the_sky_and_the_kundli_put_every_planet_in_the_same_sign"),
    ("sky: longitudes are rounded to the nearest tenth again", _SKY,
     "math.floor(float(_sid_calc_ut(jd, body)[0][0]) * 10) / 10", "round(float(_sid_calc_ut(jd, body)[0][0]), 1)",
     "test_a_planet_at_the_end_of_a_sign_is_not_pushed_into_the_next"),
    ("sky: the band keeps its own, older Moon", _HOME,
     "        _panchang_moon = home_sky.moon(sky_now)\n", "        _panchang_moon = {'rashi': home_sky.RASHIS[(int(sky_now[1] // 30) + 11) % 12], 'nakshatra': 'Ashwini'}\n",
     "test_the_band_at_the_top_names_the_same_moon_as_the_sky"),
    ("sky: an error in it takes the page down", _HOME,
     '    except Exception as err:\n        log.warning("home: tonight\'s sky skipped: %s", err)', '    except KeyError as err:\n        log.warning("home: tonight\'s sky skipped: %s", err)',
     "test_a_broken_sky_costs_the_picture_and_not_the_page"),
    ("sky: worked out again for every visitor", _SKY,
     "        _cache[today] = table\n", "",
     "test_the_evenings_are_worked_out_once_a_day"),
    ("sky: names may cover each other", _JS,
     "t+=3*ov(x,y,tw+6,fs*1.05,l[1][0],l[1][1],l[4],fs*1.05)", "t+=0",
     "test_no_name_covers_another_name_or_another_planet_on_any_evening"),
    ("sky: it turns for a visitor who asked for less motion", _JS,
     "if(still()){paint()}else{", "if(false){paint()}else{",
     "test_the_sky_respects_a_visitor_who_asked_for_less_motion"),
    ("coins: a Hindi reader is sent to the English page", _COINS,
     "'/hi' if lang == 'hi' else ''", "''",
     "test_every_coin_opens_its_own_sign_in_the_readers_language"),
    ("form first: the keyboard opens by itself again", _INDEX,
     'placeholder="{% if lang == \'hi\' %}जैसे प्रिया{% else %}e.g. Priya{% endif %}" autocomplete="name"',
     'placeholder="{% if lang == \'hi\' %}जैसे प्रिया{% else %}e.g. Priya{% endif %}" autofocus autocomplete="name"',
     "test_no_field_takes_the_focus_by_itself"),
    ("form first: the whole panchang band is back above the form on a phone", _INDEX,
     "{% with strip_brief = true %}", "{% with strip_brief = false %}",
     "test_above_the_form_a_phone_shows_one_short_band_and_nothing_else"),
    ("form first: what the short band leaves out is nowhere on the page", _INDEX,
     '{% include "_home_today.html" %}\n', "",
     "test_what_the_short_band_leaves_out_is_further_down"),
    ("form first: the browser check no longer minds a button below the first screen", "scripts/verify_form_fold.py",
     'if m["bottom"] > m["fold"]:', 'if m["bottom"] > m["fold"] + 400:',
     "test_the_browser_check_can_fail"),
]
