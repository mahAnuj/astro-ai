"""The Agents tab's roster and loop scorecards on /admin/ops, template half (#1133 slice 5).

`tests/test_ops_agents.py` covers the data and `tests/test_ops_agents_route.py` the route. These
render the real page through TestClient with a loop.json whose counts are written out below BY
HAND, and read what a visitor gets: both panels in order after "Agents right now", a roster row
per card, one card per loop with every metric row carrying a definition, an n, a window and
"not measurable per agent", no pooled "all loops" line, a metric the dict calls not measurable
never printed as 0, hostile strings escaped, only three shapes of href, and both h2s on the page
in every state the files can be in. The real committed files are rendered too, as a smoke test.

What these cannot see, and nothing else here does either: the colours, the table's look and
whether 375px has a horizontal page scroll are browser-only. They were looked at in headless
Chromium by hand (light and dark, 375x812 and 1280x800, `scrollWidth <= viewport`) and are in no
gate. `verify_contrast` gate 6 reads only the FIRST <style>; this file stands in for it on the
tab-gated block.
"""
from __future__ import annotations

import html as htmllib
import json
import os
import re
import urllib.request
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_agents, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
TPL = (ROOT / "src/astro_ai/templates/admin_ops.html").read_text()
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "agents"]
REPO = "https://github.com/mahAnuj/astro-ai/"
GEN = "2026-12-12T04:00:00Z"
PD = "not measurable per agent"

CARDS = [
    {"id": "dev-lead", "name": "dev-lead", "group": "build", "state": "idle", "at": None,
     "where": "w", "role": "r", "url": REPO + "actions", "detail": "d"},
    {"id": "qa", "name": "QA", "group": "build", "state": "running", "at": None,
     "where": "w", "role": "r", "url": None, "detail": "d"},
    {"id": "chief", "name": "chief", "group": "decide", "state": "standby", "at": None,
     "where": "w", "role": "r", "url": "javascript:alert(1)", "detail": "d"},
    {"id": "x", "name": "<img src=x onerror=alert(1)>", "group": "Evil Group<b>", "state": "<b>x</b>",
     "at": None, "where": "w", "role": "r", "url": None, "detail": "d"},
]
SNAP = {"ok": True, "live": False, "repo": "mahAnuj/astro-ai", "groups": ["build", "decide"],
        "workflows": [], "counts": {}, "agents": CARDS}


def _row(kind, outcome, i, **extra):
    r = {"run": 9000 + i, "workflow": "agent-work", "started": "2026-12-11T08:00:00Z",
         "conclusion": "success", "minutes": 10.0, "kind": kind, "outcome": outcome,
         "pr": None, "owner_helped": None}
    r.update(extra)
    return r


# Written out by hand. Window 7 days ending 2026-12-12T04:00Z. Ranked: 10 shipped + 2 nothing =
# 12 rows, success 10 of 12 = 83.3%. Issue: 3 rows (n < 10, so "k of n"). QA rounds and PR-fix
# cycles: no row in the window, so every rate is "not measurable" and must never read 0.
# One row with kind "unknown" is in no card.
ROWS = ([_row("ranked", "shipped", i) for i in range(10)] + [_row("ranked", "nothing", 10 + i) for i in range(2)]
        + [_row("issue", "shipped", 20 + i) for i in range(3)] + [_row("unknown", "unknown", 30)])
LOOP = {"generated_at": GEN, "rows": ROWS}
LESSONS = {"window_days": 30, "errors": {"reverts": [], "verify_production_failed": [{"run": 1}]}}


@pytest.fixture(autouse=True)
def _offline(monkeypatch):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: SNAP)
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _serve(tmp_path, monkeypatch, loop="default", lessons="default"):
    """Every real file, with loop.json and lessons.json replaced (None drops, str written as is)."""
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name not in ("loop.json", "lessons.json"):
            (tmp_path / f.name).write_text(f.read_text())
    for name, doc, dflt in (("loop.json", loop, LOOP), ("lessons.json", lessons, LESSONS)):
        doc = dflt if doc == "default" else doc
        if doc is not None:
            (tmp_path / name).write_text(doc if isinstance(doc, str) else json.dumps(doc))
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _get(q: str):
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return TestClient(app).get("/admin/ops" + q, auth=("admin", pw))


