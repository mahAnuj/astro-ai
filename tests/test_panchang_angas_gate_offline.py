"""scripts/verify_panchang_angas.py must not reach the geocoder (#1987).

The gate used to build its New Delhi chart through `compute_chart(..., CITY)`,
which geocodes over Nominatim. A rate-limited third party answered a shared
runner IP with status 629 and the PR gate went red on a request no PR made. The
autouse `_offline_geocode` fixture replaces the geocoder for every test, so the
live call was invisible under pytest and fired only in the scripts/verify_*
sweep. This test installs a RECORDING RAISER in its place: a chart built outside
the gate's own pin lands here, and the recorder is asserted rather than the exit
code because Gate 5 and `main()` swallow exceptions into FAIL lines.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_gate():
    spec = importlib.util.spec_from_file_location(
        "verify_panchang_angas_offline_under_test",
        ROOT / "scripts" / "verify_panchang_angas.py")
    gate = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = gate
    spec.loader.exec_module(gate)
    return gate


def test_the_whole_gate_runs_without_touching_the_geocoder(monkeypatch, capsys):
    from astro_ai import chart

    seen: list = []

    def raiser(place):
        seen.append(place)
        raise AssertionError(f"the almanac gate geocoded {place!r} over the network")

    monkeypatch.setattr(chart, "geocode_place", raiser)
    gate = _load_gate()

    assert gate.main() == 0, capsys.readouterr().out
    assert seen == []
    # geocode_place is lru_cached in production: a leaked pin would poison
    # every later caller, so the gate must hand back what it replaced.
    assert chart.geocode_place is raiser


def test_the_almanac_coordinates_stay_put():
    """The owner's constraint on #1987: pinning must not move New Delhi. Real
    Nominatim is (28.6138954, 77.2090057); the gate's output is identical at
    these four-decimal values, and a drift here would shift every sunrise."""
    gate = _load_gate()
    assert (gate.DELHI_LAT, gate.DELHI_LON, gate.DELHI_TZ) == (28.6139, 77.2090, "Asia/Kolkata")
