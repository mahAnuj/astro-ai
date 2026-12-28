"""#2048 slice 40: /learn/gita-jayanti-2027/ states one date, a source, the Ekadashi window in words, which day the Ekadashi
belongs to and nothing else.

THIS FILE IS THE SPEC the template (templates/learn/gita-jayanti-2027.html) and hero (static/learn/gita-jayanti-2027/hero.svg)
are written to; they did not exist when it landed, so every test that renders the page, reads the template, the hero, the sitemap or
the og card is RED until the frontend dispatch lands (expected, stated in the commit). The registry-only tests are green on their
own. Cloned from tests/test_vivah_panchami_2027_claims.py, self-contained, prefix test_gj27_ (the 2026 page's tests are test_gj_).

PAGE CONTRACT (the frontend implements this; one sentence per physical line; a curly or straight apostrophe both pass).
Path templates/learn/gita-jayanti-2027.html, first line `{# lastmod: 2026-12-27 #}`, extends learn_article_base.html, block
article_body. Order:
 1. callout-insight "In short": "Gita Jayanti 2027 is on Thursday, 9 December 2027 (Drik Panchang, New Delhi)", the Shukla Ekadashi
    (eleventh tithi of the bright fortnight; no ordinal digits); says the page gives the date, how it is reckoned and which day the
    Ekadashi belongs to; a second sentence says it gives no clock time, no window for any rite and no custom.
 2. callout-tip "Sunrise in YOUR city" (the Vivah Panchami callout verbatim; links /panchang).
 3. H2 "The date, and where it comes from": "Gita Jayanti is on Thursday, 9 December 2027 (Drik Panchang, New Delhi)" (links
    /festivals); "Drik Panchang prints the day against Margashirsha Shukla Ekadashi, under the two names Gita Jayanti and Mokshada
    Ekadashi."; "The Drik Panchang reading was recorded 2026-11-21; the tithi times below are computed here." and "We cite no source
    for the customs of this day, so this page gives none." The page never explains either name, never says what the day is for, and
    never says who or what the day honours.
 4. H2 "How the date is reckoned": the Ekadashi is the eleventh tithi of the bright fortnight, a tithi is the Moon-Sun longitude
    difference changing by exactly 12 degrees; "the tithi at Wednesday's sunrise is Dashami, at Thursday's sunrise it is Ekadashi,
    and at Friday's sunrise it is Dwadashi"; "This site's ephemeris reads the Ekadashi as beginning in the early hours of Thursday,
    before sunrise, and ending in the early hours of Friday, before sunrise."; "These times are computed here with the Swiss
    Ephemeris, not taken from Drik Panchang; another almanac may differ by a few minutes."; "The date above is the day on which the
    Ekadashi is running at sunrise, which is Thursday."; "This page does not say which reckoning a given almanac follows." No other
    rule (midday, sunset, pradosh) is stated as the date's rule, and nothing says that every reckoning agrees.
 5. callout-classic "What this page does not give": no clock time, no window for any rite, nothing on what the day is good for or
    what keeping it achieves, no story, no custom; the date is Drik's for New Delhi, the window is this site's own computation, the
    page carries 2027 only; links /festivals and "For the wedding season, read <a href="/learn/vivah-muhurat-2027/">Vivah Muhurat
    2027</a>." Nothing on auspiciousness, and the page makes no muhurat claim of its own.
 6. A Jinja audit comment (data only) before the first callout: the Drik reading as recorded 2026-11-21, that Drik was not re-read as
    a primary page 2026-12-27, the bisected instants, that data/ was ABSENT so every absence is against the 11 knowledge/*.md files
    only, a line "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ..." and a "FORBIDDEN" list.
 The page reuses no sentence of the festival registry row (note_en, significance, observance).
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from WEDNESDAY's sunrise), ONE dark bar across only the middle
tick, y=150 h=20, no <text>, ids title-gj27 / desc-gj27; the bar's x and width are pinned to the ephemeris within 0.5 px.

Window (chart._tithi_at, New Delhi): Ekadashi begins in the early hours of Thu 9 Dec and ends in the early hours of Fri 10 Dec; the
instants are BISECTED in this file, never typed; the words are pinned as inequalities (00:00 < start < Thursday sunrise; 00:00 <
end < Friday sunrise). Sunrises Wed / Thu / Fri give Dashami / Ekadashi / Dwadashi; the Ekadashi spans exactly one sunrise. NO clock
time is printed on the page and the word "midnight" is never printed.

Corpus: knowledge/*.md has 0 hits for Gita, Jayanti, Mokshada, Smarta, Margashirsha, Arjuna, Kurukshetra, Parana (term absent, not
the concept). `data/` was ABSENT on this runner. The date is Drik Panchang's (recorded 2026-11-21; Drik not re-read as a primary page
2026-12-27).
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

SLUG = "gita-jayanti-2027"
REG = "gita-jayanti"
NAME = "Gita Jayanti"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_MUHURAT_SENTENCE = 'For the wedding season, read <a href="/learn/vivah-muhurat-2027/">Vivah Muhurat 2027</a>.'
_DASHAMI, _EKADASHI, _DWADASHI = 9, 10, 11  # chart._tithi_at is 0-based: 0 = Shukla Pratipada

# "muhurat" is banned in the page BODY only; the page's one pointer to the vivah-muhurat page is the pinned sentence above and its
# link text, removed before this regex runs on the page (see _strip_pointer). The two names Drik prints are the only places "Gita"
# and "Mokshada" may appear: "Gita Jayanti" and "Mokshada Ekadashi" pass, a bare "Gita" or "Mokshada" does not.
BANNED = re.compile(
    r"smarta|smartha|vaishnava|iskcon|temple|bhagavad|kurukshetra|krishna|arjuna|\bgita\b(?! jayanti)|moksha(?!da ekadashi)"
    r"|liberation|\bfast(ing|s)?\b|\bvrat|\bparana\b|\bparan\b|viddha|arunodaya|\bgrains?\b|\bbeans?\b|nirjala|recital|\brecite"
    r"|brahma muhurt|pradosh|nishita|midnight|auspicious|agrahayana|guruvayur|every reckoning agrees|scripture|tradition places"
    r"|\bvishnu|\blord\b|\bdeit(y|ies)\b|\bgods?\b|\bdivine|\bhari\b|worship|\bpuja|devotee|benefit|\bmerit|\bvow|charity|protect"
    r"|new work|abujha|panchak|\d:\d\d|\b\d{1,2}\s*(am|pm)\b|2028|nakshatra|kshaya|vriddhi|sunset",
    re.IGNORECASE,
)


def _gj() -> date:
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


def _at(d: date, h: int) -> datetime:
    return datetime(d.year, d.month, d.day, h, tzinfo=_IST)


def _edge(lo: datetime, hi: datetime, below: int) -> datetime:
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Ekadashi (0-based index 10) that is running at sunrise on `day`, IST, bisected on chart._tithi_at.
    Both instants fall in the early hours: it begins on `day` after 00:00 and before that day's sunrise, and ends on the next day
    after 00:00 and before that day's sunrise. The brackets below assert exactly that, so a moved date fails here and not silently."""
    nxt = day + timedelta(days=1)
    assert _tithi_idx(_at(day, 0)) == _DASHAMI and _tithi_idx(_sun(day)[0]) == _EKADASHI
    assert _tithi_idx(_at(nxt, 0)) == _EKADASHI and _tithi_idx(_sun(nxt)[0]) == _DWADASHI
    return _edge(_at(day, 0), _sun(day)[0], _DASHAMI), _edge(_at(nxt, 0), _sun(nxt)[0], _EKADASHI)


