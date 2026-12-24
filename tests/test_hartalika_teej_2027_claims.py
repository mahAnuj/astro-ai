"""#1749 (slice 23): /learn/hartalika-teej-2027/ states one date and one source (Friday, 3 September 2027, Drik Panchang,
New Delhi, against Bhadrapada Shukla Tritiya), how a tithi and the sunrise rule are reckoned, this site's own Tritiya window
in words, and nothing else. No rite, no story, no region, no fast, no Parvati, no etymology, no clock time, no other year.

The date is NOT retyped here: Hartalika Teej is read from `festival_registry` (Drik Panchang, New Delhi, read in raw HTML
by the astro-auditor on 2026-12-21 and re-fetched by the backend-engineer the same day, curl into an empty temp directory,
parsed with `python3 -I`) and cross-checked against `tests/festival_dates_expected.json`. The weekday is computed. Drik's
month page prints "Hartalika Teej September 3, 2027, Friday  Bhadrapada, Shukla Tritiya" and "Ganesh Chaturthi September
4, 2027, Saturday  Bhadrapada, Shukla Chaturthi"; its day page for 03/09/2027 prints "Tithi Tritiya upto 02:18 PM" and the
month as Bhadrapada in both the Purnimanta and the Amanta reckoning. Drik's festival page returned 404 (three URL
variants), so no Drik rule, window or rite was read and the page says nothing of how Drik chooses its day.

The tithi instants are this site's own function (`chart._tithi_at`, Moon minus Sun, Lahiri, 0-based index 2 = Shukla
Tritiya, 3 = Shukla Chaturthi), bisected to under a second: Tritiya Thu 2027-09-02 16:50:32 IST to Fri 2027-09-03 14:19:31
IST (21 h 29 m). Delhi sunrise Thu 05:59:19 (index 1), Fri 05:59:48 (2), Sat 06:00:18 (3): Friday's is the only one inside
Tritiya, by hours, so no sentence here rests on a knife-edge. Drik's own end, 02:18 PM, is a minute before the site's.

Corpus (src/astro_ai/knowledge): vedic_reference.md, a tithi is a 12 degree change in the Moon-Sun difference (L2108-2112);
tithis 1-15 are Shukla (L2120-2121); Table 3's "3rd | 18th | Tritiya" and "4th | 19th | Chaturthi" rows (L2131-2132); the
sunrise rule and "a Tithi may span 2 civil days" (L2376-2392). Hartalika, Teej, nirjala, pradosh and pratah have 0 hits in
the 11 knowledge/*.md files (data/ was absent on the audit runner and on this one, so every absence is against
knowledge/*.md only); "Parvati" occurs only as the Venus deity. A zero proves the TERM absent, not the concept.

CONTROLS, as DATA and never printed: 2026-09-14 (Monday; the only Monday sunrise inside Tritiya, but Chaturthi begins 62
minutes after it, so the sunrise rule would put Ganesh Chaturthi on the 15th: out of scope), and 2028-08-22 (a kshaya
Tritiya: no sunrise falls inside it, which is why the page says "for 2027" and never "the sunrise rule always gives the
registry date"). And the registry's `observance_window` "pratah and pradosh, Tritiya prevailing" is WRONG against its own
date (Friday's sunset is already Chaturthi), so it is pinned as data and never printed (#1764).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "hartalika-teej-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_TRITIYA, _CHATURTHI = 2, 3  # 0-based `chart._tithi_at` index; the names are asserted below

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
H1 = ("Drik Panchang lists Hartalika Teej for New Delhi on Friday, 3 September 2027, against Bhadrapada Shukla Tritiya.")
H2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and "
       "use its Change city box to see sunrise and sunset for your city and any date you choose.")
P1 = "Hartalika Teej is on Friday, 3 September 2027 (Drik Panchang, New Delhi), in IST."
P1B = "That is the date this site’s festival calendar and its festivals page carry."
P3A = "A tithi is one 12 degree step in the angle between the Moon and the Sun."
P3B = "The tithis 1 to 15 make the Shukla, or bright, half of the month, and Tritiya is the 3rd."
P4 = "A tithi can span two civil days, so the day is chosen by a sunrise rule: the tithi at sunrise decides."
P5 = ("By this site’s own calculation Tritiya begins on Thursday afternoon and ends on Friday afternoon, 3 September, "
      "after about 21 and a half hours.")
P6 = ("At New Delhi, Friday’s sunrise is the only sunrise inside it, so the sunrise rule gives Friday, the same day "
      "Drik Panchang lists.")
P7 = ("Chaturthi begins on Friday afternoon and is the tithi at Saturday’s sunrise; Drik Panchang lists Ganesh "
      "Chaturthi on Saturday, 4 September 2027.")
P8 = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
P9 = ("This page does not say how Drik Panchang chooses its day; for 2027 this site’s sunrise rule and Drik Panchang "
      "name the same day.")
P10 = "Drik Panchang names the month Bhadrapada in the purnimanta and in the amanta reckoning alike for this bright fortnight."
C_A = "It does not give a clock time or a time window for any rite, and it does not say what the day is good for."
C_B = "It tells no story of the day and describes no custom of it."
C_C = "It does not say which hours of the day suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The times in words are this site’s own computation, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [H1, H2, TIP, " ".join((P1, P1B)), " ".join((P3A, P3B)), P4, P5, P6, P7, P8, P9, P10, CLOSE]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (H1, H2, P1, P1B, P3A, P3B, P4, P5, P6, P7, P8, P9, P10, C_A, C_B, C_C, C_D, C_E, C_F, C_G)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The plan's OMIT list, class by class, written fresh for this page and never loosened. Each class: (regex, positive
# controls it must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
HT_CLASSES = {
    # the rite, the story and the people (all absent from knowledge/*.md)
    "rite_lore_people": (
        r"\bfast(?:s|ed|ing)?\b|nirjala|waterless|\bvrat|\bhusband|long life|\bmarriage|\bmarried|unmarried|\bbride|\bgroom"
        r"|\bwomen\b|\bwoman\b|\bparvati|\bshiva|shankar|\bgauri|companion|\bfriend|\bforest|penance|tapasya|himalaya"
        r"|\bsand\b|\bclay\b|\bbalu\b|\bidols?\b|\bmurti|\bjagran|\bvigil|\bnights?\b|\bpuja\b|\bpooja|\bworship|\bkatha\b"
        r"|\bgoddess|\bdeity|\bbhajan|\bmehndi|\bbangles|\bpray|\bdevotee|\blegend|\bmyth\b|\bwhy the name",
        ("a fast", "a nirjala fast", "a waterless fast", "the vrat", "for a husband's long life", "a good marriage",
         "unmarried women", "married women", "the bride", "a groom", "women keep it", "Parvati", "Shiva and Parvati",
         "Lord Shankar", "Gauri", "her companions", "a friend", "the forest", "her penance", "the tapasya", "Himalaya",
         "idols of sand", "river sand", "a clay idol", "balu", "an idol", "the murti", "a jagran", "a night vigil", "the night",
         "a puja", "Pooja", "worship", "the katha", "the goddess", "a deity", "bhajan", "mehndi", "green bangles",
         "devotees pray", "a legend", "a myth"),
    ),
    # regions, sibling festivals, names and the etymology of the name
    "region_siblings_names": (
        r"\bnepal|\bbihar|maharashtra|uttar pradesh|chhattisgarh|rajasthan|madhya pradesh|\bnorth|\bcentral\b|\bregion"
        r"|\bsouth|\bindia\b|harat\b|\balika\b|etymolog|\bmeaning of|\bhasta\b|hariyali|kajari|\bsharad|teej siblings"
        r"|three teejs|\bthe three\b|\bkerala|\bonam\b|\bdussehra|\bdiwali|\bnavratri|janmashtami|\bhindu"
        r"|\bsmarta|\bvaishnava|\bsects?\b|\bcommunit|\bnew delhi’s own\b|\bmars\b|mangal",
        ("Nepal", "Bihar", "Maharashtra", "Uttar Pradesh", "Chhattisgarh", "Rajasthan", "Madhya Pradesh", "north India",
         "central India", "a regional festival", "south India", "all over India", "harat", "alika", "the etymology of the name",
         "the meaning of the name", "Hasta nakshatra", "Hariyali Teej", "Kajari Teej", "Sharad", "Teej siblings",
         "the three Teejs", "the three Teej festivals", "Kerala", "Onam", "Dussehra", "Diwali", "Navratri", "Janmashtami",
         "Hindu", "Smarta", "Vaishnava", "a sect", "all communities", "Mars", "Mangal"),
    ),
    # times, other dates, and rule claims the page must not make
    "times_rule_claims": (
        r"\bmuhurat|muhurta|\bmuhurt|abhijit|chaughadiya|\blagna|pradosh|pratah|rahu|\bdawn\b|\b\d{1,2}[:.]\d{2}\b"
        r"|\b\d{1,2}\s?(?:am|pm)\b|\bnoon\b|midnight|\bmorning|evening|\bsunday|\bmonday|\btuesday|\bwednesday"
        r"|\b\d+\s*(?:minutes?|seconds?)\b|\b\d+\s+hours?\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!3rd\b)\d{1,2}(?:st|nd|rd|th)\b"
        r"|\bjan(?:uary)?\b|\bfebruary\b|\bmarch\b|\bapril\b|\bjune\b|\bjuly\b|\baugust\b|\boctober\b|\bnovember\b"
        r"|\bdecember\b|\bmay \d|\b(?!3\b|4\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d|auspicious|best time"
        r"|good time|lucky|favourable|\bshubh(?!\s*bhagya)"
        r"|drik(?: panchang)? (?:uses|applies|follows|takes|counts|reckons|goes|always)|\bthe rule is\b|ruled out|excluded"
        r"|\bkshaya|vriddhi|viddha|\budaya|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b"
        r"|2026|2028|\bday before ganesh|\bday after\b|\bshould (?:keep|observe|be kept)|must (?:keep|observe)",
        ("a muhurat", "muhurta", "Abhijit", "chaughadiya", "the lagna", "pradosh", "pratahkal", "Rahu", "at dawn",
         "at 14:19", "ends at 02.18", "at 9 am", "at 2 pm", "at noon", "at midnight", "in the morning", "in the evening",
         "on Sunday", "on Monday", "on Tuesday", "on Wednesday", "30 minutes", "5 seconds", "2 hours", "2027-09-03", "the 4th",
         "the 15th", "January", "February", "March", "April", "June", "July", "August", "October", "November", "December",
         "5 September", "2 September", "September 3", "auspicious", "best time", "good time", "lucky", "favourable",
         "shubh", "Drik Panchang uses the sunrise rule", "Drik follows the sunrise rule", "Drik applies a rule",
         "the rule is", "ruled out", "excluded", "kshaya", "vriddhi", "viddha", "udaya", "every year", "each year", "always",
         "annual", "usually", "normally", "generally", "2026", "2028", "the day before Ganesh Chaturthi",
         "the day after", "you should keep it", "must observe"),
    ),
}
HT_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in HT_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Hartalika Teej", "Tritiya", "Chaturthi", "Ganesh Chaturthi", "Bhadrapada", "Shukla", "tithi", "tithis", "sunrise",
    "sunset", "Thursday", "Friday", "Saturday", "Friday afternoon", "Thursday afternoon", "afternoon", "sunrise rule",
    "New Delhi", "Drik Panchang", "Moon", "Sun", "purnimanta", "amanta", "bright fortnight", "IST", "festival", "calendar",
    "panchang", "Change city", "clock time", "good for", "story", "custom", "12 degree", "about 21 and a half hours",
    "a few minutes", "which hours of the day suit any rite", "the 3rd", "3 September 2027", "4 September 2027", "2027",
    "computed here", "own calculation", "civil days",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = ("parvati", "shiva", "shankar", "gauri", "himalaya", "tapasya", "penance", "companion", "forest", "husband",
                 "marriage", "bride", "groom", "women", "nirjala", "pradosh", "pratah", "muhurat", "muhurta", "abhijit",
                 "nepal", "bihar", "maharashtra", "uttar pradesh", "chhattisgarh", "rajasthan", "jagran", "vigil",
                 "hasta", "hariyali", "kajari", "sharad", "clay", "idol", "murti", "balu", "etymology", "sunday", "monday",
                 "2026", "2028", "observance_window")


def _ht_iso(slug: str = "hartalika-teej", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _ht() -> date:
    return date.fromisoformat(_ht_iso())


def _day(d: date) -> str:
    """'Friday, 3 September 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    # Inline tags vanish (so "<strong>...</strong>." and "<a>...</a>." keep their punctuation); block tags are a space.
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


