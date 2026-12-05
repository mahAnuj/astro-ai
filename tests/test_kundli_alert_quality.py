"""#967 item 1 -- the `kundli_generated` owner alert carries the verdict on the reading.

The owner reads the alert the moment a Kundli is generated, so a reading that
broke natal.txt's own rules is visible then, not in a weekly rate. The line is
counts and kind names only: never a matched term, the seeker's name or any prose
(the alert is documented PII-free, #255). A Hindi reading is `not rated`, the same
rule as `profiling.natal_quality`'s `hindi_excluded`; a checker that raised prints
`unchecked`. Neither the checker nor the formatter may break the page.
"""
from __future__ import annotations

import re

import pytest

NAME = "Zorbaxy Quillfeather"
FILLER = "The chart favours patient, deliberate work this season. "

# One sentence per rule kind in reading_quality._RULES, each hit exactly once.
# The matched TERMS (second column) must never appear in an alert.
_ONE_HIT = {
    "planet": "Saturn", "sign": "Aries", "house_number": "7th house",
    "decimal_age": "34.5", "classical_text": "Phaladeepika",
    "banned_word": "navigate", "forbidden_phrase": "gochar",
}
_SEGMENT = re.compile(
    r"pass|fail|not rated|unchecked|\d+ sections|[\d,]+ words|[a-z ]+=\d+")


def _plain_body(_n: int = 0) -> str:
    return "## Personality\n" + FILLER * 10 + "\n\n## Career\n" + FILLER * 10 + "\n"


def _banned_body(_n: int = 0) -> str:
    # 3 planets, 1 house number, 2 banned words; the seeker's name is in the text.
    return ("## Personality\n" + FILLER * 5
            + "Saturn, Mars and Venus shape this. The 7th house matters. "
              "Navigate and unlock it, " + NAME + ".\n\n## Career\n" + FILLER * 5)


@pytest.fixture
def alerts(monkeypatch):
    from astro_ai import notify

    sent: list[str] = []
    monkeypatch.setattr(notify, "notify", lambda text, *, dedup_key="": sent.append(text))
    return sent


def _quality_lines(alerts) -> list[str]:
    assert len(alerts) == 1, alerts
    return [ln for ln in alerts[0].splitlines() if "QUALITY" in ln]


def _segments(line: str) -> list[str]:
    return line.split("QUALITY ", 1)[1].split(" · ")


def test_the_alert_carries_the_verdict_of_the_fresh_reading(
        client, saved_chart, stub_llm, alerts):
    stub_llm(_banned_body)
    saved_chart(name=NAME)
    assert client.get("/kundli").status_code == 200

    (line,) = _quality_lines(alerts)
    segs = _segments(line)
    assert segs[0] == "fail" and "2 sections" in segs, line
    assert "planet=3" in segs and "house number=1" in segs, line
    assert "banned word=2" in segs, line


def test_the_alert_is_a_closed_vocabulary_of_counts_and_kind_names(
        client, saved_chart, stub_llm, alerts):
    stub_llm(_banned_body)
    saved_chart(name=NAME)
    assert client.get("/kundli").status_code == 200

    (line,) = _quality_lines(alerts)
    for seg in _segments(line):
        assert _SEGMENT.fullmatch(seg), f"{seg!r} is outside the closed vocabulary: {line}"
    for term in ("Saturn", "Mars", "Venus", "7th", "Navigate", "unlock", "Zorbaxy",
                 "Quillfeather", "patient, deliberate"):
        assert term not in alerts[0], f"{term!r} reached the alert:\n{alerts[0]}"


