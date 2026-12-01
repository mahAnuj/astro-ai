"""#1641 -- `fetch_ga4.py --trend` carries returning user-days for both windows from two
extra requests. tests/test_ga4_trend_export.py."""

_GA = "scripts/fetch_ga4.py"

MUTATIONS = [
    ("#1641: a failed window reads 0 user-days instead of null (\"nobody came back\")",
     _GA, "ret_days = sum(by_date.values()) if ok else None",
     "ret_days = sum(by_date.values()) if ok else 0",
     "test_a_failing_previous_returning_request_nulls_only_the_previous_window"),
    ("#1641: the (not set) exclusion is dropped (every newVsReturning value counts as returning)",
     _GA, '            if r["dimensionValues"][1]["value"] == "returning":\n                raw =',
     '            if True:\n                raw =',
     "test_returning_is_reported_for_both_windows_in_user_days"),
    ("#1641: share_pct loses its zero-denominator guard (0 / 0 raises instead of null)",
     _GA, "if ok and all_days else None}", "if ok else None}",
     "test_empty_returning_rows_are_zero_user_days_with_a_null_share"),
    ("#1641: share_delta_pp loses its null guard (a failed window raises instead of null)",
     _GA, "round(cs - ps, 1) if cs is not None and ps is not None else None",
     "round(cs - ps, 1) if True else None",
     "test_a_failing_previous_returning_request_nulls_only_the_previous_window"),
    ("#1641: the previous window's returning request reuses the current dates",
     _GA, "pre_ret = _ret_block(*_returning_rows(url, bearer, prev_start, prev_end))",
     "pre_ret = _ret_block(*_returning_rows(url, bearer, start, end))",
     "test_returning_bodies_are_date_by_newvsreturning_one_per_window"),
]
