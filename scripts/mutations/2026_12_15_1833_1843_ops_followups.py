"""#1833 / #1843: the QA follow-ups to the Monitoring tab's failure intelligence. Each row
re-breaks one fix and names the test that must go red (tests/test_ops_failures.py,
tests/test_ops_series_row_tolerance.py). One area file, a literal list
(test_mutation_tables.py requires it)."""

_F = "src/astro_ai/ops_failures.py"
_T = "src/astro_ai/ops_trends.py"

MUTATIONS = [
    ("#1843 failures: a revert member stops linking to its commit",
     _F, '    url = f"{_REPO_URL}commit/{sha}" if sha else None\n',
     "    url = None\n",
     "test_a_revert_member_links_to_its_commit"),
    ("#1843 failures: workflow members go back to the bare Workflows tab, not the 30-day view",
     _F, "    href = _href(WINDOW_DAYS)",
     '    href = "?tab=workflows"',
     "test_workflow_members_link_to_the_30_day_workflows_view"),
    ("#1843 failures: the regression caption stops saying verify-production is also a workflow failure",
     _F, 'f"separately and added; {_VP_OVERLAP}",',
     '"separately and added",',
     "test_overlapping_categories_say_so_in_their_captions"),
    ("#1843 failures: the workflow member list is no longer capped",
     _F, "    members = members[:MAX_MEMBERS]\n",
     "    members = members\n",
     "test_workflow_members_are_capped_and_the_total_still_counts_all"),
    ("#1843 failures: the QA theme clusters are no longer capped",
     _F, "themed[:MAX_CLUSTERS]]",
     "themed]",
     "test_qa_theme_clusters_are_capped"),
    ("#1843 failures: every gate row is built, not only the ten shown",
     _F, "    for test, prs in valid[:MAX_GATE_ROWS]:\n",
     "    for test, prs in valid:\n",
     "test_gate_rows_are_built_only_up_to_the_cap_but_counted_in_full"),
    ("#1843 failures: reverts and failed runs are no longer newest first",
     _F, '        newest = sorted(rows, key=lambda r: str(r.get("at") or ""), reverse=True)[:MAX_MEMBERS]\n',
     '        newest = sorted(rows, key=lambda r: str(r.get("at") or ""))[:MAX_MEMBERS]\n',
     "test_reverts_are_newest_first_and_capped_before_they_are_built"),
    ("#1843 failures: an unavailable app row ignores the picked day and says the default window",
     _F, '    if isinstance(app, dict) and app.get("day"):\n',
     "    if False:\n",
     "test_an_unavailable_app_row_names_the_selected_window"),
    ("#1833 trends: _organic trusts any whole-valued gsc_dropped again, floats and huge counts included",
     _T, "        if _is_int(d) and 0 <= d <= _MAX_DROPPED:\n            skipped += d\n",
     "        skipped += _int(d) or 0\n",
     "test_a_junk_gsc_dropped_leaves_the_footer_count_unchanged"),
]
