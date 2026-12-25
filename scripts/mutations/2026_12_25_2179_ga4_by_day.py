"""#2179 -- `fetch_ga4.py --page-locations` `by_day`: the watched-parameter events split by date,
so a privacy fix can be scored from its own deploy date.

Each row re-breaks one guard and names the test (tests/test_ga4_page_locations_export.py)
that must go red. None touches GA4."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#2179: by_day is no longer zero-filled, so a day GA4 left out is missing, not 0",
     _GA,
     '        days[d.isoformat()] = {"date": d.isoformat(), **{p: 0 for p in PII_PARAMS}}\n'
     '        d += timedelta(days=1)\n',
     '        d += timedelta(days=1)\n',
     "test_by_day_has_every_date_in_the_window_in_order_with_all_four_params"),
    ("#2179: the GA4 YYYYMMDD date is left unconverted, so no row matches an ISO day",
     _GA,
     '        iso = f"{raw[0:4]}-{raw[4:6]}-{raw[6:8]}" if len(raw) == 8 else None\n',
     '        iso = raw\n',
     "test_ga4_dates_are_converted_to_iso"),
    ("#2179: by_day adds one per row instead of the row's events",
     _GA,
     "                days[iso][p] += events\n",
     "                days[iso][p] += 1\n",
     "test_by_day_counts_events_not_rows_and_every_watched_name_in_a_shape"),
    ("#2179: a watched param is matched as a substring of the shape, so `qq` counts for q",
     _GA,
     "            if p in names:\n                days[iso][p] += events\n",
     "            if any(p in n for n in names):\n                days[iso][p] += events\n",
     "test_by_day_counts_events_not_rows_and_every_watched_name_in_a_shape"),
    ("#2179: by_day_complete is always True, so a truncated per-day request reads as complete",
     _GA,
     "    by_day_complete = not daily_truncated and not daily_loss and all_placed\n",
     "    by_day_complete = True\n",
     "test_an_incomplete_daily_request_is_a_lower_bound_never_a_clean_zero"),
]
