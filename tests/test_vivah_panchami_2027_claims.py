"""#2048 slice 39: /learn/vivah-panchami-2027/ states one date, a source, the Panchami window in words, which day the Panchami
belongs to and nothing else.

THIS FILE IS THE SPEC the template (templates/learn/vivah-panchami-2027.html) and hero (static/learn/vivah-panchami-2027/hero.svg)
are written to; they did not exist when it landed, so every test that renders the page, reads the template, the hero, the sitemap or
the og card is RED until the frontend dispatch lands (expected, stated in the commit). The registry-only tests are green on their
own. Cloned from tests/test_kalabhairav_jayanti_2027_claims.py, self-contained, prefix test_vp_.

PAGE CONTRACT (the frontend implements this; one sentence per physical line; a curly or straight apostrophe both pass).
Path templates/learn/vivah-panchami-2027.html, first line `{# lastmod: 2026-12-27 #}`, extends learn_article_base.html, block
article_body. Order:
 1. callout-insight "In short": "Vivah Panchami 2027 is on Friday, 3 December 2027 (Drik Panchang, New Delhi)", the Shukla Panchami
    (fifth tithi of the bright fortnight); says the page gives the date, how it is reckoned and why it is Friday and not Thursday (no ordinal digits);
    a second sentence says it gives no clock time, no window for any rite and no custom.
 2. callout-tip "Sunrise in YOUR city" (the Kalabhairav Jayanti callout verbatim; links /panchang).
 3. H2 "The date, and where it comes from": "Vivah Panchami is on Friday, 3 December 2027 (Drik Panchang, New Delhi)" (links
    /festivals); "Drik Panchang prints the day against Margashirsha Shukla Panchami, the fifth tithi of the bright fortnight.";
    "The Drik Panchang reading was recorded 2026-11-21; the tithi times below are computed here." and "The day is observed as the day
    of the wedding of Rama and Sita." and "We cite no source for the customs of this day, so this page gives none." The page never
    says "tradition places", "scripture says" or any custom.
 4. H2 "How the date is reckoned": the Panchami is the fifth tithi of the bright fortnight, a tithi is the Moon-Sun longitude
    difference changing by exactly 12 degrees; "the tithi at Thursday's sunrise is Chaturthi, at Friday's sunrise it is Panchami, and
    at Saturday's sunrise it is Shashthi"; "This site's ephemeris reads the Panchami as beginning on Thursday afternoon and ending on
    Friday afternoon."; "These times are computed here with the Swiss Ephemeris, not taken from Drik Panchang; another almanac may
    differ by a few minutes."; "The date above is the day on which the Panchami is running at midday, which is Friday."; "On Thursday
    the Panchami begins only after midday."; "This page does not say which reckoning a given almanac follows." No other rule (sunset,
    pradosh, sunrise-only) is stated as the date's rule.
 5. callout-classic "What this page does not give": no clock time, no window for any rite, nothing on what the day is good for or
    what keeping it achieves, no story, no custom; the date is Drik's for New Delhi, the window is this site's own computation, the
    page carries 2027 only; links /festivals and "For the wedding season, read <a href="/learn/vivah-muhurat-2027/">Vivah Muhurat
    2027</a>." Nothing on auspiciousness, and the page makes no muhurat claim of its own.
 6. A Jinja audit comment (data only) before the first callout: the Drik reading as recorded 2026-11-21, that Drik was not re-read as
    a primary page 2026-12-27, the bisected instants, that data/ was ABSENT so every absence is against the 11 knowledge/*.md files
    only, a line "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ..." and a "FORBIDDEN" list.
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from THURSDAY's sunrise), ONE dark bar across only the middle
tick, y=150 h=20, no <text>, ids title-vp27 / desc-vp27; the bar's x and width are pinned to the ephemeris within 0.5 px.

Window measured (chart._tithi_at, New Delhi, 2026-12-27): Panchami begins Thu 2 Dec 13:44 IST and ends Fri 3 Dec 16:14 IST; sunrises
06:56 / 06:57 / 06:58 on 2 / 3 / 4 Dec give Chaturthi / Panchami / Shashthi; sunset 2 Dec 17:24 is already Panchami, 3 Dec 17:24
Shashthi. NO clock time is printed on the page: "Thursday afternoon" and "Friday afternoon" are pinned as inequalities.

Corpus: knowledge/*.md has 0 hits for Sita, Janakpur, Ayodhya, Ramcharitmanas, Ramayana, Margashirsha, Tulsidas (term absent, not the
concept). `data/` was ABSENT on this runner. The date is Drik Panchang's (recorded 2026-11-21; Drik not re-read as a primary page
2026-12-27). Month naming: Margashirsha Shukla is named the same by purnimanta and amanta almanacs, so the page never says "the same
night under two month names".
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

SLUG = "vivah-panchami-2027"
REG = "vivah-panchami"
NAME = "Vivah Panchami"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_MUHURAT_SENTENCE = 'For the wedding season, read <a href="/learn/vivah-muhurat-2027/">Vivah Muhurat 2027</a>.'

# "muhurat" is banned in the page BODY only; the page's one pointer to the vivah-muhurat page is the pinned sentence above and its
# link text, removed before this regex runs on the page (see _strip_pointer).
BANNED = re.compile(
    r"smarta|smartha|vaishnava|temple|janakpur|ayodhya|ramcharit|ramayan|tulsidas|bhajan|kirtan|prasad|procession|dressed|\bstage[ds]?\b"
    r"|re-enact|scripture|tradition places|same night|\bvigil|\blamps?\b|\bfast(ing|s)?\b|\bvrat|\bpuja|worship|devotee"
    r"|pradosh|nishita|midnight|auspicious|benefit|\bmerit|\bvow|charity|abujha|panchak|new work|protect|\d:\d\d"
    r"|\b\d{1,2}\s*(am|pm)\b|2028|nakshatra|viddha|kshaya|vriddhi|sunset",
    re.IGNORECASE,
)


def _vp() -> date:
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


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Panchami (0-based index 4) that is running at midday on `day`, IST, bisected on chart._tithi_at.
    It begins on the day before and ends on `day`."""
    prev = day - timedelta(days=1)
    assert _tithi_idx(_at(prev, 6)) == 3 and _tithi_idx(_at(prev, 20)) == 4  # Chaturthi in the morning, Panchami in the evening
    assert _tithi_idx(_at(day, 6)) == 4 and _tithi_idx(_at(day, 20)) == 5
    return _edge(_at(prev, 6), _at(prev, 20), 3), _edge(_at(day, 6), _at(day, 20), 4)


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_vp_registry_row_is_3_december_2027_and_the_ephemeris_agrees():
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == REG)
    assert row.dates[2027] == "2027-12-03" and row.observance_window == "madhyahna"
    assert [_vp().strftime("%A"), (_vp() - timedelta(days=1)).strftime("%A"), (_vp() + timedelta(days=1)).strftime("%A")] == \
        ["Friday", "Thursday", "Saturday"]
    start, end = _bounds(_vp())
    assert start.date() == _vp() - timedelta(days=1) and end.date() == _vp()


