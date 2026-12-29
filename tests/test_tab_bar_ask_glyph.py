"""#1530 -- the mobile tab bar's icons are drawn lines, never text characters.

U+2753 (the Ask tab's first icon) paints as a colour emoji; U+FF1F (its first
replacement) renders as an empty box on a device with no CJK fallback font. A
plain `?` fixed that one tab. Since the redesign (2026-12-29) every tab carries
an inline SVG, so no icon depends on the phone's fonts at all. Tabs are found by
their LABEL text, never their href: with no saved chart the Ask href is
`/?needs_chart=ask` (#1177). Nothing here calls a model.
"""
from __future__ import annotations

import re

FULLWIDTH_QUESTION = chr(0xFF1F)


def _tabs(html: str) -> dict[str, str]:
    """{label: the tab's whole <a> element} in the quick navigation bar."""
    bar = html.split('aria-label="Quick navigation"', 1)[1].split("</nav>", 1)[0]
    out = {}
    for tab in re.findall(r"<a\b.*?</a>", bar, re.S):
        out[" ".join(re.sub(r"<[^>]+>", " ", tab).split())] = tab
    return out


def test_ask_tab_glyph_is_ascii_question_mark(client):
    """The name is kept: a mutation row names it. The rule is now stronger, no character at all."""
    r = client.get("/")
    assert r.status_code == 200
    assert FULLWIDTH_QUESTION not in r.text
    tabs = _tabs(r.text)
    # the label is ALL the text a tab holds, so an icon typed as a character would show up here
    assert list(tabs) == ["Today", "My chart", "Marriage", "Ask", "Learn"]
    for label, tab in tabs.items():
        svg = re.findall(r"<svg\b[^>]*>.*?</svg>", tab, re.S)
        assert len(svg) == 1 and 'aria-hidden="true"' in svg[0], label
        assert re.search(r'<path d="M[^"]{12,}"', svg[0]), f"{label}: the icon draws nothing"
