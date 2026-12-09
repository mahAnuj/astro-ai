"""#1668: a red CONTROL row names the failing tests. One area file, a literal list. Both rows
name the test (tests/test_mutation_control_report.py) that must go red when the guard is
removed: the failure filter matching nothing, and the harness no longer printing the report."""

R = "scripts/mutation_control_report.py"
H = "scripts/mutate_behaviour_suite.py"

MUTATIONS = [
    ("#1668: the failure filter matches nothing, so a red control names no failing test",
     R,
     '_FAILED_LINE = re.compile(r"^(FAILED|ERROR) ")',
     '_FAILED_LINE = re.compile(r"^(NEVER-MATCHES) ")',
     "test_a_failure_summary_yields_the_failing_test_ids"),
    ("#1668: the harness no longer prints the control's failing tests",
     H,
     '        print(control_failure_report(_CONTROL_RUN["stdout"], _CONTROL_RUN["stderr"]))',
     '        print("")',
     "test_the_harness_prints_the_report_when_the_control_is_red_and_does_not_retry"),
]
