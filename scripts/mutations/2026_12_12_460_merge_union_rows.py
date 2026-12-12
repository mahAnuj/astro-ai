"""#460: merge_main_into_branch.py's mutation-table union may not turn an intra-row conflict into
a malformed row (a 7-tuple `ast.parse` accepts), and a refusal must abort the merge with exit 2.

2026-12-12. Each row removes ONE guard in scripts/merge_main_into_branch.py and names the test in
tests/test_merge_resolver.py that must go red."""

_F = "scripts/merge_main_into_branch.py"

MUTATIONS = [
    ("#460: resolve_union stops validating, so an intra-row conflict is a 7-element row again",
     _F,
     "    _require_five_tuples(text)\n    return text\n",
     "    return text\n",
     "test_a_conflict_inside_one_row_is_refused_naming_the_row"),
    ("#460: the row-width check is `>= 5`, so a 7-element row escapes (a 4-element one is still refused)",
     _F,
     "if isinstance(row, ast.Tuple) and len(row.elts) == 5:",
     "if isinstance(row, ast.Tuple) and len(row.elts) >= 5:",
     "test_a_conflict_inside_one_row_is_refused_naming_the_row"),
    ("#460: a refusal no longer aborts the merge, so the tree is left half-merged",
     _F,
     '        print("\\nResolve that row by hand; this script only unions whole rows.")\n'
     '        git("merge", "--abort", check=False)\n',
     '        print("\\nResolve that row by hand; this script only unions whole rows.")\n',
     "test_main_refuses_with_exit_2_and_aborts"),
]
