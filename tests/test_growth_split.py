"""Growth goals, their meters and the 60/40 split (owner, 2026-11-19).

scripts/growth_split.py against an in-memory GitHub, the agent-sync / agent-measure wiring,
and the "Goals and agent decisions" panel on /admin/ops rendered through the real route.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from astro_ai import llm_stats, ops_data

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("growth_split", ROOT / "scripts" / "growth_split.py")
gs = importlib.util.module_from_spec(_spec)
sys.modules["growth_split"] = gs
_spec.loader.exec_module(gs)

REPO = "o/r"
# Thursday 2026-11-19 12:00 UTC = 17:30 IST, ISO week 2026-W47, month 2026-11, quarter 2026-Q4.
NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)


def _issue(n, labels=(), title="t", state="open"):
    return {"number": n, "title": title, "state": state, "labels": list(labels)}


def goals_comment(level="weekly", period="2026-W47", goals=None, login="github-actions[bot]", **extra):
    key = gs.LEVELS[level][0]
    doc = {key: period, "goals": goals or [{"id": "g1", "goal": "clicks", "metric_key": "gsc_clicks_28d",
                                            "baseline": 300, "target": 400, "issues": [7]}], **extra}
    return {"login": login, "at": "2026-11-16T10:00:00Z",
            "body": f"<!-- {level}-goals {key}={period} -->\nprose\n```json\n{json.dumps(doc)}\n```\n"}


def score_comment(level="weekly", period="2026-W46", status="met", login="claude[bot]"):
    key = gs.LEVELS[level][0]
    doc = {key: period, "results": [{"id": "g1", "status": status, "actual": 1}], "lacking": "supply",
           "direction": "file band pages"}
    return {"login": login, "at": "2026-11-15T10:00:00Z",
            "body": f"<!-- {level}-goals-score {key}={period} -->\n```json\n{json.dumps(doc)}\n```"}


class Gh:
    def __init__(self, comments=(), issues=(), goals_issue=50, singles=None):
        self.comments, self.issues = list(comments), list(issues)
        self.goals_issue, self.singles, self.calls = goals_issue, singles or {}, []

    def __call__(self, args):
        self.calls.append(args)
        path = next(a for a in args if a.startswith("repos/"))
        if "labels=parked" in path or "labels=owner-first" in path:
            return "[[]]"
        if "labels=weekly-goals" in path:
            return json.dumps([{"number": self.goals_issue}] if self.goals_issue else [])
        if path.endswith("/comments?per_page=100"):
            return "\n".join(json.dumps(c) for c in self.comments)
        if "/comments?since=" in path:            # the outbox's dedupe read
            return ""
        if "-X" in args and path.endswith("/issues"):
            self.goals_issue = 99
            return json.dumps({"number": 99})
        if "-X" in args and path.endswith("/comments"):
            return "{}"
        if "issues?state=all" in path:
            return "\n".join(json.dumps(i) for i in self.issues)
        n = int(path.rsplit("/", 1)[1])
        return json.dumps(self.singles[n])


def _row(run, started, issue, kind="ranked", **kw):
    return {"run": run, "started": started, "issue": issue, "kind": kind, "outcome": "shipped", **kw}


# --------------------------------------------------------------- classification and the rule

@pytest.mark.parametrize("issue,expected", [
    (_issue(1, ["growth"]), "growth"),
    (_issue(1, ["seo"]), "growth"),
    (_issue(1, ["funnel:ask"]), "growth"),
    (_issue(1, ["bug", "severity:blocker", "growth"]), "exempt"),
    (_issue(1, ["priority:high"], title="[OPS] loop stalled"), "exempt"),
    (_issue(1, ["priority:medium"], title="[OPS] amber thing"), "other"),
    (_issue(1, ["bug"]), "other"),
    (None, "other"),
])
def test_every_issue_is_classed(issue, expected):
    assert gs.classify(issue, set()) == expected


def test_an_issue_a_current_goal_names_counts_as_growth():
    assert gs.classify(_issue(7, ["bug"]), {7}) == "growth"


def test_the_pick_rule_holds_the_running_share_at_or_just_above_60_percent():
    g = o = 0
    for _ in range(20):
        if gs.must_pick_growth(g, o):
            g += 1
        else:
            o += 1
    assert gs.must_pick_growth(0, 0) is True, "a day's first pick is growth"
    assert g / (g + o) >= 0.6 and g / (g + o) < 0.7


# --------------------------------------------------------------- goals

def test_only_trusted_this_period_goals_count_and_the_newest_wins():
    late = goals_comment(goals=[{"id": "g9", "goal": "newer", "issues": []}])
    late["at"] = "2026-11-17T00:00:00Z"
    gh = Gh([goals_comment(login="random-person"), goals_comment(period="2026-W46"),
             goals_comment(), late, score_comment()])
    g = gs.read_goals(gh, REPO, NOW)
    assert [x["id"] for x in g["current"]["goals"]] == ["g9"]
    assert g["previous_score"]["direction"] == "file band pages"


def test_an_outsiders_goals_are_ignored_entirely():
    g = gs.read_goals(Gh([goals_comment(login="random-person")]), REPO, NOW)
    assert g["current"] is None


def test_last_months_goals_are_not_this_months():
    gh = Gh([goals_comment("monthly", "2026-10"), goals_comment("quarterly", "2026-Q4")])
    lv = gs.read_goals(gh, REPO, NOW)["levels"]
    assert lv["monthly"]["current"] is None and lv["monthly"]["period"] == "2026-11"
    assert lv["quarterly"]["current"]["quarter"] == "2026-Q4"


def test_a_marker_whose_json_names_another_period_is_rejected():
    c = goals_comment()
    c["body"] = c["body"].replace('"week": "2026-W47"', '"week": "2026-W40"')
    assert gs.read_goals(Gh([c]), REPO, NOW)["current"] is None


def test_weeks_are_monday_to_sunday_in_ist():
    # Sunday 23:00 IST is still W47; Monday 00:10 IST is W48.
    assert gs.iso_week(datetime(2026, 11, 22, 17, 30, tzinfo=timezone.utc)) == "2026-W47"
    assert gs.iso_week(datetime(2026, 11, 22, 18, 40, tzinfo=timezone.utc)) == "2026-W48"


# --------------------------------------------------------------- progress and meters

def test_progress_is_measured_clamped_and_works_for_a_falling_target():
    m = {"gsc_clicks_28d": 350, "objective_top5": 3}
    assert gs.progress({"metric_key": "gsc_clicks_28d", "baseline": 300, "target": 400}, m, {})["progress"] == 0.5
    assert gs.progress({"metric_key": "gsc_clicks_28d", "baseline": 300, "target": 320}, m, {})["progress"] == 1.0
    assert gs.progress({"metric_key": "gsc_clicks_28d", "baseline": 400, "target": 500}, m, {})["progress"] == 0.0
    # a position: 8 -> 5, now 6.5
    assert gs.progress({"metric_key": "pos", "baseline": 8, "target": 5}, {"pos": 6.5}, {})["progress"] == 0.5


def test_progress_falls_back_to_closed_issues_then_to_nothing():
    issues = {7: _issue(7, state="closed"), 8: _issue(8)}
    p = gs.progress({"metric_key": "unknown", "issues": [7, 8]}, {}, issues)
    assert p["progress"] == 0.5 and p["basis"] == "issues"
    assert gs.progress({"goal": "x"}, {}, issues)["progress"] is None


def _mdir(tmp_path, top_positions=(3, 4, 8, 9, 10, 11, 12, 13, 14, 15)):
    d = tmp_path / "m"
    d.mkdir()
    rows = [{"query": f"q{i}", "impressions": 1000 - i, "position": p} for i, p in enumerate(top_positions)]
    rows.append({"query": "small", "impressions": 1, "position": 1.0})
    (d / "gsc-trend-query.json").write_text(json.dumps({"window": ["a", "b"], "rows": rows}))
    (d / "gsc-daily.json").write_text(json.dumps({"total_clicks": 350, "total_impressions": 9000}))
    (d / "ga4-daily.json").write_text(json.dumps({"rows": [{"active_users": 5, "new_users": 4, "sessions": 6}]}))
    (d / "ga4-trend.json").write_text(json.dumps({
        "totals": {"current": {"sessions": 100, "engaged_sessions": 40}},
        # distinct numbers per row, so a swapped channel match reads the wrong one
        "by_channel": [{"channel": "Direct", "current": {"sessions": 30, "engaged_sessions": 2}},
                       {"channel": "Organic Search", "current": {"sessions": 55, "engaged_sessions": 35}}]}))
    return d


def test_the_overall_meter_is_the_objective_top10_queries_in_the_top_5(tmp_path):
    top = gs.objective_top5(_mdir(tmp_path))
    assert (top["value"], top["of"]) == (2, 10), "the low-impression query at #1 is outside the top 10"


def test_build_counts_ist_days_and_kinds_and_fills_all_five_meters(tmp_path):
    rows = [
        _row(1, "2026-11-19T10:00:00Z", 7),                    # today, growth (goal issue)
        _row(2, "2026-11-19T09:00:00Z", 8),                    # today, other
        _row(3, "2026-11-18T19:00:00Z", 9),                    # 00:30 IST on the 19th: today, growth
        _row(4, "2026-11-19T08:00:00Z", 8, kind="qa-round"),   # not a choice of work
        _row(5, "2026-11-19T07:00:00Z", None),                 # no issue
        _row(6, "2026-11-16T07:00:00Z", 8),                    # Monday, this week
    ]
    issues = {7: _issue(7, ["bug"]), 8: _issue(8, ["bug"]), 9: _issue(9, ["growth"])}
    goals = gs.read_goals(Gh([goals_comment()]), REPO, NOW)
    doc = gs.build(rows, issues, goals, NOW, _mdir(tmp_path))
    assert doc["today"] == {"growth": 2, "other": 1, "exempt": 0, "share": 0.667}
    assert doc["this_week"]["growth"] == 2 and doc["this_week"]["other"] == 2
    assert doc["must_pick_growth"] is True, "an other pick now would drop today to 2 of 4 = 50%"
    m = doc["meters"]
    assert m["daily"]["progress"] == 1.0
    assert m["weekly"]["progress"] == 0.5 and m["weekly"]["goals"][0]["current"] == 350
    assert m["monthly"]["progress"] is None and "no goals" in m["monthly"]["detail"]
    assert m["overall"]["progress"] == 0.2
    assert gs.validate(doc) == []


def test_main_writes_nothing_when_github_cannot_be_read(tmp_path):
    loop = tmp_path / "loop.json"
    loop.write_text(json.dumps({"rows": []}))
    out = tmp_path / "g.json"

    def down(args):
        raise RuntimeError("HTTP 502")
    assert gs.main(["--loop", str(loop), "--out", str(out), "--repo", REPO], gh=down, now=NOW) == 1
    assert not out.exists()


# --------------------------------------------------------------- posting

def _file(tmp_path, name, comment):
    f = tmp_path / name
    f.write_text(comment["body"])
    return str(f)


def test_valid_goals_and_scores_are_posted_scores_first(tmp_path):
    gh = Gh()
    a = _file(tmp_path, "weekly-goals.md", goals_comment(period="2026-W48"))
    b = _file(tmp_path, "weekly-score.md", score_comment(period="2026-W47"))
    assert gs.main(["--repo", REPO, "--post", a, b, str(tmp_path / "monthly-goals.md")], gh=gh, now=NOW) == 0
    bodies = [a for c in gh.calls if "-X" in c for a in c if a.startswith("body=")]
    assert "weekly-goals-score" in bodies[0] and "weekly-goals week=2026-W48" in bodies[1]
    assert all("<!-- outbox: kind=growth-goals " in b for b in bodies), "posted through the outbox (#1188)"


def test_the_standing_issue_is_created_when_missing(tmp_path):
    gh = Gh(goals_issue=None)
    assert gs.main(["--repo", REPO, "--post", _file(tmp_path, "w.md", goals_comment())], gh=gh, now=NOW) == 0
    assert any("labels[]=weekly-goals" in c for c in gh.calls)
    assert any(a.startswith("repos/o/r/issues/99/comments") for c in gh.calls for a in c)


def test_an_invalid_file_is_refused_and_nothing_is_posted(tmp_path):
    f = tmp_path / "weekly-goals.md"
    f.write_text("<!-- weekly-goals week=2026-W48 -->\nno json here")
    gh = Gh()
    assert gs.main(["--repo", REPO, "--post", str(f)], gh=gh, now=NOW) == 1
    assert not any("-X" in c for c in gh.calls)


# --------------------------------------------------------------- wiring

def _wf(name):
    return yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text())


def test_the_goals_review_is_on_sunday_before_sundays_ranking():
    on = _wf("agent-sync.yml").get(True) or _wf("agent-sync.yml")["on"]
    crons = [c["cron"] for c in on["schedule"]]
    assert "23 15 * * 0" in crons
    prio = _wf("agent-prioritise.yml").get(True)["schedule"][0]["cron"]
    assert prio == "0 17 * * 0", "the goals must land before Sunday's ranking"


def test_goals_are_posted_only_on_sunday_or_by_hand_and_the_sync_skips_sunday():
    """Since 2026-12-28 also by a midweek run when the week has none: the test below."""
    steps = {s.get("name"): s for s in _wf("agent-sync.yml")["jobs"]["sync"]["steps"]}
    post = steps["Post the weekly growth goals"]
    assert '["current", "next"]' in post["if"] and "steps.goals.outputs.goals_for" in post["if"]
    assert "growth_split.py" in post["run"] and "--post" in post["run"]
    assert post["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert "'23 15 * * 0'" in steps["Sync"]["if"]


def test_agent_measure_collects_the_split_after_the_loop():
    steps = [s.get("name") for s in _wf("agent-measure.yml")["jobs"]["commit"]["steps"]]
    assert steps.index("Collect the growth split") > steps.index("Collect loop measurements")


# --------------------------------------------------------------- the panel

@pytest.fixture
def mdir(monkeypatch, tmp_path):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    d = tmp_path / "ops"
    d.mkdir()
    monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(d))
    ops_data._cache.clear()
    yield d
    ops_data._cache.clear()


def test_the_panel_says_not_collected_without_the_file(mdir):
    assert ops_data._growth_view(None, None, "2026-11-19", NOW) is None


def test_the_panel_renders_meters_split_and_decisions(client, mdir, monkeypatch, tmp_path):
    issues = {7: _issue(7, ["growth"], title="band page"), 8: _issue(8, ["bug"], title="a bug")}
    rows = [_row(1, "2026-11-19T10:00:00Z", 7, agents_called={"architect": 1, "backend-engineer": 2}),
            _row(2, "2026-11-19T09:00:00Z", 8)]
    doc = gs.build(rows, issues, gs.read_goals(Gh([goals_comment()]), REPO, NOW), NOW, _mdir(tmp_path))
    (mdir / "growth.json").write_text(json.dumps(doc))
    (mdir / "loop.json").write_text(json.dumps({"generated_at": "2026-11-19T11:00:00Z", "rows": rows}))
    monkeypatch.setenv("ADMIN_PASSWORD", "bhagya-dev")
    monkeypatch.delenv("BHAGYA_STORAGE_BUCKET", raising=False)
    monkeypatch.setattr(llm_stats, "_LOCAL_FALLBACK_DIR", tmp_path / "stats")
    r = client.get("/admin/ops", auth=("admin", "bhagya-dev"))
    assert r.status_code == 200
    i = r.text.index('id="goals"')
    html = r.text[i: r.text.index("</section>", i)]
    for label in ("Today: growth share", "Weekly goals", "Monthly goals", "Quarterly goals", "Objective: top-10"):
        assert label in html
    assert 'aria-valuenow="50"' in html, "the weekly meter shows the goal's measured progress"
    assert "#7" in html and "band page" in html and "architect, backend-engineer×2" in html
    assert "g-target" in html and "Show the split as a table" in html


def test_a_manual_run_can_set_this_weeks_goals_without_running_the_sync():
    """Owner, 2026-11-19: "can we run a workflow today to ask chief set the goal for remaining
    week?" -- a mid-week dispatch sets goals for the CURRENT week, and skips the Friday /sync."""
    doc = _wf("agent-sync.yml")
    inp = (doc.get(True) or doc["on"])["workflow_dispatch"]["inputs"]["goals_for"]
    assert inp["default"] == "current" and set(inp["options"]) == {"current", "next", "none"}
    steps = {s.get("name"): s for s in doc["jobs"]["sync"]["steps"]}
    assert "inputs.goals_for == 'none'" in steps["Sync"]["if"]
    review = steps["Chief review"]["with"]["prompt"]
    assert '${{ steps.goals.outputs.goals_for }}' in review and "for THIS ISO week" in review
    assert "inputs.goals_for" in steps["Decide which goals this run sets"]["env"]["ASKED"]


