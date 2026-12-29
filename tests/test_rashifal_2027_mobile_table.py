"""#1969: the 12-sign table on /rashifal/2027/planets and /hi/rashifal/2027/planets fits a phone.

At 375px the table is wider than its scroller, with Jupiter off-screen and nothing saying it scrolls.
The fix is markup only: a `md:hidden` swipe cue above the scroller, a sticky OPAQUE first column
(the Moon-sign header and the twelve row headers), and a 38rem table min-width so it fits the
624px desktop article column. No cell, date or claim changes, so the ephemeris tests in
test_rashifal_2027_claims.py and test_rashifal_2027_hi_claims.py stay the authority on content.

What this does NOT catch: it reads class strings, not pixels. It cannot see that the cream really
covers a scrolled cell or that the table really overflows at 375px; `scripts/verify_contrast.py`
and a phone-width screenshot are the checks for that. It pins the contract that makes the visual
result possible, so a re-paste of the emitter output (which prints none of these classes) turns it red.
"""
from __future__ import annotations

import re

import pytest

PAGES = ("/rashifal/2027/planets", "/hi/rashifal/2027/planets")
STICKY = "sticky left-0 bg-bhagya-white"


def _article(client, path: str) -> str:
    r = client.get(path)
    assert r.status_code == 200, (path, r.status_code)
    html = r.text
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _table_tag(article: str) -> str:
    m = re.search(r"<table\b[^>]*>", article)
    assert m, "no <table> on the hub"
    return m.group(0)


def _header_classes(article: str) -> list[tuple[str, str]]:
    """[(scope, class string)] for every `<th scope=...>` in the table, in document order."""
    table = article[article.index("<table"): article.index("</table>")]
    return re.findall(r'<th scope="(col|row)" class="([^"]*)"', table)


@pytest.mark.parametrize("path", PAGES)
def test_the_swipe_cue_sits_directly_above_the_scroller_and_is_phone_only(client, path):
    article = _article(client, path)
    cue = re.search(r'<p class="md:hidden text-\[15px\] text-bhagya-muted"[^>]*>[^<]+</p>\s*<div class="overflow-x-auto"', article)
    assert cue, "the md:hidden swipe cue is not immediately above the overflow-x-auto wrapper"
    assert article.count('<div class="overflow-x-auto"') == 1, "the hub has one table scroller"
    assert article.count("md:hidden") == 1, "exactly one phone-only cue, and it is the one above the table"
    assert "text-bhagya-muted" in cue.group(0), "the cue is muted text, never gold or saffron on the cream"


@pytest.mark.parametrize("path", PAGES)
def test_the_moon_sign_header_and_all_twelve_row_headers_are_sticky_and_opaque(client, path):
    heads = _header_classes(_article(client, path))
    rows = [c for s, c in heads if s == "row"]
    cols = [c for s, c in heads if s == "col"]
    # positive control: the parser found the whole table, so the assertions below are not vacuous
    assert len(rows) == 12 and len(cols) == 4, (len(rows), len(cols))
    sticky = [c for _, c in heads if "sticky" in c]
    assert len(sticky) == 13, f"{len(sticky)} sticky header cells, want the Moon-sign header + 12 rows"
    assert all(STICKY in c for c in sticky), [c for c in sticky if STICKY not in c]
    assert STICKY in cols[0], "the Moon-sign column header is not sticky"
    assert all(STICKY in c for c in rows), "a row header lost sticky left-0 bg-bhagya-white"
    assert not any("sticky" in c for c in cols[1:]), "only the first column sticks"


@pytest.mark.parametrize("path", PAGES)
def test_the_sticky_cells_carry_no_z_index_and_no_border_that_would_hide_or_double_the_rule(client, path):
    """The #1969 design gives the sticky cells neither a `z-10` nor a `border-r`: the cream fill and `left-0` are
    the whole mechanism, the row rule stays the `tr` border, and nothing else on the page is restacked."""
    sticky = [c for _, c in _header_classes(_article(client, path)) if "sticky" in c]
    assert len(sticky) == 13, len(sticky)  # positive control
    for c in sticky:
        assert not re.search(r"(?<![\w-])z-\d+", c), c
        assert "border-r" not in c, c


@pytest.mark.parametrize("path", PAGES)
def test_the_table_min_width_is_38rem_not_40rem(client, path):
    tag = _table_tag(_article(client, path))
    assert "min-width: 38rem" in tag, tag
    assert "40rem" not in tag, tag
