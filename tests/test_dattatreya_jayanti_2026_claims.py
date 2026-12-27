"""#1749 (slice 15): /learn/dattatreya-jayanti-2026/ states one date, a source, a computed Purnima window in words,
and why this site's sunrise rule does not place the day, and nothing else.

The date is NOT retyped here: Dattatreya Jayanti is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `tests/festival_dates_expected.json` and `chart._tithi_at`. The weekdays are computed. The
Purnima start and end are bisected from `chart._tithi_at` (0-based Shukla index: 12 Trayodashi, 13 Chaturdashi, 14
Purnima, 15 Krishna Pratipada). Measured 2026-12-14 (New Delhi, Lahiri): start Wednesday 2026-12-23 10:47:38 IST, end
Thursday 2026-12-24 06:58:17 IST; sunrises Tuesday 07:09:44, Wednesday 07:10:13, Thursday 07:10:41; tithi at those
sunrises 12 / 13 / 15. NO sunrise falls inside the Purnima: it ends 12m24s before Thursday's sunrise. At Dibrugarh
(27.4728, 94.9120) Thursday's sunrise is 05:57 and the tithi at it is Purnima (14); the page prints no city.

ASTRO-AUDITOR RULING 2026-12-14, CLEAR-WITH-DISCLOSURE: sentences S1-S6 are the auditor's, pinned verbatim here (the
page writes the apostrophe as a typographic one, &rsquo;, house style), and S4 and S5 carry the page. S4 stands alone in
its own <p>, with no leading connective. The page never says the sunrise rule picks Wednesday or Thursday for Delhi and
never says this site computes 23 December: the date is Drik Panchang's. NO clock time, no duration, no city, no rite,
no story, no deity detail, no guru or Jupiter claim, no meaning of Jayanti, no neighbouring festival, no year but 2026.
`lunar_dates.shukla_tithi_date(2026, "Margashirsha", 15)` also returns 2026-12-23, through a gap convention this
site has no source for; it is deliberately NOT asserted here (recorded in the decision doc).

The ban list DJ_BAN is written fresh for this page and is deliberately NOT a copy of the slice 6-14 lists (those ban
"full moon", "agree", "east", "region", "becomes" and "sleep", words the auditor's S2, S5 and S6 do not need and that
were written for other festivals). It is the auditor's FORBIDDEN list, class by class, and is never loosened: the
exact name `Dattatreya Jayanti` is removed by a counted strip, not by a regex exemption.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (section 29.1, L2106-2112), paksha
(L2118-2121), Rao Table 3 (Purnima the 15th tithi, Full Moon, L2143), the sunrise rule and a tithi spanning two
civil days (section 29.6, L2374-2389), different dates in different places (L2395-2396), amanta against purnimanta
(L2406-2419). The festival, its month and every rite are absent from knowledge/*.md (data/ absent: against
knowledge/*.md only). Drik Panchang was NOT re-read 2026-12-14 (404); the date rests on the 2026-11-21 registry
reading, the ephemeris and festival_dates_expected.json.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "dattatreya-jayanti-2026"
NAME = "Dattatreya Jayanti"
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_DIBRUGARH = (27.4728, 94.9120)

# The auditor's sentences, verbatim (typographic apostrophes, as the page renders them).
S1 = "Drik Panchang (New Delhi) prints Dattatreya Jayanti on Wednesday, 23 December 2026, against Margashirsha Purnima."
S2 = "Purnima is the 15th tithi, the full moon, and the last tithi of the waxing (Shukla) fortnight."
S3 = ("For New Delhi, this Purnima begins late on Wednesday morning, after sunrise, and ends early on Thursday "
      "morning, before sunrise. This window is computed on this site, not taken from Drik Panchang, and another "
      "almanac may differ by a few minutes.")
S4 = ("No sunrise in New Delhi falls inside this Purnima, because it begins after Wednesday’s sunrise and ends before "
      "Thursday’s, so this site’s sunrise rule does not place the day, and 23 December is Drik Panchang’s date, not "
      "one this site derives.")
S4B = "At Wednesday’s sunrise the tithi is Chaturdashi; at Thursday’s it is Pratipada of the waning fortnight."
S5 = ("A tithi begins and ends at the same instant everywhere, but the sunrise that picks its day is local, so where "
      "the sun rises early enough on Thursday to fall inside this Purnima, the sunrise rule itself gives Thursday; "
      "this page is for New Delhi.")
S6 = ("This site’s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
      "other way, purnimanta, in which a month ends with the end of the waxing fortnight. On this site’s reading of the two month-end conventions, the waxing fortnight carries "
      "the same month name under both counts, so Margashirsha Purnima is the same tithi under either; this page "
      "follows the amanta count.")
_CLOSING = ("It does not give a clock time, a time window or a way of keeping the day, and it tells no story of it. "
            "This site has no sourced statement of any of these. The date is Drik Panchang’s for New Delhi, and the "
            "Purnima start and end are this site’s own computation, given in words. The page carries 2026 only. For "
            "the other dates this site tracks, see the festivals page.")
# The one inbound sentence, on the Diwali Muhurat 2026 page (dateless; its only digits are the target's own year).
_DJ_INBOUND = ('For the Purnima of Margashirsha, read <a href="/learn/dattatreya-jayanti-2026/">'
               'Dattatreya Jayanti 2026</a>.')

# The auditor's FORBIDDEN list (2026-12-14), one class per line. Written fresh for this page (see the docstring).
DJ_BAN = re.compile(
    # the story, the deity's form and lineage
    r"avatar|incarnat|trimurti|brahma|vishnu|shiva|\bfaces?\b|\batri\b|anasuya|anusuya|gurudev|avadhut|charitra"
    r"|ganagapur|narasobawadi"
    # any guru or Jupiter claim
    r"|\bguru\b|jupiter|brihaspati"
    # the meaning of Jayanti (the name itself is removed by a counted strip first)
    r"|meaning|translat|\bmeans\b|jayanti"
    # any rite
    r"|\brites?\b|\bobserv|ritual|worship|puja|pooja|vrata|\bfast(ing)?\b|\bbath|snan|kirtan|bhajan|charity|daan"
    r"|donat|temple"
    # time words and conventions the page does not use
    r"|pradosh|sunset|dusk|evening|\bnight\b|midnight|\bnoon\b|afternoon|madhyahna|kshaya|vriddhi|viddha|\bgap\b"
    r"|begin-day|nishita"
    # claims
    r"|every almanac|most of wednesday|running at wednesday|auspicious|best time|good time|traditionally"
    # neighbouring festivals and other months
    r"|agrahayana|paush|kartik|ekadashi|vivah|kalabhairav|bhairav|diwali|\bgita\b|mokshada",
    re.IGNORECASE,
)


def _dj_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "dattatreya-jayanti").dates[2026]


def _dj() -> date:
    return date.fromisoformat(_dj_iso())


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template_text() -> str:
    """Template text with Jinja comments removed: the repro comment names dates, sources and the words the page
    itself must not print."""
    return _html.unescape(_squash(re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)))


def _page(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _article_element(html: str) -> str:
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _text(client) -> str:
    return _html.unescape(_squash(_article_element(_page(client))))


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs])


def _tithi_idx(t: datetime) -> int:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _edge(lo: datetime, hi: datetime, below: int) -> datetime:
    """The instant the index leaves `below`, to under a second; the caller has asserted the brackets."""
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _sun(day: date, where: tuple[float, float] = _DELHI) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *where, _IST)


def _bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Purnima, in IST, by bisection on chart._tithi_at (index 13 -> 14 at the start, 14 -> 15
    at the end). Every bracket is asserted before bisecting: Tuesday 00:00 is index 12, Wednesday 00:00 is 13,
    Wednesday noon is 14 (so the start is in the Wednesday morning), Thursday 00:00 is still 14 and Thursday's
    sunrise is already 15."""
    wed = _dj()
    tue, thu = wed - timedelta(days=1), wed + timedelta(days=1)
    assert _tithi_idx(_midnight(tue)) == 12 and _tithi_idx(_midnight(wed)) == 13
    assert _tithi_idx(_noon(wed)) == 14 and _tithi_idx(_midnight(thu)) == 14
    assert _tithi_idx(_sun(thu)[0]) == 15
    return _edge(_midnight(wed), _noon(wed), 13), _edge(_midnight(thu), _sun(thu)[0], 14)


