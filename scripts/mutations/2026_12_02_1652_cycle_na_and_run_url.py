"""#1652 (folded into #1133 slice 3b): a no-PR cycle's evidence reads "not applicable", and a
cycle link is made only for a run id the route accepts. One area file, a literal list. Every
row names the test that must go red.

Not here, and why: the `cyc()` regex in admin_ops.html is already pinned by a 3a row; the new
test ties its `{0,N}` to `RUN_ID_DIGITS` rather than adding a second mutation of the template."""

ACT = "src/astro_ai/ops_activity.py"
CYC = "src/astro_ai/ops_cycle.py"

MUTATIONS = [
    ("#1652: the evidence rows of a cycle with no PR say 'not collected' again",
     CYC,
     '    if _pos_int(r.get("pr")) is None:\n        # Evidence belongs to a PR.',
     '    if False:\n        # Evidence belongs to a PR.',
     "test_a_cycle_with_no_pr_says_merge_and_qa_evidence_do_not_apply"),
    ("#1652: a value found on a row with no PR is shown (the validator forbids one, the page must not trust that)",
     CYC,
     '    if _pos_int(r.get("pr")) is None:\n        # Evidence belongs to a PR.',
     '    if _pos_int(r.get("pr")) is None and key not in r:\n        # Evidence belongs to a PR.',
     "test_a_value_found_on_a_row_with_no_pr_is_not_shown"),
    ("#1652: a PR cycle whose evidence is not collected yet reads 'not applicable'",
     CYC,
     '    if _pos_int(r.get("pr")) is None:\n        # Evidence belongs to a PR.',
     '    if _pos_int(r.get("pr")) is None or key not in r:\n        # Evidence belongs to a PR.',
     "test_a_pr_cycle_whose_evidence_is_not_collected_yet_still_says_so"),
    ("#1652: the Cycle Detail route accepts one digit more than the links and the template",
     CYC,
     '_RUN_ID = re.compile(rf"[1-9][0-9]{{0,{RUN_ID_DIGITS - 1}}}")',
     '_RUN_ID = re.compile(rf"[1-9][0-9]{{0,{RUN_ID_DIGITS}}}")',
     "test_the_run_id_digit_rule_is_one_constant_and_the_template_agrees"),
    ("#1652: the digit limit changes in one place and the template's regex does not follow",
     ACT,
     "RUN_ID_DIGITS = 18",
     "RUN_ID_DIGITS = 19",
     "test_the_run_id_digit_rule_is_one_constant_and_the_template_agrees"),
    ("#1652: _run_url links any positive run id, so a 19-digit run is a link to a 404",
     ACT,
     'if _cycle_id(run) and workflow == "agent-work":',
     'if _pos_int(run) and workflow == "agent-work":',
     "test_a_cycle_link_exists_exactly_when_the_route_would_accept_the_id"),
    ("#1652: _cycle_id bounds the id one digit too late",
     ACT,
     "v < 10 ** RUN_ID_DIGITS else None",
     "v < 10 ** (RUN_ID_DIGITS + 1) else None",
     "test_cycle_id_rejects_what_is_not_a_positive_int_below_the_limit"),
    ("#1652: _is_cycle admits a 19-digit run, so annotate() sets a `cycle` the route refuses",
     CYC,
     '"agent-work" and _cycle_id(r.get("run")) is not None',
     '"agent-work" and _pos_int(r.get("run")) is not None',
     "test_a_19_digit_agent_work_run_is_not_a_cycle_and_annotate_sets_no_cycle_on_it"),
]
