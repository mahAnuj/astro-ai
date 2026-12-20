"""The Monitoring tab's "Failures by kind" and "Failing tests on open PRs" panels on /admin/ops,
template half (#1133 slice 6b).

`tests/test_ops_failures.py` covers the data and `tests/test_ops_failures_route.py` the route.
These render the real page through TestClient with measurement files written out BY HAND below and
read what a visitor gets: both panels in order after "Token budget", every category total equal to
the number computed independently from the fixture, "recurring" as a word, one <li> per member,
the window printed from the dict and never typed, "unavailable" and "not charted" never read as 0,
every gate state, hostile strings escaped, and the page's bytes.

Hand-computed fixture (rolling window ended at lessons.json `generated_at`, 2026-12-19T00:00Z):
  QA rows        r1 12-18 [tests, grounding]   r2 12-17 [tests]   r3 12-15 [grounding, i18n]
                 r4 12-05 [copy]               r5 12-01 []
                 window 30 -> 5 rows (7 theme tags + 0 untagged tags is NOT 5: the clusters overlap),
                 window 7 -> 3 (cutoff 12-12), window 1 -> 1 (cutoff 12-18).
                 recurring at 7: tests (2), grounding (2); i18n (1) is not.
  verify-prod    9001 at 12-18T12:00, 9002 at 12-01; reverts: one at 12-10
                 window 30 -> 3, window 7 -> 1, window 1 -> 1.
  workflow       a.yml failures 1/7/30 days = 1/3/10, b.yml = 0/2/5, zz-probe-x.yml (hidden) = 99,
                 c.yml = "x" (not read, left out, never 0)
                 window 30 -> 15, window 7 -> 5, window 1 -> 1.
  App error      the route's own App-health read is replaced for the build call only, so the
                 number is the same on every machine: 12 errors, charted only at window 30.

What these cannot see, and nothing else here does either: the colours, the bar's look, the table's
scroll and whether 375px has a horizontal page scroll are browser-only. They were looked at in
headless Chromium by hand (light and dark, 375x812 and 1280x800, `scrollWidth <= viewport`) and
are in no gate. `verify_contrast` gate 6 reads only the FIRST <style>; this file stands in for it
on the tab-gated block.
"""
from __future__ import annotations

import html as htmllib
import json
import os
import re
import urllib.request
from datetime import date
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_data, ops_failures, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
TPL = (ROOT / "src/astro_ai/templates/admin_ops.html").read_text()
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "monitoring"]
REPO = "https://github.com/mahAnuj/astro-ai/"
GEN = "2026-12-19T00:00:00Z"
CARDS = {"ok": True, "live": False, "groups": [], "workflows": [], "counts": {}, "agents": []}


def _qa(n, at, themes, **kw):
    r = {"number": n, "at": at, "url": f"{REPO}pull/{n}#issuecomment-{n}", "summary": f"summary {n}",
         "themes": themes}
    r.update(kw)
    return r


QA = [_qa(101, "2026-12-18T10:00:00Z", ["tests", "grounding"]),
      _qa(102, "2026-12-17T10:00:00Z", ["tests"]),
      _qa(103, "2026-12-15T10:00:00Z", ["grounding", "i18n"]),
      _qa(104, "2026-12-05T10:00:00Z", ["copy"]),
      _qa(105, "2026-12-01T10:00:00Z", [])]
VP = [{"run": 9001, "at": "2026-12-18T12:00:00Z", "sha": "abc1234"},
      {"run": 9002, "at": "2026-12-01T12:00:00Z", "sha": "abc1235"}]
RV = [{"sha": "def5678", "message": "Revert the thing", "at": "2026-12-10T12:00:00Z"}]
LESSONS = {"generated_at": GEN, "window_days": 30,
           "errors": {"qa_fail": QA, "verify_production_failed": VP, "reverts": RV}}


def _wf(f1, f7, f30):
    return {"triggers": ["schedule"], "pausable": True,
            "counts": {"1": {"failure": f1}, "7": {"failure": f7}, "30": {"failure": f30}}}


RUNS = {"generated_at": GEN, "ok": True,
        "workflows": {"a.yml": _wf(1, 3, 10), "b.yml": _wf(0, 2, 5), "zz-probe-x.yml": _wf(99, 99, 99),
                      "c.yml": _wf("x", "x", "x")}}
