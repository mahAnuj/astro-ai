"""#1828 (2026-12-12): the recovery sweep follows a QA PASS by SWEEP_AFTER (1h), not READY_STALE (6h),
because the `labeled` leg of agent-merge is dead (#1687). Each row re-opens one way that goes wrong:
a sweep that waits for the finding again, one that goes out on every PR at once, a finding that
fires at the sweep's threshold and files an issue per PR in its first hour, a dispatch still
keyed to the finding, and a `due` list nobody fills. tests/test_liveness.py."""

MUTATIONS = [
    ("liveness: the sweep threshold is back at 6h, so a PASS waits as long as it did before #1828",
     "scripts/liveness.py",
     "SWEEP_AFTER = timedelta(hours=1)",
     "SWEEP_AFTER = timedelta(hours=6)",
     "test_sweep_is_dispatched_at_2h_with_no_finding"),
    ("liveness: SWEEP_AFTER is zero, so a PR is swept the minute its PASS lands",
     "scripts/liveness.py",
     "SWEEP_AFTER = timedelta(hours=1)",
     "SWEEP_AFTER = timedelta(0)",
     "test_no_sweep_under_an_hour"),
    ("liveness: the ready-unmerged finding fires at 1h, filing an issue for every PR in its first hour",
     "scripts/liveness.py",
     "READY_STALE = timedelta(hours=6)",
     "READY_STALE = timedelta(hours=1)",
     "test_ready_finding_is_silent_between_1h_and_6h_and_fires_after"),
    ("liveness: the dispatch is keyed to the finding again, so a 2h-old PASS is not swept",
     "scripts/liveness.py",
     "    if dispatch_merge and due:",
     '    if dispatch_merge and any(f["kind"] == "ready-unmerged" for f in findings):',
     "test_sweep_is_dispatched_at_2h_with_no_finding"),
    ("liveness: find() never records a PR as due, so nothing is ever swept",
     "scripts/liveness.py",
     "                    due.append(num)",
     "                    pass",
     "test_find_fills_due_only_past_SWEEP_AFTER"),
]
