"""GET /admin/ops?tab=analytics&sub=..., route half (#1133 slice 7a, step 1).

`tests/test_ops_analytics.py` covers the data. These drive the real app through TestClient and read
what the route hands the template (the context is captured, not re-derived): `analytics` is a dict
on the Analytics tab and None on the other six, `a_sub` is always a valid key, `lessons.json` is
fetched on `sub=impact` and nowhere else on this tab (and on no other tab for this feature), a
bad `?sub=` is a 200, and nothing touches the network or storage with the files on disk.

The template half is a later step (`tests/test_ops_analytics_page.py`).
"""
from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_analytics, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "analytics"]
CARDS = {"ok": True, "live": False, "groups": [], "workflows": [], "counts": {}, "agents": []}


@pytest.fixture
def seen(monkeypatch):
    """Per request: the context's `analytics` and `a_sub`, and every file name `_fetch` was asked for."""
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: CARDS)
    from astro_ai.routes import deps
    rec = {"ctx": [], "fetched": []}
    real_tr, real_fetch = deps.templates.TemplateResponse, ops_data._fetch

    def spy_tr(request, name, ctx, *a, **k):
        if name == "admin_ops.html":
            rec["ctx"].append((ctx.get("tab"), ctx.get("analytics", "MISSING"),
                               ctx.get("a_sub", "MISSING")))
        return real_tr(request, name, ctx, *a, **k)

    def spy_fetch(name):
        rec["fetched"].append(name)
        return real_fetch(name)
    monkeypatch.setattr(deps.templates, "TemplateResponse", spy_tr)
    monkeypatch.setattr(ops_data, "_fetch", spy_fetch)
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield rec
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _get(path):
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return TestClient(app).get(path, auth=("admin", pw))


def _offline(monkeypatch, calls=None):
    def boom(*a, **k):
        if calls is not None:
            calls.append(a)
        raise OSError("offline")
    monkeypatch.setattr(urllib.request, "urlopen", boom)


@pytest.mark.parametrize("q", ["", "&sub=overview", "&sub=impact", "&sub=cost", "&sub=zzz",
                               "&sub=", "&sub=IMPACT", "&sub=%00", "&sub=impact&sub=cost",
                               "&sub=%3Cscript%3E"])
def test_every_sub_value_is_a_200_never_a_422(seen, q):
    assert _get(f"/admin/ops?tab=analytics{q}").status_code == 200


def test_analytics_is_a_dict_on_its_tab_and_none_on_the_other_six(seen):
    for t in KEYS:
        assert _get(f"/admin/ops?tab={t}").status_code == 200
    got = {t: (a, s) for t, a, s in seen["ctx"]}
    assert isinstance(got["analytics"][0], dict) and got["analytics"][1] == "overview"
    assert all(got[t][0] is None for t in OTHER), {t: got[t] for t in OTHER}
    assert all(got[t][1] == "overview" for t in OTHER)


@pytest.mark.parametrize("q,want", [("", "overview"), ("&sub=impact", "impact"),
                                    ("&sub=cost", "cost"), ("&sub=zzz", "overview"),
                                    ("&sub=Impact", "overview")])
def test_a_sub_reaches_the_context_validated(seen, q, want):
    _get(f"/admin/ops?tab=analytics{q}")
    tab, analytics, a_sub = seen["ctx"][0]
    assert a_sub == want and analytics["sub"] == want
    assert sum(1 for l in analytics["sub_links"] if l["current"]) == 1
    assert [l["key"] for l in analytics["sub_links"]] == [k for k, _ in ops_analytics.SUBS]


def test_lessons_json_is_fetched_only_for_the_impact_sub_of_the_analytics_tab(seen):
    counts = {}
    for path in [f"/admin/ops?tab={t}" for t in OTHER] + [
            "/admin/ops?tab=analytics", "/admin/ops?tab=analytics&sub=cost",
            "/admin/ops?tab=analytics&sub=zzz", "/admin/ops?tab=analytics&sub=impact"]:
        before = len(seen["fetched"])
        ops_data._cache.pop("lessons.json", None)             # so a read would show as a fetch
        assert _get(path).status_code == 200
        counts[path] = seen["fetched"][before:].count("lessons.json")
    assert counts["/admin/ops?tab=analytics&sub=impact"] == 1
    # `agents`, `monitoring` and the Cycle Detail page read it for their own reasons; nothing
    # else, and in particular no other Analytics sub-tab, does.
    reads = {p for p, n in counts.items() if n}
    assert reads == {"/admin/ops?tab=agents", "/admin/ops?tab=monitoring",
                     "/admin/ops?tab=analytics&sub=impact"}, counts


