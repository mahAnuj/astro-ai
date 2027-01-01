"""#2048 slice 41: /learn/dattatreya-jayanti-2027/ states one date, a source, the Purnima window in words, which day the Purnima
belongs to and nothing else.

Cloned from tests/test_gita_jayanti_2027_claims.py, self-contained, prefix test_dj27_ (the 2026 page's tests are test_dj_).
Unlike 2026 (a kshaya Purnima with no sunrise inside), the 2027 Purnima spans exactly one sunrise, Monday's, so the sunrise rule
places the day; the 2026 page's "no sunrise inside" logic does not carry over.

PAGE CONTRACT (one sentence per physical line; a curly or straight apostrophe both pass). Path
templates/learn/dattatreya-jayanti-2027.html, first line `{# lastmod: 2026-12-27 #}`, extends learn_article_base.html, block
article_body. Order: callout-insight "In short" (the date line, then "no clock time, no window for any rite and no custom");
callout-tip "Sunrise in YOUR city"; H2 "The date, and where it comes from"; H2 "How the date is reckoned"; callout-classic
"What this page does not give" (links /festivals and the Vivah Muhurat 2027 sentence). A Jinja audit comment before the first
callout. The page never says who Dattatreya is, what Jayanti means, or any lineage, form, guru, Jupiter claim, rite, fast, bath,
charity or kirtan: knowledge/*.md holds no source (Dattatreya is only a name in the Jupiter-remedy deity list). The page reuses no
sentence of the festival registry row (note_en, significance, observance, observance_window).
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from SUNDAY's sunrise), ONE dark bar across only the middle
tick, y=150 h=20, no <text>, ids title-dj27 / desc-dj27; the bar's x and width are pinned to the ephemeris within 0.5 px.

Window (chart._tithi_at, New Delhi): the Purnima begins late on Sunday night (after Sunday's sunset, before 24:00) and ends on
Monday evening (after Monday's sunset, before 24:00). The instants are BISECTED in this file, never typed; the words are pinned as
inequalities. Sunrises Sun / Mon / Tue give Chaturdashi / Purnima / Pratipada (waning). The start is minutes before the date turns,
so the page never writes a bare "on Sunday" and never prints a clock time or the word "midnight".

Wording of the Sunday-night start and the Monday-evening end, the source line and the omission of a "which month" section are the
astro-auditor's ruling (2026-12-27, CLEAR-WITH-DISCLOSURE); the date rests on Drik Panchang as recorded 2026-11-21 (not re-fetchable
2026-12-27, a 404) plus this site's own tithi computation. `data/` was ABSENT on this runner.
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

SLUG = "dattatreya-jayanti-2027"
REG = "dattatreya-jayanti"
NAME = "Dattatreya Jayanti"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_MUHURAT_SENTENCE = 'For the wedding season, read <a href="/learn/vivah-muhurat-2027/">Vivah Muhurat 2027</a>.'
_CHATURDASHI, _PURNIMA, _PRATIPADA = 13, 14, 15  # chart._tithi_at is 0-based: 0 = Shukla Pratipada, 14 = Purnima, 15 = Krishna Pratipada

# "muhurat" is banned in the page BODY only; the page's one pointer to the vivah-muhurat page is the pinned sentence above and its
# link text, removed before this regex runs on the page (see _strip_pointer). The name "Dattatreya" may appear only inside
# "Dattatreya Jayanti". `sunset` is NOT banned here: the ruling's words are "ends on Monday evening, after sunset", pinned by
# inequality below. A bare "on Sunday" is banned (the start is minutes before the date turns), "on Sunday night" passes.
BANNED = re.compile(
    r"\bdattatreya\b(?! jayanti)|\bdatta\b|avadhut|trimurti|three[- ]fac|\batri\b|anasuya|girnar|gurucharitra|\bavatar|\bincarnat"
    r"|\bguru\b|jupiter|brahma|\bshiva\b|\bvishnu|\blord\b|\bdeit(y|ies)\b|\bgods?\b|\bdivine|\bhari\b|\bborn\b|\bbirth"
    r"|\bfast(ing|s)?\b|\bvrat|\bbath|\bkirtan|\bpuja|worship|devotee|temple|charity|\bvow|benefit|\bmerit|protect"
    r"|pradosh|nishita|midnight|auspicious|agrahayana|scripture|tradition places|every reckoning agrees|new work"
    r"|\bon sunday\b(?! night)|\d:\d\d|\b\d{1,2}\s*(am|pm)\b|2028|nakshatra|kshaya|vriddhi|abujha|panchak",
    re.IGNORECASE,
)


def _dj() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == REG).dates[2027])


def _row():
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == REG)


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


def _strip_pointer(s: str) -> str:
    return s.replace("For the wedding season, read Vivah Muhurat 2027.", "").replace(_MUHURAT_SENTENCE, "")


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary] + [f["q"] + " " + f["a"] for f in a.faqs])


def _tithi_idx(t: datetime) -> int:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _at(d: date, h: int, m: int = 0) -> datetime:
    return datetime(d.year, d.month, d.day, h, m, tzinfo=_IST)


def _edge(lo: datetime, hi: datetime, below: int) -> datetime:
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Purnima (0-based index 14) that is running at sunrise on `day`, IST, bisected on chart._tithi_at.
    The start falls on the evening before `day` (after that evening's sunset, before 24:00); the end falls on `day` itself after
    its sunset and before 24:00. The asserts below pin exactly that, so a moved date fails here and not silently."""
    prev = day - timedelta(days=1)
    assert _tithi_idx(_sun(prev)[1]) == _CHATURDASHI and _tithi_idx(_at(day, 0, 5)) == _PURNIMA  # before the start, after it
    assert _tithi_idx(_sun(day)[0]) == _PURNIMA and _tithi_idx(_sun(day)[1]) == _PURNIMA
    start = _edge(_sun(prev)[1], _at(day, 0, 5), _CHATURDASHI)
    end = _edge(_sun(day)[1], _at(day + timedelta(days=1), 0), _PURNIMA)
    return start, end


