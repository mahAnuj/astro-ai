"""GET /admin/ops?tab=workflows, route half (#1133 slice 4b, step 2).

`tests/test_ops_workflows.py` covers the data. These drive the real app through TestClient and
read what the route hands the template (`ops_workflows.build` is wrapped, so the dict the
route computed is captured, not re-derived) and what a visitor gets: seven 200s whatever
`workflow-runs.json` holds, an unknown `?wf=`/`?window=` that is a 200 and not a 422, zero
network calls on the Workflows tab, and the other six tabs unchanged by the new read.

The template half (the three panels) is the next step's; until it lands the template ignores
the `workflows` key, so these assert on the context and on status, not on markup.
"""
from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_data, ops_tabs, ops_workflows

ROOT = Path(__file__).resolve().parent.parent
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "workflows"]
BAD_DOCS = {"absent": None, "list": "[1]", "empty": "{}", "not-ok": '{"ok": false}',
            "invalid": '{"ok": false, "why": "invalid"}'}


@pytest.fixture
def seen(monkeypatch):
    """The dicts `ops_workflows.build` returned, in order, and no live GitHub reads."""
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: {"ok": False, "agents": []})
    out, real = [], ops_workflows.build

    def spy(*a, **k):
        d = real(*a, **k)
        out.append(d)
        return d
    monkeypatch.setattr(ops_workflows, "build", spy)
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


def _copy_measurements(dst: Path, *, runs: str | None):
    for f in (ROOT / "measurements").glob("*.json"):
        if f.name != "workflow-runs.json":
            (dst / f.name).write_text(f.read_text())
    if runs is not None:
        (dst / "workflow-runs.json").write_text(runs)


@pytest.mark.parametrize("kind", list(BAD_DOCS))
@pytest.mark.parametrize("tab", KEYS)
def test_every_tab_is_200_whatever_workflow_runs_json_holds(tmp_path, monkeypatch, seen, kind, tab):
    _copy_measurements(tmp_path, runs=BAD_DOCS[kind])
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    # absent means the disk copy is missing and the CDN fallback fails, not a network wait
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    assert _get(f"/admin/ops?tab={tab}").status_code == 200
    if tab == "workflows":
        assert len(seen) == 1 and seen[0]["state"] in ("unavailable", "invalid")
        assert seen[0]["donut"]["total"] is None
        assert seen[0]["table"]["n_all"] > 0        # agents.json still lists its rows
    else:
        assert seen == []


def test_real_files_reach_the_template_as_the_workflows_key(seen):
    assert _get("/admin/ops?tab=workflows").status_code == 200
    d = seen[0]
    runs = json.loads((ROOT / "measurements" / "workflow-runs.json").read_text())
    expect = sum(w["counts"]["7"]["total"] for n, w in runs["workflows"].items()
                 if not n.startswith("zz-probe-") and w["counts"] is not None)
    assert d["state"] == "ok" and d["window"]["days"] == 7
    assert len(d["table"]["rows"]) == 19
    assert sum(s["count"] for s in d["donut"]["segments"]) == d["donut"]["total"] == expect
    assert d["donut"]["total"] == sum(r["runs"]["n"] for r in d["table"]["rows"] if r["runs"]["n"] is not None)
    assert len(d["deployments"]["rows"]) == len(runs["deployments"]["runs"])


def test_the_window_param_reaches_the_build(seen):
    assert _get("/admin/ops?tab=workflows&window=30").status_code == 200
    assert seen[0]["window"]["days"] == 30


def test_a_picked_day_falls_back_to_seven_with_the_note(seen):
    from datetime import date
    assert _get(f"/admin/ops?tab=workflows&day={date.today().isoformat()}").status_code == 200
    assert seen[0]["window"]["days"] == 7 and seen[0]["window"]["note"]


@pytest.mark.parametrize("q", ["wf=zzz&window=abc", "wf=%00&window=-1", "wf=" + "x" * 5000,
                               "wf=paused&window=3650", "wf=&window="])
def test_an_unknown_wf_or_window_is_200_never_a_422(seen, q):
    r = _get(f"/admin/ops?tab=workflows&{q}")
    assert r.status_code == 200, r.status_code
    assert seen[0]["table"]["filter"] in ("all", "paused")
    assert seen[0]["window"]["days"] in (1, 7, 30)


def test_wf_is_a_string_parameter_so_it_can_never_422():
    import inspect
    from astro_ai.routes import admin
    assert inspect.signature(admin.admin_ops).parameters["wf"].annotation in (str, "str")


@pytest.mark.parametrize("wf,want", [("paused", "paused"), ("ACTIVE", "active"), ("all", "all"),
                                     ("nope", "all")])
def test_the_filter_is_picked_not_echoed(seen, wf, want):
    assert _get(f"/admin/ops?tab=workflows&wf={wf}").status_code == 200
    assert seen[0]["table"]["filter"] == want


def test_the_workflows_tab_makes_no_network_call(seen, tmp_path, monkeypatch):
    """Both files are on disk and the snapshot is set aside, so a counted `urlopen` that raises
    proves the new read goes through `_fetch`'s disk path and nothing else."""
    _copy_measurements(tmp_path, runs=(ROOT / "measurements" / "workflow-runs.json").read_text())
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    snap = ops_data.snapshot()                 # built once with the network already refused
    ops_data._cache.clear()                    # the route must read its two files itself
    calls = []

    def boom(name):
        def f(*a, **k):
            calls.append(name)
            raise AssertionError(f"{name} must not be called by the Workflows tab")
        return f
    monkeypatch.setattr(ops_data, "snapshot", lambda *a, **k: snap)
    monkeypatch.setattr(urllib.request, "urlopen", boom("urlopen"))
    assert _get("/admin/ops?tab=workflows").status_code == 200
    assert calls == [] and seen[0]["state"] == "ok"


# Monitoring reads workflow-runs.json too since #1133 slice 6 (the failure view), so it is not one of
# the tabs that must stay clear of it; `tests/test_ops_failures_route.py` pins that read.
NO_RUNS = [t for t in OTHER if t != "monitoring"]


@pytest.mark.parametrize("tab", NO_RUNS)
def test_the_other_six_tabs_do_not_compute_or_read_the_new_file(seen, monkeypatch, tab):
    asked = []
    real = ops_data._fetch
    monkeypatch.setattr(ops_data, "_fetch", lambda n: (asked.append(n), real(n))[1])
    assert _get(f"/admin/ops?tab={tab}").status_code == 200
    assert seen == [] and "workflow-runs.json" not in asked


def test_the_other_six_tabs_are_the_same_size_with_or_without_the_file(seen, monkeypatch):
    real = ops_data._fetch

    def sizes():
        ops_data._cache.clear()
        ops_data._app_cache.clear()
        return {t: len(_get(f"/admin/ops?tab={t}").content) for t in KEYS}
    with_file = sizes()
    monkeypatch.setattr(ops_data, "_fetch", lambda n: None if n == "workflow-runs.json" else real(n))
    without = sizes()
    for t in NO_RUNS:
        assert abs(with_file[t] - without[t]) <= 64, (t, with_file[t], without[t])
    assert with_file["workflows"] <= without["workflows"] + 30_000
    assert with_file["workflows"] <= ops_tabs.OVERVIEW_MAX_BYTES
    assert with_file["overview"] <= ops_tabs.OVERVIEW_MAX_BYTES
