"""#2436: the date-only Moon sign finder. tests/test_moon_sign_2436.py."""

_M = "src/astro_ai/moon_sign.py"
_R = "src/astro_ai/routes/moon_sign.py"

MUTATIONS = [
    ("#2436: the sign index divides by 45 degrees",
     _M, "return int(lon // 30) % 12", "return int(lon // 45) % 12",
     "test_post_a_one_sign_date_names_the_sign_once"),
    ("#2436: the day starts at UTC midnight, not IST",
     _M, "start = datetime.combine(d, time(0, 0), tzinfo=IST)",
     "start = datetime.combine(d, time(0, 0), tzinfo=ZoneInfo('UTC'))",
     "test_change_time_is_within_two_minutes_of_a_minute_scan"),
    ("#2436: the change time is the end of the day, not the bisected instant",
     _M, "        change = hi\n", "        change = end\n",
     "test_change_time_is_within_two_minutes_of_a_minute_scan"),
    ("#2436: Sade Sati houses shift to 1, 2, 3",
     _M, "return house in (12, 1, 2)", "return house in (1, 2, 3)",
     "test_sade_sati_follows_saturn_in_pisces"),
    ("#2436: the near-change flag never fires",
     _M, "abs((when - change).total_seconds()) <= NEAR_CHANGE_MINUTES * 60",
     "abs((when - change).total_seconds()) < 0",
     "test_a_given_time_picks_the_sign_at_that_instant"),
    ("#2436: the error branch echoes the typed date",
     _R, "_ctx(request, error=_ERROR), status_code=400)",
     "_ctx(request, error=_ERROR + ' ' + birth_date), status_code=400)",
     "test_bad_input_is_a_400_and_is_not_echoed"),
    ("#2436: the sitemap drops /moon-sign",
     "src/astro_ai/routes/seo.py", '        ("/moon-sign",       "monthly", "0.7", None),\n', "",
     "test_sitemap_lists_the_page"),
]