def _sentences(*fields: str) -> list[str]:
    out = []
    for f in fields:
        for s in re.split(r"(?<=[.;])\s+", _norm(f)):
            s = s.strip().rstrip(".;").strip()
            if len(s) >= 30:
                out.append(s.lower())
    return out


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_dj27_registry_row_is_13_december_2027_and_the_ephemeris_agrees():
    row = _row()
    assert row.dates[2027] == "2027-12-13" and row.observance_window == "pradosh, Purnima prevailing"
    assert row.rule == "Margashirsha Purnima" and row.dates[2026] == "2026-12-23"  # the row is unchanged by slice 41
    assert [_dj().strftime("%A"), (_dj() - timedelta(days=1)).strftime("%A"), (_dj() + timedelta(days=1)).strftime("%A")] == \
        ["Monday", "Sunday", "Tuesday"]
    start, end = _bounds(_dj())
    assert start.date() == _dj() - timedelta(days=1) and end.date() == _dj()


def test_dj27_the_date_is_the_purnima_at_sunrise_and_the_purnima_spans_exactly_one_sunrise():
    sun_, mon, tue, wed = (_dj() + timedelta(days=n) for n in (-1, 0, 1, 2))
    assert [_tithi_idx(_sun(d)[0]) for d in (sun_, mon, tue)] == [_CHATURDASHI, _PURNIMA, _PRATIPADA]
    start, end = _bounds(_dj())
    assert [d for d in (sun_, mon, tue, wed) if start <= _sun(d)[0] <= end] == [mon]
    # Not a kshaya tithi (unlike 2026): a sunrise falls inside it, so the sunrise rule places the day. Midday and sunset on the day
    # are also Purnima, and the page states neither.
    assert [_tithi_idx(_at(d, 12)) for d in (sun_, mon, tue)] == [_CHATURDASHI, _PURNIMA, _PRATIPADA]
    assert [_tithi_idx(_sun(d)[1]) for d in (sun_, mon, tue)] == [_CHATURDASHI, _PURNIMA, _PRATIPADA]
    assert _PRATIPADA > 14  # Tuesday's tithi is in the waning fortnight (tithis 16-30, 0-based 15-29)


