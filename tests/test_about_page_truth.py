"""/about says who runs the site and names only books the site holds (owner, 2027-01-01: "Yes, with my name").

It credited "a small editorial team" that does not exist and called BPHS, a book the site has never held, its largest
source. The home page and the footer said "classical sources" in both languages.
"""
from __future__ import annotations

import html
import importlib.util
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NOT_HELD = ("Brihat Parashara Hora Shastra", "BPHS", "Phaladeepika", "Jataka Parijata", "Brihat Jataka", "Saravali",
            "Uttara Kalamrita", "K.N. Rao", "Harness")


def _words(page: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split()).replace(" ,", ",")


def _main(page: str) -> str:
    return page.split("<main", 1)[1].split("</main>", 1)[0]


def _held_titles() -> set[str]:
    spec = importlib.util.spec_from_file_location("fetch_corpus_for_about", ROOT / "scripts" / "fetch_corpus.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    titles = {re.sub(r" \(.*\)$", "", b.title) for b in mod.BOOKS}
    # Held outside that list: the matching rules' own source, with its path in data/.
    matching = (ROOT / "src/astro_ai/knowledge/matching.md").read_text(encoding="utf-8")
    assert "Held at\n`data/matching/muhurta-chintamani" in matching
    return titles | {"Muhurta Chintamani"}


def test_about_names_who_runs_the_site_and_claims_no_team(client):
    text = _words(_main(client.get("/about").text))
    assert "Shubh Bhagya is built and run by Anuj Mahajan, a software engineer." in text
    assert "AI writes most of the readings" in text and "No astrologer has reviewed them yet." in text
    assert "It is not a separate team." in text
    for gone in ("editorial team", "content team", "study in classical Sanskrit", "source-cited", "The people behind"):
        assert gone.lower() not in text.lower(), gone


def test_every_book_about_lists_is_one_the_site_holds(client):
    listed = re.search(r"<ul data-books-we-hold[^>]*>(.*?)</ul>", client.get("/about").text, re.S).group(1)
    books = [_words(b) for b in re.findall(r"<strong>(.*?)</strong>", listed, re.S)]
    assert len(books) == 9 and set(books) <= _held_titles(), set(books) - _held_titles()


def test_a_book_the_site_does_not_hold_is_named_only_where_about_says_so(client):
    page = client.get("/about").text
    paras = [_words(p) for p in re.findall(r"<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>", _main(page), re.S)]
    naming = [p for p in paras if any(b in p for b in NOT_HELD)]
    assert len(naming) == 1 and "We do not hold Brihat Parashara Hora Shastra" in naming[0], naming
    assert "classical source" not in page.split("<main", 1)[0].lower()   # title, description and structured data


@pytest.mark.parametrize("path,home,footer", [
    ("/?lang=en", "Rules mainly from Jyotish textbooks", "We name our source books"),
    ("/?lang=hi", "नियम मुख्यतः ज्योतिष की पाठ्यपुस्तकों से", "हम अपनी स्रोत पुस्तकों के नाम बताते हैं"),
])
def test_home_and_footer_match_about_in_both_languages(client, path, home, footer):
    page = client.get(path).text
    chip = re.findall(r'<a href="/about" class="hover:text-bhagya-turmeric">(.*?)</a', page, re.S)
    assert [_words(c) for c in chip] == [home]
    assert footer in _words(page.split("<footer", 1)[1])
    assert "classical sources" not in _words(page).lower() and "शास्त्रीय स्रोतों" not in page
