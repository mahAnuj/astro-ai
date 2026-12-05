"""#1133 slice 4b, step 1: the Workflows tab's donut, table and Deployments
(src/astro_ai/ops_workflows.py). One area file, a literal list. Every row names the test
(tests/test_ops_workflows.py) that must go red. The template rows are in
2026_12_05_1133_ops_workflows_page.py, the route rows in the route test's own file.

Not mutated, and why: the colours and the ring geometry's look were seen in a browser by the
template step; `test_ring_geometry_adds_to_the_circumference` pins the numbers, not the look."""

_W = "src/astro_ai/ops_workflows.py"

MUTATIONS = [
    ("#1133 4b: BUCKETS loses 'other', so the ring cannot sum to its total",
     _W,
     'BUCKETS = ("success", "failure", "cancelled", "skipped", "other")\n',
     'BUCKETS = ("success", "failure", "cancelled", "skipped")\n',
     "test_segments_sum_to_total_with_a_null_workflow"),
    ("#1133 4b: a null count is read as zeros, so a workflow that was not read prints 0",
     _W,
     '    if counts is None or entry.get("why") is not None:\n'
     '        why = entry.get("why")\n',
     '    if counts is None or entry.get("why") is not None:\n'
     '        return "read", {k: 0 for k in _COUNT_KEYS}\n'
     '        why = entry.get("why")\n',
     "test_a_null_count_is_not_zero_it_is_named_and_left_out"),
    ("#1133 4b: reran becomes a sixth segment (a re-run counted twice)",
     _W,
     'BUCKETS = ("success", "failure", "cancelled", "skipped", "other")\n',
     'BUCKETS = ("success", "failure", "cancelled", "skipped", "other", "reran")\n',
     "test_reran_is_not_a_segment_and_does_not_change_the_total"),
    ("#1133 4b: probe workflows stop being hidden (27 rows, not 19)",
     _W,
     '    return isinstance(name, str) and not name.startswith(HIDDEN_WORKFLOW_PREFIXES)\n',
     '    return isinstance(name, str)\n',
     "test_hidden_probes_are_dropped_from_the_runs_file_side_too"),
    ("#1133 4b: a null LOOP_PAUSED value reads 'active' (absence is not a green)",
     _W,
     '    if pausable is not True or v is None:\n',
     '    if pausable is not True:\n',
     "test_pause_value_null_is_unavailable_and_non_pausable_is_active"),
    ("#1133 4b: the pause value is read by truthiness, so the string 'false' is a pause",
     _W,
     '    return v if isinstance(v, bool) else None\n',
     '    return bool(v) if v is not None else None\n',
     "test_a_non_bool_pause_value_is_unavailable_not_a_pause"),
    ("#1133 4b: a SHA that maps to two PRs is linked to one of them anyway",
     _W,
     '    pr = next(iter(found)) if len(found) == 1 else None\n',
     '    pr = next(iter(found)) if len(found) >= 1 else None\n',
     "test_a_sha_that_maps_to_two_prs_gets_no_link"),
    ("#1133 4b: a deployment head_sha is no longer checked for 40 hex characters",
     _W,
     '                or not _SHA.fullmatch(sha) or st is None):\n',
     '                or st is None):\n',
     "test_hostile_deployment_values_never_reach_a_row_or_an_href"),
    ("#1133 4b: a picked past day no longer falls back to the rolling 7 days",
     _W,
     '    if picked:\n',
     '    if False:\n',
     "test_a_picked_day_falls_back_to_seven_with_a_note"),
]