def test_dj27_the_window_inequalities_pin_the_words_late_sunday_night_and_monday_evening():
    sun_, mon = _dj() - timedelta(days=1), _dj()
    start, end = _bounds(_dj())
    # "begins late on Sunday night, before Monday's sunrise": after Sunday's sunset, still Sunday, before Monday's sunrise.
    assert _sun(sun_)[1] < start < _at(mon, 0) < _sun(mon)[0]
    assert start.date() == sun_
    # "ends on Monday evening, after sunset": after Monday's sunset, still Monday.
    assert _sun(mon)[1] < end < _at(mon + timedelta(days=1), 0)
    assert end.date() == mon


def test_dj27_the_registry_entry_hygiene():
    a = _article()
    assert a.title == "Dattatreya Jayanti 2027: Date and Which Day It Is"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.related == ("gita-jayanti-2027", "kartika-purnima-2027", "vivah-muhurat-2027")
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Dattatreya Jayanti 2027: Date, 13 December" and "13 December" in a.seo_description
    assert len(a.faqs) == 4
    assert _day(_dj()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) December\b", reg)) <= {"13"}  # no other December digit date, the Sunday and Tuesday included
    assert not re.search(r"\d{1,2}:\d{2}", reg) and "midnight" not in reg.lower()
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2026", "2027"} and reg.count("2026") == 1 and "recorded 2026-11-21" in reg
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)
    assert len({f["a"] for f in a.faqs}) == 4 and len({f["q"] for f in a.faqs}) == 4
    assert all(rel in {x.slug for x in ARTICLES} for rel in a.related)


def test_dj27_faqs_state_the_date_the_which_day_answer_the_tuesday_sunrise_tithi_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Monday, 13 December 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Margashirsha Purnima" in faqs[0]["a"] and "recorded 2026-11-21" in faqs[0]["a"]
    assert faqs[1]["q"] == "Is the day Sunday or Monday?" and faqs[1]["a"].startswith("Monday.")
    assert "Sunday's sunrise falls in Chaturdashi" in faqs[1]["a"]
    assert "begins late on Sunday night, before Monday's sunrise, and ends on Monday evening, after sunset " \
        "(computed here with the Swiss Ephemeris, not taken from Drik Panchang)" in faqs[1]["a"]
    assert "does not say which reckoning a given almanac follows" in faqs[1]["a"]
    assert faqs[2]["q"] == "What is the tithi at Tuesday's sunrise?" and faqs[2]["a"].startswith("Pratipada of the waning fortnight.")
    assert "passes no judgement" in faqs[2]["a"]
    assert faqs[3]["q"] == "What does this page not give?"
    assert "no clock time" in faqs[3]["a"].lower() and "no custom" in faqs[3]["a"].lower() and "no source" in faqs[3]["a"].lower()
    # The tithis the FAQs name are the ephemeris's: Chaturdashi at Sunday's sunrise, Pratipada (waning) at Tuesday's.
    assert [_tithi_idx(_sun(_dj() + timedelta(days=n))[0]) for n in (-1, 1)] == [_CHATURDASHI, _PRATIPADA]


def test_dj27_the_registry_article_reuses_no_sentence_of_the_festival_row():
    row = _row()
    reg = _norm(_registry_text()).lower()
    for s in _sentences(row.note_en, row.significance, row.observance, row.observance_window):
        assert s not in reg, s
    assert _sentences("A short one. This sentence is long enough to be counted by the helper, yes.") == \
        ["this sentence is long enough to be counted by the helper, yes"]  # control: the splitter yields what it should


def test_dj27_the_year_aware_helper_and_the_festivals_card_link_the_page(client, monkeypatch):
    from astro_ai.festival_registry import learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("dattatreya-jayanti")] == [SLUG, "dattatreya-jayanti-2026"]
    row = _row()
    # With no date the helper returns the FIRST prefix match, the 2027 page (it sits ahead of the 2026 one); with the printed date it is year-aware.
    assert learn_article_for(row).slug == SLUG
    assert learn_article_for(row, _dj()).slug == SLUG
    assert learn_article_for(row, date.fromisoformat(row.dates[2026])).slug == "dattatreya-jayanti-2026"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _dj() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/") == 1 and "13 December 2027" in r.text
    assert "/learn/dattatreya-jayanti-2026/" not in r.text


