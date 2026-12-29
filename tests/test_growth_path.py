"""The path from a search to a regular reader is measured by rule, and a goal can name it (2026-12-29)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import growth_path as gp  # noqa: E402
import growth_split as gs  # noqa: E402

NOW, BEFORE = ["2026-11-29", "2026-12-26"], ["2026-11-01", "2026-11-28"]


def _cohorts(window, bots):
    return {"window": window, "channels": [{"channel": "Direct", "zero_cohort_sessions": bots},
                                           {"channel": "Organic Search", "zero_cohort_sessions": 0}]}


def _write(d: Path, **over) -> Path:
    """The figures of 2026-12-29, as the exports wrote them."""
    docs = {
        "ga4-trend.json": {"window": NOW, "window_prev": BEFORE,
                           "totals": {"current": {"engaged_sessions": 540}},
                           "returning": {"current": {"status": "ok", "user_days": 125, "active_user_days": 1404},
                                         "previous": {"status": "ok", "user_days": 88, "active_user_days": 839}}},
        "ga4-events.json": {"window": NOW, "truncated": False, "rows": [{"event": "kundli_generated", "count": 66}],
                            "journey_events": {"subscribe_completed": {"count": 1}}},
        "ga4-cohorts.json": _cohorts(NOW, 307), "ga4-cohorts-prev.json": _cohorts(BEFORE, 96),
        "gsc-trend-query.json": {"window": NOW, "rows": [{"query": "q", "impressions": 9, "position": 20.0}]},
    } | over
    for name, doc in docs.items():
        if doc is not None:
            (d / name).write_text(json.dumps(doc))
    return d


def _rows(d):
    return {r["stage"]: r for r in gp.stages(d)}


def test_the_figures_of_29_december(tmp_path):
    r = _rows(_write(tmp_path))
    assert (r["kundli"]["value"], r["signup"]["value"], r["return"]["value"]) == (12.2, 0.2, 11.4)
    assert r["found"]["value"] == 0 and r["found"]["target"] == 1
    assert all(r[s]["target"] > r[s]["value"] for s in gp.STAGES)
    assert [(r[s]["key_now"], r[s]["key_target"]) for s in ("kundli", "signup", "return")] == [
        (66, 93), (1, 8), (11.4, 14.8)], "a goal copies these, in its metric_key's own unit"


def test_automated_visits_do_not_read_as_readers_who_never_came_back(tmp_path):
    r = _rows(_write(tmp_path))["return"]
    assert r["of"] == 1404 - 307 and r["previous"] == 11.8, "raw it read 10.5% -> 8.9%, mostly bots"


def test_an_event_nobody_fired_is_zero_and_an_unread_one_is_not(tmp_path):
    events = {"window": NOW, "truncated": False, "rows": [{"event": "page_view", "count": 9}]}
    r = _rows(_write(tmp_path, **{"ga4-events.json": events}))["signup"]
    assert r["value"] == 0 and r["target"] > 0
    r = _rows(_write(tmp_path, **{"ga4-events.json": events | {"truncated": True}}))["signup"]
    assert r["value"] is None


@pytest.mark.parametrize("over, unread", [
    ({"ga4-cohorts.json": _cohorts(BEFORE, 307)}, {"return"}),
    ({"ga4-trend.json": [1]}, {"kundli", "signup", "return"}),
    ({"ga4-events.json": {"window": BEFORE, "truncated": False, "rows": []}}, {"kundli", "signup"}),
    ({"gsc-trend-query.json": {}}, {"found"})])
def test_a_stage_it_cannot_read_says_so_and_is_never_guessed(tmp_path, over, unread):
    r = _rows(_write(tmp_path, **over))
    assert {s for s in gp.STAGES if r[s]["value"] is None} == unread
    assert "not read" in gp.table(list(r.values()))
    assert not {gp.KEYS[s] for s in unread} & set(gs.metrics(tmp_path, {}))


@pytest.mark.parametrize("key, now, target, progress", [
    ("email_signups_28d", 1, 11, 0.0), ("kundlis_28d", 66, 86, 0.0), ("returning_share_28d", 11.4, 14.8, 0.0)])
def test_a_goal_on_what_happens_after_the_visit_has_a_meter(tmp_path, key, now, target, progress):
    assert key in gs.METRIC_KEYS and key in gp.KEYS.values()
    measured = gs.metrics(_write(tmp_path), {})
    goal = {"id": "g1", "goal": "g", "metric_key": key, "baseline": now, "target": target, "issues": []}
    assert gs.progress(goal, measured, {}) == {"current": now, "progress": progress, "basis": key}


def test_chief_reads_the_path_and_sets_one_goal_on_it(tmp_path, capsys):
    (tmp_path / "loop.json").write_text('{"rows": []}')
    _write(tmp_path)

    def gh(args):
        return "" if "--jq" in args else "[]"
    assert gs.main(["--loop", str(tmp_path / "loop.json"), "--measurements", str(tmp_path), "--repo", "o/r"], gh=gh) == 0
    path = json.loads(capsys.readouterr().out)["path"]
    assert [r["stage"] for r in path] == list(gp.STAGES)
    rules = " ".join((ROOT / ".claude" / "agents" / "chief.md").read_text().split())
    assert "One weekly goal is about what happens AFTER the visit" in rules
    assert all(f"`{s}`" in rules.split("AFTER the visit")[1][:700] for s in gp.STAGES)