def test_every_rule_kind_renders_as_a_name_and_a_count():
    """Iterates the checker's own rules, so a kind added there is covered here."""
    from astro_ai import notify, reading_quality

    kinds = [k for k, _ in reading_quality._RULES]
    assert set(kinds) == set(_ONE_HIT), "a rule kind has no sentence in _ONE_HIT"
    for kind in kinds:
        text = "## A\n" + _ONE_HIT[kind] + " " + FILLER
        verdict = reading_quality.check_natal_reading(text, n_sections=1)
        banned = reading_quality.banned_by_kind(verdict)
        assert banned.get(kind) == 1, (kind, banned)
        line = notify._quality_line("en", {
            "q_ok": verdict["ok"], "q_sections": 1, "q_banned": banned,
            "q_words": verdict["words"], "q_manglik": False})
        assert f"{kind.replace('_', ' ')}=1" in line, line
        assert "_" not in line, line
        for seg in line.split("QUALITY ", 1)[1].split(" · "):
            assert _SEGMENT.fullmatch(seg), (kind, seg, line)
        assert _ONE_HIT[kind] not in line, line


def test_a_passing_reading_prints_pass_sections_and_words_only():
    from astro_ai import notify

    line = notify._quality_line("en", {
        "q_ok": True, "q_sections": 7, "q_banned": {}, "q_words": 1012, "q_manglik": True})
    assert line == "🧪 QUALITY pass · 7 sections · 1,012 words"


@pytest.mark.parametrize("mode", ["fail", "hindi", "unchecked"])
def test_exactly_one_quality_line_per_alert(
        client, saved_chart, stub_llm, alerts, monkeypatch, mode):
    from astro_ai.routes import kundli as kundli_routes

    stub_llm(_banned_body if mode == "fail" else _plain_body)
    if mode == "unchecked":
        def _boom(*a, **kw):
            raise RuntimeError("checker on fire")
        monkeypatch.setattr(kundli_routes, "check_natal_reading", _boom)
    saved_chart(name=NAME)
    assert client.get("/kundli?lang=hi" if mode == "hindi" else "/kundli").status_code == 200
    assert len(_quality_lines(alerts)) == 1, alerts


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_a_hindi_alert_is_not_rated_and_agrees_with_the_weekly_rate(
        client, saved_chart, stub_llm, alerts, lang):
    from astro_ai import profiling

    stub_llm(_banned_body)
    saved_chart(name=NAME)
    assert client.get(f"/kundli?lang={lang}").status_code == 200
    (line,) = _quality_lines(alerts)

    # The weekly rate's own verdict on an event of this language.
    rate = profiling.natal_quality([{
        "ts": "2026-12-01T00:00:00+00:00",
        "data": {"lang": lang, "model": "m", "q_ok": False, "q_sections": 2,
                 "q_banned": {}, "q_words": 1}}])
    assert ("not rated" in line) == (rate["hindi_excluded"] == 1), (line, rate)
    if lang == "hi":
        assert "not rated · 2 sections" in line and "words" not in line, line
    else:
        assert "not rated" not in line, line


def test_a_raising_checker_still_alerts_and_the_page_still_renders(
        client, saved_chart, stub_llm, alerts, monkeypatch):
    from astro_ai.routes import kundli as kundli_routes

    def _boom(*a, **kw):
        raise RuntimeError("checker on fire")

    monkeypatch.setattr(kundli_routes, "check_natal_reading", _boom)
    stub_llm(_plain_body)
    saved_chart(name=NAME)
    resp = client.get("/kundli")
    assert resp.status_code == 200
    assert _quality_lines(alerts) == ["🧪 QUALITY unchecked"], alerts


def test_a_malformed_verdict_renders_unchecked_and_never_raises():
    from astro_ai import notify

    for bad in ({"q_ok": "yes", "q_sections": None, "q_banned": ["x"], "q_words": "n"},
                {"q_ok": True, "q_sections": None, "q_banned": ["x"], "q_words": "n"},
                {"q_ok": True, "q_sections": 7, "q_banned": {}, "q_words": None},
                {}, None):
        assert notify._quality_line("en", bad) == "🧪 QUALITY unchecked", bad


def test_a_zero_or_boolean_count_is_not_printed():
    from astro_ai import notify

    line = notify._quality_line("en", {
        "q_ok": True, "q_sections": 7, "q_words": 900,
        "q_banned": {"planet": 0, "sign": True, "house_number": -2, "decimal_age": 1}})
    assert "planet" not in line and "sign" not in line and "house" not in line, line
    assert line.endswith("decimal age=1"), line
