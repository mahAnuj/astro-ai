"""scripts/verify_learn_article_dates.py knows "for Gujarat" (#1749, slice 17, /learn/nag-panchami-2027).

The page prints Drik Panchang's other date for Nag Panchami, Sunday 22 August 2027 "for Gujarat" (the New Delhi date
is the registry's 6 August). The registry has no Gujarat row, so in a strict article that date could not be
attributed and Gates 3 and 4 refused it, and a suppression list is forbidden. The gate now resolves it with a
ComputedSource: the FIRST day of nija amanta Shravana whose New Delhi tithi at the start of madhyahna is Krishna
Panchami (0-based index 19).

AN EMPIRICAL FIT TO DRIK PANCHANG, NOT A SOURCED CLASSICAL RULE. Drik Panchang (New Delhi, read by astro-auditor
2026-12-15 as WebFetch summaries) prints Tuesday 1 September 2026, Sunday 22 August 2027 and Thursday 10 August 2028.
The sunrise rule gives 2 September 2026, one day off Drik, so the resolver uses madhyahna, which reproduces all three;
it returns None outside 2026-2028 (2033 has no hit) rather than guess. The dates pinned here are Drik's, reproduced by
the resolver, not a result of the sunrise rule.
"""
from __future__ import annotations

import importlib.util
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_learn_article_dates_gujarat", ROOT / "scripts" / "verify_learn_article_dates.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_learn_article_dates_gujarat"] = gate
_spec.loader.exec_module(gate)


def test_the_date_gate_resolves_the_gujarat_nag_pancham_day_drik_prints():
    src = gate.SOURCES["for gujarat"]
    assert src.kind == "computed"
    assert src.date_for(2026) == date(2026, 9, 1)
    assert src.date_for(2027) == date(2027, 8, 22) and src.date_for(2027).strftime("%A") == "Sunday"
    assert src.date_for(2028) == date(2028, 8, 10)
    assert tuple(gate.festival_registry.DATA_YEARS) == (2026, 2027, 2028)


def test_the_resolver_answers_none_outside_the_years_it_was_fitted_to_and_never_raises():
    src = gate.SOURCES["for gujarat"]
    for year in (2025, 2029, 2033, 1900, 0):
        assert src.date_for(year) is None, year
    assert gate._gujarat_nag_pancham_resolver(2033) is None


def test_the_gujarat_date_is_not_the_registry_new_delhi_date_and_the_registry_still_wins_its_own_name():
    reg = gate.SOURCES["nag panchami"]
    assert reg.kind == "registry" and reg.date_for(2027) == date(2027, 8, 6)
    assert gate.SOURCES["for gujarat"].date_for(2027) != reg.date_for(2027)


def test_the_new_source_passes_preflight():
    # Preflight A needs every computed source to answer for every DATA year.
    assert not [p for p in gate.preflight() if "Gujarat" in p]
    assert not gate.preflight()


def test_the_page_passes_the_strict_gate_with_no_suppression():
    names = [p.name for p in gate.strict_articles()]
    assert "nag-panchami-2027.html" in names
    # The whole gate, with the page present, exits 0: S8's "22 August 2027" is attributed to the Gujarat source.
    assert gate.main() == 0