def test_impact_builds_from_the_committed_file_and_the_counts_match(seen):
    _get("/admin/ops?tab=analytics&sub=impact")
    d = seen["ctx"][0][1]
    lessons = json.loads((ROOT / "measurements" / "lessons.json").read_text())
    assert d["impact"]["state"] == "ok" and d["impact"]["n"] == len(lessons["outcomes"])
    assert d["organic"] is None


def test_overview_builds_the_organic_view_and_reads_no_extra_file(seen):
    _get("/admin/ops?tab=analytics")
    d = seen["ctx"][0][1]
    assert d["organic"]["state"] == "ok" and d["impact"] is None
    assert "lessons.json" not in seen["fetched"]


def test_zero_network_calls_with_the_files_on_disk(seen, monkeypatch):
    calls: list = []
    _offline(monkeypatch, calls)
    for q in ("", "&sub=impact", "&sub=cost"):
        assert _get(f"/admin/ops?tab=analytics{q}").status_code == 200
    assert calls == []


def test_the_new_view_never_touches_storage(seen, monkeypatch):
    from astro_ai import storage

    def boom(*a, **k):
        raise AssertionError("storage touched by the Analytics sub-tabs")
    for fn in ("get", "put", "get_blob", "put_blob"):
        if hasattr(storage, fn):
            monkeypatch.setattr(storage, fn, boom)
    for q in ("", "&sub=impact", "&sub=cost"):
        assert _get(f"/admin/ops?tab=analytics{q}").status_code == 200


def test_an_unreadable_lessons_file_is_a_200_and_unavailable_not_zero(seen, tmp_path, monkeypatch):
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name != "lessons.json":
            (tmp_path / f.name).write_text(f.read_text())
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    _offline(monkeypatch)
    assert _get("/admin/ops?tab=analytics&sub=impact").status_code == 200
    imp = seen["ctx"][0][1]["impact"]
    assert imp["state"] == "unavailable" and imp["n"] is None and imp["counts"] == []


def test_the_cost_files_are_fetched_only_on_the_cost_sub_and_lessons_only_on_impact(seen):
    """#1133 slice 7b: `llm-usage.json` is read on `sub=cost` and nowhere else. `claude_usage.json`
    is also read by `snapshot()` on every tab (the Overview strip), so what is pinned is that the
    Cost sub-tab makes ONE extra `_fetch` of it for its readings and no other sub does."""
    n: dict[str, dict[str, int]] = {}
    for sub in ("overview", "impact", "cost", "zzz"):
        before = len(seen["fetched"])
        for name in ("llm-usage.json", "claude_usage.json", "lessons.json"):
            ops_data._cache.pop(name, None)
        assert _get(f"/admin/ops?tab=analytics&sub={sub}").status_code == 200
        got = seen["fetched"][before:]
        n[sub] = {f: got.count(f) for f in ("llm-usage.json", "claude_usage.json", "lessons.json")}
    assert n["cost"]["llm-usage.json"] == 1
    assert all(n[s]["llm-usage.json"] == 0 for s in ("overview", "impact", "zzz")), n
    assert n["cost"]["claude_usage.json"] == n["overview"]["claude_usage.json"] + 1, n
    assert n["impact"]["lessons.json"] == 1 and n["cost"]["lessons.json"] == 0, n
    for t in OTHER:
        before = len(seen["fetched"])
        assert _get(f"/admin/ops?tab={t}").status_code == 200
        assert "llm-usage.json" not in seen["fetched"][before:], t


def test_cost_builds_both_views_from_the_committed_files(seen):
    _get("/admin/ops?tab=analytics&sub=cost")
    d = seen["ctx"][0][1]
    llm = json.loads((ROOT / "measurements" / "llm-usage.json").read_text())
    assert d["cost"]["llm"]["state"] == "ok" and d["cost"]["llm"]["calls_text"] == f"{llm['total_calls']:,}"
    assert d["cost"]["quota"]["state"] == "ok" and d["organic"] is None and d["impact"] is None
