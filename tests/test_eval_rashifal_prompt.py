"""The rashifal contract eval's own checks must be able to fail.

WHY THIS IS A TEST, given the charter in conftest.py.

`scripts/eval_rashifal_prompt.py` is the deterministic half of evaluating the
daily prompt: it asserts the reading obeys `rashifal_single.txt`'s own STRICT
OUTPUT RULES. `eval_prompts.py` (prompteval) is the other half and asks a judge
which of two readings is better.

The two catch different things, and this file exists because the contract half
catches one the judge structurally cannot. A pairwise judge asked "which reading
is better" has no way to notice that one of them DENIES a sourced classical
claim — it is comparing prose, not prose against a citation. `contradicts moon`
is that check.

A checker that has only ever passed is not evidence (the mutation suite's
argument, applied to a script). The eval therefore carries `--self-test`, which
runs every check against synthetic readings with no API key and no network, and
this test is what makes CI run it. The eval itself costs tokens and never runs
in CI; its checkers cost nothing and always do.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "eval_rashifal_prompt.py"

spec = importlib.util.spec_from_file_location("erp", SCRIPT)
erp = importlib.util.module_from_spec(spec)
# Registered BEFORE exec_module: `@dataclass` resolves its annotations through
# `sys.modules[cls.__module__]`, which is None for a module loaded off a path
# and never registered. tests/test_eval_prompts.py gets away without this only
# because eval_prompts.py defines no dataclass.
sys.modules["erp"] = erp
spec.loader.exec_module(erp)


def test_the_self_test_passes():
    """The whole point: every check demonstrably fires on something."""
    assert erp.self_test() == 0


def test_the_self_test_is_runnable_as_a_command_with_no_key_and_no_network():
    """CI and a developer both reach it the same way, and it must not need a
    provider — an eval you cannot run without spending tokens does not get run."""
    p = subprocess.run([sys.executable, str(SCRIPT), "--self-test"],
                       capture_output=True, text=True, cwd=ROOT,
                       env={"PATH": "/usr/bin:/bin", "HOME": "/tmp"})
    assert p.returncode == 0, p.stdout + p.stderr
    assert "every check demonstrably fires" in p.stdout


def test_every_check_has_a_self_test_case():
    """A check with no case is a check nobody has seen fail.

    The clean reading is run through `check()` to enumerate the real check
    names, so adding one to the eval and forgetting the case fails here rather
    than passing silently for months.
    """
    clean = erp._GOOD.replace("{body}", erp._BODY)
    names, _ = erp.check(clean, "Aries", "")
    covered = {c for _label, _edits, expected, _moon in erp._SELF_TEST_CASES
               for c in expected}
    missing = set(names) - covered
    assert not missing, f"checks with no self-test case: {sorted(missing)}"


def test_silence_about_a_sourced_result_is_not_a_failure():
    """Load-bearing, and the easy thing to get wrong.

    The prompt's SHAPE FOR TODAY decides whether a reading mentions money at
    all. A check that demanded the Moon's phrase appear would fail honest
    readings and push the model to bolt a money sentence onto every day — the
    uniformity the shape rule exists to break."""
    clean = erp._GOOD.replace("{body}", erp._BODY)
    checks, _ = erp.check(clean, "Aries", "gain of money")
    assert checks["contradicts moon"] == ""


def test_denying_a_sourced_result_is_a_failure_in_either_language():
    """The 2026-12-24 defect, in both halves of the reading. The English merely
    omitted it; the Hindi money line asserted the opposite, which is why the
    check reads the whole reading and not only the prose body."""
    for denial in ("There is no chance of new earnings today",
                   "पैसा: आज नई कमाई की संभावना नहीं।"):
        text = erp._GOOD.replace("{body}", erp._BODY + " " + denial)
        checks, _ = erp.check(text, "Aries", "gain of money")
        assert checks["contradicts moon"], denial


def test_a_denial_with_no_sourced_claim_behind_it_is_not_flagged():
    """The check is about CONTRADICTING a citation, not about policing the word
    'no'. On a day whose Moon result is 'expenditure', a reading that says
    earnings are unlikely is saying what the source says."""
    text = erp._GOOD.replace("{body}", erp._BODY + " There is no chance of new earnings today")
    checks, _ = erp.check(text, "Aries", "expenditure")
    assert checks["contradicts moon"] == ""


@pytest.mark.parametrize("case", erp.CORE_CASES, ids=lambda c: f"{c[0]}-{c[1]}")
def test_each_default_cases_rashi_actually_resolves(case):
    """Caught live, and the self-test could not: `chart.RASHIS` holds
    "Aries (Mesha)", not "Aries", so the first real run of the A/B died on
    `ValueError: 'Aries' is not in list` before spending a token.

    The self-test exercises `check()` only — it never builds a chart — so a
    typo or a naming mismatch in the case list was invisible to it. This test
    is the cheap half of that gap: it resolves every default case's rashi
    without any network."""
    assert erp._rashi_index(case[0]) in range(12)


@pytest.mark.parametrize("case", erp.CORE_CASES, ids=lambda c: f"{c[0]}-{c[1]}")
def test_each_default_case_names_why_it_is_in_the_default_run(case):
    """The default run is three rashi-days and costs tokens, so each must earn
    its place with a stated reason rather than being a spread for its own sake."""
    _rashi, _day, _house, why = case
    assert why and len(why) > 10, case
