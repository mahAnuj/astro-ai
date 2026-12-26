"""#1749 (slice 16): /learn/guru-purnima-2027/ states one date, a source, a computed Purnima window in words, the
sunrise rule that gives Sunday, and one disclosed Saturday sentence, and nothing else.

The date is NOT retyped here: Guru Purnima is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `tests/festival_dates_expected.json` and `chart._tithi_at`. The weekdays are computed. The
Purnima start and end are bisected from `chart._tithi_at` (0-based Shukla index: 13 Chaturdashi, 14 Purnima, 15 first
tithi of the waning fortnight). Measured 2026-12-15 (New Delhi, Lahiri): start Saturday 2027-07-17 18:48:40 IST, end
Sunday 2027-07-18 21:14:57 IST; sunrises Saturday 05:33:54, Sunday 05:34:25, Monday 05:34:57; tithi at those sunrises
13 / 14 / 15; Saturday's sunset 19:20:30 (the Purnima begins 32 minutes BEFORE it), Sunday's sunset 19:20:08. Exactly one
sunrise (Sunday's) falls inside the Purnima. The page prints no clock time and no duration.

ASTRO-AUDITOR RULING 2026-12-15, CLEAR-WITH-DISCLOSURE: sentences S1-S9 (and the optional S2b) are the auditor's,
pinned verbatim here (the page writes the apostrophe as a typographic one, &rsquo;, house style). S1 and S7 each stand
alone in a paragraph of their own; S7 is the Saturday disclosure, with no leading connective and no reason word.

TWO THINGS HANDLED IN THE OPEN, not hidden:
 (1) The auditor's rule says "no reason word (because, since, so, hence, therefore) in any sentence naming Saturday",
     but the auditor's own verbatim S6 begins "So the Purnima began after Saturday's sunrise ...". S6 is shipped
     verbatim (it is the same sentence the Raksha Bandhan page carries with Monday). The reason-word rule is therefore
     applied to S7 and to every OTHER sentence naming Saturday; S4, S5 and S6 are the auditor's own wording and are the
     carve-out. test_gp_the_saturday_disclosure_is_one_sentence_with_no_reason_and_no_sunset pins exactly that and
     fails if a fifth Saturday sentence appears or if S6 ever stops being the only "So".
 (2) S5 reads "beginning in the evening on Saturday and ending in the evening on Sunday, after sunset". "After sunset"
     parses most naturally onto the Sunday end (true: 1h55m after), but a reader can attach it to both, and the
     Saturday start is BEFORE sunset. The sentence is binding and is not reworded; the test pins the ephemeris fact
     (start < Saturday's sunset) and that the page says "after sunset" exactly once and never says the Purnima begins
     "after sunset" or "at night". Recorded as a known risk in docs/decisions/2026-12-15-1749-guru-purnima-2027.md.

The ban list GP_BAN is written fresh for this page and is deliberately NOT a copy of the slice 6-15 lists. It is the
auditor's FORBIDDEN list, class by class, and is never loosened: the exact name `Guru Purnima` is removed by a
counted strip (one mention, in S1), not by a regex exemption; `evening`, `sunset`, `rite` and `story` are the words
the auditor's own sentences print, so they are count-pinned instead of banned.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (L2106-2112), paksha (L2118-2121), Rao
Table 3 (Purnima the 15th tithi, L2143), the sunrise rule and a tithi spanning two civil days (L2374-2389), amanta
against purnimanta (L2406-2419). The festival, Ashadha as a lunar month name, Vyasa, Chaturmas and every custom are
absent from knowledge/*.md (data/ absent: against knowledge/*.md only). Drik Panchang was read by the auditor on
2026-12-15 as WebFetch summaries (Sunday 18 July 2027); no Drik clock time is printed.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "guru-purnima-2027"
NAME = "Guru Purnima"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

# The auditor's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = ("Guru Purnima 2027 is on Sunday, 18 July 2027 (Drik Panchang, New Delhi), the Purnima of Ashadha’s bright "
      "fortnight.")
S2 = "Drik Panchang prints the day against Ashadha, Shukla Purnima."
S2B = "The sunrise rule explained below gives the same Sunday."
S3 = ("Purnima is the fifteenth tithi, the last of the waxing, Shukla, fortnight. A tithi is a period in which the "
      "difference between the longitudes of the Moon and the Sun changes by exactly 12 degrees.")
S4 = ("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that "
      "rule the tithi at Saturday’s sunrise is Chaturdashi, at Sunday’s sunrise it is Purnima, and at Monday’s "
      "sunrise it is the first tithi of the waning fortnight.")
S5 = ("This site’s ephemeris reads the Purnima as beginning in the evening on Saturday and ending in the evening on "
      "Sunday, after sunset. These times are computed here, not taken from Drik Panchang; another almanac may differ "
      "by a few minutes.")
S6 = ("So the Purnima began after Saturday’s sunrise, was running at Sunday’s, and had ended before Monday’s; Sunday "
      "is the only day on which it is running at sunrise.")
S7 = "The Purnima also begins on Saturday, in the evening; this page uses the sunrise rule and no other."
S8 = ("This site’s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
      "other way, purnimanta, in which a month ends with the end of the waxing fortnight. On this site’s reading of the two month-end conventions, the waxing fortnight "
      "carries the same month name under both counts, so Ashadha Purnima is the same day under either; this page "
      "follows the amanta count.")
S9_HEAD = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good "
           "for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of "
           "any of these, and a time that differs by city is better read from a local panchang than from a general "
           "page.")
S9_TAIL = "The date is Drik Panchang’s for New Delhi. The Purnima start and end are this site’s own computation, given in words"
S9 = S9_HEAD + " " + S9_TAIL + ", and the page carries 2027 only."
_FESTIVALS_SENTENCE = "For the other dates this site tracks, see the festivals page."
# The one outbound sentence (dateless; its only digits are the target's own year) and the one inbound sentence on
# the Devshayani Ekadashi 2027 page. Stripped from the ban scans by COUNT, never by a regex exemption.
_DEV_SENTENCE = ('For an earlier festival of the same bright fortnight, read '
                 '<a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>.')
_GP_INBOUND = ('For the Purnima of the same bright fortnight, read <a href="/learn/guru-purnima-2027/">'
               'Guru Purnima 2027</a>.')

# The auditor's FORBIDDEN list (2026-12-15), one class per line. Written fresh for this page (see the docstring).
GP_BAN = re.compile(
    # the Vyasa story and the Buddhist first sermon
    r"vyas|mahabharat|sarnath|buddh|sermon|asalha|asadha"
    # every guru-disciple custom (the name itself is removed by a counted strip first)
    r"|reveren|\brevere|disciple|teacher|student|\bguru"
    r"|\brites\b|ritual|worship|puja|pooja|vrata|\bfast|\bbath|snan|sankalp|padukas|dakshina|offering|mantra"
    r"|donat|charity|remed"
    # the meaning of the words
    r"|meaning|translat|\bmeans\b"
    # Jupiter and the planets
    r"|jupiter|brihaspati|thursday|karaka|strongest|energy|blessing|\byoga|chandala"
    r"|\bsaturn\b|lord of|ruled by"
    # Chaturmas and Devshayani as an event or a cause
    r"|chaturmas|four months|monsoon|monastic|\bpause|stay in one|hari shayani|padma|vishnu|ekadashi|devshayani"
    # value words
    r"|auspicious|benefit|\bmerit"
    # time words and windows the page does not use
    r"|midday|\bnoon|afternoon|midnight|\bnight\b|pradosh|nishita|madhyahna|aparahna|brahma|rahu|abhijit|muhurat"
    r"|muhurta"
    # begin-day conventions and schools
    r"|kshaya|vriddhi|viddha|\bgap\b|begin-day|smarta|vaishnava|iskcon|nepal|sri lanka|\bthai\b"
    # claims
    r"|every (almanac|reckoning)|most of saturday|no school differs|only rule|sunrise rule is the only"
    # months, signs, stars and the Moon's appearance
    r"|adhik|intercalary|jyeshtha|shravana|\brasi\b|nakshatra|\bsign\b|full moon|\bmoon day|tides?\b|sleep|behaviou?r"
    # the first tithi of the waning fortnight is never named
    r"|pratipada|krishna"
    # neighbouring festivals
    r"|raksha|nag panchami|janmashtami|ganesh|dattatreya|\bgita\b|kartika|devuthani|jagannath|diwali|ashadh?i\b",
    re.IGNORECASE,
)
_REASON = re.compile(r"because|since|hence|therefore|\bso\b|sunset|midnight|pradosh|gap|begin-day", re.IGNORECASE)


def _gp_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "guru-purnima").dates[2027]


def _gp() -> date:
    return date.fromisoformat(_gp_iso())


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    # Inline tags vanish (so "<strong>...</strong>," and "<a>...</a>." keep their punctuation); block tags are a space.
    html = re.sub(r"</?(strong|em|a)\b[^>]*>", "", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _template_nocomment() -> str:
    """Template source with Jinja comments removed: the repro comment names dates, sources and the words the page
    itself must not print."""
    return re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)


def _visible_template_text() -> str:
    return _html.unescape(_squash(_template_nocomment()))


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
                    + [f["q"] + " " + f["a"] for f in a.faqs]).replace("'", "’")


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


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Purnima, in IST, by bisection on chart._tithi_at (index 13 -> 14 at the start, 14 -> 15 at
    the end). Every bracket is asserted before bisecting: Saturday 00:00 and noon are index 13 (so the start is after
    Saturday noon), Sunday 00:00 is 14, Sunday noon is 14, Monday 00:00 is 15."""
    sun = _gp()
    sat, mon = sun - timedelta(days=1), sun + timedelta(days=1)
    assert _tithi_idx(_midnight(sat)) == 13 and _tithi_idx(_noon(sat)) == 13
    assert _tithi_idx(_midnight(sun)) == 14 and _tithi_idx(_noon(sun)) == 14
    assert _tithi_idx(_midnight(mon)) == 15
    return _edge(_noon(sat), _midnight(sun), 13), _edge(_noon(sun), _midnight(mon), 14)