@pytest.mark.parametrize("asked, says, want", [
    ("next", "current", "next"),        # Sunday, or by hand
    ("none", "current", "none"),        # a plain review by hand
    ("", "current", "current"),         # Tuesday or Friday, and this week has no goals
    ("", "none", "none"),
    ("", "", "none"),                   # the script failed
])
def test_a_midweek_run_sets_this_weeks_goals_only_when_it_has_none(asked, says, want, tmp_path):
    """The Sunday review of 2026-12-27 set nothing, and the next run to set any was a week away."""
    step = {s.get("name"): s for s in _wf("agent-sync.yml")["jobs"]["sync"]["steps"]}["Decide which goals this run sets"]
    assert "github.event.schedule == '23 15 * * 0' && 'next'" in step["env"]["ASKED"]
    fake = tmp_path / "python3"
    fake.write_text(f"#!/bin/sh\ncase \"$*\" in *--goals-due*) {f'echo {says}' if says else 'exit 1'};; esac\n")
    fake.chmod(0o755)
    out = tmp_path / "out"
    subprocess.run(["bash", "-eo", "pipefail", "-c", step["run"]], check=True, capture_output=True,
                   env={"PATH": f"{tmp_path}:/usr/bin:/bin", "ASKED": asked, "GH_REPO": REPO, "GITHUB_OUTPUT": str(out)})
    assert out.read_text() == f"goals_for={want}\n"


