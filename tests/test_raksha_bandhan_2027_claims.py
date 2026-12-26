"""#1749 (slice 11): /learn/raksha-bandhan-2027/ states one date, a source, a computed Purnima window in words,
which day the Purnima belongs to, one disclosed Monday sentence and nothing else.

The date is NOT retyped here: Raksha Bandhan is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `lunar_dates`, `adhik_maas` and `chart._tithi_at`, so the registry row and the ephemeris
cannot drift apart. The weekdays are computed, never typed. The Purnima start and end are bisected from
`chart._tithi_at` (0-based Shukla index: 13 Chaturdashi, 14 Purnima, 15 first tithi of the waning fortnight).

NO CLOCK TIME IS PRINTED. The page says "the late morning on Monday" and "the early afternoon on Tuesday, about
an hour after noon", and this file pins those WORDS as inequalities (10:00 < start < 11:00 on the Monday;
12:30 < end < 13:30 on the Tuesday), and asserts that no `\\d:\\d\\d` and no `N am` / `N pm` is on the page.
Measured instants (bisected from chart._tithi_at, New Delhi, 2026-12-13): start Monday 2027-08-16 10:29:15 IST,
end Tuesday 2027-08-17 12:58:43 IST; sunrises Monday 05:50:31, Tuesday 05:51:03, Wednesday 05:51:35, tithi at
sunrise 13 / 14 / 15. The Purnima spans exactly one sunrise (Tuesday's).

THE FORK, DISCLOSED AND PINNED AS DATA: the Purnima also runs through part of Monday after sunrise, and the
midday reckoning (`lunar_dates.shukla_tithi_date(..., "madhyahna")`) returns Monday 2027-08-16. The almanacs reach
Tuesday through a Bhadra rule that is not in knowledge/*.md, so the page says one sentence about Monday and stays
on the sunrise rule; it names no madhyahna and does not explain why the almanacs skip Monday. If that reads as
too thin, the astro-auditor's fallback is Ganesh Chaturthi 2027 (a new slice), NOT a Bhadra explanation here.

Not printed, by design: 2026, 2028 and the adhika month, any clock time, `16 August`, `18 August`, `119`, and
anything from the registry row's own copy (`note_en`, `significance`, `observance`: UNSOURCED, tracked in #1764).

The corpus holds no source for the festival, Bhadra for the thread, aparahna or Shravani Upakarma: they have 0 hits
in knowledge/*.md. `data/` was ABSENT on the audit runner and on this one, so every absence is against
knowledge/*.md only, not against the seven books.

Date source (Drik Panchang, New Delhi, IST): Raksha Bandhan, Tuesday 17 August 2027, printed against
'Shravana, Shukla Purnima'; read 2026-12-13 by the astro-auditor from WebFetch summaries, not raw HTML
(https://www.drikpanchang.com/festivals/raksha-bandhan/raksha-bandhan-date-time.html?year=2027). Corpus:
the 12 degree definition (knowledge/vedic_reference.md section 29.1), Rao Table 3 (Purnima the fifteenth tithi),
the sunrise rule (section 29.6), amanta against purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "raksha-bandhan-2027"
NAME = "Raksha Bandhan"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and every later addition, copied verbatim from
# tests/test_devshayani_ekadashi_2027_claims.py (deliberately not imported, so a later slice cannot narrow
# them), with exactly THREE changes, each pinned below:
#   1. `chaturdashi` is removed from VS_EXTRA; it may appear ONCE (the Monday sunrise sentence), by count.
#   2. `ravan` (Ram Navami's ban on Ravana) becomes `\bravan`: "Shravana" is this festival's month and contains
#      the letters r-a-v-a-n. "Ravana" itself still trips (control below).
#   3. RB_EXTRA is new.
_BANNED_UGADI = (
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter"
    r"|krishna(?!\s+(paksha|amavasya)\b)|braj"
    r"|radha|good over evil|prescribed|bhadra|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
    r"|traditionally|favourable"
    r"|brahma|creation|creator|cheti|navreh|jhulelal|sindhi|kashmir"
    r"|samvat|samvatsara|vikram|shaka|raudra|plavanga|2084|1949"
    r"|diwali|govardhan|muhurat|muhurta|new beginning|fresh start|holding back"
)
_BANNED_RAM = (
    r"|valmiki|ramayan|ramcharit|tulsi|dasharath|dasaratha|kaushalya|\bravan|\bsita\b|lakshman"
    r"|punarvasu|karka|\bcancer\b|lagna|exalt"
    r"|avatar|incarnat|vishnu|dharma|righteous|virtue|steadfast|restraint|keeping one.s word|conquest"
    r"|ayodhya|lalla|tilak|janmabhoomi"
    r"|panakam|kosambari|sundar|balkand|bala kanda|cradle ceremony"
    r"|onion|garlic|vegetarian|sattvic|satvik|break(ing)? (the|a|your) fast|parana|\bsalt\b"
    r"|swaminarayan|vishu|puthandu|pohela|boishakha|baisakhi|vaisakhi|sankranti|solar new year"
    r"|bhadli"
    r"|smarta|smartha|vaishnava|iskcon|gaudiya|ramanandi|sampradaya|\bsect\b"
    r"|nine days|nine nights|nine-day|nine-night|ninth day of|last day|final day|culminat|conclud|closes"
    r"|lord of|ruled by|presid|\bsurya\b|raghuvansh|suryavansh|ikshvaku|solar (dynasty|race|line)"
    r"|viddha|best day|good day|lucky|blessed|merit\b|start new|begin new"
)
HJ_EXTRA = (
    r"|maruti|bajrang|anjan|kesari|chiranjiv|chitra|margazhi|deeksha|andhra|telangana|odisha|tamil"
    r"|mangal|\bmars\b|shani|chalisa"
    r"|birth|born|janm|tuesdays|same in every|dibrugarh"
)
AT_EXTRA = (
    r"|lakshmi|narayan|ganesha|mahabharata|draupadi|vyasa|sudama|treta|matangi|tagore|sattu|banke|bihari"
    r"|patra|purvahna|madhyahna|pradosh|prosper|wealth|fortune|invest|never diminish|inexhaust"
    r"|imperishable|eternal|diminish|parashur|hanuman|daan|charity|gold|jewel|silver|midday|forenoon"
    r"|akshaya"
)
VS_EXTRA = (
    r"|satyavan|yama\b|banyan|nirjala|chana|cotton|thread|sindoor|katha|108|circumambul|odd number"
    r"|husband|wife|married|long life|prosper|widow|pativrata|boon|argu|darsha|anvadhan|shivaratri"
    r"|karthigai|darshana|kabir|batuka|vaivaswata|kshaya|vriddhi|viddha|aparahna|parana|savitri"
    r"|fast\b|midday|forenoon|daan|charity"
)
GD_EXTRA = (
    r"|hasta|ten yogas|\bten\b|\bsins?\b|bihar|bengal|hottest|summer|\bheat\b|monsoon"
    r"|bhagirath|descen|shiva|jata|ancestor|ashes|sagar|tapas|himalay|haridwar|varanasi|kashi|prayag"
    r"|rishikesh|arghya|\blamp|diya|aarti|sherbet|hand fan|real descent|saptami"
    r"|dussehra|dashahara|dasahara|dasara"
)
DE_EXTRA = (
    r"|padma|hari shayani|monastic|chaturmasya|\bwari\b|pandharpur|vitthal|vithoba|prabodhini"
    r"|benefit|fasting|\bsins?\b|\bboon\b|\b119\b|2026|2028|yoganidra|yogic|shesha|ocean of milk"
    r"|sleep|slumber|four months|four lunar months|closed season|\d:\d\d|13 july|july 13"
)
# This page's additions (auditor ruling 2026-12-13, FORBIDDEN list): the rakhi, sibling, protection, thread,
# gift and sweet vocabulary, Shravani Upakarma, the Bhadra and Purnima-hour vocabulary, regional names of the
# day, the story figures, Rao's lord of the Purnima, any half of a tithi, the karana and Vishnu, and the two
# neighbouring digit dates.
RB_EXTRA = (
    r"|rakhi|rakshasutra|raksha sutra|thread|sister|brother|sibling|protect|gift|sweet|aarti|tilak"
    r"|shravani|upakarma|janeu|yajnopavita|sacred|bhadra|vishti|punchha|mukha|aparahna|aparahan|pradosh"
    r"|thread ceremony|rakhi muhurat|best time|vratraj|kajari|narali|nariyal|\bavani\b|avittam"
    r"|\bsavan\b|sawan|balarama|krishna|draupadi|\byama\b|\bindra\b|\bbali\b|lakshmi|\bonam\b|full moon"
    r"|saturn|first half|second half|karana|vishnu|16 august|august 16|18 august|august 18"
)
BANNED = re.compile(
    _BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA + DE_EXTRA + RB_EXTRA, re.IGNORECASE
)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage|sun in|meena|pisces|mesha|aries",
    re.IGNORECASE,
)
BANNED_CLAIMS = re.compile(
    r"new year|year begins|start of the year|vyapini|best time|good time|rikta|auspicious", re.IGNORECASE
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_DEVSHAYANI_SENTENCE = ('For an earlier festival of the same year, read '
                        '<a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>.')
# The inbound sentence on the Devshayani Ekadashi page: dateless, digit-free except that page's own year.
_RB_INBOUND = ('For the Purnima of the following month, read '
               '<a href="/learn/raksha-bandhan-2027/">Raksha Bandhan 2027</a>.')
# Slice 12's outbound sentence, dateless and digit-free except the page's own year. It is stripped from the ban
# scans by count, exactly as the Devshayani sentence is.
_GC_SENTENCE = ('For the Chaturthi of the following month, read '
                '<a href="/learn/ganesh-chaturthi-2027/">Ganesh Chaturthi 2027</a>.')
# Slice 17's outbound sentence to Nag Panchami 2027 (the Panchami of the same bright fortnight), dateless and digit-free
# except the target's own year; stripped from the ban scans by count like the other two.
_NP_SENTENCE = ('For the Panchami of the same bright fortnight, read '
                '<a href="/learn/nag-panchami-2027/">Nag Panchami 2027</a>.')
_MONDAY = "The Purnima also runs through part of Monday after sunrise; this page uses the sunrise rule and no other."
_CONVENTION = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Shravana "
               "Purnima is the same day under either; this page follows the amanta count.")
# Pinned count of the exact festival name in the body: the callout and the first paragraph under the first
# heading. The registry title and FAQ render outside the <article>, into the JSON-LD.
_NAME_IN_BODY = 2


def _rb_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "raksha-bandhan").dates[2027]


def _rb() -> date:
    return date.fromisoformat(_rb_iso())


def _day(d: date) -> str:
    """'Tuesday, 17 August 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template_text() -> str:
    """Template text with Jinja comments removed: the repro comment names sources, dates and the words the
    page itself must not print (`.*?` with re.S removes a multi-line comment)."""
    return re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)


