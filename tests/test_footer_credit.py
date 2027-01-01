"""The footer says who built the site, in the reader's language, with one plain link (owner, 2027-01-01: "Yes, add it")."""
from __future__ import annotations

import re

import pytest


@pytest.mark.parametrize("path,said", [
    ("/", "Built by Anuj Mahajan"),
    ("/privacy", "Built by Anuj Mahajan"),
    ("/?lang=hi", "इसे अनुज महाजन ने बनाया है।"),
    ("/hi/rashifal", "इसे अनुज महाजन ने बनाया है।"),
])
def test_the_footer_credits_the_builder_once_with_a_link_to_his_site(client, path, said):
    page = client.get(path).text
    footer = page.split("<footer", 1)[1].split("</footer>", 1)[0]
    lines = [p for p in re.findall(r"<p\b[^>]*>(.*?)</p>", footer, re.S) if "anujmahajan.com" in p]
    assert [" ".join(re.sub(r"<[^>]+>", "", p).split()) for p in lines] == [said]
    assert page.count('href="https://anujmahajan.com"') == 1
