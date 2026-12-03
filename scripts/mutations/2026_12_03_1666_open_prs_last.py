"""#1666: an open PR sorts behind every closed one in the collector's evidence pass. One area
file, a literal list. The row names the test (tests/test_collect_loop_evidence.py) that must go
red when the demotion is removed: open PRs read as nothing and are never `touched`, so without
it budget-many of them sit at the front of every collection and the closed PRs are never read."""

C = "scripts/collect_loop_measurements.py"

MUTATIONS = [
    ("#1666: open PRs are no longer sorted last, so EVIDENCE_BUDGET open PRs starve the closed ones' backfill",
     C,
     "    order.sort(key=is_open)",
     "    pass",
     "test_open_prs_do_not_starve_the_backfill"),
]
