"""GET /admin/ops?tab=analytics&sub=cost, template half (#1133 slice 7b): the Claude plan quota and
App LLM usage panels as a visitor reads them. The data half is `tests/test_ops_cost_usage.py`.

The page renders from fixture files (OPS_MEASUREMENTS_DIR) or, with no `files` argument, from the
committed `measurements/` directory. Nothing here can see a rendered layout: the 375px behaviour
is measured in a browser, not asserted; the table sits in `.tscroll` like the Impact table.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parents[1]
TPL = (ROOT / "src/astro_ai/templates/admin_ops.html").read_text()
LLM = json.loads((ROOT / "measurements/llm-usage.json").read_text())
CLAUDE = json.loads((ROOT / "measurements/claude_usage.json").read_text())
CARDS = {"ok": True, "live": False, "groups": [], "workflows": [], "counts": {}, "agents": []}
OTHER = [k for k, _ in ops_tabs.TABS if k != "analytics"]
PANEL_IDS = ("claude-quota", "app-llm-usage")
COST_BASELINE = 97_051            # the Cost sub-tab before slice 7b (docs/decisions/2026-12-20-...)
COST_GROWTH_CEILING = 10_000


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
        if files is None:                       # the committed data
            monkeypatch.delenv("OPS_MEASUREMENTS_DIR", raising=False)
        else:
            d = tmp_path / "m"
            d.mkdir(exist_ok=True)
            for f in d.iterdir():
                f.unlink()
            for name, doc in files.items():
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


def _block() -> str:
    i = TPL.index("{% if tab == 'analytics' and a_sub == 'cost' and analytics.cost %}")
    return TPL[i: TPL.index("{% if tab == 'monitoring' %}", i)]


def _h2(t: str, sid: str) -> str:
    return re.sub(r"<span.*", "", re.search(r"<h2[^>]*>(.*?)</h2>", _section(t, sid), re.S).group(1), flags=re.S).strip()


# --- where the panels are ----------------------------------------------------------

def test_the_panels_are_on_cost_in_document_order_with_literal_headings(render):
    t = render("?tab=analytics&sub=cost", {})
    body = re.sub(r"<style>.*?</style>", "", t, flags=re.S)       # a CSS comment mentions <h2>
    h2 = [re.sub(r"<span.*", "", m, flags=re.S).strip() for m in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)]
    mine = [h for h in h2 if h in ("Claude tokens per shipped fix", "Claude plan quota", "App LLM usage", "Cost")]
    assert mine == ["Claude tokens per shipped fix", "Claude plan quota", "App LLM usage", "Cost"]
    assert len(set(h2)) == len(h2)


@pytest.mark.parametrize("q", [f"?tab={t}" for t in OTHER] + ["?tab=analytics", "?tab=analytics&sub=impact"])
def test_no_other_tab_or_sub_carries_either_panel(render, q):
    t = render(q, {})
    for sid in PANEL_IDS:
        assert f'id="{sid}"' not in t
    assert "Claude plan quota" not in t and "App LLM usage" not in t


@pytest.mark.parametrize("files", [{}, {"llm-usage.json": [], "claude_usage.json": 5}])
def test_unavailable_keeps_both_headings_names_the_file_and_prints_no_number(render, files):
    t = render("?tab=analytics&sub=cost", files)
    assert _h2(t, "claude-quota") == "Claude plan quota" and _h2(t, "app-llm-usage") == "App LLM usage"
    q, u = _flat(_section(t, "claude-quota")), _flat(_section(t, "app-llm-usage"))
    assert "Claude plan quota unavailable" in q and "measurements/claude_usage.json" in q
    assert "App LLM usage unavailable" in u and "measurements/llm-usage.json" in u
    assert "<table" not in _section(t, "claude-quota") and "<table" not in _section(t, "app-llm-usage")
    assert not re.search(r"\d+%", q) and "ax-counts" not in _section(t, "app-llm-usage")


# --- what a visitor reads ----------------------------------------------------------

def test_the_committed_data_renders_the_numbers_the_files_hold(render):
    t = render("?tab=analytics&sub=cost")
    u = _flat(_section(t, "app-llm-usage"))
    assert f"{LLM['total_calls']:,} calls" in u and f"{LLM['hit_rate_pct']}% hit rate" in u
    n = sum(r["measured_calls"] for r in LLM["by_route"])
    assert f"Tokens are summed over {n} of {LLM['total_calls']} calls" in u
    for r in LLM["by_route"]:
        tokens = "not measured" if r["tokens_per_call"] is None else f"{r['tokens_per_call']:,}"
        assert f"{r['route']} {r['calls']:,} {r['hits']:,} of {r['calls']:,} ({r['hit_rate_pct']}%) {tokens}" in u, r["route"]
    assert "different source from the live Token budget panel" in u
    q = _flat(_section(t, "claude-quota"))
    assert "weekly used" in q and "same reading as the Overview strip" in q


def test_the_quota_headline_equals_the_overview_strip(render):
    t = render("?tab=analytics&sub=cost")
    used = re.search(r"<b>(\d+)%</b> weekly used", _section(t, "claude-quota")).group(1)
    ov = render("?tab=overview")
    assert re.search(rf"\b{used}%", _flat(ov))


def test_null_tokens_and_null_fallbacks_print_words_not_zero(render):
    doc = {**LLM, "total_input_tokens": None, "total_output_tokens": None, "fallbacks": None}
    u = _flat(_section(render("?tab=analytics&sub=cost", {"llm-usage.json": doc}), "app-llm-usage"))
    assert "Input tokens: not measured" in u and "Output tokens: not measured" in u
    assert "unknown provider fallbacks" in u


def test_hostile_route_and_workflow_strings_render_inert(render):
    evil = "<script>alert(1)</script>"
    llm = {**LLM, "by_route": [{"route": evil, "calls": 2, "hits": 1, "measured_calls": 2, "tokens_per_call": 5}],
           "fallback_reasons": {evil: 3}}
    cl = json.loads(json.dumps(CLAUDE))
    cl["readings"][0]["workflow"] = evil
    cl["readings"][0]["status"] = evil
    t = render("?tab=analytics&sub=cost", {"llm-usage.json": llm, "claude_usage.json": cl})
    for sid in PANEL_IDS:
        sec = _section(t, sid)
        assert "<script" not in sec
    assert "&lt;script&gt;" in _section(t, "app-llm-usage")


# --- the template's own rules ------------------------------------------------------

def test_the_new_block_marks_nothing_safe_carries_no_script_and_types_no_number():
    code = re.sub(r"\{#.*?#\}", "", _block(), flags=re.S)
    assert "|safe" not in code and "<script" not in code and "javascript:" not in code
    assert not re.search(r"\d", re.sub(r"</?h2|style=\"[^\"]*\"|\{[{%].*?[}%]\}", "", code)), "a digit is typed in the markup"
    assert "|round" not in code and " * " not in code and " / " not in code
    assert code.count("<h2") == 2 and "<h2 id=\"cq-h\">Claude plan quota <" in code
    assert "<h2 id=\"lu-h\">App LLM usage <" in code        # fixed literals, not conditional on state
    assert not re.search(r"class=\"[^\"]*\b(?!ax-|panel|body|lbl|age|tscroll)[a-z]+-\d", code)


def test_the_new_block_reuses_the_tab_gated_ax_classes_and_adds_no_tailwind():
    code = re.sub(r"\{#.*?#\}", "", _block(), flags=re.S)
    used = set(re.findall(r'class="([^"]+)"', code))
    allowed = {"panel ax", "body", "lbl", "age", "tscroll", "ax-t", "ax-counts", "ax-meta", "ax-cap",
               "ax-more", "ax-d", "ax-h", "ax-v"}
    assert used <= allowed, used - allowed


def test_no_causal_word_on_either_new_panel(render):
    t = render("?tab=analytics&sub=cost")
    for sid in PANEL_IDS:
        low = _flat(_section(t, sid)).lower()
        for w in ("caused", "because of", "due to", "drove", "boosted", "lifted", "result of"):
            assert w not in low, w


# --- size --------------------------------------------------------------------------

def test_the_cost_sub_grows_by_at_most_ten_thousand_bytes(render):
    n = len(render("?tab=analytics&sub=cost").encode())
    assert n <= COST_BASELINE + COST_GROWTH_CEILING, n


def test_a_hostile_hundred_thousand_route_file_stays_under_the_page_ceiling(render):
    rows = [{"route": "r" * 400, "calls": 3, "hits": 1, "measured_calls": 3, "tokens_per_call": 9}
            for _ in range(100_000)]
    reads = [{**CLAUDE["readings"][0], "workflow": "w" * 400} for _ in range(100_000)]
    t = render("?tab=analytics&sub=cost", {"llm-usage.json": {**LLM, "by_route": rows},
                                           "claude_usage.json": {**CLAUDE, "readings": reads}})
    assert len(t.encode()) < ops_tabs.OVERVIEW_MAX_BYTES
    assert _section(t, "app-llm-usage").count("<tr>") <= 21 and "99980 more routes not shown" in t