def _paragraphs(client) -> list[str]:
    return [_html.unescape(_squash(p)).strip()
            for p in re.findall(r"<p>(.*?)</p>", _article_element(_page(client)), flags=re.S)]


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs]).replace("'", "’")


def _idx(t: datetime) -> int:
    """The 0-based tithi index at an instant (the site's own Moon-minus-Sun, Lahiri frame)."""
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _sun(day: date, where=_DELHI) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *where, _IST)


def _bisect(inside: datetime, outside: datetime, index: int) -> datetime:
    """The instant, to under a second, where tithi `index` stops (outside later) or starts (outside earlier)."""
    lo, hi = inside, outside
    while abs((hi - lo).total_seconds()) > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _idx(mid) == index else (lo, mid)
    return hi if outside > inside else lo


def _bounds(inside: datetime, index: int) -> tuple[datetime, datetime]:
    """(start, end) of the tithi `index` window that holds `inside`, in IST. The brackets are found by stepping out an
    hour at a time (a tithi is under 27 h), never typed."""
    assert _idx(inside) == index
    before, after = inside, inside
    for _ in range(40):
        before -= timedelta(hours=1)
        if _idx(before) != index:
            break
    for _ in range(40):
        after += timedelta(hours=1)
        if _idx(after) != index:
            break
    assert _idx(before) != index and _idx(after) != index
    return _bisect(inside, before, index), _bisect(inside, after, index)


