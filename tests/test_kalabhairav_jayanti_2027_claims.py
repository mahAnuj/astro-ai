"""#2048 slice 38: /learn/kalabhairav-jayanti-2027/ states one date, a source, the Ashtami window in words, which day the Ashtami
belongs to and nothing else.

THIS FILE IS THE SPEC the template (templates/learn/kalabhairav-jayanti-2027.html) and hero
(static/learn/kalabhairav-jayanti-2027/hero.svg) are written to; they did not exist when it landed, so every test that renders the
page, reads the template, the hero, the sitemap or the og card is RED until the frontend dispatch lands (expected, stated in the
commit). The registry-only tests are green on their own. Cloned from tests/test_kartika_purnima_2027_claims.py, self-contained,
prefix test_kb_.

PAGE CONTRACT (the frontend implements this; one sentence per physical line; a curly or straight apostrophe both pass).
Path templates/learn/kalabhairav-jayanti-2027.html, first line `{# lastmod: 2026-12-28 #}`, extends learn_article_base.html, block
article_body. Order:
 1. callout-insight "In short": "Kalabhairav Jayanti 2027 is on Saturday, 20 November 2027 (Drik Panchang, New Delhi)", the Krishna
    Ashtami (eighth tithi of the waning fortnight); says the page gives the date, how it is reckoned and which day the Ashtami
    belongs to; a second sentence says it gives no clock time, no window for any rite and no custom.
 2. callout-tip "Sunrise in YOUR city" (the Kartika Purnima callout verbatim; links /panchang).
 3. H2 "The date, and where it comes from": "Kalabhairav Jayanti is on Saturday, 20 November 2027 (Drik Panchang, New Delhi)" (links
    /festivals); "Drik Panchang prints the day against Margashirsha Krishna Ashtami, which almanacs that end the month at the new
    moon call Kartika Krishna Ashtami: the same night under two month names."; "The Drik Panchang reading was recorded 2026-11-21;
    the tithi times below are computed here." Then "We cite no source for the customs of this day, so this page gives none." (#2294
    removed the sentence naming Bhairava as a fierce form of Shiva: 0 hits in knowledge/*.md, so no held source says who the day is for.)
 4. H2 "How the date is reckoned": the Ashtami is the eighth tithi of the waning fortnight, a tithi is the Moon-Sun longitude
    difference changing by exactly 12 degrees; "the tithi at Saturday's sunrise is Saptami, at Sunday's sunrise it is Ashtami, and at
    Monday's sunrise it is Navami"; "This site's ephemeris reads the Ashtami as beginning on Saturday evening and ending on Sunday,
    just before sunset."; "These times are computed here with the Swiss Ephemeris, not taken from Drik Panchang; another almanac
    may differ by a few minutes."; "The date above is the day on which the Ashtami is running after sunset, which is Saturday."; "The
    Ashtami is also running at Sunday's sunrise, so an almanac that reckons by the sunrise tithi may list Sunday; this page does not
    say which reckoning a given almanac follows."
 5. callout-classic "What this page does not give": no clock time, no window for any rite, nothing on what the day is good for or
    what keeping it achieves, no story, no custom; the date is Drik's for New Delhi, the window is this site's own computation, the
    page carries 2027 only; links /festivals and "For the Purnima six days earlier, read <a href="/learn/kartika-purnima-2027/">Kartika
    Purnima 2027</a>." Nothing on muhurat, pradosh, nishita, midnight or auspiciousness.
 6. A Jinja audit comment (data only) before the first callout: the Drik reading as recorded 2026-11-21, that Drik was not re-fetched
    2026-12-27, the bisected instants, that data/ was ABSENT so every absence is against the 11 knowledge/*.md files only, a line
    "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ..." and a "FORBIDDEN" list.
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from Saturday's sunrise), ONE dark bar across only the middle
tick, y=150 h=20, no <text>, ids title-kb27 / desc-kb27; the bar's x and width are pinned to the ephemeris within 0.5 px.

Window measured (chart._tithi_at, New Delhi, 2026-12-27): Ashtami begins Sat 20 Nov 19:18 IST and ends Sun 21 Nov 17:21 IST;
sunrises 06:46 / 06:47 / 06:47 on 19 / 20 / 21 Nov; tithi at sunrise Shashthi... see the table test; sunset 21 Nov 17:25 (Navami
already). NO clock time is printed: "Saturday evening" and "just before sunset" are pinned as inequalities.

Corpus: knowledge/*.md has 0 hits for Kalabhairav, Bhairava, Ujjain, Varanasi (term absent, not the concept). `data/` was ABSENT on
this runner. The date is Drik Panchang's (recorded 2026-11-21; not re-fetched 2026-12-27, Drik 404).
"""
from __future__ import annotations

