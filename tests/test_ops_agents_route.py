"""GET /admin/ops?tab=agents, route half (#1133 slice 5, step 1).

`tests/test_ops_agents.py` covers the data. These drive the real app through TestClient and read
what the route hands the template (`ops_agents.build` is wrapped, so the dict the route computed
is captured, not re-derived) and what a visitor gets: seven 200s whatever `loop.json`,
`lessons.json` or `agents.json` hold, an unknown `?grp=` / `?window=` that is a 200 and not a 422,
zero network calls on the Agents tab, and the other six tabs unchanged by the new read.

The template half (the roster and scorecards) is the next step's; until it lands the template
ignores the `agents_tab` key, so these assert on the context and on status, not on markup.
"""
from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

import pytest

from astro_ai import agent_status, ops_agents, ops_data, ops_tabs

ROOT = Path(__file__).resolve().parent.parent
KEYS = [k for k, _ in ops_tabs.TABS]
OTHER = [k for k in KEYS if k != "agents"]
BAD_DOCS = {"absent": None, "list": "[1]", "empty": "{}", "string": '"x"', "null": "null",
            "rows-not-a-list": '{"generated_at": "2026-12-12T04:38:17Z", "rows": 5}',
            "hostile-rows": json.dumps({"generated_at": "2026-12-12T04:38:17Z", "agents": [1],
                                        "rows": [None, 5, "x", {"started": "2026-12-12T01:00:00Z",
                                                                "kind": ["x"]},
                                                 {"started": "2026-12-12T01:00:00Z", "kind": "ranked",
                                                  "minutes": "x", "agents_called": 5}]})}
CARDS = {"ok": True, "live": False, "groups": ["build", "decide"], "workflows": [], "counts": {},
         "agents": [{"id": "qa", "name": "QA", "group": "build", "state": "idle", "at": None,
                     "where": "w", "role": "r", "url": None, "detail": "d"},
                    {"id": "chief", "name": "chief", "group": "decide", "state": "idle",
                     "at": None, "where": "w", "role": "r", "url": None, "detail": "d"}]}


@pytest.fixture
def seen(monkeypatch):
    """The dicts `ops_agents.build` returned, in order, and no live GitHub reads."""
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: CARDS)
    out, real = [], ops_agents.build

    def spy(*a, **k):
        d = real(*a, **k)
        out.append(d)
        return d
    monkeypatch.setattr(ops_agents, "build", spy)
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


def _copy_measurements(dst: Path, *, loop: str | None = "", lessons: str | None = "",
                       agents: str | None = ""):
    """Every committed file, with the named three replaced (`""` keeps the real file, None drops
    it, anything else is written as given)."""
    swap = {"loop.json": loop, "lessons.json": lessons, "agents.json": agents}
    for f in (ROOT / "measurements").glob("*.json"):
        if swap.get(f.name, "") == "":
            (dst / f.name).write_text(f.read_text())
    for name, text in swap.items():
        if text:
            (dst / name).write_text(text)


@pytest.mark.parametrize("kind", list(BAD_DOCS))
@pytest.mark.parametrize("tab", KEYS)
def test_every_tab_is_200_whatever_loop_json_and_lessons_json_hold(tmp_path, monkeypatch, seen, kind, tab):
    _copy_measurements(tmp_path, loop=BAD_DOCS[kind], lessons=BAD_DOCS[kind])
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    # absent means the disk copy is missing and the CDN fallback fails, not a network wait
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    assert _get(f"/admin/ops?tab={tab}").status_code == 200
    if tab == "agents":
        assert len(seen) == 1 and seen[0]["state"] in ("unavailable", "invalid", "ok")
        assert set(seen[0]) >= {"state", "roster", "loops", "regression_repo"}
        assert seen[0]["roster"]["n_all"] == 2          # the "right now" cards do not need loop.json
        assert seen[0]["regression_repo"]["state"] == "unavailable"
    else:
        assert seen == []


@pytest.mark.parametrize("agents", [None, "[1]", "{}", '{"ok": false}'])
def test_the_agents_tab_is_200_whatever_agents_json_holds(tmp_path, monkeypatch, seen, agents):
    _copy_measurements(tmp_path, agents=agents)
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    assert _get("/admin/ops?tab=agents").status_code == 200
    by = {m["key"]: m for m in seen[0]["loops"][0]["metrics"]}
    assert by["first_pass"]["state"] == "unavail"      # only the verdict-list metric degrades
    assert by["success"]["state"] in ("ok", "few", "nm")


