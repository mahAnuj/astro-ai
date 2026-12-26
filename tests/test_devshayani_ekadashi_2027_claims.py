"""#1749 (slice 10): /learn/devshayani-ekadashi-2027/ states one date, a source, a computed Ekadashi window in
words, which day the Ekadashi belongs to, one sentence on Chaturmas and nothing else.

The date is NOT retyped here: Devshayani Ekadashi is read from `festival_registry` (Drik Panchang, New Delhi)
and cross-checked against `lunar_dates`, `adhik_maas` and `chart._tithi_at`, so the registry row and the
ephemeris cannot drift apart. The weekdays are computed, never typed. The Ekadashi start and end are bisected
from `chart._tithi_at` (0-based Shukla index: 9 Dashami, 10 Ekadashi, 11 Dwadashi).

NO CLOCK TIME IS PRINTED. The page says "just after noon on Tuesday" and "early afternoon on Wednesday, about an
hour after noon", and this file pins those WORDS as inequalities (12:00 < start < 12:30 on the Tuesday;
13:00 < end < 13:30 on the Wednesday), and asserts that no `\\d:\\d\\d` and no `N am` / `N pm` is on the page.
Measured instants (bisected from chart._tithi_at, New Delhi, 2026-12-13): start Tuesday 2027-07-13 12:09:15
IST, end Wednesday 2027-07-14 13:10:37 IST; sunrises Tuesday 05:31:51, Wednesday 05:32:21, Thursday 05:32:51,
tithi at sunrise 9 / 10 / 11. The Ekadashi spans exactly one sunrise (not kshaya, not viddha), so there is no
second day to choose and no school fork is named. The midday indices (9 / 10 / 11) are pinned as DATA and are
NOT printed: the word is "noon" and `midday` / `madhyahna` stay banned (madhyahna is not in the corpus).

Devuthani Ekadashi (Kartika Shukla Ekadashi, registry 2027-11-10, Drik spells it "Devutthana") is printed as a
date only, never a time; by this site's ephemeris its Ekadashi spans Tuesday 9 to Wednesday 10 November,
pinned here as data.

The Chaturmas section is ONE sentence, the astro-auditor's ruling of 2026-12-13, reusing the wording of
vivah-muhurat-2027.html section 4. It states no story, reason, origin, month count, region, school, benefit or
prohibition. It carries none of the words the ban regexes catch, so the scan reads it UNSTRIPPED; controls
below show the scan does fire on the forms the ruling forbids.

Not printed, by design: 2026, 2028 and the adhika month, any clock time, any `parana` window, a digit date for
the Tuesday the Ekadashi begins on (`13 July`), `119`, and anything from the registry row's own copy
(`note_en`, `significance`, `observance`: UNSOURCED, tracked in #1764).

The corpus holds no source for the festival, Chaturmas or the pause: they have 0 hits in knowledge/*.md.
`data/` was ABSENT on the audit runner and on this one, so every absence is against knowledge/*.md only, not
against the seven books.

Date source (Drik Panchang, New Delhi, IST): Devshayani Ekadashi, Wednesday 14 July 2027, printed against
'Ashadha, Shukla Ekadashi'; Devuthani Ekadashi 10 November 2027; read 2026-12-13 by the astro-auditor from
WebFetch summaries (no URL was handed over, so none is recorded here). Corpus: the 12 degree definition
(knowledge/vedic_reference.md section 29.1), the sunrise rule (section 29.6), amanta against purnimanta
(L2406-2419), the eleventh tithi by the Rao tithi table.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "devshayani-ekadashi-2027"
NAME = "Devshayani Ekadashi"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes, the Ram Navami, Hanuman, Akshaya and Vat additions, copied verbatim from
# tests/test_ganga_dussehra_2027_claims.py, with no deletion and no narrowing.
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
    r"|valmiki|ramayan|ramcharit|tulsi|dasharath|dasaratha|kaushalya|ravan|\bsita\b|lakshman"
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
    r"|fast\b|midday|forenoon|daan|charity|chaturdashi"
)
# The Ganga Dussehra page's additions, kept whole EXCEPT `wednesday`: that was a Hasta-nakshatra weekday ban
# for the Sunday page, and Wednesday is this page's festival day, so it cannot be banned here. `dussehra`
# stays banned: it is stripped only from the one pinned outbound sentence, by count.
GD_EXTRA = (
    r"|hasta|ten yogas|\bten\b|\bsins?\b|bihar|bengal|hottest|summer|\bheat\b|monsoon"
    r"|bhagirath|descen|shiva|jata|ancestor|ashes|sagar|tapas|himalay|haridwar|varanasi|kashi|prayag"
    r"|rishikesh|arghya|\blamp|diya|aarti|sherbet|hand fan|real descent|saptami"
    r"|dussehra|dashahara|dasahara|dasara"
)
# This page's additions (auditor ruling 2026-12-13, FORBIDDEN list): schools, the Padma and Hari Shayani
# names, the sleep and monsoon story, Pandharpur and the wari, Prabodhini, benefit and fasting-merit claims,
# `parana`, the 119 day span, any 2026 or 2028 sentence, the yoganidra imagery, a clock time and the digit
# date of the Tuesday the Ekadashi begins on.
DE_EXTRA = (
    r"|padma|hari shayani|monastic|chaturmasya|\bwari\b|pandharpur|vitthal|vithoba|prabodhini"
    r"|benefit|fasting|\bsins?\b|\bboon\b|\b119\b|2026|2028|yoganidra|yogic|shesha|ocean of milk"
    r"|sleep|slumber|four months|four lunar months|closed season|\d:\d\d|13 july|july 13"
)
BANNED = re.compile(
    _BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA + DE_EXTRA, re.IGNORECASE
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
_DEVUTHANI = ("Drik Panchang for New Delhi lists Devuthani Ekadashi, the Ekadashi of Kartika’s bright "
              "fortnight, on 10 November 2027.")
_CHATURMAS = ("We have not found a Chaturmas rule in the books this site holds; by the custom this site "
              "follows, the pause is lifted at Devuthani Ekadashi.")
_GANGA_SENTENCE = ('For the Dashami of the earlier bright fortnight, read '
                   '<a href="/learn/ganga-dussehra-2027/">Ganga Dussehra 2027</a>.')
_GANGA_INBOUND = ('For the Ekadashi of the Ashadha bright fortnight, about a month later, read '
                  '<a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>.')
# Slice 11's outbound sentence, dateless and digit-free except the page's own year. It is stripped from the
# ban scans by count, exactly as the Ganga sentence is.
_RB_SENTENCE = ('For the Purnima of the following month, read '
                '<a href="/learn/raksha-bandhan-2027/">Raksha Bandhan 2027</a>.')
# Slice 16's outbound sentence to Guru Purnima 2027, dateless and digit-free except the target's own year; stripped from
# the ban scans by count like the other two.
_GP_SENTENCE = ('For the Purnima of the same bright fortnight, read '
                '<a href="/learn/guru-purnima-2027/">Guru Purnima 2027</a>.')
_CONVENTION = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Ashadha Shukla "
               "Ekadashi is the same day under either; this page follows the amanta count.")
# Pinned count of the exact festival name in the body: the callout and the first paragraph under the first
# heading. The registry title and FAQ render outside the <article>, into the JSON-LD.
_NAME_IN_BODY = 2


def _de_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "devshayani-ekadashi").dates[2027]


def _de() -> date:
    return date.fromisoformat(_de_iso())


def _devuthani() -> date:
    from astro_ai.festival_registry import FESTIVALS

    return date.fromisoformat(next(f for f in FESTIVALS if f.slug == "devuthani-ekadashi").dates[2027])


def _day(d: date) -> str:
    """'Wednesday, 14 July 2027' from a date, with no zero-padded day."""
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
    """(start, end) of the Shukla Ekadashi that holds `day`, in IST, by bisection on chart._tithi_at (index
    9 -> 10 at the start, 10 -> 11 at the end). The start is inside the day BEFORE (Tuesday 00:00 is still
    Dashami, predicate `== 9`) and the end is inside the festival day (Wednesday 00:00 is already Ekadashi,
    predicate `== 10`). Both brackets are asserted before bisecting."""
    prev, nxt = _midnight(day - timedelta(days=1)), _midnight(day + timedelta(days=1))
    mid = _midnight(day)
    assert _tithi_idx(prev) == 9 and _tithi_idx(mid) == 10 and _tithi_idx(nxt) == 11
    return _edge(prev, mid, 9), _edge(mid, nxt, 10)


def _de_bounds() -> tuple[datetime, datetime]:
    return _bounds(_de())


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def test_de_registry_row_is_14_july_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "devshayani-ekadashi")
    assert _de_iso() == "2027-07-14"
    assert row.rule == "Ashadha Shukla Ekadashi"
    # The lunar calendar and the registry agree on the day (data only: the page names no second reckoning).
    assert shukla_tithi_date(2027, "Ashadha", 11) == _de()
    # No Adhik month in 2027, so Ashadha is the nija month under both naming rules. DATA only: 2026 is not
    # printed.
    assert adhik_maas.intercalary_months(2027) == ()
    start, end = _de_bounds()
    assert start.date() == _de() - timedelta(days=1)
    assert end.date() == _de()
    # Devuthani Ekadashi, printed as a date only.
    dev = next(f for f in FESTIVALS if f.slug == "devuthani-ekadashi")
    assert dev.dates[2027] == "2027-11-10" and dev.rule == "Kartika Shukla Ekadashi"
    assert shukla_tithi_date(2027, "Kartika", 11) == _devuthani()


def test_de_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _de().strftime("%A") == "Wednesday"
    assert (_de() - timedelta(days=1)).strftime("%A") == "Tuesday"
    assert (_de() + timedelta(days=1)).strftime("%A") == "Thursday"
    assert _devuthani().strftime("%A") == "Wednesday"


def test_de_the_ekadashi_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Tuesday 9 (Dashami), Wednesday 10 (Ekadashi), Thursday 11 (Dwadashi).
    tue, wed, thu = _de() - timedelta(days=1), _de(), _de() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (tue, wed, thu)] == [9, 10, 11]
    assert _tithi_idx(_sun(tue)[0]) != 10 and _tithi_idx(_sun(thu)[0]) != 10
    # The noon reading agrees (DATA only: `midday` and `madhyahna` are banned from the page).
    assert [_tithi_idx(_noon(d)) for d in (tue, wed, thu)] == [9, 10, 11]
    # Midnights: the Ekadashi is already running at Wednesday 00:00 and has ended by Thursday 00:00.
    assert [_tithi_idx(_midnight(d)) for d in (tue, wed, thu)] == [9, 10, 11]
    # The inequalities the sunrise rule needs: it began after Tuesday's sunrise, is running at Wednesday's,
    # and ended before Thursday's.
    start, end = _de_bounds()
    assert start > _sun(tue)[0]
    assert start < _sun(wed)[0] < end
    assert end < _sun(thu)[0]
    # "just after noon on Tuesday": noon on Tuesday is still Dashami. "about an hour after noon on
    # Wednesday": noon on Wednesday is already Ekadashi.
    assert start > _noon(tue) and end > _noon(wed)


def test_de_devuthani_ekadashi_spans_tuesday_to_wednesday_and_is_printed_as_a_date_only():
    dev = _devuthani()
    tue, wed, thu = dev - timedelta(days=1), dev, dev + timedelta(days=1)
    assert [tue.strftime("%A"), wed.strftime("%A"), thu.strftime("%A")] == ["Tuesday", "Wednesday", "Thursday"]
    assert [_tithi_idx(_sun(d)[0]) for d in (tue, wed, thu)] == [9, 10, 11]
    # Tuesday 00:00 is Dashami; by Wednesday 00:00 the Ekadashi is running; by Thursday 00:00 it has ended.
    assert [_tithi_idx(_midnight(d)) for d in (tue, wed, thu)] == [9, 10, 11]
    start, end = _bounds(dev)
    assert start.date() == tue and end.date() == wed


def test_de_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _de_bounds()
    text = _text(client)
    day0 = _midnight(_de() - timedelta(days=1))
    assert start.date() == _de() - timedelta(days=1) and end.date() == _de()
    # "just after noon on Tuesday": 12:00 < start < 12:30. "early afternoon on Wednesday, about an hour after
    # noon": 13:00 < end < 13:30. The WORDS are pinned by the inequalities; no number is printed.
    assert day0 + timedelta(hours=12) < start < day0 + timedelta(hours=12, minutes=30)
    day1 = _midnight(_de())
    assert day1 + timedelta(hours=13) < end < day1 + timedelta(hours=13, minutes=30)
    assert (f"reads the Ekadashi as beginning just after noon on {start:%A} and ending in the early "
            f"afternoon on {end:%A}, about an hour after noon.") in text
    assert start.strftime("%A") == "Tuesday" and end.strftime("%A") == "Wednesday"
    assert "computed here, not taken from Drik Panchang" in text
    assert "another almanac may differ by a few minutes" in text
    # No clock time of any kind, and no hour with am or pm.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert not re.search(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)
    assert text.count(" noon") == 2
    for digit_date in ("13 July", "July 13", "13th"):
        assert digit_date not in text, digit_date
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip, so only a sunset STATEMENT is banned.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint", "purvahna",
                 "pradosh", "tonight", "parana", "pāraṇa"):
        assert word not in text.lower(), word


def test_de_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_de())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own,
    # on a line with the WHOLE name "Devshayani Ekadashi": the date gate attributes a date only to a
    # registry phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    tue, wed, thu = _de() - timedelta(days=1), _de(), _de() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {tue:%A}’s sunrise is Dashami, at {wed:%A}’s sunrise it is Ekadashi, and at "
            f"{thu:%A}’s sunrise it is Dwadashi") in text
    for phrase in ("the Ekadashi of Ashadha’s bright fortnight", "Ashadha, Shukla Ekadashi", "amanta",
                   "purnimanta", "running at sunrise", "changes by exactly 12 degrees",
                   "a tithi can span two civil days", "The sunrise rule explained below gives the same Wednesday",
                   "Ekadashi is the eleventh tithi of the waxing, Shukla, fortnight",
                   f"{wed:%A} is the only day on which it is running at sunrise",
                   "So the Ekadashi began after Tuesday’s sunrise, was running at Wednesday’s, and had ended "
                   "before Thursday’s"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_de_the_page_gives_no_window_no_prohibition_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no clock time and no time window for any rite" in text
    assert "It does not give a clock time or a time window for any rite" in text
    assert "it does not say what the day is good for or what keeping it achieves" in text
    assert "It tells no story of the day" in text
    assert f"{_de():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi|parana", text, re.IGNORECASE)
    # No prohibition anywhere on the page: the auditor's ruling is one sentence and it asserts none.
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "avoid", "banned"):
        assert word not in text.lower(), word


def test_de_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        for stray in (r"\b13 July", r"\b12 July", r"\b15 July", r"\bJuly 1[0-9]", r"\b9 November", r"\b11 November",
                      r"\b8 November", r"\b119\b", "2026", "2028"):
            assert not re.search(stray, body), stray
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        # July carries only the festival day; November carries only Devuthani's day.
        assert set(re.findall(r"\b(\d{1,2}) July\b", body)) == {str(_de().day)}
        assert set(re.findall(r"\b(\d{1,2}) November\b", body)) <= {str(_devuthani().day)}
    # The Devuthani date is on the page once and in the registry entry not at all (the FAQ names the
    # Ekadashi, never its date).
    assert set(re.findall(r"\b(\d{1,2}) November\b", text)) == {str(_devuthani().day)}
    assert text.count("10 November 2027") == 1
    assert "November" not in _registry_text()
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # No nakshatra and no Moon-in claim for the day.
    for body in (text, template, _registry_text()):
        assert not re.search(r"nakshatra|\bmoon in\b", body, re.IGNORECASE)


def test_de_the_convention_sentence_is_the_shukla_one(client):
    text = _text(client)
    for phrase in ("This site’s calendar follows the amanta month, which opens at the new moon.",
                   "in which a month ends with the end of the waxing fortnight", _CONVENTION):
        assert phrase in text, phrase
    # The Vat sentence is for a Krishna fortnight and is FALSE here; none of its forms may appear.
    for vat_form in ("name differs", "differs under", "Vaishakha there", "this waning fortnight",
                     "belongs to Ashadha", "prints it as"):
        assert vat_form not in text, vat_form
        assert vat_form not in _registry_text(), vat_form
    assert "last day" not in text.lower()
    # No second reckoning, no school and no Adhik month is named.
    for word in ("adhik", "adhika", "nija", "smarta", "vaishnava", "sampradaya", "school", "sect"):
        assert not re.search(rf"\b{word}\b", text.lower()), word


def test_de_the_devuthani_sentence_appears_once_as_a_date_only(client):
    text = _text(client)
    assert text.count(_DEVUTHANI) == 1
    assert _html.unescape(_visible_template_text()).count(_DEVUTHANI) == 1
    # The Devuthani date comes from the registry row, not from this file: Wednesday 10 November 2027.
    assert f"{_devuthani().day} {_devuthani():%B %Y}" in _DEVUTHANI
    # A date and nothing else: no time, no weekday, no reason, no name for the day other than the site's.
    assert not re.search(r"\d{1,2}[:.]\d{2}|\bam\b|\bpm\b", _DEVUTHANI)
    for word in ("Devutthana", "Prabodhini", "Wednesday", "Tuesday", "begins", "ends", "wakes", "awakens",
                 "because", "rule", "fast"):
        assert word.lower() not in _DEVUTHANI.lower(), word
    # `Devutthana` is Drik's spelling and `Prabodhini` is banned: neither is on the page or in the registry.
    for body in (text, _registry_text()):
        assert "devutthana" not in body.lower() and "prabodhini" not in body.lower()
    # The sentence reads clean under every ban, unstripped.
    assert not BANNED.search(_DEVUTHANI) and not BANNED_REASONS.search(_DEVUTHANI)
    assert not BANNED_CLAIMS.search(_DEVUTHANI)


def test_de_the_chaturmas_sentence_is_the_one_sentence_ruled_and_asserts_no_rule(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(_CHATURMAS) == 1 and template.count(_CHATURMAS) == 1
    for clause in ("we have not found a chaturmas rule in the books this site holds",
                   "by the custom this site follows", "devuthani"):
        assert clause in _CHATURMAS.lower(), clause
    # "Chaturmas" is on the page three times and nowhere else: the callout's "what this site does and does
    # not say about Chaturmas", the heading, and this one sentence. Never in the registry's own words
    # outside the FAQ that quotes the same ruling.
    assert text.count("Chaturmas") == 3 and template.count("Chaturmas") == 3
    assert "what this site does and does not say about Chaturmas" in text
    assert "Chaturmas and the pause" in text
    # No start, end, season, month count or prohibition is asserted for Chaturmas.
    assert not re.search(
        r"chaturmas\s+(starts|begins|opens|closes|ends|is|runs|lasts|period|season|months|window)", text, re.IGNORECASE)
    assert not re.search(r"chaturmas[^.]*\b(starts|begins|opens|closes|ends|runs|lasts)\b", text, re.IGNORECASE)
    for word in ("forbidden", "prohibited", "must not", "not allowed", "restrict", "vivah", "wedding", "marriage",
                 "griha", "house-warming", "four months", "four lunar months", "119", "season", "monsoon", "sleep"):
        assert word not in text.lower(), word
    # "the pause" is named once and not defined further: the ruling is one sentence.
    assert text.lower().count("pause") == 2  # the heading and the sentence
    assert "monsoon" not in _registry_text().lower() and "chaturmasya" not in text.lower()
    # Controls: the ban patterns do fire on the forms the ruling forbids, so the clean read above is the
    # page's, not an empty scan.
    assert BANNED_REASONS.search("weddings are forbidden until Devuthani Ekadashi")
    assert BANNED_REASONS.search("vivah is paused until Devuthani")
    assert BANNED.search("Chaturmasya begins with the monsoon") and BANNED.search("a four months sleep")
    assert re.search(r"chaturmas\s+(starts|begins|opens)", "Chaturmas opens on the Ekadashi", re.IGNORECASE)


def test_de_the_exact_name_is_used_and_no_other_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    assert text.count(NAME) == _NAME_IN_BODY
    assert template.count(NAME) == _NAME_IN_BODY
    for body in (text, template, _registry_text()):
        # Every `shayani` is inside the exact name; Padma and Hari Shayani are other names for the day.
        assert body.lower().count("shayani") == body.count(NAME)
        assert not re.search(r"padma|hari shayani|hari-shayani|dev shayani|devshyani|devshayini", body, re.IGNORECASE)
    assert SLUG.startswith("devshayani-ekadashi-")


def test_de_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    for body in (text, template, _registry_text()):
        low = body.lower()
        for word in ("smarta", "smartha", "vaishnava", "pandharpur", "wari", "vitthal", "vithoba", "prabodhini",
                     "monsoon", "monastic", "chaturmasya", "yoganidra", "shesha", "ocean of milk", "sleep",
                     "slumber", "vishnu", "merit", "boon", "sin", "benefit", "fasting", "parana", "padma",
                     "region", "regional", "south", "north", "maharashtra", "yogic"):
            assert not re.search(rf"\b{word}s?\b", low), word
    # Controls: the same words, when written, are caught.
    for written in ("Smarta and Vaishnava", "the Pandharpur wari", "Prabodhini", "Padma Ekadashi", "Hari Shayani",
                    "the monsoon", "the yogic sleep on Shesha", "ocean of milk", "boon", "a fasting benefit",
                    "the parana", "119 days", "2026", "2028", "05:32", "13 July"):
        assert BANNED.search(written), written


def test_de_banned_phrases_are_absent_in_the_template():
    _check_banned("template")


def test_de_banned_phrases_are_absent_in_the_registry_entry():
    _check_banned("registry")


def test_de_banned_phrases_are_absent_in_the_rendered_article(client):
    raw = _article_element(_page(client))
    assert raw.count(_GANGA_SENTENCE) == 1 and raw.count(_RB_SENTENCE) == 1 and raw.count(_GP_SENTENCE) == 1
    rendered = _html.unescape(_squash(raw.replace(_GANGA_SENTENCE, "").replace(_RB_SENTENCE, "")
                                      .replace(_GP_SENTENCE, "")))
    # The exact name is stripped by count, so a stray extra mention cannot hide behind the strip.
    assert rendered.count(NAME) == _NAME_IN_BODY
    scan = rendered.replace(NAME, "")
    assert not BANNED.search(scan), BANNED.search(scan).group(0)
    assert not BANNED_REASONS.search(scan), BANNED_REASONS.search(scan).group(0)
    assert not BANNED_CLAIMS.search(scan), BANNED_CLAIMS.search(scan).group(0)
    for survivor in ("Ashadha", "Dashami", "Ekadashi", "Dwadashi", "Chaturmas", "Devuthani", "Kartika"):
        assert survivor in scan, survivor
        assert not BANNED.search(survivor), survivor


def _check_banned(where):
    # Strip only the two pinned outbound sentences (each carries an anchor tag and the exact name of the page
    # it points at) and the exact festival name; never loosen the regex, and read the Devuthani and Chaturmas
    # sentences UNSTRIPPED.
    template = _template_source()
    assert template.count(_GANGA_SENTENCE) == 1 and template.count(_RB_SENTENCE) == 1
    assert template.count(_GP_SENTENCE) == 1
    template_text = _html.unescape(_visible_template_text().replace(_GANGA_SENTENCE, "").replace(_RB_SENTENCE, "")
                                   .replace(_GP_SENTENCE, ""))
    assert template_text.count(NAME) == _NAME_IN_BODY
    template_scan = template_text.replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    scanned = template_scan if where == "template" else registry_scan
    assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
    assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
    assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text, and the names that ARE on the page do not trip.
    for survivor in ("Ashadha", "Dashami", "Ekadashi", "Dwadashi", "Chaturmas", "Devuthani", "Kartika"):
        assert not BANNED.search(survivor), survivor
    assert BANNED.search("Ganga Dussehra") and BANNED.search("the Smarta view") and BANNED.search("Hari Shayani")
    assert BANNED.search("a muhurat for the puja") and BANNED.search("madhyahna") and BANNED.search("the parana")
    assert BANNED.search("a fast is kept") and BANNED.search("the Pandharpur wari") and BANNED.search("12:09")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED.search("the Ekadashi closes") and BANNED.search("traditionally") and BANNED.search("Tulsi")


def test_de_registry_copy_the_auditor_ruled_out_is_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "devshayani-ekadashi")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for banned in ("yoganidra", "Hari Shayani", "chaturmasya", "monsoon timing", "ocean of milk", "shesha",
                   "yogic sleep", "closed season", "four months", "four lunar months"):
        assert banned.lower() not in page, banned
    for field in (row.note_en, row.significance, row.observance):
        for sentence in re.split(r"(?<=[.;—])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_de_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_de_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Devshayani Ekadashi 2027" in r.text


def test_de_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles; the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    # The fourth card is the inbound edge for devuthani-ekadashi-2027 (#2048 slice 35), added in the registry, not the template.
    assert a.related == ("ganga-dussehra-2027", "vivah-muhurat-2027", "griha-pravesh-muhurat-2026-2027", "devuthani-ekadashi-2027")
    assert "14 July" in a.seo_title and "14 July" in a.seo_description
    assert a.last_updated == "2026-12"


def test_de_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert len(faqs) == 4
    assert _day(_de()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"] and "Ashadha, Shukla Ekadashi" in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_de().strftime("%A") + ".")
    start, end = _de_bounds()
    assert (f"begins just after noon on {start:%A} and ends in the early afternoon on {end:%A} "
            f"(computed here, not taken from Drik Panchang)") in faqs[1]["a"]
    assert f"running at {_de():%A}'s sunrise, and at neither {_de() - timedelta(days=1):%A}'s nor " \
           f"{_de() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    dwadashi = faqs[2]
    assert dwadashi["q"] == f"Does the Dwadashi touch {(_de() + timedelta(days=1)):%A}?"
    assert f"running at {(_de() + timedelta(days=1)):%A}'s sunrise" in dwadashi["a"]
    assert "Dwadashi, the twelfth tithi" in dwadashi["a"]
    last = faqs[3]
    assert last["q"] == "What does this page not give?"
    assert last["a"].startswith("It gives no clock time, no time window for any rite")
    assert "this site has not found a rule in the books it holds" in last["a"]
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert not re.search(r"\b13 July|\bJuly 13|\b119\b|November", both)
        assert "2026" not in both and "2028" not in both
        assert not re.search(r"smarta|vaishnava|pandharpur|prabodhini|monsoon|sleep|wedding|vivah|parana|\bfast\b",
                             both, re.IGNORECASE)
    # Textually distinct from every other article's FAQ answers (five earlier entries share one tail).
    from astro_ai.learn_registry import ARTICLES

    earlier = {f["a"] for art in ARTICLES if art.slug != SLUG for f in art.faqs}
    assert not ({f["a"] for f in faqs} & earlier)
    assert len({f["a"] for f in faqs}) == len(faqs)
    assert not any(f["a"].endswith("is the reference for yours.") and "time window for any rite" in f["a"] for f in faqs)


def test_de_page_links_the_hub_the_panchang_and_ganga_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/ganga-dussehra-2027/", "/learn/raksha-bandhan-2027/",
                 "/learn/guru-purnima-2027/"):
        assert f'href="{href}"' in html
    # The outbound links are on dateless words, each pinned once in the source.
    assert _template_source().count(_GANGA_SENTENCE) == 1
    assert not re.search(r"\d", _GANGA_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_RB_SENTENCE) == 1
    assert not re.search(r"\d", _RB_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_GP_SENTENCE) == 1
    assert not re.search(r"\d", _GP_SENTENCE.replace("2027", "").replace("-", ""))
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/ganga-dussehra-2027/", "/learn/raksha-bandhan-2027/",
        "/learn/guru-purnima-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha", "griha"):
        assert word not in lowered, word


def test_de_ganga_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "ganga-dussehra-2027.html").read_text(encoding="utf-8")
    assert src.count(_GANGA_INBOUND) == 1
    assert not re.search(r"\d{1,2} (June|July)", _GANGA_INBOUND)
    assert not re.search(r"\d", _GANGA_INBOUND.replace("2027", "").replace("-", ""))
    assert "nirjala" not in _GANGA_INBOUND.lower()
    # The Ganga page names Nirjala Ekadashi exactly once in its visible text, in its own pinned sentence: this
    # link adds none.
    visible = re.sub(r"\{#.*?#\}", "", src, flags=re.S)
    assert visible.lower().count("nirjala") == 1


def test_de_vivah_page_links_the_festival_name_in_its_chaturmas_list_and_keeps_its_wording():
    src = (_TEMPLATES / "vivah-muhurat-2027.html").read_text(encoding="utf-8")
    anchored = '<strong><a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi</a></strong> — Wednesday, Jul 14, 2027 — Chaturmas opens.'
    assert src.count(anchored) == 1
    assert src.count('href="/learn/devshayani-ekadashi-2027/"') == 1


def test_de_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    # Abstract only: no text element, no moon, no figure, no Vishnu, serpent, sleep, monsoon or months imagery.
    assert "<text" not in svg and "<image" not in svg
    assert 'id="title-de27"' in svg and "-de27" in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("moon", "vishnu", "serpent", "snake", "shesha", "monsoon", "sleep", "cloud", "rain", "months"):
        assert word not in visible, word
    assert hero in _page(client)


def test_de_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "devshayani-ekadashi")
    assert learn_article_for(row).slug == SLUG
    # The Devuthani row has its own slug and must not be linked to this page.
    dev = next(f for f in FESTIVALS if f.slug == "devuthani-ekadashi")
    assert learn_article_for(dev).slug == "devuthani-ekadashi-2027"  # its own page since #2048 slice 35, never this one
    # 12 days ahead, as the earlier slices' card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _de() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_de_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_de_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