def _flat(s: str) -> str:
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))


def _section(text: str, sid: str) -> str:
    a = text.find(f'id="{sid}"')
    assert a > 0, f"{sid} is not on the page"
    return text[a: text.index("\n  </section>", a)]


def _cells(row: str) -> list[str]:
    return [_flat(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]


def _cards(text: str) -> dict[str, list[list[str]]]:
    sc = _section(text, "agent-scorecards")
    out = {}
    for m in re.finditer(r'<section class="sc-loop" id="loop-([a-z-]+)".*?</section>', sc, re.S):
        out[m.group(1)] = [_cells(r) for r in re.findall(r'<tr class="m-[a-z]+">.*?</tr>', m.group(0), re.S)]
    return out


@pytest.fixture
def page(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch)
    r = _get("?tab=agents")
    assert r.status_code == 200
    return r.text


# --- the panels -------------------------------------------------------------------------------

def _h2s(text):
    body = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", text, flags=re.S)
    return [re.sub(r"<span.*", "", m, flags=re.S).strip() for m in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)]


def test_the_two_panels_follow_agents_right_now_in_order(page):
    h = [x for x in _h2s(page) if x != "—"]
    assert h == ["Agents right now", "Agent roster", "Loop scorecards"]
    assert page.index('id="an-h"') < page.index('id="ro-h"') < page.index('id="sc-h"')


def test_the_roster_has_a_row_per_card_and_the_chips_add_up(page):
    ro = _section(page, "agent-roster")
    rows = re.findall(r"<tr><td>.*?</tr>", ro, re.S)
    assert len(rows) == len(CARDS)
    chips = re.findall(r'<a class="win[^"]*"[^>]*>([^<]+)</a>', ro)
    assert chips[0] == f"All: {len(CARDS)}"
    assert sum(int(c.rsplit(": ", 1)[1]) for c in chips[1:]) == len(CARDS)
    assert [c.split(":")[0] for c in chips[1:]] == ["build", "decide", "other"]     # only groups present
    assert 'aria-current="true"' in ro and ro.count('aria-current="true"') == 1


def test_a_state_is_a_word_beside_the_dot_never_colour_alone(page):
    ro = _section(page, "agent-roster")
    words = re.findall(r'<span class="rs-s ([a-z]+)"><i aria-hidden="true"></i>([a-z]+)</span>', ro)
    assert [w for _, w in words] == ["idle", "running", "standby", "unavailable"]
    assert all(cls == word for cls, word in words)


def test_a_group_filter_keeps_the_window_and_lists_only_that_group(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch)
    ro = _section(_get("?tab=agents&grp=build&window=30").text, "agent-roster")
    assert len(re.findall(r"<tr><td>", ro)) == 2
    assert "window=30&amp;grp=decide" in ro


# --- the scorecards ---------------------------------------------------------------------------

def test_one_card_per_loop_in_order_with_the_hand_computed_numbers(page):
    cards = _cards(page)
    assert list(cards) == ["ranked", "issue", "qa-round", "fix-pr"]
    by = {k: {r[0]: r for r in rows} for k, rows in cards.items()}
    assert by["ranked"]["Task success"][1] == "83.3%"          # 10 of 12
    assert by["ranked"]["Task success"][2].startswith("10 of 12")
    assert by["issue"]["Task success"][1] == "3 of 3"          # n < 10: a count, not a rate
    assert "n < 10" in by["issue"]["Task success"][2]
    assert by["ranked"]["Task success"][1] != by["issue"]["Task success"][1]


def test_every_metric_row_has_a_definition_an_n_a_window_and_per_agent(page):
    for kind, rows in _cards(page).items():
        assert len(rows) == 8, kind
        for r in rows:
            assert len(r) == 6, (kind, r)
            label, value, n, window, definition, per = r
            assert value and n and definition and per == PD, (kind, r)
            assert "last 7 days" in window and "2026-12-12" in window, (kind, r)
            assert len(definition) > 40, (kind, r)