def test_goals_are_due_only_when_the_week_has_none(capsys):
    assert gs.main(["--repo", REPO, "--goals-due"], gh=Gh([goals_comment()]), now=NOW) == 0
    assert capsys.readouterr().out == "none\n"
    assert gs.main(["--repo", REPO, "--goals-due"], gh=Gh([goals_comment()]), now=NOW + timedelta(days=7)) == 0
    assert capsys.readouterr().out == "current\n"

    def down(args):
        raise RuntimeError("HTTP 502")
    assert gs.main(["--repo", REPO, "--goals-due"], gh=down, now=NOW) == 0
    assert capsys.readouterr().out == "none\n", "goals that could not be read are not goals that are missing"


# --------------------------------------------------------------- QA FAIL on #1241 (81b3d63, 810e85e)

SUN_2230_IST = datetime(2026, 11, 22, 17, 0, tzinfo=timezone.utc)


def test_on_sunday_the_next_weeks_goals_steer_once_posted():
    """Defect 1: Sunday's 22:30 IST ranking must see the goals the 20:53 IST review posted."""
    gh = Gh([goals_comment(period="2026-W47"), goals_comment(period="2026-W48",
             goals=[{"id": "n1", "goal": "next week", "issues": [9]}])])
    lv = gs.read_goals(gh, REPO, SUN_2230_IST)["levels"]["weekly"]
    assert lv["period"] == "2026-W48" and lv["current"]["goals"][0]["id"] == "n1"