def _sentences(*fields: str) -> list[str]:
    out = []
    for f in fields:
        for s in re.split(r"(?<=[.;])\s+", _norm(f)):
            s = s.strip().rstrip(".;").strip()
            if len(s) >= 30:
                out.append(s.lower())
    return out


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_gj27_registry_row_is_9_december_2027_and_the_ephemeris_agrees():
    row = _row()
    assert row.dates[2027] == "2027-12-09" and row.observance_window == "sunrise"
    assert row.rule == "Margashirsha Shukla Ekadashi" and row.dates[2026] == "2026-12-20"  # the row is unchanged by slice 40
    assert [_gj().strftime("%A"), (_gj() - timedelta(days=1)).strftime("%A"), (_gj() + timedelta(days=1)).strftime("%A")] == \
        ["Thursday", "Wednesday", "Friday"]
    start, end = _bounds(_gj())
    assert start.date() == _gj() and end.date() == _gj() + timedelta(days=1)


def test_gj27_the_date_is_the_ekadashi_at_sunrise_and_the_ekadashi_spans_exactly_one_sunrise():
    wed, thu, fri, sat = (_gj() + timedelta(days=n) for n in (-1, 0, 1, 2))
    assert [_tithi_idx(_sun(d)[0]) for d in (wed, thu, fri)] == [_DASHAMI, _EKADASHI, _DWADASHI]
    start, end = _bounds(_gj())
    assert [d for d in (wed, thu, fri, sat) if start <= _sun(d)[0] <= end] == [thu]
    # The registry comment records that midday and sunset on the 9th are also Ekadashi; the page states neither.
    assert [_tithi_idx(_at(d, 12)) for d in (wed, thu, fri)] == [_DASHAMI, _EKADASHI, _DWADASHI]
    assert [_tithi_idx(_sun(d)[1]) for d in (wed, thu, fri)] == [_DASHAMI, _EKADASHI, _DWADASHI]