GATE = {"generated_at": GEN, "open_prs": 2, "red_prs": [], "logs_fetched": 0, "fetch_failed": 0,
        "by_test": []}
EXPECT = {  # window -> (qa, regression, workflow), written out above
    30: (5, 3, 15), 7: (3, 1, 5), 1: (1, 1, 1)}
APP12 = {"ok": True, "measured": True, "errors": 12, "day": "",
         "sources": [("ask", 7), ("chart:matching", 3), ("numerology:compute", 2)]}
UNSET = object()


@pytest.fixture(autouse=True)
def _offline(monkeypatch):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: CARDS)
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield
    ops_data._cache.clear()
    ops_data._app_cache.clear()


@pytest.fixture
def seen(monkeypatch):
    """The `ops` dict and the result of every `ops_failures.build` call. The route's App-health
    read is swapped for APP12 (at the window the page asked for) in the build call only, so the
    App row does not depend on the machine's event store; the Token budget panel is unaffected."""
    out, real = [], ops_failures.build

    def spy(ops, *a, **k):
        real_app = ops.get("app") if isinstance(ops.get("app"), dict) else {}
        app = dict(APP12, days=ops.get("app_days"), day=real_app.get("day") or "")
        ops = dict(ops, app=app)
        d = real(ops, *a, **k)
        out.append((ops, d))
        return d
    monkeypatch.setattr(ops_failures, "build", spy)
    return out


def _w(path: Path, doc):
    if doc is None:
        return
    path.write_text(doc if isinstance(doc, str) else json.dumps(doc))


def _serve(tmp_path, monkeypatch, lessons=UNSET, runs=UNSET, gate=UNSET):
    """Every real file, with the three failure files replaced (None drops, str written as is)."""
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name not in ("lessons.json", "workflow-runs.json", "gate_failures.json"):
            (tmp_path / f.name).write_text(f.read_text())
    for name, doc, dflt in (("lessons.json", lessons, LESSONS), ("workflow-runs.json", runs, RUNS),
                            ("gate_failures.json", gate, GATE)):
        _w(tmp_path / name, dflt if doc is UNSET else doc)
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
    return htmllib.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def _section(text: str, sid: str) -> str:
    a = text.find(f'id="{sid}"')
    assert a > 0, f"{sid} is not on the page"
    return text[a: text.index("\n  </section>", a)]


def _cells(row: str) -> list[str]:
    return [_flat(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]


def _rows(text: str) -> dict[str, dict]:
    """label -> {cls, cells, raw} for the four category rows."""
    out = {}
    for cls, raw in re.findall(r'<tr class="(fi-[a-z_]+)">(.*?)</tr>', _section(text, "failures"), re.S):
        cells = _cells(raw)
        out[cells[0]] = {"cls": cls, "cells": cells, "raw": raw}
    return out


def _clusters(text: str, cat: str) -> dict[str, dict]:
    sec = _section(text, "failures")
    cs = sec[sec.index(f'id="fi-{cat}"'):]
    cs = cs[: cs.index("</section>")]
    out = {}
    for body in re.findall(r'<details class="q-fold fi-c">(.*?)</details>', cs, re.S):
        head = re.search(r"<summary>(.*?)</summary>", body, re.S).group(1)
        label = _flat(re.sub(r'<span class="fi-(cn|rec)">.*?</span>', "", head))
        out[label] = {"n": _flat(re.search(r'<span class="fi-cn">(.*?)</span>', head).group(1)),
                      "recurring": 'class="fi-rec">recurring<' in head,
                      "lis": re.findall(r"<li>.*?</li>", body, re.S),
                      "p": re.findall(r'<p class="sub">(.*?)</p>', body, re.S)}
    return out


def _h2s(text):
    body = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", text, flags=re.S)
    return [re.sub(r"<span.*", "", m, flags=re.S).strip() for m in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)]


@pytest.fixture
def page(tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch)
    r = _get("?tab=monitoring&window=30")
    assert r.status_code == 200
    return r.text


def _block() -> str:
    a = TPL.index("{% set F = failures %}")
    return TPL[a: TPL.index("{% if tab == 'runs' %}", a)]


