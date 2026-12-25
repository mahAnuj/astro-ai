"""#2069: four top /learn pages hand the reader to a tool straight after "In short".

The pages were the highest-traffic articles whose first tool link sat after one or two
body sections (the 7th-lord and Jupiter-in-10th tips behind a "classic" callout, the
planets-in-7th tip at 16.7% of the file). The tip is MOVED, not duplicated, so the page
keeps one `callout-tip` before its first <h2>. Position in bytes cannot see nesting, so the
render is parsed. No server runs; TestClient renders the route in process.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent.parent
LEARN = ROOT / "src" / "astro_ai" / "templates" / "learn"

# Copied from tests/test_learn_tool_routes.py (tests/ is not a package, so it cannot be imported).
class _Nesting(HTMLParser):
    """Records, for the first insight callout and the first tip callout, the id of the
    element that CONTAINS each (and the tip's immediately preceding sibling)."""

    VOID = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "path"}

    def __init__(self):
        super().__init__()
        self.stack: list[tuple[str, int]] = []
        self.n = 0
        self.insight_parent = self.tip_parent = None
        self.insight_closed_before_tip = False
        # the insight callout OPENED before the tip did (an insight that appears only
        # after the tip would still leave the two "siblings", and still be wrong)
        self.insight_seen_before_tip = False
        self._insight_id = None

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        self.n += 1
        cls = dict(attrs).get("class") or ""
        parent = self.stack[-1][1] if self.stack else None
        if tag == "div" and "callout-insight" in cls.split() and self.insight_parent is None:
            self.insight_parent, self._insight_id = parent, self.n
        if tag == "div" and "callout-tip" in cls.split() and self.tip_parent is None:
            self.tip_parent = parent
            self.insight_seen_before_tip = self._insight_id is not None
            # closed iff the insight callout is no longer on the open-element stack
            self.insight_closed_before_tip = not any(i == self._insight_id for _, i in self.stack)
        self.stack.append((tag, self.n))

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        for k in range(len(self.stack) - 1, -1, -1):
            if self.stack[k][0] == tag:
                del self.stack[k:]
                break


# slug -> the tool the tip's FIRST link must reach
SLUGS = [
    ("7th-lord-placement-marriage-guide", "/kundli"),
    ("jupiter-in-10th-house-career", "/kundli"),
    ("planets-in-7th-house-marriage", "/kundli"),
    ("rahu-mahadasha-ketu-antardasha", "/dasha"),
]
TOOL_LINK = re.compile(r'href="/(?:kundli|dasha|matching)\b')


def _src(slug: str) -> str:
    return (LEARN / f"{slug}.html").read_text(encoding="utf-8")


def _tips_before_first_h2(src: str) -> list[str]:
    head = src[: src.index("<h2")]
    return re.findall(r'<div class="callout callout-tip">.*?\n</div>', head, re.S)


@pytest.mark.parametrize("slug,href", SLUGS)
def test_exactly_one_tip_precedes_the_first_h2_and_leads_with_the_tool(slug, href):
    tips = _tips_before_first_h2(_src(slug))
    assert len(tips) == 1, f"{slug}: {len(tips)} callout-tip blocks before the first <h2>"
    first_a = re.search(r'<a href="([^"]+)"', tips[0])
    assert first_a and first_a.group(1) == href, f"{slug}: first link is not {href}"
    if href != "/kundli":
        assert 'href="/kundli"' in tips[0], f"{slug}: tip must also offer /kundli"


@pytest.mark.parametrize("slug,href", SLUGS)
def test_the_first_tool_link_is_in_the_first_fifteen_percent_of_the_file(slug, href):
    src = _src(slug)
    m = TOOL_LINK.search(src)
    assert m, f"{slug}: no tool link at all"
    assert m.start() <= 0.15 * len(src), f"{slug}: first tool link at {m.start() / len(src):.1%}"


@pytest.mark.parametrize("slug,href", SLUGS)
def test_the_tip_is_the_first_tool_link_on_the_page(slug, href):
    src = _src(slug)
    tip_at = src.index('callout callout-tip')
    assert TOOL_LINK.search(src).start() > tip_at, f"{slug}: a tool link precedes the tip"


@pytest.mark.parametrize("slug,href", SLUGS)
def test_the_rendered_tip_is_a_sibling_straight_after_in_short(client, slug, href):
    """Straight after: nothing but whitespace between the insight callout's close and the tip."""
    html = client.get(f"/learn/{slug}/").text
    p = _Nesting()
    p.feed(html)
    assert p.insight_seen_before_tip and p.insight_closed_before_tip, slug
    assert p.tip_parent == p.insight_parent, f"{slug}: tip is nested, not a sibling"
    assert re.search(
        r'callout-insight">\s*<div class="callout-label">[^<]*</div>\s*<p>(?:(?!</p>).)*</p>\s*</div>'
        r'\s*<div class="callout callout-tip">',
        html,
        re.S,
    ), f"{slug}: another block sits between 'In short' and the tip"
