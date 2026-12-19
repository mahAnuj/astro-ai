"""The Workflows tab's three panels on /admin/ops, template half (#1133 slice 4b, step 3).

`tests/test_ops_workflows.py` covers the data and `tests/test_ops_workflows_route.py` the
route. These render the real page through TestClient with `OPS_MEASUREMENTS_DIR` pointing at a
fixture whose counts are written out below BY HAND, and read what a visitor gets: a ring whose
label, legend and hidden table all carry the same numbers, a legend that adds up to the total
and a table whose Runs column adds up to the same total, no `href` that is empty or built from a
file string, the cycle word only where it belongs, and three panels that are on the page in every
state the file can be in. The real committed files are rendered too, as a smoke test.

What these cannot see, and nothing else here does either: the colours, the ring's look and
whether 375px has a horizontal scroll are browser-only. They were looked at in headless Chromium
by hand (light and dark, 375 and 1280, `scrollWidth <= 375`) and are not in a gate.
"""
from __future__ import annotations

import html as htmllib
import json
import os
import re
import urllib.request
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_cycle, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
TPL = (ROOT / "src/astro_ai/templates/admin_ops.html").read_text()
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "workflows"]
REPO = "https://github.com/mahAnuj/astro-ai"
H2S = ["Workflow runs", "Workflows", "Deployments"]
SHA = {c: c * 40 for c in "abcdef"}
GEN = "2026-12-05T12:53:37Z"
BUCKETS = ("success", "failure", "cancelled", "skipped", "other")


def _counts(**b):
    c = {k: 0 for k in BUCKETS}
    c.update(b)
    return {"total": sum(c.values()), **c, "reran": 0}


def _agents_names() -> list[str]:
    doc = json.loads((ROOT / "measurements" / "agents.json").read_text())
    out = []
    for r in doc["loops"]:
        n = r.get("workflow")
        if isinstance(n, str) and not n.startswith("zz-probe-") and n not in out:
            out.append(n)
    return out


NAMES = _agents_names()
# Written out by hand: the first workflow has 10 success + 2 failed, the second 4 success + 1
# skipped + 1 other, the third was not read (null, "budget"), every other one is 3 success.
# Window 7 total = 12 + 6 + 17 * 3 = ... see HAND_TOTAL, recomputed below from NAMES, not
# trusted: (12) + (6) + 3 * (len(NAMES) - 3).
HAND_TOTAL = 12 + 6 + 3 * (len(NAMES) - 3)
HAND_SEGMENTS = {"success": 10 + 4 + 3 * (len(NAMES) - 3), "failure": 2, "cancelled": 0,
                 "skipped": 1, "other": 1}


def _runs_doc(*, paused=None, deployments="default", hostile=False) -> dict:
    wfs = {}
    for i, n in enumerate(NAMES):
        if i == 0:
            c7 = _counts(success=10, failure=2)
        elif i == 1:
            c7 = _counts(success=4, skipped=1, other=1)
        else:
            c7 = _counts(success=3)
        entry = {"triggers": ["schedule", "workflow_dispatch"], "pausable": True,
                 "counts": {"1": _counts(), "7": c7, "30": c7}, "why": None}
        if i == 2:
            entry.update(counts=None, why="budget")
        wfs[n] = entry
    if hostile:
        wfs[NAMES[3]]["triggers"] = ["<img src=x onerror=alert(1)>", "schedule"]
        wfs["a/b.yml"] = wfs[NAMES[3]]
    if deployments == "default":
        deployments = {"workflow": "verify-production.yml", "dropped": 0, "runs": [
            _dep(3003, SHA["a"], "2026-12-05T10:00:00Z"),               # one PR  -> linked
            _dep(2002, SHA["b"], "2026-12-05T09:00:00Z", conclusion="failure"),  # two PRs -> none
            _dep(1001, SHA["c"], "2026-12-05T08:00:00Z"),               # not in loop -> none
        ]}
    if hostile:
        deployments["runs"] += [
            _dep(1, "zz", "2026-12-05T07:00:00Z"),
            _dep(-1, SHA["d"], "2026-12-05T07:00:00Z"),
            _dep(True, SHA["d"], "2026-12-05T07:00:00Z"),
            _dep(10 ** 19, SHA["d"], "2026-12-05T07:00:00Z"),
            _dep(4004, SHA["d"], "2026-12-05T07:00:00Z", event="<b>x</b>"),
        ]
    lp = ({"value": None, "read_at": GEN, "why": "not passed to the collector"} if paused is None
          else {"value": paused, "read_at": GEN, "why": None})
    return {"generated_at": GEN, "ok": True, "why": None, "windows": [1, 7, 30], "requests": 5,
            "workflows": wfs, "loop_paused": lp, "deployments": deployments}