def test_vp_the_date_is_the_panchami_running_at_midday_and_thursday_is_not():
    # Friday: Panchami at sunrise and at midday. Thursday: Chaturthi at sunrise and at midday, Panchami only from the afternoon.
    thu, fri, sat = _vp() - timedelta(days=1), _vp(), _vp() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (thu, fri, sat)] == [3, 4, 5]
    assert [_tithi_idx(_at(thu, 12)), _tithi_idx(_at(fri, 12))] == [3, 4]
    assert _tithi_idx(_sun(thu)[1]) == 4 and _tithi_idx(_sun(fri)[1]) == 5  # Thursday's sunset is Panchami; the page states no sunset rule


def test_vp_the_window_inequalities():
    thu, fri = _vp() - timedelta(days=1), _vp()
    start, end = _bounds(_vp())
    assert _at(thu, 12) < start < _sun(thu)[1]  # "Thursday afternoon": after midday, before sunset
    assert _at(fri, 12) < end < _sun(fri)[1]  # "Friday afternoon"
    assert start.date() == thu and end.date() == fri


def test_vp_the_exact_instants_are_pinned_once_within_three_minutes():
    start, end = _bounds(_vp())
    for got, want in ((start, datetime(2027, 12, 2, 13, 45, tzinfo=_IST)), (end, datetime(2027, 12, 3, 16, 14, tzinfo=_IST))):
        assert abs((got - want).total_seconds()) <= 180, (got, want)


