"""Every gap on the path to a regular reader is somebody's job, and growth work is refilled (2026-12-29).

Each test is a way a gap could stay open quietly: an answer that points at something nobody will build, a
date that never comes, a run that says nothing, or growth work that runs out on a Tuesday. Hermetic."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
import chain_cycle as cc  # noqa: E402
import growth_path as gp  # noqa: E402
import growth_split as gs  # noqa: E402
from test_growth_path import _write  # noqa: E402

NOW = datetime(2027, 1, 5, 2, tzinfo=timezone.utc)
GROWTH = {"number": 7, "title": "x", "state": "open", "user": {"login": "claude[bot]"}, "labels": [{"name": "growth"}]}


def _issue(**over):
    return lambda n: GROWTH | {"number": n} | over


def _owners(tmp_path, reports, issue=None, now=NOW, previous=()):
    _write(tmp_path)
    (tmp_path / "discover").mkdir(exist_ok=True)
    for day, text in reports.items():
        (tmp_path / "discover" / f"{day}.md").write_text(text)
    return {r["stage"]: r for r in gp.owned(tmp_path, issue or _issue(), now, previous)}


def test_on_the_figures_of_29_december_all_four_gaps_are_nobodys(tmp_path):
    """The proof the owner asked for: sign-ups and repeat visits come up without being named."""
    r = _owners(tmp_path, {"2026-12-29": "Issues filed: #2345"})
    assert [s for s in gp.STAGES if r[s]["owner"] is None] == ["found", "kundli", "signup", "return"]
    line = gp.lines_for(r["signup"])
    assert "reads 0.2, 1 of 540, 2026-11-29 to 2026-12-26" in line["ga4_line"]
    assert "at least 1.3 (from 0.2)" in line["metric_line"]


def test_an_open_growth_issue_owns_its_stage(tmp_path):
    r = _owners(tmp_path, {"2027-01-04": "x <!-- growth-path: return #7 --> y"})
    assert r["return"]["owner"]["issue"] == 7 and r["return"]["unowned_since"] is None
    assert r["signup"]["owner"] is None


@pytest.mark.parametrize("over,holds", [
    ({"labels": [{"name": "growth"}, {"name": "parked"}]}, False),
    ({"user": {"login": "stranger"}}, False),
    ({"labels": []}, False),
    ({"pull_request": {}}, False),
    ({"state": "closed", "state_reason": "completed", "closed_at": "2026-12-20T00:00:00Z"}, True),
    ({"state": "closed", "state_reason": "completed", "closed_at": "2026-11-20T00:00:00Z"}, False),
    ({"state": "closed", "state_reason": "not_planned", "closed_at": "2027-01-04T00:00:00Z"}, False),
])
def test_an_issue_nobody_will_build_or_whose_result_is_in_owns_nothing(tmp_path, over, holds):
    r = _owners(tmp_path, {"2027-01-04": "<!-- growth-path: signup #7 -->"}, _issue(**over))["signup"]
    assert (r["owner"] is not None) is holds and (r["why_unowned"] is None) is holds


@pytest.mark.parametrize("until,holds", [("2027-01-25", True), ("2027-01-05", False), ("2027-06-01", False),
                                         ("2027-13-01", False)])
def test_putting_a_stage_off_needs_a_near_date_and_ends_on_it(tmp_path, until, holds):
    r = _owners(tmp_path, {"2027-01-04": f"<!-- growth-path: found not-now {until} -->"})["found"]
    assert (r["owner"] is not None) is holds


def test_the_newest_answer_counts_and_a_gap_keeps_the_day_it_opened(tmp_path):
    reports = {"2026-12-29": "<!-- growth-path: return #7 -->",
               "2027-01-04": "<!-- growth-path: return not-now 2027-01-05 -->"}
    before = [{"stage": "return", "unowned_since": "2027-01-01"}]
    r = _owners(tmp_path, reports, previous=before)
    assert r["return"]["owner"] is None and r["return"]["unowned_since"] == "2027-01-01"
    assert r["signup"]["unowned_since"] == "2027-01-05"


def _check(tmp_path, report, *flags, gh=None):
    rows = [{"stage": s, "what": s, "value": 1, "target": 2, "count": 1, "of": 9, "previous": None,
             "owner": {"issue": 1} if s in ("found", "kundli") else None} for s in gp.STAGES]
    (tmp_path / "p.json").write_text(json.dumps(rows))
    (tmp_path / "r.md").write_text(report)
    return gp.main(["check", "--path", str(tmp_path / "p.json"), "--report", str(tmp_path / "r.md"), *flags],
                   gh=gh or (lambda a: json.dumps(GROWTH)), now=NOW)


def test_a_run_that_leaves_a_gap_unanswered_is_red_and_names_it(tmp_path, capsys):
    assert _check(tmp_path, "<!-- growth-path: return #7 -->", "--add") == 1
    assert "nobody owns signup: no answer" in capsys.readouterr().out
    assert gp.HEADING in (tmp_path / "r.md").read_text(), "the figures are on the record either way"
    assert _check(tmp_path, "<!-- growth-path: return #7 -->\n<!-- growth-path: signup not-now 2027-01-30 -->") == 0


def test_a_failed_read_of_github_does_not_fail_a_run_that_answered(tmp_path):
    def down(args):
        raise RuntimeError("502")
    assert _check(tmp_path, "<!-- growth-path: return #7 --> <!-- growth-path: signup #8 -->", gh=down) == 0


def test_a_number_github_does_not_know_is_a_wrong_answer_and_stops_nothing(tmp_path, capsys):
    """QA on #2354: one mistyped issue number left growth.json unwritten and every later run unasked."""
    def gone(args):
        if "/issues/99999999" in args[1]:
            raise RuntimeError("gh: Not Found (HTTP 404)")
        return "" if "--jq" in args else "[]"
    line = "<!-- growth-path: return #99999999 -->"
    r = _owners(tmp_path, {"2027-01-04": line}, gp.reader(gone, "o/r"))
    assert r["return"]["why_unowned"] == "#99999999 does not exist" and r["return"]["owner"] is None
    (tmp_path / "loop.json").write_text('{"rows": []}')
    out = tmp_path / "growth.json"
    assert gs.main(["--loop", str(tmp_path / "loop.json"), "--measurements", str(tmp_path), "--repo", "o/r",
                    "--out", str(out)], gh=gone, now=NOW) == 0
    assert "supply" in json.loads(out.read_text())
    assert gp.main(["ask", "--measurements", str(tmp_path), "--out", str(tmp_path / "p.json")], gh=gone, now=NOW) == 0
    assert _check(tmp_path, line + "<!-- growth-path: signup not-now 2027-01-30 -->", gh=gone) == 1
    assert "return: #99999999 does not exist" in capsys.readouterr().out