def _dep(i, sha, created, event="push", conclusion="success"):
    return {"id": i, "head_sha": sha, "event": event, "status": "completed",
            "conclusion": conclusion, "created_at": created, "updated_at": created}


def _cycle_row(run, pr, sha, started):
    return {"run": run, "workflow": "agent-work", "started": started, "trigger": "schedule",
            "conclusion": "success", "minutes": 5.0, "issue": 1, "pr": pr, "pr_merged": True,
            "outcome": "shipped", "attribution": "receipt", "kind": "ranked",
            "owner_helped": False, "merge_sha": sha}


LOOP = {"ok": True, "generated_at": GEN, "rows": [
    _cycle_row(7001, 11, SHA["a"], "2026-12-05T08:00:00Z"),
    _cycle_row(7002, 12, SHA["b"], "2026-12-05T08:10:00Z"),
    _cycle_row(7003, 13, SHA["b"], "2026-12-05T08:20:00Z"),     # SHA b names two PRs
]}
# Linked rows, written out by hand: only run 3003 (sha a -> PR 11 -> cycle 7001).
HAND_LINKS = {"/admin/ops/cycle/7001"}


@pytest.fixture(autouse=True)
def _offline(monkeypatch):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: {"ok": False, "agents": []})
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _serve(tmp_path, monkeypatch, runs=None, loop="default"):
    """A measurements dir: every real file, with workflow-runs.json and loop.json replaced.
    `runs` is a dict (written as JSON), a str (written as is) or None (absent)."""
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name not in ("workflow-runs.json", "loop.json"):
            (tmp_path / f.name).write_text(f.read_text())
    if runs is not None:
        (tmp_path / "workflow-runs.json").write_text(runs if isinstance(runs, str) else json.dumps(runs))
    loop_doc = LOOP if loop == "default" else loop
    if loop_doc is not None:
        (tmp_path / "loop.json").write_text(json.dumps(loop_doc))
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _get(q: str):
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return TestClient(app).get("/admin/ops" + q, auth=("admin", pw))


def _panels(text: str) -> dict[str, str]:
    """The three <section> bodies by id."""
    out = {}
    for sid in ("wf-runs", "wf-table", "wf-deployments"):
        a = text.find(f'id="{sid}"')
        assert a > 0, f"{sid} is not on the page"
        out[sid] = text[a: text.index("</section>", a)]
    return out


def _flat(s: str) -> str:
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))


@pytest.fixture
def page(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch, _runs_doc())
    r = _get("?tab=workflows")
    assert r.status_code == 200
    return r.text


# --- the ring ---------------------------------------------------------------------------------

def test_the_ring_is_an_img_whose_label_names_window_units_total_and_every_count(page):
    svg = re.search(r"<svg[^>]*\bwf-ring\b[^>]*>", page).group(0)
    assert 'role="img"' in svg
    label = htmllib.unescape(re.search(r'aria-label="([^"]*)"', svg).group(1))
    assert "last 7 days" in label and "in runs" in label
    assert f"total {HAND_TOTAL}" in label
    for key, label_word in zip(BUCKETS, ("Success", "Failed", "Cancelled", "Skipped", "Other")):
        assert f"{label_word} {HAND_SEGMENTS[key]}" in label, label


def test_the_hidden_table_carries_the_labels_numbers(page):
    p = _panels(page)["wf-runs"]
    vh = re.search(r'<div class="vh"><table>(.*?)</table></div>', p, re.S)
    assert vh, "the ring has no visually hidden table"
    cells = dict(re.findall(r'<th scope="row">([^<]+)</th><td>(\d+)</td>', vh.group(1)))
    assert {k: int(v) for k, v in cells.items()} == {
        "Success": HAND_SEGMENTS["success"], "Failed": 2, "Cancelled": 0, "Skipped": 1,
        "Other": 1, "Total": HAND_TOTAL}


