"""2026-12-24: issues the owner set aside are skipped until he comments."""

_PK = "scripts/parked_issues.py"
_T = "test_only_the_owners_own_later_comment_brings_an_issue_back"

MUTATIONS = [
    ("parked: anyone's comment brings an issue back", _PK,
     'if (c.get("user") or {}).get("login") == owner', "if owner", _T),
    ("parked: a session's signed comment counts as the owner's", _PK,
     'and SESSION_FOOTER not in (c.get("body") or "")]', "]", _T),
    ("parked: a comment from before the label brings it back", _PK,
     "bool(put_on) and max(said) > max(put_on)", "bool(put_on)", _T),
    ("parked: the label stays on after he comments", _PK,
     "        if returned:\n            unpark(gh, repo, n)", "        if False:\n            unpark(gh, repo, n)", _T),
    ("parked: an issue nobody could read is worked", _PK,
     "            returned = False\n", "            returned = True\n",
     "test_an_unreadable_parked_issue_stays_parked"),
    ("parked: the list to rank still holds them", _PK,
     'if i["number"] not in still:', "if True:",
     "test_the_list_to_rank_leaves_parked_issues_and_pull_requests_out"),
    ("parked: Step 1 lets a parked pick through", "scripts/verify_issue_evidence.py",
     'if "parked" in labels:', "if False:",
     "test_step_1_refuses_a_parked_pick_without_calling_it_unevidenced"),
    ("parked: a retrofit run is spent on a parked issue", "scripts/evidence_backlog.py",
     "if parked_issues.LABEL in labels:", "if False:",
     "test_the_evidence_retrofit_spends_nothing_on_a_parked_issue"),
    ("parked: growth_split offers a parked issue as the growth pick", "scripts/growth_split.py",
     'if n not in parked][:30]', "][:30]",
     "test_the_ranking_output_names_the_parked_issues_and_offers_none_as_growth"),
    ("owner-first: a parked issue is still named as the first pick", "scripts/growth_split.py",
     "[n for n in first if n not in parked]", "first",
     "test_the_owners_first_pick_is_named_unless_it_is_parked"),
    ("owner-first: the prompt the cycle sends drops it", ".claude/commands/agent-cycle/build.md",
     "OWNER FIRST (2026-12-24): an eligible issue", "NOTE (2026-12-24): an eligible issue",
     "test_the_ranking_prompt_and_definition_carry_the_rule"),
]
