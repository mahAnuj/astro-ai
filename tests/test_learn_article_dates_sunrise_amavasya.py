"""scripts/verify_learn_article_dates.py knows "sunrise reckoning places the Amavasya" (#2048, slice 27, /learn/mahalaya-amavasya-2027).

The page prints two days for the Amavasya: Drik Panchang's (Wednesday 29 September 2027, the registry's
mahalaya-amavasya row) and THIS SITE's own sunrise-tithi day at New Delhi (Thursday 30 September 2027). The second has
no registry row, so in a strict article Gates 3 and 4 would refuse it and a suppression list is forbidden. The gate
resolves it with a ComputedSource: the first day in registry-1 .. registry+1 whose New Delhi tithi at sunrise is Amavasya
(0-based index 29). This is the site's own rule, NOT a Drik rule; the registry row stays Drik's and still wins its names.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_learn_article_dates_sunrise_amavasya", ROOT / "scripts" / "verify_learn_article_dates.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_learn_article_dates_sunrise_amavasya"] = gate
_spec.loader.exec_module(gate)

_KEY = "sunrise reckoning places the amavasya"
_PAGE = "mahalaya-amavasya-2027.html"
_DRIK_LINE = ("<p>Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on "
              "<strong>Wednesday, 29 September 2027</strong>, in Ashwina, Krishna Amavasya.</p>")
_SITE_LINE = ("<p>This site&rsquo;s sunrise reckoning places the Amavasya tithi on "
              "<strong>Thursday, 30 September 2027</strong>, in New Delhi.</p>")


def _squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).lower()


def _claims_for(tmp_path, monkeypatch, *lines):
    (tmp_path / _PAGE).write_text("\n".join(lines) + "\n", encoding="utf-8")
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)
    return gate.collect_claims()[0]


def test_the_date_gate_resolves_the_sunrise_tithi_amavasya_day():
    src = gate.SOURCES[_KEY]
    assert src.kind == "computed"
    assert src.date_for(2026) == date(2026, 10, 10)
    assert src.date_for(2027) == date(2027, 9, 30) and src.date_for(2027).strftime("%A") == "Thursday"
    assert src.date_for(2028) == date(2028, 9, 18)
    assert tuple(gate.festival_registry.DATA_YEARS) == (2026, 2027, 2028)


def test_the_resolver_answers_none_outside_the_registry_years_and_never_raises():
    src = gate.SOURCES[_KEY]
    for year in (2025, 2029, 1900, 0):
        assert src.date_for(year) is None, year
    assert gate._sunrise_amavasya_resolver(2029) is None
    assert gate._sunrise_amavasya_resolver(0) is None


def test_the_sunrise_day_is_not_drik_s_registry_day_and_the_registry_still_wins_its_own_names():
    for phrase in ("sarva pitru", "mahalaya amavasya"):
        reg = gate.SOURCES[phrase]
        assert reg.kind == "registry" and reg.date_for(2027) == date(2027, 9, 29), phrase
        assert gate.SOURCES[_KEY].date_for(2027) != reg.date_for(2027), phrase


def test_the_new_source_passes_preflight():
    # Preflight A needs every computed source to answer for every DATA year.
    assert not [p for p in gate.preflight() if "sunrise" in p.lower()]
    assert not gate.preflight()


def test_no_other_page_carries_the_phrase():
    learn = ROOT / "src" / "astro_ai" / "templates" / "learn"
    hits = {p.name for p in learn.glob("*.html") if _KEY in _squash(gate.plain_text(p.read_text(encoding="utf-8")))}
    assert hits <= {_PAGE}, hits


def test_a_synthetic_page_attributes_each_day_to_its_own_source_and_passes_gates_1_to_3(tmp_path, monkeypatch):
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, _SITE_LINE)
    assert len(claims) == 2
    drik, site = claims
    assert drik.source.kind == "registry" and drik.day == date(2027, 9, 29)
    assert site.source.kind == "computed" and site.day == date(2027, 9, 30)
    assert gate.gate_1_source_agreement(claims) == []
    assert gate.gate_2_weekday_agreement(claims) == []
    assert gate.gate_3_strict_attribution(claims) == []


def test_control_swapping_the_two_dates_fails_gate_1(tmp_path, monkeypatch):
    swapped_drik = _DRIK_LINE.replace("Wednesday, 29 September", "Thursday, 30 September")
    swapped_site = _SITE_LINE.replace("Thursday, 30 September", "Wednesday, 29 September")
    claims = _claims_for(tmp_path, monkeypatch, swapped_drik, swapped_site)
    assert len(gate.gate_1_source_agreement(claims)) == 2


def test_control_dropping_the_phrase_from_the_site_line_fails_gate_3(tmp_path, monkeypatch):
    unnamed = _SITE_LINE.replace("sunrise reckoning places the Amavasya tithi", "sunrise reckoning places the new moon")
    claims = _claims_for(tmp_path, monkeypatch, _DRIK_LINE, unnamed)
    assert gate.gate_3_strict_attribution(claims)
