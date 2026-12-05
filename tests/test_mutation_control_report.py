"""#1668: a red mutation-harness CONTROL row names the failing tests.

Two pr-gates failures on 2026-12-02 (main 6d7b67e, PR #1667) printed only "CONTROL FAILED" and
nothing about which test was red in the sandbox, because `_probe` discarded the pytest output.
The report only names; the control itself is not retried or relaxed.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts" / "mutate_behaviour_suite.py"

_spec = importlib.util.spec_from_file_location(
    "mutation_control_report", ROOT / "scripts" / "mutation_control_report.py")
mcr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mcr)

_PYTEST_OUT = """\
..........F.....E...
=================================== FAILURES ===================================
___________________________________ test_y _____________________________________
E   assert 0.07 < 0.05
=========================== short test summary info ============================
FAILED tests/x.py::test_y - assert 0.07 < 0.05
ERROR tests/z.py::test_w
1 failed, 2000 passed, 1 error in 301.22s (0:05:01)
"""


def test_a_failure_summary_yields_the_failing_test_ids():
    # Read the part BEFORE the stdout tail: the short fixture's tail would repeat the ids and
    # pass even with the filter broken.
    head = mcr.control_failure_report(_PYTEST_OUT, "").split("--- last pytest stdout", 1)[0]
    assert "FAILED tests/x.py::test_y - assert 0.07 < 0.05" in head
    assert "ERROR tests/z.py::test_w" in head


def test_the_report_is_capped_and_never_raises():
    assert mcr.control_failure_report("", "") == "(no pytest output captured)"
    assert mcr.control_failure_report("   \n", "boom") == "(no pytest output captured)"
    assert mcr.control_failure_report(None, None) == "(no pytest output captured)"  # type: ignore[arg-type]
    flood = "\n".join(f"FAILED tests/a.py::test_{i} - x" for i in range(500))
    report = mcr.control_failure_report(flood, "e\n" * 100)
    assert len(report.splitlines()) < 120
    assert len(re.findall(r"^FAILED ", report, re.M)) <= 40 + 25  # list, plus the stdout tail


def test_the_harness_prints_the_report_when_the_control_is_red_and_does_not_retry():
    text = HARNESS.read_text()
    block = text.split("if not control_ok:", 1)[1]
    assert "control_failure_report(" in block.split("sys.exit", 1)[0], (
        "the CONTROL FAILED block must print the failing tests (#1668)")
    assert 'control_ok = verdict == "*** MISSED ***"' in text
    # Nothing after `_probe` may re-run a red control until it goes green: that would mask it.
    machinery = text[text.index("def _probe("):]
    assert "retry" not in machinery.lower()
    assert "for _attempt" not in machinery