def test_on_sunday_with_no_next_goals_this_week_still_steers():
    lv = gs.read_goals(Gh([goals_comment(period="2026-W47")]), REPO, SUN_2230_IST)["levels"]["weekly"]
    assert lv["period"] == "2026-W47" and lv["current"] is not None


def test_mid_week_next_weeks_goals_do_not_take_over_early():
    lv = gs.read_goals(Gh([goals_comment(period="2026-W48")]), REPO, NOW)["levels"]["weekly"]
    assert lv["period"] == "2026-W47" and lv["current"] is None


def test_on_the_last_day_of_a_month_next_months_goals_take_over():
    nov30 = datetime(2026, 11, 30, 12, 0, tzinfo=timezone.utc)
    lv = gs.read_goals(Gh([goals_comment("monthly", "2026-12")]), REPO, nov30)["levels"]["monthly"]
    assert lv["period"] == "2026-12" and lv["current"] is not None


@pytest.mark.parametrize("body_period,kind,ok", [
    ("2026-W47", "goals", True), ("2026-W48", "goals", True), ("2026-W10", "goals", False),
    ("2026-W49", "goals", False), ("2026-W46", "score", True), ("2026-W45", "score", False),
])
def test_posting_accepts_only_this_or_the_next_period(body_period, kind, ok):
    """Defect 2: a past period (2026-W10) was posted."""
    c = goals_comment(period=body_period) if kind == "goals" else score_comment(period=body_period)
    assert (gs.classify_file(c["body"], NOW) is not None) is ok


