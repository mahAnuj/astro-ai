"""The traffic-drop alarm and the provisional file only it may read (2026-12-28).

docs/decisions/2026-12-28-traffic-drop-alarm.md. tests/test_traffic_drop.py."""

_D = "scripts/detect_ops_regressions.py"
_G = "scripts/fetch_ga4.py"
_ORDINARY = "test_an_ordinary_low_day_is_not"
_BROKEN = "test_an_old_or_broken_file_is_unread_and_not_a_drop"

MUTATIONS = [
    ("traffic drop: yesterday, still filling, is judged", _D,
     "DROP_DAYS_AGO = 2\n", "DROP_DAYS_AGO = 1\n", "test_yesterday_and_today_are_never_judged"),
    ("traffic drop: an ordinary low day is an alarm", _D, "DROP_BELOW = 0.5\n", "DROP_BELOW = 0.7\n", _ORDINARY),
    ("traffic drop: a handful of visits is an alarm", _D,
     "            if usual >= DROP_MIN_USUAL and day", "            if day", "test_a_site_with_few_visits_raises_nothing"),
    ("traffic drop: a missing day counts as no visits", _D,
     "        elif day is None or not all(isinstance(x, int) for x in [*base, day[\"sessions\"]]):\n",
     "        elif day is None:\n", _BROKEN),
    ("traffic drop: an old file is judged", _D,
     '            unreadable.append("ga4-provisional.json (stale or no generated_at)")\n        elif day',
     '            unreadable.append("ga4-provisional.json (stale or no generated_at)")\n            add("traffic-drop", "amber", "x", "x", "x")\n        elif day',
     _BROKEN),
    ("traffic drop: a day's first reading is overwritten", _G,
     '"first_seen": seen.get(d, n)})', '"first_seen": n})',
     "test_a_days_first_reading_is_kept_so_its_later_growth_can_be_measured"),
    ("traffic drop: a failed export fails the whole measurement", ".github/workflows/agent-measure.yml",
     "scripts/fetch_ga4.py --provisional > /tmp/ga4-provisional.json \\\n",
     "scripts/fetch_ga4.py --provisional > /tmp/ga4-provisional.json; \\\n",
     "test_it_is_collected_without_risking_the_run_and_kept_from_the_analyst"),
]
