"""Take the 2027 stories out of a rendered hub page, so the checks written for the older text read exactly that text.

The hub pages open each sign with a generated story and keep the older per-sign detail, unchanged, in a closed fold below
it (docs/decisions/2026-12-26-joined-rashi-story.md). The older tests count headings, folds and approved sentences over
the whole article; the story has its own checks in `test_rashi_story.py`. Everything the story added is marked, and this
removes the marked parts and nothing else. It is strict: a page with markers must hold twelve stories and twelve folds.
"""
from __future__ import annotations

import re

_ADDED = re.compile(r"[ \t]*<!-- rashi-story -->.*?<!-- /rashi-story -->\s*?\n", re.S)
_FOLD_OPEN = re.compile(r'[ \t]*<details class="rashi-detail mb-2">\s*<summary[^>]*>[^<]*</summary>[ \t]*\n')
_FOLD_CLOSE = re.compile(r"[ \t]*</details><!-- /rashi-detail -->[ \t]*\n")
_STORY = re.compile(r'<div class="rashi-story\b')


def strip_stories(html: str) -> str:
    if "rashi-story" not in html:
        return html
    kept = _ADDED.sub("", html)
    assert len(_STORY.findall(html)) == 12 and not _STORY.search(kept), "twelve stories, all between their markers"
    for rx in (_FOLD_OPEN, _FOLD_CLOSE):
        kept, n = rx.subn("", kept)
        assert n == 12, (n, rx.pattern)
    assert "rashi-story" not in kept and "rashi-detail" not in kept, "a story marker was left behind"
    return kept
