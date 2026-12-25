"""#2048 slice 35: /learn/devuthani-ekadashi-2027/ states one date, a source, the Ekadashi window in words, which day the
Ekadashi belongs to, one sentence on Chaturmas and nothing else.

THIS FILE IS THE SPEC the template (templates/learn/devuthani-ekadashi-2027.html) and hero
(static/learn/devuthani-ekadashi-2027/hero.svg) are written to; they did not exist when it landed, so every test that renders the
page, reads the template, the hero, the sitemap or the og card is RED until the frontend dispatch lands (expected, stated in the
commit). The registry-only tests are green on their own. Adapted from tests/test_devshayani_ekadashi_2027_claims.py (same
Ekadashi, Tuesday to Wednesday, one sunrise), self-contained, prefix test_dv_.

PAGE CONTRACT (the frontend implements this; one sentence per physical line; a curly or straight apostrophe both pass).
Path templates/learn/devuthani-ekadashi-2027.html, first line `{# lastmod: 2026-12-24 #}`, extends learn_article_base.html, block
article_body. Order:
 1. callout-insight "In short": "Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027 (Drik Panchang, New Delhi)", the
    Ekadashi of Kartika's bright fortnight; says the page gives the date, how it is reckoned, which day the Ekadashi belongs to and
    what this site does and does not say about Chaturmas; a second sentence says it gives no clock time and no window for any rite.
 2. callout-tip "Sunrise in YOUR city" (the Devshayani callout verbatim; links /panchang).
 3. H2 "The date, and where it comes from": "Devuthani Ekadashi is on Wednesday, 10 November 2027 (Drik Panchang, New Delhi)" (links
    /festivals); "Drik Panchang prints the day against Kartika, Shukla Ekadashi."; "Drik Panchang for New Delhi lists Tulsi Vivah,
    the Dwadashi of the same bright fortnight, on Thursday, 11 November 2027."; "The sunrise rule explained below gives the same
    Wednesday."
 4. H2 "How the date is reckoned": the Ekadashi is the eleventh tithi of the waxing Shukla fortnight, a tithi is the Moon-Sun
    longitude difference changing by exactly 12 degrees; the tithi at Tuesday's sunrise is Dashami, at Wednesday's sunrise it is
    Ekadashi, and at Thursday's sunrise it is Dwadashi; "This site's ephemeris reads the Ekadashi as beginning on Tuesday morning and
    ending on Wednesday morning."; "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few
    minutes."; "So the Ekadashi began after Tuesday's sunrise, was running at Wednesday's, and had ended before Thursday's; Wednesday
    is the only day on which it is running at sunrise." NO amanta/purnimanta sentence and NOT the #2133 sentence; no school named.
 5. H2 "Chaturmas and the pause": exactly "We have not found a Chaturmas rule in the books this site holds; by the custom this site
    follows, the pause is lifted at Devuthani Ekadashi."
 6. callout-classic "What this page does not give": no clock time, no window for any rite, nothing on what the day is good for or
    what keeping it achieves, no story; no sourced statement of any; the date is Drik's for New Delhi, the window is this site's own
    computation, the page carries 2027 only; links /festivals and "For the Ekadashi of the Ashadha bright fortnight, read
    <a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>."
 7. A Jinja audit comment (data only, nothing printed) before the first callout: the Drik URLs as read 2026-12-24 (month page
    `hinducalendar.html?year=2027&geoname-id=1261481&month=11`; day pages for 9, 10 and 11 Nov 2027), the Drik readings "Ekadashi
    upto 09:11 AM", "sunrise 06:39", "Dashami upto 07:34", "Dwadashi upto 10:07" as DATA, the bisected instants, corpus line numbers,
    a line "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ..." and a "FORBIDDEN" list. Keep out of the comment: Surya
    Namaskar, "Vishnu" near Saturn, "milk offering", "per Parashara" (verify_natal_prompt Gate 7 scans it).
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from Tuesday's sunrise), ONE dark bar across only the middle
tick, y=150 h=20, no <text>, ids title-dv27 / desc-dv27; the bar's x and width are pinned to the ephemeris within 0.5 px.

FORBIDDEN on the page, the registry entry and the registry festival copy (name_en keeps "(Prabodhini)" as data): Smarta, Vaishnava,
Padma / Hari Shayani, Prabodhini, Devutthana, yoganidra, Shesha, sleep/wake/awaken imagery, closes, forbidden, parana, fast, vrat,
Shayana, abujha, Panchak, wedding season, tulsi customs ("Tulsi Vivah" survives once, as a date), shaligram, Bhishma, sugarcane,
singhada, ber, amla, Kartika Snan, Yogeshwara Dwadashi, Guru Pradosh, benefit / merit words, auspicious / inauspicious, any clock
time, 2026, 2028, Surya Namaskar. Each ban class has a positive control below.

Window measured (chart._tithi_at, New Delhi, 2026-12-24): Ekadashi begins Tue 9 Nov 07:35:05 IST and ends Wed 10 Nov 09:11:47 IST;
sunrises 06:38:28 / 06:39:14 / 06:40:00; tithi at sunrise 9 / 10 / 11. NO clock time is printed: the words "Tuesday morning" and
"Wednesday morning" are pinned as inequalities (Tuesday sunrise < start < 12:00; Wednesday sunrise < end < 12:00).

Corpus: knowledge/*.md has 0 hits for Devuthani, Devutthana, Prabodhini, Tulsi, shaligram, yoganidra, Bhishma, singhada, Smarta and
parana (term absent, not the concept). `data/` was ABSENT on this runner, so scripts/corpus_search.py --absent proves nothing here and
every absence is against the 11 knowledge/*.md files only. The date is Drik Panchang's (read 2026-12-24 by the astro-auditor).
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

SLUG = "devuthani-ekadashi-2027"
REG = "devuthani-ekadashi"
NAME = "Devuthani Ekadashi"
SOURCE = "Drik Panchang, New Delhi"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_CHATURMAS = ("We have not found a Chaturmas rule in the books this site holds; by the custom this site follows, the pause is "
              "lifted at Devuthani Ekadashi.")
_DEVSHAYANI_SENTENCE = ('For the Ekadashi of the Ashadha bright fortnight, read '
                        '<a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>.')
# The #2133 sentence: derived, not in the books, so this page must never print it.
_SENTENCE_2133 = "the waxing fortnight carries the same month name under both counts"

# The ban classes of the ruling, one regex, on the page text, the visible template and the registry entry.
BANNED = re.compile(
    r"smarta|smartha|vaishnava|padma|hari shayani|prabodhini|devutthana|yoganidra|shesha|sleep|slumber|awaken|\bwakes?\b|\bwoke\b"
    r"|\bcloses?\b|forbidden|parana|\bfast(ing|s)?\b|\bvrat|shayana|abujha|panchak|wedding season|shaligram|bhishma|sugarcane"
    r"|singhada|\bber\b|\bamla\b|kartika snan|yogeshwara|guru pradosh|benefit|\bmerit|auspicious|surya namaskar|amanta|purnimanta"
    r"|monsoon|four months|\d:\d\d|\b\d{1,2}\s*(am|pm)\b|2026|2028|milk|viddha|kshaya|vriddhi|nakshatra|\bmoon in\b",
    re.IGNORECASE,
)


def _ed() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == REG).dates[2027])


def _tulsi() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == "tulsi-vivah").dates[2027])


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
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Ekadashi holding `day`, IST, bisected on chart._tithi_at; both brackets asserted first."""
    prev, mid, nxt = _midnight(day - timedelta(days=1)), _midnight(day), _midnight(day + timedelta(days=1))
    assert _tithi_idx(prev) == 9 and _tithi_idx(mid) == 10 and _tithi_idx(nxt) == 11
    return _edge(prev, mid, 9), _edge(mid, nxt, 10)


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_dv_registry_row_is_10_november_2027_and_the_ephemeris_agrees():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == REG)
    assert row.dates[2027] == "2027-11-10" and row.rule == "Kartika Shukla Ekadashi"
    assert shukla_tithi_date(2027, "Kartika", 11) == _ed()
    assert [_ed().strftime("%A"), (_ed() - timedelta(days=1)).strftime("%A"), (_ed() + timedelta(days=1)).strftime("%A")] == \
        ["Wednesday", "Tuesday", "Thursday"]
    start, end = _bounds(_ed())
    assert start.date() == _ed() - timedelta(days=1) and end.date() == _ed()