def _ht_bounds() -> tuple[datetime, datetime]:
    """The 2027 Shukla Tritiya window that holds the registry day's own noon (Friday noon is already in it)."""
    return _bounds(_noon(_ht()), _TRITIYA)


def test_ht_registry_row_weekday_and_ephemeris_agree():
    from astro_ai import chart, lunar_dates
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_TRITIYA] == "Tritiya" and chart._TITHI_NAMES[_CHATURTHI] == "Chaturthi"
    row = next(f for f in FESTIVALS if f.slug == "hartalika-teej")
    assert _ht_iso() == "2027-09-03" and row.rule == "Bhadrapada Shukla Tritiya"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["hartalika-teej"]
    assert expected["dates"]["2027"] == _ht_iso()
    ht = _ht()
    assert _day(ht) == "Friday, 3 September 2027"
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert H1.startswith("Drik Panchang lists Hartalika Teej for New Delhi on " + _day(ht))
    assert P1.startswith(f"Hartalika Teej is on {_day(ht)} (Drik Panchang, New Delhi)")
    assert H1.count("Bhadrapada Shukla Tritiya") == 1 and row.rule in H1
    # Ganesh Chaturthi (P7): the registry's own date is the day after, a Saturday, and the page's words follow it.
    ganesh = date.fromisoformat(_ht_iso("ganesh-chaturthi"))
    assert ganesh == ht + timedelta(days=1) and f"on {_day(ganesh)}." in P7
    # The registry day is the day the Moon-Sun angle is in Tritiya at sunrise and holds it: the tithi function agrees
    # with `lunar_dates` (a separate code path) on the day.
    assert lunar_dates.shukla_tithi_date(2027, "Bhadrapada", 3) == ht
    sr = _sun(ht)[0]
    assert _idx(sr) == _TRITIYA
    # Controls, as DATA and never printed (the page prints no other year): the registry's 2026 and 2028 dates and Drik's.
    assert [date.fromisoformat(row.dates[y]).strftime("%A") for y in (2026, 2028)] == ["Monday", "Tuesday"]
    assert [row.dates[y] for y in (2026, 2028)] == ["2026-09-14", "2028-08-22"]
    d26 = date.fromisoformat(row.dates[2026])
    s26, e26 = _bounds(_sun(d26)[0], _TRITIYA)  # Tritiya ends 07:07, so noon is already Chaturthi
    inside26 = [d for d in (d26 - timedelta(days=1), d26, d26 + timedelta(days=1)) if s26 <= _sun(d)[0] <= e26]
    assert inside26 == [d26]  # the sunrise rule agrees with the registry in 2026 ...
    # ... but Chaturthi begins soon after that sunrise, so the rule would put Ganesh Chaturthi on the 15th: out of scope.
    assert _idx(_sun(d26 + timedelta(days=1))[0]) == _CHATURTHI and timedelta(minutes=60) < e26 - _sun(d26)[0] < timedelta(minutes=65)
    # 2028 is a kshaya Tritiya: no sunrise falls inside it, which is why the page says "for 2027" and not "always".
    d28 = date.fromisoformat(row.dates[2028])
    s28, e28 = _bounds(_noon(d28), _TRITIYA)
    assert not [d for d in (d28 - timedelta(days=1), d28, d28 + timedelta(days=1)) if s28 <= _sun(d)[0] <= e28]
    assert lunar_dates.shukla_tithi_date(2028, "Bhadrapada", 3) == d28
    # The registry's observance_window is data here, never printed: on this site's own ephemeris Friday's sunset is
    # already Chaturthi, so "Tritiya prevailing" at pradosh is false on the registry's own date (#1764); Thursday's holds.
    assert row.observance_window == "pratah and pradosh, Tritiya prevailing"
    assert _idx(_sun(ht)[1]) == _CHATURTHI and _idx(_sun(ht - timedelta(days=1))[1]) == _TRITIYA