def test_vp_the_registry_entry_hygiene():
    a = _article()
    assert a.title == "Vivah Panchami 2027: Date and Which Day It Is"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.related == ("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "gita-jayanti-2027")  # 4th card: slice 40's inbound edge
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert "3 December" in a.seo_title and "3 December" in a.seo_description
    assert 3 <= len(a.faqs) <= 4
    assert _day(_vp()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) December\b", reg)) <= {"3"}  # the Thursday never gets a digit date
    assert not re.search(r"\d{1,2}:\d{2}", reg)
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2026", "2027"} and reg.count("2026") == 1 and "recorded 2026-11-21" in reg
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)


def test_vp_faqs_state_the_date_the_which_day_answer_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Friday, 3 December 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Shukla Panchami" in faqs[0]["a"] and "bright fortnight of Margashirsha" in faqs[0]["a"]
    assert faqs[1]["a"].startswith("Friday")
    assert "begins on Thursday afternoon and ends on Friday afternoon (computed here with the Swiss Ephemeris, not taken " \
        "from Drik Panchang)" in faqs[1]["a"]
    assert "does not say which reckoning a given almanac follows" in faqs[1]["a"]
    assert faqs[2]["q"] == "What does this page not give?"
    assert "no clock time" in faqs[2]["a"].lower() and "no custom" in faqs[2]["a"].lower() and "no source" in faqs[2]["a"].lower()


def test_vp_no_other_slug_has_this_prefix_and_the_festivals_card_links_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("vivah-panchami-")] == [SLUG]
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert learn_article_for(row, _vp()).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _vp() - timedelta(days=8))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text


def test_vp_kalabhairav_links_here_through_its_fourth_related_card_and_this_page_links_back():
    from astro_ai.learn_registry import ARTICLES

    kb = next(a for a in ARTICLES if a.slug == "kalabhairav-jayanti-2027")
    assert kb.related[3] == SLUG and len(kb.related) == 4
    assert "kalabhairav-jayanti-2027" in _article().related
    assert ARTICLES.index(_article()) == ARTICLES.index(kb) + 1
    assert ARTICLES.index(_article()) < next(i for i, a in enumerate(ARTICLES) if a.slug == "raksha-bandhan-2027")


def test_vp_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Smarta and Vaishnava", "the Rama temple", "Janakpur", "Ayodhya", "the Ramcharitmanas", "the Ramayana", "bhajan",
                "kirtan", "prasad", "a procession", "dressed as bride", "a staged wedding", "re-enacted", "scripture says",
                "tradition places", "the same night", "a vigil", "a lamp", "a fast", "vrat", "a puja", "worship", "devotees",
                "at pradosh", "nishita", "at midnight", "auspicious", "benefit", "merit", "a vow", "charity", "abujha", "Panchak",
                "start new work", "protects", "at 10:07", "9 am", "2028", "at sunset"):
        assert BANNED.search(bad), bad
    for ok in ("Drik Panchang prints the day against Margashirsha Shukla Panchami.", "begins on Thursday afternoon",
               "Vivah Panchami 2027 is on Friday, 3 December 2027 (Drik Panchang, New Delhi)", "recorded 2026-11-21",
               "The day is observed as the day of the wedding of Rama and Sita."):
        assert not BANNED.search(ok), ok


