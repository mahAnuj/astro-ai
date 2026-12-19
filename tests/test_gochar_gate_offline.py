"""scripts/verify_gochar_table.py Gate 3 must not reach the geocoder, and must not pass on 0 lines (#1991).

Gate 3 used to call `compute_chart(..., "Mumbai, India")` inside `except Exception: continue`.
With outbound geocoding blocked every sample raised, was swallowed, `checked` stayed 0, and
`if checked and differs == 0` was False — so the gate printed PASS having examined nothing.
The autouse `_offline_geocode` fixture hides that under pytest, so each test installs its own
stub: a recording raiser, a raising `_pinned_chart`, an empty impact list.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_gate():
    spec = importlib.util.spec_from_file_location(
        "verify_gochar_table_offline_under_test",
        ROOT / "scripts" / "verify_gochar_table.py")
    gate = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = gate
    spec.loader.exec_module(gate)
    return gate


def test_gate_3_never_touches_the_geocoder(monkeypatch):
    from astro_ai import chart

    seen: list = []

    def raiser(place):
        seen.append(place)
        raise AssertionError(f"gate 3 geocoded {place!r} over the network")

    monkeypatch.setattr(chart, "geocode_place", raiser)
    gate = _load_gate()

    fails = gate.gate_3_lookup_is_keyed_from_the_moon(gate.parse_doc_table())

    assert fails == []
    assert seen == []
    # geocode_place is lru_cached in production: a leaked pin would answer
    # every later caller, so the gate must hand back what it replaced.
    assert chart.geocode_place is raiser


def test_a_chart_that_cannot_be_built_is_a_failure_not_a_skip(monkeypatch):
    gate = _load_gate()

    def boom(date, time, city):
        raise RuntimeError("no chart for you")

    monkeypatch.setattr(gate, "_pinned_chart", boom)
    fails = gate.gate_3_lookup_is_keyed_from_the_moon(gate.parse_doc_table())

    assert fails
    assert any("RuntimeError: no chart for you" in f for f in fails)


def test_zero_lines_checked_fails_the_gate(monkeypatch):
    gate = _load_gate()
    monkeypatch.setattr(gate, "compute_gochar_impacts", lambda c: [])

    fails = gate.gate_3_lookup_is_keyed_from_the_moon(gate.parse_doc_table())

    assert any("0 gochar lines" in f for f in fails)
