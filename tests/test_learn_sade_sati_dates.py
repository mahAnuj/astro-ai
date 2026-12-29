"""#2176: /learn/sade-sati/ answers "when does Sade Sati start and end for my Moon sign".

The table of twelve signs is static markup (no render-time ephemeris: ~25k calls per cold render and a
second source of dates beside the one this file checks). This test is what makes a static table safe:

* ORACLE: every one of the 48 date cells (and the Aries sentence in the lead) is recomputed here from
  `chart._sid_calc_ut` (Lahiri sidereal, the engine every other page uses): a daily scan of Saturn's
  sign 2015-2080, a 14-step bisection per change, windows merged across retrograde re-entries (gaps
  under 500 days), converted to IST. Per Moon sign: the first window that ends on or after AS_OF, and
  the window after it. Editing one cell turns this red.
* TYPED: published ingresses typed here by hand (the issue's own figures), so a bug shared by the oracle
  and the page cannot satisfy both.
* STRUCTURE: one scroller, a phone-only swipe cue, twelve sticky opaque row headers, the lead's
  method words, and no unsourced phase names (SOURCES.md:530 records Arambha/Madhya/Uttara as unsourced).

Refresh duty: the table says "as of 24 December 2026" and the date is pinned here as AS_OF. After
2028-02-23 (Aquarius ends) the Aquarius row is a past window with a correct "next starts" column, so
nothing becomes false; refresh the table, the lead, AS_OF and the registry note together. There is no
wall-clock test on purpose (it would redden every unrelated PR on that day).

What this does NOT catch: it reads markup, not pixels. The 375px look is the same markup as the
rashifal-2027 table, pinned by test_rashifal_2027_mobile_table.py; a phone screenshot is the visual check.
"""
from __future__ import annotations

import re
from datetime import date, datetime, timedelta, timezone

import pytest
import swisseph as swe

from astro_ai import chart as c

AS_OF = date(2026, 12, 24)
IST = timezone(timedelta(hours=5, minutes=30))
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
         "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
SCAN_FROM, SCAN_TO = 2015, 2080
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
LONG_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"]


def fmt(d: date) -> str:
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def fmt_long(d: date) -> str:
    return f"{d.day} {LONG_MONTHS[d.month - 1]} {d.year}"


def _saturn_sign(dt: datetime) -> int:
    jd = swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute / 60 + dt.second / 3600)
    pos, _ = c._sid_calc_ut(jd, swe.SATURN)
    return int(float(pos[0]) // 30)


def _ingresses() -> list[tuple[datetime, int, int]]:
    t = datetime(SCAN_FROM, 1, 1, tzinfo=timezone.utc)
    end = datetime(SCAN_TO, 1, 1, tzinfo=timezone.utc)
    prev = _saturn_sign(t)
    out = []
    while t < end:
        n = t + timedelta(days=1)
        s = _saturn_sign(n)
        if s != prev:
            lo, hi = t, n
            for _ in range(14):
                mid = lo + (hi - lo) / 2
                if _saturn_sign(mid) == prev:
                    lo = mid
                else:
                    hi = mid
            out.append((hi, prev, s))
            prev = s
        t = n
    return out


def _windows(moon: int, ing, first_sign: int):
    """Sade Sati windows [start, end, [(entry time, sign), ...]] for a Moon sign, retrograde-merged."""
    houses = {(moon - 1) % 12, moon, (moon + 1) % 12}
    t0 = datetime(SCAN_FROM, 1, 1, tzinfo=timezone.utc)
    cur, cur_t, seg = first_sign, t0, []
    for t, _a, b in ing + [(datetime(SCAN_TO, 1, 1, tzinfo=timezone.utc), None, None)]:
        if cur in houses:
            seg.append((cur_t, t, cur))
        cur, cur_t = b, t
    merged: list[list] = []
    for s, e, sg in seg:
        if merged and s - merged[-1][1] < timedelta(days=500):
            merged[-1][1] = e
            merged[-1][2].append((s, sg))
        else:
            merged.append([s, e, [(s, sg)]])
    return merged


def _ist(dt: datetime) -> date:
    return dt.astimezone(IST).date()


@pytest.fixture(scope="module")
def oracle():
    """{sign: (start, enters Moon sign, end, next start)} as dates; one scan for the whole module."""
    ing = _ingresses()
    first = _saturn_sign(datetime(SCAN_FROM, 1, 1, tzinfo=timezone.utc))
    as_of = datetime(AS_OF.year, AS_OF.month, AS_OF.day, tzinfo=IST)
    rows = {}
    for m, name in enumerate(SIGNS):
        w = [x for x in _windows(m, ing, first) if x[1] >= as_of]
        cur, nxt = w[0], w[1]
        peak = [s for s, sg in cur[2] if sg == m][0]
        rows[name] = (_ist(cur[0]), _ist(peak), _ist(cur[1]), _ist(nxt[0]))
    return rows


# ----------------------------------------------------------------------------- page reading

SECTION_H2 = "Sade Sati dates by Moon sign"


def _article(client) -> str:
    r = client.get("/learn/sade-sati/")
    assert r.status_code == 200
    html = r.text
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _section(client) -> str:
    art = _article(client)
    i = art.index(f">{SECTION_H2}</h2>")
    j = art.index("<h2", i)
    return art[i:j]


def _page_rows(client) -> dict[str, list[str]]:
    sec = _section(client)
    out = {}
    for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", sec, re.S):
        th = re.search(r'<th scope="row"[^>]*>\s*([A-Za-z]+)', tr)
        if not th:
            continue
        cells = re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)
        out[th.group(1)] = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip() for x in cells]
    return out