def test_the_roster_and_scorecard_tables_are_not_dot_loops(page):
    """`.loops th` (plus the !important label rule) forces an uppercase 12px dim style onto every th,
    so a metric name would read "TASK SUCCESS". These tables must carry `as-t` and never `loops`."""
    tables = re.findall(r'<table class="([^"]*)"', _section(page, "agent-roster") + _section(page, "agent-scorecards"))
    assert len(tables) == 1 + 4                      # the roster, then one scorecard per loop
    for cls in tables:
        assert "as-t" in cls.split() and "loops" not in cls.split(), cls


def test_the_header_names_the_six_columns(page):
    sc = _section(page, "agent-scorecards")
    head = re.search(r"<thead>(.*?)</thead>", sc, re.S).group(1)
    assert _cells(head) == ["Metric", "Value", "n", "Window", "Definition", "Per agent"]


def test_no_pooled_all_loops_line(page):
    sc = _flat(_section(page, "agent-scorecards"))
    assert not re.search(r"\ball loops\b|\boverall\b|\btotal\b", sc, re.I)
    assert len(re.findall(r'<section class="sc-loop"', _section(page, "agent-scorecards"))) == 4


def test_a_not_measurable_metric_is_never_printed_as_zero(page):
    sc = _section(page, "agent-scorecards")
    qa = _cards(page)["qa-round"]
    # the dict says nm (no rows) for the QA card's success, failure, minutes and cost
    for r in qa:
        if r[0] in ("Task success", "Failure rate", "Median minutes", "Cost per successful task", "Retry rate"):
            assert r[1] == "not measurable", r
            assert not re.fullmatch(r"0(\.0)?%?|0 of 0", r[1])
    nm_rows = re.findall(r'<tr class="m-nm">.*?</tr>', sc, re.S)
    assert nm_rows
    for row in nm_rows:
        assert _cells(row)[1] == "not measurable"


def test_the_unclassified_row_is_counted_in_one_sentence_and_in_no_card(page):
    sc = _flat(_section(page, "agent-scorecards"))
    assert "1 cycle carries no recorded kind and is in none of the cards." in sc
    # the cards' own n (12 + 3 + 0 + 0) plus the unclassified one is every row in the window
    ns = [int(n) for n in re.findall(r'class="lbl">(\d+) in the window', _section(page, "agent-scorecards"))]
    assert ns == [12, 3, 0, 0] and sum(ns) + 1 == len(ROWS)


def test_the_repo_wide_line_is_labelled_and_the_billing_note_says_list_price(page):
    sc = _flat(_section(page, "agent-scorecards"))
    assert "Repo-wide, not attributable to a loop: 0 reverts; 1 failed verify-production run" in sc
    assert "flat $100/month" in sc and "list price" in sc
    for src in ops_agents.SOURCES:
        assert src in sc


def test_no_good_or_bad_word_or_status_colour_on_a_metric(page):
    sc = _section(page, "agent-scorecards")
    assert not re.search(r"\b(healthy|good|bad|excellent|poor|on target)\b", _flat(sc), re.I)
    assert not re.search(r'class="[^"]*\b(good|bad|failed|shipped)\b', sc)


# --- links, escaping, markup -----------------------------------------------------------------

def test_every_href_is_a_repo_link_or_an_agents_tab_query_and_none_is_empty(page):
    for sid in ("agent-roster", "agent-scorecards"):
        sec = _section(page, sid)
        hrefs = [htmllib.unescape(h) for h in re.findall(r'href="([^"]*)"', sec)]
        assert hrefs
        for h in hrefs:
            assert h.startswith(REPO) or re.fullmatch(r"\?tab=agents&window=\d+(&grp=[a-z]+)?", h), h
        assert 'href=""' not in sec and "javascript:" not in sec


def test_hostile_file_strings_are_escaped_and_never_become_a_class_or_a_link(page):
    ro = _section(page, "agent-roster")
    assert "<img" not in ro and "&lt;img src=x onerror=alert(1)&gt;" in ro
    assert "<b>" not in ro
    assert 'class="rs-s unavailable"' in ro                  # an unknown state is a closed word
    assert "Evil Group" not in ro and ">other<" in ro        # an unknown group is "other"


def test_nothing_from_a_file_is_marked_safe_in_the_new_block():
    a = TPL.index('id="agent-roster"')
    b = TPL.index("{% if tab == 'overview' %}", a)
    assert "|safe" not in TPL[a:b] and "| safe" not in TPL[a:b]
    assert "{% autoescape false" not in TPL[a:b]