def test_the_visible_caption_names_period_units_and_source(page):
    p = _panels(page)["wf-runs"]
    cap = _flat(re.search(r"<figcaption>(.*?)</figcaption>", p, re.S).group(1))
    assert "last 7 days" in cap and "workflow runs" in cap.lower()
    assert "measurements/workflow-runs.json" in cap


def test_legend_segments_total_and_table_runs_column_are_the_same_number(page):
    """segments == total == sum of the table's Runs cells, all read off the rendered page."""
    p = _panels(page)
    legend = [int(n) for n in re.findall(r'<span class="wf-c">(\d+)</span>', p["wf-runs"])]
    centre = int(re.search(r'<text class="wf-n"[^>]*>(\d+)</text>', p["wf-runs"]).group(1))
    runs = []
    for row in re.findall(r"<tr>(.*?)</tr>", p["wf-table"], re.S)[1:]:
        tds = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        m = re.match(r"(\d+)\b", _flat(tds[3]).strip())
        if m:
            runs.append(int(m.group(1)))
    assert len(legend) == 5
    assert sum(legend) == centre == HAND_TOTAL == sum(runs)


def test_reran_is_printed_apart_and_is_not_a_segment(page):
    p = _panels(page)["wf-runs"]
    assert "re-run" in p
    assert len(re.findall(r'<span class="wf-sw"', p)) == 5
    assert len(re.findall(r"stroke-dasharray=", p)) <= 5


def test_the_not_read_workflow_is_named_with_a_word_and_never_counted_as_zero(page):
    p = _panels(page)
    third = NAMES[2][:-4]
    assert f"{third} (the collector ran out of time)" in _flat(p["wf-runs"])
    assert f"{len(NAMES) - 1} of {len(NAMES)} workflows read" in _flat(p["wf-runs"])
    row = next(r for r in re.findall(r"<tr>(.*?)</tr>", p["wf-table"], re.S) if f">{third}<" in r)
    assert "not read: the collector ran out of time" in _flat(row)


def test_the_three_h2s_are_in_order_and_all_have_an_id(page):
    body = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", page, flags=re.S)
    h2 = [(m.group(1), re.sub(r"<span.*", "", m.group(2), flags=re.S).strip())
          for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body, re.S)]
    got = [t for i, t in h2 if i in ("wfr-h", "wft-h", "dep-h")]
    assert got == H2S
    assert body.index('id="dep-h"') < body.index("<h2>Team")


# --- the table --------------------------------------------------------------------------------

def test_filter_chips_are_links_with_one_current_and_paused_says_unavailable(page):
    t = _panels(page)["wf-table"]
    group = re.search(r'aria-label="Filter workflows by pause state">(.*?)</span>', t, re.S).group(1)
    chips = re.findall(r"<a ([^>]*)>([^<]*)</a>", group)
    assert len(chips) == 3
    hrefs = [htmllib.unescape(re.search(r'href="([^"]*)"', a).group(1)) for a, _ in chips]
    assert [re.fullmatch(r"\?tab=workflows&window=7&wf=(all|active|paused)", h) is not None
            for h in hrefs] == [True] * 3
    assert [h.rsplit("=", 1)[1] for h in hrefs] == ["all", "active", "paused"]
    assert sum("aria-current" in a for a, _ in chips) == 1
    assert "unavailable" in chips[2][1].lower() and "0" not in chips[2][1]
    note = _flat(t)
    assert "not passed to the collector" in note and "read " in note and " ago" in note


@pytest.mark.parametrize("value,word", [(True, "paused"), (False, "active")])
def test_paused_value_known_the_chip_counts_and_the_note_says_which(tmp_path, monkeypatch, value, word):
    _serve(tmp_path, monkeypatch, _runs_doc(paused=value))
    t = _panels(_get("?tab=workflows&wf=paused").text)["wf-table"]
    assert "Paused: unavailable" not in t
    assert f"LOOP_PAUSED was {'true' if value else 'false'}" in t


