"""#1636: festival pages with no indexed inbound get a link on words the host already printed.

The hosts (Diwali 2027, Navratri 2027, Vivah Muhurat 2027) already name these festivals in plain words. Each name is
wrapped in an anchor to its own page, once, with the sentence's words unchanged and no date or reason added. Pattern:
tests/test_pongal_2027_claims.py::test_pg_vivah_page_links_here_once_on_words. The rows that break each pin are in
scripts/mutations/2026_12_26_1636_festival_inbound_links.py.
"""
import html as _html
import re
from pathlib import Path

import pytest

_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"

# (host slug, target slug, the words the host already printed, which are now the anchor text)
PAIRS = [
    ("diwali-2027", "dhanteras-2027", "Dhanteras"),
    ("diwali-2027", "narak-chaturdashi-2027", "Narak Chaturdashi"),
    ("diwali-2027", "govardhan-puja-2027", "Govardhan Puja"),
    ("diwali-2027", "bhai-dooj-2027", "Bhai Dooj"),
    ("navratri-2027", "mahalaya-amavasya-2027", "Mahalaya Amavasya"),
    ("vivah-muhurat-2027", "devuthani-ekadashi-2027", "Devuthani Ekadashi"),
    ("vivah-muhurat-2027", "tulsi-vivah-2027", "Tulsi Vivah"),
]

# The host sentences, as a visitor reads them (tags squashed to a space): unchanged by the links.
SENTENCES = {
    "diwali-2027": ("Dhanteras and Narak Chaturdashi come before this day, and Govardhan Puja and Bhai Dooj come after "
                    "it; this page gives no date for any of them."),
    "navratri-2027": ("Mahalaya Amavasya comes before this day, and Dussehra comes after it; this page gives no date "
                      "for either."),
}
# The vivah sentence is checked on its anchors, since the rest of it is the Abujha finder's own wording.
_VIVAH_TAIL = "Devuthani Ekadashi</a> and <a href=\"/learn/tulsi-vivah-2027/\">Tulsi Vivah</a>) as <strong>avoid</strong>"


def _squash(html: str) -> str:
    return _html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))).strip()


def _article(html: str) -> str:
    start = html.index("<article")
    return html[start:html.index("</article>", start)]


def _source(host: str) -> str:
    # Jinja comments out first: the hosts keep repro notes that name dates and are not rendered words.
    return re.sub(r"\{#.*?#\}", "", (_TEMPLATES / f"{host}.html").read_text(encoding="utf-8"), flags=re.S)


@pytest.mark.parametrize("host,target,words", PAIRS)
def test_host_links_target_once_on_its_own_name(client, host, target, words):
    href = f'href="/learn/{target}/"'
    assert _source(host).count(href) == 1
    r = client.get(f"/learn/{host}/")
    assert r.status_code == 200
    body = _article(r.text)
    assert body.count(href) == 1
    m = re.search(r'<a ' + re.escape(href) + r'>([^<]+)</a>', body)
    assert m and m.group(1) == words, "the anchor text is the festival's own name, the words the host already printed"


@pytest.mark.parametrize("host,target,words", PAIRS)
def test_target_page_is_live_and_self_canonical(client, host, target, words):
    r = client.get(f"/learn/{target}/")
    assert r.status_code == 200
    assert f'<link rel="canonical" href="https://shubhagya.com/learn/{target}/"' in r.text


@pytest.mark.parametrize("host", sorted(SENTENCES))
def test_host_sentence_words_are_unchanged_dateless_and_reasonless(client, host):
    sentence = SENTENCES[host]
    body = _squash(_article(client.get(f"/learn/{host}/").text))
    assert body.count(sentence) == 1
    assert not re.search(r"\d", sentence) and "because" not in sentence.lower()


def test_vivah_abujha_sentence_links_each_name_once_and_keeps_its_words(client):
    src = _source("vivah-muhurat-2027")
    assert src.count(_VIVAH_TAIL) == 1
    body = _squash(_article(client.get("/learn/vivah-muhurat-2027/").text))
    assert body.count("plus Basant Panchami , Devuthani Ekadashi and Tulsi Vivah ) as avoid : Panchak covers") == 1
    # Only the first plain mention is linked: the other mentions of both names stay plain words.
    for name in ("Devuthani Ekadashi", "Tulsi Vivah"):
        assert body.count(name) > 1, name
