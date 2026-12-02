"""#1133 slice 2d, step 1: the Recent activity data for /admin/ops Overview
(src/astro_ai/ops_activity.py, the `activity` route param, the shared Overview byte ceiling).
One area file, a literal list. Every row names the test (tests/test_ops_activity.py unless
stated) that must go red.

Not here, and why:
 * "the chip click lands on the panel with the filter applied": browser behaviour; the chip
   href is pinned as a string, which is weaker than clicking it.
 * the template rows: the frontend step's own file
   (2026_11_28_1133_ops_recent_activity_page.py)."""

M = "src/astro_ai/ops_activity.py"

MUTATIONS = [
    ("#1133 activity: a per-source view is no longer capped at eight rows",
     M,
     "top = heapq.nlargest(ROWS, cands, key=lambda c: c[0])",
     "top = heapq.nlargest(999, cands, key=lambda c: c[0])",
     "test_each_builder_hands_back_at_most_eight_rows_so_a_big_source_builds_only_eight"),
    ("#1133 activity: All is no longer capped at eight rows",
     M,
     "heapq.nlargest(ROWS, pairs, key=lambda p: p[0])",
     "heapq.nlargest(999, pairs, key=lambda p: p[0])",
     "test_all_is_the_eight_newest_across_kinds_and_the_other_views_still_fill"),
    ("#1133 activity: All shows the OLDEST eight, not the newest",
     M,
     "heapq.nlargest(ROWS, pairs, key=lambda p: p[0])",
     "heapq.nsmallest(ROWS, pairs, key=lambda p: p[0])",
     "test_all_is_the_eight_newest_across_kinds_and_the_other_views_still_fill"),
    ("#1133 activity: a per-source view shows its OLDEST eight",
     M,
     "top = heapq.nlargest(ROWS, cands, key=lambda c: c[0])",
     "top = heapq.nsmallest(ROWS, cands, key=lambda c: c[0])",
     "test_each_view_is_exactly_eight_rows_from_thirty_inputs_newest_first"),
    ("#1133 activity: the Agents chip also feeds workflow and issue rows",
     M,
     'feeding = list(_BUILDERS) if active == "all" else [active]',
     "feeding = list(_BUILDERS)",
     "test_the_agents_view_holds_only_agent_rows_and_the_workflows_view_only_workflow_rows"),
    ("#1133 activity: a PR merged live is listed twice (live row and its shipped cycle)",
     M,
     'if r.get("outcome") == "shipped" and _pos_int(r.get("pr")) in merged_prs:',
     'if False and _pos_int(r.get("pr")) in merged_prs:',
     "test_a_shipped_cycle_for_a_pr_already_merged_live_is_dropped_but_another_pr_is_kept"),
    ("#1133 activity: every live failure replaces the workflow's row, even an older one",
     M,
     "if key in pool and not dt > pool[key][0]:",
     "if key in pool and False:",
     "test_a_newer_live_failure_replaces_that_workflows_row_and_an_older_one_does_not"),
    ("#1133 activity: an equally old live failure replaces the row (> becomes >=)",
     M,
     "if key in pool and not dt > pool[key][0]:",
     "if key in pool and not dt >= pool[key][0]:",
     "test_an_equally_old_live_failure_does_not_replace_the_row"),
    ("#1133 activity: today's snapshot merges are read as live (agents, the guard dropped)",
     M,
     '''    ok = isinstance(loop, dict) and loop.get("ok") is True and isinstance(rows, list)
    live = isinstance(loop, dict) and loop.get("today_live") is True
    cands, skipped = [], 0
    merged_prs''',
     '''    ok = isinstance(loop, dict) and loop.get("ok") is True and isinstance(rows, list)
    live = isinstance(loop, dict)
    cands, skipped = [], 0
    merged_prs''',
     "test_when_today_is_not_live_the_snapshot_copies_of_today_are_ignored"),
    ("#1133 activity: today's snapshot failures are read as live (workflows, the guard dropped)",
     M,
     '''    rows, _dup, why = _loop_rows(ops)
    loop = ops.get("loop") if isinstance(ops, dict) else None
    live = isinstance(loop, dict) and loop.get("today_live") is True''',
     '''    rows, _dup, why = _loop_rows(ops)
    loop = ops.get("loop") if isinstance(ops, dict) else None
    live = isinstance(loop, dict)''',
     "test_when_today_is_not_live_the_snapshot_copies_of_today_are_ignored"),
    ("#1133 activity: True is accepted as an id, so a bool makes a /pull/True link",
     M,
     "return v if isinstance(v, int) and not isinstance(v, bool) and v > 0 else None",
     "return v if isinstance(v, int) and v > 0 else None",
     "test_these_are_not_ids_so_they_never_make_a_link"),
    ("#1133 activity: an issue's href is taken from the row's own url",
     M,
     'title, sub, st, _issue_url(n) if n else "")',
     'title, sub, st, r.get("url") or (_issue_url(n) if n else ""))',
     "test_no_row_string_reaches_an_href"),
    ("#1133 activity: a workflow filename is linked without the filename check",
     M,
     "_wf_url(wf) if _WF_FILE.fullmatch(wf) else \"\")",
     "_wf_url(wf))",
     "test_no_row_string_reaches_an_href"),
    ("#1133 activity: an unreadable loop.json is reported as an empty source, not unavailable",
     M,
     'return _newest(cands, now), ("" if ok else "loop.json not read"), skipped',
     "return _newest(cands, now), \"\", skipped",
     "test_a_half_empty_all_names_the_unreadable_source_and_never_reads_as_a_quiet_system"),
    ("#1133 activity: an unreadable issues.json is reported as an empty source",
     M,
     'return _newest(cands, now), ("" if ok else "issues.json not read"), skipped',
     "return _newest(cands, now), \"\", skipped",
     "test_a_readable_source_with_no_rows_says_empty_and_an_unreadable_one_says_unavailable"),
    ("#1133 activity: pick_filter returns the raw value, so ?activity= is echoed into the chips",
     M,
     'return key if key in _KEYS else "all"',
     "return key",
     "test_pick_filter_is_a_membership_test_and_never_raises"),
    ("#1133 activity: the chips lose the rail's window/day query",
     M,
     'base = _link(links, "overview") or "?tab=overview"',
     'base = "?tab=overview"',
     "test_chip_hrefs_keep_the_rails_window_and_day_and_exactly_one_is_current"),
    ("#1133 activity: every chip is marked current",
     M,
     '"current": k == active} for k, label in FILTERS]',
     '"current": True} for k, label in FILTERS]',
     "test_chip_hrefs_keep_the_rails_window_and_day_and_exactly_one_is_current"),
    ("#1133 activity: a long title is no longer cut, so the section stops being bounded",
     M,
     'return s if len(s) <= n else s[:n - 1].rstrip() + "…"',
     "return s",
     "test_titles_and_subtitles_are_cut_and_stripped_of_newlines_and_control_characters"),
    ("#1133 activity: control characters are no longer stripped from a title",
     M,
     'else "" if unicodedata.category(c)[0] == "C" else c for c in s)',
     "else c for c in s)",
     "test_titles_and_subtitles_are_cut_and_stripped_of_newlines_and_control_characters"),
    ("#1133 activity: one source raising takes the whole panel (the per-source catch removed)",
     M,
     "            except Exception as exc:  # noqa: BLE001 - one source failing must not take the others",
     "            except ZeroDivisionError as exc:  # noqa: BLE001 - one source failing must not take the others",
     "test_each_source_failing_alone_leaves_the_others_and_sets_error"),
    ("#1133 activity: a row with an unreadable time is dropped without being counted",
     M,
     '''        if dt is None:
            skipped += 1
            continue
        if _future(dt, now):
            future += 1
            continue
        cands.append((dt, r["created"], _issue_row, r))''',
     '''        if dt is None:
            continue
        if _future(dt, now):
            future += 1
            continue
        cands.append((dt, r["created"], _issue_row, r))''',
     "test_a_row_with_no_readable_time_is_left_out_and_counted_not_sorted_to_the_epoch"),
    ("#1133 activity: a PR-open cycle is painted ok, a finished green",
     M,
     '"pr open": ("watch", "PR open"),',
     '"pr open": ("ok", "PR open"),',
     "test_each_cycle_outcome_has_its_state_and_word"),
    ("#1133 activity: a cycle with no PR links its run no more (run link dropped)",
     M,
     "    if _pos_int(run):\n        return _actions_run_url(run)\n",
     "",
     "test_a_cycle_links_its_pr_before_its_run_and_neither_gives_no_link"),
    ("#1133 activity: the Workflows chip's View all goes to Runs, which lists no workflow rows",
     M,
     '"workflows": "workflows", "issues": "backlog"}',
     '"workflows": "runs", "issues": "backlog"}',
     "test_view_all_targets_the_tab_that_lists_that_kind_of_row"),
    ("#1133 activity: a blocked issue reads still open",
     M,
     'return _row("issue", "watch" if blocked else "info", "blocked" if blocked else "still open",',
     'return _row("issue", "info", "still open",',
     "test_an_issue_is_watch_when_blocked_and_still_open_otherwise_and_links_by_number"),
    ("#1133 activity: the route stops passing the activity value to the panel",
     "src/astro_ai/routes/admin.py",
     "recent = ops_activity.build(ops, tab_links, ops_activity.pick_filter(activity))",
     'recent = ops_activity.build(ops, tab_links, "all")',
     "test_the_route_takes_activity_and_every_value_is_a_200_never_a_422"),
    ("#1562 byte ceiling: the shared Overview ceiling is lowered under the real page, so the tests that import it must go red",
     "src/astro_ai/ops_tabs.py",
     "OVERVIEW_MAX_BYTES = 418_318",
     "OVERVIEW_MAX_BYTES = 100_000",
     "test_the_real_committed_data_stays_inside_the_same_caps"),
]
