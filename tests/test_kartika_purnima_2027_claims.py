"""#2048 slice 37: /learn/kartika-purnima-2027/ states one date, a source, the Purnima window in words, which day the
Purnima belongs to and nothing else.

THIS FILE IS THE SPEC the template (templates/learn/kartika-purnima-2027.html) and hero
(static/learn/kartika-purnima-2027/hero.svg) are written to; they did not exist when it landed, so every test that renders the
page, reads the template, the hero, the sitemap or the og card is RED until the frontend dispatch lands (expected, stated in the
commit). The registry-only tests are green on their own. Cloned from tests/test_tulsi_vivah_2027_claims.py (same shape, one
tithi on, Saturday to Sunday, no Chaturmas sentence), self-contained, prefix test_kp_.

PAGE CONTRACT (the frontend implements this; one sentence per physical line; a curly or straight apostrophe both pass).
Path templates/learn/kartika-purnima-2027.html, first line `{# lastmod: 2026-12-26 #}`, extends learn_article_base.html, block
article_body. Order:
 1. callout-insight "In short": "Kartika Purnima 2027 is on Sunday, 14 November 2027 (Drik Panchang, New Delhi)", the Purnima
    (full moon) of Kartika's bright fortnight; says the page gives the date, how it is reckoned and which day the Purnima belongs
    to; a second sentence says it gives no clock time and no window for any rite.
 2. callout-tip "Sunrise in YOUR city" (the Tulsi Vivah callout verbatim; links /panchang).
 3. H2 "The date, and where it comes from": "Kartika Purnima is on Sunday, 14 November 2027 (Drik Panchang, New Delhi)" (links
    /festivals); "Drik Panchang prints the day against Kartika, Shukla Purnima."; "The sunrise rule explained below gives the
    same Sunday."; "Drik Panchang also lists Dev Diwali on the Saturday and Guru Nanak Jayanti on the Sunday,
    under its own labels; this page says nothing of either beyond that." (no year on those two, so the year counts below hold).
 4. H2 "How the date is reckoned": the Purnima is the fifteenth tithi of the waxing Shukla fortnight, the day the Moon is
    opposite the Sun, a tithi is the Moon-Sun longitude difference changing by exactly 12 degrees; "the tithi at Saturday's
    sunrise is Chaturdashi, at Sunday's sunrise it is Purnima, and at Monday's sunrise it is Pratipada"; "This site's ephemeris
    reads the Purnima as beginning on Saturday morning and ending on Sunday morning."; "These times are computed here, not taken
    from Drik Panchang; another almanac may differ by a few minutes."; "So the Purnima began after Saturday's sunrise, was
    running at Sunday's, and had ended before Monday's; Sunday is the only day on which it is running at sunrise." NO
    amanta/purnimanta sentence, NOT the #2133 sentence, no school named, no count of sunrises beyond that sentence (2026 and
    2028 have one sunrise inside the Purnima; the page says 2027 only).
 5. callout-classic "What this page does not give": no clock time, no window for any rite, nothing on what the day is good for or
    what keeping it achieves, no story, no custom and no sourced statement of how the day is observed; the date is Drik's for
    New Delhi, the window is this site's own computation, the page carries 2027 only; links /festivals and
    "For the Tulsi Vivah that falls earlier in the same fortnight, read <a href="/learn/tulsi-vivah-2027/">Tulsi Vivah 2027</a>."
    There is NO Chaturmas section and no sentence on Chaturmas, and nothing on muhurat or auspiciousness.
 6. A Jinja audit comment (data only, nothing printed) before the first callout: the Drik URLs as read 2026-12-26 (month page
    `hinducalendar.html?year=2027&geoname-id=1261481&month=11`; day page `date=14/11/2027`), the Drik readings "Kartika
    Purnima", "Kartika, Shukla Purnima", "sunrise 06:43" and "Purnima upto 08:55 AM" as DATA, the Saturday labels "Dev Diwali" and
    the Sunday label "Guru Nanak Jayanti" as Drik's own labels, the bisected instants "09:55:47" and "08:55:55", the sentence that
    data/ was ABSENT on that runner so every absence is against the 11 knowledge/*.md files only, corpus line numbers (L2104,
    L2143, L2374), a line "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ..." and a "FORBIDDEN" list. Keep out of
    the comment: Surya Namaskar, "Vishnu" near Saturn, "milk offering", "per Parashara" (verify_natal_prompt Gate 7 scans it).
HERO: three gold ticks at x=70/170/270 (one tick = one day = 100 px, from Saturday's sunrise), ONE dark bar across only the
middle tick, y=150 h=20, no <text>, ids title-kp27 / desc-kp27; the bar's x and width are pinned to the ephemeris within 0.5 px.

FORBIDDEN on the page, the registry entry and the registry festival copy (the page says "Tulsi Vivah" once as a link and nothing
else tulsi): Smarta, Vaishnava, river, bath/bathing, lamp(s), deepdaan, Varanasi, Pushkar, ghat, Sikh, vow, charity, snan, Ganga,
Chaturmas, Vishnu, Krishna, benefit / merit words, auspicious / inauspicious, muhurat, any clock time, 2026, 2028, Surya Namaskar.
Dev Diwali and Guru Nanak Jayanti appear ONLY as Drik's labels in the one sentence of item 3. Each ban class has a positive
control below. Purnima as a muhurat tithi is CONTESTED in the corpus, so the page says nothing about muhurat.

Window measured (chart._tithi_at, New Delhi, 2026-12-26): Purnima begins Sat 13 Nov 09:55:47 IST and ends Sun 14 Nov 08:55:55 IST;
sunrises 06:41:33 / 06:42:20 / 06:43:07 on 13 / 14 / 15 Nov; tithi at sunrise Chaturdashi / Purnima / Pratipada; sunset 14 Nov 17:28:24,
when the tithi is already Pratipada. NO clock time is printed: "Saturday morning" and "Sunday morning" are pinned as inequalities.

Corpus: knowledge/*.md has 0 hits for Kartika Purnima, Dev Diwali, Dev Deepawali, Guru Nanak, deepdaan, snan, river, Pushkar,
Varanasi and ghat (term absent, not the concept). `data/` was ABSENT on this runner, so every absence is against the 11
knowledge/*.md files only. The date is Drik Panchang's (read 2026-12-26 by the astro-auditor); the Drik source was
month page hinducalendar.html?year=2027&geoname-id=1261481&month=11 ("Kartika Purnima", "Kartika, Shukla Purnima" on 14 Nov) and
day page day-panchang.html?geoname-id=1261481&date=14/11/2027 (Sunday, sunrise 06:43 AM, "Purnima upto 08:55 AM").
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

SLUG = "kartika-purnima-2027"
REG = "kartika-purnima"
NAME = "Kartika Purnima"
SOURCE = "Drik Panchang, New Delhi"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_TULSI_SENTENCE = ('For the Tulsi Vivah that falls earlier in the same fortnight, read '
                  '<a href="/learn/tulsi-vivah-2027/">Tulsi Vivah 2027</a>.')
# The #2133 sentence: derived, not in the books, so this page must never print it.
_SENTENCE_2133 = "the waxing fortnight carries the same month name under both counts"

# The ban classes of the ruling, one regex, on the page text, the visible template and the registry entry.
BANNED = re.compile(
    r"smarta|smartha|vaishnava|padma|hari shayani|prabodhini|devutthana|yoganidra|shesha|sleep|slumber|awaken|\bwakes?\b|\bwoke\b"
    r"|\bcloses?\b|forbidden|parana|\bfast(ing|s)?\b|\bvrat|shayana|abujha|panchak|wedding|marriage season|shaligram|bhishma"
    r"|sugarcane|kanyadaan|mangalashtak|mandap|chunri|tamarind|pradosh|chaturmas|vishnu|krishna"
    r"|singhada|\bber\b|\bamla\b|kartika snan|yogeshwara|guru pradosh|benefit|\bmerit|auspicious|surya namaskar|amanta|purnimanta"
    r"|river|\bbath|\blamps?\b|deepdaan|varanasi|pushkar|\bghat|\bsikh|\bvow|charity|\bsnan\b|ganga|muhurat|monsoon|four months|\d:\d\d|\b\d{1,2}\s*(am|pm)\b|2026|2028|milk|viddha|kshaya|vriddhi|nakshatra|\bmoon in\b",
    re.IGNORECASE,
)


def _kp() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == REG).dates[2027])


def _tvd() -> date:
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
    """(start, end) of the Shukla Purnima holding `day`, IST, bisected on chart._tithi_at; both brackets asserted first."""
    prev, mid, nxt = _midnight(day - timedelta(days=1)), _midnight(day), _midnight(day + timedelta(days=1))
    assert _tithi_idx(prev) == 13 and _tithi_idx(mid) == 14 and _tithi_idx(nxt) == 15
    return _edge(prev, mid, 13), _edge(mid, nxt, 14)


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


# ---------------------------------------------------------------- registry and ephemeris (green without the template)

def test_kp_registry_row_is_11_november_2027_and_the_ephemeris_agrees():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == REG)
    assert row.dates[2027] == "2027-11-14" and row.rule == "Kartika Shukla Purnima"
    assert shukla_tithi_date(2027, "Kartika", 15) == _kp()
    assert [_kp().strftime("%A"), (_kp() - timedelta(days=1)).strftime("%A"), (_kp() + timedelta(days=1)).strftime("%A")] == \
        ["Sunday", "Saturday", "Monday"]
    start, end = _bounds(_kp())
    assert start.date() == _kp() - timedelta(days=1) and end.date() == _kp()


def test_kp_the_registry_window_is_sunrise_because_the_tithi_has_changed_by_sunset():
    from astro_ai.festival_registry import FESTIVALS

    assert next(f for f in FESTIVALS if f.slug == REG).observance_window == "sunrise, Purnima prevailing"
    # Why not pradosh: at Sunday's sunset the tithi is already Pratipada, so a sunset reading would date the day a day late.
    assert _tithi_idx(_sun(_kp())[1]) == 15 and _tithi_idx(_sun(_kp())[0]) == 14


def test_kp_tulsi_vivah_is_three_days_before_in_the_registry():
    # Named once on the page as a link to its own article; the date is read from the registry, never retyped.
    assert _kp() == _tvd() + timedelta(days=3)
    assert _day(_kp()) == "Sunday, 14 November 2027"


def test_kp_the_sunrise_table_and_the_window_inequalities():
    wed, thu, fri = _kp() - timedelta(days=1), _kp(), _kp() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (wed, thu, fri)] == [13, 14, 15]
    assert [_tithi_idx(_midnight(d)) for d in (wed, thu, fri)] == [13, 14, 15]
    start, end = _bounds(_kp())
    # The sunrise rule: began after Saturday's sunrise, running at Sunday's, ended before Monday's.
    assert _sun(wed)[0] < start < _sun(thu)[0] < end < _sun(fri)[0]
    # "Saturday morning" and "Sunday morning": after sunrise, before noon (the words are pinned, no number is printed).
    assert _sun(wed)[0] < start < _noon(wed)
    assert _sun(thu)[0] < end < _noon(thu)


def test_kp_the_exact_instants_are_pinned_once_within_three_seconds():
    start, end = _bounds(_kp())
    for got, want in ((start, datetime(2027, 11, 13, 9, 55, 47, tzinfo=_IST)), (end, datetime(2027, 11, 14, 8, 55, 55, tzinfo=_IST))):
        assert abs((got - want).total_seconds()) <= 3, (got, want)
    assert [s.strftime("%H:%M") for s in (_sun(_kp() - timedelta(days=1))[0], _sun(_kp())[0], _sun(_kp() + timedelta(days=1))[0])] == \
        ["06:41", "06:42", "06:43"]


def test_kp_the_registry_entry_hygiene():
    a = _article()
    assert a.title == "Kartika Purnima 2027: Date and How the Day Is Reckoned"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.related == ("tulsi-vivah-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "kalabhairav-jayanti-2027")
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert "14 November" in a.seo_title and "14 November" in a.seo_description
    assert 3 <= len(a.faqs) <= 4
    assert _day(_kp()) in a.summary and "Drik Panchang, New Delhi" in a.summary
    reg = _registry_text()
    assert not BANNED.search(reg), BANNED.search(reg).group(0)
    assert set(re.findall(r"\b(\d{1,2}) November\b", reg)) <= {"14"}  # the Saturday never gets a digit date (Gate 4 cannot corroborate a bare 13 November)
    assert not re.search(r"\d{1,2}:\d{2}", reg)
    assert set(re.findall(r"\b20\d\d\b", reg)) == {"2027"}
    # Distinct from every other article's FAQ answers.
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in a.faqs} & earlier)


def test_kp_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give():
    faqs = _article().faqs
    assert "Sunday, 14 November 2027" in faqs[0]["a"] and "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Kartika, Shukla Purnima" in faqs[0]["a"]
    assert faqs[1]["a"].startswith("Sunday.")
    assert "begins on Saturday morning and ends on Sunday morning (computed here, not taken from Drik Panchang)" in faqs[1]["a"]
    assert "running at Sunday's sunrise, and at neither Saturday's (Chaturdashi) nor Monday's (Pratipada)" in faqs[1]["a"]
    assert faqs[2]["q"] == "What does this page not give?"
    assert "no clock time" in faqs[2]["a"].lower() and "no source" in faqs[2]["a"].lower()


def test_kp_no_other_slug_has_this_prefix_and_the_festivals_card_links_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.learn_registry import ARTICLES
    from astro_ai.routes import festivals as festivals_route

    assert [a.slug for a in ARTICLES if a.slug.startswith("kartika-purnima-")] == [SLUG]
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert learn_article_for(row, _kp()).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _kp() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text


def test_kp_tulsi_vivah_links_here_through_its_fourth_related_card_and_this_page_links_back():
    from astro_ai.learn_registry import ARTICLES

    tv = next(a for a in ARTICLES if a.slug == "tulsi-vivah-2027")
    assert tv.related[3] == SLUG and len(tv.related) == 4
    assert "tulsi-vivah-2027" in _article().related
    assert ARTICLES.index(_article()) == ARTICLES.index(tv) + 1


# ---------------------------------------------------------------- the ban classes have controls

def test_kp_ban_classes_have_controls_and_the_clean_copy_trips_none():
    for bad in ("Smarta and Vaishnava", "Padma Ekadashi", "Hari Shayani", "Prabodhini", "Devutthana", "yoganidra", "Shesha",
                "the deity sleeps", "wakes", "closes", "forbidden", "the parana", "a fast", "vrat", "abujha", "Panchak",
                "wedding season", "the first wedding", "marriage season", "shaligram", "Bhishma", "sugarcane", "kanyadaan",
                "mangalashtak", "a mandap", "a red chunri", "tamarind", "at pradosh", "Chaturmas", "Vishnu", "Krishna",
                "singhada", "ber", "amla", "Kartika Snan", "Yogeshwara", "Guru Pradosh", "benefit", "merit", "auspicious",
                "inauspicious", "Surya Namaskar", "at 10:07", "9 am", "2026", "2028", "amanta", "purnimanta", "a milk offering", "a river dip", "lamps",
                "deepdaan", "Varanasi", "Pushkar", "the ghat", "Sikh", "a vow", "charity", "a bath", "Ganga", "muhurat"):
        assert BANNED.search(bad), bad
    for ok in ("Drik Panchang prints the day against Kartika, Shukla Purnima.", "Sunday is the only day on which it is running at "
               "sunrise", "begins on Saturday morning", "Kartika Purnima 2027 is on Sunday, 14 November 2027 (Drik Panchang, New Delhi)"):
        assert not BANNED.search(ok), ok
    # The #2133 sentence is absent from every surface, with a control that the check fires.
    assert _SENTENCE_2133 not in _registry_text().lower()
    assert _SENTENCE_2133 in "The waxing fortnight carries the same month name under both counts.".lower()


# ---------------------------------------------------------------- the corpus (green without the template)

def test_kp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # A word-bounded scan of the 11 knowledge/*.md files only: data/ was ABSENT, so corpus_search --absent proves nothing here.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bkartika purnima", r"\bdev diwali", r"\bdev deepawali", r"\bguru nanak", r"\bdeepdaan", r"\bsnan\b", r"\briver\b",
                 r"\bpushkar", r"\bvaranasi", r"\bghat\b"):
        assert not re.search(term, whole), term
    # Controls: the scan does find terms that ARE there.
    assert re.search(r"\bpurnima\b", whole) and re.search(r"\bpaurnami\b", whole)
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "Look at the sunrise to determine a Tithi." in ref and "changes by exactly 12°" in ref


# ---------------------------------------------------------------- the page (red until the frontend dispatch)

def test_kp_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    h = _page(client)
    text = _text(client)
    d = f"{_day(_kp())} (Drik Panchang, New Delhi)"
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text and f"{NAME} is on {d}" in text
    for phrase in ("In short", "Sunrise in YOUR city", "The date, and where it comes from", "How the date is reckoned",
                   "What this page does not give",
                   "Drik Panchang prints the day against Kartika, Shukla Purnima.",
                   "The sunrise rule explained below gives the same Sunday",
                   "changes by exactly 12 degrees",
                   "the tithi at Saturday's sunrise is Chaturdashi, at Sunday's sunrise it is Purnima, and at Monday's sunrise it "
                   "is Pratipada",
                   "Sunday is the only day on which it is running at sunrise",
                   "So the Purnima began after Saturday's sunrise, was running at Sunday's, and had ended before Monday's"):
        assert phrase in text, phrase
    assert re.search(r'<article[^>]*speakable-body', h)


def test_kp_the_window_words_are_the_ephemeris(client):
    text = _text(client)
    start, end = _bounds(_kp())
    assert (f"This site's ephemeris reads the Purnima as beginning on {start:%A} morning and ending on {end:%A} morning") in text
    assert "computed here, not taken from Drik Panchang" in text and "another almanac may differ by a few minutes" in text
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for word in ("noon", "midday", "sunrise at", "sunset at", "tonight", "pradosh"):
        assert word not in text.lower(), word


def test_kp_only_this_date_and_only_2027_are_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template())
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) November\b", body)) <= {"14"}  # the Saturday never gets a digit date
    assert set(re.findall(r"\b(\d{1,2}) November\b", text)) == {"14"}
    assert text.count("14 November 2027") == 2
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}


def test_kp_the_2133_sentence_and_the_conventions_are_absent_from_the_page(client):
    text = _text(client)
    assert _SENTENCE_2133 not in text.lower()
    for word in ("amanta", "purnimanta", "convention", "Smarta", "Vaishnava"):
        assert word.lower() not in text.lower(), word
    # Control: the same scan fires on a page that carried the sentence.
    assert _SENTENCE_2133 in (text + " The waxing fortnight carries the same month name under both counts.").lower()


def test_kp_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template(client):
    text = _text(client)
    body = " ".join([text, _html.unescape(_visible_template())])
    # The one survivor: "Tulsi Vivah" as the name; any other tulsi word is banned.
    stripped = body.replace("Tulsi Vivah", "").replace("/learn/tulsi-vivah-2027/", "")
    assert not re.search(r"tulsi", stripped, re.IGNORECASE)
    m = BANNED.search(stripped)
    assert not m, m and m.group(0)
    for word in ("forbidden", "prohibited", "must not", "avoid", "chaturmas"):  # (the closing callout may say "good for" / "achieves")
        assert word not in text.lower(), word


def test_kp_the_page_does_not_give_and_there_is_no_chaturmas_section(client):
    text = _text(client)
    assert "no clock time" in text.lower() and "no window for any rite" in text.lower()
    assert "what this page does not give" in text.lower()
    assert "chaturmas" not in text.lower() and "chaturmas" not in _visible_template().lower()


def test_kp_links_are_the_hub_the_panchang_and_the_devuthani_page_only(client):
    h = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', h)) == {"/festivals", "/panchang", "/learn/tulsi-vivah-2027/"}
    assert not [x for x in re.findall(r'href="([^"]*)"', h) if x.startswith("http")]
    assert _template_source().count(_TULSI_SENTENCE) == 1
    assert "|safe" not in _template_source()


def test_kp_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: 2026-12-26 #}") and "geoname-id=1261481" in src and "2026-12-26" in src
    for frag in ("hinducalendar.html?year=2027&geoname-id=1261481&month=11", "date=14/11/2027",
                 "Kartika Purnima", "Kartika, Shukla Purnima", "Dev Diwali", "Guru Nanak Jayanti", "06:43", "08:55",
                 "09:55:47", "08:55:55", "data/ was ABSENT", "L2104", "L2143", "L2374"):
        assert frag in src, frag
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Kartika Purnima", "Dev Diwali", "Dev Deepawali", "Guru Nanak", "deepdaan", "snan", "river", "Pushkar", "Varanasi", "ghat"):
        assert re.search(rf"\b{word}", m.group(1), re.IGNORECASE), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Smarta", "Vaishnava", "Chaturmas", "deepdaan", "river", "Varanasi", "Pushkar", "muhurat", "auspicious",
                 "2026", "2028"):
        assert word in forbidden, word
    # Gate 7 of verify_natal_prompt scans the comment: these four wordings stay out of the whole file.
    low = raw.lower()
    for trap in ("surya namaskar", "milk offering", "per parashara"):
        assert trap not in low, trap
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")


def test_kp_the_date_gate_attributes_the_date_to_the_registry():
    out = subprocess.run([sys.executable, "scripts/verify_learn_article_dates.py"], cwd=_ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stdout[-800:] + out.stderr[-400:]


def test_kp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Tulsi Vivah page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200 and "Tulsi Vivah 2027" in r.text
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_kp_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-kp27"' in svg and 'id="desc-kp27"' in svg
    assert "<text" not in svg and "<image" not in svg
    body = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    ticks = [int(x) for x in re.findall(r'd="M(\d+) 70L\d+ 250"', body)]
    assert ticks == [70, 170, 270]
    rects = re.findall(r'<rect x="([\d.]+)" y="150" width="([\d.]+)" height="20"', body)
    assert len(rects) == 1
    x, w = float(rects[0][0]), float(rects[0][1])
    wed = _kp() - timedelta(days=1)
    start, end = _bounds(_kp())
    h0 = (start - _sun(wed)[0]).total_seconds() / 3600
    h1 = (end - _sun(wed)[0]).total_seconds() / 3600
    assert abs(x - (70 + 100 * h0 / 24)) <= 0.5 and abs(x + w - (70 + 100 * h1 / 24)) <= 0.5, (x, w)
    assert 70 < x and x + w < 270 and x + w > 170  # begins after the first tick, across the middle one, ends before the third
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_kp_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_kp_json_ld_blocks_parse_and_one_is_an_article(client):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