def test_vp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bsita\b", r"\bjanakpur", r"\bayodhya", r"\bramcharitmanas", r"\bramayana", r"\bmargashirsha", r"\btulsidas"):
        assert not re.search(term, whole), term
    # Controls: the scan does find terms that ARE there (Rama as the Sun's deity, the fifth tithi row).
    assert re.search(r"\brama\b", whole) and re.search(r"\bpanchami\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 5th | 20th | Panchami | Jupiter |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref


# ---------------------------------------------------------------- the page (red until the frontend dispatch)

def test_vp_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_vp())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "What this page does not give",
                   "Margashirsha Shukla Panchami",
                   "The day is observed as the day of the wedding of Rama and Sita",
                   "We cite no source for the customs of this day, so this page gives none",
                   "changes by exactly 12 degrees",
                   "the tithi at Thursday's sunrise is Chaturthi, at Friday's sunrise it is Panchami, and at Saturday's sunrise it is Shashthi",
                   "the day on which the Panchami is running at midday, which is Friday",
                   "On Thursday the Panchami begins only after midday",
                   "This page does not say which reckoning a given almanac follows"):
        assert phrase in text, phrase
    assert re.search(r'<article[^>]*speakable-body', h)


def test_vp_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    assert "This site's ephemeris reads the Panchami as beginning on Thursday afternoon and ending on Friday afternoon" in text
    assert "computed here with the Swiss Ephemeris, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    # "noon" is word-bounded: "afternoon" is the pinned wording and contains it.
    for word in (r"\bnoon\b", r"sunrise at", r"sunset", r"tonight", r"pradosh", r"midnight", r"nishita"):
        assert not re.search(word, text.lower()), word
    assert re.search(r"\bnoon\b", "at noon") and not re.search(r"\bnoon\b", "Thursday afternoon")  # control


def test_vp_only_this_date_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) December\b", body)) <= {"3"}  # the Thursday never gets a digit date
    assert text.count("3 December 2027") == 2
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2026", "2027"} and text.count("2026") == 1 and "recorded 2026-11-21" in text


def test_vp_the_page_does_not_say_two_month_names_or_which_reckoning_a_temple_keeps(client):
    low = _text(client).lower()
    for phrase in ("two month names", "same night", "purnimanta", "amanta", "tradition places", "scripture", "as per the"):
        assert phrase not in low, phrase
    assert "two month names" in "the same night under two month names"  # control


def test_vp_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _strip_pointer(_text(client))
    body = " ".join([text, _strip_pointer(_html.unescape(_visible_template()))])
    m = BANNED.search(body)
    assert not m, m and m.group(0)
    assert "muhurat" not in re.sub(r"(?i)vivah muhurat 2027|/learn/vivah-muhurat-2027/", "", body.lower())
    for word in ("forbidden", "prohibited", "must not", "avoid"):
        assert word not in text.lower(), word


def test_vp_the_page_does_not_give_section(client):
    text = _text(client).lower()
    assert "no clock time" in text and "no window for any rite" in text and "no custom" in text
    assert "what this page does not give" in text


def test_vp_links_are_the_hub_the_panchang_and_the_vivah_muhurat_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/vivah-muhurat-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_MUHURAT_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_vp_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-27 #}") and "2026-11-21" in src and "data/ was ABSENT" in src
    assert "not re-read as a primary page" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Sita", "Janakpur", "Ayodhya", "Ramcharitmanas"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Janakpur", "Ayodhya", "Ramcharitmanas", "procession", "bhajan", "prasad", "pradosh", "auspicious", "2028"):
        assert word in forbidden, word
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_vp_the_date_gate_attributes_the_date_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_vp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Vivah Panchami page must not call the LLM or storage")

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


def test_vp_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-vp27"' in svg and 'id="desc-vp27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    start, end = _bounds(_vp())
    origin = _sun(_vp() - timedelta(days=1))[0]  # the ticks are Thursday's, Friday's and Saturday's sunrises, one day apart
    h0 = (start - origin).total_seconds() / 3600
    h1 = (end - origin).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x < 170 < x + w < 270
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_vp_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_vp_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