def test_ht_tritiya_window_words_and_sunrise_arithmetic_are_the_ephemeris():
    ht = _ht()
    thu, fri, sat = ht - timedelta(days=1), ht, ht + timedelta(days=1)
    assert [d.strftime("%A") for d in (thu, fri, sat)] == ["Thursday", "Friday", "Saturday"]
    start, end = _ht_bounds()
    # P5's "begins on Thursday afternoon": after 16:00 and before 18:00 on Thursday, after Thursday's sunrise and before its
    # sunset (so Thursday's sunrise is the tithi before, and Thursday's sunset is Tritiya).
    assert _midnight(thu) + timedelta(hours=16) < start < _midnight(thu) + timedelta(hours=18)
    assert _sun(thu)[0] < start < _sun(thu)[1]
    # "ends on Friday afternoon": after 13:00 and before 15:00 on Friday, after noon and before Friday's sunset.
    assert _midnight(fri) + timedelta(hours=13) < end < _midnight(fri) + timedelta(hours=15)
    assert _noon(fri) < end < _sun(fri)[1]
    # "after about 21 and a half hours".
    assert timedelta(hours=21.25) <= end - start <= timedelta(hours=21.75)
    # P6: three sunrises at New Delhi, exactly one inside Tritiya, and it is Friday's.
    rises = {d: _sun(d)[0] for d in (thu, fri, sat)}
    assert [_idx(rises[d]) for d in (thu, fri, sat)] == [_TRITIYA - 1, _TRITIYA, _CHATURTHI]
    assert [d for d in rises if start <= rises[d] <= end] == [fri]
    # The margins are hours, not seconds: no knife-edge sits under any sentence.
    assert rises[fri] - start > timedelta(hours=10) and end - rises[fri] > timedelta(hours=7)
    assert rises[sat] - end > timedelta(hours=15)
    # P7: Chaturthi begins the instant Tritiya ends (Friday afternoon) and is the tithi at Saturday's sunrise, which is the
    # registry's Ganesh Chaturthi date.
    c_start, c_end = _bounds(end + timedelta(minutes=5), _CHATURTHI)
    assert abs((c_start - end).total_seconds()) <= 2
    assert _midnight(fri) + timedelta(hours=13) < c_start < _midnight(fri) + timedelta(hours=15)
    assert c_start < rises[sat] < c_end and date.fromisoformat(_ht_iso("ganesh-chaturthi")) == sat
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Thu 16:50:32 -> Fri 14:19:31 IST.
    assert abs((start - datetime(2027, 9, 2, 16, 50, 32, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 3, 14, 19, 31, tzinfo=_IST)).total_seconds()) <= 2
    assert _idx(start - timedelta(seconds=2)) == _TRITIYA - 1 and _idx(start + timedelta(seconds=2)) == _TRITIYA
    assert _idx(end - timedelta(seconds=2)) == _TRITIYA and _idx(end + timedelta(seconds=2)) == _CHATURTHI
    # P8's "computed here ... differ by a few minutes": Drik's printed end (02:18 PM) is earlier than the site's, by
    # under two minutes.
    assert timedelta(0) <= end - datetime(2027, 9, 3, 14, 18, tzinfo=_IST) < timedelta(minutes=2)
    # Controls: moving a boundary moves the words, so the inequalities above would go red.
    assert not (_midnight(thu) + timedelta(hours=16) < start - timedelta(hours=3))  # before 16:00: not "afternoon"
    assert not (start + timedelta(hours=3) < _midnight(thu) + timedelta(hours=18))  # after 18:00: not "afternoon"
    assert not (_noon(fri) < end - timedelta(hours=4))  # before noon: not "Friday afternoon"
    assert not (timedelta(hours=21.25) <= (end + timedelta(hours=3)) - start <= timedelta(hours=21.75))  # not 21 and a half
    assert not [d for d in rises if start + timedelta(days=1) <= rises[d] <= end + timedelta(days=1)] == [fri]


