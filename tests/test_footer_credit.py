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


def test_on_a_phone_the_footer_leaves_room_for_the_bottom_bar(client):
    # The bar is fixed and 82px tall. With 1rem here its last line, the credit, stayed behind the bar at the end of the page.
    page = client.get("/").text
    assert 'id="mobile-tab-bar" class="md:hidden fixed bottom-0' in page
    rooms = re.findall(
        r"@media \(max-width: 767px\) \{\s*footer \{ padding-bottom: calc\(env\(safe-area-inset-bottom\) \+ (\d+)rem\); \}", page)
    assert [int(r) >= 5 for r in rooms] == [True]
    plain = "footer {\n    padding-bottom: calc(env(safe-area-inset-bottom) + 1rem);"
    assert page.index(plain) < page.index("footer { padding-bottom: calc(env(safe-area-inset-bottom) + ")   # the later rule wins