def _scan_text(rendered: str) -> str:
    """Rendered or template text with the exact name removed by a COUNTED match (once, in S1), so a stray extra
    mention cannot hide behind the strip."""
    assert rendered.count(NAME) == 1
    return rendered.replace(NAME, "")


def test_dj_registry_row_is_23_december_2026_and_the_ephemeris_places_the_purnima_between_two_sunrises():
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "dattatreya-jayanti")
    assert _dj_iso() == "2026-12-23" and row.rule == "Margashirsha Purnima"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["dattatreya-jayanti"]
    assert expected["dates"]["2026"] == _dj_iso()
    wed = _dj()
    tue, thu = wed - timedelta(days=1), wed + timedelta(days=1)
    assert (tue.strftime("%A"), wed.strftime("%A"), thu.strftime("%A")) == ("Tuesday", "Wednesday", "Thursday")
    start, end = _bounds()
    assert start.date() == wed and end.date() == thu
    # The bounds are the bounds: the tithi on either side of each.
    assert _tithi_idx(start - timedelta(seconds=2)) == 13 and _tithi_idx(start + timedelta(seconds=2)) == 14
    assert _tithi_idx(end - timedelta(seconds=2)) == 14 and _tithi_idx(end + timedelta(seconds=2)) == 15
    # "late on Wednesday morning, after sunrise" and "early on Thursday morning, before sunrise", as inequalities.
    assert _midnight(wed) + timedelta(hours=10) < start < _midnight(wed) + timedelta(hours=12)
    assert start > _sun(wed)[0]
    assert _midnight(thu) + timedelta(hours=6) < end < _sun(thu)[0]
    # It ends minutes, not hours, before Thursday's sunrise: the margin that makes S5 a place fact.
    assert timedelta(0) < _sun(thu)[0] - end < timedelta(minutes=30)
    # The tithi at each sunrise, and no sunrise instant inside the Purnima (S4's premise).
    assert [_tithi_idx(_sun(d)[0]) for d in (tue, wed, thu)] == [12, 13, 15]
    assert not [d for d in (tue, wed, thu) if start <= _sun(d)[0] <= end]
    # S5's premise, measured: where Thursday's sunrise is early enough it falls inside the Purnima.
    sr = _sun(thu, _DIBRUGARH)[0]
    assert start <= sr <= end and _tithi_idx(sr) == 14
    # Controls: a tithi index on the wrong side, or a sunrise inside the window, would not pass the above.
    assert not (start <= _sun(wed)[0] <= end) and not (start <= _sun(thu)[0] <= end)


