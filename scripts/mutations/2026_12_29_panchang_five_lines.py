"""Redesign, step 4: the five lines of /panchang and their end times (tests/test_panchang_five_lines.py)."""

_D = "src/astro_ai/day_lines.py"
_T = "src/astro_ai/templates/panchang.html"
_R = "src/astro_ai/routes/panchang.py"
_J = "src/astro_ai/static/js/panchang.js"

MUTATIONS = [
    ("panchang lines: a change is found to the hour, not to the second", _D,
     "while b - a > timedelta(seconds=1):", "while b - a > timedelta(hours=1):",
     "test_every_end_time_is_the_published_almanacs_to_within_two_minutes"),
    ("panchang lines: the last part has no end past the next sunrise", _D,
     "after if b == finish else b,", "b,",
     "test_the_page_prints_the_end_times_and_the_date_of_one_after_midnight"),
    ("panchang lines: the day runs on clock time when the clocks change", _D,
     'begin, finish = sunrise.astimezone(ZoneInfo("UTC")), finish.astimezone(ZoneInfo("UTC"))', "begin = sunrise.replace(fold=0)",
     "test_a_day_when_the_clocks_change_keeps_real_time"),
    ("panchang lines: a growing Moon is lit on the left", _D,
     "growing = angle % 360 < 180", "growing = angle % 360 >= 180",
     "test_the_moon_is_dark_when_new_whole_when_full_and_lit_on_the_right_while_it_grows"),
    ("panchang lines: the slider's Moon differs from the page's", _J,
     "waxing === (c > 0) ? 0 : 1", "waxing === (c > 0) ? 1 : 0",
     "test_the_slider_draws_the_same_moon_as_the_page"),
    ("panchang lines: a time after midnight carries no date", _T,
     "{% if moment.date().isoformat() != today_date %}", "{% if false %}",
     "test_the_page_prints_the_end_times_and_the_date_of_one_after_midnight"),
    ("panchang lines: the good hours are grey again", _T,
     "{% if aus in ['good', 'best'] %}", "{% if aus == 'auspicious' %}",
     "test_good_hours_are_green_and_hours_to_avoid_are_not"),
    ("panchang lines: Bhadra is shown on a day without it", _T,
     " if part.name == 'Vishti' %}\n", " %}\n",
     "test_a_day_without_vishti_has_no_bhadra_box"),
    ("panchang lines: a dated page has a mark for now", _R,
     "now_percent = lines.percent(now) if is_today else None", "now_percent = 50",
     "test_only_todays_page_has_a_mark_for_now"),
    ("panchang lines: the month forgets the festivals", _R,
     '"festival": bool(festivals.festivals_for_date(d)),', '"festival": False,',
     "test_the_month_marks_the_festival_days_and_the_full_moon"),
    ("panchang Moon: a waxing Moon keeps the picture's own light, so its lit edge is dark", _T,
     "{% if moon_angle < 180 %} transform=", "{% if moon_angle < 0 %} transform=",
     "test_the_moons_picture_is_lit_on_the_side_that_is_lit"),
]
