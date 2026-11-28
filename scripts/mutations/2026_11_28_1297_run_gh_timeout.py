"""#1297: a gh call that times out reads as one unreadable PR (`why: null`), never an exception
that blanks the whole /admin/ops PR merge-time panel. tests/test_issue_flow.py."""

_F = "scripts/issue_flow.py"

MUTATIONS = [
    ("#1297: run_gh re-raises TimeoutExpired, which explain()'s per-PR catch does not name",
     _F, '''raise RuntimeError(f"gh {' '.join(args[:2])}: timed out after 180s") from exc\n''',
     "raise\n",
     "test_one_slow_pr_blanks_its_own_why_only"),
    ("#1297: run_gh lets the timeout through as itself, so the RuntimeError contract is gone",
     _F, '''raise RuntimeError(f"gh {' '.join(args[:2])}: timed out after 180s") from exc\n''',
     "raise\n",
     "test_run_gh_turns_a_timeout_into_runtime_error"),
]
