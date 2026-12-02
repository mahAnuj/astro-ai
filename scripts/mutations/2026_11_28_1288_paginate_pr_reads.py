"""#1288: pr_fix_after_qa.py and red_gates.py read PR files, comments and open pulls with
`gh api --paginate`, so a PR past 100 of any of them is not judged from its first page.
tests/test_pr_fix_after_qa.py, tests/test_red_gates.py."""

_P = "scripts/pr_fix_after_qa.py"
_R = "scripts/red_gates.py"

MUTATIONS = [
    ("#1288: pr_fix_after_qa reads the PR's files from the first page only (a workflows file on page 2 is missed)",
     _P, '"api", "--paginate", f"repos/{repo}/pulls/{num}/files?per_page=100"',
     '"api", f"repos/{repo}/pulls/{num}/files?per_page=100"',
     "test_a_workflows_file_on_page_two_of_the_files_still_refuses_the_fix"),
    ("#1288: pr_fix_after_qa reads the PR's comments from the first page only (a FAIL or a fix marker on page 2 is missed)",
     _P, '"api", "--paginate", f"repos/{repo}/issues/{num}/comments?per_page=100"',
     '"api", f"repos/{repo}/issues/{num}/comments?per_page=100"',
     "test_a_fail_verdict_on_page_two_of_the_comments_still_gets_its_fix"),
    ("#1288: red_gates looks for the PR among the first 100 open pulls only",
     _R, '"api", "--paginate", f"repos/{repo}/pulls?state=open&per_page=100"',
     '"api", f"repos/{repo}/pulls?state=open&per_page=100"',
     "test_a_pr_past_the_hundredth_open_pull_is_still_found"),
    ("#1288: red_gates reads the PR's comments from the first page only (a fix marker on page 2 is missed)",
     _R, '"api", "--paginate", f"repos/{repo}/issues/{num}/comments?per_page=100"',
     '"api", f"repos/{repo}/issues/{num}/comments?per_page=100"',
     "test_a_fix_marker_on_page_two_of_the_comments_still_stops_a_second_fix"),
    ("#1288: red_gates reads the PR's files from the first page only (a workflows file on page 2 is missed)",
     _R, '"api", "--paginate", f"repos/{repo}/pulls/{num}/files?per_page=100"',
     '"api", f"repos/{repo}/pulls/{num}/files?per_page=100"',
     "test_a_workflows_file_on_page_two_of_the_files_is_still_noted_not_dispatched"),
]
