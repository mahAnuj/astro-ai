"""#1852 (2026-12-13): the per-test rebuild of the ops-loop fixtures (#1850) was pinned only by
checking the fixture was requested, which stays true if it rebinds nothing. The test now compares
identity against the import-time objects. Exercised by tests/test_ops_loop_row_tolerance.py.
One area file, a literal list (test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("ops-loop-row: the per-test fixture rebuild rebinds nothing",
     "tests/test_ops_loop_row_tolerance.py",
     "        monkeypatch.setitem(globals(), k, v)\n",
     "        pass\n",
     "test_fixtures_are_rebuilt_for_every_test"),
]