@pytest.mark.parametrize("goal", [
    {"id": "g1", "goal": "x"},
    {"id": "g1", "goal": "x", "metric_key": "bogus"},
])
def test_posting_refuses_a_goal_no_meter_can_measure(goal):
    assert gs.classify_file(goals_comment(goals=[goal])["body"], NOW) is None


def test_posting_neutralises_mentions_and_refuses_an_oversized_body(tmp_path):
    c = goals_comment()
    f = tmp_path / "weekly-goals.md"
    f.write_text(c["body"] + "\ncc @everyone and @mahAnuj, mail a@b.c, `@code`\n")
    gh = Gh()
    assert gs.main(["--repo", REPO, "--post", str(f)], gh=gh, now=NOW) == 0
    body = next(a for call in gh.calls if "-X" in call for a in call if a.startswith("body="))
    assert "@everyone" not in body and "@mahAnuj" not in body and "@​everyone" in body
    assert "a@b.c" in body and "`@code`" in body
    f.write_text(c["body"] + "x" * (gs.MAX_BODY + 1))
    gh = Gh()
    assert gs.main(["--repo", REPO, "--post", str(f)], gh=gh, now=NOW) == 1
    assert not any("-X" in call for call in gh.calls)


@pytest.mark.parametrize("bad", [{"metric_key": ["a"]}, {"issues": 5}, {"issues": True}, {"issues": [True]}])
def test_a_malformed_goal_is_rejected_not_raised(bad):
    """Defect 3: these crashed progress() or every read_goals()."""
    c = goals_comment(goals=[{"id": "g1", "goal": "x", **bad}])
    g = gs.read_goals(Gh([c]), REPO, NOW)
    assert g["current"] is None


