"""#1749 (slice 13): /learn/diwali-2027/ states one date, a source, a computed Amavasya window in words, which day
the Amavasya belongs to, one disclosed Thursday sentence and nothing else.

The date is NOT retyped here: Diwali is read from `festival_registry` (Drik Panchang, New Delhi) and cross-checked
against `adhik_maas` and `chart._tithi_at`, so the registry row and the ephemeris cannot drift apart. The weekdays
are computed, never typed. The Amavasya start and end are bisected from `chart._tithi_at` (0-based index: 28 Krishna
Chaturdashi, 29 Amavasya, 0 Shukla Pratipada).

NO CLOCK TIME IS PRINTED. The page says "late in the evening on Thursday" and "the early evening on Friday, after
sunset", and this file pins those WORDS as inequalities (20:00 < start < 21:00 on the Thursday; 18:30 < end < 19:30
on the Friday, and after Friday's sunset), and asserts that no `\\d:\\d\\d` and no `N am` / `N pm` is on the page.
Measured instants (bisected from chart._tithi_at, New Delhi, 2026-12-14): start Thursday 2027-10-28 20:48:36 IST, end
Friday 2027-10-29 19:06:35 IST (22.30 h); sunrises Thursday 06:29:45, Friday 06:30:27, Saturday 06:31:09; Friday
sunset 17:39:00; tithi at sunrise 28 / 29 / 0. The Amavasya spans exactly one sunrise (Friday's). The auditor's
wording was "about an hour after sunset" for the end; the gap to sunset is 87 minutes, so the page says "after
sunset" and no quantity.

THE THURSDAY SENTENCE IS A DISCLOSURE, NOT A FORK. The Amavasya also begins on Thursday, late in the evening, after
sunset, so the page says so in one sentence (the auditor's, verbatim) and stays on the sunrise rule.

Not printed, by design: 2026, 2028 and the adhika month, any clock time, `28 October`, `30 October`, Rao's lord of
the Amavasya (L2144), Pradosh, the Lakshmi Puja or any window, sthir lagna, Nishita, midnight, "every reckoning
agrees", the registry row's own copy (note_en, significance, observance, observance_window: UNSOURCED, tracked in
#1764), why Ashwina becomes Kartika, any region, any rite.

The corpus holds no source for the festival, the month names Ashwina and Kartika as this festival's month, the
neighbouring festivals or any rite: Ashwina, Govardhan, Bhai Dooj, Diwali and Deepavali have 0 hits in
knowledge/*.md; Kartika and Dhanteras occur there only in marriage and house-building month lists and in a table row
that records a zero. `data/` was ABSENT on the audit runner and on this one (scripts/corpus_search.py --absent
reports "data not found"), so every absence is against knowledge/*.md only, not against the seven books.

Date source (Drik Panchang, New Delhi, IST): Diwali, Friday 29 October 2027, Amavasya ending 07:05 PM; read
2026-12-14 by the astro-auditor from WebFetch summaries, not raw HTML. Corpus
(src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (section 29.1, L2106-2112), paksha
(L2118-2121), Rao Table 3 (Amavasya the 30th tithi, New Moon, L2144), the sunrise rule (section 29.6, L2374-2389),
amanta against purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "diwali-2027"
NAME = "Diwali"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and every later addition, copied verbatim from
# tests/test_ganesh_chaturthi_2027_claims.py (deliberately not imported, so a later slice cannot narrow them),
# with NO change. `diwali` stays banned: the exact name is stripped by count, never loosened. `chaturdashi` and
# `\bganesh\b` stay banned: the three pinned sentences that carry them are stripped by count (below).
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
# This page's additions (auditor ruling 2026-12-14, FORBIDDEN list): the clock-time windows and their vocabulary
# (pradosh, the Lakshmi Puja, sthir lagna, Nishita, midnight), "every reckoning agrees", the registry copy's story
# (Rama, Ayodhya, Narakasura, the darkest night, kheel, batasha, diya, lamp, account books), a judgement of the
# Amavasya (inauspicious, a good start, dark), ancestral rites, Kubera, Yama deepam, firecrackers, Dev Deepawali,
# regions, and the why of Ashwina becoming Kartika.
DW_EXTRA = (
    r"|pradosh|lakshmi puja|sthir|sthira|nishita|nishith|midnight|every reckoning|all reckonings|agree"
    r"|\brama\b|\bram\b|ayodhya|narakasura|darkest|\bdark\b|kheel|batasha|\bdiyas?\b|lamps?\b|account book"
    r"|inauspicious|good start|new start|good beginning|beginning of|ominous|unlucky"
    r"|ancestor|ancestral|pitri|pitru|shraddh|shradh|tarpan|kuber|yama deepam|deepam|firecracker|cracker"
    r"|dev deepawali|deepawali|deepavali|dipawali|festival of lights|lights\b"
    r"|region|\bnorth\b|\bsouth\b|\bwest\b|\beast\b|gujarat|marwari|bengal|tamil|becomes|turns into|moves into"
    r"|28 october|october 28|30 october|october 30"
    r"|dhanteras|dhanvantari|\bnarak|bhai dooj|bhaiya dooj|bhai duj|annakut|chhoti|choti"
)
BANNED = re.compile(
    _BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA + DE_EXTRA + RB_EXTRA + GC_EXTRA
    + DW_EXTRA,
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
# The one outbound sentence to the Ganesh Chaturthi page, dateless and digit-free except that page's own year. It
# is stripped from the ban scans by count (it carries an anchor tag and the name of the earlier page, which
# GC_EXTRA bans).
_GC_SENTENCE = ('For the Chaturthi of the month before, read '
                '<a href="/learn/ganesh-chaturthi-2027/">Ganesh Chaturthi 2027</a>.')
# The one outbound sentence to the Navratri 2027 page (#1749 slice 20), dateless and digit-free except that page's own
# year, with no reason given ("because"). It is stripped from the ban scans by count, as the Ganesh sentence is: it
# carries an anchor tag and the name of the later page, and one `Ashwina`.
_NV_SENTENCE = ('For the first tithi of Ashwina&rsquo;s bright fortnight, read '
                '<a href="/learn/navratri-2027/">Navratri 2027</a>.')
# The inbound sentence on the Ganesh Chaturthi page.
_DW_INBOUND = ('For the new moon of the following month, read '
               '<a href="/learn/diwali-2027/">Diwali 2027</a>.')
# The auditor's disclosure sentence, verbatim.
_THURSDAY = ("The Amavasya also begins on Thursday, late in the evening, after sunset; this page uses the sunrise "
             "rule and no other.")
# The pinned carve-outs from the ban lists, in unescaped (rendered) form: `chaturdashi` is banned (GC_EXTRA) and
# is used here only as the tithi at Thursday's sunrise and in the one neighbours sentence; `krishna` is banned
# (RB_EXTRA, the deity) and is used here only in "Krishna paksha", the waning fortnight (Rao, L2118-2121).
_KRISHNA_PAKSHA = "Krishna paksha"
_TITHI_CLAUSE = "the tithi at Thursday’s sunrise is Chaturdashi"
_NEIGHBOURS = ("Dhanteras and Narak Chaturdashi come before this day, and Govardhan Puja and Bhai Dooj come after "
               "it; this page gives no date for any of them.")
_CONVENTION = ("This site’s calendar follows the amanta month, which opens at the new moon, so the day is Ashwina "
               "Amavasya. Some books count the month the other way, purnimanta, in which a month ends with the end "
               "of the waxing fortnight; that count calls the same day Kartika Amavasya. This page follows the "
               "amanta count.")
# Pinned count of the exact festival name in the body: the callout and the first paragraph under the first
# heading. The registry title and FAQ render outside the <article>, into the JSON-LD.
_NAME_IN_BODY = 2


def _dw_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "diwali").dates[2027]


def _dw() -> date:
    return date.fromisoformat(_dw_iso())


def _day(d: date) -> str:
    """'Friday, 29 October 2027' from a date, with no zero-padded day."""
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
    commentless = re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)
    # #1636: the neighbours sentence carries four on-words links to the neighbours' own pages. Only those four anchors are
    # unwrapped (words kept, nothing else touched), so the sentence is compared as the words it always was; the Ganesh and
    # Navratri anchors stay, as the carve-outs above expect.
    return re.sub(r'<a href="/learn/(?:dhanteras|narak-chaturdashi|govardhan-puja|bhai-dooj)-2027/">([^<]+)</a>',
                  r"\1", commentless)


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
    """(start, end) of the Amavasya that holds `day`, in IST, by bisection on chart._tithi_at (index 28 -> 29 at
    the start, 29 -> 0 at the end). The start is inside the day BEFORE (Thursday 00:00 is still Chaturdashi,
    predicate `== 28`) and the end is inside the festival day (Friday 00:00 is already Amavasya, predicate
    `== 29`). Every bracket is asserted before bisecting."""
    prev, nxt = _midnight(day - timedelta(days=1)), _midnight(day + timedelta(days=1))
    mid = _midnight(day)
    assert _tithi_idx(prev) == 28 and _tithi_idx(mid) == 29 and _tithi_idx(nxt) == 0
    return _edge(prev, mid, 28), _edge(mid, nxt, 29)


def _dw_bounds() -> tuple[datetime, datetime]:
    return _bounds(_dw())


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _scan_text(rendered: str) -> str:
    """A rendered or template text with the pinned carve-outs removed, each by an exact, counted match."""
    assert rendered.count(_TITHI_CLAUSE) == 1 and rendered.count(_NEIGHBOURS) == 1
    assert rendered.count(_KRISHNA_PAKSHA) == 1
    return rendered.replace(_TITHI_CLAUSE, "").replace(_NEIGHBOURS, "").replace(_KRISHNA_PAKSHA, "")


def test_dw_registry_row_is_29_october_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "diwali")
    assert _dw_iso() == "2027-10-29"
    assert row.rule == "Kartika Amavasya (purnimanta) = Ashwina Amavasya (amanta)"
    # No Adhik month in 2027, so Ashwina and Kartika are nija months under both naming rules. DATA only: 2026 is
    # not printed.
    assert adhik_maas.intercalary_months(2027) == ()
    # The amanta month that holds the day is Ashwina and it ends on the Amavasya day; Kartika opens the day after.
    months = {m.name: m for m in adhik_maas.lunar_months(2027)}
    assert months["Ashwina"].kind == "nija" and months["Ashwina"].end == _dw()
    assert months["Kartika"].kind == "nija" and months["Kartika"].start == _dw() + timedelta(days=1)
    start, end = _dw_bounds()
    assert start.date() == _dw() - timedelta(days=1) and start.strftime("%A") == "Thursday"
    assert end.date() == _dw() and end.strftime("%A") == "Friday"


def test_dw_no_reckoning_moves_the_date_so_the_thursday_sentence_is_a_disclosure_not_a_fork():
    # DATA only: the page never names a second reckoning. Thursday's noon and midnight are still Chaturdashi (idx
    # 28), Friday's are Amavasya (idx 29), so nothing but the Thursday-evening start puts the Amavasya on Thursday.
    thu = _dw() - timedelta(days=1)
    assert _tithi_idx(_noon(thu)) == 28 and _tithi_idx(_noon(_dw())) == 29
    start, _end = _dw_bounds()
    # The Amavasya began after Thursday's sunrise, after Thursday's noon and after Thursday's SUNSET: "late in the
    # evening, after sunset" is the data.
    assert start > _sun(thu)[0] and start > _noon(thu) and start > _sun(thu)[1]


def test_dw_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _dw().strftime("%A") == "Friday"
    assert (_dw() - timedelta(days=1)).strftime("%A") == "Thursday"
    assert (_dw() + timedelta(days=1)).strftime("%A") == "Saturday"


def test_dw_the_amavasya_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at sunrise):
    # Thursday 28 (Chaturdashi), Friday 29 (Amavasya), Saturday 0 (Pratipada).
    thu, fri, sat = _dw() - timedelta(days=1), _dw(), _dw() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (thu, fri, sat)] == [28, 29, 0]
    assert _tithi_idx(_sun(thu)[0]) != 29 and _tithi_idx(_sun(sat)[0]) != 29
    # Noon and midnight readings (DATA only): the Amavasya holds Friday's noon and Friday's 00:00, and is over by
    # Saturday's 00:00.
    assert [_tithi_idx(_noon(d)) for d in (thu, fri, sat)] == [28, 29, 0]
    assert [_tithi_idx(_midnight(d)) for d in (thu, fri, sat)] == [28, 29, 0]
    # The inequalities the sunrise rule needs: it began after Thursday's sunrise, is running at Friday's, and ended
    # before Saturday's. Exactly one sunrise falls inside it.
    start, end = _dw_bounds()
    assert start > _sun(thu)[0]
    assert start < _sun(fri)[0] < end
    assert end < _sun(sat)[0]
    inside = [d for d in (thu, fri, sat) if start <= _sun(d)[0] <= end]
    assert inside == [fri]
    # "after sunset" on the Friday: the Amavasya is still running at Friday's sunset.
    assert end > _sun(fri)[1]


def test_dw_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _dw_bounds()
    text = _text(client)
    day0 = _midnight(_dw() - timedelta(days=1))
    day1 = _midnight(_dw())
    assert start.date() == _dw() - timedelta(days=1) and end.date() == _dw()
    # "late in the evening on Thursday": 20:00 < start < 21:00. "the early evening on Friday, after sunset":
    # 18:30 < end < 19:30 and after Friday's sunset. The WORDS are pinned by the inequalities; no number is
    # printed.
    assert day0 + timedelta(hours=20) < start < day0 + timedelta(hours=21)
    assert day1 + timedelta(hours=18, minutes=30) < end < day1 + timedelta(hours=19, minutes=30)
    assert end > _sun(_dw())[1]
    assert (f"reads the Amavasya as beginning in the late evening on {start:%A} and ending in the early evening "
            f"on {end:%A}, after sunset.") in text
    assert start.strftime("%A") == "Thursday" and end.strftime("%A") == "Friday"
    assert "computed here, not taken from Drik Panchang" in text
    assert "another almanac may differ by a few minutes" in text
    # No clock time of any kind, and no hour with am or pm.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for digit_date in ("28 October", "October 28", "30 October", "October 30", "28th", "30 Oct"):
        assert digit_date not in text, digit_date
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip and in the window words, so only a sunset
    # STATEMENT of a time is banned, and "about an hour" is the auditor's wording that the gap does not support.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint",
                 "purvahna", "aparahna", "pradosh", "tonight", "parana", "pāraṇa", "vishti", "midnight",
                 "about an hour", "nishita", "sthir"):
        assert word not in text.lower(), word


def test_dw_the_window_words_move_when_the_numbers_move():
    # Control: the inequalities above are the verdict, so moving an instant across a bound moves the verdict.
    start, end = _dw_bounds()
    day0 = _midnight(_dw() - timedelta(days=1))
    day1 = _midnight(_dw())
    assert day0 + timedelta(hours=20) < start < day0 + timedelta(hours=21)
    early_start = start - timedelta(hours=4)
    assert not (day0 + timedelta(hours=20) < early_start < day0 + timedelta(hours=21))
    assert day1 + timedelta(hours=18, minutes=30) < end < day1 + timedelta(hours=19, minutes=30)
    noon_end = end - timedelta(hours=7)
    assert not (day1 + timedelta(hours=18, minutes=30) < noon_end < day1 + timedelta(hours=19, minutes=30))
    assert not noon_end > _sun(_dw())[1]


def test_dw_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_dw())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own, on a
    # line with the WHOLE name "Diwali": the date gate attributes a date only to a registry phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    thu, fri, sat = _dw() - timedelta(days=1), _dw(), _dw() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {thu:%A}’s sunrise is Chaturdashi, at {fri:%A}’s sunrise it is Amavasya, and at "
            f"{sat:%A}’s sunrise it is Pratipada") in text
    for phrase in ("the Amavasya of Ashwina by this site’s amanta count", "amanta", "purnimanta",
                   "running at sunrise", "changes by exactly 12 degrees", "a tithi can span two civil days",
                   "The sunrise rule explained below gives the same Friday",
                   "Amavasya is the 30th tithi of the lunar month, the new moon, and the last tithi of the "
                   "waning, Krishna paksha, fortnight",
                   f"{fri:%A} is the only day on which it is running at sunrise",
                   "So the Amavasya began after Thursday’s sunrise, was running at Friday’s, and had ended "
                   "before Saturday’s"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_dw_the_thursday_sentence_is_the_one_disclosure_and_gives_no_reason(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(_THURSDAY) == 1 and template.count(_THURSDAY) == 1
    # The ruling gives this sentence verbatim and no reason for the Thursday start and no second reckoning.
    assert "because" not in _THURSDAY.lower() and "madhyahna" not in _THURSDAY.lower()
    assert not re.search(r"\d", _THURSDAY)
    assert "this page uses the sunrise rule and no other" in text
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("madhyahna", "midday", "aparahna", "vishti", "skip", "almanacs", "midnight"):
            assert word not in low, word
        # "because" is on the page once, in the shared "no sourced window" clause (the ruling's words); no
        # sentence that names Thursday may carry it.
        for sentence in re.split(r"(?<=[.;])\s+", low):
            assert not ("thursday" in sentence and "because" in sentence), sentence
        assert low.count("because") <= 1
    # Controls: a reason or an explanation next to Thursday is what the scan above would catch.
    for written in ("Thursday is skipped because of the evening", "the almanacs skip Thursday",
                    "the midnight reading gives Thursday"):
        assert any(w in written.lower() for w in ("because", "skip", "midnight", "almanacs")), written


def test_dw_the_page_gives_no_window_no_prohibition_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no clock time and no time window for any rite" in text
    assert "It does not give a clock time or a time window for any rite" in text
    assert "it does not say what the day is good for or what keeping it achieves" in text
    assert "It tells no story of the day" in text
    assert "It does not say which hours of Thursday or Friday suit any rite" in text
    assert f"{_dw():%A} is the only day on which it is running at sunrise" in text
    # Every `window` on the page is inside one of the three pinned negations, never a window the page offers.
    assert len(re.findall(r"\bwindow", text, re.IGNORECASE)) == 3
    assert text.count("time window for any rite") == 2
    assert text.count("no sourced window to give") == 1
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi|parana", text, re.IGNORECASE)
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "avoid", "banned"):
        assert word not in text.lower(), word


def test_dw_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        for stray in (r"\b28 October", r"\b30 October", r"\b27 October", r"\b31 October", r"\bOctober \d{1,2}\b",
                      r"\bNovember \d", r"\b\d{1,2} November", r"\b119\b", "2026", "2028"):
            assert not re.search(stray, body), stray
        # October carries only the festival day.
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) == {str(_dw().day)}
    # The one ordinal on the page is the sourced "30th tithi" (Rao Table 3); the registry entry prints none.
    assert re.findall(r"\b\d{1,2}(?:st|nd|rd|th)\b", text) == ["30th"]
    assert re.findall(r"\b\d{1,2}(?:st|nd|rd|th)\b", template) == ["30th"]
    assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", _registry_text())
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # No nakshatra and no Moon-in claim for the day.
    for body in (text, template, _registry_text()):
        assert not re.search(r"nakshatra|\bmoon in\b", body, re.IGNORECASE)


def test_dw_no_clock_time_anywhere(client):
    for body in (_text(client), _html.unescape(_visible_template_text()), _registry_text()):
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
    # Controls: the patterns catch what they are for.
    assert re.search(r"\d:\d\d", "begins at 20:48") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "about 7 pm", re.IGNORECASE)
    assert BANNED.search("ends at 19:06") and BANNED.search("the Amavasya ends at midnight")


def test_dw_the_convention_sentence_is_the_amanta_one_and_gives_no_why(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template):
        assert body.count(_CONVENTION) == 1
    for phrase in ("which opens at the new moon", "in which a month ends with the end of the waxing fortnight"):
        assert phrase in text, phrase
    # The Shukla "same under both counts" line is FALSE for a Krishna-fortnight day and must not appear in any
    # form; the page names the two months and nothing else, and gives no reason for the second name.
    for shukla_form in ("same month name under both", "same day under either", "carries the same month name",
                        "is the same day"):
        assert shukla_form not in text, shukla_form
        assert shukla_form not in _registry_text(), shukla_form
    # The two `Ashwina` of the convention paragraph and the "In short" callout, plus the one in the Navratri sentence.
    assert text.count("Ashwina") == 2 + 1 and text.count("Kartika") == 1
    assert _registry_text().count("Kartika") == 1
    # The registry entry carries the same two names and no other month.
    for other in ("Bhadrapada", "Margashirsha", "Shravana", "Ashadha", "Vaishakha", "Chaitra", "Phalguna"):
        assert other not in text and other not in _registry_text(), other
    # No second reckoning, no school and no Adhik month is named.
    for word in ("adhik", "adhika", "nija", "smarta", "vaishnava", "sampradaya", "school", "sect"):
        assert not re.search(rf"\b{word}\b", text.lower()), word


def test_dw_chaturdashi_is_the_tithi_name_and_one_festival_name_and_nothing_else(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    # Two uses on the page: the tithi at Thursday's sunrise and "Narak Chaturdashi" in the neighbours sentence.
    for body in (text, template):
        assert body.lower().count("chaturdashi") == 2
        assert body.count(_TITHI_CLAUSE) == 1 and body.count("Narak Chaturdashi") == 1
        assert "anant" not in body.lower()
    assert "chaturdashi" not in _registry_text().lower() and "anant" not in _registry_text().lower()
    # The word stays banned: the carve-out is the two counted sentences, nothing looser.
    assert BANNED.search("Chaturdashi") and BANNED.search("Anant Chaturdashi") and BANNED.search("Narak Chaturdashi")


def test_dw_the_neighbouring_festivals_are_named_once_and_dateless(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template):
        assert body.count(_NEIGHBOURS) == 1
        for name in ("Dhanteras", "Narak Chaturdashi", "Govardhan Puja", "Bhai Dooj"):
            assert body.count(name) == 1, name
        assert not re.search(r"\d", _NEIGHBOURS)
        assert "because" not in _NEIGHBOURS.lower()
    for name in ("dhanteras", "narak", "govardhan", "bhai dooj", "bhai duj", "choti diwali"):
        assert name not in _registry_text().lower(), name
    # Controls: each name trips the ban outside the one counted sentence.
    for written in ("Dhanteras", "Narak Chaturdashi", "Govardhan Puja", "Bhai Dooj"):
        assert BANNED.search(written), written


def test_dw_the_exact_name_is_used_and_no_other_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(NAME) == _NAME_IN_BODY
    assert template.count(NAME) == _NAME_IN_BODY
    for body in (text, template, _registry_text()):
        # Every `diwali` is inside the exact name; no other name for the festival is used.
        assert body.lower().count("diwali") == body.count(NAME)
        assert not re.search(r"deepavali|deepawali|dipawali|dewali|choti diwali|festival of lights|lakshmi puja",
                             body, re.IGNORECASE)
    assert SLUG.startswith("diwali-")


def test_dw_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body, krishna in ((text, 1), (template, 1), (_registry_text(), 0)):
        low = body.lower()
        # Every `krishna` is inside the one sourced phrase "Krishna paksha"; the registry entry carries none.
        assert low.count("krishna") == body.count(_KRISHNA_PAKSHA) == krishna
        for word in ("pradosh", "lakshmi", "sthir", "nishita", "midnight", "rama", "ayodhya", "narakasura", "darkest",
                     "dark", "kheel", "batasha", "diya", "lamp", "kuber", "kubera", "deepam", "firecracker",
                     "cracker", "ancestor", "ancestral", "pitri", "shraddha", "tarpan", "region", "regional",
                     "north", "south", "east", "west", "gujarat", "bengal", "inauspicious", "ominous",
                     "saturn", "smarta", "vaishnava", "merit", "boon", "sin", "benefit",
                     "fasting", "parana", "ketu", "rikta", "mercury", "rahu", "lord", "karana", "vishti",
                     "bhadra", "agree", "reckonings", "becomes"):
            assert not re.search(rf"\b{word}s?\b", low), word
        for phrase in ("lakshmi puja", "account book", "festival of lights", "dev deepawali", "yama deepam",
                       "good start", "new start", "fresh start", "good beginning", "every reckoning",
                       "all reckonings", "ten days", "five days", "full moon", "first half", "thread"):
            assert phrase not in low, phrase
    # Controls: the same words, when written, are caught.
    for written in ("Pradosh", "the Lakshmi Puja", "a sthir lagna", "Nishita", "at midnight", "every reckoning agrees",
                    "Rama", "Ayodhya", "Narakasura", "the darkest night", "kheel", "batasha", "a diya", "a lamp",
                    "account books", "Kuber", "Yama deepam", "firecrackers", "Dev Deepawali", "festival of lights",
                    "ancestral rites", "Pitri", "regional", "in the north", "Gujarat", "inauspicious", "a good start",
                    "28 October", "30 October", "2026", "2028", "20:48", "Rahu", "Mercury", "the Diwali muhurat",
                    "the Bhadra karana", "Vishti"):
        assert BANNED.search(written) or BANNED_REASONS.search(written), written
    # Innocents: the names that ARE on the page do not trip.
    for innocent in ("Amavasya", "Ashwina", "Kartika", "Pratipada", "Thursday", "Friday", "Saturday",
                     "amanta", "purnimanta", "ephemeris", "calendar", "Drik Panchang", "sunrise", "sunset", "waxing",
                     "waning", "fortnight", "rite", "evening", "new moon"):
        assert not BANNED.search(innocent), innocent
    assert BANNED_REASONS.search("Rahu is the lord of Amavasya") and BANNED_REASONS.search("Ketu")


def test_dw_the_bhadra_ban_still_matches_the_word_and_not_the_month():
    # Carried whole from slice 12: `\bbhadra\b` trips on the karana and Vishti and passes Bhadrapada. Not printed
    # here, so the ban must simply still trip.
    assert not BANNED.search("Bhadrapada") and BANNED.search("the Bhadra karana") and BANNED.search("Vishti")
    assert BANNED.search("Ravana") and BANNED.search("Ganesh") and BANNED.search("Diwali")


def test_dw_banned_phrases_are_absent_in_the_template():
    _check_banned("template")


def test_dw_banned_phrases_are_absent_in_the_registry_entry():
    _check_banned("registry")


def test_dw_banned_phrases_are_absent_in_the_rendered_article(client):
    raw = _article_element(_page(client))
    assert raw.count(_GC_SENTENCE) == 1 and raw.count(_NV_SENTENCE) == 1
    rendered = _scan_text(_html.unescape(_squash(raw.replace(_GC_SENTENCE, "").replace(_NV_SENTENCE, ""))))
    # The exact name is stripped by count, so a stray extra mention cannot hide behind the strip.
    assert rendered.count(NAME) == _NAME_IN_BODY
    scan = rendered.replace(NAME, "")
    assert not BANNED.search(scan), BANNED.search(scan).group(0)
    assert not BANNED_REASONS.search(scan), BANNED_REASONS.search(scan).group(0)
    assert not BANNED_CLAIMS.search(scan), BANNED_CLAIMS.search(scan).group(0)
    for survivor in ("Amavasya", "Ashwina", "Kartika", "Pratipada", "Thursday", "Friday", "Saturday"):
        assert survivor in scan, survivor
        assert not BANNED.search(survivor), survivor


def _check_banned(where):
    # Strip only the four pinned carve-outs (the Ganesh sentence carries an anchor tag and a banned name; the
    # Chaturdashi clause and the neighbours sentence carry banned festival and tithi names; "Krishna paksha" carries
    # the banned `krishna`) and the exact festival name; never loosen the regex.
    template = _template_source()
    assert template.count(_GC_SENTENCE) == 1 and template.count(_NV_SENTENCE) == 1
    template_text = _scan_text(_html.unescape(
        _visible_template_text().replace(_GC_SENTENCE, "").replace(_NV_SENTENCE, "")))
    assert template_text.count(NAME) == _NAME_IN_BODY
    template_scan = template_text.replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    scanned = template_scan if where == "template" else registry_scan
    assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
    assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
    assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text, and the names that ARE on the page do not trip.
    for survivor in ("Amavasya", "Ashwina", "Kartika", "Pratipada"):
        assert not BANNED.search(survivor), survivor
    assert BANNED.search("Ganga Dussehra") and BANNED.search("the Smarta view") and BANNED.search("Hari Shayani")
    assert BANNED.search("a muhurat for the rite") and BANNED.search("madhyahna") and BANNED.search("the parana")
    assert BANNED.search("a fast is kept") and BANNED.search("the murti") and BANNED.search("20:48")
    assert BANNED.search("a pradosh window") and BANNED.search("the Lakshmi Puja") and BANNED.search("Narak")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED_REASONS.search("Rahu rules the Amavasya") and BANNED.search("traditionally")
    # `krishna` is banned everywhere, "Krishna paksha" included: the carve-out is the one counted phrase.
    assert BANNED.search("Krishna Chaturdashi") and BANNED.search("Krishna paksha") and BANNED.search("Krishna")


def test_dw_registry_copy_the_auditor_ruled_out_is_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "diwali")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for banned in ("darkest", "narakasura", "ayodhya", "lakshmi", "kheel", "batasha", "diyas", "lamp", "account books",
                   "pradosh", "sthir", "tulsi", "kamal gatta", "firecrackers", "festival of lights", "classical"):
        assert banned.lower() not in page, banned
    for field in (row.note_en, row.significance, row.observance):
        for sentence in re.split(r"(?<=[.;—])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_dw_the_page_tells_no_story_and_gives_no_rule_the_corpus_lacks(client):
    text = _text(client)
    assert "It tells no story of the day." in text
    assert _html.unescape(_visible_template_text()).count("It tells no story of the day.") == 1
    for word in ("legend", "myth", "once upon", "according to", "believed", "said to", "custom", "tradition"):
        assert word not in text.lower(), word


def test_dw_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_dw_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Diwali 2027" in r.text


def test_dw_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles; the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    # The last three are inbound edges to pages Google has not indexed (#1636), appended as related cards only.
    assert a.related == ("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027",
                         "sharad-purnima-2027", "karva-chauth-2027", "chhath-puja-2027")
    assert "29 October" in a.seo_title and "29 October" in a.seo_description
    assert a.last_updated == "2026-12"
    assert a.category == "Life Questions" and a.read_time == "3 min"


def test_dw_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert len(faqs) == 4
    assert faqs[0]["q"] == "When is Diwali in 2027?"
    assert _day(_dw()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "names the day Ashwina Amavasya" in faqs[0]["a"] and "calls the same day Kartika Amavasya" in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_dw().strftime("%A") + ".")
    assert ("begins in the late evening on Thursday and ends in the early evening on Friday, after sunset "
            "(computed here, not taken from Drik Panchang)") in faqs[1]["a"]
    start, end = _dw_bounds()
    assert (start.strftime("%A"), end.strftime("%A")) == ("Thursday", "Friday")
    assert f"running at {_dw():%A}'s sunrise, and at neither {_dw() - timedelta(days=1):%A}'s nor " \
           f"{_dw() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    sat = faqs[2]
    assert sat["q"] == f"What is the tithi at {(_dw() + timedelta(days=1)):%A}'s sunrise?"
    assert sat["a"].startswith("Pratipada.")
    assert "Krishna" not in sat["a"] and "Rahu" not in sat["a"]
    last = faqs[3]
    assert last["q"] == "What does this page not give?"
    assert last["a"].startswith("It gives no clock time, no time window for any rite")
    assert "no story of it" in last["a"]
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert not re.search(r"\b28 October|\bOctober 28|\b30 October|\bOctober 30|\b119\b", both)
        assert "2026" not in both and "2028" not in both
        assert not re.search(r"smarta|vaishnava|murti|pradosh|lakshmi|muhurat|vivah|wedding|parana|\bfast\b"
                             r"|krishna|rahu|midnight|about an hour", both, re.IGNORECASE)
    # Textually distinct from every other article's FAQ answers (earlier festival entries share one tail).
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in faqs} & earlier)
    assert len({f["a"] for f in faqs}) == len(faqs)
    assert not any(f["a"].endswith("is the reference for yours.") and "time window for any rite" in f["a"] for f in faqs)


def test_dw_page_links_the_hub_the_panchang_and_ganesh_chaturthi_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/ganesh-chaturthi-2027/", "/learn/navratri-2027/"):
        assert f'href="{href}"' in html
    # The outbound links are on dateless words, each pinned once in the source.
    assert _template_source().count(_GC_SENTENCE) == 1
    assert not re.search(r"\d", _GC_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _GC_SENTENCE.lower()
    assert _template_source().count(_NV_SENTENCE) == 1
    assert not re.search(r"\d", _NV_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _NV_SENTENCE.lower()
    # It is the last sentence of the closing callout paragraph, after the Ganesh one, and says nothing of a date.
    assert _template_source().count(_GC_SENTENCE + " " + _NV_SENTENCE + "</p>") == 1
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page, and no link to a
    # neighbouring festival or to the older Diwali muhurat page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/ganesh-chaturthi-2027/", "/learn/navratri-2027/",
        # #1636: the four neighbours the sentence already names, linked on those words and nothing else.
        "/learn/dhanteras-2027/", "/learn/narak-chaturdashi-2027/", "/learn/govardhan-puja-2027/",
        "/learn/bhai-dooj-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha", "griha", "diwali-muhurat"):
        assert word not in lowered, word


def test_dw_ganesh_chaturthi_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "ganesh-chaturthi-2027.html").read_text(encoding="utf-8")
    assert src.count(_DW_INBOUND) == 1
    assert not re.search(r"\d", _DW_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _DW_INBOUND.lower()
    # The Ganesh Chaturthi page keeps its other claims: the exact name appears twice and its Friday sentence once.
    visible = re.sub(r"\{#.*?#\}", "", src, flags=re.S)
    assert visible.count("Ganesh Chaturthi") == 2
    assert visible.count("The Chaturthi also begins on Friday afternoon, after sunrise; this page uses the sunrise "
                         "rule and no other.") == 1
    # Digits on that page are unchanged by the new sentence: it adds none beyond its own 2027, and no October.
    assert set(re.findall(r"\b(\d{1,2}) September\b", visible)) == {"4"}
    assert "October" not in visible


def test_dw_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    # Abstract only: no text element, no image, no moon, no figure, no lamp or flame imagery.
    assert "<text" not in svg and "<image" not in svg
    assert 'id="title-dw27"' in svg and "-dw27" in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("moon", "lamp", "flame", "diya", "figure", "hand", "text", "image", "rangoli", "firework"):
        assert word not in visible, word
    # Thirty dots (the Amavasya is the thirtieth tithi): twenty-nine plain and the thirtieth larger.
    plain = re.search(r"<!-- Twenty-nine dots -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    last = re.search(r"<!-- The thirtieth dot -->\s*(<circle [^>]*/>)", svg, flags=re.S)
    assert plain and last
    assert len(re.findall(r"<circle ", plain.group(1))) == 29
    assert 'r="4.5"' in last.group(1)
    assert hero in _page(client)


def test_dw_the_festivals_card_still_links_the_older_diwali_page_not_this_one(client, monkeypatch):
    # `festival_registry.learn_article_for` matches by slug PREFIX and returns the first article in registry order,
    # so `diwali` resolves to diwali-muhurat-2026 and this page is never the /festivals card's link. That helper is
    # shared by every festival and is not changed here (see docs/decisions/2026-12-14-1749-diwali-2027.md); this
    # pin turns a silent change of the shadow into a red test, and the page is reached through the three edges below.
    from astro_ai.festival_registry import FESTIVALS, learn_article_for

    row = next(f for f in FESTIVALS if f.slug == "diwali")
    assert learn_article_for(row).slug == "diwali-muhurat-2026"
    # #2123 changed this: with the date the card prints, the lookup is year-aware, so the 2027 card (29 October 2027) links THIS
    # page and the 2026 card still links diwali-muhurat-2026. The no-date answer above is the unchanged first match.
    assert learn_article_for(row, date(2027, 10, 29)).slug == SLUG
    assert learn_article_for(row, date(2026, 11, 8)).slug == "diwali-muhurat-2026"
    assert SLUG.startswith(row.slug + "-")
    from astro_ai.learn_registry import all_articles

    slugs = [a.slug for a in all_articles()]
    assert slugs.index("diwali-muhurat-2026") < slugs.index(SLUG)


def test_dw_the_page_is_reached_by_the_inbound_edge_the_sitemap_and_the_learn_index(client):
    ganesh = client.get("/learn/ganesh-chaturthi-2027/")
    assert ganesh.status_code == 200
    assert f'href="/learn/{SLUG}/"' in ganesh.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_dw_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
