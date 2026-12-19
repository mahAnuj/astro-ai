"""#1991: scripts/verify_gochar_table.py Gate 3 must build its charts at pinned coordinates, report a
chart it cannot build, and fail when it checks zero lines. Each row re-introduces one half of the
defect (a live compute_chart, the swallowing `except`, the `if checked and ...` vacuous pass) and
names the test that must go red. One area file, a literal list (test_mutation_tables.py requires it)."""

_GATE = "scripts/verify_gochar_table.py"

MUTATIONS = [
    ("1991: Gate 3 geocodes its sampled city live again",
     _GATE,
     'compute_gochar_impacts(_pinned_chart(date, time, city))',
     'compute_gochar_impacts(compute_chart(date, time, city))',
     "test_gate_3_never_touches_the_geocoder"),
    ("1991: Gate 3 swallows a chart it could not build again",
     _GATE,
     '        except Exception as exc:  # noqa: BLE001 — swallowing here is how the gate once passed on 0 lines\n'
     '            fails.append(f"{city} {date}: {type(exc).__name__}: {exc}")\n'
     '            continue\n',
     '        except Exception:\n'
     '            continue\n',
     "test_a_chart_that_cannot_be_built_is_a_failure_not_a_skip"),
    ("1991: Gate 3 passes having checked zero lines again",
     _GATE,
     '    if checked == 0:\n'
     '        fails.append("0 gochar lines checked, the gate proved nothing")\n'
     '    elif differs == 0:\n',
     '    if checked and differs == 0:\n',
     "test_zero_lines_checked_fails_the_gate"),
]
