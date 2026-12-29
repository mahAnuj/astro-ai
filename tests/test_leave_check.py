"""The weekly leave check (2026-12-28): `fetch_ga4.py --leaving` and `scripts/leave_check.py`.

Each test is a way it could pick the wrong page or say more than the figures do: automated Direct traffic
ranked as people leaving, a saved chart's address written to a file, a satisfied quick-answer reader counted
as lost, a page with a handful of visits picked, the same page picked while its fix is being scored, or a
stranger's issue steering the pick. Hermetic: GA4 and GitHub are stubs."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


ga, lc = _load("fetch_ga4"), _load("leave_check")
NOW = datetime(2026, 12, 28, 20, tzinfo=timezone.utc)
WIN = ["2026-12-12", "2026-12-25"]


# ---- the export -----------------------------------------------------------------------------------

def _export(monkeypatch, capsys, landings, went_on, *flags):
    bodies = []

    def post(url, body, bearer):
        bodies.append(body)
        if "dimensions" in body:
            return {"rows": [{"dimensionValues": [{"value": a}, {"value": c}],
                              "metricValues": [{"value": str(v)} for v in (n, e, s)]}
                             for a, c, n, e, s in landings], "rowCount": len(landings)}
        path = body["dimensionFilter"]["andGroup"]["expressions"][0]["filter"]["inListFilter"]["values"]
        n = next((v for k, v in went_on.items() if k in path), 0)
        return {"rows": [{"metricValues": [{"value": str(n)}]}]} if n else {}

    monkeypatch.setattr(ga, "post", post)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(ga, "window", lambda days: tuple(WIN))
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "1", "--days", "14", "--leaving", *flags])
    assert ga.main() == 0
    return json.loads(capsys.readouterr().out), bodies


LANDINGS = [("/hi/rashifal", "Organic Search", 80, 48, 1900), ("/hi/rashifal", "Direct", 60, 0, 0),
            ("/learn/x/", "Organic Search", 30, 15, 900), ("/learn/x", "Referral", 10, 5, 100),
            ("/r/Ab12Cd", "Organic Search", 9, 9, 9), ("/admin/ops", "Organic Search", 9, 9, 9),
            ("(not set)", "Organic Search", 14, 0, 0), ("/bots", "Direct", 200, 0, 0)]


def test_a_page_is_its_people_and_how_many_of_them_reached_a_second_page(monkeypatch, capsys):
    out, _ = _export(monkeypatch, capsys, LANDINGS, {"/hi/rashifal": 12, "/learn/x": 25})
    assert [r["path"] for r in out["rows"]] == ["/hi/rashifal", "/learn/x"]
    hub, learn = out["rows"]
    assert (hub["sessions"], hub["went_on"], hub["left"], hub["direct_sessions"]) == (80, 12, 68, 60)
    assert (hub["left_after_reading"], hub["left_quickly"]) == (36, 32)
    # The two spellings of one page are one page, and "engaged" can never exceed those who left.
    assert (learn["sessions"], learn["left_after_reading"], learn["left_quickly"]) == (40, 0, 15)
    assert out["window"] == WIN and out["days"] == 14


def test_no_saved_chart_or_admin_address_is_written(monkeypatch, capsys):
    out, _ = _export(monkeypatch, capsys, LANDINGS, {})
    assert "/r/" not in json.dumps(out) and "/admin" not in json.dumps(out)


def test_the_second_page_request_leaves_out_the_page_itself_and_direct(monkeypatch, capsys):
    _, bodies = _export(monkeypatch, capsys, LANDINGS, {})
    landed, elsewhere, channels = bodies[2]["dimensionFilter"]["andGroup"]["expressions"]
    assert landed["filter"]["fieldName"] == "landingPage"
    assert landed["filter"]["inListFilter"]["values"] == ["/learn/x", "/learn/x/"]
    f = elsewhere["notExpression"]["filter"]
    assert f["fieldName"] == "pagePath" and {"/learn/x", "/learn/x/", "(not set)"} <= set(f["inListFilter"]["values"])
    assert channels["notExpression"]["filter"]["inListFilter"]["values"] == ["Direct", "Unassigned"]


def test_opening_your_sign_from_the_daily_hub_is_not_a_second_page(monkeypatch, capsys):
    """A tap on a sign opens its own page from 2026-12-28; before, the reading opened in place. The visitor is still
    reading what they came for, so the share that goes on must not jump on the day the layout changed."""
    _, bodies = _export(monkeypatch, capsys, LANDINGS, {})
    hub, learn = (b["dimensionFilter"]["andGroup"]["expressions"] for b in bodies[1:3])
    f = hub[3]["notExpression"]["filter"]
    assert f["fieldName"] == "pagePath" and f["stringFilter"]["matchType"] == "FULL_REGEXP"
    rx = re.compile(f["stringFilter"]["value"])
    assert all(rx.fullmatch(p) for p in ("/hi/rashifal/leo", "/rashifal/leo", "/rashifal/leo/"))
    assert not any(rx.fullmatch(p) for p in ("/rashifal/2027", "/hi/rashifal/2027", "/rashifal/2027/planets", "/kundli"))
    assert len(learn) == 3


def test_a_failed_request_leaves_no_partial_figures(monkeypatch, capsys):
    def post(url, body, bearer):
        raise ga.ApiError("HTTP 503", 503)
    monkeypatch.setattr(ga, "post", post)
    monkeypatch.setattr(ga, "token", lambda: "t")
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "1", "--leaving"])
    with pytest.raises(SystemExit):
        ga.main()
    assert capsys.readouterr().out == ""


def test_leaving_is_a_report_of_its_own(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["fetch_ga4.py", "--property", "1", "--leaving", "--events"])
    with pytest.raises(SystemExit, match="separate report"):
        ga.main()


# ---- the pick -------------------------------------------------------------------------------------

def _row(path, sessions, went_on, after_reading):
    left = sessions - went_on
    return {"path": path, "sessions": sessions, "went_on": went_on, "went_on_rate": went_on / sessions,
            "left": left, "left_after_reading": after_reading, "left_quickly": left - after_reading,
            "avg_engagement_seconds": 24, "direct_sessions": 5}


def _build(rows, issues=(), days=14):
    return lc.build({"days": days, "window": WIN, "rows": rows}, None if issues is None else list(issues), NOW)


def _issue(n, path, days_ago, closed_days_ago=None, login="claude[bot]"):
    at = lambda d: (NOW - timedelta(days=d)).strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    return {"number": n, "body": f"<!-- leave-check: {path} -->\n## Finding", "user": {"login": login},
            "created_at": at(days_ago), "closed_at": None if closed_days_ago is None else at(closed_days_ago)}


HUB, ARTICLE = _row("/hi/rashifal", 150, 20, 70), _row("/learn/x", 100, 15, 40)


def test_the_page_that_loses_the_most_readers_is_picked_with_a_target():
    d = _build([ARTICLE, _row("/learn/y", 90, 40, 30)])
    assert d["pick"]["path"] == "/learn/x" and d["pick"]["lost"] == 85
    assert [c["path"] for c in d["next"]] == ["/learn/y"]
    assert "15 of 100 sessions" in d["pick"]["ga4_line"] and WIN[0] in d["pick"]["ga4_line"]
    assert "at least 26% (from 15%) on at least 150 sessions" in d["pick"]["metric_line"]


def test_a_reader_who_got_a_quick_answer_is_not_a_reader_lost():
    """130 left the daily page, but 70 of them had read it: 60 lost, fewer than the article's 85."""
    d = _build([HUB, ARTICLE])
    assert d["pick"]["path"] == "/learn/x"
    hub = next(c for c in d["pages"] if c["path"] == "/hi/rashifal")
    assert hub["answer_page"] and hub["lost"] == 60


