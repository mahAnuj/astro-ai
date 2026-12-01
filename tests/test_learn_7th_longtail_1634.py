"""#1634 / #1635: the two 7th-house marriage guides answer their long-tail queries without an unhedged claim.

Held: knowledge/houses.md (7th = spouse and marriage; 12th = foreign residence and journeys abroad; Saturn in the
7th 'often stable long-term'; malefics in the 7th without cancellation), knowledge/vedic_reference.md 5.5 (the 7th
lord's dasha or antardasha is a marriage-timing period), knowledge/yogas.md (Malavya: Venus in Taurus, Libra or
Pisces in a kendra). NOT held: a per-house 7th-lord outcome, a ranking of planets for the 7th, a love-versus-arranged
rule, a spouse-profession rule, a second-marriage rule. data/ books were absent when this was written.

Every test reads the real rendered route; the FAQ hedge is checked in the JSON-LD too, because FAQPage markup is read
apart from the page. The title, seo_title, seo_description, summary, last_updated and QA fields are frozen on purpose.
"""
from __future__ import annotations

import html as _html_mod
import json
import re

LORD = "7th-lord-placement-marriage-guide"
PLANETS = "planets-in-7th-house-marriage"

H2_7TH = "7th lord in the 7th house: spouse, marriage and timing"
H2_12TH = "7th lord in the 12th house: spouse, foreign residence and expenditure"
H2_BEST = "Which planet in the 7th house is best for marriage?"
FAQ_12TH_Q = "Does 7th lord in 12th house mean foreign spouse?"
FAQ_BEST_Q = "Which planet in the 7th house is best for marriage?"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", _html_mod.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def _page(client, slug: str) -> str:
    r = client.get(f"/learn/{slug}/")
    assert r.status_code == 200
    return r.text


def _section(html: str, heading: str) -> str:
    start = html.index(f"<h2>{heading}</h2>")
    nxt = re.search(r"<h2", html[start + 5 :])
    return html[start : start + 5 + nxt.start()] if nxt else html[start:]


def _jsonld_faq(html: str) -> dict[str, str]:
    for m in re.finditer(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
        d = json.loads(m.group(1))
        if isinstance(d, dict) and d.get("@type") == "FAQPage":
            return {q["name"]: q["acceptedAnswer"]["text"] for q in d["mainEntity"]}
    raise AssertionError("no FAQPage JSON-LD")


def _article(slug: str):
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == slug)


def test_the_two_lord_h2s_carry_the_query_words_and_the_other_ten_stay_bare(client):
    html = _page(client, LORD)
    assert f"<h2>{H2_7TH}</h2>" in html
    assert f"<h2>{H2_12TH}</h2>" in html
    bare = re.findall(r"<h2>7th lord in the (\d+)(?:st|nd|rd|th) house</h2>", html)
    assert bare == [str(n) for n in (1, 2, 3, 4, 5, 6, 8, 9, 10, 11)]


def test_the_12th_lead_hedges_inside_the_lead_and_links_love_vs_arranged(client):
    sec = _section(_page(client, LORD), H2_12TH)
    lead = _plain(re.search(r"<p>.*?</p>", sec, re.S).group(0))
    assert "interpretive practice" in lead
    assert "do not set out the 7th lord house by house" in lead
    assert "commonly read" in lead
    assert 'href="/learn/love-vs-arranged-marriage-kundli/"' in sec
    low = _plain(sec).lower()
    for banned in ("profession", "divorce", "second marriage", "second-marriage"):
        assert banned not in low, banned


def test_the_12th_faq_answer_carries_the_hedge_in_html_and_json_ld(client):
    html = _page(client, LORD)
    for ans in (_plain(_article(LORD).faqs[3]["a"]), _plain(_jsonld_faq(html)[FAQ_12TH_Q])):
        assert ans.startswith("This is interpretive practice, not a rule the sources we hold state"), ans[:80]
        assert "interpretive step, not a sourced rule" in ans
        assert "Foreign spouse is the usual reading" not in ans
        assert ", yes" not in ans
    assert "Foreign spouse is the usual reading" not in html