def test_dj27_gita_jayanti_links_here_through_its_fourth_related_card_and_this_page_links_back():
    from astro_ai.learn_registry import ARTICLES

    gj = next(a for a in ARTICLES if a.slug == "gita-jayanti-2027")
    assert gj.related[3] == SLUG and len(gj.related) == 4
    assert "gita-jayanti-2027" in _article().related and "kartika-purnima-2027" in _article().related
    assert ARTICLES.index(_article()) == ARTICLES.index(gj) + 1
    # Placed before raksha-bandhan-2027 (and so ahead of dattatreya-jayanti-2026): inserting after the 2026 page would shift negative-index pins.
    assert ARTICLES.index(_article()) < next(i for i, a in enumerate(ARTICLES) if a.slug == "raksha-bandhan-2027")
    assert ARTICLES.index(_article()) < next(i for i, a in enumerate(ARTICLES) if a.slug == "dattatreya-jayanti-2026")
    assert len(ARTICLES) == 121


def test_dj27_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Dattatreya on its own", "Datta", "Avadhut", "Trimurti", "three-faced", "three faced", "Atri", "Anasuya", "Girnar",
                "Gurucharitra", "an avatar", "incarnation", "the guru", "Jupiter", "Brahma", "Shiva", "Vishnu", "the Lord", "a deity",
                "the gods", "divine", "Hari", "born", "birth", "a fast", "fasting", "vrat", "a bath", "kirtan", "a puja", "worship",
                "devotees", "temple", "charity", "a vow", "benefit", "merit", "protects", "at pradosh", "nishita", "at midnight",
                "auspicious", "Agrahayana", "scripture says", "tradition places", "every reckoning agrees", "start new work",
                "on Sunday", "begins on Sunday and", "at 23:55", "9 am", "2028", "nakshatra", "kshaya", "vriddhi"):
        assert BANNED.search(bad), bad
    for ok in ("Drik Panchang prints the day against Margashirsha Purnima.", "begins late on Sunday night, before Monday's sunrise",
               "Dattatreya Jayanti 2027 is on Monday, 13 December 2027 (Drik Panchang, New Delhi)", "recorded 2026-11-21",
               "ends on Monday evening, after sunset", "the tithi at Tuesday's sunrise is Pratipada of the waning fortnight",
               "Sunday's sunrise falls in Chaturdashi"):
        assert not BANNED.search(ok), ok


def test_dj27_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bjayanti\b", r"\bmargashirsha\b", r"\bavadhut\b", r"\batri\b", r"\banasuya\b", r"\bgirnar\b", r"\bgurucharitra\b"):
        assert not re.search(term, whole), term
    # Dattatreya is present only as a name in the Jupiter-remedy deity list, never as a description of who he is: every hit sits on a
    # "| Jupiter | ... Dattatreya, any guru |" row, which is why the page says nothing about him.
    hits = [ln for ln in whole.splitlines() if re.search(r"\bdattatreya\b", ln)]
    assert len(hits) == 3 and all(ln.lstrip().startswith("| jupiter |") for ln in hits), hits
    # Controls: the scan does find terms that ARE there (the Purnima row, the 12 degrees, the sunrise rule).
    assert re.search(r"\bpurnima\b", whole) and re.search(r"\bsunrise\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon)" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref
    assert "So tithis 1–15 are Shukla" in ref


# ---------------------------------------------------------------- the page

def test_dj27_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_dj())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "What this page does not give",
                   "Drik Panchang prints the day against Margashirsha Purnima",
                   "We cite no source for the customs of this day, so this page gives none",
                   "the fifteenth tithi, the full moon, and the last tithi of the bright, Shukla, fortnight",
                   "changes by exactly 12 degrees",
                   "the tithi at Sunday's sunrise is Chaturdashi, at Monday's sunrise it is Purnima, and at Tuesday's sunrise it is "
                   "Pratipada of the waning fortnight",
                   "the day on which the Purnima is running at sunrise, which is Monday",
                   "This page does not say which reckoning a given almanac follows"):
        assert phrase in text, phrase
    # The honest limit on the source: the Drik reading is the recorded one, not a fresh read.
    assert "recorded 2026-11-21" in text and "could not be read again when this page was written" in text
    assert "which agrees with it" in text
    assert re.search(r'<article[^>]*speakable-body', h)