def test_dj_page_states_each_auditor_sentence_once_and_s4_alone_in_its_own_paragraph(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for name, sentence in (("S1", S1), ("S2", S2), ("S3", S3), ("S4", S4), ("S4b", S4B), ("S5", S5), ("S6", S6)):
        assert text.count(sentence) == 1, name
        assert template.count(sentence) == 1, name
    paragraphs = [_html.unescape(_squash(p)).strip() for p in re.findall(r"<p>(.*?)</p>", _article_element(html),
                                                                       flags=re.S)]
    # S4 is the WHOLE text of its own paragraph, with no leading connective.
    assert paragraphs.count(S4) == 1
    assert not S4.startswith(("So ", "And ", "But ", "Because ", "Since ", "Therefore "))
    assert "Wednesday" not in S4.split("because")[0]
    assert paragraphs.count(S1) == 1 and paragraphs.count(S6) == 1 and paragraphs.count(S5) == 1
    # (a squashed <a> leaves " ." before the full stop, so the link text is normalised)
    assert _CLOSING in text.replace("festivals page .", "festivals page.")
    assert "this page uses" not in text and "the sunrise rule picks" not in text
    assert "12 degrees" in text and "a tithi can span two civil days" in text
    # "Drik prints" for the date; this site does not claim to compute it.
    assert not re.search(r"computes? 23|computed 23|derives 23", text, re.IGNORECASE)
    # Control: the paragraph pin is the whole text, so S4 inside a longer paragraph would not count.
    assert (S4 + " More.") not in paragraphs and paragraphs.count("So " + S4) == 0


def test_dj_the_sunrise_rule_never_names_wednesday_or_thursday_for_delhi(client):
    text = _text(client)
    assert text.count(S5) == 1
    rest = text.replace(S5, "")
    rule = re.compile(r"sunrise rule[^.]*\b(Wednesday|Thursday)\b")
    assert not rule.search(rest)
    # Controls: the pattern would catch what the auditor forbids, and S5 (the place sentence) is the one carve-out.
    assert rule.search("the sunrise rule gives Thursday for New Delhi")
    assert rule.search("so the sunrise rule picks Wednesday.")
    assert rule.search(text)  # S5 itself contains "sunrise rule itself gives Thursday"
    assert not rule.search("the sunrise rule does not place the day. Wednesday is Drik's date.")


def test_dj_only_23_december_and_only_2026_and_no_clock_time_or_duration_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for body in (text, template, registry):
        assert set(re.findall(r"\b(\d{1,2}) December\b", body)) == {"23"}
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2026"}
        assert not re.search(r"\bDecember \d{1,2}\b(?!\d)|\bJanuary|\bNovember", body)
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
        assert not re.search(r"\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE)
        assert "an hour" not in body.lower() and not re.search(r"about \d", body.lower())
        assert "12 minutes" not in body and "12m" not in body
        assert not re.search(r"2027|2028|2025", body)
    # "a few minutes" is S3's own caveat, the only quantity word of time, and it carries no digit.
    assert text.count("a few minutes") == 1
    # The numbers on the page: the day, the year, the 15th tithi and the 12 degrees.
    assert set(re.findall(r"\d+", text)) == {"23", "2026", "15", "12"}
    # Controls.
    assert re.search(r"\d:\d\d", "begins at 10:47") and re.search(r"\b\d+\s*(minutes?|hours?)\b", "about 20 hours")
    assert re.search(r"about \d", "about 20 hours") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 7 am", re.IGNORECASE)


def test_dj_the_exact_name_and_the_month_are_counted(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for body in (text, template):
        assert body.count(NAME) == 1 and body.count("Dattatreya") == 1
        assert body.count("Margashirsha") == 2
        assert body.count("Purnima") >= 5
    # Registry entry: the name is the festival's, the month is not named (zero Margashirsha).
    assert "Margashirsha" not in registry and "Agrahayana" not in registry
    assert registry.count("Dattatreya") == registry.count(NAME)
    # Margashirsha is in S1 and S6 only.
    assert text.count("Margashirsha") == S1.count("Margashirsha") + S6.count("Margashirsha")
    assert SLUG.startswith("dattatreya-jayanti-")


def test_dj_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _scan_text(_text(client))
    template = _scan_text(_visible_template_text())
    registry = _registry_text().replace(NAME, "")
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        found = DJ_BAN.search(body)
        assert not found, (where, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    for body in (rendered, template, registry):
        assert not re.search(r"computes 23", body, re.IGNORECASE)
    # Survivor controls: the words the page DOES print are not caught by the ban.
    for survivor in ("Purnima", "Chaturdashi", "Pratipada", "Margashirsha", "Thursday", "Wednesday", "amanta",
                     "purnimanta", "sunrise", "waning fortnight", "full moon", "Shukla", "New Delhi", "Drik Panchang",
                     "morning", "Panchang", "festivals", "2026", "calendar", "ephemeris", "Moon", "Sun"):
        assert not DJ_BAN.search(survivor), survivor
        assert survivor.split()[0] in (rendered + " " + registry) or survivor in ("ephemeris", "Moon", "Sun",
                                                                                   "Panchang", "calendar"), survivor
    # Positive controls: each class of the auditor's FORBIDDEN list is caught.
    for written in ("the avatar of Vishnu", "the three faces", "Atri and Anasuya", "guru of gurus", "Jupiter",
                    "the meaning of the name", "Jayanti means birth", "a rite", "a fast is kept", "a bath", "kirtan",
                    "vrata", "puja time", "charity", "pradosh", "at sunset", "at dusk", "in the evening", "midnight",
                    "madhyahna", "kshaya", "vriddhi", "the gap convention", "begin-day", "most of Wednesday",
                    "every almanac agrees", "Purnima is running at Wednesday's sunset", "auspicious", "Agrahayana",
                    "Pausha", "Gita Jayanti", "Mokshada Ekadashi", "Vivah Panchami", "Kalabhairav Jayanti", "Diwali",
                    "Dattatreya Jayanti", "Guru Charitra", "Ganagapur", "Avadhuta"):
        assert DJ_BAN.search(written), written
    # The name strip is counted: a second mention fails the count rather than hiding behind the strip.
    try:
        _scan_text(f"{NAME} and {NAME} again")
    except AssertionError:
        pass
    else:
        raise AssertionError("a second mention of the name must fail the counted strip")


def test_dj_body_links_exactly_the_hub_and_the_panchang_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("/learn/") or h.startswith("http")]
    assert "/learn/" not in html
    low = html.lower()
    for word in ("muhurat", "remed", "saturn", "manglik", "abujha", "griha", "wedding"):
        assert word not in low, word


def test_dj_registry_entry_hygiene_and_the_registry_copy_is_not_reused():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Dattatreya Jayanti 2026: Date, 23 December"
    assert "Drik Panchang, New Delhi" in a.seo_description and "23 December" in a.seo_description
    assert "Margashirsha" not in a.seo_description
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("gita-jayanti-2026", "diwali-muhurat-2026", "vivah-muhurat-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["a"] == S1.replace("Margashirsha Purnima", "a Purnima").replace("Wednesday, 23 December 2026",
                                                                            "Wednesday, 23 December 2026")
    assert q2["a"] == (S3 + " " + S4).replace("’", "'")
    assert q3["a"].startswith("It does not give a clock time, a time window or a way of keeping the day")
    assert "no story" in q3["a"] or "tells no story" in q3["a"]
    for f in a.faqs:
        assert "Margashirsha" not in f["q"] + f["a"] and "2027" not in f["a"]
    # The registry row's own copy ("pradosh", the 24 December window) is not reused, field by field.
    row = next(f for f in FESTIVALS if f.slug == "dattatreya-jayanti")
    page = (_visible_template_text() + " " + _registry_text()).lower()
    for field in (row.note_en, row.significance, row.observance, row.observance_window):
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = sentence.lower().strip()
            assert not s or s not in page, sentence
    assert "24 december" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    from astro_ai.learn_registry import ARTICLES

    # Exactly the 2027 page (slice 41) and this one: no other spelling of the slug.
    assert [x.slug for x in ARTICLES if x.slug.startswith("dattatreya-jayanti")] == ["dattatreya-jayanti-2027", SLUG]


def test_dj_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the static page must not call an LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    assert "Dattatreya Jayanti 2026" in r.text


def test_dj_diwali_muhurat_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "diwali-muhurat-2026.html").read_text(encoding="utf-8")
    assert src.count(_DJ_INBOUND) == 1
    assert src.count(f'href="/learn/{SLUG}/"') == 1
    assert src.count("Dattatreya Jayanti") == 1
    assert not re.search(r"\d", _DJ_INBOUND.replace("2026", "").replace("-", ""))
    assert "because" not in _DJ_INBOUND.lower()
    closing = src[src.index("Classical sources cited"):]
    assert closing.index(_DJ_INBOUND) < closing.index("generate your free Janma Kundli")
    host = client.get("/learn/diwali-muhurat-2026/")
    assert host.status_code == 200 and f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_dj_the_festivals_card_links_here_even_after_the_date_and_the_hero_is_fifteen_dots(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "dattatreya-jayanti")
    # #2048 slice 41 added dattatreya-jayanti-2027: `learn_article_for(row)` with no date returns the FIRST prefix match, now
    # the 2027 page, so this page is the one the helper returns for the date the card prints, 2026-12-23.
    assert learn_article_for(row, date(2026, 12, 23)).slug == SLUG
    assert learn_article_for(row, date(2027, 12, 13)).slug == "dattatreya-jayanti-2027"
    for other in ("gita-jayanti", "vivah-panchami", "kalabhairav-jayanti", "kartika-purnima"):
        fest = next(f for f in FESTIVALS if f.slug == other)
        found = learn_article_for(fest)
        assert found is None or found.slug != SLUG, other
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 12, 11))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text
    assert "23 December 2026" in r.text  # the printed date (#2142)
    # The old year-blind shadow (docs/decisions/2026-12-14-1749-dattatreya-jayanti-2026.md) was fixed by #2123 (pinned below).
    assert row.dates[2027] == "2027-12-13"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 12, 1))
    r = client.get("/festivals")
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it: a year-blind prefix shadow, once pinned here). Nothing else on the card changed.
    # #2048 slice 41: the card now links dattatreya-jayanti-2027, pinned in tests/test_dattatreya_jayanti_2027_claims.py.
    assert r.status_code == 200 and f"/learn/{SLUG}/" not in r.text
    assert "13 December 2027" in r.text  # #2142: the card prints the 2027 date; an empty page has no link either
    # The hero: abstract only, fourteen plain dots and a fifteenth, larger.
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-dj26"' in svg
    assert "<text" not in svg and "<image" not in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("figure", "trident", "lotus", "animal", "text", "image", "moon", "flame"):
        assert word not in visible, word
    plain = re.search(r"<!-- Fourteen dots -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    last = re.search(r"<!-- The fifteenth dot -->\s*(<circle [^>]*/>)", svg, flags=re.S)
    assert plain and last
    assert len(re.findall(r"<circle ", plain.group(1))) == 14 and 'r="4.5"' in last.group(1)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
