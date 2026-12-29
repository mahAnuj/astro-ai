"""#648 item 4: a CONFLICTING `qa-fail` PR is `pr-conflicting`, not a qa-fail kind."""

MUTATIONS = [
    ("#648: a CONFLICTING qa-fail PR skips the pr-conflicting arm (reported as a qa-fail kind)",
     "scripts/detect_stalls.py",
     '        elif pr.get("mergeable") == "CONFLICTING" and checks:\n',
     '        elif pr.get("mergeable") == "CONFLICTING" and checks and "qa-fail" not in labels:\n',
     "test_a_CONFLICTING_qa_fail_pr_is_pr_conflicting_not_a_qa_fail_kind"),
]