def _dates_in(text: str) -> list[str]:
    return re.findall(r"\d{1,2} [A-Z][a-z]{2} \d{4}", text)


# ----------------------------------------------------------------------------- oracle

def test_every_one_of_the_48_cells_is_what_the_ephemeris_gives(client, oracle):
    rows = _page_rows(client)
    assert list(rows) == SIGNS, "twelve rows in zodiac order"
    for name in SIGNS:
        start, enters, end, nxt = oracle[name]
        cells = rows[name]
        assert len(cells) == 4, (name, cells)
        for col, want in zip(cells, (start, enters, end, nxt)):
            assert _dates_in(col) == [fmt(want)], (name, col, fmt(want))


def test_the_three_signs_already_in_sade_sati_say_so_and_keep_the_date(client, oracle):
    rows = _page_rows(client)
    under_way = [n for n in SIGNS if oracle[n][0] <= AS_OF]
    assert under_way == ["Aries", "Aquarius", "Pisces"], under_way
    for name in SIGNS:
        first = rows[name][0]
        if name in under_way:
            assert "under way" in first and fmt(oracle[name][0]) in first, (name, first)
        else:
            assert "under way" not in first, (name, first)


def test_the_lead_sentence_is_the_aries_row_in_words(client, oracle):
    start, enters, end, nxt = oracle["Aries"]
    sec = _section(client)
    want = (f"Sade Sati start and end date by Moon sign: for Aries Moon, it began {fmt_long(start)}, "
            f"Saturn enters Aries on {fmt_long(enters)}, it ends {fmt_long(end)}, and the next "
            f"Sade Sati starts {fmt_long(nxt)}.")
    assert want in sec


# ----------------------------------------------------------------------------- typed, independent

# Typed by hand from the issue's published ingress dates (IST, Lahiri), not from the oracle.
def test_published_ingresses_typed_independently(client):
    rows = _page_rows(client)
    assert "3 Jun 2027" in rows["Aries"][1]     # Saturn enters Aries
    assert "8 Aug 2029" in rows["Taurus"][1]    # Saturn enters Taurus
    assert "17 Apr 2030" in rows["Pisces"][2]   # Saturn's final exit from Aries ends Pisces Sade Sati
    assert "31 May 2032" in rows["Gemini"][1]   # Saturn enters Gemini
    assert "31 May 2032" in rows["Aries"][2]    # ... which ends Aries Sade Sati
    assert "23 Feb 2028" in rows["Aquarius"][2]  # Saturn re-enters Aries, the last day of the Aquarius window


# ----------------------------------------------------------------------------- structure

def test_the_h2_sits_after_how_often_and_before_the_phases(client):
    art = _article(client)
    assert art.count(f">{SECTION_H2}</h2>") == 1
    a = art.index("How often does Sade Sati come?")
    b = art.index(f">{SECTION_H2}</h2>")
    c_ = art.index("The three phases")
    assert a < b < c_