def test_gj27_the_window_inequalities_pin_the_words_early_hours_before_sunrise():
    thu, fri = _gj(), _gj() + timedelta(days=1)
    start, end = _bounds(_gj())
    assert _at(thu, 0) < start < _sun(thu)[0]  # "the early hours of Thursday, before sunrise"
    assert _at(fri, 0) < end < _sun(fri)[0]  # "the early hours of Friday, before sunrise"
    assert start.date() == thu and end.date() == fri


def test_gj27_the_registry_entry_hygiene():
    a = _article()
    assert a.title == "Gita Jayanti 2027 (Mokshada Ekadashi): Date and Which Day It Is"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.related == ("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "dattatreya-jayanti-2027")
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Gita Jayanti 2027: Date, 9 December" and "9 December" in a.seo_description
    assert len(a.faqs) == 4
    assert _day(_gj()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) December\b", reg)) <= {"9"}  # no other December digit date, the Wednesday and Friday included
    assert not re.search(r"\d{1,2}:\d{2}", reg) and "midnight" not in reg.lower()
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2026", "2027"} and reg.count("2026") == 1 and "recorded 2026-11-21" in reg
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)
    assert len({f["a"] for f in a.faqs}) == 4 and len({f["q"] for f in a.faqs}) == 4
    assert all(rel in {x.slug for x in ARTICLES} for rel in a.related)


def test_gj27_faqs_state_the_date_the_which_day_answer_the_friday_sunrise_tithi_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Thursday, 9 December 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Shukla Ekadashi" in faqs[0]["a"] and "Margashirsha" in faqs[0]["a"] and "recorded 2026-11-21" in faqs[0]["a"]
    assert "Gita Jayanti and Mokshada Ekadashi" in faqs[0]["a"]
    assert faqs[1]["q"] == "Is the day Wednesday or Thursday?" and faqs[1]["a"].startswith("Thursday.")
    assert "Wednesday's sunrise falls in Dashami" in faqs[1]["a"]
    assert "begins in the early hours of Thursday, before sunrise, and ends in the early hours of Friday, before Friday's sunrise " \
        "(computed here with the Swiss Ephemeris, not taken from Drik Panchang)" in faqs[1]["a"]
    assert "does not say which reckoning a given almanac follows" in faqs[1]["a"]
    assert faqs[2]["q"] == "What is the tithi at Friday's sunrise?" and faqs[2]["a"].startswith("Dwadashi.")
    assert "passes no judgement" in faqs[2]["a"]
    assert faqs[3]["q"] == "What does this page not give?"
    assert "no clock time" in faqs[3]["a"].lower() and "no custom" in faqs[3]["a"].lower() and "no source" in faqs[3]["a"].lower()
    # The tithis the FAQs name are the ephemeris's: Dashami at Wednesday's sunrise, Dwadashi at Friday's.
    assert [_tithi_idx(_sun(_gj() + timedelta(days=n))[0]) for n in (-1, 1)] == [_DASHAMI, _DWADASHI]


