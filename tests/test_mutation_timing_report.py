"""#2173: the sweep prints where a shard's minutes went.

`scripts/mutate_behaviour_suite.py` cannot be imported (importing it starts the sweep), so this
lifts `_timing_report` out of its source, like tests/test_mutation_test_nodeid.py does.

Why it matters: one `mutants` shard was the slowest of eight in each of three consecutive main
sweeps (37m31s, 29m55s and 28m18s; the next slowest shard took 31m, 23m and 26m, equal row counts)
and no log line carried a per-row time, so the slow rows could not be named.
"""
from __future__ import annotations

import ast
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts" / "mutate_behaviour_suite.py"


def _report():
    mod = ast.parse(HARNESS.read_text())
    keep = [n for n in mod.body if isinstance(n, ast.FunctionDef) and n.name == "_timing_report"]
    assert len(keep) == 1, "_timing_report must stay a top-level function in the harness"
    ns: dict = {}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(HARNESS), "exec"), ns)  # noqa: S102
    return ns["_timing_report"]


def _timing(n: int = 12, fall_s=lambda i: 0.0) -> dict:
    out = {0: ("CONTROL", 30.0, "*** MISSED ***", 28.0)}
    for i in range(1, n + 1):
        out[i] = (f"row {i:02d}", float(i), "CAUGHT", fall_s(i))
    return out


def test_only_the_ten_slowest_rows_are_listed_slowest_first_and_ties_break_by_label():
    t = _timing()
    t[1] = ("row b", 12.0, "CAUGHT", 0.0)
    t[2] = ("row a", 12.0, "CAUGHT", 0.0)
    lines = _report()(t, 99.0)
    assert lines[0] == "slowest 10 rows"
    listed = lines[1:11]
    assert [ln.split()[0] for ln in listed[:3]] == ["12.0s", "12.0s", "12.0s"]
    assert [ln.split()[1] + " " + ln.split()[2] for ln in listed[:3]] == ["row 12", "row a", "row b"]
    secs = [float(ln.split("s")[0]) for ln in listed]
    assert secs == sorted(secs, reverse=True)
    assert not any("row 03" in ln for ln in lines[1:11]), "the 11th slowest must be dropped"
    assert lines[11].startswith("fall-through full-suite seconds")


def test_a_row_that_fell_through_says_yes_and_one_that_did_not_says_no():
    lines = _report()(_timing(fall_s=lambda i: 5.0 if i == 12 else 0.0), 10.0)
    by_label = {" ".join(ln.split()[1:3]): ln for ln in lines[1:11]}
    assert by_label["row 12"].endswith("full suite: yes")
    assert by_label["row 11"].endswith("full suite: no")


def test_the_fall_through_total_is_the_sum_and_the_control_is_reported_on_its_own_line():
    lines = _report()(_timing(fall_s=lambda i: 2.5 if i % 2 else 0.0), 77.0)
    assert "fall-through full-suite seconds: 15.0 over 6 rows" in lines
    assert "total row seconds: 78.0 over 12 rows" in lines, "rows 1..12, the control's 30.0 not counted"
    assert "CONTROL full-suite seconds: 28.0" in lines
    assert "shard wall: 77.0 s" in lines
    assert not any("CONTROL" in ln for ln in lines[1:11]), "the control may not take a top-10 slot"


def test_an_empty_sweep_gives_the_header_and_zeros_without_raising():
    lines = _report()({}, 0.0)
    assert lines[0] == "slowest 10 rows"
    assert "fall-through full-suite seconds: 0.0 over 0 rows" in lines
    assert "total row seconds: 0.0 over 0 rows" in lines
    assert "CONTROL full-suite seconds: 0.0" in lines


def test_the_block_prints_after_every_existing_line_and_the_sandbox_signature_is_unchanged():
    text = HARNESS.read_text()
    tail = text[text.index("repository untouched"):]
    assert "_timing_report(" in tail.split("sys.exit(", 1)[0], (
        "the timing block must print after `repository untouched` and before sys.exit")
    assert 'print(f"  ~ {_line}")' in tail
    assert "def _run_in_sandbox(rel: str, old: str, new: str, test: str = \"\") -> tuple[bool, str]:" in text