import html as _html
import json
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "kalabhairav-jayanti-2027"
REG = "kalabhairav-jayanti"
NAME = "Kalabhairav Jayanti"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_KARTIKA_SENTENCE = ('For the Purnima six days earlier, read <a href="/learn/kartika-purnima-2027/">Kartika Purnima 2027</a>.')
_SENTENCE_2133 = "the waxing fortnight carries the same month name under both counts"

BANNED = re.compile(
    r"smarta|smartha|vaishnava|temple|ujjain|varanasi|vigil|\blamps?\b|flower|ashtakam|\bfast(ing|s)?\b|\bvrat|\bpuja|worship|devotee"
    r"|pradosh|nishita|midnight|muhurat|auspicious|benefit|\bmerit|\bvow|charity|abujha|panchak|new work|protect|\d:\d\d"
    r"|\b\d{1,2}\s*(am|pm)\b|2028|nakshatra|viddha|kshaya|vriddhi",
    re.IGNORECASE,
)


def _kb() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == REG).dates[2027])


def _day(d: date) -> str:
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(h: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))


def _norm(s: str) -> str:
    return s.replace("’", "'")


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template() -> str:
    return re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)


def _page(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _article_element(h: str) -> str:
    start = h.index("<article")
    return h[start: h.index("</article>", start)]


def _text(client) -> str:
    return _norm(_html.unescape(_squash(_article_element(_page(client)))))


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary] + [f["q"] + " " + f["a"] for f in a.faqs])


def _tithi_idx(t: datetime) -> int:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _edge(lo: datetime, hi: datetime, below: int) -> datetime:
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Krishna Ashtami that is running after `day`'s sunset, IST, bisected on chart._tithi_at (0-based index 22)."""
    set_ = _sun(day)[1]
    assert _tithi_idx(set_) == 21 and _tithi_idx(set_ + timedelta(hours=3)) == 22  # Saptami at sunset, Ashtami by 3 hours after
    nxt = _midnight(day + timedelta(days=2))
    assert _tithi_idx(nxt) == 22 or _tithi_idx(nxt) == 23
    return _edge(set_, set_ + timedelta(hours=3), 21), _edge(_midnight(day + timedelta(days=1)), nxt, 22)


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_kb_registry_row_is_20_november_2027_and_the_ephemeris_agrees():
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == REG)
    assert row.dates[2027] == "2027-11-20" and row.observance_window == "evening, Ashtami running after sunset"
    assert [_kb().strftime("%A"), (_kb() - timedelta(days=1)).strftime("%A"), (_kb() + timedelta(days=1)).strftime("%A")] == \
        ["Saturday", "Friday", "Sunday"]
    start, end = _bounds(_kb())
    assert start.date() == _kb() and end.date() == _kb() + timedelta(days=1)


def test_kb_the_date_is_the_ashtami_after_sunset_not_the_sunrise_ashtami():
    # Saturday: Saptami at sunrise and sunset, Ashtami from the evening. Sunday: Ashtami at sunrise, Navami by sunset.
    sat, sun = _kb(), _kb() + timedelta(days=1)
    assert [_tithi_idx(_sun(sat)[0]), _tithi_idx(_sun(sat)[1])] == [21, 21]
    assert [_tithi_idx(_sun(sun)[0]), _tithi_idx(_sun(sun)[1])] == [22, 23]
    assert _tithi_idx(_midnight(sun)) == 22  # running just after Saturday's midnight; the page prints no midnight claim


