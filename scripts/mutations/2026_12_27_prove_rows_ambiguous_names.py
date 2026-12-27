"""#2277: prove_rows.py proves a row whose test name is defined in several files, as the sweep does.

It used to print NOT RUN for any such name, so 8 of the 16 rows of the devuthani festival file (the
per-festival `test_the_row_carries_the_exact_new_english_copy` family) could never be proved locally."""

MUTATIONS = [
    ("prove rows: a test name defined in two files is refused again", "scripts/prove_rows.py",
     "    if not node:\n", "    if len(node) != 1:\n",
     "test_prove_rows_tells_caught_from_missed_from_not_run"),
]