def test_ht_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 13 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 13
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    # Order of the sentences along the page.
    order = [text.index(s) for s in (H1, H2, TIP, P1, P3A, P4, P5, P6, P7, P8, P9, P10, C_A)]
    assert order == sorted(order)
    # The Drik quotation and the printed rule are each on the page once, in the one callout sentence.
    assert text.count("Bhadrapada Shukla Tritiya") == 1 == H1.count("Bhadrapada Shukla Tritiya")
    assert text.count("Drik Panchang lists Hartalika Teej") == 1 and text.count("computed here") == 1
    # The two date lines the gate reads (the date gate attributes a date by its source line) name Drik Panchang.
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 4, lines  # H1, P1, P5 and P7
    assert lines[0] == ('<p>Drik Panchang lists Hartalika Teej for New Delhi on <strong>Friday, 3 September 2027</strong>, '
                        'against Bhadrapada Shukla Tritiya.</p>')
    assert lines[1] == ('<p>Hartalika Teej is on <strong>Friday, 3 September 2027 (Drik Panchang, New Delhi)</strong>, in '
                        'IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                        'festivals page</a> carry.</p>')
    assert "Drik Panchang" in lines[3] and "Saturday, 4 September 2027" in lines[3]
    # The date gate reads the page as strict, and its date is the registry's.
    assert _gate().is_strict(Path(f"{SLUG}.html"))
    assert _template_source().startswith("{# lastmod: 2026-12-21 #}")
    # The source stamp sits next to the date, as a Jinja comment that never renders.
    src = _template_source()
    assert "geoname-id 1261481" in src and "read 2026-12-21 by astro-auditor" in src and "returned 404" in src
    assert "geoname-id" not in text and "astro-auditor" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (P4 + " More.") not in _paragraphs(client) and P4 in _paragraphs(client)
    assert _paragraphs(client).count(H2) == 1 and _paragraphs(client).count(P9) == 1


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_ht", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_ht"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_ht_only_these_dates_digits_and_years_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        assert "2026" not in body and "2028" not in body, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b(?!3rd\b)\d{1,2}(st|nd|rd|th)\b", body), where
        # Every "D September" is 3 or 4 (the registry dates of this festival and of Ganesh Chaturthi); only September.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) <= {"3", "4"}, where
    # The digits: the date and year, "12 degree", "1 to 15", the 3rd, "21 and a half hours", the second date; nothing else.
    assert set(re.findall(r"\d+", text)) == {"3", "4", "2027", "12", "1", "15", "21"}
    assert set(re.findall(r"\d+", template)) == {"3", "4", "2027", "12", "1", "15", "21"}
    assert set(re.findall(r"\d+", registry)) == {"3", "2027", "12", "1", "15", "21"}
    assert text.count("3 September") == 3 == template.count("3 September")  # H1, P1, P5
    assert text.count("4 September 2027") == 1 and text.count("12 degree") == 1 and text.count("21 and a half hours") == 1
    assert text.count("2027") == 5  # H1, P1, P7, P9, the closing callout
    # Weekdays: Thursday, Friday and Saturday only; never a Sunday or a Monday (the page names no other day).
    assert {d for d in _WEEKDAYS if d in text} == {"Thursday", "Friday", "Saturday"} == {d for d in _WEEKDAYS if d in template}
    assert {d for d in _WEEKDAYS if d in registry} <= {"Thursday", "Friday", "Saturday"}
    assert all(m == "Friday, 3 September 2027" for m in re.findall(r"Friday, \d+ \w+ \d{4}", text))
    assert re.findall(r"Saturday, \d+ \w+ \d{4}", text) == ["Saturday, 4 September 2027"]
    # No hour of the day is named: only "afternoon", and only for Thursday and Friday.
    assert not re.search(r"\b(?:morning|noon|midnight|evening|dawn|night)\b", text)
    assert text.count("afternoon") == 3 and text.count("Thursday afternoon") == 1 and text.count("Friday afternoon") == 2
    # Controls: the patterns catch what they forbid.
    assert re.findall(r"\b(\d{1,2}) September\b", "5 September") == ["5"]
    assert _MONTHS.search("in March") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 14:19") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 6 am", re.IGNORECASE)
    assert re.search(r"\b(?!3rd\b)\d{1,2}(st|nd|rd|th)\b", "the 4th") and not re.search(
        r"\b(?!3rd\b)\d{1,2}(st|nd|rd|th)\b", "the 3rd")