def test_the_ops_panel_survives_a_malformed_growth_json():
    """Minor 4: snapshot() never raises."""
    assert ops_data._growth_view({"meters": {"daily": "x"}}, None, "2026-11-19", NOW) is None
    v = ops_data._growth_view({"meters": {"daily": {"progress": 3.5}}, "cycles": [], "days": []},
                              None, "2026-11-19", NOW)
    assert v["meters"][0]["pct"] == 100


def test_the_steward_job_leaves_chief_time_for_an_independent_qa_round():
    """Runs 44463062219 and 44470132116 were cancelled at exactly 30:00, chief mid-review."""
    job = _wf("agent-steward.yml")["jobs"]["steward"]
    assert job["timeout-minutes"] >= 75


def test_seo_growth_files_its_findings_labelled_growth():
    """An unlabelled growth finding is invisible to the 60/40 split."""
    for f in (".claude/agents/seo-growth.md", ".claude/commands/discover.md"):
        assert "labelled `growth`" in (ROOT / f).read_text(), f
class LaggyGh(Gh):
    """GitHub's label listing does not show a just-created issue yet (2026-11-19, #1246/#1247)."""

    def __call__(self, args):
        path = next(a for a in args if a.startswith("repos/"))
        if "labels=weekly-goals" in path:
            self.calls.append(args)
            return "[]"
        return super().__call__(args)


def test_a_fresh_issue_is_created_once_and_every_file_lands_on_it(tmp_path):
    """The first live run created #1246, re-listed, found nothing, refused the weekly file and
    created #1247 for the next. Now: one create, its own number, all files on it."""
    gh = LaggyGh(goals_issue=None)
    files = [_file(tmp_path, "weekly-goals.md", goals_comment()),
             _file(tmp_path, "monthly-goals.md", goals_comment("monthly", "2026-11")),
             _file(tmp_path, "quarterly-goals.md", goals_comment("quarterly", "2026-Q4"))]
    assert gs.main(["--repo", REPO, "--post", *files], gh=gh, now=NOW) == 0
    creates = [c for c in gh.calls if "-X" in c and any(a.endswith("/issues") for a in c)]
    posts = [c for c in gh.calls if "-X" in c and any(a.endswith("/issues/99/comments") for a in c)]
    assert len(creates) == 1 and len(posts) == 3


def test_no_eligible_growth_issue_falls_back_to_other_work():
    """Owner, 2026-12-08 (docs/decisions/2026-12-08-growth-fallback.md): with must_pick_growth
    true and no eligible growth issue, the loop builds the best eligible OTHER item. Between
    2026-12-06 and 12-08 sixteen cycles in a row built nothing, because the build prompt said
    only "the top item is a growth issue" and the ranking left the other side as "nothing
    urgent". The fallback must be in the prompt the cycle actually sends, not only in the
    project-manager's definition, which already had a weaker form of it."""
    build = (ROOT / ".claude" / "commands" / "agent-cycle" / "build.md").read_text()
    step2 = build.split("## Step 2")[1].split("## Step 3")[0]
    prompt = step2.split('prompt="""')[1].split('""")')[0]
    assert "RANK THE BEST ELIGIBLE OTHER ITEM" in prompt, "the ranking prompt must carry the fallback"
    assert "never gates them" in prompt, "urgency must not gate the other side"
    assert "build the" in step2 and "best eligible OTHER item" in step2, \
        "the cycle itself must build the other item, not stop"
    pm = (ROOT / ".claude" / "agents" / "project-manager.md").read_text()
    assert "same rigour as a" in pm and "it never gates them" in pm
    claude_md = (ROOT / "CLAUDE.md").read_text()
    assert "best eligible OTHER issue is built, never nothing" in claude_md
    assert (ROOT / "docs" / "decisions" / "2026-12-08-growth-fallback.md").exists()