# --- the panels ---------------------------------------------------------------------------------

def test_the_two_h2s_follow_token_budget_in_order(page):
    h = [x for x in _h2s(page) if x != "—"]
    assert h.index("Token budget") + 1 == h.index("Failures by kind")
    assert h[h.index("Failures by kind") + 1] == "Failing tests on open PRs"
    assert page.index('id="fi-h"') < page.index('id="fig-h"')
    assert page.index("Token budget") < page.index('id="fi-h"')
    assert 'aria-labelledby="fi-h"' in page and 'aria-labelledby="fig-h"' in page


@pytest.mark.parametrize("days", [30, 7, 1])
def test_each_category_total_equals_the_count_computed_from_the_fixture(tmp_path, monkeypatch, seen, days):
    """Acceptance 3. The QA total is the ROW count, not the theme sum (r1 carries two themes)."""
    _serve(tmp_path, monkeypatch)
    rows = _rows(_get(f"?tab=monitoring&window={days}").text)
    qa, reg, wf = EXPECT[days]
    assert rows["QA rejection"]["cells"][1] == str(qa)
    assert rows["Production regression"]["cells"][1] == str(reg)
    assert rows["Workflow failure"]["cells"][1] == str(wf)
    ops, d = seen[-1]
    app = rows["App error (LLM-backed routes)"]["cells"]
    if days == 30:
        assert app[1] == str(ops["app"]["errors"]) == "12"
    else:
        assert app[1] == "not charted"
    assert len(rows) == 4


def test_the_qa_clusters_overlap_and_do_not_sum_to_the_total(page):
    cl = _clusters(page, "qa")
    assert {k: v["n"] for k, v in cl.items()} == {"tests": "2", "grounding": "2", "i18n": "1",
                                                  "copy": "1", "untagged": "1"}
    assert sum(int(v["n"]) for v in cl.values()) == 7 != 5       # 7 tags over 5 rows
    assert "clusters do not sum to the category" in _flat(_section(page, "failures"))


# --- recurring, members --------------------------------------------------------------------------

def test_a_theme_repeated_in_the_window_says_recurring_and_a_single_one_does_not(tmp_path, monkeypatch, seen):
    """Acceptance 2, at the window where it matters: at 7 days copy and untagged fall out, tests and
    grounding repeat, i18n appears once."""
    _serve(tmp_path, monkeypatch)
    t = _get("?tab=monitoring&window=7").text
    cl = _clusters(t, "qa")
    assert {k for k, v in cl.items() if v["recurring"]} == {"tests", "grounding"}
    assert "i18n" in cl and not cl["i18n"]["recurring"]
    sec = _section(t, "failures")
    assert sec.count("recurring</span>") == 2
    for cat in ("regression", "workflow"):
        assert not any(v["recurring"] for v in _clusters(t, cat).values())
    t30 = _get("?tab=monitoring&window=30").text
    assert not _clusters(t30, "qa")["untagged"]["recurring"]


def test_each_cluster_opens_its_member_records_one_li_per_shown_member(page):
    """Acceptance 1. A cluster is a native <details>; its <li> count is the dict's `shown`."""
    cl = _clusters(page, "qa")
    assert {k: len(v["lis"]) for k, v in cl.items()} == {"tests": 2, "grounding": 2, "i18n": 1,
                                                          "copy": 1, "untagged": 1}
    assert [len(v["lis"]) for v in _clusters(page, "regression").values()] == [2, 1]
    assert [v["n"] for v in _clusters(page, "workflow").values()] == ["2"]        # a.yml and b.yml
    wf = _clusters(page, "workflow")["workflows with a failed run"]["lis"]
    assert len(wf) == 2 and "10 failed runs" in wf[0] and "5 failed runs" in wf[1]
    assert not any("zz-probe" in x or "c.yml" in x for x in wf)
    members = " ".join(cl["tests"]["lis"])
    assert f'href="{REPO}pull/101#issuecomment-101"' in members and "#101: summary 101" in members
    assert "2026-12-18T10:00:00Z" in members
    # no cluster is open by default: the same bytes, a shorter page
    assert "<details open" not in page


