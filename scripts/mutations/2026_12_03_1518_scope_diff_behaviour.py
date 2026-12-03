"""#1518 item 2, slice 3: tests/test_qa_followups_wiring.py::
test_the_scope_diff_lists_both_sides_of_a_rename now runs each workflow's `changed=$(` line
against a real rename. The pr-gates.yml row is the #1283 row in 2026_11_26_qa_followups.py;
this file adds the verify-build.yml half, which had no row. One area file, a literal list."""

MUTATIONS = [
    ("#1518: verify-build's scope diff follows renames again",
     ".github/workflows/verify-build.yml",
     '          changed=$( [ -n "$base" ] && git diff --name-only --no-renames "$base" HEAD || true )\n',
     '          changed=$( [ -n "$base" ] && git diff --name-only "$base" HEAD || true )\n',
     "test_the_scope_diff_lists_both_sides_of_a_rename"),
]
