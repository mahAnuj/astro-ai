"""GET /admin/ops/cycle/<run_id> (#1133 slice 3a, step 3: the route, the links, the annotation).

`tests/test_ops_cycle.py` covers the data, `tests/test_ops_cycle_page.py` the template. These
drive the real app through TestClient with `OPS_MEASUREMENTS_DIR` pointing at a fixture, and
read what a visitor gets: 200 for a real run, 404 (the app's own page, nothing echoed) for a
malformed or unknown id, 401 before either, and a 200 "unavailable" page, never a 5xx, when
loop.json cannot be read.

ZERO NETWORK is proved, not asserted in prose: `ops_data.snapshot`, `agent_status.snapshot` and
`urllib.request.urlopen` are replaced by functions that count and raise, and the page must
still be 200 with a count of 0 (both files are on disk, so `_fetch` never leaves the machine).
"""
from __future__ import annotations

import json
import os
import re
import urllib.request

import pytest

from astro_ai import agent_status, ops_cycle, ops_data, ops_tabs

KEYS = [k for k, _ in ops_tabs.TABS]
NEVER_ID = ["abc", "0", "-1", "-1001", "1.5", "%00", "1" * 40, "%2e%2e%2fx", "..%2fx",
            "%D9%A1%D9%A2%D9%A3", "%EF%BC%91%EF%BC%90", "01001", "1001abc", "%201001", "1001%20"]


def _row(run, **kw):
    r = {"run": run, "workflow": "agent-work", "started": "2026-11-28T10:00:00Z",
         "trigger": "schedule", "conclusion": "success", "minutes": 30.0, "issue": 500, "pr": 600,
         "pr_merged": True, "outcome": "shipped", "attribution": "receipt", "kind": "ranked",
         "owner_helped": False}
    r.update(kw)
    return r


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    """A measurements dir holding the two files the route reads."""
    rows = [_row(1001), _row(1002, pr=601, outcome="failed", conclusion="failure"),
            _row(2002, workflow="agent-measure", pr=None, issue=None, kind=None)]
    (tmp_path / "loop.json").write_text(json.dumps({"ok": True, "rows": rows}))
    (tmp_path / "lessons.json").write_text(json.dumps({"outcomes": []}))
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    yield tmp_path
    ops_data._cache.clear()
    ops_data._app_cache.clear()


def _client():
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    return TestClient(app)


def _get(path, auth=True):
    from astro_ai.routes import deps
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return _client().get(path, auth=("admin", pw) if auth else None)


def test_a_real_run_is_200_and_the_page_is_noindex_and_says_which_run(mdir):
    r = _get("/admin/ops/cycle/1001")
    assert r.status_code == 200
    assert "1001" in r.text
    assert '<meta name="robots" content="noindex, nofollow">' in r.text
    assert 'href="/admin/ops?tab=runs"' in r.text


def test_a_failed_cycle_is_still_a_cycle_page(mdir):
    assert _get("/admin/ops/cycle/1002").status_code == 200


@pytest.mark.parametrize("bad", NEVER_ID)
def test_a_malformed_id_is_404_with_the_apps_own_page(mdir, bad):
    r = _get("/admin/ops/cycle/" + bad)
    assert r.status_code == 404, bad
    assert "text/html" in r.headers["content-type"]


def test_the_id_is_echoed_only_as_the_request_path_the_shared_404_page_always_writes():
    # base.html writes `request.url.path` into canonical, og:url, hreflang and the language
    # form's `next`, autoescaped, for EVERY unknown URL on the site (the app's own behaviour,
    # not this route's). What this route controls is that it adds nothing else: once the path
    # itself is removed the id appears nowhere, in the body or in any header.
    for marker in ("zq7xmarker", "1001zq7xmarker", "99999zq7xmarker"):
        r = _get("/admin/ops/cycle/" + marker)
        assert r.status_code == 404
        rest = r.text.replace("/admin/ops/cycle/" + marker, "")
        assert marker not in rest
        assert not any(marker in v for v in r.headers.values())


def test_an_unused_valid_id_is_404(mdir):
    assert _get("/admin/ops/cycle/999999").status_code == 404


def test_a_workflow_run_that_is_not_an_agent_work_cycle_is_404(mdir):
    # 2002 is in loop.json but is an agent-measure row: it has no cycle, and nothing links to it.
    assert _get("/admin/ops/cycle/2002").status_code == 404


def test_without_credentials_it_is_401_for_a_real_id_and_for_a_bad_one(mdir):
    assert _get("/admin/ops/cycle/1001", auth=False).status_code == 401
    # Auth runs before the id is looked at, so a probe cannot tell a real id from a fake one.
    assert _get("/admin/ops/cycle/abc", auth=False).status_code == 401
    assert _get("/admin/ops/cycle/999999", auth=False).status_code == 401


def test_a_missing_loop_json_is_200_unavailable_never_a_5xx(tmp_path, monkeypatch):
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))      # an empty dir
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    r = _get("/admin/ops/cycle/1001")
    assert r.status_code == 200
    assert "unavailable: loop.json could not be read" in r.text
    ops_data._cache.clear()