def test_a_capped_cluster_prints_its_note_and_the_li_count_is_the_cap(tmp_path, monkeypatch, seen):
    rows = [_qa(1000 + i, f"2026-12-18T{i % 24:02d}:00:00Z", ["tests"]) for i in range(30)]
    _serve(tmp_path, monkeypatch, lessons=dict(LESSONS, errors=dict(LESSONS["errors"], qa_fail=rows)))
    t = _get("?tab=monitoring&window=30").text
    c = _clusters(t, "qa")["tests"]
    assert c["n"] == "30" and len(c["lis"]) == ops_failures.MAX_MEMBERS == 25
    assert c["p"] == ["newest 25 of 30 shown"]
    assert _rows(t)["QA rejection"]["cells"][1] == "30"            # the total is still the full count


# --- window ----------------------------------------------------------------------------------------

def test_the_window_label_is_printed_from_the_dict_and_a_picked_day_says_so(tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch)
    for days, want in ((7, "last 7 days"), (1, "last 1 day"), (30, "last 30 days")):
        sec = _flat(_section(_get(f"?tab=monitoring&window={days}").text, "failures"))
        assert want in sec and "last 1 days" not in sec
        rows = _rows(_get(f"?tab=monitoring&window={days}").text)
        for label in ("QA rejection", "Production regression", "Workflow failure"):
            assert rows[label]["cells"][2] == want
    picked = _get(f"?tab=monitoring&window=30&day={date.today().isoformat()}").text
    note = seen[-1][1]["window"]["note"]
    assert note and "picked day does not apply" in note
    assert note in _flat(_section(picked, "failures"))
    assert _rows(picked)["QA rejection"]["cells"][2] == "last 7 days"


def test_the_template_block_types_no_window_length():
    block = _block()
    text = re.sub(r"\{#.*?#\}", "", block, flags=re.S)
    assert not re.search(r"\b(30|7|1)\b\s*-?\s*day|\bwindow=\d", text), "a window length is typed"
    assert not re.search(r"\b30\b", text)
    assert "last 30" not in text


# --- unavailable and not charted are never 0 ----------------------------------------------------------

BAD = {"absent": None, "list": "[1]", "empty": "{}", "string": '"x"',
       "qa-not-a-list": json.dumps({"generated_at": GEN, "errors": {"qa_fail": 5, "reverts": [],
                                                                    "verify_production_failed": []}})}


@pytest.mark.parametrize("kind", list(BAD))
def test_an_unreadable_source_is_unavailable_with_its_reason_never_zero_and_draws_no_bar(
        tmp_path, monkeypatch, seen, kind):
    _serve(tmp_path, monkeypatch, lessons=BAD[kind])
    t = _get("?tab=monitoring&window=30").text
    rows = _rows(t)
    qa = rows["QA rejection"]
    assert qa["cls"] == "fi-unavailable"
    assert qa["cells"][1] == "unavailable" and not re.search(r"\d", qa["cells"][1])
    assert "not zero" in qa["cells"][4]
    assert "<svg" not in qa["raw"] and qa["cells"][3] == ""
    assert not re.search(r">\s*0\s*<", re.sub(r"<(svg).*?</\1>", "", qa["raw"], flags=re.S))
    assert rows["Workflow failure"]["cls"] == "fi-ok"                    # the others survive
    assert [x for x in _h2s(t) if x.startswith(("Failures", "Failing"))] == ["Failures by kind",
                                                                             "Failing tests on open PRs"]
    assert "fi-qa" not in t                                              # no cluster section for it


def test_app_errors_at_a_short_window_read_not_charted_with_the_reason_and_the_longest_window_link(
        tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch)
    t = _get("?tab=monitoring").text                                     # the default window
    app = _rows(t)["App error (LLM-backed routes)"]
    assert app["cls"] == "fi-not_charted_at_this_window"
    assert app["cells"][1] == "not charted" and "<svg" not in app["raw"]
    assert "counted over the last 7 days in App health; not charted at this window." in app["cells"][4]
    assert "open window=30" not in app["cells"][4]                       # the reason carries no instruction (#2012)
    assert 'href="?tab=monitoring&amp;window=30"' in app["raw"] and "open the longest window" in app["cells"][4]
    assert "fi-app" not in t                                             # no cluster, no number


