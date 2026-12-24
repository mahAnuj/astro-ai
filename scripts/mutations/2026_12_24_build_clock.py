"""2026-12-24: a build opens its PR by minute 45 and leaves the judging to a QA round (#821)."""

_BC = "scripts/build_clock.py"

MUTATIONS = [
    ("build clock: a late qa dispatch goes through", _BC,
     "m is None or m < LIMIT_MIN or", "m is None or m >= LIMIT_MIN or",
     "test_only_a_late_qa_dispatch_is_stopped"),
    ("build clock: a fix in hand is stopped too", _BC,
     'given.get("subagent_type") != "qa":', 'given.get("subagent_type") == "":',
     "test_only_a_late_qa_dispatch_is_stopped"),
    ("build clock: a QA round is put on the clock", ".github/workflows/agent-work.yml",
     "if: github.event.inputs.pr == '' && github.event.inputs.fix_pr == ''\n        run: echo \"BUILD_STARTED_AT",
     "if: always()\n        run: echo \"BUILD_STARTED_AT",
     "test_a_qa_round_a_fix_run_and_a_persons_session_have_no_clock"),
    ("build clock: the pre-QA check does not show it", "scripts/pre_qa_check.py",
     "    if clock:\n        print(clock)", "    if False:\n        print(clock)",
     "test_the_pre_qa_check_prints_the_clock_and_keeps_its_verdict_last"),
    ("build clock: Step 3 drops the rule", ".claude/commands/agent-cycle/build.md",
     "**By minute 45, push, open the PR and stop", "**Push and open the PR in good time",
     "test_the_build_step_carries_the_rule"),
]
