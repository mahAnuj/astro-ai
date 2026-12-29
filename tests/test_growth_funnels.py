"""The step inside a tool or a sign-up that loses the most people becomes one task (owner, 2026-12-29:
"also ensure that the information from new events is also used to learn and fix things"). Hermetic."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
import growth_path as gp  # noqa: E402
import growth_split as gs  # noqa: E402
from test_growth_gaps import GROWTH, _issue  # noqa: E402
from test_growth_path import _write  # noqa: E402

NOW = datetime(2027, 1, 25, 21, tzinfo=timezone.utc)
SUBSCRIBE = {"funnel": "subscribe", "split": None, "since": "2026-12-30",
             "steps": [{"step": "shown", "sessions": 200}, {"step": "opened", "sessions": 60}, {"step": "sent", "sessions": 9}]}
KUNDLI = {"funnel": "kundli", "split": None, "since": "2026-12-30",
          "steps": [{"step": "started", "sessions": 120}, {"step": "done", "sessions": 66}]}


def _doc(tmp_path, *funnels, window=("2026-12-26", "2027-01-22")):
    (tmp_path / "ga4-funnels.json").write_text(json.dumps({"window": list(window), "funnels": list(funnels)}))
    return tmp_path


def _asked(d, answered="", issue=None, previous=()):
    (d / "discover").mkdir(exist_ok=True)
    (d / "discover" / "2027-01-18.md").write_text(answered)
    return [r["stage"] for r in gp.funnels(d, issue or _issue(), NOW, previous) if r["asked"]]


def test_the_step_that_loses_the_most_sessions_is_the_one_asked_about(tmp_path):
    d = _doc(tmp_path, KUNDLI, SUBSCRIBE)
    assert _asked(d) == ["subscribe/shown-opened"]
    r = next(r for r in gp.funnel_steps(d) if r["stage"] == "subscribe/shown-opened")
    assert (r["value"], r["count"], r["of"], r["lost"]) == (30.0, 60, 200, 140) and r["target"] > 30
    assert r["window"] == ["2026-12-30", "2027-01-22"], "never before the field's first day"
    assert "stage `subscribe/shown-opened` under `funnels`" in gp.lines_for(r)["metric_line"]


def test_a_funnel_being_changed_is_left_alone_and_the_next_one_is_asked(tmp_path):
    d = _doc(tmp_path, KUNDLI, SUBSCRIBE)
    assert _asked(d, "<!-- growth-path: subscribe/shown-opened #7 -->") == ["kundli/started-done"]
    both = "<!-- growth-path: subscribe/opened-sent #7 --> <!-- growth-path: kundli/started-done not-now 2027-02-10 -->"
    assert _asked(d, both) == []


def test_only_the_step_asked_about_can_be_overdue_and_it_stays_asked(tmp_path):
    d = _doc(tmp_path, KUNDLI, SUBSCRIBE)
    before = [{"stage": "kundli/started-done", "asked": True, "unowned_since": "2027-01-10"}]
    rows = {r["stage"]: r for r in gp.funnels(d, _issue(), NOW, before)}
    assert rows["kundli/started-done"]["asked"] and rows["kundli/started-done"]["unowned_since"] == "2027-01-10"
    assert rows["subscribe/shown-opened"]["unowned_since"] is None


@pytest.mark.parametrize("change", [
    {"since": "2027-01-15"},                                                             # eight days of figures
    {"steps": [{"step": "started", "sessions": 30}, {"step": "done", "sessions": 1}]},     # too few people
    {"steps": [{"step": "started", "sessions": None}, {"step": "done", "sessions": 5}]},   # a step not measured
    {"steps": [{"step": "started", "sessions": 60}, {"step": "done", "sessions": 90}]},    # a miscount
    {"steps": [{"step": "started", "sessions": 60}, {"step": "done", "sessions": 60}]},    # nobody lost
])
def test_a_step_with_too_little_behind_it_is_never_asked_about(tmp_path, change):
    assert _asked(_doc(tmp_path, KUNDLI | change)) == []


def test_no_file_yet_is_not_a_gap(tmp_path):
    assert _asked(tmp_path) == []
    empty = KUNDLI | {"steps": [{"step": "started", "sessions": None}, {"step": "done", "sessions": None}]}
    (tmp_path / "ga4-funnels.json").write_text(json.dumps({"status": "not_measured", "window": None, "funnels": [empty]}))
    assert _asked(tmp_path) == [], "what the export writes until its first whole day is in"


def test_a_split_says_where_and_is_never_a_step_of_its_own(tmp_path):
    split = SUBSCRIBE | {"split": {"lang": "hi"}, "steps": [{"step": "shown", "sessions": 150}, {"step": "opened", "sessions": 20}]}
    (r,) = [r for r in gp.funnel_steps(_doc(tmp_path, SUBSCRIBE, split)) if r["stage"] == "subscribe/shown-opened"]
    assert r["of"] == 200 and r["by"] == [{"split": {"lang": "hi"}, "count": 20, "of": 150, "lost": 130}]


def test_the_run_must_answer_it_by_its_full_name(tmp_path, capsys):
    d = _write(_doc(tmp_path, SUBSCRIBE))
    out, report, main = str(d / "p.json"), d / "r.md", "<!-- growth-path: {} not-now 2027-02-01 -->"

    def gh(args):
        return json.dumps(GROWTH)
    assert gp.main(["ask", "--measurements", str(d), "--out", out], gh=gh, now=NOW) == 0
    assert [r["stage"] for r in json.loads(Path(out).read_text())] == [*gp.STAGES, "subscribe/shown-opened"]
    report.write_text("\n".join(main.format(s) for s in gp.STAGES))
    assert gp.main(["check", "--path", out, "--report", str(report)], gh=gh, now=NOW) == 1
    assert "nobody owns subscribe/shown-opened" in capsys.readouterr().out
    report.write_text(report.read_text() + "<!-- growth-path: subscribe/shown-opened #7 -->")
    assert gp.main(["check", "--path", out, "--report", str(report)], gh=gh, now=NOW) == 0


def test_the_instructions_name_a_step_the_way_the_script_reads_it():
    text = (ROOT / ".claude/commands/discover.md").read_text().replace("#<issue>", "#7")
    assert "subscribe/shown-sent" in gp.answers(text, NOW.date())
    assert "do not pick a step by eye" in " ".join((ROOT / ".claude/agents/seo-growth.md").read_text().split())


def test_every_step_is_kept_where_its_fix_is_scored(tmp_path):
    d = _write(_doc(tmp_path, SUBSCRIBE, KUNDLI))
    (d / "loop.json").write_text('{"rows": []}')
    args = ["--loop", str(d / "loop.json"), "--measurements", str(d), "--repo", "o/r", "--out", str(d / "growth.json")]
    assert gs.main(args, gh=lambda a: "" if "--jq" in a else "[]") == 0
    assert {r["stage"] for r in json.loads((d / "growth.json").read_text())["funnels"]} == {
        "subscribe/shown-opened", "subscribe/opened-sent", "kundli/started-done"}
    analyst = (ROOT / ".claude/agents/analyst.md").read_text()
    assert "names a stage under `path` or `funnels` in `growth.json`" in analyst


def test_an_overdue_step_raises_the_same_alarm(tmp_path, monkeypatch):
    det = pytest.importorskip("detect_ops_regressions")
    row = {"stage": "kundli/started-done", "what": "w", "value": 55.0, "unowned_since": "2027-01-10"}
    (tmp_path / "growth.json").write_text(json.dumps({"funnels": [row]}))
    monkeypatch.setattr(det, "MEASUREMENTS", tmp_path)
    assert [f for f in det.find(now=NOW)[0] if f["kind"] == "growth-gap"]