def test_with_every_file_missing_the_panel_says_unavailable_not_zero_and_the_gate_panel_stays(
        tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch, lessons=None, runs=None, gate=None)
    t = _get("?tab=monitoring").text
    sec = _flat(_section(t, "failures"))
    assert "none of the four failure categories could be read" in sec and "unavailable, not zero" in sec
    assert all(r["cells"][1] in ("unavailable", "not charted") for r in _rows(t).values())
    assert "unavailable" in _flat(_section(t, "failures-gate")) and "that is not none red" in _flat(
        _section(t, "failures-gate"))


def test_with_no_dict_at_all_both_panels_still_render_and_say_it_was_not_computed(tmp_path, monkeypatch):
    _serve(tmp_path, monkeypatch)
    monkeypatch.setattr(ops_failures, "build", lambda *a, **k: None)
    t = _get("?tab=monitoring").text
    assert "The failure view was not computed" in _flat(_section(t, "failures"))
    assert "The gate view was not computed" in _flat(_section(t, "failures-gate"))
    assert "<table" not in _section(t, "failures") and "None" not in _flat(_section(t, "failures-gate"))


# --- the rest of the panel ------------------------------------------------------------------------------

def test_unclassified_reads_not_classified_yet_and_carries_no_number_or_bar(page):
    sec = _section(page, "failures")
    p = re.search(r"<p class=\"sub\"><b>Not classified yet:</b>(.*?)</p>", sec, re.S).group(1)
    assert _flat(p).startswith("Tool / API failure, Duplicate execution, Timeout")
    assert "never counted" in _flat(p) and "<svg" not in p and not re.search(r"\d", p)
    assert not any(n in _flat(r["raw"]) for r in _rows(page).values() for n in ops_failures.UNCLASSIFIED)


GATES = {
    "none_red": (dict(GATE, open_prs=2), ["none red", "0 red of 2 open PRs"], 0),
    "red": (dict(GATE, open_prs=3, red_prs=[11, 12],
                 by_test=[{"test": "tests/test_a.py::t1", "prs": [11, 12]},
                          {"test": "<script>alert(1)</script>", "prs": [12]}]),
            ["2 failing test(s) across 2 red PR(s)", "2 red of 3 open PRs"], 2),
    "red_unnamed": (dict(GATE, red_prs=[11]), ["no failing test name was read from the logs"], 0),
    "logs_not_fetched": (dict(GATE, fetch_failed=2), ["logs not fetched for 2 failed job(s)", "this is not none red"], 0),
    "unavailable": ("[1]", ["unavailable", "that is not none red"], 0),
    "no_open_count": ({k: v for k, v in GATE.items() if k != "open_prs"}, ["none red"], 0),
}


@pytest.mark.parametrize("kind", list(GATES))
def test_the_gate_panel_in_every_state(tmp_path, monkeypatch, seen, kind):
    doc, words, n_rows = GATES[kind]
    _serve(tmp_path, monkeypatch, gate=doc)
    t = _get("?tab=monitoring").text
    sec = _section(t, "failures-gate")
    flat = _flat(sec)
    for w in words:
        assert w in flat, (kind, w)
    assert len(re.findall(r"<tr><td>", sec)) == n_rows
    assert "None" not in flat and 'href=""' not in sec
    assert "now, not a window" in flat
    if kind == "red":
        assert f'href="{REPO}pull/11"' in sec and f'href="{REPO}pull/12"' in sec
        assert sec.count("<a href=") == 3
        assert "<script>alert" not in sec and "&lt;script&gt;alert(1)&lt;/script&gt;" in sec
    if kind == "logs_not_fetched":
        assert not re.search(r"(?<!not )none red", flat)               # only ever inside "not none red"
    if kind == "no_open_count":
        assert "red of" not in flat


def test_every_source_is_printed_and_every_caption_names_its_period_its_units_and_its_source(page):
    sec = _section(page, "failures")
    flat = _flat(sec)
    for s in ops_failures.SOURCES:
        assert s in flat, s
    notes = re.search(r'<ul class="fi-notes">(.*?)</ul>', sec, re.S).group(1)
    lis = re.findall(r"<li>(.*?)</li>", notes, re.S)
    assert len(lis) == 4
    for li, unit in zip(lis, ("FAIL verdicts", "verify-production", "failed runs", "error event")):
        assert "Source: <code>" in li and unit in _flat(li), (unit, li)
    cap = _flat(re.search(r"<figcaption.*?</figcaption>", sec, re.S).group(0))
    assert "last 30 days" in cap and "2026-12-19" in cap and "never added" in cap
    assert "30-day" not in _flat(_section(page, "failures-gate")).replace("not a 30-day window", "")


