"""Every gap has an owner, and growth work is refilled (2026-12-29). tests/test_growth_gaps.py."""

_PATH, _SPLIT = "scripts/growth_path.py", "scripts/growth_split.py"
_CHAIN, _OPS = "scripts/chain_cycle.py", "scripts/detect_ops_regressions.py"

MUTATIONS = [
    ("growth gaps: a stranger's or unlabelled issue owns a stage", _PATH,
     'or classify(i, set()) != "growth"', "or False",
     "test_an_issue_nobody_will_build_or_whose_result_is_in_owns_nothing"),
    ("growth gaps: a parked issue owns a stage", _PATH,
     'if "parked" in labels else None', "if False else None",
     "test_an_issue_nobody_will_build_or_whose_result_is_in_owns_nothing"),
    ("growth gaps: a closed issue owns its stage for good", _PATH,
     "and now - closed < timedelta(days=SCORING_DAYS)", "and True",
     "test_an_issue_nobody_will_build_or_whose_result_is_in_owns_nothing"),
    ("growth gaps: a stage can be put off for months", _PATH,
     "if on < day <= on + timedelta(days=MAX_DAYS):", "if on < day:",
     "test_putting_a_stage_off_needs_a_near_date_and_ends_on_it"),
    ("growth gaps: a gap looks new every day", _PATH,
     '(since.get(r["stage"]) or now.date().isoformat())', "now.date().isoformat()",
     "test_the_newest_answer_counts_and_a_gap_keeps_the_day_it_opened"),
    ("growth gaps: a silent run stays green", _PATH,
     'print("::error::nobody owns " + "; ".join(left))\n        return 1',
     'print("::error::nobody owns " + "; ".join(left))\n        return 0',
     "test_a_run_that_leaves_a_gap_unanswered_is_red_and_names_it"),
    ("growth gaps: no alarm for a gap nobody takes", _OPS,
     "now - s > timedelta(days=GAP_DAYS)]", "False]",
     "test_a_gap_nobody_took_for_over_a_week_is_an_alarm"),
    ("growth gaps: stuck issues count as supply", _SPLIT,
     "and now - _ts(i[\"created_at\"]) < timedelta(days=SUPPLY_DAYS))", ")",
     "test_an_open_issue_the_ranker_keeps_leaving_is_not_supply"),
    ("growth gaps: refills run back to back", _CHAIN,
     "if ago < REFILL_COOLDOWN:", "if False:",
     "test_it_never_refills_early_twice_or_on_a_guess"),
    ("growth gaps: a refill ignores the weekly quota", _CHAIN,
     "    reason = quota_reason(usage, now)\n    if reason:\n        return reason\n"
     '    out = gh(["api", f"repos/{repo}/actions/workflows/agent-discover.yml',
     '    out = gh(["api", f"repos/{repo}/actions/workflows/agent-discover.yml',
     "test_it_never_refills_early_twice_or_on_a_guess"),
    ("growth gaps: nobody asks whether growth work is short", _CHAIN,
     '    refill(gh, repo, usage_path.with_name("growth.json"), usage, now)\n', "",
     "test_every_queue_run_looks_whether_or_not_it_chains"),
]