def test_ht_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in HT_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = HT_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
    # The Jinja comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Parvati" in _template_source() and "Parvati" not in rendered and "nirjala" not in rendered
    # The page makes no claim about how Drik chooses its day (its festival page was 404): it says only that the two agree.
    # P9 is the one sentence that puts Drik and the sunrise rule side by side, and it disclaims; every other sentence is clean.
    drik_rule = r"drik(?: panchang)? [^.]{0,40}(?:sunrise|window|muhurat)"
    assert not re.search(drik_rule, rendered.replace(P9, ""), re.IGNORECASE)
    assert re.search(drik_rule, P9, re.IGNORECASE) and "does not say how Drik Panchang chooses its day" in P9
    assert rendered.count("sunrise rule") == 3 and not re.search(drik_rule, registry.replace("same day Drik Panchang lists", ""), re.IGNORECASE)
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in HT_CLASSES.items():
        assert 15 <= len(positives), cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert HT_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not HT_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not HT_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "festival", "Hartalika", "Thursday", "Saturday", "ephemeris", "afternoon", "sandwich", "tenant",
                 "which hours of the day suit any rite", "the 3rd", "3 September 2027", "Drik Panchang lists", "bright fortnight"):
        assert not HT_BAN.search(safe), safe
    assert not HT_BAN.search(P9) and not HT_BAN.search(P6) and not HT_BAN.search(C_C)
    assert HT_BAN.search("Drik Panchang uses the sunrise rule") and HT_BAN.search("the day before Ganesh Chaturthi")