def test_one_scroller_one_phone_cue_twelve_sticky_opaque_row_headers(client):
    sec = _section(client)
    assert sec.count('<div class="overflow-x-auto"') == 1
    assert re.search(r'<p class="md:hidden text-base text-bhagya-muted"[^>]*>[^<]+</p>\s*<div class="overflow-x-auto"', sec)
    assert 'style="min-width: 38rem"' in sec
    heads = re.findall(r'<th scope="(col|row)" class="([^"]*)"', sec)
    rows = [cl for s, cl in heads if s == "row"]
    cols = [cl for s, cl in heads if s == "col"]
    assert len(rows) == 12 and len(cols) == 5, (len(rows), len(cols))
    for cl in rows:
        assert "sticky left-0 bg-bhagya-white" in cl
    assert "sticky left-0 bg-bhagya-white" in [cl for s, cl in heads if s == "col"][0]
    # the cue is the section's only phone-only element, and the page has no other one in the article
    assert _article(client).count("md:hidden") == 1


def test_the_lead_names_its_method_and_its_as_of_date(client):
    sec = _section(client)
    lead = re.search(r"<p>(Sade Sati start and end date by Moon sign.*?)</p>", sec, re.S)
    assert lead, "answer-first lead paragraph is missing"
    text = lead.group(1)
    for word in ("Swiss Ephemeris", "Lahiri", "IST", "Panchang", fmt_long(AS_OF)):
        assert word in text, word


def test_the_note_points_at_the_retrograde_paragraph_and_names_no_unsourced_phase(client):
    sec = _section(client)
    assert "retrograde" in sec
    assert "first entry" in sec and "last exit" in sec
    for bad in ("Arambha", "Madhya", "Uttara"):
        assert bad not in sec, bad
    # the paragraph the note points at still exists, with its three dates
    art = _article(client)
    for d in ("3 June 2027", "20 October 2027", "23 February 2028"):
        assert d in art, d


# ----------------------------------------------------------------------------- #2267 "which signs right now"

NOW_H2 = "Which signs have Sade Sati right now?"
DATES_ANCHOR = "sade-sati-dates-by-moon-sign"


def _now_block(client) -> str:
    """The #2267 answer: from its h2 to the next h2 (the body's first one, 'What is Sade Sati?')."""
    art = _article(client)
    i = art.index(f"<h2>{NOW_H2}</h2>")
    return art[i: art.index("<h2", i + 4)]


def test_the_now_h2_appears_once_after_the_tip_and_before_what_is_sade_sati(client):
    art = _article(client)
    assert art.count(f"<h2>{NOW_H2}</h2>") == 1
    tip = art.index("Is Sade Sati active for YOU?")
    now = art.index(f"<h2>{NOW_H2}</h2>")
    what = art.index("<h2>What is Sade Sati?</h2>")
    assert tip < now < what


def test_the_now_block_names_exactly_the_signs_the_oracle_says_are_in_sade_sati(client, oracle):
    block = _now_block(client)
    want = [n for n in SIGNS if oracle[n][0] <= AS_OF]
    assert want == ["Aries", "Aquarius", "Pisces"], want
    named = [n for n in SIGNS if re.search(rf"\b{n}\b", block)]
    # Saturn's own sign (Pisces) is also a Moon sign here, so the set equals the three under way.
    assert sorted(named) == sorted(want), (named, want)


def test_the_now_block_carries_the_oracle_dates_and_the_method(client, oracle):
    block = _now_block(client)
    for want in (fmt_long(oracle["Aries"][0]), fmt_long(oracle["Aquarius"][2]), fmt_long(AS_OF)):
        assert want in block, want
    for word in ("Swiss Ephemeris", "Lahiri", "IST", "Panchang", "12th", "2nd", "Saturn on"):
        assert word in block, word


def test_the_now_block_names_no_unsourced_phase(client):
    block = _now_block(client)
    assert not re.search(r"Rising|Peak|Setting|Arambha|Madhya|Uttara", block)


def test_the_now_block_links_to_the_dates_table_and_the_checker(client):
    block = _now_block(client)
    assert f'href="#{DATES_ANCHOR}"' in block
    assert 'href="/sade-sati-check"' in block
    assert _article(client).count(f'id="{DATES_ANCHOR}"') == 1


def test_the_now_block_promises_nothing(client):
    block = _now_block(client)
    assert not re.search(r"guarantee|always|wealth|health|death|money", block, re.I)
