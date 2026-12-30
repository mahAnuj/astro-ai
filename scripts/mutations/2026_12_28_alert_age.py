"""An ops alarm is as old as its last start, and a gate failure is said once per commit (2026-12-28).

docs/decisions/2026-12-28-alert-age.md. tests/test_file_ops_findings.py, tests/test_gate_failure_said_once.py."""

_F = "scripts/file_ops_findings.py"

MUTATIONS = [
    ("alert age: an old issue is red the moment it fires again", _F,
     '            since = ""\n', "            pass\n",
     "test_an_old_issue_that_starts_firing_again_is_not_red_at_once"),
    ("alert age: every change restarts the 48 hours", _F,
     'since or c["created_at"], ESCALATED in body', 'c["created_at"], ESCALATED in body',
     "test_the_48_hours_run_from_the_last_start_and_do_not_restart_on_a_change"),
    ("alert age: a stopped alarm stays in chief's queue", _F,
     '        gh(["api", "-X", "DELETE", f"repos/{repo}/issues/{cur[\'number\']}/labels/{HOLD}"])\n',
     "        pass\n", "test_an_escalated_alarm_leaves_chiefs_queue_when_it_stops"),
    ("alert age: a failed hold removal is swallowed without a word", _F,
     '        msg = " ".join(str(exc).split())\n'
     '        print(f"::warning::file_ops_findings.py: could not drop {HOLD} from #{cur[\'number\']} "\n'
     '              f"({msg}); it is retried next run")\n', "        pass\n",
     "test_a_failed_label_removal_is_said_and_retried_on_the_next_run"),
    ("alert age: a hold set for another reason is taken off", _F,
     "    if not firing_since(gh, repo, cur)[1]:\n        return\n", "",
     "test_a_hold_somebody_else_set_stays_when_the_alarm_stops"),
    ("gate failure: every re-run says it again", ".github/workflows/agent-merge.yml",
     '            echo "already said for this commit"; exit 0\n', '            echo "already said for this commit"\n',
     "test_a_failure_is_said_once_per_commit"),
    ("gate failure: an unreadable list stops the report", ".github/workflows/agent-merge.yml",
     """split("\\n")[0]' || true)""", """split("\\n")[0]')""",
     "test_a_failure_is_said_once_per_commit"),
]
