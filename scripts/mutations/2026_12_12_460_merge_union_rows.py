"""#460: merge_main_into_branch.py's mutation-table union may not turn an intra-row conflict into
a malformed row (a 7-tuple `ast.parse` accepts, or a 5-tuple with a garbage anchor), and a refusal
must abort the merge with exit 2 having written and staged nothing.

2026-12-12. Each row removes ONE guard in scripts/merge_main_into_branch.py and names the test in
tests/test_merge_resolver.py that must go red."""

_F = "scripts/merge_main_into_branch.py"

MUTATIONS = [
    ("#460: resolve_union stops validating the result, so a whole-row hunk nested in an open row is a 7-element row again",
     _F,
     "    _require_five_tuples(text)\n    return text\n",
     "    return text\n",
     "test_whole_row_hunks_inside_an_open_row_are_refused_by_the_post_check"),
    ("#460: the row-width check is `>= 5`, so a 7-element row escapes (a 4-element one is still refused)",
     _F,
     "if isinstance(row, ast.Tuple) and len(row.elts) == 5:",
     "if isinstance(row, ast.Tuple) and len(row.elts) >= 5:",
     "test_whole_row_hunks_inside_an_open_row_are_refused_by_the_post_check"),
    ("#460: a refusal no longer aborts the merge, so the tree is left half-merged",
     _F,
     '        print("\\nResolve that row by hand; this script only unions whole rows.")\n'
     '        git("merge", "--abort", check=False)\n',
     '        print("\\nResolve that row by hand; this script only unions whole rows.")\n',
     "test_main_refuses_with_exit_2_and_aborts"),
    ("#460: the hunk-side check is dropped, so a conflict inside one string or row unions into a garbage anchor",
     _F,
     '        _require_whole_rows(ours, "ours", line)\n'
     '        _require_whole_rows(theirs, "theirs", line)\n',
     "        pass\n",
     "test_a_conflict_inside_an_implicit_concatenated_string_is_refused"),
    ("#460: only OURS side of a hunk is checked, so half a row on theirs is unioned",
     _F,
     '        _require_whole_rows(theirs, "theirs", line)\n',
     "",
     "test_a_conflict_inside_one_row_is_refused_naming_the_hunk"),
    ("#460: a resolved file with no MUTATIONS list is accepted instead of refused",
     _F,
     "    if not isinstance(table, (ast.List, ast.Tuple)):\n"
     '        raise Refused("the resolved file has no module-level `MUTATIONS = [...]` literal")\n',
     "    if table is None:\n        return\n",
     "test_a_resolved_file_without_a_mutations_list_is_refused"),
    ("#460: a non-tuple row passes the width check",
     _F,
     "if isinstance(row, ast.Tuple) and len(row.elts) == 5:",
     "if not isinstance(row, ast.Tuple) or len(row.elts) == 5:",
     "test_a_non_tuple_row_is_refused"),
    ("#460: files are written and staged inside the resolve loop, before every file is resolved",
     _F,
     "            resolved[f] = RESOLVERS[f]((ROOT / f).read_text(), mark)\n",
     "            resolved[f] = RESOLVERS[f]((ROOT / f).read_text(), mark)\n"
     "            (ROOT / f).write_text(resolved[f])\n"
     '            git("add", f)\n',
     "test_main_writes_nothing_when_a_later_file_is_refused"),
    ("#460: main() catches only Refused, so a malformed hunk is a traceback instead of exit 2",
     _F,
     '    except RuntimeError as exc:\n        print(f"REFUSED — {f}: {exc}")\n',
     '    except Refused as exc:\n        print(f"REFUSED — {f}: {exc}")\n',
     "test_main_turns_a_malformed_hunk_into_exit_2"),
]
