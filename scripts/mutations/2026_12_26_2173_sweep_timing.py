"""#2173: the sweep's end-of-run timing block. Exercised by tests/test_mutation_timing_report.py.
One area file, a literal list (test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("sweep timing: the slowest rows are listed fastest first, so the slow shard stays unnamed",
     "scripts/mutate_behaviour_suite.py",
     "key=lambda r: (-r[1], r[0])",
     "key=lambda r: (r[1], r[0])",
     "test_only_the_ten_slowest_rows_are_listed_slowest_first_and_ties_break_by_label"),
    ("sweep timing: a row that ran the full suite is reported as not having fallen through",
     "scripts/mutate_behaviour_suite.py",
     "'yes' if fall_s > 0 else 'no'",
     "'yes' if fall_s < 0 else 'no'",
     "test_a_row_that_fell_through_says_yes_and_one_that_did_not_says_no"),
]