def test_gj27_the_registry_article_reuses_no_sentence_of_the_festival_row():
    row = _row()
    reg = _norm(_registry_text()).lower()
    for s in _sentences(row.note_en, row.significance, row.observance):
        assert s not in reg, s
    assert _sentences("A short one. This sentence is long enough to be counted by the helper, yes.") == \
        ["this sentence is long enough to be counted by the helper, yes"]  # control: the splitter yields what it should


def test_gj27_no_other_slug_has_this_prefix_the_helper_is_year_aware_and_the_festivals_card_links_the_page(client, monkeypatch):
    from astro_ai.festival_registry import learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("gita-jayanti-")] == [SLUG, "gita-jayanti-2026"]
    row = _row()
    # With no date the helper returns the FIRST prefix match, the 2027 page (it sits ahead of the 2026 one); with the printed date it is year-aware.
    assert learn_article_for(row, _gj()).slug == SLUG
    assert learn_article_for(row, date.fromisoformat(row.dates[2026])).slug == "gita-jayanti-2026"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _gj() - timedelta(days=8))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "9 December 2027" in r.text
    assert "/learn/gita-jayanti-2026/" not in r.text


def test_gj27_vivah_panchami_links_here_through_its_fourth_related_card_and_this_page_links_back():
    from astro_ai.learn_registry import ARTICLES

    vp = next(a for a in ARTICLES if a.slug == "vivah-panchami-2027")
    assert vp.related[3] == SLUG and len(vp.related) == 4
    assert "vivah-panchami-2027" in _article().related and "devuthani-ekadashi-2027" in _article().related
    assert ARTICLES.index(_article()) == ARTICLES.index(vp) + 1
    # Placed before raksha-bandhan-2027 (and so ahead of gita-jayanti-2026): inserting after the 2026 page would shift negative-index pins.
    assert ARTICLES.index(_article()) < next(i for i, a in enumerate(ARTICLES) if a.slug == "raksha-bandhan-2027")
    assert ARTICLES.index(_article()) < next(i for i, a in enumerate(ARTICLES) if a.slug == "gita-jayanti-2026")


def test_gj27_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Smarta and Vaishnava", "ISKCON", "the Rama temple", "Bhagavad Gita", "Kurukshetra", "Krishna", "Arjuna",
                "the Gita", "Gita on its own", "moksha", "Mokshada on its own", "liberation", "a fast", "fasting", "vrat",
                "parana", "viddha", "Arunodaya", "grains", "beans", "nirjala", "a recital", "recite", "Brahma muhurta",
                "at pradosh", "nishita", "at midnight", "auspicious", "Agrahayana", "Guruvayur", "every reckoning agrees",
                "scripture says", "tradition places", "Vishnu", "the Lord", "a deity", "the gods", "divine", "Hari",
                "worship", "a puja", "devotees", "benefit", "merit", "a vow", "charity", "protects", "start new work",
                "at 10:07", "9 am", "2028", "at sunset"):
        assert BANNED.search(bad), bad
    for ok in ("Drik Panchang prints the day against Margashirsha Shukla Ekadashi.", "begins in the early hours of Thursday",
               "Gita Jayanti 2027 is on Thursday, 9 December 2027 (Drik Panchang, New Delhi)", "recorded 2026-11-21",
               "under the two names Gita Jayanti and Mokshada Ekadashi", "the tithi at Friday's sunrise is Dwadashi"):
        assert not BANNED.search(ok), ok


