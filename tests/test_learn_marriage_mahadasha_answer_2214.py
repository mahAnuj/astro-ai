"""#2214: marriage-mahadasha-timing answers "which Mahadasha is best for marriage" above the framing."""
from __future__ import annotations

import re

_HEADING = "Which Mahadasha is best for marriage?"
_FRAMING = "Mahadasha is the phase, Antardasha is the event"


def _text(client, path: str) -> str:
    r = client.get(path)
    assert r.status_code == 200
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", r.text))


def test_marriage_mahadasha_timing_answers_which_mahadasha_is_best_before_the_framing(client):
    path = "/learn/marriage-mahadasha-timing/"
    r = client.get(path)
    assert r.status_code == 200
    html = r.text
    start = html.index(f"<h2>{_HEADING}</h2>")
    assert start < html.index(_FRAMING)
    end = html.index("<h2", start + 1)
    raw = html[start:end]
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw))
    for needle in (
        "Venus Mahadasha, at 20 years, is the strongest marriage-trigger period",
        "Narasimha Rao",
        "the other common convention reads Jupiter Mahadasha (16 years) for women",
        "7th lord",
        "the Antardasha times it",
    ):
        assert needle in text, needle
    assert 'href="/dasha"' in raw
    assert "80%" not in _text(client, path)
