"""scripts/verify_learn_article_dates.py knows "sunrise reckoning places the Purnima" (#2048, /learn/sharad-purnima-2027).

The page prints two days for Sharad Purnima: Drik Panchang's (Thursday 14 October 2027, the registry's sharad-purnima
row, "Kojagara Puja / Sharad Purnima") and THIS SITE's own sunrise-tithi day at New Delhi (Friday 15 October 2027). The
second has no registry row, so in a strict article Gates 3 and 4 would refuse it and a suppression list is forbidden. The
gate resolves it with a ComputedSource: the first day in registry-1 .. registry+1 whose New Delhi tithi at sunrise is
Purnima (0-based index 14). This is the site's own rule, NOT a Drik rule; the registry row stays Drik's and still wins
its names.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_learn_article_dates_sunrise_purnima", ROOT / "scripts" / "verify_learn_article_dates.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_learn_article_dates_sunrise_purnima"] = gate
_spec.loader.exec_module(gate)

_KEY = "sunrise reckoning places the purnima"
_PAGE = "sharad-purnima-2027.html"
_DRIK_LINE = ("<p>Drik Panchang (New Delhi) lists Sharad Purnima on "
              "<strong>Thursday, 14 October 2027</strong>.</p>")
_SITE_LINE = ("<p>This site&rsquo;s sunrise reckoning places the Purnima tithi on "
              "<strong>Friday, 15 October 2027</strong>, in New Delhi.</p>")


def _squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).lower()


def _claims_for(tmp_path, monkeypatch, *lines):
    (tmp_path / _PAGE).write_text("\n".join(lines) + "\n", encoding="utf-8")
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)
    return gate.collect_claims()[0]


def test_the_date_gate_resolves_the_sunrise_tithi_purnima_day():
    src = gate.SOURCES[_KEY]
    assert src.kind == "computed"
    assert src.date_for(2026) == date(2026, 10, 26)
    assert src.date_for(2027) == date(2027, 10, 15) and src.date_for(2027).strftime("%A") == "Friday"
    assert src.date_for(2028) == date(2028, 10, 3)
    assert tuple(gate.festival_registry.DATA_YEARS) == (2026, 2027, 2028)


def test_the_resolved_day_is_the_one_whose_sunrise_tithi_is_purnima_computed_independently():
    # Reckoned here from the ephemeris, not from the resolver: Purnima at sunrise on the resolved day, and on
    # none of the earlier days of the registry-1 .. registry+1 window.
    from astro_ai import lunar_dates
    for year in (2026, 2027, 2028):
        reg = date.fromisoformat(gate.SOURCES["sharad purnima"].date_for(year).isoformat())
        got = gate.SOURCES[_KEY].date_for(year)
        assert got is not None and lunar_dates._tithi_index_at_sunrise(got) == 14, year
        for offset in (-1, 0, 1):
            day = reg + timedelta(days=offset)
            if day < got:
                assert lunar_dates._tithi_index_at_sunrise(day) != 14, (year, day)


def test_the_purnima_resolver_answers_none_outside_the_registry_years_and_never_raises():
    src = gate.SOURCES[_KEY]
    for year in (2025, 2029, 1900, 0):
        assert src.date_for(year) is None, year
    assert gate._sunrise_purnima_resolver(2029) is None
    assert gate._sunrise_purnima_resolver(0) is None


def test_the_purnima_sunrise_day_is_not_drik_s_registry_day_and_the_registry_still_wins_its_own_names():
    reg = gate.SOURCES["sharad purnima"]
    assert reg.kind == "registry" and reg.date_for(2027) == date(2027, 10, 14)
    for year in (2026, 2027, 2028):
        assert gate.SOURCES[_KEY].date_for(year) == reg.date_for(year) + timedelta(days=1), year


def test_the_key_is_registered_once_and_collides_with_no_other_phrase():
    keys = [k for k in gate.SOURCES if _KEY in k or k in _KEY]
    assert keys == [_KEY], keys
    assert "sunrise reckoning places the amavasya" in gate.SOURCES
    assert gate.SOURCES["sunrise reckoning places the amavasya"] is not gate.SOURCES[_KEY]


def test_the_purnima_source_passes_preflight():
    # Preflight A needs every computed source to answer for every DATA year.
    assert not [p for p in gate.preflight() if "sunrise" in p.lower()]
    assert not gate.preflight()


def test_no_other_page_carries_the_purnima_phrase():
    learn = ROOT / "src" / "astro_ai" / "templates" / "learn"
    hits = {p.name for p in learn.glob("*.html") if _KEY in _squash(gate.plain_text(p.read_text(encoding="utf-8")))}
    assert hits <= {_PAGE}, hits


def test_a_synthetic_purnima_page_attributes_each_day_to_its_own_source_and_passes_gates_1_to_3(tmp_path, monkeypatch):
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, _SITE_LINE)
    assert len(claims) == 2
    drik, site = claims
    assert drik.source.kind == "registry" and drik.day == date(2027, 10, 14)
    assert site.source.kind == "computed" and site.day == date(2027, 10, 15)
    assert gate.gate_1_source_agreement(claims) == []
    assert gate.gate_2_weekday_agreement(claims) == []
    assert gate.gate_3_strict_attribution(claims) == []


def test_control_purnima_moving_the_site_date_to_drik_s_day_fails_gate_1(tmp_path, monkeypatch):
    moved = _SITE_LINE.replace("Friday, 15 October", "Thursday, 14 October")
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, moved)
    assert gate.gate_1_source_agreement(claims)


def test_control_purnima_dropping_the_phrase_from_the_site_line_fails_gate_3(tmp_path, monkeypatch):
    unnamed = _SITE_LINE.replace("sunrise reckoning places the Purnima tithi", "sunrise reckoning places the full moon")
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, unnamed)
    assert gate.gate_3_strict_attribution(claims)
