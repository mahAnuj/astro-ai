"""scripts/verify_learn_article_dates.py knows "Holika Dahan" (#1749, Holi 2027 page).

The registry carries one Holi row (Rangwali, the morning after the fire) and no
Holika Dahan row, so in a strict article the Dahan date could not be attributed
and Gate 3/4 refused it. The gate now derives it as the Holi row minus one day,
which is the registry's own two-day definition, not an astronomical rule.

Source recorded next to the date: Drik Panchang, New Delhi (NCT), IST, read
2026-12-09 by astro-auditor: Holika Dahan Sunday 21 March 2027 and Holi Monday
22 March 2027; Holika Dahan Tuesday 3 March 2026 and Holi Wednesday 4 March
2026. The dates here are read from the registry, never retyped, except the one
2027 pin the page will print.
"""
from __future__ import annotations

import importlib.util
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_learn_article_dates_holika", ROOT / "scripts" / "verify_learn_article_dates.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_learn_article_dates_holika"] = gate
_spec.loader.exec_module(gate)


def test_the_date_gate_resolves_holika_dahan_as_the_day_before_holi():
    src = gate.SOURCES["holika dahan"]
    assert src.kind == "computed"
    holi = gate.festival_registry.FESTIVALS
    holi = next(f for f in holi if f.slug == "holi")
    for year in gate.festival_registry.DATA_YEARS:
        want = date.fromisoformat(holi.dates[year]) - timedelta(days=1)
        assert src.date_for(year) == want, year
    assert tuple(gate.festival_registry.DATA_YEARS) == (2026, 2027, 2028)
    assert src.date_for(2027) == date(2027, 3, 21)
    assert src.date_for(2027).strftime("%A") == "Sunday"


def test_holi_itself_still_resolves_to_the_registry_row_not_the_new_source():
    assert gate.SOURCES["holi"].kind == "registry"
    assert gate.SOURCES["holi"].date_for(2027) == date(2027, 3, 22)


def test_the_new_source_passes_preflight():
    # Preflight A needs every computed source to answer for every DATA year.
    assert not [p for p in gate.preflight() if "Holika Dahan" in p]