def _page(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _article_element(html: str) -> str:
    """The <article> only: the chrome around it carries site-wide JSON-LD and nav text that are not claims
    about this festival."""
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


def _bounds(day: date) -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Purnima that holds `day`, in IST, by bisection on chart._tithi_at (index
    13 -> 14 at the start, 14 -> 15 at the end). The start is inside the day BEFORE (Monday 00:00 is still
    Chaturdashi, predicate `== 13`) and the end is inside the festival day (Tuesday 00:00 is already
    Purnima, predicate `== 14`). Both brackets are asserted before bisecting."""
    prev, nxt = _midnight(day - timedelta(days=1)), _midnight(day + timedelta(days=1))
    mid = _midnight(day)
    assert _tithi_idx(prev) == 13 and _tithi_idx(mid) == 14 and _tithi_idx(nxt) == 15
    return _edge(prev, mid, 13), _edge(mid, nxt, 14)


def _rb_bounds() -> tuple[datetime, datetime]:
    return _bounds(_rb())


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def test_rb_registry_row_is_17_august_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "raksha-bandhan")
    assert _rb_iso() == "2027-08-17"
    assert row.rule == "Shravana Purnima"
    # The lunar calendar and the registry agree on the day under the sunrise rule (the page's rule).
    assert shukla_tithi_date(2027, "Shravana", 15) == _rb()
    # No Adhik month in 2027, so Shravana is the nija month under both naming rules. DATA only: 2026 is not
    # printed.
    assert adhik_maas.intercalary_months(2027) == ()
    start, end = _rb_bounds()
    assert start.date() == _rb() - timedelta(days=1)
    assert end.date() == _rb()


def test_rb_the_midday_reckoning_returns_monday_which_is_why_the_page_carries_the_monday_sentence():
    # DATA only: the page never prints "madhyahna" (not in the corpus). This pins the FORK the disclosure
    # sentence exists for, so a change in the lunar-date maths makes the page's candour a red test.
    from astro_ai.lunar_dates import shukla_tithi_date

    assert shukla_tithi_date(2027, "Shravana", 15, "madhyahna") == _rb() - timedelta(days=1)
    assert shukla_tithi_date(2027, "Shravana", 15) == _rb()
    # Monday noon is Purnima (the Purnima began in the late morning), so "part of Monday after sunrise" is true.
    mon = _rb() - timedelta(days=1)
    start, _end = _rb_bounds()
    assert _sun(mon)[0] < start < _noon(mon)
    assert _tithi_idx(_noon(mon)) == 14


def test_rb_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _rb().strftime("%A") == "Tuesday"
    assert (_rb() - timedelta(days=1)).strftime("%A") == "Monday"
    assert (_rb() + timedelta(days=1)).strftime("%A") == "Wednesday"


def test_rb_the_purnima_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Monday 13 (Chaturdashi), Tuesday 14 (Purnima), Wednesday 15 (first of the waning fortnight).
    mon, tue, wed = _rb() - timedelta(days=1), _rb(), _rb() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (mon, tue, wed)] == [13, 14, 15]
    assert _tithi_idx(_sun(mon)[0]) != 14 and _tithi_idx(_sun(wed)[0]) != 14
    # The noon reading (DATA only: `midday` and `madhyahna` are banned from the page).
    assert [_tithi_idx(_noon(d)) for d in (mon, tue, wed)] == [14, 14, 15]
    # Midnights: Chaturdashi at Monday 00:00, Purnima at Tuesday 00:00, past it by Wednesday 00:00.
    assert [_tithi_idx(_midnight(d)) for d in (mon, tue, wed)] == [13, 14, 15]
    # The inequalities the sunrise rule needs: it began after Monday's sunrise, is running at Tuesday's, and
    # ended before Wednesday's. Exactly one sunrise falls inside it.
    start, end = _rb_bounds()
    assert start > _sun(mon)[0]
    assert start < _sun(tue)[0] < end
    assert end < _sun(wed)[0]
    inside = [d for d in (mon, tue, wed) if start <= _sun(d)[0] <= end]
    assert inside == [tue]
    # "about an hour after noon on Tuesday": noon on Tuesday is already Purnima.
    assert end > _noon(tue)


def test_rb_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _rb_bounds()
    text = _text(client)
    day0 = _midnight(_rb() - timedelta(days=1))
    assert start.date() == _rb() - timedelta(days=1) and end.date() == _rb()
    # "the late morning on Monday": 10:00 < start < 11:00. "the early afternoon on Tuesday, about an hour
    # after noon": 12:30 < end < 13:30. The WORDS are pinned by the inequalities; no number is printed.
    assert day0 + timedelta(hours=10) < start < day0 + timedelta(hours=11)
    day1 = _midnight(_rb())
    assert day1 + timedelta(hours=12, minutes=30) < end < day1 + timedelta(hours=13, minutes=30)
    assert (f"reads the Purnima as beginning in the late morning on {start:%A} and ending in the early "
            f"afternoon on {end:%A}, about an hour after noon.") in text
    assert start.strftime("%A") == "Monday" and end.strftime("%A") == "Tuesday"
    assert "computed here, not taken from Drik Panchang" in text
    assert "another almanac may differ by a few minutes" in text
    # No clock time of any kind, and no hour with am or pm.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    assert text.count(" noon") == 1
    for digit_date in ("16 August", "August 16", "18 August", "August 18", "16th", "18th"):
        assert digit_date not in text, digit_date
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip, so only a sunset STATEMENT is banned.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint", "purvahna",
                 "aparahna", "pradosh", "tonight", "parana", "pāraṇa", "bhadra", "vishti"):
        assert word not in text.lower(), word


def test_rb_the_window_words_move_when_the_numbers_move():
    # Control: the inequalities above are the verdict, so moving an instant across a bound moves the verdict.
    start, end = _rb_bounds()
    day0 = _midnight(_rb() - timedelta(days=1))
    assert day0 + timedelta(hours=10) < start < day0 + timedelta(hours=11)
    late_start = start + timedelta(hours=2)
    assert not (day0 + timedelta(hours=10) < late_start < day0 + timedelta(hours=11))
    day1 = _midnight(_rb())
    evening_end = end + timedelta(hours=4)
    assert not (day1 + timedelta(hours=12, minutes=30) < evening_end < day1 + timedelta(hours=13, minutes=30))


def test_rb_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_rb())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own,
    # on a line with the WHOLE name "Raksha Bandhan": the date gate attributes a date only to a registry
    # phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    mon, tue, wed = _rb() - timedelta(days=1), _rb(), _rb() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {mon:%A}’s sunrise is Chaturdashi, at {tue:%A}’s sunrise it is Purnima, and at "
            f"{wed:%A}’s sunrise it is the first tithi of the waning fortnight") in text
    for phrase in ("the Purnima of Shravana’s bright fortnight", "Shravana, Shukla Purnima", "amanta",
                   "purnimanta", "running at sunrise", "changes by exactly 12 degrees",
                   "a tithi can span two civil days", "The sunrise rule explained below gives the same Tuesday",
                   "Purnima is the fifteenth tithi, the last of the waxing, Shukla, fortnight",
                   f"{tue:%A} is the only day on which it is running at sunrise",
                   "So the Purnima began after Monday’s sunrise, was running at Tuesday’s, and had ended "
                   "before Wednesday’s"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_rb_the_monday_sentence_is_the_one_disclosure_and_gives_no_reason(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(_MONDAY) == 1 and template.count(_MONDAY) == 1
    # The ruling forbids "because" and any explanation of why the almanacs skip Monday: the sentence is a
    # statement and an admission of the rule used, nothing more.
    assert "because" not in _MONDAY.lower() and "madhyahna" not in _MONDAY.lower()
    assert "this page uses the sunrise rule and no other" in text
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("madhyahna", "midday", "aparahna", "bhadra", "vishti", "skip", "almanacs"):
            assert word not in low, word
        # "because" is on the page once, in the shared "no sourced window" clause (the ruling's words); no
        # sentence that names Monday may carry it.
        for sentence in re.split(r"(?<=[.;])\s+", low):
            assert not ("monday" in sentence and "because" in sentence), sentence
        assert low.count("because") <= 1
    # Controls: a reason or an explanation next to Monday is what the scan above would catch.
    for written in ("Monday is skipped because of Bhadra", "the almanacs skip Monday", "the midday reading gives Monday"):
        assert any(w in written.lower() for w in ("because", "skip", "midday", "bhadra")), written


def test_rb_the_page_gives_no_window_no_prohibition_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no clock time and no time window for any rite" in text
    assert "It does not give a clock time or a time window for any rite" in text
    assert "it does not say what the day is good for or what keeping it achieves" in text
    assert "It tells no story of the day" in text
    assert "It does not say which hours of Monday or Tuesday suit any rite" in text
    assert f"{_rb():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi|parana", text, re.IGNORECASE)
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "avoid", "banned"):
        assert word not in text.lower(), word


def test_rb_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        for stray in (r"\b16 August", r"\b18 August", r"\b15 August", r"\b19 August", r"\bAugust 1[0-9]",
                      r"\b119\b", "2026", "2028"):
            assert not re.search(stray, body), stray
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        # August carries only the festival day.
        assert set(re.findall(r"\b(\d{1,2}) August\b", body)) == {str(_rb().day)}
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # No nakshatra and no Moon-in claim for the day.
    for body in (text, template, _registry_text()):
        assert not re.search(r"nakshatra|\bmoon in\b", body, re.IGNORECASE)


def test_rb_no_clock_time_anywhere(client):
    for body in (_text(client), _html.unescape(_visible_template_text()), _registry_text()):
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
    # Controls: the patterns catch what they are for.
    assert re.search(r"\d:\d\d", "begins at 10:29") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "about 1 pm", re.IGNORECASE)


def test_rb_the_convention_sentence_is_the_shukla_one(client):
    text = _text(client)
    for phrase in ("This site’s calendar follows the amanta month, which opens at the new moon.",
                   "in which a month ends with the end of the waxing fortnight", _CONVENTION):
        assert phrase in text, phrase
    # The Vat sentence is for a Krishna fortnight and is FALSE here; none of its forms may appear.
    for vat_form in ("name differs", "differs under", "Vaishakha there", "this waning fortnight",
                     "belongs to Shravana", "prints it as", "Bhadrapada"):
        assert vat_form not in text, vat_form
        assert vat_form not in _registry_text(), vat_form
    assert "last day" not in text.lower()
    # No second reckoning, no school and no Adhik month is named.
    for word in ("adhik", "adhika", "nija", "smarta", "vaishnava", "sampradaya", "school", "sect"):
        assert not re.search(rf"\b{word}\b", text.lower()), word


def test_rb_chaturdashi_is_on_the_page_once_the_one_relaxation_of_the_vat_ban(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.lower().count("chaturdashi") == 1 and template.lower().count("chaturdashi") == 1
    assert "chaturdashi" not in _registry_text().lower()
    # It is in the Monday sunrise sentence and nowhere else.
    assert re.search(r"Monday’s sunrise is Chaturdashi,", text)
    # The other relaxation (Shravana against Ram's `ravan` ban) and its control: Ravana still trips.
    assert not BANNED.search("Shravana") and BANNED.search("Ravana") and BANNED.search("the ten heads of Ravan")
    # Nothing else was removed: `wednesday` was never banned in this chain, and the Tuesday/Mars link stays shut.
    for written in ("Tuesdays", "Mangal", "Mars Tuesday", "Shani"):
        assert BANNED.search(written), written
    assert not BANNED.search("Chaturdashi")


def test_rb_the_exact_name_is_used_and_no_other_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(NAME) == _NAME_IN_BODY
    assert template.count(NAME) == _NAME_IN_BODY
    for body in (text, template, _registry_text()):
        # Every `raksha` is inside the exact name; no other name for the day is used.
        assert body.lower().count("raksha") == body.count(NAME)
        assert body.lower().count("bandhan") == body.count(NAME)
        assert not re.search(r"rakhi|rakshabandhan|raksha-bandhan|rakhi purnima|rakri|salono|saloni|nariyal",
                             body, re.IGNORECASE)
    assert SLUG.startswith("raksha-bandhan-")


def test_rb_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("rakhi", "sister", "brother", "sibling", "protect", "protection", "gift", "sweet", "tilak", "aarti",
                     "shravani", "upakarma", "janeu", "sacred", "bhadra", "vishti", "punchha", "aparahna", "pradosh",
                     "vratraj", "kajari", "narali", "avani", "avittam", "savan", "sawan", "balarama", "krishna",
                     "draupadi", "yama", "indra", "bali", "lakshmi", "onam", "saturn", "karana", "vishnu",
                     "smarta", "vaishnava", "merit", "boon", "sin", "benefit", "fasting", "parana",
                     "region", "regional", "south", "north", "maharashtra", "gujarat", "nepal"):
            assert not re.search(rf"\b{word}s?\b", low), word
        assert "full moon" not in low and "thread" not in low and "first half" not in low
    # Controls: the same words, when written, are caught.
    for written in ("rakhi", "rakshasutra", "raksha sutra", "thread", "sister", "brother", "sibling", "protect",
                    "protection", "gift", "sweet", "tilak", "aarti", "Shravani Upakarma", "janeu", "yajnopavita",
                    "sacred", "Bhadra", "Vishti", "Punchha", "Mukha", "Aparahna", "Aparahan", "Pradosh",
                    "thread ceremony", "rakhi muhurat", "best time", "Vratraj", "Kajari", "Narali", "Nariyal",
                    "Avani", "Avittam", "Savan", "Sawan", "Balarama", "Krishna", "Draupadi", "Yama", "Indra", "Bali",
                    "Lakshmi", "Onam", "full moon", "Saturn", "first half", "second half", "karana", "Vishnu",
                    "16 August", "18 August", "2026", "2028", "05:51"):
        assert BANNED.search(written), written
    # `bali`, `yama`, `indra`, `avani` and `savan` carry word boundaries, so they do not hide in other words.
    for innocent in ("Chaturdashi", "Shravana", "Purnima", "Shukla", "Monday", "Tuesday", "Wednesday", "ephemeris",
                     "calendar", "Drik Panchang", "sunrise", "waning", "fortnight", "rite", "Devshayani"):
        assert not BANNED.search(innocent), innocent
    assert BANNED_REASONS.search("Saturn is the lord of the Purnima")


def test_rb_banned_phrases_are_absent_in_the_template():
    _check_banned("template")


def test_rb_banned_phrases_are_absent_in_the_registry_entry():
    _check_banned("registry")


def test_rb_banned_phrases_are_absent_in_the_rendered_article(client):
    raw = _article_element(_page(client))
    assert raw.count(_DEVSHAYANI_SENTENCE) == 1 and raw.count(_GC_SENTENCE) == 1 and raw.count(_NP_SENTENCE) == 1
    rendered = _html.unescape(_squash(raw.replace(_DEVSHAYANI_SENTENCE, "").replace(_GC_SENTENCE, "")
                                      .replace(_NP_SENTENCE, "")))
    # The exact name is stripped by count, so a stray extra mention cannot hide behind the strip.
    assert rendered.count(NAME) == _NAME_IN_BODY
    scan = rendered.replace(NAME, "")
    assert not BANNED.search(scan), BANNED.search(scan).group(0)
    assert not BANNED_REASONS.search(scan), BANNED_REASONS.search(scan).group(0)
    assert not BANNED_CLAIMS.search(scan), BANNED_CLAIMS.search(scan).group(0)
    for survivor in ("Shravana", "Purnima", "Chaturdashi", "Shukla", "Monday", "Tuesday", "Wednesday"):
        assert survivor in scan, survivor
        assert not BANNED.search(survivor), survivor


def _check_banned(where):
    # Strip only the two pinned outbound sentences (each carries an anchor tag and the name of the page it
    # points at) and the exact festival name; never loosen the regex.
    template = _template_source()
    assert template.count(_DEVSHAYANI_SENTENCE) == 1 and template.count(_GC_SENTENCE) == 1
    assert template.count(_NP_SENTENCE) == 1
    template_text = _html.unescape(
        _visible_template_text().replace(_DEVSHAYANI_SENTENCE, "").replace(_GC_SENTENCE, "")
        .replace(_NP_SENTENCE, ""))
    assert template_text.count(NAME) == _NAME_IN_BODY
    template_scan = template_text.replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    scanned = template_scan if where == "template" else registry_scan
    assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
    assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
    assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text, and the names that ARE on the page do not trip.
    for survivor in ("Shravana", "Purnima", "Chaturdashi", "Shukla"):
        assert not BANNED.search(survivor), survivor
    assert BANNED.search("Ganga Dussehra") and BANNED.search("the Smarta view") and BANNED.search("Hari Shayani")
    assert BANNED.search("a muhurat for the rite") and BANNED.search("madhyahna") and BANNED.search("the parana")
    assert BANNED.search("a fast is kept") and BANNED.search("the rakhi") and BANNED.search("10:29")
    assert BANNED.search("the Bhadra karana") and BANNED.search("a thread is tied") and BANNED.search("Shravani")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED_REASONS.search("Saturn rules the Purnima") and BANNED.search("traditionally")


def test_rb_registry_copy_the_auditor_ruled_out_is_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "raksha-bandhan")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for banned in ("shravani upakarma", "aarti", "tilak", "bhadra", "raksha sutra", "rakshasutra", "sacred thread",
                   "light fast", "lifelong protection", "wrist", "restatement"):
        assert banned.lower() not in page, banned
    for field in (row.note_en, row.significance, row.observance):
        for sentence in re.split(r"(?<=[.;—])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_rb_the_page_tells_no_story_and_gives_no_rule_the_corpus_lacks(client):
    text = _text(client)
    assert "It tells no story of the day." in text
    assert _html.unescape(_visible_template_text()).count("It tells no story of the day.") == 1
    for word in ("legend", "myth", "once upon", "according to", "believed", "said to", "custom", "tradition"):
        assert word not in text.lower(), word


def test_rb_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_rb_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Raksha Bandhan 2027" in r.text


def test_rb_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles; the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related == ("devshayani-ekadashi-2027", "ganga-dussehra-2027", "vivah-muhurat-2027")
    assert "17 August" in a.seo_title and "17 August" in a.seo_description
    assert a.last_updated == "2026-12"
    assert a.category == "Life Questions" and a.read_time == "3 min"


def test_rb_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert len(faqs) == 4
    assert faqs[0]["q"] == "When is Raksha Bandhan in 2027?"
    assert _day(_rb()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"] and "Shravana, Shukla Purnima" in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_rb().strftime("%A") + ".")
    start, end = _rb_bounds()
    assert (f"begins in the late morning on {start:%A} and ends in the early afternoon on {end:%A} "
            f"(computed here, not taken from Drik Panchang)") in faqs[1]["a"]
    assert f"running at {_rb():%A}'s sunrise, and at neither {_rb() - timedelta(days=1):%A}'s nor " \
           f"{_rb() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    wed = faqs[2]
    assert wed["q"] == f"What is the tithi at {(_rb() + timedelta(days=1)):%A}'s sunrise?"
    assert wed["a"].startswith("The first tithi of the waning fortnight.")
    assert "Krishna Pratipada" not in wed["a"]
    last = faqs[3]
    assert last["q"] == "What does this page not give?"
    assert last["a"].startswith("It gives no clock time, no time window for any rite")
    assert "no story of it" in last["a"]
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert not re.search(r"\b16 August|\bAugust 16|\b18 August|\b119\b", both)
        assert "2026" not in both and "2028" not in both
        assert not re.search(r"smarta|vaishnava|rakhi|sister|brother|protect|thread|bhadra|vishti|wedding|vivah|parana|\bfast\b",
                             both, re.IGNORECASE)
    # Textually distinct from every other article's FAQ answers (earlier festival entries share one tail).
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in faqs} & earlier)
    assert len({f["a"] for f in faqs}) == len(faqs)
    assert not any(f["a"].endswith("is the reference for yours.") and "time window for any rite" in f["a"] for f in faqs)


def test_rb_page_links_the_hub_the_panchang_and_devshayani_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/devshayani-ekadashi-2027/", "/learn/ganesh-chaturthi-2027/",
                 "/learn/nag-panchami-2027/"):
        assert f'href="{href}"' in html
    # The outbound links are on dateless words, each pinned once in the source.
    assert _template_source().count(_DEVSHAYANI_SENTENCE) == 1
    assert not re.search(r"\d", _DEVSHAYANI_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_GC_SENTENCE) == 1
    assert not re.search(r"\d", _GC_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_NP_SENTENCE) == 1
    assert not re.search(r"\d", _NP_SENTENCE.replace("2027", "").replace("-", ""))
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/devshayani-ekadashi-2027/", "/learn/ganesh-chaturthi-2027/",
        "/learn/nag-panchami-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha", "griha"):
        assert word not in lowered, word


def test_rb_devshayani_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "devshayani-ekadashi-2027.html").read_text(encoding="utf-8")
    assert src.count(_RB_INBOUND) == 1
    assert not re.search(r"\d", _RB_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _RB_INBOUND.lower()
    # The Devshayani page keeps its other claims: the exact name and its Chaturmas sentence still appear once.
    visible = re.sub(r"\{#.*?#\}", "", src, flags=re.S)
    assert visible.count("Devshayani Ekadashi") == 2
    assert visible.count("We have not found a Chaturmas rule") == 1
    # Digits on that page are unchanged by the new sentence: it adds none beyond its own 2027.
    assert set(re.findall(r"\b(\d{1,2}) (?:July|August)\b", visible)) == {"14"}


def test_rb_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    # Abstract only: no text element, no image, no moon, no figure, thread, knot, wrist, hand or lamp imagery.
    assert "<text" not in svg and "<image" not in svg
    assert 'id="title-rb27"' in svg and "-rb27" in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("moon", "rakhi", "thread", "knot", "wrist", "hand", "figure", "sister", "brother", "gift", "lamp",
                 "flame", "vishnu", "text", "image", "protect"):
        assert word not in visible, word
    # Fifteen rays and fifteen dots (Purnima is the fifteenth tithi): counted in their own groups.
    rays = re.search(r"<!-- Fifteen rays -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    dots = re.search(r"<!-- Fifteen dots -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    assert rays and dots
    assert len(re.findall(r"<path ", rays.group(1))) == 15
    assert len(re.findall(r"<circle ", dots.group(1))) == 15
    assert hero in _page(client)


def test_rb_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "raksha-bandhan")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the earlier slices' card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _rb() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_rb_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_rb_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