def _scan_text(rendered: str) -> str:
    """Rendered or template text with the exact name removed by a COUNTED match (once, in S1), so a stray extra
    mention cannot hide behind the strip."""
    assert rendered.count(NAME) == 1
    return rendered.replace(NAME, "")


def _strip_dev(raw: str) -> str:
    """Remove the Devshayani outbound sentence by COUNT (exactly one), before squashing."""
    assert raw.count(_DEV_SENTENCE) == 1
    return raw.replace(_DEV_SENTENCE, "")


def test_gp_registry_row_is_18_july_2027_and_the_ephemeris_places_one_sunrise_inside_the_purnima():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "guru-purnima")
    assert _gp_iso() == "2027-07-18" and row.rule == "Ashadha Purnima"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["guru-purnima"]
    assert expected["dates"]["2027"] == _gp_iso()
    sun = _gp()
    sat, mon = sun - timedelta(days=1), sun + timedelta(days=1)
    assert (sat.strftime("%A"), sun.strftime("%A"), mon.strftime("%A")) == ("Saturday", "Sunday", "Monday")
    assert sun.strftime("%-d %B %Y") == "18 July 2027"
    start, end = _bounds()
    assert start.date() == sat and end.date() == sun
    # The bounds are the bounds: the tithi on either side of each.
    assert _tithi_idx(start - timedelta(seconds=2)) == 13 and _tithi_idx(start + timedelta(seconds=2)) == 14
    assert _tithi_idx(end - timedelta(seconds=2)) == 14 and _tithi_idx(end + timedelta(seconds=2)) == 15
    # "in the evening on Saturday" and "in the evening on Sunday, after sunset", as inequalities.
    assert _midnight(sat) + timedelta(hours=18) < start < _midnight(sat) + timedelta(hours=19)
    assert _midnight(sun) + timedelta(hours=21) < end < _midnight(sun) + timedelta(hours=21, minutes=30)
    # The Saturday start is BEFORE Saturday's sunset, by under an hour: S5's "after sunset" cannot be read onto it,
    # so the page must never say the Purnima begins after sunset (the 32-minute margin).
    assert start < _sun(sat)[1] and timedelta(0) < _sun(sat)[1] - start < timedelta(minutes=60)
    # The Sunday end is after Sunday's sunset, which is what S5's "after sunset" says.
    assert _sun(sun)[1] < end
    # The tithi at each sunrise, and exactly one sunrise instant inside the Purnima (S6's premise).
    assert [_tithi_idx(_sun(d)[0]) for d in (sat, sun, mon)] == [13, 14, 15]
    assert [d for d in (sat, sun, mon) if start <= _sun(d)[0] <= end] == [sun]
    # DATA: no sourced reckoning (sunrise, noon, 00:00) picks any day but Sunday.
    assert [_tithi_idx(_noon(d)) for d in (sat, sun, mon)] == [13, 14, 15]
    assert [_tithi_idx(_midnight(d)) for d in (sat, sun, mon)] == [13, 14, 15]
    # Controls: Saturday's and Monday's sunrises are outside the window.
    assert not (start <= _sun(sat)[0] <= end) and not (start <= _sun(mon)[0] <= end)
    # DATA pins, never asserted on the page: no Adhika month in 2027, and lunar_dates agrees with the sunrise table.
    assert adhik_maas.intercalary_months(2027) == ()
    assert shukla_tithi_date(2027, "Ashadha", 15) == sun
    assert shukla_tithi_date(2027, "Ashadha", 15, "madhyahna") == sun


