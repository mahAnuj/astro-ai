"""How the two period lords stand to each other is read from knowledge/grahas.md 11.1, in both directions (2026-12-30)."""
from __future__ import annotations

import re
from pathlib import Path

from astro_ai.dasha_facts import friendship

TABLE = (Path(__file__).resolve().parents[1] / "src/astro_ai/knowledge/grahas.md").read_text(encoding="utf-8").split(
    "### 11.1 Natural (Naisargika) friendships", 1)[1].split("### 11.2", 1)[0]


def test_every_friendship_is_the_one_in_the_source():
    rows = {m[0]: m[1:] for m in re.findall(r"^\| (\w+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", TABLE, re.M) if m[0] != "Planet"}
    assert len(rows) == 7
    for a, columns in rows.items():
        for names, word in zip(columns, ("a friend", "an enemy", "neutral")):
            for b in re.findall(r"[A-Z]\w+", names):
                assert f"{a} counts {b} {word}" in friendship(a, b) and f"{a} counts {b} {word}" in friendship(b, a)
    assert "friendly with Venus and Saturn; enemies of\nSun, Moon, Mars; neutral with others" in TABLE
    for node in ("Rahu", "Ketu"):
        for others, word in ((("Venus", "Saturn"), "friends"), (("Sun", "Moon", "Mars"), "enemies"), (("Mercury", "Jupiter"), "neutral")):
            for other in others:
                assert f"{node} and {other} are by nature {word}" in friendship(node, other) == friendship(other, node)
    assert friendship("Saturn", "Saturn") == "" and "no friendship or enmity" in friendship("Rahu", "Ketu")
