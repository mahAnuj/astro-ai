"""#1575: a PASS at a new head when `qa-pass` is already on the PR removes and re-adds it, so a real
`labeled` edge starts agent-merge. tests/test_qa_verdict_comment_first.py drives the real script
against a `gh` stub that logs its writes in order."""

_S = "scripts/qa_verdict.sh"

MUTATIONS = [
    ("#1575 qa_verdict: the qa-pass re-add call is dropped (the label is removed and stays off)",
     _S, '[ "$REAPPLY" = 0 ] || gh pr edit "$PR" --repo "$GH_REPO" --add-label qa-pass',
     '[ "$REAPPLY" = 0 ] || true',
     "test_a_pass_with_qa_pass_already_present_removes_and_re_adds_it"),
    ("#1575 qa_verdict: a FAIL bounces qa-pass too",
     _S, 'if [ "$VERDICT" = PASS ]; then\n  case ",$pr_have," in\n    *",qa-pass,"*) pr_flags=',
     'if true; then\n  case ",$pr_have," in\n    *",qa-pass,"*) pr_flags=',
     "test_a_fail_with_qa_pass_present_removes_it_and_never_re_adds_it"),
    ("#1575 qa_verdict: the qa-pass removal is never planned (no labeled edge on a re-pass)",
     _S, '*",qa-pass,"*) pr_flags="$pr_flags --remove-label qa-pass"; REAPPLY=1 ;;',
     '*",qa-pass,"*) ;;',
     "test_a_pass_with_qa_pass_already_present_removes_and_re_adds_it"),
    ("#1575 qa_verdict: a failed qa-pass re-add is swallowed with || true",
     _S, '''  || { echo "qa_verdict: qa-pass was removed and NOT re-added; re-run this script to restore it" >&2
       fail "pr relabel"; }''',
     '  || true',
     "test_a_failed_re_add_exits_4_names_it_and_leaves_the_comment_posted"),
]
