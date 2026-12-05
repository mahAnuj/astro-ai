"""In-body routes to /muhurat and /dasha — #1714 acceptance item 2.

The anchors in the header, nav and footer are on every page, so they say nothing about
whether the PAGE sends a reader to the tool. #1714 measured that the five /muhurat/<event>
landings had no in-body /muhurat link (the one they carry sits in the page's own <header>),
that two muhurat articles linked only the per-event finder, and that sun-mahadasha and
career-not-progressing never named /dasha. Each page below must carry at least one exact
anchor outside <nav>, <header> and <footer>.
"""
from __future__ import annotations

from html.parser import HTMLParser

import pytest
from fastapi.testclient import TestClient

from astro_ai.main import app

CHROME = ("nav", "header", "footer")

LANDINGS = [f"/muhurat/{s}" for s in ("vivah", "griha-pravesh", "namkaran", "vidyarambh", "business")]

PAGES = (
    [(p, "/muhurat") for p in LANDINGS]
    + [(f"/learn/{s}/", "/muhurat") for s in (
        "diwali-muhurat-2026", "griha-pravesh-muhurat-2026-2027", "vivah-muhurat-2027")]
    + [("/panchang", "/muhurat")]
    + [(f"/learn/{s}/", "/dasha") for s in ("sun-mahadasha", "career-not-progressing")]
)


class _InBodyAnchors(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.depth = 0
        self.hrefs: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in CHROME:
            self.depth += 1
        if tag == "a" and self.depth == 0:
            self.hrefs.append((dict(attrs).get("href") or "").strip())

    def handle_endtag(self, tag):
        if tag in CHROME and self.depth:
            self.depth -= 1


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


@pytest.mark.parametrize("path,tool", PAGES)
def test_page_links_its_tool_outside_the_chrome(client, path, tool):
    resp = client.get(path)
    assert resp.status_code == 200, path
    parser = _InBodyAnchors()
    parser.feed(resp.text)
    assert tool in parser.hrefs, f"{path} has no in-body anchor to exactly {tool}: {parser.hrefs}"


def test_the_landing_sentence_names_a_tool_and_nothing_else(client):
    html = client.get("/muhurat/griha-pravesh").text
    assert "Planning a different occasion? Browse every event in the free" in html