def test_real_files_reach_the_template_as_the_agents_tab_key(seen):
    assert _get("/admin/ops?tab=agents").status_code == 200
    d = seen[0]
    loop = json.loads((ROOT / "measurements" / "loop.json").read_text())
    lessons = json.loads((ROOT / "measurements" / "lessons.json").read_text())
    assert d["state"] == "ok" and d["window"]["days"] == 7 and d["window"]["ends_iso"] == loop["generated_at"]
    assert [c["key"] for c in d["loops"]] == ["ranked", "issue", "qa-round", "fix-pr"]
    assert d["regression_repo"]["vp_failed"] == len(lessons["errors"]["verify_production_failed"])
    assert d["regression_repo"]["reverts"] == len(lessons["errors"]["reverts"])
    assert d["roster"]["n_all"] == 2
    # the regression rate needs verify_conclusion, which `snapshot()`'s loop copy has stripped:
    # it is measurable only if the route handed the build the RAW file
    from datetime import datetime, timedelta
    cut = datetime.strptime(loop["generated_at"], "%Y-%m-%dT%H:%M:%SZ") - timedelta(days=7)
    judged = [r for r in loop["rows"] if r["kind"] == "ranked" and r["outcome"] == "shipped"
              and datetime.strptime(r["started"], "%Y-%m-%dT%H:%M:%SZ") >= cut
              and r.get("verify_conclusion") in ("success", "failure")]
    assert judged, "the committed file has no judged ranked cycle in the window; pick another"
    reg = {m["key"]: m for m in d["loops"][0]["metrics"]}["regression"]
    assert reg["state"] in ("ok", "few") and f"of {len(judged)} shipped cycles" in reg["n_text"]


def test_the_window_param_reaches_the_build(seen):
    assert _get("/admin/ops?tab=agents&window=30").status_code == 200
    assert seen[0]["window"]["days"] == 30


def test_a_picked_day_falls_back_to_seven_with_the_note(seen):
    from datetime import date
    assert _get(f"/admin/ops?tab=agents&day={date.today().isoformat()}").status_code == 200
    assert seen[0]["window"]["days"] == 7 and seen[0]["window"]["note"]


@pytest.mark.parametrize("q", ["grp=zzz&window=abc", "grp=%00&window=-1", "grp=" + "x" * 5000,
                               "grp=%3Cscript%3E&window=3650", "grp=&window="])
def test_an_unknown_grp_or_window_is_200_never_a_422(seen, q):
    r = _get(f"/admin/ops?tab=agents&{q}")
    assert r.status_code == 200, r.status_code
    assert seen[0]["roster"]["filter"] == "all" and seen[0]["roster"]["n_all"] == 2
    assert seen[0]["window"]["days"] in (1, 7, 30)


def test_grp_is_a_string_parameter_so_it_can_never_422():
    import inspect
    from astro_ai.routes import admin
    assert inspect.signature(admin.admin_ops).parameters["grp"].annotation in (str, "str")


@pytest.mark.parametrize("grp,want,rows", [("build", "build", 1), ("DECIDE", "decide", 1),
                                           ("all", "all", 2), ("operate", "all", 2)])
def test_the_group_is_picked_not_echoed(seen, grp, want, rows):
    assert _get(f"/admin/ops?tab=agents&grp={grp}").status_code == 200
    assert seen[0]["roster"]["filter"] == want and len(seen[0]["roster"]["rows"]) == rows


def test_the_agents_tab_makes_no_network_call(seen, tmp_path, monkeypatch):
    """Both files are on disk and the snapshot is set aside, so a counted `urlopen` that raises
    proves the new reads go through `_fetch`'s disk path and nothing else."""
    _copy_measurements(tmp_path)
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    snap = ops_data.snapshot()                 # built once with the network already refused
    ops_data._cache.clear()                    # the route must read its two files itself
    calls = []

    def boom(*a, **k):
        calls.append(a)
        raise AssertionError("the Agents tab must not call the network")
    monkeypatch.setattr(ops_data, "snapshot", lambda *a, **k: snap)
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    assert _get("/admin/ops?tab=agents").status_code == 200
    assert calls == [] and seen[0]["state"] == "ok" and seen[0]["regression_repo"]["state"] == "ok"


# Monitoring reads lessons.json too since #1133 slice 6 (the failure view), so it is not one of the
# tabs that must stay clear of it; `tests/test_ops_failures_route.py` pins that read.
NO_LESSONS = [t for t in OTHER if t != "monitoring"]


@pytest.mark.parametrize("tab", NO_LESSONS)
def test_the_other_six_tabs_do_not_compute_or_read_the_new_file(seen, monkeypatch, tab):
    asked = []
    real = ops_data._fetch
    monkeypatch.setattr(ops_data, "_fetch", lambda n: (asked.append(n), real(n))[1])
    assert _get(f"/admin/ops?tab={tab}").status_code == 200
    assert seen == [] and "lessons.json" not in asked


def test_lessons_json_is_read_on_the_agents_tab_only(seen, monkeypatch):
    asked = []
    real = ops_data._fetch
    monkeypatch.setattr(ops_data, "_fetch", lambda n: (asked.append(n), real(n))[1])
    assert _get("/admin/ops?tab=agents").status_code == 200
    assert asked.count("lessons.json") == 1


def test_the_other_six_tabs_are_the_same_size_with_or_without_the_file(seen, monkeypatch):
    real = ops_data._fetch

    def sizes():
        ops_data._cache.clear()
        ops_data._app_cache.clear()
        return {t: len(_get(f"/admin/ops?tab={t}").content) for t in KEYS}
    with_file = sizes()
    monkeypatch.setattr(ops_data, "_fetch", lambda n: None if n == "lessons.json" else real(n))
    without = sizes()
    for t in NO_LESSONS:
        assert abs(with_file[t] - without[t]) <= 64, (t, with_file[t], without[t])
    assert with_file["overview"] <= ops_tabs.OVERVIEW_MAX_BYTES


def test_the_new_file_is_in_the_files_that_find_the_measurements_dir():
    assert "lessons.json" in ops_data.FILES
