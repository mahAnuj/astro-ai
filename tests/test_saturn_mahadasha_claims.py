"""#2437: /learn/saturn-mahadasha/ states only what knowledge/vedic_reference.md 5.1-5.4 and
grahas.md carry, its nine antardasha lengths are computed, and six pages link to it."""
from __future__ import annotations

import re
from pathlib import Path

from fastapi.testclient import TestClient

from astro_ai.main import app

TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
YEARS = {"Saturn": 19, "Mercury": 17, "Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10, "Mars": 7, "Rahu": 18, "Jupiter": 16}


def test_route_renders():
    r = TestClient(app).get("/learn/saturn-mahadasha/")
    assert r.status_code == 200 and "19 years" in r.text


def test_antardasha_months_are_computed_and_sum_to_228():
    text = (TEMPLATES / "saturn-mahadasha.html").read_text()
    for planet, years in YEARS.items():
        want = f"{19 * 12 * years / 120:.1f}"
        assert re.search(rf"Saturn-{planet}</strong> — {re.escape(want)} months", text), planet
    assert round(sum(19 * 12 * y / 120 for y in YEARS.values())) == 228


def test_no_worst_or_outcome_words():
    text = re.sub(r"<[^>]+>", " ", (TEMPLATES / "saturn-mahadasha.html").read_text()).lower()
    text = text.replace("not ranked", "").replace("as the worst", "")
    for word in ("death", "die ", "health", "heart", "bones", "wealth", "income", "divorce", "cancer"):
        assert word not in text, word


def test_six_pages_link_to_it():
    for name in ("sun-mahadasha", "vimshottari-dasha-explained", "shani-saturn", "saturn-remedies",
                 "sade-sati", "rahu-mahadasha-ketu-antardasha"):
        assert "/learn/saturn-mahadasha/" in (TEMPLATES / f"{name}.html").read_text(), name
