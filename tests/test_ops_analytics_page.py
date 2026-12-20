"""GET /admin/ops?tab=analytics&sub=..., template half (#1133 slice 7a, step 3).

`tests/test_ops_analytics.py` covers the data and `test_ops_analytics_route.py` the route. These
render the real page against fixture files (OPS_MEASUREMENTS_DIR) and check what a visitor reads:
the chip row, the Organic traffic panel and the Analyst verdicts panel in every state, that the
`ax-` style block is tab-gated and tokens-only, and that the new template blocks type no number,
carry no `|safe` and no script. Nothing here can see a rendered layout: the 375px behaviour is
measured in a browser, not asserted.
"""
from __future__ import annotations

import json
import os
import re
from datetime import date, timedelta
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parents[1]
TPL = (ROOT / "src/astro_ai/templates/admin_ops.html").read_text()
CARDS = {"ok": True, "live": False, "groups": [], "workflows": [], "counts": {}, "agents": []}
OTHER = [k for k, _ in ops_tabs.TABS if k != "analytics"]
FIRST = date(2026, 11, 19)


def _gsc(clicks, skip=()):
    rows = [{"date": (FIRST + timedelta(days=i)).isoformat(), "impressions": 100 + i, "clicks": c}
            for i, c in enumerate(clicks) if i not in skip]
    return {"source": "gsc", "window": [rows[0]["date"], rows[-1]["date"]], "dimension": "date",
            "rows": rows}


def _lessons(outcomes, window_days=30, counts=None):
    return {"generated_at": "2026-12-20T00:19:00Z", "window_days": window_days, "outcomes": outcomes,
            "outcome_counts": counts or {}}


def _o(n, verdict, at="2026-12-10T10:00:00Z", headline=None, url=True):
    return {"number": n, "verdict": verdict, "headline": headline or f"{verdict} on #{n}", "at": at,
            "url": f"https://github.com/mahAnuj/astro-ai/issues/{n}#issuecomment-{n}00" if url else ""}


@pytest.fixture
def render(monkeypatch, tmp_path):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: CARDS)
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)

    def go(q, files=None):
        d = tmp_path / "m"
        d.mkdir(exist_ok=True)
        for f in d.iterdir():
            f.unlink()
        for name, doc in (files or {}).items():
            (d / name).write_text(json.dumps(doc))
        monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(d))
        ops_data._cache.clear()
        ops_data._app_cache.clear()
        r = TestClient(app).get("/admin/ops" + q, auth=("admin", pw))
        ops_data._cache.clear()
        ops_data._app_cache.clear()
        assert r.status_code == 200, r.text[:300]
        return r.text
    return go


def _section(t: str, sid: str) -> str:
    i = t.index(f'id="{sid}"')
    return t[i: t.index("</section>", i)]


def _flat(h: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def _tpl_block(start: str, end: str) -> str:
    i = TPL.index(start)
    return TPL[i: TPL.index(end, i)]


ORGANIC_TPL = _tpl_block("{% set O = analytics.organic %}", "{# ── Google index status")
IMPACT_TPL = _tpl_block("{% set V = analytics.impact %}", "{% if tab == 'analytics' and a_sub == 'cost' %}")


# --- the chip row ------------------------------------------------------------------

@pytest.mark.parametrize("sub", ["overview", "impact", "cost"])
def test_the_chip_row_has_three_links_and_exactly_one_current(render, sub):
    t = render(f"?tab=analytics&sub={sub}")
    row = t[t.index('aria-label="Analytics views"'):]
    row = row[: row.index("</span>")]
    links = re.findall(r"<a [^>]*>[^<]*</a>", row)
    assert [re.sub(r"<[^>]+>", "", a) for a in links] == ["Overview", "Impact", "Cost &amp; Usage"]
    cur = [a for a in links if "aria-current" in a]
    assert len(cur) == 1 and f"sub={sub}" in cur[0]
    assert all("tab=analytics" in a and "window=7" in a for a in links)


def test_the_chip_row_keeps_a_picked_day(render):
    day = date.today().isoformat()
    t = render(f"?tab=analytics&day={day}")
    row = t[t.index('aria-label="Analytics views"'):]
    row = row[: row.index("</span>")]
    assert all(f"day={day}" in a and "window" not in a for a in re.findall(r'href="([^"]+)"', row))


@pytest.mark.parametrize("tab", OTHER)
def test_the_other_six_tabs_carry_no_analytics_markup(render, tab):
    t = render(f"?tab={tab}")
    assert not re.search(r"(?<![\w-])ax-", t) and "Analytics views" not in t


# --- Organic traffic ---------------------------------------------------------------

CLICKS = [8, 11, 9, 7, 20, 14, 9, 14, 12, 9, 17, 19, 21, 18, 9, 10, 5, 8, 12, 17, 21, 13, 15, 16, 14, 18, 20, 21]


def test_the_organic_number_is_the_sum_of_the_last_seven_rows_and_the_table_is_the_series(render):
    t = render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS)})
    sec = _section(t, "organic")
    assert f'<span class="ax-big">{sum(CLICKS[-7:])}</span>' in sec
    assert f"{sum(CLICKS[-7:])} clicks in 7 days" in sec or str(sum(CLICKS[-7:])) in _flat(sec)
    rows = re.findall(r"<tr><td>(\d{4}-\d{2}-\d{2})</td><td>(\d+)</td></tr>", sec)
    assert [int(c) for _, c in rows] == CLICKS and len(rows) == len(CLICKS)
    assert "<svg" in sec and "28 daily rows" in sec and "0 calendar days without a row" in sec
    assert "not attributed to any agent" in sec
    assert "measurements/gsc-daily.json" in sec