def test_kb_the_sunrise_table_and_the_window_inequalities():
    fri, sat, sun, mon = (_kb() + timedelta(days=i) for i in (-1, 0, 1, 2))
    assert [_tithi_idx(_sun(d)[0]) for d in (sat, sun, mon)] == [21, 22, 23] or _tithi_idx(_sun(mon)[0]) == 23
    start, end = _bounds(_kb())
    assert _sun(sat)[1] < start < _midnight(sun)  # "Saturday evening": after sunset, before midnight
    assert _noon(sun) < end < _sun(sun)[1]  # "just before sunset" on Sunday
    assert (_sun(sun)[1] - end).total_seconds() < 15 * 60


def test_kb_the_exact_instants_are_pinned_once_within_three_minutes():
    start, end = _bounds(_kb())
    for got, want in ((start, datetime(2027, 11, 20, 19, 18, tzinfo=_IST)), (end, datetime(2027, 11, 21, 17, 21, tzinfo=_IST))):
        assert abs((got - want).total_seconds()) <= 180, (got, want)


def test_kb_the_registry_entry_hygiene():
    a = _article()
    assert a.title == "Kalabhairav Jayanti 2027: Date and Which Day It Is"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.related == ("kartika-purnima-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "vivah-panchami-2027")
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert "20 November" in a.seo_title and "20 November" in a.seo_description
    assert 3 <= len(a.faqs) <= 4
    assert _day(_kb()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) November\b", reg)) <= {"20"}
    assert not re.search(r"\d{1,2}:\d{2}", reg)
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2026", "2027"} and reg.count("2026") == 1 and "recorded 2026-11-21" in reg
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)


def test_kb_faqs_state_the_date_the_which_day_answer_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Saturday, 20 November 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Margashirsha Krishna Ashtami" in faqs[0]["a"] and "Kartika Krishna Ashtami" in faqs[0]["a"]
    assert faqs[1]["a"].startswith("Saturday")
    assert "begins on Saturday evening and ends on Sunday, just before sunset (computed here with the Swiss Ephemeris, not taken " \
        "from Drik Panchang)" in faqs[1]["a"]
    assert "does not say which reckoning a given almanac follows" in faqs[1]["a"]
    assert faqs[2]["q"] == "What does this page not give?"
    assert "no clock time" in faqs[2]["a"].lower() and "no custom" in faqs[2]["a"].lower() and "no source" in faqs[2]["a"].lower()


def test_kb_no_other_slug_has_this_prefix_and_the_festivals_card_links_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("kalabhairav-jayanti-")] == [SLUG]
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert learn_article_for(row, _kb()).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _kb() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text


def test_kb_kartika_purnima_links_here_through_its_fourth_related_card_and_this_page_links_back():
    from astro_ai.learn_registry import ARTICLES

    kp = next(a for a in ARTICLES if a.slug == "kartika-purnima-2027")
    assert kp.related[3] == SLUG and len(kp.related) == 4
    assert "kartika-purnima-2027" in _article().related
    assert ARTICLES.index(_article()) == ARTICLES.index(kp) + 1


def test_kb_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Smarta and Vaishnava", "the Kal Bhairav temple", "Ujjain", "Varanasi", "a vigil", "a lamp", "flowers", "Ashtakam",
                "a fast", "vrat", "a puja", "worship", "devotees", "at pradosh", "nishita", "at midnight", "muhurat", "auspicious",
                "benefit", "merit", "a vow", "charity", "abujha", "Panchak", "start new work", "protects", "at 10:07", "9 am", "2028"):
        assert BANNED.search(bad), bad
    for ok in ("Drik Panchang prints the day against Margashirsha Krishna Ashtami.", "begins on Saturday evening",
               "Kalabhairav Jayanti 2027 is on Saturday, 20 November 2027 (Drik Panchang, New Delhi)", "recorded 2026-11-21"):
        assert not BANNED.search(ok), ok
    assert _SENTENCE_2133 not in _registry_text().lower()


