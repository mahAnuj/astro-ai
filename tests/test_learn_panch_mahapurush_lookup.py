"""#2217: /learn/panch-mahapurush-yoga/ answers "which planet forms which of the five yogas" in a lookup table.

The table is static markup restating the page's own five "Rule:" lines (knowledge/yogas.md section 5).

* ORACLE: each row's signs are compared with `chart._PMP_QUALIFYING_SIGNS`, and the sentence's houses
  with `chart._KENDRA_HOUSES`, so editing one cell turns this red.
* TYPED: three rows are typed by hand below, so a wrong entry shared by chart.py and the page cannot
  satisfy both.
* STRUCTURE: one heading in the right place, one scroller, five sticky opaque row headers, no
  `font-bold`, Sasa and Shasha named, no nodes, no ranking words.

What this does NOT catch: it reads markup, not pixels; a 375px screenshot is the visual check.
"""
from __future__ import annotations

import re

from astro_ai import chart

SLUG = "panch-mahapurush-yoga"
SECTION_H2 = "Which planet forms which of the five yogas?"
YOGA_PLANET = {"Ruchaka": "Mars", "Bhadra": "Mercury", "Hamsa": "Jupiter",
               "Malavya": "Venus", "Sasa": "Saturn"}


def _article(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    html = r.text
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _section(client) -> str:
    art = _article(client)
    i = art.index(f">{SECTION_H2}</h2>")
    return art[i: art.index("</table>", i)]


def _rows(client) -> list[tuple[str, str, set[str]]]:
    out = []
    for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>", _section(client), re.S):
        th = re.search(r'<th scope="row"[^>]*>(.*?)</th>', tr, re.S)
        if not th:
            continue
        cells = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()
                 for x in re.findall(r"<td\b[^>]*>(.*?)</td>", tr, re.S)]
        assert len(cells) == 2, (th.group(1), cells)
        out.append((th.group(1).strip(), cells[0], {x.strip() for x in cells[1].split(",")}))
    return out


# ----------------------------------------------------------------------------- oracle

def test_five_rows_in_order_each_planet_with_its_chart_py_signs(client):
    rows = _rows(client)
    assert [r[0] for r in rows] == list(YOGA_PLANET)
    for yoga, planet, signs in rows:
        assert planet == YOGA_PLANET[yoga], (yoga, planet)
        assert signs == chart._PMP_QUALIFYING_SIGNS[planet], (yoga, signs)


def test_the_sentence_names_exactly_the_kendra_houses(client):
    sec = re.sub(r"\s+", " ", _section(client))
    m = re.search(r"in the (\d+)st, (\d+)th, (\d+)th or (\d+)th house", sec)
    assert m, sec
    assert {int(x) for x in m.groups()} == set(chart._KENDRA_HOUSES)


# ----------------------------------------------------------------------------- typed, independent

def test_three_rows_typed_independently(client):
    got = {y: (p, s) for y, p, s in _rows(client)}
    assert got["Ruchaka"] == ("Mars", {"Aries", "Scorpio", "Capricorn"})
    assert got["Hamsa"] == ("Jupiter", {"Sagittarius", "Pisces", "Cancer"})
    assert got["Sasa"] == ("Saturn", {"Capricorn", "Aquarius", "Libra"})


# ----------------------------------------------------------------------------- structure

def test_the_h2_appears_once_after_the_in_short_label_and_before_the_meaning_h2(client):
    art = _article(client)
    assert art.count(f"<h2>{SECTION_H2}</h2>") == 1
    a = art.index("In short</div>")
    b = art.index(f"<h2>{SECTION_H2}</h2>")
    c_ = art.index('<h2>What "Panch Mahapurush" means</h2>')
    assert a < b < c_


def test_one_scroller_and_five_sticky_opaque_row_headers(client):
    sec = _section(client)
    assert sec.count('<div class="overflow-x-auto"') == 1
    heads = re.findall(r'<th scope="(col|row)" class="([^"]*)"', sec)
    rows = [cl for s, cl in heads if s == "row"]
    cols = [cl for s, cl in heads if s == "col"]
    assert len(rows) == 5 and len(cols) == 3, (len(rows), len(cols))
    for cl in rows:
        assert "sticky left-0 bg-bhagya-cream" in cl
    assert "sticky left-0 bg-bhagya-cream" in cols[0]
    assert "font-bold" not in sec


def test_sasa_is_named_with_its_other_spelling_and_nothing_is_ranked_or_a_node(client):
    sec = _section(client)
    assert "Sasa" in sec and "Shasha" in sec
    low = sec.lower()
    for word in ("rahu", "ketu", "best", "strongest", "most powerful"):
        assert word not in low, word