@pytest.mark.parametrize("rows", [28, 30])
def test_the_chart_label_names_the_days_the_total_covers(render, rows):
    # The label is derived from the series, so a 30-row file must not still say 28 (#2018).
    t = render("?tab=analytics", {"gsc-daily.json": _gsc([10 + i % 5 for i in range(rows)])})
    sec = _section(t, "organic")
    assert f"Search clicks · daily · {rows}-day total" in sec
    assert "whole span of the file" not in sec
    assert ("30-day total" in sec) == (rows == 30) and ("28-day total" in sec) == (rows == 28)


def test_the_overview_key_metric_and_this_panel_print_the_same_number(render):
    t = render("?tab=overview", {"gsc-daily.json": _gsc(CLICKS)})
    km = _section(t, "key-metrics")
    tile = km[km.index("Organic search clicks"):]
    assert re.search(r'class="num[^"]*">%d<' % sum(CLICKS[-7:]), tile[:3000]), tile[:1200]
    assert f'<span class="ax-big">{sum(CLICKS[-7:])}</span>' in _section(
        render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS)}), "organic")


def test_a_missing_day_is_a_gap_in_the_line_and_is_never_a_zero_row(render):
    t = render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS, skip={3})})
    sec = _section(t, "organic")
    assert "1 calendar day without a row" in sec and "not plotted as 0" in sec
    assert (FIRST + timedelta(days=3)).isoformat() not in sec
    assert not re.search(r"<td>0</td>", sec)


def test_the_headline_gap_blanks_the_number_and_leaves_the_chart(render):
    t = render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS, skip={25})})
    sec = _section(t, "organic")
    assert 'class="ax-big ax-na"' in sec and "No organic figure" in sec
    assert "<svg" in sec


def test_no_gsc_file_keeps_the_heading_and_says_so_in_words_with_no_number(render):
    t = render("?tab=analytics", {})
    sec = _section(t, "organic")
    assert 'id="ox-h"' in sec and "Organic traffic" in sec
    assert 'class="ax-big ax-na"' in sec and "unavailable" in sec
    assert "<svg" not in sec and "No chart" in sec
    assert not re.search(r'class="ax-big">', sec)


# --- Analyst verdicts --------------------------------------------------------------

MIX = ["HIT"] * 2 + ["MISS"] * 3 + ["PENDING"] * 4 + ["MET"] * 2 + ["PARTIAL"]


def _mix():
    return _lessons([_o(100 + i, v, at=f"2026-12-{10 + (i % 9):02d}T10:00:00Z") for i, v in enumerate(MIX)])


def test_every_verdict_word_prints_with_its_number_in_the_fixed_order(render):
    t = render("?tab=analytics&sub=impact", {"lessons.json": _mix()})
    sec = _section(t, "analyst-verdicts")
    chips = re.findall(r"<li><b>(\d+)</b> ([a-z ]+)</li>", sec)
    assert chips == [("2", "hit"), ("1", "partial"), ("3", "miss"), ("0", "inconclusive"),
                     ("4", "pending"), ("0", "unscoreable"), ("0", "provisional"), ("2", "other wording")]
    assert "12 issue(s) with an analyst verdict, last 30 days" in sec
    assert "%" not in _flat(sec)                      # no hit rate, no percentage
    assert "Confidence level: not collected" in sec
    assert "not a measured effect" in sec
    assert "neither a hit nor a miss" in sec


def test_rows_link_the_issue_and_the_comment_and_a_foreign_comment_url_gets_no_link(render):
    doc = _lessons([_o(7, "HIT"), {**_o(8, "MISS"), "url": "https://evil.example/issues/8#issuecomment-1"},
                    {**_o(9, "MISS"), "url": "https://github.com/mahAnuj/astro-ai/issues/10#issuecomment-1"}])
    sec = _section(render("?tab=analytics&sub=impact", {"lessons.json": doc}), "analyst-verdicts")
    assert 'href="https://github.com/mahAnuj/astro-ai/issues/7#issuecomment-700">verdict comment' in sec
    assert "evil.example" not in sec and "issues/10#" not in sec
    assert sec.count("no link") == 2 and ">#8<" not in sec.replace("#8</a>", "") or "#8" in sec


def test_hostile_strings_render_inert(render):
    doc = _lessons([{**_o(5, "HIT"), "headline": "<script>alert(1)</script>",
                     "url": "javascript:alert(1)"}])
    sec = _section(render("?tab=analytics&sub=impact", {"lessons.json": doc}), "analyst-verdicts")
    assert "<script" not in sec and "&lt;script&gt;" in sec and "javascript:" not in sec


