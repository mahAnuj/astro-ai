"""#1133 slice 6: the Monitoring tab's failure intelligence (`ops_failures.py`, `routes/admin.py`).
Each row breaks one rule the page states and names the test that must go red.
tests/test_ops_failures.py and tests/test_ops_failures_route.py."""

_F = "src/astro_ai/ops_failures.py"
_A = "src/astro_ai/routes/admin.py"

MUTATIONS = [
    ("#1133 failures: every QA theme cluster reads as recurring, not only themes repeated in the window",
     _F, "    clusters = [cluster(t, t, m, len(m) >= REPEAT_AT)",
     "    clusters = [cluster(t, t, m, bool(m))",
     "test_recurring_is_exactly_repeated_themes"),
    ("#1133 failures: the QA total is the sum of the theme clusters, not the row count",
     _F, '    return _cat(key, label, "ok", reason, total=len(rows), total_text=str(len(rows)),',
     '    return _cat(key, label, "ok", reason, total=sum(len(m) for m in by_theme.values()),\n'
     '                total_text=str(sum(len(m) for m in by_theme.values())),',
     "test_the_qa_total_is_the_row_count_and_each_theme_equals_error_themes"),
    ("#1133 failures: an unreadable source reads as a total of 0",
     _F, '    return _cat(key, label, "unavailable", reason, source=source, **kw)',
     '    return _cat(key, label, "unavailable", reason, source=source, total=0, total_text="0", **kw)',
     "test_a_missing_or_non_list_qa_source_is_unavailable_never_zero"),
    ("#1133 failures: a file-supplied URL on any host is passed through to an href",
     _F, '_URL_OK = re.compile(re.escape(_REPO_URL) + r"[A-Za-z0-9._~/#?=&%:@+\\-]{0,300}")',
     '_URL_OK = re.compile(r"(https://|javascript:)[^ ]{0,300}")',
     "test_hostile_qa_rows_do_not_raise_and_drop_unsafe_urls"),
    ("#1133 failures: a boolean failure count is read as an integer",
     _F, "    return isinstance(v, int) and not isinstance(v, bool) and v >= 0",
     "    return isinstance(v, int) and v >= 0",
     "test_a_workflow_whose_count_is_not_an_int_is_listed_not_read_never_zero"),
    ("#1133 failures: app errors are charted at a 7-day window",
     _F, "    if picked or days != WINDOW_DAYS:", "    if picked:",
     "test_app_errors_are_not_charted_at_a_short_window"),
    ("#1133 failures: fetch failures read as none red",
     _F, "    if fetch_failed:\n        out.update(state=\"logs_not_fetched\",",
     "    if False:\n        out.update(state=\"logs_not_fetched\",",
     "test_gate_fetch_failures_are_never_none_red"),
    ("#1133 failures: the route builds the failure view on the wrong tab",
     _A, '    if tab == "monitoring":\n        lessons_doc = await',
     '    if tab == "workflows":\n        lessons_doc = await',
     "test_failures_is_a_dict_on_monitoring_and_none_on_the_other_six"),
    ("#1133 failures: gate_failures.json is not among the files that locate measurements/",
     "src/astro_ai/ops_data.py", '"lessons.json", "gate_failures.json")', '"lessons.json")',
     "test_the_new_file_is_in_the_files_that_find_the_measurements_dir"),
]