# --------------------------------------------------------------- one slice a day (2026-12-24)

def _pull(n, ref, merged, updated=None):
    return {"number": n, "head": {"ref": ref}, "merged_at": merged, "updated_at": updated or merged}


class SliceGh(Gh):
    """Gh plus the closed-PR listing, served in pages as GitHub serves it."""

    def __init__(self, pulls=(), **kw):
        super().__init__(**kw)
        self.pulls = list(pulls)

    def __call__(self, args):
        path = next(a for a in args if a.startswith("repos/"))
        if "/pulls?" in path:
            self.calls.append(args)
            page = int(path.rsplit("page=", 1)[1])
            return json.dumps(self.pulls[(page - 1) * 100: page * 100])
        return super().__call__(args)


def test_slices_today_counts_merged_partial_prs_since_midnight_ist():
    gh = SliceGh([
        _pull(1, "partial/2048-a", "2026-11-19T11:00:00Z"),
        _pull(2, "partial/2048-b", "2026-11-18T18:31:00Z"),     # 00:01 IST on the 19th
        _pull(3, "partial/2048-c", "2026-11-18T18:29:00Z"),     # 23:59 IST on the 18th
        _pull(4, "issue/77-x", "2026-11-19T11:00:00Z"),         # a finished fix, not a slice
        _pull(5, "partial/88-x", None, "2026-11-19T11:00:00Z"),  # closed unmerged
    ])
    assert gs.slices_today(gh, REPO, NOW) == {2048: [1, 2]}


def test_slices_today_reads_past_a_full_page_of_todays_prs():
    busy = [_pull(1000 + i, "measurements/1-1", "2026-11-19T11:00:00Z") for i in range(100)]
    gh = SliceGh([*busy, _pull(5, "partial/2048-a", "2026-11-19T01:00:00Z")])
    assert gs.slices_today(gh, REPO, NOW) == {2048: [5]}


@pytest.mark.parametrize("today,week,met", [
    ((0, 0), (32, 7), True),       # 2026-12-23: the week at 82%, the day's first pick
    ((2, 0), (2, 0), True),        # today's share leaves room for an other pick
    ((0, 0), (4, 0), False),       # four cycles say nothing about a week
    ((0, 1), (5, 5), False),       # below target: nothing is held
])
def test_growth_met_is_todays_room_or_a_week_at_target(today, week, met):
    d = lambda t: {"growth": t[0], "other": t[1], "exempt": 0}
    assert gs.growth_met(d(today), d(week)) is met


def test_a_sliced_issue_is_held_only_once_growth_is_met_and_never_when_exempt():
    issues = {2048: _issue(2048, ["growth"]), 9: _issue(9, ["severity:blocker"])}
    slices = {2048: [1], 9: [2]}
    assert gs.held(slices, issues, set(), True) == [2048]
    assert gs.held(slices, issues, set(), False) == []


def test_the_ranking_output_names_the_held_issue(tmp_path, capsys):
    """2026-12-23 replayed: #2048 merged a slice today, the week is far over target."""
    loop = tmp_path / "loop.json"
    loop.write_text(json.dumps({"rows": [_row(i, "2026-11-17T10:00:00Z", 2048) for i in range(6)]}))
    gh = SliceGh([_pull(1, "partial/2048-a", "2026-11-19T11:00:00Z")], issues=[_issue(2048, ["growth"])])
    assert gs.main(["--loop", str(loop), "--measurements", str(tmp_path), "--repo", REPO], gh=gh, now=NOW) == 0
    doc = json.loads(capsys.readouterr().out)
    assert doc["held_until_tomorrow"] == [2048] and doc["growth_met"] is True
    assert doc["slices_merged_today"] == {"2048": [1]}