def test_ht_registry_entry_hygiene_and_the_registry_copy_is_not_reused():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Hartalika Teej 2027: Date, and the Tithi That Fixes It"
    assert a.seo_title == "Hartalika Teej 2027: Date, 3 September"
    assert a.seo_description == ("Hartalika Teej 2027 is on Friday, 3 September (Drik Panchang, New Delhi), against "
                                 "Bhadrapada Shukla Tritiya. How the day is chosen.")
    assert a.summary == ("Hartalika Teej 2027 is on Friday, 3 September 2027 (Drik Panchang, New Delhi), against Bhadrapada "
                         "Shukla Tritiya. This page states the date and how it is reckoned, with no clock time and no "
                         "window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # NOT vivah-muhurat-2027: a "marriage" card under this festival would imply the marriage claim the page does not make.
    assert a.related == ("ganesh-chaturthi-2027", "onam-2027", "krishna-janmashtami-2027", "rishi-panchami-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Onam 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now the LAST
    # article, then Pitru Paksha 2027, Anant Chaturdashi 2027, then Rishi Panchami 2027, and this one the one before those.
    # Nothing else in the registry starts with this slug's stem.
    assert [x.slug for x in ARTICLES if x.slug.startswith("hartalika")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6].slug == "karva-chauth-2027"  # slice 29; the comment above predates slices 28 and 29
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9].slug == "pitru-paksha-2027" and ARTICLES[-10].slug == "anant-chaturdashi-2027"
    assert ARTICLES[-11].slug == "rishi-panchami-2027" and ARTICLES[-12] is a
    assert ARTICLES[-13].slug == "onam-2027" and ARTICLES[-14].slug == "dussehra-2027"
    assert len(ARTICLES) == 114
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "hartalika-teej")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    # The registry's observance_window is wrong against its own date (test 1): never printed or repeated.
    assert "tritiya prevailing" not in page and "observance_window" not in page and "pradosh" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above, and the survivor is not one.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)
    survivor = "a tithi can span two civil days"
    assert survivor in page and not any(survivor in " ".join(s.lower().split())
                                        for f in (row.note_en, row.significance, row.observance)
                                        for s in re.split(r"(?<=[.;—।])\s+", f))


