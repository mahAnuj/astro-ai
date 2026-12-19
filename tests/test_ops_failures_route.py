"""GET /admin/ops?tab=monitoring, route half (#1133 slice 6, step 1).

`tests/test_ops_failures.py` covers the data. These drive the real app through TestClient and
read what the route hands the template (`ops_failures.build` is wrapped, so the dict the route
computed is captured, not re-derived): a dict on the Monitoring tab and nothing on the other six,
zero network calls with the files on disk, a 200 whatever the three files hold, and the window
rule following `?window=` / `?day=`.

The template half is `tests/test_ops_failures_page.py` (#1133 slice 6b): `admin_ops.html` draws
the dict as two panels on this tab. These assert on the context and on status, not on markup.
"""
from __future__ import annotations

import json
import os
import urllib.request
from datetime import date
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_data, ops_failures, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "monitoring"]
FILES3 = ("lessons.json", "gate_failures.json", "workflow-runs.json")
BAD = {"absent": None, "list": "[1]", "empty": "{}", "string": '"x"', "null": "null",
       "lists-not-lists": json.dumps({"errors": {"qa_fail": 5, "reverts": "x"}, "workflows": [],
                                      "by_test": {}, "red_prs": 3})}
CARDS = {"ok": True, "live": False, "groups": [], "workflows": [], "counts": {}, "agents": []}


@pytest.fixture
def seen(monkeypatch):
    """The dicts `ops_failures.build` returned, in order, and no live GitHub reads."""
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: CARDS)
    out, real = [], ops_failures.build

    def spy(*a, **k):
        d = real(*a, **k)
        out.append(d)
        return d
    monkeypatch.setattr(ops_failures, "build", spy)
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield out
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _get(path):
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return TestClient(app).get(path, auth=("admin", pw))


def _copy(dst: Path, **swap):
    """Every committed file; the named ones replaced (a string) or dropped (None)."""
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name not in swap:
            (dst / f.name).write_text(f.read_text())
    for name, text in swap.items():
        if text is not None:
            (dst / name).write_text(text)


def _offline(monkeypatch, calls=None):
    def boom(*a, **k):
        if calls is not None:
            calls.append(a)
        raise OSError("offline")
    monkeypatch.setattr(urllib.request, "urlopen", boom)


def test_failures_is_a_dict_on_monitoring_and_none_on_the_other_six(seen, monkeypatch):
    got = {}
    real_tr = None
    from astro_ai.routes import deps
    real_tr = deps.templates.TemplateResponse

    def spy(request, name, ctx, *a, **k):
        got[ctx.get("tab")] = ctx.get("failures", "MISSING")
        return real_tr(request, name, ctx, *a, **k)
    monkeypatch.setattr(deps.templates, "TemplateResponse", spy)
    for t in KEYS:
        assert _get(f"/admin/ops?tab={t}").status_code == 200
    assert isinstance(got["monitoring"], dict)
    assert all(got[t] is None for t in OTHER), {t: got[t] for t in OTHER}
    assert len(seen) == 1                                  # built once, only for monitoring


def test_real_files_reach_the_build_and_equal_the_files(seen):
    assert _get("/admin/ops?tab=monitoring&window=30").status_code == 200
    d = seen[0]
    cats = {c["key"]: c for c in d["categories"]}
    lessons = json.loads((ROOT / "measurements" / "lessons.json").read_text())
    assert cats["qa"]["total"] == len(lessons["errors"]["qa_fail"]) > 0  # live file: never pin the count
    errs = lessons["errors"]
    assert cats["regression"]["total"] == (len(errs["verify_production_failed"])
                                           + len(errs["reverts"]))  # live file: never pin the count
    runs = json.loads((ROOT / "measurements" / "workflow-runs.json").read_text())
    assert cats["workflow"]["total"] == sum(
        w["counts"]["30"]["failure"] for n, w in runs["workflows"].items()
        if not n.startswith("zz-probe-"))
    assert d["gate"]["state"] in ("none_red", "red", "red_unnamed", "logs_not_fetched")


def test_the_failure_categories_follow_the_window_on_the_route(seen):
    for days in (1, 7, 30):
        assert _get(f"/admin/ops?tab=monitoring&window={days}").status_code == 200
        d = seen[-1]
        cats = {c["key"]: c for c in d["categories"]}
        want = "last 1 day" if days == 1 else f"last {days} days"
        assert [cats[k]["window_text"] for k in ("qa", "regression", "workflow")] == [want] * 3
        assert d["window"]["days"] == days and d["window"]["label"] == want
        assert cats["workflow"]["link"] == f"?tab=workflows&window={days}"
    assert len(seen) == 3


def test_a_picked_day_on_the_route_uses_seven_days_and_says_so(seen):
    assert _get(f"/admin/ops?tab=monitoring&window=30&day={date.today().isoformat()}").status_code == 200
    d = seen[0]
    assert d["window"]["days"] == 7 and "picked day does not apply" in d["window"]["note"]


def test_zero_network_calls_with_the_files_on_disk(seen, monkeypatch):
    calls: list = []
    _offline(monkeypatch, calls)
    assert _get("/admin/ops?tab=monitoring").status_code == 200
    assert calls == [] and len(seen) == 1
    assert seen[0]["categories"][0]["state"] == "ok"


def test_the_default_window_does_not_chart_app_errors_and_window_30_may(seen):
    _get("/admin/ops?tab=monitoring")
    app7 = {c["key"]: c for c in seen[0]["categories"]}["app"]
    assert app7["state"] in ("not_charted_at_this_window", "unavailable")
    if app7["state"] == "not_charted_at_this_window":
        assert app7["total"] is None
    ops_data._app_cache.clear()
    _get("/admin/ops?tab=monitoring&window=30")
    app30 = {c["key"]: c for c in seen[1]["categories"]}["app"]
    assert app30["state"] in ("ok", "unavailable")         # unavailable only where nothing is recorded


def test_a_picked_day_is_never_charted(seen):
    _get(f"/admin/ops?tab=monitoring&window=30&day={date.today().isoformat()}")
    app = {c["key"]: c for c in seen[0]["categories"]}["app"]
    assert app["state"] != "ok" and app["total"] is None


@pytest.mark.parametrize("kind", list(BAD))
@pytest.mark.parametrize("name", FILES3)
def test_one_bad_file_is_a_200_and_a_fully_keyed_dict(tmp_path, monkeypatch, seen, kind, name):
    _copy(tmp_path, **{name: BAD[kind]})
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    _offline(monkeypatch)
    assert _get("/admin/ops?tab=monitoring").status_code == 200
    d = seen[0]
    assert len(d["categories"]) == 4 and d["gate"]["state"]


def test_all_three_files_absent_is_a_200_and_every_file_category_unavailable(tmp_path, monkeypatch, seen):
    _copy(tmp_path, **{n: None for n in FILES3})
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    _offline(monkeypatch)
    assert _get("/admin/ops?tab=monitoring").status_code == 200
    cats = {c["key"]: c for c in seen[0]["categories"]}
    assert all(cats[k]["state"] == "unavailable" and cats[k]["total"] is None
               for k in ("qa", "regression", "workflow"))
    assert seen[0]["gate"]["state"] == "unavailable"


def test_the_new_file_is_in_the_files_that_find_the_measurements_dir():
    assert "gate_failures.json" in ops_data.FILES


def test_the_other_tabs_never_build_the_failure_view(seen):
    for t in OTHER:
        assert _get(f"/admin/ops?tab={t}").status_code == 200
    assert seen == []