def test_filtering_to_paused_with_an_unknown_state_never_says_none_are_paused(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch, _runs_doc())
    t = _flat(_panels(_get("?tab=workflows&wf=paused").text)["wf-table"])
    assert "no workflow can be listed as paused" in t
    assert "No paused workflows" not in t and "<table" not in _panels(_get("?tab=workflows&wf=paused").text)["wf-table"]


def test_the_donut_and_table_panels_never_say_cycle(page):
    p = _panels(page)
    for sid in ("wf-runs", "wf-table"):
        assert not re.search(r"\bcycles?\b", _flat(p[sid]), re.I), sid


# --- deployments ------------------------------------------------------------------------------

CYC_CELL = re.compile(r'<td class="wf-cyc">(.*?)</td>', re.S)
CYC_NOTE = re.compile(r'<p class="sub wf-cyc-note"[^>]*>.*?</p>', re.S)


def _without_cycle_cells(deployments_panel: str) -> str:
    return CYC_NOTE.sub("", CYC_CELL.sub("", deployments_panel))


def test_cycle_appears_only_in_a_deployments_cycle_cell(page):
    """The exemption is exactly that cell, and its text must be one of the three wordings."""
    p = _panels(page)["wf-deployments"]
    assert not re.search(r"\bcycles?\b", _flat(_without_cycle_cells(p)), re.I)
    for cell in CYC_CELL.findall(p):
        assert re.fullmatch(r"no matching cycle|PR #\d+ · cycle \d+|unavailable", _flat(cell).strip()), cell


def test_deployments_say_verify_production_runs_and_never_deployed(page):
    p = _panels(page)["wf-deployments"]
    assert "verify-production" in p
    assert "deployed" not in _flat(p).lower()


def test_a_cycle_link_is_present_exactly_for_the_rows_the_join_allows(page):
    p = _panels(page)["wf-deployments"]
    links = set(re.findall(r'href="(/admin/ops/cycle/\d+)"', p))
    assert links == HAND_LINKS
    cells = [_flat(c).strip() for c in CYC_CELL.findall(p)]
    assert cells == ["PR #11 · cycle 7001", "no matching cycle", "no matching cycle"]
    # and the join is real: the page the link opens accepts that run
    assert ops_cycle.build(7001, LOOP, None)["state"] == "ok"


def test_without_loop_json_the_rows_still_render_and_none_links(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch, _runs_doc(), loop=None)
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    r = _get("?tab=workflows")
    assert r.status_code == 200
    p = _panels(r.text)["wf-deployments"]
    assert len(CYC_CELL.findall(p)) == 3 and "/admin/ops/cycle/" not in p


def test_deployments_null_says_not_collected_and_the_other_panels_still_render(tmp_path, monkeypatch):
    doc = _runs_doc()
    doc["deployments"] = None
    _serve(tmp_path, monkeypatch, doc)
    p = _panels(_get("?tab=workflows").text)
    assert "not collected" in _flat(p["wf-deployments"]) and "<table" not in p["wf-deployments"]
    assert "<svg" in p["wf-runs"] and "<table" in p["wf-table"]


# --- hostile values, hrefs ---------------------------------------------------------------------

def test_hostile_file_strings_are_never_markup_and_never_in_an_href(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch, _runs_doc(hostile=True))
    r = _get("?tab=workflows")
    assert r.status_code == 200
    panels = "".join(_panels(r.text).values())
    for bad in ("<img", "<b>x", "onerror", "javascript:", 'zz"', "a/b.yml", "a/b", "runs/-1", "runs/True",
                "runs/10000000000000000000"):
        assert bad not in panels, bad
    for h in re.findall(r'href="([^"]*)"', panels):
        h = htmllib.unescape(h)
        assert (h.startswith(REPO + "/") or re.fullmatch(r"/admin/ops/cycle/\d+", h)
                or h.startswith("?tab=workflows&")), h


def test_no_empty_anchor_and_no_empty_href_on_the_tab(page):
    panels = "".join(_panels(page).values())
    assert not re.search(r'href=""', panels)
    assert not re.search(r"<a\b[^>]*>\s*</a>", panels)
    assert "<a>" not in panels