def test_github_being_down_does_not_reopen_a_stage(tmp_path):
    def down(n):
        raise RuntimeError("gh: Bad Gateway (HTTP 502)")
    r = _owners(tmp_path, {"2027-01-04": "<!-- growth-path: return #7 -->"}, down)
    assert r["return"]["owner"]["issue"] == 7


def test_a_stage_that_was_not_measured_has_no_line_to_copy(tmp_path):
    assert all(gp.lines_for(r)["metric_line"] is None for r in gp.stages(tmp_path))


FULL = {"stage": "signup", "what": "w", "value": 0.2, "count": 1, "of": 540, "target": 1.3,
        "window": ["2026-11-29", "2026-12-26"]}


@pytest.mark.parametrize("key,bad", [("count", None), ("of", None), ("target", None), ("window", None),
                                     ("window", ["2026-11-29"])])
def test_a_stage_missing_any_figure_or_its_window_has_no_line_to_copy(key, bad):
    """QA on #2354: a null figure or window reached an issue as "reads None" and "? to ?"."""
    assert gp.lines_for(FULL | {key: bad}) == {"ga4_line": None, "metric_line": None}
    full = gp.lines_for(FULL)
    assert all(line and "None" not in line and "?" not in line for line in full.values())


def test_the_weekly_run_asks_before_the_agent_and_ends_red_after_the_report_is_kept():
    steps = yaml.safe_load((ROOT / ".github/workflows/agent-discover.yml").read_text())["jobs"]["discover"]["steps"]
    at = lambda s: next(i for i, x in enumerate(steps) if s in str(x))  # noqa: E731
    ask, agent, add = at("growth_path.py ask"), at("claude-code-action"), at("growth_path.py check --add")
    assert ask < agent < add < at("Publish the report") < at("upload-artifact") < len(steps) - 1
    assert "growth_path.py check --path" in steps[-1]["run"] and "continue-on-error" not in steps[-1]
    assert "exit 1" in steps[-1]["run"], "a path nobody read is not a path everybody owns"
    assert "/tmp/growth-path.json" in steps[agent]["with"]["prompt"]
    assert steps[agent]["with"]["allowed_bots"] == "github-actions", "or a refill run is refused, never '*'"


