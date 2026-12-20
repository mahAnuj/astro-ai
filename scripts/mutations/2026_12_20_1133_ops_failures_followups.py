"""#2012 (follow-ups to #1133 slice 6b): the Monitoring tab's gate summary, per-row PR cap, caption
and not-charted reason (`ops_failures.py`). tests/test_ops_failures.py."""

_F = "src/astro_ai/ops_failures.py"

MUTATIONS = [
    ("#2012 failures: the gate summary says '1 open PRs' for a single open PR",
     _F, '    summary = (f"{n_red} red of {n_open} open PR" + ("" if n_open == 1 else "s")',
     '    summary = (f"{n_red} red of {n_open} open PR" + "s"',
     "test_the_gate_summary_is_one_sentence_with_the_right_plural_or_empty"),
    ("#2012 failures: an unreadable open-PR count reads as 0 open PRs in the summary",
     _F, '               if n_open is not None else "")',
     '               if n_open is not None else f"{n_red} red of 0 open PRs")',
     "test_the_gate_summary_is_one_sentence_with_the_right_plural_or_empty"),
    ("#2012 failures: a gate row's PR links are no longer capped",
     _F, '"prs": [{"n": p, "url": _pr_url(p)} for p in nums[:MAX_GATE_PRS]]})',
     '"prs": [{"n": p, "url": _pr_url(p)} for p in nums]})',
     "test_a_gate_rows_pr_links_are_capped_and_the_rest_counted"),
    ("#2012 failures: a capped gate row does not count the PRs it left out",
     _F, '"more": max(0, len(nums) - MAX_GATE_PRS),',
     '"more": 0,',
     "test_a_gate_rows_pr_links_are_capped_and_the_rest_counted"),
    ("#2012 failures: the gate caption calls the open-PR snapshot a 30-day window again",
     _F, '"as_of": "", "caption": "open PRs now, a snapshot and not a window", "summary": ""}',
     '"as_of": "", "caption": "open PRs now, a snapshot and not a 30-day window", "summary": ""}',
     "test_the_gate_caption_says_a_snapshot_and_names_no_window_length"),
    ("#2012 failures: the not-charted reason regains the run-on instruction tail",
     _F, 'f"counted over {what} in App health; not charted at this window.",',
     'f"counted over {what} in App health; open window=30 to chart it",',
     "test_app_errors_are_not_charted_at_a_short_window"),
]
