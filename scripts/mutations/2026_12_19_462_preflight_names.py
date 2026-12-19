"""The anchor pre-flight's test-name and row-shape checks (#462). Exercised by
tests/test_mutation_preflight.py. One area file, a literal list
(test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("#462: the pre-flight stops refusing a row whose test name resolves nowhere",
     "scripts/mutate_behaviour_suite.py",
     '        if base != "_control" and base not in test_names:\n',
     '        if False:\n',
     "test_a_row_naming_a_test_that_does_not_exist_is_refused"),
    ("#462: the pre-flight stops refusing a row of the wrong shape (a bare ValueError returns)",
     "scripts/mutate_behaviour_suite.py",
     "        if not (isinstance(row, tuple) and len(row) == 5\n",
     "        if False and not (isinstance(row, tuple) and len(row) == 5\n",
     "test_a_row_with_the_wrong_number_of_elements_is_refused"),
]