def test_the_instructions_show_answers_the_script_reads():
    text = (ROOT / ".claude/commands/discover.md").read_text()
    shown = text.replace("#<issue>", "#7").replace("<YYYY-MM-DD>", "2027-01-20")
    assert set(gp.answers(shown, NOW.date())) >= {"return", "found"} and gp.HEADING in text
    prompt = text[text.index('subagent_type="seo-growth"'):text.index("## Step 2")]
    assert "/tmp/growth-path.json" in prompt
    seo = (ROOT / ".claude/agents/seo-growth.md").read_text()
    assert "Answer every stage whose `owner` is null" in seo and gp.HEADING in seo


# ------------------------------------------------------------- the alarm

@pytest.mark.parametrize("since,raised", [("2026-12-27", True), ("2026-12-29", False), (None, False)])
def test_a_gap_nobody_took_for_over_a_week_is_an_alarm(tmp_path, monkeypatch, since, raised):
    det = pytest.importorskip("detect_ops_regressions")
    row = {"stage": "return", "what": "w", "value": 11.4, "unowned_since": since}
    (tmp_path / "growth.json").write_text(json.dumps({"path": [row]}))
    monkeypatch.setattr(det, "MEASUREMENTS", tmp_path)
    found = [f for f in det.find(now=NOW)[0] if f["kind"] == "growth-gap"]
    assert bool(found) is raised
    if raised:
        assert "`return` (w: 11.4)" in found[0]["detail"]


# ------------------------------------------------------------- the refill

def _open(n, days_old, *labels):
    return {"number": n, "title": "x", "state": "open", "labels": ["growth", *labels],
            "created_at": (NOW - timedelta(days=days_old)).strftime("%Y-%m-%dT%H:%M:%SZ")}


def test_an_open_issue_the_ranker_keeps_leaving_is_not_supply():
    issues = {i["number"]: i for i in (_open(1, 1), _open(2, 1, "parked"), _open(3, 9), _open(4, 1),
                                       _open(5, 1) | {"state": "closed"})}
    s = gs.supply(issues, [{"issue": 4}], set(), NOW)
    assert s["ready"] == [1] and s["short"] is True
    assert gs.supply({n: _open(n, 1) for n in (1, 2, 3)}, [], set(), NOW)["short"] is False


USAGE = {"generated_at": "2027-01-05T00:00:00Z", "latest": {"seven_day": 0.1, "status": "allowed"}}


