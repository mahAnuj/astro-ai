"""The night's figures are saved without a report, and a night that saved none is an alarm (2027-01-02)."""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


sf, det = _load("save_figures"), _load("detect_ops_regressions")
OLD, NEW = "2026-12-30T02:21:18Z", "2027-01-02T02:24:26Z"
NOW = datetime(2027, 1, 2, 5, 0, tzinfo=timezone.utc)


def _dirs(tmp_path, report=None, stamp=NEW, **files):
    src, out = tmp_path / "src", tmp_path / "out"
    src.mkdir(), out.mkdir()
    for name, text in files.items():
        (src / f"{name}.json").write_text(text)
        (out / f"{name}.json").write_text('{"night": "before"}')
    if stamp:
        (src / "generated-at.txt").write_text(stamp + "\n")
    if report is not None:
        (src / "report.md").write_text(report)
    (out / "figures.json").write_text(json.dumps({"files": {"ga4.json": OLD, "latest.md": OLD}}))
    return src, out


def _ages(out):
    return json.loads((out / "figures.json").read_text())["files"]


def test_figures_are_saved_on_a_night_with_no_report(tmp_path):
    src, out = _dirs(tmp_path, ga4='{"night": "tonight"}')
    assert sf.save(src, out) == (["ga4.json"], [])
    assert json.loads((out / "ga4.json").read_text()) == {"night": "tonight"}
    assert _ages(out) == {"ga4.json": NEW, "latest.md": OLD}, "the missing report keeps its old date"


def test_a_written_report_is_dated_and_an_empty_one_is_not(tmp_path):
    src, out = _dirs(tmp_path, report="# Report")
    sf.save(src, out)
    assert _ages(out)["latest.md"] == NEW
    (src / "report.md").write_text("")
    (out / "figures.json").unlink()
    sf.save(src, out)
    assert "latest.md" not in _ages(out)


@pytest.mark.parametrize("bad", ["", '{"rows": [', "{}", "[]"])
def test_a_cut_off_file_never_replaces_a_good_one(bad, tmp_path, capsys):
    """`> /tmp/ga4.json` leaves an empty file when the fetch fails."""
    src, out = _dirs(tmp_path, ga4=bad)
    assert sf.main(["x", "--src", str(src), "--out", str(out)]) == 0
    assert json.loads((out / "ga4.json").read_text()) == {"night": "before"} and _ages(out)["ga4.json"] == OLD
    assert "::warning::ga4.json" in capsys.readouterr().out


def test_a_refresh_with_no_analyst_run_changes_nothing(tmp_path):
    src, out = _dirs(tmp_path, stamp=None, ga4='{"night": "tonight"}')
    before = (out / "figures.json").read_text()
    assert sf.save(src, out) is None and sf.save(tmp_path / "absent", out) is None
    assert (out / "figures.json").read_text() == before


def test_the_weekly_audit_is_saved_but_never_counted_as_late(tmp_path):
    src, out = _dirs(tmp_path, **{"ask-audit": '{"n": 3}'})
    assert sf.save(src, out)[0] == ["ask-audit.json"] and "ask-audit.json" not in _ages(out)


def _stale(tmp_path, monkeypatch, files):
    (tmp_path / "figures.json").write_text(files if isinstance(files, str) else json.dumps({"files": files}))
    monkeypatch.setattr(det, "MEASUREMENTS", tmp_path)
    found, unread = det.find(now=NOW)
    return [f for f in found if f["kind"] == "figures-stale"], [u for u in unread if "figures" in u]


def test_a_missed_night_is_an_alarm_that_names_the_files(tmp_path, monkeypatch):
    (f,), _ = _stale(tmp_path, monkeypatch, {"ga4.json": NEW, "latest.md": OLD})
    assert f["level"] == "amber" and f["title"].startswith("1 of 2 ") and "latest.md. Open" in f["detail"]
    (f,), _ = _stale(tmp_path, monkeypatch, {"ga4.json": OLD, "latest.md": "?"})
    assert f["level"] == "red" and "2026-12-30 02:21 UTC" in f["detail"]


def test_an_ordinary_late_night_is_not(tmp_path, monkeypatch):
    late = (NOW - timedelta(hours=det.STALE_HOURS - 1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    assert _stale(tmp_path, monkeypatch, {"ga4.json": late}) == ([], [])


def test_an_unreadable_record_is_said(tmp_path, monkeypatch):
    found, unread = _stale(tmp_path, monkeypatch, "{")
    assert found == [] and len(unread) == 1


def test_agent_measure_saves_them_first_and_without_asking_for_a_report():
    jobs = yaml.safe_load((ROOT / ".github/workflows/agent-measure.yml").read_text())["jobs"]
    steps = {s.get("name"): s for s in jobs["commit"]["steps"]}
    step, names = steps["Save the figures"], list(steps)
    assert "scripts/save_figures.py --src /tmp/measure --out measurements" in step["run"]
    assert "report" not in step["run"] and step["if"] == "steps.due.outputs.due == 'true'"
    assert names.index("Save the figures") < names.index("Collect the growth split") < names.index("Collect lessons")
    assert "generated-at.txt" in str(jobs["measure"]["steps"]), "the stamp this step needs"


def test_the_analyst_writes_its_report_from_the_start():
    steps = yaml.safe_load((ROOT / ".github/workflows/agent-measure.yml").read_text())["jobs"]["measure"]["steps"]
    w = next(s["with"] for s in steps if "Act as the `analyst` agent" in str(s.get("with", {}).get("prompt", "")))
    assert "START IT EARLY" in w["prompt"] and "`UNFINISHED`" in w["prompt"]