def test_kb_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bkalabhairav", r"\bkal bhairav", r"\bbhairava", r"\bujjain", r"\bvaranasi", r"\bashtakam"):
        assert not re.search(term, whole), term
    # Controls: the scan does find terms that ARE there.
    assert re.search(r"\bashtami\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref


# ---------------------------------------------------------------- the page (red until the frontend dispatch)

def test_kb_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_kb())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "What this page does not give",
                   "Margashirsha Krishna Ashtami", "Kartika Krishna Ashtami",
                   "We cite no source for the customs of this day, so this page gives none",
                   "changes by exactly 12 degrees",
                   "the tithi at Saturday's sunrise is Saptami, at Sunday's sunrise it is Ashtami, and at Monday's sunrise it is Navami",
                   "the day on which the Ashtami is running after sunset, which is Saturday",
                   "this page does not say which reckoning a given almanac follows"):
        assert phrase in text, phrase
    assert re.search(r'<article[^>]*speakable-body', h)


def test_kb_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    assert "This site's ephemeris reads the Ashtami as beginning on Saturday evening and ending on Sunday, just before sunset" in text
    assert "computed here with the Swiss Ephemeris, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for word in ("noon", "midday", "sunrise at", "sunset at", "tonight", "pradosh", "midnight", "nishita"):
        assert word not in text.lower(), word


def test_kb_only_this_date_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) November\b", body)) <= {"20"}  # the Sunday never gets a digit date
    assert text.count("20 November 2027") == 2
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2026", "2027"} and text.count("2026") == 1 and "recorded 2026-11-21" in text


def test_kb_the_2133_sentence_is_absent_from_the_page(client):
    text = _text(client)
    assert _SENTENCE_2133 not in text.lower()
    assert _SENTENCE_2133 in (text + " The waxing fortnight carries the same month name under both counts.").lower()


def test_kb_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _text(client)
    body = " ".join([text, _html.unescape(_visible_template())])
    stripped = body
    m = BANNED.search(stripped)
    assert not m, m and m.group(0)
    for word in ("forbidden", "prohibited", "must not", "avoid"):
        assert word not in text.lower(), word


_DEITY_EN = re.compile(r"\bbhairava\b|\bshiva\b|\bdeity\b|\bfierce\b|\bgod\b", re.I)


def test_kb_the_page_names_no_deity(client):
    """#2294: 0 hits for Bhairava in knowledge/*.md, so neither the rendered page, the visible template nor the registry entry says
    who the day is for. The title's "Kalabhairav" is not word-bounded to "bhairava" and passes. Control: the removed sentence trips
    the same pattern, so the test is not vacuous."""
    for where, body in (("page", _text(client)), ("template", _html.unescape(_visible_template())), ("registry", _registry_text())):
        assert _DEITY_EN.findall(body) == [], where
    assert {m.lower() for m in _DEITY_EN.findall("The day is observed as the day of Bhairava, a fierce form of Shiva.")} == {
        "bhairava", "fierce", "shiva"}
    assert _DEITY_EN.findall("Kalabhairav Jayanti 2027: Date and Which Day It Is") == []


def test_kb_the_page_does_not_give_section(client):
    text = _text(client).lower()
    assert "no clock time" in text and "no window for any rite" in text and "no custom" in text
    assert "what this page does not give" in text


def test_kb_links_are_the_hub_the_panchang_and_the_kartika_purnima_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/kartika-purnima-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_KARTIKA_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_kb_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-28 #}") and "2026-11-21" in src and "data/ was ABSENT" in src
    assert "not re-fetched" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Kalabhairav", "Bhairava", "Ujjain", "Varanasi"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("temple", "vigil", "pradosh", "nishita", "midnight", "muhurat", "auspicious", "2028"):
        assert word in forbidden, word
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_kb_the_date_gate_attributes_the_date_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_kb_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Kalabhairav Jayanti page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200 and "Kartika Purnima 2027" in r.text
    with pytest.raises(AssertionError):
        storage.get("x")


def test_kb_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-kb27"' in svg and 'id="desc-kb27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    start, end = _bounds(_kb())
    h0 = (start - _sun(_kb())[0]).total_seconds() / 3600
    h1 = (end - _sun(_kb())[0]).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x < 170 < x + w < 270
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_kb_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_kb_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
