"""The three edges QA named on #2354 (2026-12-29). tests/test_growth_gaps.py."""

MUTATIONS = [
    ("growth edges: a stage with no window writes ? to ?", "scripts/growth_path.py",
     "            or not (isinstance(window, (list, tuple)) and len(window) == 2 and all(isinstance(d, str) for d in window))):\n"
     "        return {\"ga4_line\": None, \"metric_line\": None}\n    window = \" to \".join(window)\n",
     "):\n        return {\"ga4_line\": None, \"metric_line\": None}\n    window = \" to \".join(window or [\"?\", \"?\"])\n",
     "test_a_stage_missing_any_figure_or_its_window_has_no_line_to_copy"),
    ("growth edges: a null count still writes a line", "scripts/growth_path.py",
     'any(r.get(k) is None for k in ("value", "count", "of", "target"))', 'r.get("value") is None',
     "test_a_stage_missing_any_figure_or_its_window_has_no_line_to_copy"),
    ("growth edges: tomorrow's date is accepted", "scripts/growth_path.py",
     "later = answers(report, now.date() + timedelta(days=1))", "later = said",
     "test_a_date_tomorrow_is_refused_because_the_stamp_may_fall_on_the_next_utc_day"),
    ("growth edges: an issue read one by one loses its creation date", "scripts/growth_split.py",
     '"state": i.get("state"), "created_at": i.get("created_at"),', '"state": i.get("state"),',
     "test_an_issue_read_one_by_one_keeps_its_creation_date_so_supply_counts_it"),
]