def test_the_cap_lists_twenty_five_and_says_how_many_are_not_shown(render):
    doc = _lessons([_o(i + 1, "PENDING", at=f"2026-12-{1 + i % 28:02d}T10:00:00Z") for i in range(60)])
    sec = _section(render("?tab=analytics&sub=impact", {"lessons.json": doc}), "analyst-verdicts")
    assert sec.count("verdict comment") == 25
    assert "35 more not shown, newest 25 listed" in sec
    assert "60 issue(s)" in sec


@pytest.mark.parametrize("files", [{}, {"lessons.json": []}, {"lessons.json": {"outcomes": "x"}}])
def test_an_unreadable_file_says_unavailable_and_prints_no_count(render, files):
    sec = _section(render("?tab=analytics&sub=impact", files), "analyst-verdicts")
    assert "Analyst verdicts unavailable" in sec and "not a count of zero" in sec
    assert "ax-counts" not in sec and "<table" not in sec
    assert "Confidence level: not collected" in sec


def test_an_empty_list_is_a_real_empty_not_unavailable(render):
    sec = _section(render("?tab=analytics&sub=impact", {"lessons.json": _lessons([])}), "analyst-verdicts")
    assert "No analyst verdicts in last 30 days" in sec and "unavailable" not in _flat(sec).split("as of")[0].lower()
    assert re.findall(r"<li><b>(\d+)</b>", sec) == ["0"] * 8


def test_an_unreadable_window_prints_no_made_up_thirty(render):
    sec = _section(render("?tab=analytics&sub=impact", {"lessons.json": _lessons([_o(1, "HIT")], window_days="x")}),
                   "analyst-verdicts")
    assert "window unreadable" in sec and "30 days" not in sec


def test_no_causal_word_on_either_new_panel(render):
    t = render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS)})
    u = render("?tab=analytics&sub=impact", {"lessons.json": _mix()})
    for sec in (_section(t, "organic"), _section(u, "analyst-verdicts")):
        low = _flat(sec).lower()
        for w in ("caused", "because of", "due to", "drove", "boosted", "lifted", "result of"):
            assert w not in low, w


# --- the page's own style block ----------------------------------------------------

def _ax_css(t: str) -> str:
    return next(s for s in re.findall(r"<style>(.*?)</style>", t, re.S) if ".ax-subs{" in s)


def test_the_ax_style_block_is_tab_gated_tokens_only_and_every_token_is_defined(render):
    css = _ax_css(render("?tab=analytics&sub=impact", {"lessons.json": _mix()}))
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(", css)
    root = TPL[TPL.index("<style>"):TPL.index("</style>")]
    defined = set(re.findall(r"(--[\w-]+)\s*:", root))
    used = set(re.findall(r"var\((--[\w-]+)", css))
    assert used and used <= defined, sorted(used - defined)
    assert "transition" not in css and "display:none" not in css
    assert "@media (max-width:" in css                      # the phone rule exists, and wraps
    # the gate is the template's own guard line
    assert "{% if tab == 'analytics' %}<style>\n.ax-subs{" in TPL
    for tab in OTHER:
        assert ".ax-subs{" not in render(f"?tab={tab}")


def test_the_new_blocks_mark_nothing_safe_carry_no_script_and_type_no_number():
    for blk in (ORGANIC_TPL, IMPACT_TPL):
        code = re.sub(r"\{#.*?#\}", "", blk, flags=re.S)
        assert "|safe" not in code and "<script" not in code and "javascript:" not in code
        assert not re.search(r"\b\d+\s*(-|\s)?(day|days|d)\b", code), "a window length is typed"
        assert not re.search(r"(?<![\w.-])(30|7|90|25|14)(?![\w.-])", re.sub(r"\{[{%].*?[}%]\}", "", code)), \
            "a number is typed in the markup"
        assert "|round" not in code and " * " not in code and " / " not in code


def test_the_chart_macros_are_defined_once_above_the_organic_panel():
    assert TPL.count("{% macro chart(") == 1 and TPL.count("{% macro nodata(") == 1
    assert TPL.index("{% macro chart(") < TPL.index('id="organic"') < TPL.index('id="index-status"')


# --- size --------------------------------------------------------------------------

def test_byte_ceilings(render):
    full = render("?tab=analytics", {"gsc-daily.json": _gsc(CLICKS)})
    over = len(full.encode())
    organic = len(_section(full, "organic").encode())
    cost = len(render("?tab=analytics&sub=cost", {}).encode())
    big = _lessons([_o(i + 1, "PENDING", headline="x" * 400) for i in range(100_000)])
    imp = len(render("?tab=analytics&sub=impact", {"lessons.json": big}).encode())
    assert organic <= 16_000, organic      # 28 bands and 28 table rows; the whole-page delta is measured separately
    assert cost < over
    assert imp < ops_tabs.OVERVIEW_MAX_BYTES, imp