def test_dv_tulsi_vivah_is_the_next_day_in_the_registry_thursday_11_november():
    # Printed once as a date only; read from the registry, never retyped.
    assert _tulsi() == _ed() + timedelta(days=1)
    assert _day(_tulsi()) == "Thursday, 11 November 2027"


def test_dv_the_sunrise_table_and_the_window_inequalities():
    tue, wed, thu = _ed() - timedelta(days=1), _ed(), _ed() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (tue, wed, thu)] == [9, 10, 11]
    assert [_tithi_idx(_midnight(d)) for d in (tue, wed, thu)] == [9, 10, 11]
    start, end = _bounds(_ed())
    # The sunrise rule: began after Tuesday's sunrise, running at Wednesday's, ended before Thursday's.
    assert _sun(tue)[0] < start < _sun(wed)[0] < end < _sun(thu)[0]
    # "Tuesday morning" and "Wednesday morning": after sunrise, before noon (the words are pinned, no number is printed).
    assert _sun(tue)[0] < start < _noon(tue)
    assert _sun(wed)[0] < end < _noon(wed)


def test_dv_the_exact_instants_are_pinned_once_within_three_seconds():
    start, end = _bounds(_ed())
    for got, want in ((start, datetime(2027, 11, 9, 7, 35, 5, tzinfo=_IST)), (end, datetime(2027, 11, 10, 9, 11, 47, tzinfo=_IST))):
        assert abs((got - want).total_seconds()) <= 3, (got, want)
    assert [s.strftime("%H:%M") for s in (_sun(_ed() - timedelta(days=1))[0], _sun(_ed())[0], _sun(_ed() + timedelta(days=1))[0])] == \
        ["06:38", "06:39", "06:40"]