def test_unreadable_slices_are_an_error_not_an_empty_list(tmp_path, capsys):
    loop = tmp_path / "loop.json"
    loop.write_text(json.dumps({"rows": []}))

    class Down(SliceGh):
        def __call__(self, args):
            if any("/pulls?" in a for a in args):
                raise RuntimeError("HTTP 502")
            return super().__call__(args)
    assert gs.main(["--loop", str(loop), "--measurements", str(tmp_path), "--repo", REPO], gh=Down(), now=NOW) == 1
    assert "held_until_tomorrow" not in capsys.readouterr().out


def test_every_copy_of_started_work_first_carries_the_daily_limit():
    build = (ROOT / ".claude" / "commands" / "agent-cycle" / "build.md").read_text()
    prompt = build.split("## Step 2")[1].split('prompt="""')[1].split('""")')[0]
    assert "STARTED WORK FIRST" in prompt and "held_until_tomorrow" in prompt
    pm = (ROOT / ".claude" / "agents" / "project-manager.md").read_text()
    order = pm.split("**The order is: exempt, then started work")[1].split("\n3. ")[0]
    rule = pm.split("- **Started work ranks first.**")[1].split("\n- ")[0]
    assert "held_until_tomorrow" in order and "held_until_tomorrow" in rule
    assert "open PR is still finished" in order
    assert "slice a day" in (ROOT / "CLAUDE.md").read_text()


# ------------------------------------------- bot-resistant GA4 keys (#2245)

def test_engaged_and_organic_sessions_are_read_from_the_trend_file(tmp_path):
    m = gs.metrics(_mdir(tmp_path), {})
    assert m["ga4_engaged_sessions_28d"] == 40
    assert m["ga4_organic_sessions_28d"] == 55, "Direct is 30; the Organic Search row is the one wanted"
    assert m["ga4_sessions_28d"] == 6, "the daily-sum keys are unchanged"


@pytest.mark.parametrize("trend", [None, {}, {"totals": {}, "by_channel": {}}, {"totals": [], "by_channel": "x"}, [1]])
def test_the_new_keys_are_absent_not_raised_when_the_trend_file_cannot_give_them(tmp_path, trend):
    d = _mdir(tmp_path)
    if trend is None:
        (d / "ga4-trend.json").unlink()
    else:
        (d / "ga4-trend.json").write_text(json.dumps(trend))
    m = gs.metrics(d, {})
    assert "ga4_engaged_sessions_28d" not in m and "ga4_organic_sessions_28d" not in m
    assert m["ga4_sessions_28d"] == 6 and m["gsc_clicks_28d"] == 350


def test_a_channel_list_with_no_organic_row_reports_zero_organic_sessions(tmp_path):
    d = _mdir(tmp_path)
    (d / "ga4-trend.json").write_text(json.dumps({
        "totals": {"current": {"engaged_sessions": 7}},
        "by_channel": [{"channel": "Direct", "current": {"sessions": 30}}]}))
    m = gs.metrics(d, {})
    assert m["ga4_organic_sessions_28d"] == 0 and m["ga4_engaged_sessions_28d"] == 7


def test_a_goal_may_name_the_new_keys_and_the_meter_reads_them(tmp_path):
    goal = {"id": "g1", "goal": "engaged", "metric_key": "ga4_engaged_sessions_28d",
            "baseline": 30, "target": 50, "issues": []}
    assert gs.classify_file(goals_comment(goals=[goal])["body"], NOW) is not None
    m = gs.metrics(_mdir(tmp_path), {})
    assert gs.progress(goal, m, {}) == {"current": 40, "progress": 0.5, "basis": "ga4_engaged_sessions_28d"}
    organic = dict(goal, metric_key="ga4_organic_sessions_28d", baseline=50, target=60)
    assert gs.classify_file(goals_comment(goals=[organic])["body"], NOW) is not None
    assert gs.progress(organic, m, {})["current"] == 55


def test_the_ranking_output_lists_the_new_keys_for_chief_to_name(tmp_path, capsys):
    loop = tmp_path / "loop.json"
    loop.write_text(json.dumps({"rows": []}))
    gh = SliceGh([], issues=[])
    assert gs.main(["--loop", str(loop), "--measurements", str(tmp_path), "--repo", REPO], gh=gh, now=NOW) == 0
    keys = json.loads(capsys.readouterr().out)["metric_keys"]
    assert {"ga4_engaged_sessions_28d", "ga4_organic_sessions_28d"} <= set(keys)
