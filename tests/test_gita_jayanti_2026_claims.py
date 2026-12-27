"""#1749 (slice 14): /learn/gita-jayanti-2026/ states one date, a source, a computed Ekadashi window in words, which
day the Ekadashi belongs to, one disclosed Saturday sentence and nothing else.

The date is NOT retyped here: Gita Jayanti is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `tests/festival_dates_expected.json`, `lunar_dates.shukla_tithi_date`, `adhik_maas` and
`chart._tithi_at`, so the registry row and the ephemeris cannot drift apart. The weekdays are computed, never typed.
The Ekadashi start and end are bisected from `chart._tithi_at` (0-based Shukla index: 9 Dashami, 10 Ekadashi, 11
Dwadashi).

NO CLOCK TIME IS PRINTED, and no quantity. The page says "late in the evening on Saturday" and "in the evening on
Sunday, after sunset", and this file pins those WORDS as inequalities (21:00 < start < 23:00 on the Saturday; 19:30
< end < 21:00 on the Sunday, and after Sunday's sunset), and asserts that no `\\d:\\d\\d`, no `N am` / `N pm` and no
"an hour" is on the page. Measured instants (bisected from chart._tithi_at, New Delhi, 2026-12-14): start Saturday
2026-12-19 22:09:52 IST, end Sunday 2026-12-20 20:15:05 IST; sunrises Friday 07:07:37, Saturday 07:08:10, Sunday
07:08:43, Monday 07:09:14; Sunday sunset 17:28:31 (the end is 2h46m after it); tithi at sunrise 8 / 9 / 10 / 11. The
Ekadashi spans exactly one sunrise (Sunday's).

THE SATURDAY SENTENCE IS A DISCLOSURE, NOT A FORK (astro-auditor ruling 2026-12-14, CLEAR-WITH-DISCLOSURE). The
Ekadashi also begins on Saturday, late in the evening, after sunset, so the page says so in one sentence (the
auditor's, verbatim) and stays on the sunrise rule. No sentence naming Saturday carries a reason word.

Not printed, by design: any clock time or quantity, any December digit date but 20 (the Saturday and the Monday,
the Dattatreya Jayanti and Vivah Panchami dates), 2025, 2027 and 2028, Rao's lord of the Ekadashi (Table 3), the
Gita, Kurukshetra, Arjuna, Krishna, the meaning of Mokshada, any fast rule (grains, beans, nirjala, parana, viddha,
Arunodaya, Smarta, Vaishnava), recital, ISKCON, auspiciousness, Brahma muhurta, pradosh, midnight, "every reckoning
agrees", the month name Agrahayana, and the registry row's own copy (note_en, significance, observance, note_hi:
UNSOURCED, tracked in #1764).

The corpus holds no source for the festival, the names Gita Jayanti and Mokshada Ekadashi, Margashirsha as this
festival's month or any vrata rule (`data/` was ABSENT on the audit runner and on this one, so every absence is
against knowledge/*.md only, not against the seven books).

Date source: the festival_registry comment of the 2026-11-21 Drik Panchang (New Delhi) year-page and monthly-page
reading, an independent Swiss Ephemeris computation, `lunar_dates.shukla_tithi_date` and
`tests/festival_dates_expected.json`. Drik was NOT re-read on 2026-12-14 (the fetch returned 404). Corpus
(src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (section 29.1, L2106-2112), paksha
(L2118-2121), Rao Table 3 (Ekadashi the 11th tithi of Shukla, L2139; Dashami and Dwadashi L2138-2140), the sunrise
rule (section 29.6, L2374-2389), amanta against purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "gita-jayanti-2026"
NAME = "Gita Jayanti"
NAME2 = "Mokshada Ekadashi"
SOURCE = "Drik Panchang, New Delhi"
# The ban lists below are copied, not imported.
# The Ugadi ruling's regexes and every later addition, copied verbatim from tests/test_diwali_2027_claims.py
# (deliberately not imported, so a later slice cannot narrow them), with ONE change: DE_EXTRA loses `2026` (this
# page carries 2026 only, so the year is printed) and gains `2027`. `diwali`, `chaturdashi`, `krishna` and
# `\bganesh\b` stay banned and none is printed here. `eleven` (GC_EXTRA) stays banned: the page writes "11th".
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
    r"|benefit|fasting|\bsins?\b|\bboon\b|\b119\b|2027|2028|yoganidra|yogic|shesha|ocean of milk"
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
# This page's additions (auditor ruling 2026-12-14, FORBIDDEN list): the Gita and its story (Kurukshetra, Arjuna,
# the battlefield, the chariot, the discourse, scripture, chapter, verse, shloka), the meaning of Mokshada
# (liberation, salvation), recital and ISKCON, every fast rule (parana, nirjala, grains, beans, viddha, Arunodaya,
# Smarta, Vaishnava), the month name Agrahayana (and Margasheersh), Brahma muhurta, pradosh, midnight, the
# neighbouring festivals (Dattatreya Jayanti, Vivah Panchami, Kalabhairav) and the two neighbouring digit dates, a
# clock time or an hour count, auspiciousness and "every reckoning agrees". The two exact names `Gita Jayanti` and
# `Mokshada Ekadashi` are banned here too (`\bgita\b`, `mokshada`, `moksh`) and stripped by an exact, counted match.
GJ_EXTRA = (
    r"|\bgita\b|bhagavad|kurukshetra|\barjun|mokshada|moksh|liberation|salvation|battlefield|chariot|discourse"
    r"|sermon|scripture|\bchapter|\bverse|shloka|recital|recite|iskcon|parana|nirjala|grains?\b|beans?\b"
    r"|agrahayana|margasheersh|vaishnava|smarta|arunodaya|viddha|brahma|pradosh|midnight|dattatreya"
    r"|vivah panchami|kalabhairav|bhairav|19 december|december 19|21 december|december 21|\d:\d\d"
    r"|\b\d{1,2}\s*(am|pm)\b|an hour|auspicious|every reckoning|agree"
)
BANNED = re.compile(
    _BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA + DE_EXTRA + RB_EXTRA + GC_EXTRA
    + DW_EXTRA + GJ_EXTRA,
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
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
# The one inbound sentence, on the Diwali Muhurat 2026 page (dateless; its only digits are the target's own year).
_GJ_INBOUND = ('For the Ekadashi of Margashirsha&rsquo;s bright fortnight, read '
               '<a href="/learn/gita-jayanti-2026/">Gita Jayanti 2026</a>.')
# The auditor's disclosure sentence, verbatim, standing alone, exactly once.
_SATURDAY = ("The Ekadashi also begins on Saturday, late in the evening, after sunset; this page uses the sunrise "
             "rule and no other.")
# The Shukla "same name under both counts" paragraph, Devshayani's wording with Margashirsha (true for a
# waxing-fortnight day: both counts name the waxing fortnight with the same month).
_CONVENTION = ("This site’s calendar follows the amanta month, which opens at the new moon. Some books count the "
               "month the other way, purnimanta, in which a month ends with the end of the waxing fortnight. On this "
               "site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Margashirsha Shukla Ekadashi is "
               "the same day under either; this page follows the amanta count.")
_WINDOW_SENTENCE = ("reads the Ekadashi as beginning late in the evening on Saturday and ending in the evening on "
                    "Sunday, after sunset.")
_REASON_WORDS = re.compile(r"\b(because|since|therefore|hence|reason|so|which is why)\b")
# Pinned counts of the exact names in the body: the callout, the first paragraph under the first heading and the
# Drik sentence carry "Gita Jayanti"; the Drik sentence alone carries "Mokshada Ekadashi". The registry title, FAQs
# and SEO copy render outside the <article>, into the JSON-LD and the head.
_NAME_IN_BODY = 3
_NAME2_IN_BODY = 1


def _gj_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "gita-jayanti").dates[2026]


def _gj() -> date:
    return date.fromisoformat(_gj_iso())


def _day(d: date) -> str:
    """'Sunday, 20 December 2026' from a date, with no zero-padded day."""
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
    """(start, end) of the Ekadashi that holds `day`, in IST, by bisection on chart._tithi_at (index 9 -> 10 at
    the start, 10 -> 11 at the end). The start is inside the day BEFORE (Saturday 00:00 is still Dashami,
    predicate `== 9`) and the end is inside the festival day (Sunday 00:00 is already Ekadashi, predicate
    `== 10`). Every bracket is asserted before bisecting."""
    prev, nxt = _midnight(day - timedelta(days=1)), _midnight(day + timedelta(days=1))
    mid = _midnight(day)
    assert _tithi_idx(prev) == 9 and _tithi_idx(mid) == 10 and _tithi_idx(nxt) == 11
    return _edge(prev, mid, 9), _edge(mid, nxt, 10)


def _gj_bounds() -> tuple[datetime, datetime]:
    return _bounds(_gj())


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _scan_text(rendered: str) -> str:
    """A rendered or template text with the two exact names removed, each by an exact, counted match, so a stray
    extra mention cannot hide behind the strip."""
    assert rendered.count(NAME) == _NAME_IN_BODY and rendered.count(NAME2) == _NAME2_IN_BODY
    return rendered.replace(NAME2, "").replace(NAME, "")


def test_gj_registry_row_is_20_december_2026_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "gita-jayanti")
    assert _gj_iso() == "2026-12-20"
    assert row.rule == "Margashirsha Shukla Ekadashi"
    # An independent transcription (typed from Drik's year and monthly pages, not copied out of the registry).
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["gita-jayanti"]
    assert expected["dates"]["2026"] == _gj_iso()
    assert shukla_tithi_date(2026, "Margashirsha", 11) == _gj()
    # 2026 has one Adhik month, Jyeshtha; Margashirsha is a nija month, so the Shukla name is the same under both
    # counts and no Adhik month touches the festival.
    assert [(m.name, m.kind) for m in adhik_maas.intercalary_months(2026)] == [("Jyeshtha", "adhik")]
    months = [m for m in adhik_maas.lunar_months(2026) if m.name == "Margashirsha"]
    assert len(months) == 1 and months[0].kind == "nija"
    assert months[0].start <= _gj() <= months[0].end
    start, end = _gj_bounds()
    assert start.date() == _gj() - timedelta(days=1) and start.strftime("%A") == "Saturday"
    assert end.date() == _gj() and end.strftime("%A") == "Sunday"


def test_gj_no_reckoning_moves_the_date_so_the_saturday_sentence_is_a_disclosure_not_a_fork():
    # DATA only: the page never names a second reckoning. Saturday's noon is still Dashami (idx 9), Sunday's is
    # Ekadashi (idx 10), so nothing but the Saturday-evening start puts the Ekadashi on Saturday.
    sat = _gj() - timedelta(days=1)
    assert _tithi_idx(_noon(sat)) == 9 and _tithi_idx(_noon(_gj())) == 10
    start, _end = _gj_bounds()
    # The Ekadashi began after Saturday's sunrise, after Saturday's noon and after Saturday's SUNSET: "late in the
    # evening, after sunset" is the data.
    assert start > _sun(sat)[0] and start > _noon(sat) and start > _sun(sat)[1]


def test_gj_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _gj().strftime("%A") == "Sunday"
    assert (_gj() - timedelta(days=1)).strftime("%A") == "Saturday"
    assert (_gj() + timedelta(days=1)).strftime("%A") == "Monday"
    assert (_gj() - timedelta(days=2)).strftime("%A") == "Friday"


def test_gj_the_ekadashi_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at sunrise):
    # Friday 8 (Ashtami), Saturday 9 (Dashami), Sunday 10 (Ekadashi), Monday 11 (Dwadashi).
    fri, sat, sun, mon = (_gj() + timedelta(days=k) for k in (-2, -1, 0, 1))
    assert [_tithi_idx(_sun(d)[0]) for d in (fri, sat, sun, mon)] == [8, 9, 10, 11]
    assert _tithi_idx(_sun(sat)[0]) != 10 and _tithi_idx(_sun(mon)[0]) != 10
    # Noon and midnight readings (DATA only): Saturday 9, Sunday 10, Monday 11, at both.
    assert [_tithi_idx(_noon(d)) for d in (sat, sun, mon)] == [9, 10, 11]
    assert [_tithi_idx(_midnight(d)) for d in (sat, sun, mon)] == [9, 10, 11]
    # The inequalities the sunrise rule needs: it began after Saturday's sunrise, is running at Sunday's, and ended
    # before Monday's. Exactly one sunrise falls inside it.
    start, end = _gj_bounds()
    assert start > _sun(sat)[0]
    assert start < _sun(sun)[0] < end
    assert end < _sun(mon)[0]
    inside = [d for d in (fri, sat, sun, mon) if start <= _sun(d)[0] <= end]
    assert inside == [sun]
    # "after sunset" on the Sunday: the Ekadashi is still running at Sunday's sunset.
    assert end > _sun(sun)[1]


def test_gj_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _gj_bounds()
    text = _text(client)
    day0 = _midnight(_gj() - timedelta(days=1))
    day1 = _midnight(_gj())
    assert start.date() == _gj() - timedelta(days=1) and end.date() == _gj()
    # Bracket the bisection by the tithi on either side of each bound, so the bounds are the bounds.
    assert _tithi_idx(start - timedelta(seconds=2)) == 9 and _tithi_idx(start + timedelta(seconds=2)) == 10
    assert _tithi_idx(end - timedelta(seconds=2)) == 10 and _tithi_idx(end + timedelta(seconds=2)) == 11
    # "late in the evening on Saturday": 21:00 < start < 23:00. "in the evening on Sunday, after sunset":
    # 19:30 < end < 21:00 and after Sunday's sunset. The WORDS are pinned by the inequalities; no number is
    # printed.
    assert day0 + timedelta(hours=21) < start < day0 + timedelta(hours=23)
    assert day1 + timedelta(hours=19, minutes=30) < end < day1 + timedelta(hours=21)
    assert end > _sun(_gj())[1]
    assert f"This site’s ephemeris {_WINDOW_SENTENCE}" in text
    assert (f"reads the Ekadashi as beginning late in the evening on {start:%A} and ending in the evening on "
            f"{end:%A}, after sunset.") in text
    assert start.strftime("%A") == "Saturday" and end.strftime("%A") == "Sunday"
    assert "computed here, not taken from Drik Panchang" in text
    assert "another almanac may differ by a few minutes" in text
    # No clock time of any kind, no hour with am or pm, and no quantity of time.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    for digit_date in ("19 December", "December 19", "21 December", "December 21", "19th", "21st", "19 Dec"):
        assert digit_date not in text, digit_date
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip and in the window words, so only a sunset
    # STATEMENT of a time is banned, and "an hour" is a quantity the page never prints.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint",
                 "purvahna", "aparahna", "pradosh", "tonight", "parana", "pāraṇa", "vishti", "midnight",
                 "an hour", "about an hour", "nishita", "sthir", "brahma", "arunodaya"):
        assert word not in text.lower(), word


def test_gj_the_window_words_move_when_the_numbers_move():
    # Control: the inequalities above are the verdict, so moving an instant across a bound moves the verdict.
    start, end = _gj_bounds()
    day0 = _midnight(_gj() - timedelta(days=1))
    day1 = _midnight(_gj())
    assert day0 + timedelta(hours=21) < start < day0 + timedelta(hours=23)
    early_start = start - timedelta(hours=4)
    assert not (day0 + timedelta(hours=21) < early_start < day0 + timedelta(hours=23))
    assert day1 + timedelta(hours=19, minutes=30) < end < day1 + timedelta(hours=21)
    noon_end = end - timedelta(hours=7)
    assert not (day1 + timedelta(hours=19, minutes=30) < noon_end < day1 + timedelta(hours=21))
    assert not noon_end > _sun(_gj())[1]


def test_gj_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_gj())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own, on a
    # line with the WHOLE name "Gita Jayanti": the date gate attributes a date only to a registry phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2026 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    sat, sun, mon = (_gj() + timedelta(days=k) for k in (-1, 0, 1))
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {sat:%A}’s sunrise is Dashami, at {sun:%A}’s sunrise it is Ekadashi, and at "
            f"{mon:%A}’s sunrise it is Dwadashi") in text
    for phrase in ("the Ekadashi of Margashirsha’s bright fortnight", "running at sunrise",
                   "changes by exactly 12 degrees", "a tithi can span two civil days",
                   "The sunrise rule explained below gives the same Sunday",
                   "Ekadashi is the 11th tithi of the waxing, Shukla, fortnight",
                   f"{sun:%A} is the only day on which it is running at sunrise",
                   "The Ekadashi began after Saturday’s sunrise, was running at Sunday’s, and had ended "
                   "before Monday’s"):
        assert phrase in text, phrase
    # No leading "So": the sentence stands on the inequalities, not on a connective.
    assert "So the Ekadashi" not in text
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_gj_the_saturday_sentence_is_the_one_disclosure_and_gives_no_reason(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(_SATURDAY) == 1 and template.count(_SATURDAY) == 1
    # Standing alone: its own paragraph in the source, and it ends the sentence "and no other."
    assert "<p>" + _SATURDAY + "</p>" in _template_source()
    assert _SATURDAY.endswith("and no other.")
    assert not _REASON_WORDS.search(_SATURDAY.lower())
    assert not re.search(r"\d", _SATURDAY)
    assert "this page uses the sunrise rule and no other" in text
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("madhyahna", "midday", "aparahna", "vishti", "skip", "almanacs", "midnight"):
            assert word not in low, word
        # No sentence that names Saturday carries a reason word (`\b`-bounded: "also" is not "so").
        for sentence in re.split(r"(?<=[.;])\s+", low):
            if "saturday" in sentence:
                assert not _REASON_WORDS.search(sentence), sentence
        # "because" is on the page once at most, in the shared "no sourced window" clause.
        assert low.count("because") <= 1
    # Controls: a reason next to Saturday is what the scan above would catch, and "also" is not one.
    for written in ("saturday is skipped because of the evening", "since the ekadashi begins on saturday",
                    "therefore saturday", "hence saturday does not count", "so saturday is dropped",
                    "saturday, which is why"):
        assert _REASON_WORDS.search(written), written
    assert not _REASON_WORDS.search("the ekadashi also begins on saturday")
    for written in ("the almanacs skip Saturday", "the midnight reading gives Saturday"):
        assert any(w in written.lower() for w in ("skip", "midnight", "almanacs")), written


def test_gj_the_page_gives_no_window_no_prohibition_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no clock time and no time window for any rite" in text
    assert "It does not give a clock time or a time window for any rite" in text
    assert "it does not say what the day is good for or what keeping it achieves" in text
    assert "It tells no story of the day" in text
    assert "It does not say which hours of Saturday or Sunday suit any rite" in text
    assert f"{_gj():%A} is the only day on which it is running at sunrise" in text
    # Every `window` on the page is inside one of the three pinned negations, never a window the page offers.
    assert len(re.findall(r"\bwindow", text, re.IGNORECASE)) == 3
    assert text.count("time window for any rite") == 2
    assert text.count("no sourced window to give") == 1
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi|parana", text, re.IGNORECASE)
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "avoid", "banned"):
        assert word not in text.lower(), word


def test_gj_only_the_festival_date_and_only_2026_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        for stray in (r"\b19 December", r"\b21 December", r"\b18 December", r"\b22 December", r"\bDecember \d{1,2}\b",
                      r"\bJanuary \d", r"\b\d{1,2} January", r"\bNovember \d", r"\b\d{1,2} November",
                      "2025", "2027", "2028"):
            assert not re.search(stray, body), stray
        # December carries only the festival day.
        assert set(re.findall(r"\b(\d{1,2}) December\b", body)) == {str(_gj().day)}
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2026"}
        # No nakshatra and no Moon-in claim for the day.
        assert not re.search(r"nakshatra|\bmoon in\b", body, re.IGNORECASE)
    # The one ordinal is the sourced "11th tithi" (Rao Table 3); the registry entry prints none, and "eleventh" is
    # never written (GC_EXTRA bans `eleven`).
    assert re.findall(r"\b\d{1,2}(?:st|nd|rd|th)\b", text) == ["11th"]
    assert re.findall(r"\b\d{1,2}(?:st|nd|rd|th)\b", template) == ["11th"]
    assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", _registry_text())
    for body in (text, template, _registry_text()):
        assert "eleven" not in body.lower()
    # Every number on the page is one of the four it needs: the day, the year, the tithi and the 12 degrees.
    assert set(re.findall(r"\d+", text)) == {"20", "2026", "11", "12"}
    assert set(re.findall(r"\d+", _squash(template))) == {"20", "2026", "11", "12"}


def test_gj_no_clock_time_anywhere(client):
    for body in (_text(client), _html.unescape(_visible_template_text()), _registry_text()):
        assert not re.search(r"\d:\d\d", body)
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE)
        assert "an hour" not in body.lower()
    # Controls: the patterns catch what they are for.
    assert re.search(r"\d:\d\d", "begins at 22:09") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "about 8 pm", re.IGNORECASE)
    assert BANNED.search("ends at 20:15") and BANNED.search("the Ekadashi ends at midnight")
    assert BANNED.search("about an hour after sunset") and BANNED.search("ends at 8 pm")


def test_gj_the_convention_sentence_is_the_shukla_one_with_margashirsha_and_the_drik_month(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template):
        assert body.count(_CONVENTION) == 1
        assert body.count("Drik Panchang prints the day against Margashirsha, Shukla Ekadashi") == 1
        assert "Agrahayana" not in body and "agrahayana" not in body.lower()
    for phrase in ("which opens at the new moon", "in which a month ends with the end of the waxing fortnight",
                   "carries the same month name under both counts", "this page follows the amanta count"):
        assert phrase in text, phrase
    # Margashirsha is the one month named: the callout, the Drik sentence and the convention sentence.
    assert text.count("Margashirsha") == 3
    assert "Agrahayana" not in _registry_text() and "Margasheersh" not in _registry_text()
    for other in ("Kartika", "Ashwina", "Pausha", "Bhadrapada", "Shravana", "Ashadha", "Vaishakha", "Chaitra",
                  "Phalguna", "Jyeshtha", "Magha"):
        assert other not in text and other not in _registry_text(), other
    # No second reckoning, no school and no Adhik month is named.
    for word in ("adhik", "adhika", "nija", "smarta", "vaishnava", "sampradaya", "school", "sect"):
        assert not re.search(rf"\b{word}\b", text.lower()), word


def test_gj_the_neighbouring_tithis_are_named_once_and_without_judgement(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template):
        assert body.count("Dashami") == 1 and body.count("Dwadashi") == 1
        for other in ("Utpanna", "Saphala", "Putrada", "Devuthani", "Devshayani", "Papankusha", "Kamika",
                      "Dattatreya", "Vivah Panchami", "Kalabhairav", "Purnima", "Amavasya"):
            assert other not in body, other
    # The disclosure and the sunrise table are the only places Saturday carries a tithi: no judgement word.
    for word in ("inauspicious", "unfit", "unlucky", "avoid", "wrong", "invalid", "mistaken"):
        assert word not in text.lower(), word


def test_gj_the_exact_names_are_used_and_no_other_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(NAME) == _NAME_IN_BODY and template.count(NAME) == _NAME_IN_BODY
    assert text.count(NAME2) == _NAME2_IN_BODY and template.count(NAME2) == _NAME2_IN_BODY
    for body in (text, template, _registry_text()):
        # Every `gita` is inside the exact name; every `mokshada` is inside the exact name.
        assert body.lower().count("gita") == body.count(NAME)
        assert body.lower().count("mokshada") == body.count(NAME2)
        assert not re.search(r"bhagavad|geeta|gita jayanthi|moksha\b|mokshda|gita mahotsav", body, re.IGNORECASE)
    # The date appears next to the whole name, and the Drik sentence prints both names "as Drik prints them".
    assert f"under the names {NAME} and {NAME2}" in text
    assert SLUG.startswith("gita-jayanti-")
    from astro_ai.learn_registry import ARTICLES

    # Exactly the 2027 page (slice 40) and this one: no other spelling of the slug.
    assert [a.slug for a in ARTICLES if a.slug.startswith("gita-jayanti-")] == ["gita-jayanti-2027", SLUG]


def test_gj_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        low = body.lower()
        assert "krishna" not in low
        for word in ("kurukshetra", "arjuna", "battlefield", "chariot", "discourse", "sermon", "scripture",
                     "recital", "iskcon", "grain", "bean", "parana", "nirjala", "viddha", "arunodaya", "smarta",
                     "vaishnava", "liberation", "salvation", "pradosh", "brahma", "midnight", "lakshmi",
                     "region", "regional", "north", "south", "east", "west", "saturn", "merit", "boon", "sin",
                     "benefit", "fasting", "fast", "rahu", "ketu", "lord", "vishti", "bhadra", "agree",
                     "reckonings", "becomes", "temple", "pilgrim", "festival of"):
            assert not re.search(rf"\b{word}s?\b", low), word
        for phrase in ("every reckoning", "all reckonings", "good start", "new start", "fresh start",
                       "no grains or beans", "gita recital", "ekadashi fast", "the gita is read"):
            assert phrase not in low, phrase
    # Controls: the same words, when written, are caught.
    for written in ("Kurukshetra", "Arjuna", "the Gita", "Bhagavad Gita", "Mokshada", "the Mokshada Ekadashi fast",
                    "liberation", "a recital", "ISKCON", "no grains or beans", "the parana", "a nirjala fast",
                    "viddha", "Arunodaya", "the Smarta view", "the Vaishnava view", "Brahma muhurta", "pradosh",
                    "at midnight", "every reckoning agrees", "Agrahayana", "Margasheersh", "Dattatreya Jayanti",
                    "Vivah Panchami", "19 December", "21 December", "20:15", "22:09", "8 pm", "an hour",
                    "eleventh", "the most auspicious Ekadashi", "2027"):
        assert BANNED.search(written) or BANNED_CLAIMS.search(written), written
    # Innocents: the names that ARE on the page do not trip, and `digital` does not contain the banned `gita`.
    for innocent in ("Ekadashi", "Dashami", "Dwadashi", "Margashirsha", "Shukla", "Saturday", "Sunday", "Monday",
                     "Friday", "amanta", "purnimanta", "ephemeris", "calendar", "Drik Panchang", "sunrise",
                     "sunset", "waxing", "fortnight", "rite", "evening", "new moon", "digital", "11th", "20 December",
                     "2026"):
        assert not BANNED.search(innocent), innocent
    assert BANNED_REASONS.search("Rahu is the lord of the Ekadashi") and BANNED_REASONS.search("Ketu")


def test_gj_the_bhadra_and_diwali_bans_still_match():
    # Carried whole from slices 12-13: `\bbhadra\b` trips on the karana and Vishti and passes Bhadrapada, and the
    # earlier festival names stay banned (none is printed here).
    assert not BANNED.search("Bhadrapada") and BANNED.search("the Bhadra karana") and BANNED.search("Vishti")
    assert BANNED.search("Ravana") and BANNED.search("Ganesh") and BANNED.search("Diwali")
    assert BANNED.search("Chaturdashi") and BANNED.search("Krishna paksha") and BANNED.search("Govardhan")


def test_gj_banned_phrases_are_absent_in_the_template():
    _check_banned("template")


def test_gj_banned_phrases_are_absent_in_the_registry_entry():
    _check_banned("registry")


def test_gj_banned_phrases_are_absent_in_the_rendered_article(client):
    rendered = _scan_text(_html.unescape(_squash(_article_element(_page(client)))))
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    assert not BANNED_CLAIMS.search(rendered), BANNED_CLAIMS.search(rendered).group(0)
    for survivor in ("Ekadashi", "Dashami", "Dwadashi", "Margashirsha", "Saturday", "Sunday", "Monday"):
        assert survivor in rendered, survivor
        assert not BANNED.search(survivor), survivor


def _check_banned(where):
    # Strip only the two exact names, by counted match; never loosen the regex.
    template_scan = _scan_text(_html.unescape(_visible_template_text()))
    registry_scan = _registry_text().replace(NAME2, "").replace(NAME, "")
    scanned = template_scan if where == "template" else registry_scan
    assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
    assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
    assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text, and the names that ARE on the page do not trip.
    for survivor in ("Ekadashi", "Dashami", "Dwadashi", "Margashirsha", "Shukla"):
        assert not BANNED.search(survivor), survivor
    assert BANNED.search("Ganga Dussehra") and BANNED.search("the Smarta view") and BANNED.search("Hari Shayani")
    assert BANNED.search("a muhurat for the rite") and BANNED.search("madhyahna") and BANNED.search("the parana")
    assert BANNED.search("a fast is kept") and BANNED.search("the murti") and BANNED.search("22:09")
    assert BANNED.search("a pradosh window") and BANNED.search("the Lakshmi Puja")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED_REASONS.search("Rahu rules the Ekadashi") and BANNED.search("traditionally")
    # The exact names are banned wherever they are not stripped by the counted match.
    assert BANNED.search("Mokshada") and BANNED.search("the Gita") and BANNED.search("Gita Jayanti")
    assert BANNED.search("Mokshada Ekadashi") and BANNED.search("eleventh") and BANNED.search("Agrahayana")
    assert BANNED.search("nirjala") and BANNED.search("19 December") and BANNED.search("midnight")
    assert BANNED.search("20:15") and not BANNED.search("digital")


def test_gj_registry_copy_the_auditor_ruled_out_is_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "gita-jayanti")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for banned in ("kurukshetra", "arjuna", "recital", "iskcon", "no grains or beans", "parana", "krishna",
                   "held to have been spoken", "bhagavad", "temples", "discourses", "annual festival"):
        assert banned.lower() not in page, banned
    for field in (row.note_en, row.significance, row.observance, row.note_hi):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_gj_the_page_tells_no_story_and_gives_no_rule_the_corpus_lacks(client):
    text = _text(client)
    assert "It tells no story of the day." in text
    assert _html.unescape(_visible_template_text()).count("It tells no story of the day.") == 1
    for word in ("legend", "myth", "once upon", "according to", "believed", "said to", "custom", "tradition",
                 "held to", "is kept", "are kept", "observed"):
        assert word not in text.lower(), word


def test_gj_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_gj_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Gita Jayanti 2026" in r.text


def test_gj_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles, in this order.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related == ("diwali-muhurat-2026", "devshayani-ekadashi-2027", "vivah-muhurat-2027")
    assert "20 December" in a.seo_title and "20 December" in a.seo_description
    assert "Gita Jayanti" in a.seo_description and "Mokshada Ekadashi" in a.seo_description
    assert "Drik Panchang, New Delhi" in a.seo_description and "Margashirsha" in a.seo_description
    assert a.last_updated == "2026-12"
    assert a.category == "Life Questions" and a.read_time == "3 min"


def test_gj_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert len(faqs) == 4
    assert faqs[0]["q"] == "When is Gita Jayanti in 2026?"
    assert _day(_gj()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"]
    assert "Drik Panchang also prints Mokshada Ekadashi against that day" in faqs[0]["a"]
    assert faqs[1]["q"] == "Which day is the Ekadashi day in 2026, Saturday or Sunday?"
    assert faqs[1]["a"].startswith(_gj().strftime("%A") + ".")
    assert ("begins late in the evening on Saturday and ends in the evening on Sunday, after sunset "
            "(computed here, not taken from Drik Panchang)") in faqs[1]["a"]
    start, end = _gj_bounds()
    assert (start.strftime("%A"), end.strftime("%A")) == ("Saturday", "Sunday")
    assert f"running at {_gj():%A}'s sunrise, and at neither {_gj() - timedelta(days=1):%A}'s nor " \
           f"{_gj() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    mon = faqs[2]
    assert mon["q"] == f"What is the tithi at {(_gj() + timedelta(days=1)):%A}'s sunrise?"
    assert mon["a"].startswith("Dwadashi.")
    assert "Krishna" not in mon["a"] and "Rahu" not in mon["a"]
    last = faqs[3]
    assert last["q"] == "What does this page not give?"
    assert last["a"].startswith("It gives no clock time, no time window for any rite")
    assert "no story of it" in last["a"]
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert not re.search(r"\b19 December|\bDecember 19|\b21 December|\bDecember 21|\b119\b", both)
        assert "2027" not in both and "2028" not in both
        assert not re.search(r"smarta|vaishnava|murti|pradosh|lakshmi|muhurat|vivah|wedding|parana|\bfast\b"
                             r"|krishna|rahu|midnight|an hour|kurukshetra|arjuna|recital|iskcon|grains?\b|beans?\b",
                             both, re.IGNORECASE)
    # Textually distinct from every other article's FAQ answers (earlier festival entries share one tail).
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in faqs} & earlier)
    assert len({f["a"] for f in faqs}) == len(faqs)
    assert not any(f["a"].endswith("is the reference for yours.") and "time window for any rite" in f["a"] for f in faqs)


def test_gj_page_links_the_hub_and_the_panchang_and_nothing_electional(client):
    html = _article_element(_page(client))
    # The article body links exactly the hub and the Panchang: no link to another article (the related tuple
    # renders outside the <article>) and no link to the Diwali Muhurat page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    # The hub is linked twice (the date section and the closing callout), the Panchang once (the sunrise tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert "/learn/" not in html
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha", "griha"):
        assert word not in lowered, word


def test_gj_diwali_muhurat_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "diwali-muhurat-2026.html").read_text(encoding="utf-8")
    assert src.count(_GJ_INBOUND) == 1
    assert src.count('href="/learn/gita-jayanti-2026/"') == 1
    assert src.count("Gita Jayanti") == 1
    assert not re.search(r"\d", _GJ_INBOUND.replace("2026", "").replace("-", ""))
    assert "because" not in _GJ_INBOUND.lower()
    # It sits in the closing "Classical sources cited" callout, before the Kundli line.
    closing = src[src.index("Classical sources cited"):]
    assert closing.index(_GJ_INBOUND) < closing.index("generate your free Janma Kundli")


def test_gj_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert "<title id=\"title-gj26\">Gita Jayanti 2026</title>" in svg
    # Abstract only: no text element, no image, no moon, no figure, no book, chariot, wheel or flower.
    assert "<text" not in svg and "<image" not in svg
    assert 'id="title-gj26"' in svg and "-gj26" in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("moon", "lamp", "flame", "diya", "figure", "hand", "text", "image", "book", "chariot", "wheel",
                 "flower", "lotus", "arrow", "bow"):
        assert word not in visible, word
    # Eleven dots (the Ekadashi is the 11th tithi): ten plain and the eleventh larger.
    plain = re.search(r"<!-- Ten dots -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    last = re.search(r"<!-- The eleventh dot -->\s*(<circle [^>]*/>)", svg, flags=re.S)
    assert plain and last
    assert len(re.findall(r"<circle ", plain.group(1))) == 10
    assert 'r="4.5"' in last.group(1)
    assert hero in _page(client)


def test_gj_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "gita-jayanti")
    # #2048 slice 40 added gita-jayanti-2027: `learn_article_for(row)` with no date returns the FIRST prefix match,
    # which is now the 2027 page, so this page is the one the helper returns for the date the card prints, 2026-12-20.
    assert learn_article_for(row, date(2026, 12, 20)).slug == SLUG
    # Exactly two slugs match `gita-jayanti` (2027 first), one per year; the helper picks by the date's year.
    from astro_ai.learn_registry import all_articles

    assert [a.slug for a in all_articles() if a.slug == row.slug or a.slug.startswith(row.slug + "-")] == ["gita-jayanti-2027", SLUG]
    assert learn_article_for(row, date(2027, 12, 9)).slug == "gita-jayanti-2027"
    # The other Margashirsha festivals must not be linked to this page.
    for other in ("vivah-panchami", "dattatreya-jayanti", "kalabhairav-jayanti"):
        fest = next(f for f in FESTIVALS if f.slug == other)
        assert learn_article_for(fest) is None or learn_article_for(fest).slug != SLUG
    # 12 days ahead, as the earlier slices' card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _gj() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text
    assert "20 December 2026" in r.text  # the printed date (#2142): an empty page must not pass


def test_gj_the_festivals_card_after_the_date_still_links_this_2026_page(client, monkeypatch):
    # A SHADOW, recorded and pinned (docs/decisions/2026-12-14-1749-gita-jayanti-2026.md): `learn_article_for`
    # matches by slug prefix only, so once 2026-12-20 has passed the /festivals card carries the 2027 date
    # (2027-12-09, from this registry row) and still links THIS page, which carries 2026 only. The helper is shared
    # by every festival and is not changed here; a change to the shadow (a 2027 page, or a year-aware helper) is a
    # red test, not a silent one.
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "gita-jayanti")
    assert row.dates[2027] == "2027-12-09"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 12, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    # #2048 slice 40: that card now links the gita-jayanti-2027 page instead (pinned in tests/test_gita_jayanti_2027_claims.py).
    assert f"/learn/{SLUG}/" not in r.text
    # #2142: the card is still on the page, printing the 2027 date; an empty page also has no link.
    assert "9 December 2027" in r.text


def test_gj_the_page_is_reached_by_the_inbound_edge_the_sitemap_and_the_learn_index(client):
    host = client.get("/learn/diwali-muhurat-2026/")
    assert host.status_code == 200
    assert f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_gj_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