@pytest.mark.parametrize("body", ["[1, 2]", '"x"', "5", "{not json", '{"rows": 5}', '{"rows": "x"}'])
def test_a_loop_json_that_is_not_an_object_with_rows_is_200_unavailable(tmp_path, monkeypatch, body):
    (tmp_path / "loop.json").write_text(body)
    (tmp_path / "lessons.json").write_text("{}")
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    r = _get("/admin/ops/cycle/1001")
    assert r.status_code == 200, body
    assert "unavailable" in r.text
    ops_data._cache.clear()


def test_a_missing_lessons_json_still_renders_the_cycle(mdir, monkeypatch):
    (mdir / "lessons.json").unlink()
    monkeypatch.setattr(urllib.request, "urlopen",
                        lambda *a, **k: (_ for _ in ()).throw(OSError("offline")))
    ops_data._cache.clear()
    r = _get("/admin/ops/cycle/1001")
    assert r.status_code == 200 and "1001" in r.text


def test_the_page_makes_no_network_call_and_never_builds_a_snapshot(mdir, monkeypatch):
    calls = []

    def boom(name):
        def f(*a, **k):
            calls.append(name)
            raise AssertionError(f"{name} must not be called by the cycle page")
        return f
    monkeypatch.setattr(ops_data, "snapshot", boom("ops_data.snapshot"))
    monkeypatch.setattr(agent_status, "snapshot", boom("agent_status.snapshot"))
    monkeypatch.setattr(urllib.request, "urlopen", boom("urlopen"))
    for path in ("/admin/ops/cycle/1001", "/admin/ops/cycle/1002"):
        assert _get(path).status_code == 200
    assert calls == []


def test_the_route_is_typed_str_so_a_bad_id_can_never_be_a_422(mdir):
    import inspect
    from astro_ai.routes import admin
    ann = inspect.signature(admin.admin_ops_cycle).parameters["run_id"].annotation
    assert ann in (str, "str")            # `int` would answer /abc with FastAPI's 422
    for bad in NEVER_ID:
        assert _get("/admin/ops/cycle/" + bad).status_code != 422, bad


@pytest.mark.parametrize("tab", KEYS)
def test_every_tab_is_still_200(tab):
    assert _get(f"/admin/ops?tab={tab}").status_code == 200


def test_overview_stays_under_its_byte_cap():
    n = len(_get("/admin/ops?tab=overview").content)
    assert n <= ops_tabs.OVERVIEW_MAX_BYTES, n


# --- the today tiles carry a `cycle` the sheet can link --------------------------------------

def _blob(html: str) -> dict:
    m = re.search(r'<script type="application/json" id="ops-data">(.*?)</script>', html, re.S)
    return json.loads(m.group(1).replace("<\\/", "</"))


def test_today_rows_are_annotated_as_copies_and_the_shared_rows_are_never_touched(mdir, monkeypatch):
    real = ops_data.snapshot
    shipped = [{"pr": 600, "title": "t", "merged_at": "2026-11-28T10:25:00Z"},
               {"pr": 9999, "title": "no cycle", "merged_at": "2026-11-28T10:26:00Z"}]
    failed = [{"run": 1002, "workflow": "agent-work"}, {"run": 2002, "workflow": "agent-measure"},
              {"run": 777, "workflow": "agent-work"}]
    before = json.dumps([shipped, failed], sort_keys=True)

    def wrapped(*a, **k):
        o = dict(real(*a, **k))
        o["loop"] = {**o["loop"], "rows": [_row(1001), _row(1002, pr=601), _row(2002, workflow="agent-measure", pr=None)],
                     "today_shipped": shipped, "today_failed": failed, "today_live": True}
        return o
    monkeypatch.setattr(ops_data, "snapshot", wrapped)
    monkeypatch.setattr(agent_status, "snapshot", lambda *a, **k: {"ok": False, "cards": []})
    d = _blob(_get("/admin/ops?tab=overview").text)
    assert [r.get("cycle") for r in d["today_shipped"]] == [1001, None]
    assert [r.get("cycle") for r in d["today_failed"]] == [1002, None, None]
    # copies: the cached lists the route was handed are byte-identical afterwards
    assert json.dumps([shipped, failed], sort_keys=True) == before
    assert all("cycle" not in r for r in shipped + failed)


def test_a_no_pr_cycle_page_has_13_not_applicable_rows_and_no_not_collected(tmp_path, monkeypatch):
    """#1652's own metric: `grep -c "not collected for this cycle"` was 13 on such a page."""
    (tmp_path / "loop.json").write_text(json.dumps({"ok": True, "rows": [
        _row(3003, pr=None, pr_merged=None, outcome="nothing"), _row(1001)]}))
    (tmp_path / "lessons.json").write_text(json.dumps({"outcomes": []}))
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(tmp_path))
    ops_data._cache.clear()
    ops_data._app_cache.clear()
    r = _get("/admin/ops/cycle/3003")
    assert r.status_code == 200
    assert r.text.count("not collected for this cycle") == 0
    assert r.text.count("not applicable: this cycle has no PR") == 13
    assert r.text.count('data-kind="na"') == 13
    # a PR cycle whose row lacks the keys is still a collector gap, 13 times
    pr_page = _get("/admin/ops/cycle/1001").text
    assert pr_page.count("not collected for this cycle") == 13 and "not applicable: this" not in pr_page
    ops_data._cache.clear()
    ops_data._app_cache.clear()