# ---------------------------------------------------------------- the registry entry (green without the template)

def test_dv_registry_entry_hygiene():
    a = _article()
    assert a.title == "Devuthani Ekadashi 2027: Date and How the Day Is Reckoned"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # The fourth card is the inbound edge for tulsi-vivah-2027 (#2048 slice 36), added in the registry, not the template.
    assert a.related == ("devshayani-ekadashi-2027", "chhath-puja-2027", "vivah-muhurat-2027", "tulsi-vivah-2027")
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert "10 November" in a.seo_title and "10 November" in a.seo_description
    assert 3 <= len(a.faqs) <= 4
    assert _day(_ed()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) November\b", reg)) <= {"10"}  # the FAQs name the Ekadashi day; Tulsi Vivah's date stays off
    assert not re.search(r"\d{1,2}:\d{2}", reg)
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2027"}
    # Distinct from every other article's FAQ answers.
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)


def test_dv_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Wednesday, 10 November 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Kartika, Shukla Ekadashi" in faqs[0]["a"]
    assert faqs[1]["a"].startswith("Wednesday.")
    assert "begins on Tuesday morning and ends on Wednesday morning (computed here, not taken from Drik Panchang)" in faqs[1]["a"]
    assert "running at Wednesday's sunrise, and at neither Tuesday's nor Thursday's" in faqs[1]["a"]
    assert faqs[2]["q"] == "What does this page not give?"
    assert "this site has not found a rule in the books it holds" in faqs[2]["a"]


def test_dv_no_other_slug_has_this_prefix_and_the_festivals_card_links_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("devuthani-ekadashi-")] == [SLUG]
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert learn_article_for(row, _ed()).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _ed() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text


def test_dv_devshayani_links_here_through_its_fourth_related_card():
    from astro_ai.learn_registry import ARTICLES

    assert SLUG in next(a for a in ARTICLES if a.slug == "devshayani-ekadashi-2027").related


# ---------------------------------------------------------------- the ban classes have controls

def test_dv_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Smarta and Vaishnava", "Padma Ekadashi", "Hari Shayani", "Prabodhini", "Devutthana", "yoganidra", "Shesha",
                "the deity sleeps", "wakes", "closes", "forbidden", "the parana", "a fast", "vrat", "Shayana", "abujha", "Panchak",
                "wedding season", "shaligram", "Bhishma", "sugarcane", "singhada", "ber", "amla", "Kartika Snan", "Yogeshwara",
                "Guru Pradosh", "benefit", "merit", "auspicious", "inauspicious", "Surya Namaskar", "at 7:35", "9 am", "2026",
                "2028", "amanta", "purnimanta", "a milk offering"):
        assert BANNED.search(bad), bad
    for ok in (_CHATURMAS, "Drik Panchang for New Delhi lists Tulsi Vivah, the Dwadashi of the same bright fortnight, on Thursday, "
               "11 November 2027.", "Wednesday is the only day on which it is running at sunrise", "begins on Tuesday morning"):
        assert not BANNED.search(ok), ok
    # The #2133 sentence is absent from every surface, with a control that the check fires.
    assert _SENTENCE_2133 not in _registry_text().lower()
    assert _SENTENCE_2133 in "The waxing fortnight carries the same month name under both counts.".lower()


# ---------------------------------------------------------------- the corpus (green without the template)

