"""Tool-page titles stay inside the 60-char SERP window, keyword first (#1979).

Defect this guards: `/`, `/dasha`, `/manglik-check` and `/panchang` carried
titles of 74-89 characters, so Google cut them mid-phrase on a page whose
sitemap entry is a tool a visitor lands on cold. Only these four were
shortened; ranking pages (/numerology, /kundli, /sade-sati-check) were left
alone on purpose -- title edits on them scored MISS three times -- so this
test must not be widened to them without that history in view.

The length is read off the RENDERED <title>, never a template string, so the
Manglik suffix and the `{{ today_pretty }}` interpolation are counted too.
"""
from __future__ import annotations

import html as _html
import re

import pytest

LIMIT = 60

# (path, the primary keyword the title must open with). The home page opens with
# the brand, which is accepted: it is the one page where the brand is the query.
CASES = [
    ("/", "Shubh Bhagya"),
    ("/dasha", "Free Vimshottari Dasha"),
    ("/manglik-check", "Free Manglik Dosh"),
    ("/panchang", "Today's Panchang"),
]


def _title(client, path: str) -> str:
    resp = client.get(path)
    assert resp.status_code == 200, f"{path} returned {resp.status_code}"
    m = re.search(r"<title>(.*?)</title>", resp.text, re.S)
    assert m, f"{path}: no <title>"
    return _html.unescape(m.group(1)).strip()


@pytest.mark.parametrize("path,keyword", CASES)
def test_tool_title_fits_the_serp_window_and_leads_with_its_keyword(client, path, keyword):
    title = _title(client, path)
    assert len(title) <= LIMIT, f"{path}: {len(title)} chars: {title!r}"
    assert title.startswith(keyword), f"{path}: {title!r}"


def test_a_dated_panchang_keeps_its_own_title(client):
    # /panchang/<iso> is pinned at <=70 chars by test_panchang_dated_snippet.py and
    # was deliberately not shortened here; the today-branch edit must not leak into it.
    title = _title(client, "/panchang/2030-12-02")
    assert title.startswith("Panchang 2 December 2030 — Tithi, Nakshatra, Rahu Kaal (")
    assert "Today's" not in title