def test_a_state_is_always_a_word_in_the_cells_and_recurring_is_text(tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch, lessons=None)
    t = _get("?tab=monitoring").text
    for r in _rows(t).values():
        word = {"fi-unavailable": "unavailable", "fi-not_charted_at_this_window": "not charted",
                "fi-ok": None}[r["cls"]]
        if word:
            assert r["cells"][1] == word, r["cells"]
        else:
            assert re.fullmatch(r"\d+", r["cells"][1]), r["cells"]
    _serve(tmp_path, monkeypatch)
    t7 = _get("?tab=monitoring&window=7").text
    assert 'class="fi-rec">recurring</span>' in t7
    css = re.findall(r"<style>(.*?)</style>", t7, re.S)[-1]
    assert not re.search(r"\.fi-rec\{[^}]*content:", css)                 # the word is in the DOM, not CSS


# --- links, escaping, markup ---------------------------------------------------------------------------

HOSTILE = '<img src=x onerror=alert(1)>'


def _hostile_lessons():
    qa = [_qa(201, "2026-12-18T10:00:00Z", ['x" onmouseover="alert(1)', "tests"], summary=HOSTILE,
              url="javascript:alert(1)"),
          _qa(202, "2026-12-18T11:00:00Z", ["tests"], url="https://evil.example/x"),
          _qa(203, "2026-12-18T12:00:00Z", [], summary='"><script>alert(1)</script>')]
    return dict(LESSONS, errors={"qa_fail": qa, "reverts": [{"sha": "zz", "message": HOSTILE,
                                                             "at": "2026-12-18T10:00:00Z"}],
                                 "verify_production_failed": []})


def test_hostile_file_strings_are_escaped_and_never_become_an_id_a_class_or_a_link(tmp_path, monkeypatch, seen):
    runs = {"generated_at": GEN, "ok": True, "workflows": {f'x"><img src=x onerror=1>.yml': _wf(1, 1, 1),
                                                            "a.yml": _wf(1, 1, 1)}}
    _serve(tmp_path, monkeypatch, lessons=_hostile_lessons(), runs=runs,
           gate=dict(GATE, red_prs=[5], by_test=[{"test": HOSTILE, "prs": [5]}]))
    t = _get("?tab=monitoring&window=30").text
    both = _section(t, "failures") + _section(t, "failures-gate")
    assert "<img" not in both and "<script" not in both
    assert "&lt;img src=x onerror=alert(1)&gt;" in both
    assert 'onmouseover="' not in both and "evil.example" not in both and "javascript:" not in both
    ids = set(re.findall(r'\bid="([^"]*)"', both))
    assert ids <= {"fi-h", "fig-h", "failures", "failures-gate", "fi-qa", "fi-regression", "fi-workflow", "fi-app"}
    for cls in re.findall(r'\bclass="([^"]*)"', both):
        for tok in cls.split():
            assert re.fullmatch(r"panel|pk|fi|fi-[a-z_-]+|q-fold|lbl|age|sub|body|tscroll", tok), tok
    assert set(_clusters(t, "qa")) == {"tests", "untagged"}               # the hostile theme was dropped


def test_every_href_is_a_repo_link_or_a_monitoring_or_workflows_query_and_none_is_empty(page):
    both = _section(page, "failures") + _section(page, "failures-gate")
    hrefs = [htmllib.unescape(h) for h in re.findall(r'href="([^"]*)"', both)]
    assert hrefs
    for h in hrefs:
        assert h.startswith(REPO) or re.fullmatch(r"\?tab=(monitoring|workflows)&window=\d+", h), h
    assert 'href=""' not in both and "javascript:" not in both
    assert "?tab=workflows&window=30" in hrefs


def test_nothing_in_the_block_is_marked_safe_or_unescaped_and_it_has_no_script():
    block = _block()
    for bad in ("|safe", "| safe", "{% autoescape false", "<script", "data-drill", "onclick", "<button", "{% include", "{% macro"):
        assert bad not in block, bad


