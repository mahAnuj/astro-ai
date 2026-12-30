"""The daily-email box at the size of the rest of the site, and whole on a short phone."""

from __future__ import annotations

import re
from pathlib import Path

BOX = (Path(__file__).resolve().parents[1] / "src/astro_ai/templates/_subscribe_modal.html").read_text(encoding="utf-8")
MARKUP = BOX.split("<script>", 1)[0]


def test_the_email_box_has_no_small_text():
    """It kept 12px and 14px text after every page around it went to 16px and up."""
    classes = re.findall(r'class="([^"]*)"', MARKUP)
    assert classes
    small = [c for c in classes if re.search(r"(?:^|\s)text-(?:xs|sm)(?:\s|$)", c)]
    small += [c for c in classes for px in re.findall(r"text-\[(\d+)px\]", c) if int(px) < 16]
    assert not small, small


def test_the_email_box_scrolls_when_the_screen_is_short():
    """Larger text makes the box taller, and "Subscribe" and "Maybe later" stand at its end."""
    card = re.search(r'<div class="(bg-bhagya-white[^"]*max-w-md[^"]*)"', MARKUP).group(1).split()
    assert {"max-h-full", "overflow-y-auto"} <= set(card), card