@pytest.mark.parametrize("path,answer", [
    ("/rashifal", True), ("/hi/rashifal/leo", True), ("/panchang", True), ("/muhurat/vivah", True),
    ("/rashifal/2027", False), ("/hi/rashifal/2027", False), ("/", False), ("/learn/sade-sati", False),
    ("/kundli", False)])
def test_which_pages_are_opened_for_a_quick_answer(path, answer):
    assert lc.candidate(_row(path, 100, 10, 40), 14, WIN)["answer_page"] is answer


def test_too_little_data_is_said_and_nothing_is_picked():
    d = _build([_row("/learn/a", 45, 12, 20), _row("/learn/b", 26, 0, 10)])
    assert d["pick"] is None and d["next"] == []
    assert d["why_none"].startswith("too little data")
    assert "**No pick:** too little data" in lc.markdown(d)


def test_the_target_is_a_rise_the_traffic_can_show_and_never_a_token_one():
    small, big = (lc.candidate(_row("/learn/x", n, n // 5, 10), 14, WIN) for n in (80, 2000))
    assert small["smallest_rise"] > lc.MIN_RISE and small["target_rate"] == pytest.approx(0.2 + small["smallest_rise"], abs=0.002)
    assert big["smallest_rise"] < 0.05 and big["target_rate"] == pytest.approx(0.30)


def test_a_page_whose_fix_is_open_or_being_scored_is_left_alone():
    for busy in (_issue(1, "/learn/x", 20), _issue(1, "/learn/x", 60, closed_days_ago=30)):
        d = _build([ARTICLE, HUB], [busy])
        assert d["pick"]["path"] == "/hi/rashifal" and d["being_scored"] == {"/learn/x": 1}
    scored = _issue(1, "/learn/x", 90, closed_days_ago=40)
    assert _build([ARTICLE, HUB], [scored])["pick"]["path"] == "/learn/x"


def test_one_pick_a_week_even_when_the_run_happens_twice():
    d = _build([ARTICLE, HUB], [_issue(7, "/learn/x", 0)])
    assert d["pick"] is None and "#7 on /learn/x" in d["why_none"]


def test_a_strangers_issue_does_not_steer_the_pick():
    d = _build([ARTICLE, HUB], [_issue(7, "/learn/x", 0, login="someone")])
    assert d["pick"]["path"] == "/learn/x"


def test_when_the_earlier_picks_cannot_be_read_nothing_is_picked():
    d = _build([ARTICLE], None)
    assert d["pick"] is None and "could not be read" in d["why_none"]

    def gh(args):
        raise RuntimeError("403")
    assert lc.read_issues(gh) is None


def test_the_command_writes_the_pick_and_exits_2_without_figures(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(lc, "read_issues", lambda: [])
    src, out = tmp_path / "l.json", tmp_path / "p.json"
    assert lc.main(["pick", "--leaving", str(src), "--out", str(out)]) == 2 and not out.exists()
    src.write_text(json.dumps({"days": 14, "window": WIN, "rows": [ARTICLE]}))
    assert lc.main(["pick", "--leaving", str(src), "--out", str(out)]) == 0
    assert json.loads(out.read_text())["pick"]["path"] == "/learn/x"
    assert lc.HEADING in capsys.readouterr().out


@pytest.mark.parametrize("doc", [
    {"days": 14, "window": WIN, "rows": [{"path": "/a", "sessions": 0, "went_on": 0, "left": 0, "left_after_reading": 0,
                                           "left_quickly": 0, "avg_engagement_seconds": 0, "direct_sessions": 0}]},
    {"days": 0, "window": WIN, "rows": [ARTICLE]},
], ids=["a page with no sessions", "a window of 0 days"])
def test_a_zero_in_the_export_ends_the_check_with_its_own_warning_and_exit_2(tmp_path, monkeypatch, capsys, doc):
    # #2320: a zero divisor raised ZeroDivisionError, which main() did not catch, so the traceback failed the
    # step. The check is advisory (the discover workflow carries on without it), so it warns and exits 2.
    monkeypatch.setattr(lc, "read_issues", lambda: [])
    src, out = tmp_path / "l.json", tmp_path / "p.json"
    src.write_text(json.dumps(doc))
    assert lc.main(["pick", "--leaving", str(src), "--out", str(out)]) == 2
    assert not out.exists()
    assert "could not read" in capsys.readouterr().out


def test_a_report_that_says_nothing_about_the_check_gets_its_table(tmp_path):
    pick, report = tmp_path / "p.json", tmp_path / "r.md"
    pick.write_text(json.dumps(_build([ARTICLE])))
    args = ["report", "--pick", str(pick), "--report", str(report)]
    assert lc.main(args) == 0 and not report.exists(), "an empty run must still read as a run with no report"
    report.write_text("# /discover report\n")
    lc.main(args)
    assert report.read_text().count(lc.HEADING) == 1 and "/learn/x" in report.read_text()
    lc.main(args)
    assert report.read_text().count(lc.HEADING) == 1


# ---- the wiring -----------------------------------------------------------------------------------

def _norm(rel):
    return " ".join((ROOT / rel).read_text(encoding="utf-8").split())


def test_discover_runs_the_check_before_the_agent_and_cannot_be_failed_by_it():
    steps = yaml.safe_load((ROOT / ".github/workflows/agent-discover.yml").read_text())["jobs"]["discover"]["steps"]
    at = lambda s: next(i for i, x in enumerate(steps) if s in str(x))  # noqa: E731
    pick, agent = at("leave_check.py pick"), at("claude-code-action")
    keep, publish = at("leave_check.py report"), next(i for i, s in enumerate(steps) if s.get("name") == "Publish the report")
    assert pick < agent < keep < publish
    assert steps[pick]["continue-on-error"] is True and steps[keep]["continue-on-error"] is True
    assert "--days 14 --leaving > /tmp/ga4-leaving.json" in steps[pick]["run"]
    assert "GH_TOKEN" in steps[pick]["env"]
    assert "/tmp/leave-check.json" in steps[agent]["with"]["prompt"]


def test_the_dispatched_prompt_asks_for_the_one_issue_with_the_mark_the_script_reads():
    t = _norm(".claude/commands/discover.md")
    start = t.index('subagent_type="seo-growth"')
    prompt = t[start:t.index('"""', t.index('prompt="""', start) + 10)]
    assert "/tmp/leave-check.json" in prompt and "exactly ONE issue" in prompt
    for text in (prompt, _norm(".claude/agents/seo-growth.md"), _norm(".claude/agents/analyst.md")):
        assert "<!-- leave-check: <" in text
        assert lc.MARK.search(text.replace("<the pick's path>", "/a").replace("<path>", "/a"))


def test_a_fix_already_merged_without_an_issue_is_looked_for():
    """On the first real figures (2026-12-12 to 12-25) both pages with enough visits already had a fix: one under a
    closed issue (#2069), one in a session's PR with no issue at all (#2318), which a search of issues misses."""
    assert "issues AND pull requests" in _norm(".claude/agents/seo-growth.md")
    assert "closed or merged in the last 35 days" in _norm(".claude/agents/seo-growth.md")
    assert "no issue or PR, open or merged in the last 35 days" in _norm(".claude/commands/discover.md")


def test_the_fix_waits_on_nobody_and_is_not_another_title_edit():
    assert "It waits on nobody." in _norm(".claude/commands/discover.md")
    assert "Not a title, a description or a rewrite" in _norm(".claude/agents/seo-growth.md")