def test_the_block_has_no_arithmetic_and_no_literal_number_in_an_expression():
    exprs = re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", _block(), re.S)
    assert len(exprs) > 40
    for a, b in exprs:
        e = re.sub(r"'[^']*'|\"[^\"]*\"", "''", (a or b).strip(" -"))
        assert not re.search(r"\d", e), f"a literal number in an expression: {e!r}"
        assert not re.search(r"[+*/]|\|\s*(round|int|float|length|sum|abs|count)\b", e), f"arithmetic: {e!r}"


# --- the tab-gated <style> block ------------------------------------------------------------------------

def _fi_style(text: str) -> str:
    return next(s for s in re.findall(r"<style>(.*?)</style>", text, re.S) if ".fi-t{" in s)


def test_the_fi_style_block_is_tokens_only_and_every_token_is_defined(page):
    css = _fi_style(page)
    assert ".fi-bar" in css and ".fi-rec" in css and ".fi-m" in css
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", css), "a literal colour"
    assert not re.search(r"--[a-z0-9-]+\s*:", css), "a custom property was declared"
    first = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    defined = set(re.findall(r"(--[a-z0-9-]+)\s*:", first))
    used = set(re.findall(r"var\((--[a-z0-9-]+)", css))
    assert used and not (used - defined), f"undefined tokens: {sorted(used - defined)}"
    assert "@import" not in css and "url(" not in css
    assert not re.search(r"\.(bg|text|border|flex|grid)-", css)


@pytest.mark.parametrize("tab", OTHER)
def test_the_fi_style_and_panels_are_on_no_other_tab(tab):
    t = _get(f"?tab={tab}").text
    assert ".fi-t{" not in t and ".fi-bar" not in t and "fi-rec" not in t
    assert 'id="failures"' not in t and 'id="failures-gate"' not in t and 'id="fi-h"' not in t


# --- cost -----------------------------------------------------------------------------------------------

def test_the_tab_makes_no_network_call(tmp_path, monkeypatch, seen):
    _serve(tmp_path, monkeypatch)
    calls = []

    def boom(*a, **k):
        calls.append(a)
        raise OSError("no network")
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    assert _get("?tab=monitoring").status_code == 200
    assert calls == []


def test_the_real_committed_files_render_both_panels_at_every_window(monkeypatch):
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(ROOT / "measurements"))
    for days in (1, 7, 30):
        ops_data._cache.clear()
        r = _get(f"?tab=monitoring&window={days}")
        assert r.status_code == 200
        assert len(_rows(r.text)) == 4 and "None" not in _flat(_section(r.text, "failures-gate"))


def test_the_tab_costs_at_most_40kb_and_stays_under_the_overview_ceiling(monkeypatch):
    """Growth is measured against the same tab with `ops_failures.build` returning None (both h2s
    and one sentence each), so it is the cost of the table, the clusters and the gate panel. Measured
    on the committed files when this was written: +9.6 kB at window 1, +11.3 kB at 7, +21.0 kB at 30 (the other six tabs: +0 B)."""
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(ROOT / "measurements"))
    real = ops_failures.build
    for days in (1, 7, 30):
        ops_data._cache.clear(); ops_data._app_cache.clear()
        with_panels = len(_get(f"?tab=monitoring&window={days}").content)
        monkeypatch.setattr(ops_failures, "build", lambda *a, **k: None)
        ops_data._cache.clear(); ops_data._app_cache.clear()
        bare = len(_get(f"?tab=monitoring&window={days}").content)
        monkeypatch.setattr(ops_failures, "build", real)
        assert with_panels <= bare + 40_000, (days, with_panels, bare)
        assert with_panels <= ops_tabs.OVERVIEW_MAX_BYTES