def test_the_bedroom_pleasures_clause_is_hedged_in_the_faq():
    ans = next(f["a"] for f in _article(LORD).faqs if f["q"] == FAQ_12TH_Q)
    tail = ans.split("'bedroom pleasures'", 1)[1].split("The 'foreign spouse' reading", 1)[0]
    assert "interpretive step, not a sourced rule" in tail


def test_the_7th_house_lead_says_the_sources_do_not_read_how_you_meet_your_spouse(client):
    sec = _section(_page(client, LORD), H2_7TH)
    lead = _plain(re.search(r"<p>.*?</p>", sec, re.S).group(0))
    assert "do not read how you meet your spouse" in lead
    assert "Dasha or Antardasha of the 7th lord" in lead
    # the pinned swakshetra paragraph is still there
    assert "<em>swakshetra</em>" in sec


def test_the_planets_page_gains_the_best_planet_h2_between_the_tip_and_the_empty_7th(client):
    html = _page(client, PLANETS)
    assert html.count(f"<h2>{H2_BEST}</h2>") == 1
    i = html.index(f"<h2>{H2_BEST}</h2>")
    assert html.index("Which planet sits in YOUR 7th house?") < i < html.index("<h2>If no planet is in your 7th house</h2>")


def test_the_planets_lead_says_the_sources_do_not_rank_planets_and_names_only_sourced_items(client):
    sec = _section(_page(client, PLANETS), H2_BEST)
    lead = _plain(re.search(r"<p>.*?</p>", sec, re.S).group(0))
    assert lead.startswith("The sources we work from do not rank planets for the 7th house")
    assert "Taurus, Libra or Pisces" in lead
    assert "often stable long-term" in lead
    assert "practice, not something those sources state" in lead
    low = lead.lower()
    for not_promoted in ("jupiter second", "most challenging", "second-most", "classical"):
        assert not_promoted not in low, not_promoted
    assert not re.search(r"\btexts\b", low)


def test_the_planets_faq_answer_hedges_and_keeps_saturn_out_of_the_most_challenging_list(client):
    html = _page(client, PLANETS)
    for ans in (_plain(_article(PLANETS).faqs[0]["a"]), _plain(_jsonld_faq(html)[FAQ_BEST_Q])):
        assert ans.startswith("The sources we work from do not rank planets for the 7th house; in practice"), ans[:90]
        assert "exalted in Pisces" in ans
        challenging = ans.split("most challenging single-planet placements are", 1)[1].split("—", 1)[0]
        assert "Saturn" not in challenging, challenging
        assert "often stable long-term" in ans


def test_the_flarelamps_typo_is_gone(client):
    assert "flarelamps" not in _page(client, PLANETS)


def test_the_lord_llm_summary_carries_the_practice_bullet():
    s = _article(LORD).llm_summary
    assert "Per-house 7th lord readings are practice" in s
    assert "no sourced rule for love versus arranged marriage" in s


def test_the_frozen_fields_are_unchanged():
    p, lo = _article(PLANETS), _article(LORD)
    assert p.title == "Planets in the 7th House and What They Mean for Your Marriage"
    assert p.seo_title == "Planets in 7th House: Marriage Meaning of Each Graha"
    assert p.seo_description == (
        "What Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, or Ketu in the 7th house means for your "
        "marriage — common reading with per-Ascendant shifts."
    )
    assert lo.title == "7th Lord Placement Guide: How Your Marriage Life Reads From the Ruler of Partnership"
    assert lo.seo_title == "7th Lord Placement Guide: Marriage Reading Across 12 Houses"
    assert lo.seo_description == (
        "Where your 7th lord sits — 1st through 12th — shapes your marriage. Common Vedic reading of 7th lord in "
        "every house, with softener rules and Dasha timing."
    )
    for a in (p, lo):
        assert a.last_updated == "2026-07"
        assert (a.qa_status, a.qa_date) == ("qa-passed", "2026-07-30")
    assert p.summary.startswith("The 7th house is the mirror of your Ascendant")
    assert p.summary.endswith("which parts the sources we hold support and which are interpretive practice.")
    assert lo.summary.startswith("The 7th lord is different from planets IN the 7th")
    assert lo.summary.endswith("which parts the sources we hold support and which are interpretive practice.")
    assert [f["q"] for f in lo.faqs][3] == FAQ_12TH_Q
    assert [f["q"] for f in p.faqs][0] == FAQ_BEST_Q