def test_dv_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    ref_text = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    for term in (r"\bdevutthana", r"\bprabodhini", r"\btulsi", r"\bshaligram", r"\byoganidra", r"\bbhishma", r"\bsinghada",
                 r"\bsmarta", r"\bparana\b", r"\bshayana", r"\bkartika snan"):
        assert not re.search(term, whole), term
    # "Devuthani" is on exactly TWO lines of vedic_reference.md, both audit rows that record it as 0 hits (L3111, L3117).
    hits = [ln.lower() for ln in ref_text.splitlines() if re.search(r"\bdevuth", ln.lower())]
    assert len(hits) == 2 and all("0 hit" in h or "unsourced" in h for h in hits), hits
    # Controls: the scan does find terms that ARE there; Chaturmas is a Raman/Rao audit row, not a rule this page states.
    assert re.search(r"\bchaturmas\b", whole) and re.search(r"\bpanchak\b", whole) and re.search(r"\babujha\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref
    assert "Ekadashi-as-fasting" in ref  # L2781: the books do NOT source the fast, so the page says nothing of one


# ---------------------------------------------------------------- the page (red until the frontend dispatch)

def test_dv_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_ed())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "Chaturmas and the pause", "What this page does not give",
                   "Drik Panchang prints the day against Kartika, Shukla Ekadashi.",
                   f"Drik Panchang for New Delhi lists Tulsi Vivah, the Dwadashi of the same bright fortnight, on {_day(_tulsi())}.",
                   "The sunrise rule explained below gives the same Wednesday",
                   "changes by exactly 12 degrees",
                   "the tithi at Tuesday's sunrise is Dashami, at Wednesday's sunrise it is Ekadashi, and at Thursday's sunrise it "
                   "is Dwadashi",
                   "Wednesday is the only day on which it is running at sunrise",
                   "So the Ekadashi began after Tuesday's sunrise, was running at Wednesday's, and had ended before Thursday's",
                   _CHATURMAS):
        assert phrase in text, phrase
    assert re.search(r'<article[^>]*speakable-body', h)


def test_dv_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    start, end = _bounds(_ed())
    assert (f"This site's ephemeris reads the Ekadashi as beginning on {start:%A} morning and ending on {end:%A} morning") in text
    assert "computed here, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for word in ("noon", "midday", "sunrise at", "sunset at", "tonight", "pradosh"):
        assert word not in text.lower(), word


def test_dv_only_these_dates_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) November\b", body)) <= {str(_ed().day), str(_tulsi().day)}
    assert set(re.findall(r"\b(\d{1,2}) November\b", text)) == {"10", "11"}
    assert text.count("11 November 2027") == 1 and text.count("Tulsi Vivah") == 1
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}


def test_dv_the_2133_sentence_and_the_conventions_are_absent_from_the_page(client):
    text = _text(client)
    assert _SENTENCE_2133 not in text.lower()
    for word in ("amanta", "purnimanta", "convention", "Smarta", "Vaishnava"):
        assert word.lower() not in text.lower(), word
    # Control: the same scan fires on a page that carried the sentence.
    assert _SENTENCE_2133 in (text + " The waxing fortnight carries the same month name under both counts.").lower()


def test_dv_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _text(client)
    body = " ".join([text, _html.unescape(_visible_template())])
    # The one survivor: "Tulsi Vivah" as a date, once; any other tulsi word is banned.
    stripped = body.replace("Tulsi Vivah", "")
    assert not re.search(r"tulsi", stripped, re.IGNORECASE)
    m = BANNED.search(stripped)
    assert not m, m and m.group(0)
    for word in ("forbidden", "prohibited", "must not", "avoid"):  # (the closing callout may say "good for" / "achieves")
        assert word not in text.lower(), word


def test_dv_the_page_does_not_give_and_chaturmas_is_one_sentence(client):
    text = _text(client)
    assert text.count(_CHATURMAS) == 1 and text.lower().count("chaturmas") == 3  # heading, the sentence, the callout line
    assert "no clock time" in text.lower() and "no window for any rite" in text.lower()
    assert "what this page does not give" in text.lower()


def test_dv_links_are_the_hub_the_panchang_and_the_devshayani_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/devshayani-ekadashi-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_DEVSHAYANI_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_dv_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-24 #}") and "geoname-id=1261481" in src and "2026-12-24" in src
    for frag in ("hinducalendar.html?year=2027&geoname-id=1261481&month=11", "date=09/11/2027", "date=10/11/2027", "date=11/11/2027",
                 "09:11 AM", "06:39", "07:34", "10:07", "07:35:05", "09:11:47", "L2781"):
        assert frag in src, frag
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Devuthani", "Prabodhini", "Tulsi", "shaligram", "yoganidra", "Smarta"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Smarta", "Vaishnava", "Prabodhini", "yoganidra", "parana", "abujha", "Panchak", "shaligram", "2026", "2028"):
        assert word in forbidden, word
    # Gate 7 of verify_natal_prompt scans the comment: these four wordings stay out of the whole file.
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_dv_the_date_gate_attributes_both_dates_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_dv_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Devuthani Ekadashi page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200 and "Devuthani Ekadashi 2027" in r.text
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_dv_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-dv27"' in svg and 'id="desc-dv27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    tue = _ed() - timedelta(days=1)
    start, end = _bounds(_ed())
    h0 = (start - _sun(tue)[0]).total_seconds() / 3600
    h1 = (end - _sun(tue)[0]).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x and x + w < 270 and x + w > 170  # begins after the first tick, across the middle one, ends before the third
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_dv_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_dv_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
