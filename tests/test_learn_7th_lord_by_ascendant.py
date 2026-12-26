"""#2191: /learn/7th-lord-placement-marriage-guide/ answers "which planet is my 7th lord" for each rising sign.

The twelve-row table is static markup and pure sign lordship: the 7th house is the sign six on from the
Ascendant, and its ruler is that sign's lord (knowledge/rashis.md:78-91). It adds no placement reading.

* ORACLE: each row's 7th-sign and lord cells are recomputed here from `chart.RASHIS` and
  `chart.RASHI_LORDS` (index (i+6) % 12), so editing one cell turns this red.
* TYPED: five rows are typed by hand below, so a wrong entry shared by chart.py and the page cannot
  satisfy both.
* STRUCTURE: one heading in the right place, one scroller, twelve sticky opaque row headers, no
  `font-bold`, no attribution wording (test_learn_7th_lord_claims.py bans it on this page), no nodes.
* #2220 SATURN BLOCK: a callout between the table and "Reading order" names Saturn as 7th lord for Cancer
  and Leo rising and links to the 7th-lord-in-12th-house section; sign lordship only, no outcome words.

What this does NOT catch: it reads markup, not pixels. The table uses the same classes as the Sade Sati
dates table; a 375px screenshot is the visual check.
"""
from __future__ import annotations

import re

from astro_ai import chart

SLUG = "7th-lord-placement-marriage-guide"
SECTION_H2 = "Your 7th lord by Ascendant"
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
         "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]


def _article(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    html = r.text
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _section(client) -> str:
    art = _article(client)
    i = art.index(f">{SECTION_H2}</h2>")
    # Ends at the table, not the next <h2>: the two callouts between them are older text that says
    # "classical", and this test is about what #2191 added.
    return art[i: art.index("</table>", i)]


def _rows(client) -> list[tuple[str, str, str]]:
    out = []
    for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", _section(client), re.S):
        th = re.search(r'<th scope="row"[^>]*>(.*?)</th>', tr, re.S)
        if not th:
            continue
        cells = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()
                 for x in re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)]
        assert len(cells) == 2, (th.group(1), cells)
        out.append((re.sub(r"<[^>]+>", "", th.group(1)).strip(), cells[0], cells[1]))
    return out


def _name(rashi: str) -> str:
    return rashi.split(" (")[0]


# ----------------------------------------------------------------------------- oracle

def test_twelve_rows_in_zodiac_order(client):
    assert [r[0] for r in _rows(client)] == SIGNS


def test_every_row_is_the_opposite_sign_and_its_lord(client):
    for i, (asc, seventh, lord) in enumerate(_rows(client)):
        j = (i + 6) % 12
        assert seventh == _name(chart.RASHIS[j]), (asc, seventh, _name(chart.RASHIS[j]))
        assert lord == chart.RASHI_LORDS[j], (asc, lord, chart.RASHI_LORDS[j])


# ----------------------------------------------------------------------------- typed, independent

def test_five_rows_typed_independently(client):
    got = {asc: lord for asc, _s, lord in _rows(client)}
    assert got["Aries"] == "Venus"
    assert got["Taurus"] == "Mars"
    assert got["Gemini"] == "Jupiter"
    assert got["Leo"] == "Saturn"
    assert got["Capricorn"] == "Moon"


def test_the_lead_works_the_leo_example(client):
    sec = re.sub(r"\s+", " ", _section(client))
    assert "For Leo rising, the 7th house is Aquarius, so the 7th lord is Saturn." in sec


# ----------------------------------------------------------------------------- structure

def test_the_h2_appears_once_between_the_definition_and_the_first_house(client):
    art = _article(client)
    h2 = rf"<h2[^>]*>{re.escape(SECTION_H2)}</h2>"
    assert len(re.findall(h2, art)) == 1
    a = art.index('<h2>What is the "7th lord"')
    b = re.search(h2, art).start()
    c_ = art.index("<h2>7th lord in the 1st house</h2>")
    assert a < b < c_


def test_one_scroller_and_twelve_sticky_opaque_row_headers(client):
    sec = _section(client)
    assert sec.count('<div class="overflow-x-auto"') == 1
    heads = re.findall(r'<th scope="(col|row)" class="([^"]*)"', sec)
    rows = [cl for s, cl in heads if s == "row"]
    cols = [cl for s, cl in heads if s == "col"]
    assert len(rows) == 12 and len(cols) == 3, (len(rows), len(cols))
    for cl in rows:
        assert "sticky left-0 bg-bhagya-cream" in cl
    assert "sticky left-0 bg-bhagya-cream" in cols[0]
    assert "font-bold" not in sec


def test_the_section_is_lordship_only_with_no_attribution_or_nodes(client):
    sec = _section(client).lower()
    # every phrase test_learn_7th_lord_claims.py bans contains "classical"; one stem covers them all
    assert "classical" not in sec
    for node in ("rahu", "ketu"):
        assert node not in sec, node


# ----------------------------------------------------------------------------- #2220 Saturn block

BLOCK_LABEL = "Saturn as your 7th lord"
TWELFTH_H2 = "<h2>7th lord in the 12th house: spouse, foreign residence and expenditure</h2>"
ANCHOR = 'id="7th-lord-in-12th-house"'


def _block(client) -> str:
    art = _article(client)
    i = art.index("</table>")
    return art[i: art.index(">Reading order<", i)]


def _text(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def test_saturn_block_sits_between_the_table_and_reading_order(client):
    art = _article(client)
    assert art.count(BLOCK_LABEL) == 1
    assert art.index("</table>") < art.index(BLOCK_LABEL) < art.index(">Reading order<")


def test_saturn_block_names_both_ascendants_and_signs(client):
    txt = _text(_block(client))
    assert "Saturn is the 7th lord for Cancer rising (7th house Capricorn)" in txt
    assert "Leo rising (7th house Aquarius)" in txt
    assert "12th" in txt


def test_saturn_block_links_to_the_twelfth_house_section(client):
    art = _article(client)
    assert 'href="#7th-lord-in-12th-house"' in _block(client)
    assert art.count(ANCHOR) == 1
    assert art.count(TWELFTH_H2) == 1
    a = art.index(ANCHOR)
    end = art.index(">", a) + 1
    end = art.index("</div>", end) + len("</div>")
    assert art.index(TWELFTH_H2) > a
    assert art[end: art.index(TWELFTH_H2)].strip() == ""


def test_saturn_block_has_no_attribution_outcome_or_nodes(client):
    blk = _block(client)
    # the block is the slice from </table> to the Reading-order label; start it at its own label
    blk = blk[blk.index(BLOCK_LABEL):]
    low = _text(blk).lower()
    for w in ("classical", "rahu", "ketu"):
        assert w not in low, w
    banned = ("delay", "denial", "late", "divorce", "separation", "karmic", "hardship", "foreign",
              "abroad", "spouse", "profession", "meeting", "strong", "weak", "malefic")
    for w in banned:
        assert not re.search(rf"\b{w}\b", low), w
    assert "font-bold" not in blk
