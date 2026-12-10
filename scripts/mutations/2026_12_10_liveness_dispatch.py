"""#1759 (2026-12-10): the hourly liveness run dispatches one agent-merge sweep when it finds
`ready-unmerged`. Each row re-opens one way that goes wrong: a sweep for any finding, a sweep
dispatched over one already waiting (cancelling it), a failed dispatch that loses the finding, and
a dispatch that is on by default so every test and local run starts a workflow.
tests/test_liveness.py."""

MUTATIONS = [
    ("liveness: a sweep is dispatched for any finding, not only ready-unmerged",
     "scripts/liveness.py",
     '    if dispatch_merge and any(f["kind"] == "ready-unmerged" for f in findings):',
     "    if dispatch_merge and findings:",
     "test_no_sweep_without_a_ready_unmerged_finding"),
    ("liveness: a waiting agent-merge run is not recognised, so the dispatch cancels it",
     "scripts/liveness.py",
     'PENDING = {"queued", "pending", "waiting", "requested"}',
     "PENDING: set[str] = set()",
     "test_a_waiting_sweep_is_not_cancelled_but_a_running_one_is_queued_behind"),
    ("liveness: a failed dispatch raises, losing the finding it was dispatched for",
     "scripts/liveness.py",
     '        print(f"::warning::ready PR(s) found, but could not dispatch agent-merge ({exc}); "',
     '        raise\n        print(f"::warning::ready PR(s) found, but could not dispatch agent-merge ({exc}); "',
     "test_a_failed_dispatch_warns_and_still_reports_the_finding"),
    ("liveness: dispatch is on by default, so a test or local run starts a workflow",
     "scripts/liveness.py",
     "         dispatch_merge: bool = False) -> int:",
     "         dispatch_merge: bool = True) -> int:",
     "test_no_sweep_unless_dispatch_merge_is_passed"),
]
