"""scripts/verify_learn_article_dates.py knows "sunrise reckoning places the Chaturthi" (#2048 slice 29, /learn/karva-chauth-2027).

The page prints two days for Karva Chauth 2027: Drik Panchang's (Monday 18 October 2027, the registry's karva-chauth
row) and THIS SITE's own sunrise-tithi day at New Delhi (Tuesday 19 October 2027). The second has no registry row, so in
a strict article Gates 3 and 4 would refuse it and a suppression list is forbidden. The gate resolves it with a
ComputedSource: the first day in registry-1 .. registry+1 whose New Delhi tithi at sunrise is Krishna Chaturthi
(0-based index 18). This is the site's own rule, NOT a Drik rule; the registry row stays Drik's and still wins its names.

Unlike Sharad Purnima this is NOT a systematic offset: the sunrise day equals the registry day in 2026 (Thursday
29 October) and 2028 (Saturday 7 October) and differs, by one day, only in 2027.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_learn_article_dates_sunrise_chaturthi", ROOT / "scripts" / "verify_learn_article_dates.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_learn_article_dates_sunrise_chaturthi"] = gate
_spec.loader.exec_module(gate)

_KEY = "sunrise reckoning places the chaturthi"
_PAGE = "karva-chauth-2027.html"
_DRIK_LINE = ("<p>Drik Panchang (New Delhi) lists Karva Chauth on "
              "<strong>Monday, 18 October 2027</strong>.</p>")
_SITE_LINE = ("<p>This site&rsquo;s sunrise reckoning places the Chaturthi tithi on "
              "<strong>Tuesday, 19 October 2027</strong>, in New Delhi.</p>")
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)


def _squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).lower()


def _claims_for(tmp_path, monkeypatch, *lines):
    (tmp_path / _PAGE).write_text("\n".join(lines) + "\n", encoding="utf-8")
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)
    return gate.collect_claims()[0]


def test_the_date_gate_resolves_the_sunrise_tithi_chaturthi_day():
    src = gate.SOURCES[_KEY]
    assert src.kind == "computed"
    assert src.date_for(2026) == date(2026, 10, 29) and src.date_for(2026).strftime("%A") == "Thursday"
    assert src.date_for(2027) == date(2027, 10, 19) and src.date_for(2027).strftime("%A") == "Tuesday"
    assert src.date_for(2028) == date(2028, 10, 7) and src.date_for(2028).strftime("%A") == "Saturday"
    assert tuple(gate.festival_registry.DATA_YEARS) == (2026, 2027, 2028)


def test_the_resolved_day_is_the_krishna_chaturthi_at_sunrise_computed_independently():
    # Reckoned here from chart._tithi_at at chart._sunrise_sunset, not from the resolver: the resolved day's sunrise
    # tithi is Chaturthi of the Krishna paksha, and no earlier day of the registry-1 .. registry+1 window is.
    from astro_ai import chart
    for year in (2026, 2027, 2028):
        reg = gate.SOURCES["karva chauth"].date_for(year)
        got = gate.SOURCES[_KEY].date_for(year)
        assert got is not None, year
        for offset in (-1, 0, 1):
            day = reg + timedelta(days=offset)
            if day > got:
                continue
            rise, _set = chart._sunrise_sunset(day, *_DELHI, _IST)
            idx, name, paksha, _sig = chart._tithi_at(chart.julian_day_utc(rise))
            if day == got:
                assert (idx, name, paksha) == (18, "Chaturthi", "Krishna"), (year, day)
            else:
                assert idx != 18, (year, day)


def test_the_sunrise_day_differs_from_the_registry_day_in_2027_only():
    reg = gate.SOURCES["karva chauth"]
    assert reg.kind == "registry" and reg.date_for(2027) == date(2027, 10, 18)
    assert gate.SOURCES[_KEY].date_for(2027) == reg.date_for(2027) + timedelta(days=1)
    for year in (2026, 2028):
        assert gate.SOURCES[_KEY].date_for(year) == reg.date_for(year), year


def test_the_chaturthi_resolver_answers_none_outside_the_registry_years_and_never_raises():
    src = gate.SOURCES[_KEY]
    for year in (2025, 2029, 1900, 0):
        assert src.date_for(year) is None, year
    assert gate._sunrise_chaturthi_resolver(2029) is None
    assert gate._sunrise_chaturthi_resolver(0) is None


def test_the_key_is_registered_once_and_collides_with_no_other_phrase():
    keys = [k for k in gate.SOURCES if _KEY in k or k in _KEY]
    assert keys == [_KEY], keys
    for other in ("sunrise reckoning places the amavasya", "sunrise reckoning places the purnima"):
        assert other in gate.SOURCES
        assert gate.SOURCES[other] is not gate.SOURCES[_KEY]


def test_the_chaturthi_source_passes_preflight():
    # Preflight A needs every computed source to answer for every DATA year.
    assert not [p for p in gate.preflight() if "sunrise" in p.lower()]
    assert not gate.preflight()


def test_no_other_page_carries_the_chaturthi_phrase():
    learn = ROOT / "src" / "astro_ai" / "templates" / "learn"
    hits = {p.name for p in learn.glob("*.html") if _KEY in _squash(gate.plain_text(p.read_text(encoding="utf-8")))}
    assert hits <= {_PAGE}, hits


def test_a_synthetic_chaturthi_page_attributes_each_day_to_its_own_source_and_passes_gates_1_to_3(tmp_path, monkeypatch):
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, _SITE_LINE)
    assert len(claims) == 2
    drik, site = claims
    assert drik.source.kind == "registry" and drik.day == date(2027, 10, 18)
    assert site.source.kind == "computed" and site.day == date(2027, 10, 19)
    assert gate.gate_1_source_agreement(claims) == []
    assert gate.gate_2_weekday_agreement(claims) == []
    assert gate.gate_3_strict_attribution(claims) == []


def test_control_chaturthi_moving_the_site_date_to_drik_s_day_fails_gate_1(tmp_path, monkeypatch):
    moved = _SITE_LINE.replace("Tuesday, 19 October", "Monday, 18 October")
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, moved)
    assert gate.gate_1_source_agreement(claims)


def test_control_chaturthi_dropping_the_phrase_from_the_site_line_fails_gate_3(tmp_path, monkeypatch):
    unnamed = _SITE_LINE.replace("sunrise reckoning places the Chaturthi tithi", "sunrise reckoning places the fourth tithi")
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, unnamed)
    assert gate.gate_3_strict_attribution(claims)