# --- the second <style> block -----------------------------------------------------------------

def _agents_style(text: str) -> str:
    return re.findall(r"<style>(.*?)</style>", text, re.S)[-1]


def test_the_agents_style_block_is_tokens_only_and_every_token_is_defined(page):
    css = _agents_style(page)
    assert ".rs-s" in css and ".sc-t" in css
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", css), "a literal colour"
    first = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    defined = set(re.findall(r"(--[a-z0-9-]+)\s*:", first))
    used = set(re.findall(r"var\((--[a-z0-9-]+)", css))
    assert used and not (used - defined), f"undefined tokens: {sorted(used - defined)}"
    assert "@import" not in css and "url(" not in css


@pytest.mark.parametrize("tab", OTHER)
def test_the_agents_style_and_panels_are_on_no_other_tab(tab):
    t = _get(f"?tab={tab}").text
    assert ".rs-s" not in t and ".sc-t" not in t
    assert 'id="agent-roster"' not in t and 'id="agent-scorecards"' not in t


# --- every state the files can be in -----------------------------------------------------------

STATES = {"absent": None, "list": "[1]", "empty": "{}", "string": '"x"',
          "rows-not-a-list": '{"generated_at": "2026-12-12T04:00:00Z", "rows": 5}',
          "no-time": '{"rows": []}', "bad-time": '{"generated_at": "soon", "rows": []}'}


@pytest.mark.parametrize("kind", list(STATES))
def test_every_state_renders_both_h2s_with_words_and_no_table(tmp_path, monkeypatch, kind):
    _serve(tmp_path, monkeypatch, loop=STATES[kind], lessons=STATES[kind])
    r = _get("?tab=agents")
    assert r.status_code == 200
    assert [x for x in _h2s(r.text) if x != "—"] == ["Agents right now", "Agent roster", "Loop scorecards"]
    sc = _section(r.text, "agent-scorecards")
    assert "unavailable, not zero" in _flat(sc)
    assert "<table" not in sc and "sc-loop" not in sc
    assert len(re.findall(r"<tr><td>", _section(r.text, "agent-roster"))) == len(CARDS)   # the roster survives


def test_with_no_agent_cards_the_roster_says_so_and_the_scorecards_still_render(tmp_path, monkeypatch):
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: {"ok": False, "agents": []})
    _serve(tmp_path, monkeypatch)
    r = _get("?tab=agents")
    assert r.status_code == 200
    assert "No rows are shown, not zero" in _flat(_section(r.text, "agent-roster"))
    assert len(_cards(r.text)) == 4


def test_the_real_committed_files_render_four_cards(monkeypatch):
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(ROOT / "measurements"))
    ops_data._cache.clear()
    r = _get("?tab=agents&window=30")
    assert r.status_code == 200
    cards = _cards(r.text)
    assert list(cards) == ["ranked", "issue", "qa-round", "fix-pr"]
    assert all(len(rows) == 8 and all(c[5] == PD for c in rows) for rows in cards.values())


def test_the_tab_makes_no_network_call(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch)
    calls = []

    def boom(*a, **k):
        calls.append(a)
        raise OSError("no network")
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    assert _get("?tab=agents").status_code == 200
    assert calls == []


# --- bytes ---------------------------------------------------------------------------------------

def test_the_tab_costs_at_most_25kb_and_stays_under_the_overview_ceiling(monkeypatch):
    """Growth is measured against the same tab with `ops_agents.build` returning its unavailable
    dict (both h2s and one sentence each), so it is the cost of the scorecards and the roster."""
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(ROOT / "measurements"))
    ops_data._cache.clear(); ops_data._app_cache.clear()
    with_cards = len(_get("?tab=agents").content)
    real = ops_agents.build
    monkeypatch.setattr(ops_agents, "build", lambda *a, **k: ops_agents._blank("unavailable", "stubbed"))
    ops_data._cache.clear(); ops_data._app_cache.clear()
    bare = len(_get("?tab=agents").content)
    monkeypatch.setattr(ops_agents, "build", real)
    assert with_cards <= bare + 25_000, (with_cards, bare)
    assert with_cards <= ops_tabs.OVERVIEW_MAX_BYTES