def test_ht_faqs_state_the_date_the_reckoning_and_what_is_left_off_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Hartalika Teej in 2027?"
    assert q2["q"] == "How is the date of Hartalika Teej reckoned?"
    assert q3["q"] == "What does this page leave out?"
    # 1: the date, the Drik source and the rule as Drik prints it.
    assert q1["a"] == (f"Hartalika Teej 2027 is on {_day(_ht())}, as listed by Drik Panchang for New Delhi, against "
                       "Bhadrapada Shukla Tritiya.")
    # 2: the tithi, the Shukla count, the sunrise rule, the window words, the answer and the disclosure; no claim for Drik.
    assert q2["a"].startswith("A tithi is one 12 degree step in the angle between the Moon and the Sun, and Tritiya is the "
                              "3rd of the tithis 1 to 15 that make the Shukla half of the month.")
    assert "so the day is chosen by a sunrise rule: the tithi at sunrise decides." in q2["a"]
    assert ("begins on Thursday afternoon and ends on Friday afternoon, after about 21 and a half hours, and at New Delhi "
            "Friday's sunrise is the only sunrise inside it, so the sunrise rule gives Friday, the same day Drik Panchang "
            "lists") in q2["a"]
    assert q2["a"].endswith("(computed here, not taken from Drik Panchang; another almanac may differ by a few minutes).")
    # 3: what the page leaves off, in its own words (the closing callout, condensed).
    assert q3["a"].startswith("No clock time, no window for any rite, and nothing on what the day is good for; no story and "
                              "no custom of the day either, because this site holds no sourced statement of any of these.")
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both
        assert not HT_BAN.search(both.replace("'", "’")), (f["q"], HT_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "3", "12", "1", "15", "21"}, f["q"]
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Control: the distinctness test would catch a copied answer (Onam's FAQ 3 is the nearest neighbour).
    on = next(x for x in ARTICLES if x.slug == "onam-2027")
    assert on.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({on.faqs[2]["a"]} & others) and not ({on.faqs[2]["a"]} & {f["a"] for f in a.faqs})
    # The FAQPage JSON-LD carries these three questions and answers, and one block is an Article.
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    nodes = []
    for b in blocks:
        data = json.loads(b)
        nodes.extend(data if isinstance(data, list) else [data])
    assert any(n.get("@type") in ("Article", "BlogPosting", "TechArticle") for n in nodes)
    faq = next(n for n in nodes if n.get("@type") == "FAQPage")
    assert [q["name"] for q in faq["mainEntity"]] == [f["q"] for f in a.faqs]
    assert [q["acceptedAnswer"]["text"] for q in faq["mainEntity"]] == [f["a"] for f in a.faqs]


def test_ht_no_llm_or_storage_call_links_and_the_inbound_edge(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    def boom(*a, **k):
        raise AssertionError("the static page must not call an LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200 and "Hartalika Teej 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    # Links: the festivals page twice (P1, the closing callout) and the Panchang once (the tip); no /learn link, no outside one.
    html = _article_element(r.text)
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment() and len(re.findall(r'href="/learn/', html)) == 0
    # The inbound edge is a related card on Onam's page: a crawlable link, once, with no edit to Onam's template.
    on = get_article("onam-2027")
    assert SLUG in on.related and on.related[-1] == SLUG
    host = client.get("/learn/onam-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    onam_src = (_TEMPLATES / "onam-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in onam_src and onam_src.startswith("{# lastmod: 2026-12-20 #}")
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # No other 2027 festival page was edited to link here.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "navratri-2027", "dussehra-2027",
                  "krishna-janmashtami-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Hartalika Teej's.
    row = next(f for f in FESTIVALS if f.slug == "hartalika-teej")
    assert learn_article_for(row).slug == SLUG
    # /festivals cuts its cards to six months ahead, so the card for 3 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-03" in r.text
    # The homepage "Coming up" strip uses the same helper: from 1 August 2027 it includes this page, inside the first six.
    assert SLUG in [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 6)]
    # A SHADOW, recorded and pinned: `learn_article_for` matches by slug prefix only, so once 2027's Hartalika Teej has
    # passed the card carries the 2028 date (22 August 2028) and still links THIS page, which carries 2027 only.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-08-22" in r.text and "2027-09-03" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text
    # Control: the page itself prints neither of the other years' dates.
    page = _text(client)
    assert "2026" not in page and "2028" not in page and "22 August" not in page and "14 September" not in page


def test_ht_the_hero_is_one_gold_tick_and_one_dark_bar_and_the_corpus_has_no_source_for_the_festival(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-ht27"' in svg and 'id="desc-ht27"' in svg and 'aria-labelledby="title-ht27 desc-ht27"' in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flower", "leaf", "sand", "idol", "moon", "circle", "text", "image", "figure", "face", "pot", "lamp",
                 "wave", "swing", "hand"):
        assert not re.search(rf"\b{word}\b", visible), word
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: ONE gold vertical tick (Friday's sunrise) and one dark bar that begins strictly
    # left of it and ends strictly past it, inside the tick's vertical span.
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 1 and len(re.findall(r"<path ", svg)) == 1
    x1, y1, x2, y2 = ticks[0]
    assert x1 == x2 and y1 != y2  # vertical
    gold = re.search(r'<g fill="none" stroke="#C8A44D" stroke-width="(\d+\.?\d*)"', svg)
    assert gold and svg.count('stroke="#C8A44D"') == 1
    half = float(gold.group(1)) / 2
    assert float(gold.group(1)) <= 6  # thin
    bars = re.findall(r'<rect x="(\d+\.?\d*)" y="(\d+\.?\d*)" width="(\d+\.?\d*)" height="(\d+\.?\d*)"[^>]*fill="#140F1C"', svg)
    assert len(bars) == 1
    bx, by, bw, bh = map(float, bars[0])
    assert bx < x1 - half  # begins strictly left of the tick, clear of its stroke
    assert bx + bw > x1 + half  # and ends strictly past it, clear of its stroke
    top, bottom = min(y1, y2), max(y1, y2)
    assert top < by and by + bh < bottom  # the bar sits inside the tick's span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Not the same file as Onam's hero (two pages, two pictures).
    assert svg != (_STATIC / "learn/onam-2027/hero.svg").read_text(encoding="utf-8")
    # Controls: the bar moved onto the tick, or cut short of it, would fail the checks above.
    assert not (x1 < x1 - half)
    assert not (bx + (x1 - bx) > x1 + half)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200
    # The corpus: the page asserts no rite, story or window of its own because knowledge/*.md has none. A zero for the
    # TERMS, not the concept, and data/ was absent, so this is against knowledge/*.md only (11 files). When a source lands
    # this turns red and the page's silence is to be revisited, not edited around.
    paths = sorted(_KNOWLEDGE.glob("*.md"))
    texts = [p.read_text(encoding="utf-8").lower() for p in paths]
    assert len(texts) >= 5
    for term in ("hartalika", "teej", "nirjala", "pradosh", "pratah"):
        assert not any(term in t for t in texts), term
    # "Parvati" occurs only as the Venus deity (number 6 in numerology.md), never as the festival's story: pinned by context.
    par = [(p.name, ln) for p, t in zip(paths, texts) for ln in t.splitlines() if "parvati" in ln]
    assert par and all("venus" in ln or "lakshmi" in ln for _n, ln in par), par
    # Control: the scan does find what IS there (the sources the page does rest on).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "changes by exactly 12°" in ref and "tithis 1–15 are Shukla" in ref
    assert "| 3rd | 18th | Tritiya / Tadiya | Mars |" in ref and "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "pick the civil day where, at the" in ref and "time of sunrise, the Tithi has already occurred." in ref