def test_dj27_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    assert "This site's ephemeris reads the Purnima as beginning late on Sunday night, before Monday's sunrise, and ending on " \
        "Monday evening, after sunset" in text
    assert "computed here with the Swiss Ephemeris, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for word in (r"\bnoon\b", r"sunrise at", r"tonight", r"pradosh", r"midnight", r"nishita", r"every reckoning agrees", r"\bon sunday\b(?! night)"):
        assert not re.search(word, text.lower()), word
    assert text.lower().count("sunset") == 1  # only the one ruling phrase "after sunset"


def test_dj27_only_this_date_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) December\b", body)) <= {"13"}  # the Sunday and the Tuesday never get a digit date
    assert text.count("13 December 2027") == 2
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2026", "2027"} and text.count("2026") == 1 and "recorded 2026-11-21" in text


def test_dj27_the_page_reuses_no_sentence_of_the_festival_row_and_keeps_the_2026_logic_off(client):
    row = _row()
    low = _text(client).lower()
    for s in _sentences(row.note_en, row.significance, row.observance, row.observance_window):
        assert s not in low, s
    for phrase in ("the same tithi can land", "no sunrise", "sunrise rule does not place", "kshaya", "tradition places", "scripture",
                   "as per the", "pradosh", "family's tradition"):
        assert phrase not in low, phrase


def test_dj27_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _strip_pointer(_text(client))
    body = " ".join([text, _strip_pointer(_html.unescape(_visible_template()))])
    m = BANNED.search(body)
    assert not m, m and m.group(0)
    assert "muhurat" not in re.sub(r"(?i)vivah muhurat 2027|/learn/vivah-muhurat-2027/", "", body.lower())
    for word in ("forbidden", "prohibited", "must not", "avoid"):
        assert word not in text.lower(), word


def test_dj27_the_page_does_not_give_section_and_points_to_family_or_priest(client):
    text = _text(client).lower()
    assert "no clock time" in text and "no window for any rite" in text and "no custom" in text
    assert "what this page does not give" in text
    assert "ask your family or your priest" in text


def test_dj27_links_are_the_hub_the_panchang_and_the_vivah_muhurat_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/vivah-muhurat-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_MUHURAT_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_dj27_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-27 #}") and "2026-11-21" in src and "data/ was ABSENT" in src
    assert "not re-read as a primary page" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Jayanti", "Margashirsha", "Avadhut", "Atri", "Anasuya", "Girnar", "Gurucharitra"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "Dattatreya has 3 hits" in src  # the one name with hits is recorded, with why it is no source
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Dattatreya", "Trimurti", "three faces", "Atri", "Anasuya", "Avadhut", "Girnar", "Gurucharitra", "guru", "Jupiter",
                 "fasting", "bath", "temple", "charity", "kirtan", "puja", "pradosh", "midnight", "auspicious", "2028"):
        assert word in forbidden, word
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_dj27_the_date_gate_attributes_the_date_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_dj27_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Dattatreya Jayanti 2027 page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200 and "Vivah Muhurat 2027" in r.text
    with pytest.raises(AssertionError):
        storage.get("x")


def test_dj27_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-dj27"' in svg and 'id="desc-dj27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    start, end = _bounds(_dj())
    origin = _sun(_dj() - timedelta(days=1))[0]  # the ticks are Sunday's, Monday's and Tuesday's sunrises, one day apart
    h0 = (start - origin).total_seconds() / 3600
    h1 = (end - origin).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x < 170 < x + w < 270
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_dj27_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_dj27_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
