"""#1749 (slice 12): /learn/ganesh-chaturthi-2027/ states one date, a source, a computed Chaturthi window in words,
which day the Chaturthi belongs to, one disclosed Friday sentence and nothing else.

The date is NOT retyped here: Ganesh Chaturthi is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `lunar_dates`, `adhik_maas` and `chart._tithi_at`, so the registry row and the ephemeris
cannot drift apart. The weekdays are computed, never typed. The Chaturthi start and end are bisected from
`chart._tithi_at` (0-based Shukla index: 2 Tritiya, 3 Chaturthi, 4 Panchami).

NO CLOCK TIME IS PRINTED. The page says "the afternoon on Friday" and "a little after noon on Saturday", and this
file pins those WORDS as inequalities (14:00 < start < 15:00 on the Friday; 12:00 < end < 13:00 on the Saturday),
and asserts that no `\\d:\\d\\d` and no `N am` / `N pm` is on the page. Measured instants (bisected from
chart._tithi_at, New Delhi, 2026-12-13): start Friday 2027-09-03 14:19:31 IST, end Saturday 2027-09-04 12:26:22
IST; sunrises Friday 05:59:48, Saturday 06:00:18, Sunday 06:00:48; tithi at sunrise 2 / 3 / 4. The Chaturthi spans
exactly one sunrise (Saturday's).

THE FRIDAY SENTENCE IS A DISCLOSURE, NOT A FORK. The Chaturthi also begins on Friday afternoon, after Friday's
sunrise, so the page says so in one sentence and stays on the sunrise rule. Unlike Raksha Bandhan, no reckoning
moves the date: the midday reckoning (`lunar_dates.shukla_tithi_date(..., "madhyahna")`) also returns Saturday,
and Friday noon is still Tritiya. That is pinned below as DATA; the page names no madhyahna.

Not printed, by design: 2026, 2028 and the adhika month, any clock time, `3 September`, `5 September`, Rao's lord
of the Chaturthi (Mercury, L2132), Anant Chaturdashi (skipped by the ruling), and anything from the registry row's
own copy (`note_en`, `significance`, `observance`, `observance_window`: UNSOURCED, tracked in #1764; its "before any
work begins" also contradicts the panchang note on Rikta, L2497-2501, #398).

The corpus holds no source for the festival, the month name Bhadrapada, madhyahna for the festival, or any rite: they
have 0 hits in knowledge/*.md. `data/` was ABSENT on the audit runner and on this one, so every absence is against
knowledge/*.md only, not against the seven books.

Date source (Drik Panchang, New Delhi, IST): Ganesh Chaturthi, Saturday 4 September 2027, printed against
'Bhadrapada, Shukla Chaturthi'; read 2026-12-13 by the astro-auditor from WebFetch summaries, not raw HTML. Corpus
(src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (section 29.1, L2106-2112), paksha
(L2118-2121), Rao Table 3 (Chaturthi the fourth tithi, names Tritiya/Chaturthi/Panchami, L2131-2133), the sunrise
rule (section 29.6, L2374-2389), amanta against purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "ganesh-chaturthi-2027"
NAME = "Ganesh Chaturthi"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and every later addition, copied verbatim from
# tests/test_raksha_bandhan_2027_claims.py (deliberately not imported, so a later slice cannot narrow them), with
# exactly THREE changes, each pinned below:
#   1. `bhadra` becomes `\bbhadra\b` in _BANNED_UGADI and in RB_EXTRA: "Bhadrapada" is this festival's month and
#      contains the letters b-h-a-d-r-a. "Bhadra" and "the Bhadra karana" still trip (control below).
#   2. `chaturdashi` is a plain ban again (GC_EXTRA): Anant Chaturdashi is skipped and the page never names it.
#   3. GC_EXTRA is new.
# RB's `\bravan` is kept (Ravana still trips).
_BANNED_UGADI = (
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter"
    r"|krishna(?!\s+(paksha|amavasya)\b)|braj"
    r"|radha|good over evil|prescribed|\bbhadra\b|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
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
RB_EXTRA = (
    r"|rakhi|rakshasutra|raksha sutra|thread|sister|brother|sibling|protect|gift|sweet|aarti|tilak"
    r"|shravani|upakarma|janeu|yajnopavita|sacred|\bbhadra\b|vishti|punchha|mukha|aparahna|aparahan|pradosh"
    r"|thread ceremony|rakhi muhurat|best time|vratraj|kajari|narali|nariyal|\bavani\b|avittam"
    r"|\bsavan\b|sawan|balarama|krishna|draupadi|\byama\b|\bindra\b|\bbali\b|lakshmi|\bonam\b|full moon"
    r"|saturn|first half|second half|karana|vishnu|16 august|august 16|18 august|august 18"
)
# This page's additions (auditor ruling 2026-12-13, FORBIDDEN list): the deity's names and the story of its birth,
# the rite (murti, installation, the days, visarjan, offerings, recitation), the regions, the moon-sighting avoidance
# and its story, the neighbouring festivals, Rao's lord of the Chaturthi and Ketu, the Rikta and "before any work"
# vocabulary, Anant Chaturdashi, and the two neighbouring digit dates.
GC_EXTRA = (
    r"|ganapati|vinayak|vighna|siddhivinayak|\bmurti|pranapratishtha|shodashopachar|install|visarjan|immers"
    r"|pandal|modak|twenty-one|durva|atharvashirsha|maharashtra|lokmanya|kerala|hartalika|upakarma|gowri"
    r"|rishi panchami|samvatsari|agastya|varaha|skanda|sankashti|angarki|vinayaki|moon-sight|moon sight"
    r"|chandra darshan|mithya|false accusation|syamantaka|mercury|\bketu\b|rikta|obstacle|before any work"
    r"|any work|new work|eleven|ten days|\bganesh\b|\bganesha\b|chaturdashi|\banant|3 september|5 september"
    r"|september 3|september 5|\bappearance\b|\bbirth (of|and)|elephant|trunk"
)
BANNED = re.compile(
    _BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA + DE_EXTRA + RB_EXTRA + GC_EXTRA,
    re.IGNORECASE,
)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|mercury|vivah|wedding|marriage|sun in|meena|pisces"
    r"|mesha|aries",
    re.IGNORECASE,
)
BANNED_CLAIMS = re.compile(
    r"new year|year begins|start of the year|vyapini|best time|good time|rikta|auspicious", re.IGNORECASE
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
# The one outbound sentence to the Raksha Bandhan page, dateless and digit-free except that page's own year. It is
# stripped from the ban scans by count (it carries an anchor tag and the name of the earlier page).
_RB_SENTENCE = ('For the Purnima of the month before, read '
                '<a href="/learn/raksha-bandhan-2027/">Raksha Bandhan 2027</a>.')
# The inbound sentence on the Raksha Bandhan page.
_GC_INBOUND = ('For the Chaturthi of the following month, read '
               '<a href="/learn/ganesh-chaturthi-2027/">Ganesh Chaturthi 2027</a>.')
# Slice 13's outbound sentence on this page, dateless and digit-free except the next page's own year. It is
# stripped from the ban scans by count, exactly as the Raksha Bandhan sentence is (it names Diwali, a banned word
# elsewhere on this page).
_DW_INBOUND = ('For the new moon of the following month, read '
               '<a href="/learn/diwali-2027/">Diwali 2027</a>.')
# Slice 18's outbound sentence on this page (#1749), dateless and digit-free except that page's own year. It is
# stripped from the ban scans by count, exactly as the other two are (it names Krishna, a banned word elsewhere on
# this page).
_JM_SENTENCE = ('For an earlier festival of the same year, read '
                '<a href="/learn/krishna-janmashtami-2027/">Krishna Janmashtami 2027</a>.')
_FRIDAY = "The Chaturthi also begins on Friday afternoon, after sunrise; this page uses the sunrise rule and no other."
_CONVENTION = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Bhadrapada Shukla "
               "Chaturthi is the same day under either; this page follows the amanta count.")
# Pinned count of the exact festival name in the body: the callout and the first paragraph under the first
# heading. The registry title and FAQ render outside the <article>, into the JSON-LD.
_NAME_IN_BODY = 2


def _gc_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "ganesh-chaturthi").dates[2027]


def _gc() -> date:
    return date.fromisoformat(_gc_iso())


def _day(d: date) -> str:
    """'Saturday, 4 September 2027' from a date, with no zero-padded day."""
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
    """(start, end) of the Shukla Chaturthi that holds `day`, in IST, by bisection on chart._tithi_at (index
    2 -> 3 at the start, 3 -> 4 at the end). The start is inside the day BEFORE (Friday 00:00 is still Tritiya,
    predicate `== 2`) and the end is inside the festival day (Saturday 00:00 is already Chaturthi, predicate
    `== 3`). Every bracket is asserted before bisecting."""
    prev, nxt = _midnight(day - timedelta(days=1)), _midnight(day + timedelta(days=1))
    mid = _midnight(day)
    assert _tithi_idx(prev) == 2 and _tithi_idx(mid) == 3 and _tithi_idx(nxt) == 4
    return _edge(prev, mid, 2), _edge(mid, nxt, 3)


def _gc_bounds() -> tuple[datetime, datetime]:
    return _bounds(_gc())


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def test_gc_registry_row_is_4_september_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "ganesh-chaturthi")
    assert _gc_iso() == "2027-09-04"
    assert row.rule == "Bhadrapada Shukla Chaturthi"
    # The lunar calendar and the registry agree on the day under the sunrise rule (the page's rule).
    assert shukla_tithi_date(2027, "Bhadrapada", 4) == _gc()
    # No Adhik month in 2027, so Bhadrapada is the nija month under both naming rules. DATA only: 2026 is not
    # printed.
    assert adhik_maas.intercalary_months(2027) == ()
    start, end = _gc_bounds()
    assert start.date() == _gc() - timedelta(days=1) and start.strftime("%A") == "Friday"
    assert end.date() == _gc() and end.strftime("%A") == "Saturday"


def test_gc_the_midday_reckoning_agrees_so_the_friday_sentence_is_a_disclosure_not_a_fork():
    # DATA only: the page never prints "madhyahna" (not in the corpus). Unlike Raksha Bandhan, no reckoning moves
    # the date to the Friday, so the Friday sentence is a disclosure of the rule used and not an admission of a fork.
    from astro_ai.lunar_dates import shukla_tithi_date

    assert shukla_tithi_date(2027, "Bhadrapada", 4, "madhyahna") == _gc()
    assert shukla_tithi_date(2027, "Bhadrapada", 4) == _gc()
    fri = _gc() - timedelta(days=1)
    # Friday noon is still Tritiya (idx 2); Saturday noon is Chaturthi (idx 3).
    assert _tithi_idx(_noon(fri)) == 2 and _tithi_idx(_noon(_gc())) == 3
    start, _end = _gc_bounds()
    # The Chaturthi began after Friday's sunrise and after Friday's noon: "no reckoning moves it to Friday".
    assert start > _sun(fri)[0] and start > _noon(fri)


def test_gc_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _gc().strftime("%A") == "Saturday"
    assert (_gc() - timedelta(days=1)).strftime("%A") == "Friday"
    assert (_gc() + timedelta(days=1)).strftime("%A") == "Sunday"


def test_gc_the_chaturthi_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Friday 2 (Tritiya), Saturday 3 (Chaturthi), Sunday 4 (Panchami).
    fri, sat, sun = _gc() - timedelta(days=1), _gc(), _gc() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (fri, sat, sun)] == [2, 3, 4]
    assert _tithi_idx(_sun(fri)[0]) != 3 and _tithi_idx(_sun(sun)[0]) != 3
    # The noon reading (DATA only: `midday` and `madhyahna` are banned from the page): Friday noon is Tritiya,
    # Saturday noon is Chaturthi, and Sunday noon is already past Panchami (idx 5, Shashti).
    assert [_tithi_idx(_noon(d)) for d in (fri, sat, sun)] == [2, 3, 5]
    # Midnights: Tritiya at Friday 00:00, Chaturthi at Saturday 00:00, Panchami at Sunday 00:00.
    assert [_tithi_idx(_midnight(d)) for d in (fri, sat, sun)] == [2, 3, 4]
    # The inequalities the sunrise rule needs: it began after Friday's sunrise, is running at Saturday's, and
    # ended before Sunday's. Exactly one sunrise falls inside it.
    start, end = _gc_bounds()
    assert start > _sun(fri)[0]
    assert start < _sun(sat)[0] < end
    assert end < _sun(sun)[0]
    inside = [d for d in (fri, sat, sun) if start <= _sun(d)[0] <= end]
    assert inside == [sat]
    # "a little after noon on Saturday": noon on Saturday is still Chaturthi.
    assert end > _noon(sat)


def test_gc_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _gc_bounds()
    text = _text(client)
    day0 = _midnight(_gc() - timedelta(days=1))
    assert start.date() == _gc() - timedelta(days=1) and end.date() == _gc()
    # "the afternoon on Friday": 14:00 < start < 15:00. "a little after noon on Saturday": 12:00 < end < 13:00.
    # The WORDS are pinned by the inequalities; no number is printed.
    assert day0 + timedelta(hours=14) < start < day0 + timedelta(hours=15)
    day1 = _midnight(_gc())
    assert day1 + timedelta(hours=12) < end < day1 + timedelta(hours=13)
    assert (f"reads the Chaturthi as beginning in the afternoon on {start:%A} and ending a little after noon "
            f"on {end:%A}.") in text
    assert start.strftime("%A") == "Friday" and end.strftime("%A") == "Saturday"
    assert "computed here, not taken from Drik Panchang" in text
    assert "another almanac may differ by a few minutes" in text
    # No clock time of any kind, and no hour with am or pm.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    assert text.count(" noon") == 1
    for digit_date in ("3 September", "September 3", "5 September", "September 5", "3rd", "5th"):
        assert digit_date not in text, digit_date
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip, so only a sunset STATEMENT is banned.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint", "purvahna",
                 "aparahna", "pradosh", "tonight", "parana", "pāraṇa", "vishti"):
        assert word not in text.lower(), word
    # `bhadra` the word, not Bhadrapada the month (control: test_gc_the_bhadra_ban_matches_the_word_not_the_month).
    assert not re.search(r"\bbhadra\b", text, re.IGNORECASE)


def test_gc_the_window_words_move_when_the_numbers_move():
    # Control: the inequalities above are the verdict, so moving an instant across a bound moves the verdict.
    start, end = _gc_bounds()
    day0 = _midnight(_gc() - timedelta(days=1))
    assert day0 + timedelta(hours=14) < start < day0 + timedelta(hours=15)
    late_start = start + timedelta(hours=2)
    assert not (day0 + timedelta(hours=14) < late_start < day0 + timedelta(hours=15))
    day1 = _midnight(_gc())
    evening_end = end + timedelta(hours=4)
    assert not (day1 + timedelta(hours=12) < evening_end < day1 + timedelta(hours=13))


def test_gc_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_gc())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own,
    # on a line with the WHOLE name "Ganesh Chaturthi": the date gate attributes a date only to a registry
    # phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    fri, sat, sun = _gc() - timedelta(days=1), _gc(), _gc() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {fri:%A}’s sunrise is Tritiya, at {sat:%A}’s sunrise it is Chaturthi, and at "
            f"{sun:%A}’s sunrise it is Panchami") in text
    for phrase in ("the Chaturthi of Bhadrapada’s bright fortnight", "Bhadrapada, Shukla Chaturthi", "amanta",
                   "purnimanta", "running at sunrise", "changes by exactly 12 degrees",
                   "a tithi can span two civil days", "The sunrise rule explained below gives the same Saturday",
                   "Chaturthi is the fourth tithi of the waxing, Shukla, fortnight",
                   f"{sat:%A} is the only day on which it is running at sunrise",
                   "So the Chaturthi began after Friday’s sunrise, was running at Saturday’s, and had ended "
                   "before Sunday’s"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_gc_the_friday_sentence_is_the_one_disclosure_and_gives_no_reason(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(_FRIDAY) == 1 and template.count(_FRIDAY) == 1
    # The ruling gives no reason for the Friday start and no second reckoning: the sentence is a statement and an
    # admission of the rule used, nothing more.
    assert "because" not in _FRIDAY.lower() and "madhyahna" not in _FRIDAY.lower()
    assert "this page uses the sunrise rule and no other" in text
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("madhyahna", "midday", "aparahna", "vishti", "skip", "almanacs"):
            assert word not in low, word
        assert not re.search(r"\bbhadra\b", low)
        # "because" is on the page once, in the shared "no sourced window" clause (the ruling's words); no
        # sentence that names Friday may carry it.
        for sentence in re.split(r"(?<=[.;])\s+", low):
            assert not ("friday" in sentence and "because" in sentence), sentence
        assert low.count("because") <= 1
    # Controls: a reason or an explanation next to Friday is what the scan above would catch.
    for written in ("Friday is skipped because of Bhadra", "the almanacs skip Friday", "the midday reading gives Friday"):
        assert any(w in written.lower() for w in ("because", "skip", "midday", "bhadra")), written


def test_gc_the_page_gives_no_window_no_prohibition_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no clock time and no time window for any rite" in text
    assert "It does not give a clock time or a time window for any rite" in text
    assert "it does not say what the day is good for or what keeping it achieves" in text
    assert "It tells no story of the day" in text
    assert "It does not say which hours of Friday or Saturday suit any rite" in text
    assert f"{_gc():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi|parana", text, re.IGNORECASE)
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "avoid", "banned"):
        assert word not in text.lower(), word


def test_gc_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        for stray in (r"\b3 September", r"\b5 September", r"\b2 September", r"\b6 September", r"\bSeptember \d{1,2}\b",
                      r"\b119\b", "2026", "2028"):
            assert not re.search(stray, body), stray
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        # September carries only the festival day.
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) == {str(_gc().day)}
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # No nakshatra and no Moon-in claim for the day.
    for body in (text, template, _registry_text()):
        assert not re.search(r"nakshatra|\bmoon in\b", body, re.IGNORECASE)


def test_gc_no_clock_time_anywhere(client):
    for body in (_text(client), _html.unescape(_visible_template_text()), _registry_text()):
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
    # Controls: the patterns catch what they are for.
    assert re.search(r"\d:\d\d", "begins at 14:19") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "about 3 pm", re.IGNORECASE)


def test_gc_the_convention_sentence_is_the_shukla_one(client):
    text = _text(client)
    for phrase in ("This site’s calendar follows the amanta month, which opens at the new moon.",
                   "in which a month ends with the end of the waxing fortnight", _CONVENTION):
        assert phrase in text, phrase
    # The Vat sentence is for a Krishna fortnight and is FALSE here; none of its forms may appear, and no other
    # month is named.
    for vat_form in ("name differs", "differs under", "Vaishakha there", "this waning fortnight",
                     "belongs to Bhadrapada", "prints it as", "Shravana", "Ashadha"):
        assert vat_form not in text, vat_form
        assert vat_form not in _registry_text(), vat_form
    assert "last day" not in text.lower()
    # No second reckoning, no school and no Adhik month is named.
    for word in ("adhik", "adhika", "nija", "smarta", "vaishnava", "sampradaya", "school", "sect"):
        assert not re.search(rf"\b{word}\b", text.lower()), word


def test_gc_chaturdashi_is_banned_again_and_never_on_the_page(client):
    # Anant Chaturdashi is skipped by the ruling, so the Vat-ban relaxation Raksha Bandhan used is not used here.
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        assert "chaturdashi" not in body.lower() and "anant" not in body.lower()
    assert BANNED.search("Chaturdashi") and BANNED.search("Anant Chaturdashi")


def test_gc_the_exact_name_is_used_and_no_other_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(NAME) == _NAME_IN_BODY
    assert template.count(NAME) == _NAME_IN_BODY
    for body in (text, template, _registry_text()):
        # Every `ganesh` is inside the exact name; no other name for the deity or the day is used.
        assert body.lower().count("ganesh") == body.count(NAME)
        assert not re.search(r"vinayak|ganapati|vinayaki|kerala|ganesha|lambodara|vighna|siddhivinayak",
                             body, re.IGNORECASE)
    assert SLUG.startswith("ganesh-chaturthi-")


def test_gc_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry(client):
    # Slice 18's link names Krishna (the festival it points at); strip that one sentence by count, once on the page
    # (as visible text) and once in the template (as source), never loosen the word list.
    jm_name = "Krishna Janmashtami 2027"
    text = _text(client)
    raw_template = _visible_template_text()
    assert text.count(jm_name) == 1 and raw_template.count(_JM_SENTENCE) == 1
    text = text.replace(jm_name, "")
    template = _html.unescape(raw_template.replace(_JM_SENTENCE, ""))
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("ganapati", "vinayak", "vighna", "siddhivinayak", "murti", "pranapratishtha", "shodashopachar",
                     "install", "visarjan", "pandal", "modak", "durva", "atharvashirsha", "maharashtra", "lokmanya",
                     "kerala", "hartalika", "upakarma", "gowri", "samvatsari", "agastya", "varaha", "skanda",
                     "sankashti", "angarki", "vinayaki", "mithya", "syamantaka", "mercury", "ketu", "rikta",
                     "obstacle", "tilak", "aarti", "bhadra", "vishti", "punchha", "karana", "krishna", "saturn",
                     "smarta", "vaishnava", "merit", "boon", "sin", "benefit", "fasting", "parana",
                     "region", "regional", "south", "north", "gujarat", "nepal", "chaturdashi", "anant"):
            assert not re.search(rf"\b{word}s?\b", low), word
        for phrase in ("rishi panchami", "moon-sight", "moon sight", "chandra darshan", "false accusation",
                       "before any work", "any work", "new work", "eleven", "ten days", "twenty-one", "elephant",
                       "trunk", "appearance", "immers", "birth of", "birth and", "full moon", "thread",
                       "first half", "september 3", "september 5"):
            assert phrase not in low, phrase
    # Controls: the same words, when written, are caught.
    for written in ("Ganapati", "Vinayaka", "Vighnaharta", "Siddhivinayak", "the murti", "Pranapratishtha",
                    "Shodashopachar", "Installation", "Visarjan", "immersed", "pandal", "modak", "twenty-one",
                    "Durva", "Atharvashirsha", "Maharashtra", "Lokmanya", "Kerala", "Hartalika", "Upakarma",
                    "Gowri", "Rishi Panchami", "Samvatsari", "Agastya", "Varaha", "Skanda", "Sankashti", "Angarki",
                    "Vinayaki", "moon-sighting", "moon sight", "Chandra Darshan", "Mithya", "false accusation",
                    "Syamantaka", "Mercury", "Ketu", "Rikta", "obstacles", "before any work begins", "any work",
                    "new work", "eleven days", "ten days", "Ganesh", "Ganesha", "Chaturdashi", "Anant", "3 September",
                    "5 September", "September 3", "September 5", "the appearance of", "the birth of", "elephant",
                    "trunk", "Bhadra", "Vishti", "Tilak", "Aarti", "Saturn", "full moon", "first half", "2026", "2028",
                    "14:19"):
        assert BANNED.search(written), written
    # Innocents: the names that ARE on the page do not trip.
    for innocent in ("Bhadrapada", "Tritiya", "Panchami", "Chaturthi", "Friday", "Saturday", "Sunday", "Shukla",
                     "ephemeris", "calendar", "Drik Panchang", "sunrise", "waxing", "fortnight", "rite", "noon",
                     "afternoon", "Devshayani"):
        assert not BANNED.search(innocent), innocent
    assert BANNED_REASONS.search("Mercury is the lord of the Chaturthi") and BANNED_REASONS.search("Ketu")


def test_gc_the_bhadra_ban_matches_the_word_not_the_month():
    # `bhadra` as a substring would trip on "Bhadrapada", this festival's month; `\bbhadra\b` must not, and must
    # still trip on the karana and on Vishti. The pinned control for the one ban-list change this slice makes.
    assert not BANNED.search("Bhadrapada") and not BANNED.search("Bhadrapada, Shukla Chaturthi")
    assert BANNED.search("Bhadra") and BANNED.search("the Bhadra karana") and BANNED.search("Vishti")
    assert BANNED.search("Bhadra falls on Friday")
    # RB's own `\bravan` change is kept: Ravana trips.
    assert BANNED.search("Ravana") and BANNED.search("the ten heads of Ravan")


def test_gc_banned_phrases_are_absent_in_the_template():
    _check_banned("template")


def test_gc_banned_phrases_are_absent_in_the_registry_entry():
    _check_banned("registry")


def test_gc_banned_phrases_are_absent_in_the_rendered_article(client):
    raw = _article_element(_page(client))
    assert raw.count(_RB_SENTENCE) == 1 and raw.count(_DW_INBOUND) == 1 and raw.count(_JM_SENTENCE) == 1
    rendered = _html.unescape(_squash(
        raw.replace(_RB_SENTENCE, "").replace(_DW_INBOUND, "").replace(_JM_SENTENCE, "")))
    # The exact name is stripped by count, so a stray extra mention cannot hide behind the strip.
    assert rendered.count(NAME) == _NAME_IN_BODY
    scan = rendered.replace(NAME, "")
    assert not BANNED.search(scan), BANNED.search(scan).group(0)
    assert not BANNED_REASONS.search(scan), BANNED_REASONS.search(scan).group(0)
    assert not BANNED_CLAIMS.search(scan), BANNED_CLAIMS.search(scan).group(0)
    for survivor in ("Bhadrapada", "Chaturthi", "Tritiya", "Panchami", "Shukla", "Friday", "Saturday", "Sunday"):
        assert survivor in scan, survivor
        assert not BANNED.search(survivor), survivor


def _check_banned(where):
    # Strip only the three pinned sentences (each carries an anchor tag and the name of the page it points at)
    # and the exact festival name; never loosen the regex.
    template = _template_source()
    assert template.count(_RB_SENTENCE) == 1 and template.count(_DW_INBOUND) == 1 and template.count(_JM_SENTENCE) == 1
    template_text = _html.unescape(_visible_template_text().replace(_RB_SENTENCE, "").replace(_DW_INBOUND, "")
                                   .replace(_JM_SENTENCE, ""))
    assert template_text.count(NAME) == _NAME_IN_BODY
    template_scan = template_text.replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    scanned = template_scan if where == "template" else registry_scan
    assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
    assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
    assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text, and the names that ARE on the page do not trip.
    for survivor in ("Bhadrapada", "Chaturthi", "Tritiya", "Panchami", "Shukla"):
        assert not BANNED.search(survivor), survivor
    assert BANNED.search("Ganga Dussehra") and BANNED.search("the Smarta view") and BANNED.search("Hari Shayani")
    assert BANNED.search("a muhurat for the rite") and BANNED.search("madhyahna") and BANNED.search("the parana")
    assert BANNED.search("a fast is kept") and BANNED.search("the murti") and BANNED.search("14:19")
    assert BANNED.search("the Bhadra karana") and BANNED.search("a thread is tied") and BANNED.search("Modak")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED_REASONS.search("Mercury rules the Chaturthi") and BANNED.search("traditionally")


def test_gc_registry_copy_the_auditor_ruled_out_is_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "ganesh-chaturthi")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for banned in ("appearance", "murti", "ten-day", "tilak", "madhyahna", "before any work", "any work begins",
                   "visarjan", "atharvashirsha", "modak", "pranapratishtha"):
        assert banned.lower() not in page, banned
    for field in (row.note_en, row.significance, row.observance):
        for sentence in re.split(r"(?<=[.;—])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_gc_the_page_tells_no_story_and_gives_no_rule_the_corpus_lacks(client):
    text = _text(client)
    assert "It tells no story of the day." in text
    assert _html.unescape(_visible_template_text()).count("It tells no story of the day.") == 1
    for word in ("legend", "myth", "once upon", "according to", "believed", "said to", "custom", "tradition"):
        assert word not in text.lower(), word


def test_gc_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_gc_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Ganesh Chaturthi 2027" in r.text


def test_gc_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles; the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related == ("raksha-bandhan-2027", "devshayani-ekadashi-2027", "vivah-muhurat-2027")
    assert "4 September" in a.seo_title and "4 September" in a.seo_description
    assert a.last_updated == "2026-12"
    assert a.category == "Life Questions" and a.read_time == "3 min"


def test_gc_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert len(faqs) == 4
    assert faqs[0]["q"] == "When is Ganesh Chaturthi in 2027?"
    assert _day(_gc()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"] and "Bhadrapada, Shukla Chaturthi" in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_gc().strftime("%A") + ".")
    start, end = _gc_bounds()
    assert (f"begins in the afternoon on {start:%A} and ends a little after noon on {end:%A} "
            f"(computed here, not taken from Drik Panchang)") in faqs[1]["a"]
    assert f"running at {_gc():%A}'s sunrise, and at neither {_gc() - timedelta(days=1):%A}'s nor " \
           f"{_gc() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    sun = faqs[2]
    assert sun["q"] == f"What is the tithi at {(_gc() + timedelta(days=1)):%A}'s sunrise?"
    assert sun["a"].startswith("Panchami.")
    assert "Krishna" not in sun["a"] and "Mercury" not in sun["a"]
    last = faqs[3]
    assert last["q"] == "What does this page not give?"
    assert last["a"].startswith("It gives no clock time, no time window for any rite")
    assert "no story of it" in last["a"]
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert not re.search(r"\b3 September|\bSeptember 3|\b5 September|\bSeptember 5|\b119\b", both)
        assert "2026" not in both and "2028" not in both
        assert not re.search(r"smarta|vaishnava|murti|modak|visarjan|\bbhadra\b|vishti|wedding|vivah|parana|\bfast\b"
                             r"|krishna|mercury|tilak", both, re.IGNORECASE)
    # Textually distinct from every other article's FAQ answers (earlier festival entries share one tail).
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in faqs} & earlier)
    assert len({f["a"] for f in faqs}) == len(faqs)
    assert not any(f["a"].endswith("is the reference for yours.") and "time window for any rite" in f["a"] for f in faqs)


def test_gc_page_links_the_hub_the_panchang_and_raksha_bandhan_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/raksha-bandhan-2027/", "/learn/diwali-2027/",
                 "/learn/krishna-janmashtami-2027/"):
        assert f'href="{href}"' in html
    # The outbound links are on dateless words, each pinned once in the source.
    assert _template_source().count(_RB_SENTENCE) == 1
    assert not re.search(r"\d", _RB_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_DW_INBOUND) == 1
    assert not re.search(r"\d", _DW_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _DW_INBOUND.lower()
    assert _template_source().count(_JM_SENTENCE) == 1
    assert not re.search(r"\d", _JM_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _JM_SENTENCE.lower()
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/raksha-bandhan-2027/", "/learn/diwali-2027/",
        "/learn/krishna-janmashtami-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha", "griha"):
        assert word not in lowered, word


def test_gc_raksha_bandhan_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "raksha-bandhan-2027.html").read_text(encoding="utf-8")
    assert src.count(_GC_INBOUND) == 1
    assert not re.search(r"\d", _GC_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _GC_INBOUND.lower()
    # The Raksha Bandhan page keeps its other claims: the exact name and its Monday sentence still appear once.
    visible = re.sub(r"\{#.*?#\}", "", src, flags=re.S)
    assert visible.count("Raksha Bandhan") == 2
    assert visible.count("The Purnima also runs through part of Monday after sunrise; this page uses the sunrise rule "
                         "and no other.") == 1
    # Digits on that page are unchanged by the new sentence: it adds none beyond its own 2027, and no September.
    assert set(re.findall(r"\b(\d{1,2}) August\b", visible)) == {"17"}
    assert "September" not in visible


def test_gc_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    # Abstract only: no text element, no image, no moon, no figure, elephant or lamp imagery.
    assert "<text" not in svg and "<image" not in svg
    assert 'id="title-gc27"' in svg and "-gc27" in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("moon", "elephant", "trunk", "figure", "murti", "lamp", "flame", "hand", "text", "image", "modak"):
        assert word not in visible, word
    # Four rays and four dots (Chaturthi is the fourth tithi): counted in their own groups.
    rays = re.search(r"<!-- Four rays -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    dots = re.search(r"<!-- Four dots -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    assert rays and dots
    assert len(re.findall(r"<path ", rays.group(1))) == 4
    assert len(re.findall(r"<circle ", dots.group(1))) == 4
    assert hero in _page(client)


def test_gc_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "ganesh-chaturthi")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the earlier slices' card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _gc() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_gc_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_gc_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