def test_gp_page_states_each_auditor_sentence_once_and_s1_and_s7_stand_alone(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for name, sentence in (("S1", S1), ("S2", S2), ("S2b", S2B), ("S3", S3), ("S4", S4), ("S5", S5), ("S6", S6),
                           ("S7", S7), ("S8", S8), ("S9", S9)):
        assert text.count(sentence) == 1, name
        assert template.count(sentence) == 1, name
    paragraphs = [_html.unescape(_squash(p)).strip() for p in re.findall(r"<p>(.*?)</p>", _article_element(html),
                                                                       flags=re.S)]
    # S1 and S7 are the WHOLE text of their own paragraph, S7 with no leading connective.
    assert paragraphs.count(S1) == 1 and paragraphs.count(S7) == 1
    assert not S7.startswith(("So ", "And ", "But ", "Because ", "Since ", "Therefore ", "Also "))
    for name, sentence in (("S2", S2), ("S2b", S2B), ("S3", S3), ("S4", S4), ("S5", S5), ("S6", S6), ("S8", S8)):
        assert paragraphs.count(sentence) == 1, name
    # S7 is neither merged into S6's paragraph nor followed by anything in its own.
    assert not any(S6 in p and S7 in p for p in paragraphs)
    # The closing callout: S9, the festivals sentence, then the Devshayani sentence (its text), in that order.
    closing = [p for p in paragraphs if p.startswith("It does not give a clock time")]
    assert len(closing) == 1
    assert closing[0] == (S9 + " " + _FESTIVALS_SENTENCE + " For an earlier festival of the same bright fortnight, "
                          "read Devshayani Ekadashi 2027.")
    # Control: the paragraph pin is the whole text, so S7 inside a longer paragraph would not count.
    assert (S7 + " More.") not in paragraphs and paragraphs.count("So " + S7) == 0
    assert "12 degrees" in text and "a tithi can span two civil days" in text


def test_gp_the_saturday_disclosure_is_one_sentence_with_no_reason_and_no_sunset(client):
    text = _text(client)
    # Saturday is named in exactly four sentences: S4, S5, S6 and the disclosure S7.
    assert text.count("Saturday") == S4.count("Saturday") + S5.count("Saturday") + S6.count("Saturday") + 1 == 4
    # Auditor inconsistency, handled in the open: S6 begins "So" (the auditor's own verbatim sentence), while the
    # auditor's rule bans a reason word in any sentence naming Saturday. S4, S5 and S6 are the carve-out; every
    # OTHER sentence naming Saturday must be S7 and carry no reason word.
    rest = text.replace(S4, "").replace(S5, "").replace(S6, "")
    sentences = [s for s in re.split(r"(?<=[.])\s+", rest) if "Saturday" in s]
    assert sentences == [S7]
    assert not _REASON.search(S7)
    assert not re.search(r"\bso\b", S4 + " " + S5, re.IGNORECASE) and S6.startswith("So ")
    assert len(re.findall(r"\bSo\b", text)) == 1
    # Never "midnight", "pradosh" or "sunset" in the disclosure, and the page never says the Purnima BEGINS after
    # sunset or at night (it begins 32 minutes before Saturday's sunset: see test 1).
    assert not re.search(r"begins? (after|at) (sunset|night|dusk)|beginning (after|at) (sunset|night|dusk)", text,
                         re.IGNORECASE)
    assert text.count("sunset") == 1 and text.count("after sunset") == 1 and "Sunday, after sunset" in text
    assert text.count("evening") == 3 and S5.count("evening") == 2 and S7.count("evening") == 1
    assert not re.search(r"sunrise rule[^.]*Saturday", text)
    assert not re.search(r"comput\w* 18|derives? 18|this site computes", text, re.IGNORECASE)
    # Controls: the patterns catch what the auditor forbids, and the reason-word rule would catch a reason.
    assert re.search(r"sunrise rule[^.]*Saturday", "the sunrise rule picks Saturday.")
    assert _REASON.search("The Purnima also begins on Saturday because it is evening.")
    assert _REASON.search("So the Purnima begins on Saturday.") and _REASON.search("It begins at sunset on Saturday.")
    assert re.search(r"begins? (after|at) (sunset|night|dusk)", "the Purnima begins after sunset", re.IGNORECASE)
    assert re.search(r"comput\w* 18", "this site computes 18 July", re.IGNORECASE)


def test_gp_only_18_july_and_2027_and_no_clock_time_or_duration_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for body in (text, template, registry):
        assert set(re.findall(r"\b(\d{1,2}) July\b", body)) == {"18"}
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}
        assert not re.search(r"\bJuly \d{1,2}\b", body)
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
        assert not re.search(r"\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE)
        assert not re.search(r"\bhours?\b|an hour|about \d|\b26\b", body, re.IGNORECASE)
        assert not re.search(r"18:48|21:14|6:48|9:14|48 PM|14 PM", body)
    # "a few minutes" is S5's own caveat, the only quantity word of time, and it carries no digit.
    assert text.count("a few minutes") == 1 and template.count("a few minutes") == 1
    assert registry.count("a few minutes") == 1
    # The numbers on the page: the day, the year and the 12 degrees. "fifteenth" is spelled, so no 15.
    assert set(re.findall(r"\d+", text)) == {"18", "2027", "12"}
    # Controls.
    assert re.search(r"\d:\d\d", "begins at 18:48") and re.search(r"\b\d+\s*(minutes?|hours?)\b", "about 26 hours")
    assert re.search(r"about \d", "about 26 hours") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 6 pm", re.IGNORECASE)
    assert set(re.findall(r"\b(\d{1,2}) July\b", "14 July and 18 July")) == {"14", "18"}


def test_gp_the_exact_name_and_the_month_are_counted(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for body in (text, template):
        assert body.count(NAME) == 1
        # After the counted strip of the exact name, the word "guru" is gone.
        assert "guru" not in body.replace(NAME, "").lower()
        assert "Poornima" not in body and "Vyasa Purnima" not in body and "Poornima" not in body.title()
        assert body.count("Ashadha") == 3
        assert body.count("Purnima") >= 8
    assert text.count("Ashadha") == S1.count("Ashadha") + S2.count("Ashadha") + S8.count("Ashadha") == 3
    # Registry entry: the month is named only inside FAQ 1 (S1 and S2), never in the title, summary or SEO fields.
    a = _article()
    assert registry.count("Ashadha") == 2
    assert "Ashadha" in a.faqs[0]["a"] and a.faqs[0]["a"].count("Ashadha") == 2
    for field in (a.title, a.summary, a.seo_title, a.seo_description, a.faqs[0]["q"], a.faqs[1]["q"], a.faqs[2]["q"]):
        assert "Ashadha" not in field
    assert "guru" not in registry.replace(NAME, "").lower()
    # One city only: "Delhi" is never printed without "New".
    for body in (text, template, registry):
        assert body.count("Delhi") == body.count("New Delhi") >= 1
    assert SLUG.startswith("guru-purnima-")


def test_gp_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _scan_text(_html.unescape(_squash(_strip_dev(_article_element(_page(client))))))
    template = _scan_text(_html.unescape(_squash(_strip_dev(_template_nocomment()))))
    registry = _registry_text().replace(NAME, "")
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        found = GP_BAN.search(body)
        assert not found, (where, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    # `rite` and `story` are printed once each, inside S9 (which says what the page does NOT give); count-pinned.
    for where, body in (("rendered", rendered), ("template", template)):
        assert len(re.findall(r"\brite\b", body)) == 1 and len(re.findall(r"\bstory\b", body)) == 1, where
    assert len(re.findall(r"\brite\b", registry)) == 1 and len(re.findall(r"\bstory\b", registry)) == 1
    # `Chaturdashi` is printed once (S4) in the page, never in the registry's title, summary or SEO fields.
    assert rendered.count("Chaturdashi") == 1 and template.count("Chaturdashi") == 1
    # Survivor controls: the words the page DOES print are not caught by the ban.
    for survivor in ("Purnima", "Chaturdashi", "Ashadha", "Saturday", "Sunday", "Monday", "Moon", "Sun", "Shukla",
                     "amanta", "purnimanta", "waning fortnight", "Drik Panchang", "New Delhi", "Panchang",
                     "festivals", "2027", "evening", "sunset", "ephemeris", "new moon", "rite", "story",
                     "clock time", "time window", "good for", "achieves", "sunrise rule"):
        assert not GP_BAN.search(survivor), survivor
        assert survivor in (rendered + " " + registry), survivor
    # Positive controls: each class of the auditor's FORBIDDEN list is caught.
    for written in ("the birth of Vyasa", "Veda Vyasa", "Mahabharata", "Vyasa Purnima", "Sarnath", "the Buddha",
                    "a Buddhist reckoning", "the first sermon", "Asalha Puja", "pay reverence", "the guru and the "
                    "disciple", "a teacher", "a student", "guru as teacher", "the rites", "a ritual", "worship",
                    "a puja", "padukas", "dakshina", "an offering", "a fast", "fasting", "a bath", "snan", "sankalp",
                    "a mantra", "vrata", "a donation", "charity", "a remedy", "the meaning of Guru",
                    "Purnima means", "Jupiter", "Brihaspati", "Thursday", "karaka", "strongest", "energy",
                    "a blessing", "yoga", "Guru Chandala", "Saturn", "lord of the tithi", "ruled by", "Chaturmas",
                    "four months", "the monsoon", "monastics", "a pause", "stay in one place", "Hari Shayani",
                    "Padma", "Vishnu", "Devshayani", "Ekadashi", "auspicious", "inauspicious", "a benefit", "merit",
                    "at midday", "at noon", "in the afternoon", "midnight", "at night", "pradosh", "nishita",
                    "madhyahna", "aparahna", "Brahma muhurta", "Rahu Kaal", "Abhijit", "muhurat", "kshaya",
                    "vriddhi", "viddha", "a gap", "begin-day", "Smarta", "Vaishnava", "ISKCON", "Nepal",
                    "Sri Lanka", "Thai", "every almanac agrees", "every reckoning agrees", "most of Saturday",
                    "no school differs", "the only rule", "Adhika Ashadha", "intercalary", "Jyeshtha", "Shravana",
                    "Rasi", "nakshatra", "Full Moon", "moon day", "the tides", "sleep", "Pratipada", "Krishna",
                    "Raksha Bandhan", "Nag Panchami", "Janmashtami", "Ganesh Chaturthi", "Dattatreya Jayanti",
                    "Gita Jayanti", "Kartika", "Devuthani", "Jagannath", "Diwali", "Ashadi", "Guru Purnima"):
        assert GP_BAN.search(written), written
    # The name strip is counted: a second mention fails the count rather than hiding behind the strip.
    try:
        _scan_text(f"{NAME} and {NAME} again")
    except AssertionError:
        pass
    else:
        raise AssertionError("a second mention of the name must fail the counted strip")
    # So is the Devshayani strip: a second copy of the sentence fails rather than hiding behind the strip.
    try:
        _strip_dev(_DEV_SENTENCE + " " + _DEV_SENTENCE)
    except AssertionError:
        pass
    else:
        raise AssertionError("a second copy of the Devshayani sentence must fail the counted strip")


def test_gp_body_links_exactly_the_hub_the_panchang_and_devshayani_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang", "/learn/devshayani-ekadashi-2027/"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 1
    # The Devshayani sentence is pinned once in the source and carries no digit but the target's own year.
    assert _template_source().count(_DEV_SENTENCE) == 1
    assert not re.search(r"\d", _DEV_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _DEV_SENTENCE.lower() and "14 July" not in _DEV_SENTENCE
    assert _html.unescape(_squash(html)).count("Devshayani") == 1
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "abujha", "griha", "wedding"):
        assert word not in low, word


def test_gp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Guru Purnima 2027: Date, 18 July"
    assert "Drik Panchang, New Delhi" in a.seo_description and "18 July" in a.seo_description
    assert "Ashadha" not in a.seo_description and "Ashadha" not in a.seo_title
    assert a.title == "Guru Purnima 2027: Date, How It Is Reckoned, Which Day"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("devshayani-ekadashi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    # The FAQ answers are the auditor's sentences concatenated verbatim, so no unaudited sentence enters JSON-LD.
    assert q1["a"] == (S1 + " " + S2).replace("’", "'")
    assert q2["a"] == (S4 + " " + S5 + " " + S6).replace("’", "'")
    assert q3["a"] == (S9_HEAD + " " + S9_TAIL + ".").replace("’", "'")
    assert q3["a"].startswith("It does not give a clock time or a time window for any rite")
    for f in a.faqs:
        assert "2026" not in f["a"] and "2028" not in f["a"] and "Jupiter" not in f["a"]
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence. `observance_window` is
    # deliberately not in this loop: it is the single word "sunrise", a substring of the page, so the check would
    # fail trivially and for the wrong reason.
    row = next(f for f in FESTIVALS if f.slug == "guru-purnima")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = sentence.lower().strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("Vyasa", "Sarnath", "Chaturmas", "padukas", "dakshina", "reverence"):
        assert word.lower() not in page, word
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert [x.slug for x in ARTICLES if x.slug.startswith("guru-purnima")] == [SLUG]


def test_gp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Guru Purnima 2027" in r.text


def test_gp_devshayani_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "devshayani-ekadashi-2027.html").read_text(encoding="utf-8")
    assert src.count(_GP_INBOUND) == 1
    assert src.count(f'href="/learn/{SLUG}/"') == 1
    assert src.count("Guru Purnima") == 1
    assert not re.search(r"\d", _GP_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _GP_INBOUND.lower()
    visible = _html.unescape(_squash(re.sub(r"\{#.*?#\}", "", src, flags=re.S)))
    # The host keeps its own claims: its name count, its single Chaturmas sentence and its one digit date.
    assert visible.count("Devshayani Ekadashi") == 2
    assert visible.count("Chaturmas") == 3 and visible.count("We have not found a Chaturmas rule") == 1
    assert set(re.findall(r"\b(\d{1,2}) July\b", visible)) == {"14"}
    host = client.get("/learn/devshayani-ekadashi-2027/")
    assert host.status_code == 200 and f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_gp_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "guru-purnima")
    assert learn_article_for(row).slug == SLUG
    # `guru-purnima` must not swallow, or be swallowed by, any other article.
    from astro_ai.learn_registry import ARTICLES

    assert learn_article_for(row).slug != "guru-jupiter-in-vedic-astrology"
    assert "guru-jupiter-in-vedic-astrology" in [a.slug for a in ARTICLES]
    for other in ("devshayani-ekadashi", "raksha-bandhan", "nag-panchami"):
        fest = next(f for f in FESTIVALS if f.slug == other)
        found = learn_article_for(fest)
        assert found is None or found.slug != SLUG, other
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 7, 1))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text
    assert "18 July 2027" in r.text  # the printed date (#2142)
    # A SHADOW, recorded and pinned (docs/decisions/2026-12-15-1749-guru-purnima-2027.md): `learn_article_for`
    # matches by slug prefix only, so from 2028-01-01 the card carries the 2028 date and still links THIS page,
    # which carries 2027 only. A change to the shadow is a red test.
    assert row.dates[2028] == "2028-07-06" and row.dates[2026] == "2026-07-29"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 2, 1))
    r = client.get("/festivals")
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert r.status_code == 200 and f"/learn/{SLUG}/" not in r.text
    assert "6 July 2028" in r.text  # #2142: the card prints the 2028 date; an empty page has no link either


def test_gp_the_hero_is_abstract_fourteen_ticks_and_one_gold(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-gp27"' in svg
    assert "<text" not in svg and "<image" not in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("figure", "trident", "lotus", "animal", "text", "image", "moon", "flame", "planet", "lamp", "book",
                 "seat", "tree", "teacher"):
        assert word not in visible, word
    plain = re.search(r"<!-- Fourteen ticks -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    last = re.search(r"<!-- The fifteenth tick -->\s*(<path [^>]*/>)", svg, flags=re.S)
    assert plain and last
    assert len(re.findall(r"<path ", plain.group(1))) == 14 and 'stroke="#C8A44D"' in last.group(1)
    assert "#C8A44D" not in plain.group(1)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