def _refill(tmp_path, capsys, short=True, usage=USAGE, runs=(), at="2027-01-05T00:00:00Z", raw=None):
    calls = []

    def gh(args):
        calls.append(args)
        return json.dumps({"workflow_runs": list(runs)}) if args[0] == "api" else ""
    f = tmp_path / "growth.json"
    f.write_text(raw or json.dumps({"generated_at": at, "supply": {"ready": [], "short": short}}))
    cc.refill(gh, "o/r", f, usage, NOW)
    return [c for c in calls if c[:3] == ["workflow", "run", "agent-discover.yml"]], capsys.readouterr().out


def _run(hours, status="completed"):
    return {"status": status, "created_at": (NOW - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")}


def test_short_growth_work_starts_one_discovery_run(tmp_path, capsys):
    (call,), out = _refill(tmp_path, capsys, runs=[_run(80)])
    assert f"focus={cc.REFILL_FOCUS}" in call and "dispatched a discovery run" in out


@pytest.mark.parametrize("kw,why", [
    ({"short": False}, "are ready"),
    ({"runs": [_run(30)]}, "started 30h ago"),
    ({"runs": [_run(80, "in_progress")]}, "already going"),
    ({"usage": USAGE | {"latest": {"seven_day": 0.9, "status": "allowed"}}}, "no refill"),
    ({"usage": None}, "no refill"),
    ({"at": "2027-01-01T00:00:00Z"}, "stale"),
    ({"at": "2027-01-09T00:00:00Z"}, "stale"),
    ({"raw": "{"}, "could not decide"),
    ({"raw": "{}"}, "no supply reading"),
])
def test_it_never_refills_early_twice_or_on_a_guess(tmp_path, capsys, kw, why):
    calls, out = _refill(tmp_path, capsys, **kw)
    assert calls == [] and why in out


def test_every_queue_run_looks_whether_or_not_it_chains(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(cc, "refill", lambda gh, repo, f, usage, now: seen.append(f.name))
    monkeypatch.setattr(cc, "fresh_reading", lambda gh, repo: None)
    monkeypatch.setattr(cc, "idle_reason", lambda *a: None)
    monkeypatch.setenv("GH_REPO", "o/r")
    monkeypatch.delenv("WR_NAME", raising=False)
    assert cc.main(["x"], gh=lambda a: "", now=NOW, usage_path=tmp_path / "claude_usage.json") == 0
    assert seen == ["growth.json"]


# ------------------------------------------------------------- the edges QA named on #2354

def test_an_issue_read_one_by_one_keeps_its_creation_date_so_supply_counts_it():
    read = json.dumps({"title": "x", "state": "open", "created_at": "2027-01-04T00:00:00Z",
                       "labels": [{"name": "growth"}]})
    issues: dict = {}
    gs.fill_missing(lambda args: read, "o/r", [], issues, NOW, extra={5})
    assert issues[5]["created_at"] == "2027-01-04T00:00:00Z"
    assert gs.supply(issues, [], set(), NOW)["ready"] == [5]


def test_a_date_tomorrow_is_refused_because_the_stamp_may_fall_on_the_next_utc_day(tmp_path, capsys):
    """The persist job stamps the report with `date -u` after the check; across 00:00 UTC that is tomorrow,
    and an answer dated tomorrow is then dropped on the re-read, leaving the stage unowned after a green run."""
    report = "<!-- growth-path: return #7 -->\n<!-- growth-path: signup not-now {} -->"
    assert _check(tmp_path, report.format("2027-01-06")) == 1
    assert "signup: put off until 2027-01-06" in capsys.readouterr().out
    assert _check(tmp_path, report.format("2027-01-07")) == 0


def test_the_longest_put_off_still_holds(tmp_path):
    assert gp.MAX_DAYS == 35
    longest = (NOW.date() + timedelta(days=gp.MAX_DAYS)).isoformat()
    assert longest == "2027-02-09"
    assert _check(tmp_path, f"<!-- growth-path: return #7 -->\n<!-- growth-path: signup not-now {longest} -->") == 0