def test_gj27_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bgita\b", r"\bjayanti\b", r"\bmokshada\b", r"\bsmarta\b", r"\bmargashirsha\b", r"\barjuna\b", r"\bkurukshetra\b",
                 r"\bparana\b"):
        assert not re.search(term, whole), term
    # Controls: the scan does find terms that ARE there (the eleventh tithi row, the 12 degrees, the sunrise rule).
    assert re.search(r"\bekadasi\b", whole) and re.search(r"\bsunrise\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 11th | 26th | Ekadasi | Mars |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref
    assert "Ekadashi-as-fasting and" in ref and "are not in these books" in ref


# ---------------------------------------------------------------- the page (red until the frontend dispatch)

def test_gj27_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_gj())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "What this page does not give",
                   "Margashirsha Shukla Ekadashi",
                   "under the two names Gita Jayanti and Mokshada Ekadashi",
                   "We cite no source for the customs of this day, so this page gives none",
                   "changes by exactly 12 degrees",
                   "the tithi at Wednesday's sunrise is Dashami, at Thursday's sunrise it is Ekadashi, and at Friday's sunrise it is Dwadashi",
                   "the day on which the Ekadashi is running at sunrise, which is Thursday",
                   "This page does not say which reckoning a given almanac follows"):
        assert phrase in text, phrase
    assert re.search(r'<article[^>]*speakable-body', h)


def test_gj27_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    assert "This site's ephemeris reads the Ekadashi as beginning in the early hours of Thursday, before sunrise, and ending in the " \
        "early hours of Friday, before sunrise" in text
    assert "computed here with the Swiss Ephemeris, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for word in (r"\bnoon\b", r"sunrise at", r"sunset", r"tonight", r"pradosh", r"midnight", r"nishita", r"every reckoning agrees"):
        assert not re.search(word, text.lower()), word


def test_gj27_only_this_date_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) December\b", body)) <= {"9"}  # the Wednesday and the Friday never get a digit date
    assert text.count("9 December 2027") == 2
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2026", "2027"} and text.count("2026") == 1 and "recorded 2026-11-21" in text


def test_gj27_the_page_reuses_no_sentence_of_the_festival_row_and_says_no_reckoning_a_temple_keeps(client):
    row = _row()
    low = _text(client).lower()
    for s in _sentences(row.note_en, row.significance, row.observance):
        assert s not in low, s
    for phrase in ("two month names", "same night", "tradition places", "scripture", "as per the", "the same tithi can land"):
        assert phrase not in low, phrase


def test_gj27_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _strip_pointer(_text(client))
    body = " ".join([text, _strip_pointer(_html.unescape(_visible_template()))])
    m = BANNED.search(body)
    assert not m, m and m.group(0)
    assert "muhurat" not in re.sub(r"(?i)vivah muhurat 2027|/learn/vivah-muhurat-2027/", "", body.lower())
    for word in ("forbidden", "prohibited", "must not", "avoid"):
        assert word not in text.lower(), word


def test_gj27_the_page_does_not_give_section(client):
    text = _text(client).lower()
    assert "no clock time" in text and "no window for any rite" in text and "no custom" in text
    assert "what this page does not give" in text


def test_gj27_links_are_the_hub_the_panchang_and_the_vivah_muhurat_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/vivah-muhurat-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_MUHURAT_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_gj27_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-27 #}") and "2026-11-21" in src and "data/ was ABSENT" in src
    assert "not re-read as a primary page" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Gita", "Jayanti", "Mokshada", "Smarta", "Margashirsha", "Arjuna", "Kurukshetra", "Parana"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Smarta", "Vaishnava", "Bhagavad", "Kurukshetra", "Krishna", "Arjuna", "moksha", "liberation", "fasting", "parana",
                 "viddha", "Arunodaya", "pradosh", "midnight", "auspicious", "Agrahayana", "Guruvayur", "temple", "2028"):
        assert word in forbidden, word
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_gj27_the_date_gate_attributes_the_date_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_gj27_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Gita Jayanti 2027 page must not call the LLM or storage")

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


def test_gj27_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-gj27"' in svg and 'id="desc-gj27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    start, end = _bounds(_gj())
    origin = _sun(_gj() - timedelta(days=1))[0]  # the ticks are Wednesday's, Thursday's and Friday's sunrises, one day apart
    h0 = (start - origin).total_seconds() / 3600
    h1 = (end - origin).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x < 170 < x + w < 270
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_gj27_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_gj27_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
