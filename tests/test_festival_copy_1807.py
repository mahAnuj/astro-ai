"""#1807 (follow-up to #1806 / #1779): raksha-bandhan's window and body, the pitru-paksha / mahalaya-amavasya
pind-daan sentences, and the Nag Panchami <-> Kaal Sarp tie stop asserting what nothing in the corpus holds.

raksha-bandhan said the tying "is done in the aparahna hours"; Drik Panchang (New Delhi, three year pages) and a
pyswisseph recompute put the date on the day Purnima prevails at SUNRISE (3 of 3), with Purnima over before
aparahna, so the window is now "sunrise, Purnima prevailing" (Gate B then demands offset 0, and gets it). Its
bhadra advice is kept only as an almanac's statement. pitru-paksha and mahalaya-amavasya stated pind daan, the
crow/cow/dog/fire portions and cloth as flat fact, plus "a debt being paid on time"; those are now labelled
practice (mahalaya-amavasya's whole body was later stripped in #2087, whose banned-phrase test is stronger
than the pins left here for pitru-paksha). The Kaal Sarp pages said Nag Panchami was "widely kept for Kaal Sarp" and called three customs "Safe
remedies"; knowledge/vedic_reference.md L651-659, L1299 and L1400 hold no source for the tie.

A phrase test: it catches only the wordings it names, not every possible rewording. The kept-custom checks stop
a row being emptied to pass the banned-phrase checks. No Hindi string changed, so none is asserted.
"""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

from astro_ai import learn_registry
from astro_ai.festival_registry import FESTIVALS

_WINDOW = "sunrise, Purnima prevailing"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = (
    Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "learn" / "kaal-sarp-dosh-remedies.html"
)

# Lowercase. Scanned over the row's observance body. mahalaya-amavasya left this table in #2087: its observance is
# now a one-line no-source statement, and the stronger bans moved to test_festival_copy_2087.
_BANNED = {
    "raksha-bandhan": ("aparahna", "traditionally avoided", "importantly"),
    "pitru-paksha": ("debt being paid", "given cloth", "where the family keeps it"),
}
# What each row must still say, so emptying it cannot pass the banned list.
_KEPT = {
    "raksha-bandhan": (
        "almanacs advise against tying", "by common practice", "aarti", "tilak", "light fast",
    ),
    "pitru-paksha": ("by the same practice", "tarpan", "kusha", "pind of rice", "none of this is mourning."),
}


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def test_raksha_bandhan_window_is_the_sunrise_rule_in_registry_and_table():
    assert _row("raksha-bandhan").observance_window == _WINDOW
    table = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"]
    assert table["raksha-bandhan"]["observance_window"] == _WINDOW


def test_each_observance_body_drops_the_unsourced_phrase():
    for slug, words in _BANNED.items():
        body = _row(slug).observance.lower()
        for word in words:
            assert word not in body, (slug, word)


def test_each_observance_body_keeps_what_it_labels():
    for slug, words in _KEPT.items():
        body = _row(slug).observance.lower()
        for word in words:
            assert word in body, (slug, word)


def test_the_changed_bodies_have_no_sentence_splice():
    for slug in _BANNED:
        body = _row(slug).observance
        assert "  " not in body, slug
        assert not re.search(r"[a-z][.;]\w", body), slug
        assert body == body.strip() and body.endswith("."), slug


def test_the_festivals_page_renders_raksha_bandhan_window_and_body(client, monkeypatch):
    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    d = date(2027, 8, 1)  # a few days before 2027-08-17, so upcoming() still lists the card
    monkeypatch.setattr(festivals_route, "reading_today", lambda: d)
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row("raksha-bandhan")
    assert any(x.slug == "raksha-bandhan" for _d, x in _fest_reg.upcoming(d))
    assert f"almanac reckoning: {_WINDOW}" in page
    assert f.observance in page


def _remedies_article():
    a = learn_registry.get_article("kaal-sarp-dosh-remedies")
    assert a is not None
    return a


def test_nag_panchami_faq_labels_the_tie_as_a_custom():
    faq = next(q for q in _remedies_article().faqs if q["q"] == "When is Nag Panchami?")
    a = faq["a"].lower()
    assert "widely kept for" not in a
    assert "we cite no source for that tie" in a
    assert "serpent-worship day" in a  # the dated fact is kept


def test_kaal_sarp_keypoint_does_not_call_the_customs_safe_remedies():
    text = learn_registry.get_article("kaal-sarp-dosh").llm_summary
    assert "Safe remedies" not in text
    assert "we cite no source that they affect it" in text
    for custom in ("Kaal Bhairava worship", "Nag Panchami observance", "ancestral tarpan"):
        assert custom in text, custom


def test_remedies_template_and_rendered_page_label_the_nag_panchami_tie(client):
    assert "widely kept for" not in _TEMPLATE.read_text(encoding="utf-8")
    r = client.get("/learn/kaal-sarp-dosh-remedies/")
    assert r.status_code == 200
    page = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", r.text)))
    assert "widely kept for" not in page
    assert (
        "the traditional annual serpent-worship day. Some people add it to Kaal Sarp remedies as a custom; "
        "we cite no source for that tie."
    ) in page