def test_every_list_at_its_cap_still_fits_under_the_overview_ceiling(tmp_path, monkeypatch, seen):
    """The live files are far below the caps, so this is what proves the bound: 13 QA clusters of
    30 rows, 30 + 30 regression rows, 40 failing workflows, 15 failing tests of 15 PRs each, every
    summary at its 160-character cap. Measured when written: the page is 256,333 B and the failures panel
    120,874 B of it, against the 418,318 B ceiling."""
    long = "x" * 200
    qa = [_qa(3000 + 100 * t + i, "2026-12-18T10:00:00Z", [f"theme{t:02d}"], summary=long)
          for t in range(13) for i in range(30)] + \
         [_qa(9000 + i, "2026-12-18T10:00:00Z", [], summary=long) for i in range(30)]
    vp = [{"run": 5000 + i, "at": "2026-12-18T10:00:00Z", "sha": "abc1234"} for i in range(30)]
    rv = [{"sha": "def5678", "message": long, "at": "2026-12-18T10:00:00Z"} for _ in range(30)]
    runs = {"generated_at": GEN, "ok": True,
            "workflows": {f"wf-{i:02d}.yml": _wf(1, 1, i + 1) for i in range(40)}}
    gate = dict(GATE, open_prs=20, red_prs=list(range(1, 16)),
                by_test=[{"test": "tests/" + long + str(i), "prs": list(range(1, 16))} for i in range(15)])
    _serve(tmp_path, monkeypatch, lessons=dict(LESSONS, errors={"qa_fail": qa, "verify_production_failed": vp,
                                                                  "reverts": rv}), runs=runs, gate=gate)
    t = _get("?tab=monitoring&window=30").content
    sec = _section(t.decode(), "failures")
    assert len(_clusters(t.decode(), "qa")) == 13                        # 12 themes + untagged
    assert all(len(v["lis"]) == 25 for v in _clusters(t.decode(), "qa").values())
    assert len(_clusters(t.decode(), "workflow")["workflows with a failed run"]["lis"]) == 25
    assert len(re.findall(r"<tr><td>", _section(t.decode(), "failures-gate"))) == ops_failures.MAX_GATE_ROWS
    assert len(t) <= ops_tabs.OVERVIEW_MAX_BYTES, len(t)
    assert len(sec.encode()) < 200_000


def test_the_gate_prints_the_summary_and_caps_a_row_with_a_plus_n_more_count(tmp_path, monkeypatch, seen):
    """#2012: the red/open sentence comes whole from the module (singular and plural), and a test
    that fails on 59 PRs lists 25 of them and says how many it left out, never silently."""
    gate = dict(GATE, open_prs=1, red_prs=[7], by_test=[{"test": "tests/test_a.py::t1", "prs": [7]}])
    _serve(tmp_path, monkeypatch, gate=gate)
    sec = _section(_get("?tab=monitoring").text, "failures-gate")
    assert "1 red of 1 open PR." in _flat(sec) and "open PRs." not in _flat(sec).replace("on open PRs", "")
    assert "more</span>" not in sec
    gate = dict(GATE, open_prs=59, red_prs=list(range(1, 60)),
                by_test=[{"test": "tests/test_a.py::t1", "prs": list(range(1, 60))}])
    _serve(tmp_path, monkeypatch, gate=gate)
    sec = _section(_get("?tab=monitoring").text, "failures-gate")
    assert "59 red of 59 open PRs." in _flat(sec)
    assert sec.count("<a href=") == ops_failures.MAX_GATE_PRS
    assert f"+{59 - ops_failures.MAX_GATE_PRS} more" in sec
    assert "30-day" not in _flat(sec) and "30 days" not in _flat(sec)


def test_the_phone_rule_takes_the_bar_column_out_of_layout_without_display_none(tmp_path, monkeypatch, seen):
    """#2012: the Note column must be readable at 375px. The Bar column leaves layout by the .vh
    technique (header and cell stay in the accessibility tree), never display:none. The rendered
    fit is measured in a browser, not here: no test of this file can see a layout."""
    _serve(tmp_path, monkeypatch)
    css = next(s for s in re.findall(r"<style>(.*?)</style>", _get("?tab=monitoring").text, re.S) if ".fi-t{" in s)
    m = re.search(r"@media \(max-width:\d+px\)\{(.*?)\n\}", css, re.S)
    assert m, "no phone rule in the fi- block"
    rule = m.group(1)
    assert "nth-child(4)" in rule and "clip:rect(0 0 0 0)" in rule and "min-width:0" in rule
    assert "display:none" not in rule and "visibility:hidden" not in rule
    assert "<th scope=\"col\">Bar</th>" in _get("?tab=monitoring").text     # the header is still in the DOM
