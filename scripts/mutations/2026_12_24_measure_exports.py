"""#291, #733, #1895, #2099, #2121 (2026-12-24). Each row puts one of them back.
tests/test_measure_labels_and_audit_gate.py."""

MUTATIONS = [
    ("agent-measure: the row count is printed as the number of landings again (#291)",
     ".github/workflows/agent-measure.yml",
     "$(jq '.landing_count' /tmp/ga4.json)",
     "$(jq '.rows | length' /tmp/ga4.json)",
     "test_the_run_summary_counts_landings_not_rows"),
    ("agent-measure: the sign-in count is not written where the commit job looks (#1895)",
     ".github/workflows/agent-measure.yml",
     "scripts/collect_signins.py --out /tmp/measure/signins.json",
     "scripts/collect_signins.py --out /tmp/signins.json",
     "test_the_server_sign_ins_are_collected_where_the_commit_job_finds_them"),
    ("fetch_ga4: --previous reads the current window, so every change is zero (#2099)",
     "scripts/fetch_ga4.py",
     "    if args.previous:\n        start, end = previous_window(start, end)",
     "    if args.previous:\n        pass",
     "test_previous_reads_the_28_days_before"),
    ("agent-measure: apt runs on every measurement again (#2121)",
     ".github/workflows/agent-measure.yml",
     """!cancelled() && steps.ask_due.outputs.due == 'true' && steps.ask_creds_gone.outcome == 'success'"
        continue-on-error: true
        run: bash scripts/enable_subprocess_scrub.sh""",
     """!cancelled() && steps.ask_creds_gone.outcome == 'success'"
        continue-on-error: true
        run: bash scripts/enable_subprocess_scrub.sh""",
     "test_the_sandbox_is_installed_only_on_the_run_that_audits"),
    ("agent-measure: the audit runs with no sandbox and grades nothing (#2121)",
     ".github/workflows/agent-measure.yml",
     """steps.ask_sample.outputs.n != '0' && env.CLAUDE_CODE_SUBPROCESS_ENV_SCRUB == '1'\"""",
     """steps.ask_sample.outputs.n != '0'\"""",
     "test_no_sandbox_means_no_audit_and_a_warning"),
    ("scrub installer: apt can hang the step for ever (#2121)",
     "scripts/enable_subprocess_scrub.sh",
     "sudo timeout -k 5 90 apt-get",
     "sudo apt-get",
     "test_the_install_is_bounded_and_a_local_run_does_not_fail"),
    ("agent-design: the prompt stops asking for the gate's own check (#733)",
     ".github/workflows/agent-design.yml",
     "python3 scripts/verify_issue_evidence.py <issue number>",
     "python3 scripts/another_check.py <issue number>",
     "test_the_design_team_is_asked_for_every_field_the_gate_checks"),
]