def test_every_href_is_one_of_the_three_shapes_on_the_real_files(tmp_path, monkeypatch):
    for f in (ROOT / "measurements").glob("*.json"):
        (tmp_path / f.name).write_text(f.read_text())
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    r = _get("?tab=workflows")
    assert r.status_code == 200
    panels = "".join(_panels(r.text).values())
    assert 'role="img"' in panels
    for h in re.findall(r'href="([^"]*)"', panels):
        h = htmllib.unescape(h)
        assert (h.startswith(REPO + "/") or re.fullmatch(r"/admin/ops/cycle/\d+", h)
                or h.startswith("?tab=workflows&")), h


def test_nothing_from_the_file_is_marked_safe_in_the_new_block():
    a = TPL.index('id="wfr-h"')
    b = TPL.index("{# ── Team.", a)
    assert "|safe" not in TPL[a:b] and "| safe" not in TPL[a:b]
    assert "{% autoescape false" not in TPL[a:b]


# --- every state the file can be in --------------------------------------------------------------

STATES = {"absent": None, "list": "[1]", "empty": "{}", "not-ok": '{"ok": false}',
          "invalid": '{"ok": false, "why": "invalid"}', "no-workflows": '{"ok": true}'}


@pytest.mark.parametrize("kind", list(STATES))
def test_every_state_renders_the_three_panels_with_words_and_no_ring_number(tmp_path, monkeypatch, kind):
    _serve(tmp_path, monkeypatch, STATES[kind])
    r = _get("?tab=workflows")
    assert r.status_code == 200
    p = _panels(r.text)
    for hid in ("wfr-h", "wft-h", "dep-h"):
        assert f'id="{hid}"' in r.text, (kind, hid)
    assert "unavailable" in _flat(p["wf-runs"]).lower() or "invalid" in _flat(p["wf-runs"]).lower()
    assert "<svg" not in p["wf-runs"] and 'class="wf-n"' not in p["wf-runs"]
    assert not re.search(r"\bdeployed\b", _flat(p["wf-deployments"]), re.I)
    assert "unavailable" in _flat(p["wf-deployments"]).lower() or "could not" in _flat(p["wf-deployments"]).lower()
    # the table still lists agents.json's rows, with Runs and Status unavailable, never 0
    rows = re.findall(r"<tr>(.*?)</tr>", p["wf-table"], re.S)[1:]
    assert len(rows) == len(NAMES)
    for row in rows:
        tds = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        assert _flat(tds[3]).strip() == "unavailable" and _flat(tds[4]).strip() == "unavailable"


# --- cost -------------------------------------------------------------------------------------------

def test_the_tab_makes_no_network_call(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch, _runs_doc())
    calls = []

    def boom(*a, **k):
        calls.append(a)
        raise OSError("no network")
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    assert _get("?tab=workflows").status_code == 200
    assert calls == []


def test_the_tab_costs_at_most_30kb_and_no_other_tab_changes(tmp_path, monkeypatch):
    for f in (ROOT / "measurements").glob("*.json"):
        (tmp_path / f.name).write_text(f.read_text())
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    with_file = {}
    for k in KEYS:
        ops_data._cache.clear(); ops_data._app_cache.clear()
        with_file[k] = len(_get(f"?tab={k}").content)
    (tmp_path / "workflow-runs.json").unlink()
    without = {}
    for k in KEYS:
        ops_data._cache.clear(); ops_data._app_cache.clear()
        without[k] = len(_get(f"?tab={k}").content)
    assert with_file["workflows"] <= without["workflows"] + 30_000, (with_file, without)
    assert with_file["workflows"] <= ops_tabs.OVERVIEW_MAX_BYTES
    assert with_file["overview"] <= ops_tabs.OVERVIEW_MAX_BYTES
    for k in OTHER:
        if k == "monitoring":
            # Monitoring draws "Failures by kind" (#1133 slice 6b), whose Workflow failure row reads
            # workflow-runs.json too, so it legitimately moves with the file (about +2 kB: the row,
            # its 15 members and a caption). It is held by test_ops_failures_page.py instead.
            continue
        assert abs(with_file[k] - without[k]) <= 64, (k, with_file[k], without[k])
