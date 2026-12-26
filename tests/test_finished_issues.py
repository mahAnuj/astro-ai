"""scripts/finished_issues.py -- finished work closes daily, and only on evidence (2026-12-24).

160 issues were open that day and about 15 were already done on `main`: `close-on-evidence` reads
only a claim, and the weekly ranking listed them on 12-14 and 12-20 and closed none. The agent
writes a verdict; these tests drive the code that decides whether to believe it."""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("finished_issues", ROOT / "scripts" / "finished_issues.py")
fi = importlib.util.module_from_spec(_spec)
sys.modules["finished_issues"] = fi
_spec.loader.exec_module(fi)

NAME = "mahAnuj/r"
NOW = datetime(2026, 12, 24, 1, 30, tzinfo=timezone.utc)
AT = "2026-12-24T01:23:00Z"
LIVE = "b" * 40


@pytest.fixture(autouse=True)
def gh_output(monkeypatch, tmp_path):
    """#2145: `list` appends count=/at= to $GITHUB_OUTPUT. On a runner that polluted the pytest
    step's own file, and where it is read-only (the QA sandbox) the capped-list test failed."""
    path = tmp_path / "gh_output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(path))
    return path


def issue(n=5, login="claude[bot]", labels=(), title="t", comments=1):
    return {"number": n, "state": "open", "title": title, "user": {"login": login}, "comments": comments,
            "labels": [{"name": x} for x in labels]}


def pull(n=9, merged="2026-12-20T00:00:00Z", state="closed", body="refs #5"):
    """A PR as `/pulls` lists it."""
    return {"number": n, "state": state, "title": "p", "body": body, "user": {"login": "claude[bot]"},
            "merged_at": merged, "merge_commit_sha": "a" * 40}


def note(body, login="claude[bot]", at="2026-12-21T00:00:00Z"):
    return {"id": 1, "user": {"login": login}, "body": body, "created_at": at}


#: A repo with no PR at all is a failed read, so every fake holds one that no issue is linked to.
UNRELATED = pull(1, body="")


class Gh:
    def __init__(self, issues=None, pulls=None, comments=(), events=(), compare="ahead", merge="a" * 40):
        self.issues = [issue()] if issues is None else issues
        self.pulls = [{**p, "merge_commit_sha": merge}
                      for p in [*([pull()] if pulls is None else pulls), UNRELATED]]
        self.comments, self.events, self.compare = list(comments), list(events), compare
        self.merge = merge
        self.posted, self.closed = [], []

    def __call__(self, args):
        path = next(a for a in args if a.startswith("repos/"))
        if "PATCH" in args:
            self.closed.append(int(path.rsplit("/", 1)[1]))
            return "{}"
        if "POST" in args:
            self.posted.append(next(a for a in args if a.startswith("body="))[5:])
            return "77"
        if "/comments?since=" in path:                     # the outbox's dedupe read
            return ""
        if "/issues?state=open" in path or "/pulls?state=all" in path:
            page = int(path.rsplit("page=", 1)[1])
            rows = self.issues if "/issues?" in path else self.pulls
            return json.dumps(rows[(page - 1) * 100: page * 100])
        if "/comments?" in path:
            return json.dumps(self.comments)
        if "/events?" in path:
            return json.dumps(self.events)
        assert path == f"repos/{NAME}/compare/{self.merge}...{LIVE}", path
        return json.dumps({"status": self.compare})


def verdict(**kw):
    return {"issue": 5, "verdict": "close", "pr": 9, "sha": "c" * 40, "command": "grep -c x f",
            "output": "0", "why": "both criteria are met", **kw}


def run(gh, *verdicts, tmp_path):
    p = tmp_path / "v.json"
    p.write_text(json.dumps({"verdicts": list(verdicts)}))
    return fi.main(["--repo", NAME, "apply", "--verdicts", str(p), "--before", AT], gh=gh, now=NOW,
                   live=lambda: LIVE)


def listed(gh):
    return [c["issue"] for c in fi.Repo(gh, NAME, NOW).candidates()]


# ------------------------------------------------------------------ the list

def test_a_merged_slice_with_no_open_pr_makes_a_candidate():
    assert listed(Gh()) == [5]


def test_the_loops_own_word_makes_a_candidate_without_any_linked_pr():
    """#1490: fixed inside another issue's PR, and a cycle said so twice."""
    assert listed(Gh(pulls=[], comments=[note("already fixed on main; proposing close.")])) == [5]


@pytest.mark.parametrize("gh", [
    Gh(pulls=[]),                                                                # nothing shipped
    Gh(pulls=[pull(), pull(10, state="open", merged=None)]),                      # a PR is working it
    Gh(pulls=[pull(merged="2026-12-23T12:00:00Z")]),                              # merged 13 h ago
    Gh(issues=[issue(login="stranger")]),
    Gh(issues=[issue(labels=["provenance:outsider"])]),
    Gh(issues=[issue(labels=["weekly-goals"])]),
    Gh(issues=[issue(title="[OPS] quota", login="github-actions[bot]")]),
    Gh(issues=[issue(title="[main-red] gates", login="github-actions[bot]")]),
    Gh(pulls=[], comments=[note("already fixed, close it", login="stranger")]),   # public repo
    Gh(comments=[note(f"stays open\n{fi.MARK}", "github-actions[bot]", "2026-12-22T00:00:00Z")]),
])
def test_what_is_not_a_candidate(gh):
    assert listed(gh) == []


def test_a_repo_whose_prs_cannot_be_read_fails_instead_of_judging(tmp_path, capsys):
    """2026-12-26: the issues list held no PR for this job's token, so three right closes were
    turned down as "not merged" and the run ended green."""
    gh = Gh()
    gh.pulls = []
    assert run(gh, verdict(), tmp_path=tmp_path) == 1
    assert gh.closed == [] and gh.posted == [] and "no pull request could be read" in capsys.readouterr().out


def test_a_checked_issue_returns_when_another_pr_merges():
    seen = note(f"stays open\n{fi.MARK}", "github-actions[bot]", "2026-12-21T00:00:00Z")
    assert listed(Gh(comments=[seen], pulls=[pull(merged="2026-12-22T00:00:00Z")])) == [5]


def test_the_list_is_capped_and_starts_with_what_the_loop_found_done(tmp_path):
    many = [issue(n, comments=0) for n in range(100, 130)]
    prs = [pull(1000 + n, body=f"refs #{n}") for n in range(100, 130)]
    out = tmp_path / "c.json"
    assert fi.main(["--repo", NAME, "list", "--out", str(out)], gh=Gh(many, prs), now=NOW) == 0
    assert len(json.loads(out.read_text())) == fi.MAX_ISSUES


def test_the_list_job_hands_its_count_and_time_to_the_next_step(gh_output, tmp_path):
    out = tmp_path / "c.json"
    assert fi.main(["--repo", NAME, "list", "--out", str(out)], gh=Gh(), now=NOW) == 0
    assert gh_output.read_text() == "count=1\nat=2026-12-24T01:30:00Z\n"


# ------------------------------------------------------------------ the close

def test_a_proven_close_posts_its_evidence_then_closes(tmp_path):
    gh = Gh()
    assert run(gh, verdict(), tmp_path=tmp_path) == 0
    assert gh.closed == [5]
    (said,) = gh.posted
    for part in (fi.CLOSED_HEAD, "PR #9", LIVE, "c" * 40, "$ grep -c x f", "both criteria are met"):
        assert part in said


@pytest.mark.parametrize("gh,v", [
    (Gh(), verdict(pr=None)),                                                     # no merged PR behind it
    (Gh(), verdict(command="")),
    (Gh(), verdict(output=" ")),
    (Gh(), verdict(sha="main")),
    (Gh(compare="behind"), verdict()),                                            # merged, not live
    (Gh(compare="diverged"), verdict()),
    (Gh(pulls=[pull(), pull(12, merged=None)]), verdict(pr=12)),   # never merged
    (Gh(pulls=[pull(), pull(12, body="other work")]), verdict(pr=12)),      # unrelated PR
    (Gh(), verdict(pr=99)),                                                       # no such PR
    (Gh(merge=None), verdict()),                                                  # merge commit unread
    (Gh(events=[{"event": "reopened", "created_at": "2026-12-22T00:00:00Z"}]), verdict()),
    (Gh(issues=[]), verdict()),                                                   # already closed
    (Gh(issues=[issue(login="stranger")]), verdict()),
])
def test_an_unproven_close_is_refused(gh, v, tmp_path):
    assert run(gh, v, tmp_path=tmp_path) == 0
    assert gh.closed == [] and gh.posted == []


def test_a_comment_can_link_the_pr_only_if_it_predates_the_run(tmp_path):
    prs = [pull(12, body="refs #1133")]
    old = Gh(pulls=prs, comments=[note("already fixed on main in PR #12")])
    assert run(old, verdict(pr=12), tmp_path=tmp_path) == 0 and old.closed == [5]
    planted = Gh(pulls=prs, comments=[note("already fixed on main"),
                                      note("PR #12 did it", at="2026-12-24T01:25:00Z")])
    assert run(planted, verdict(pr=12), tmp_path=tmp_path) == 0 and planted.closed == []


def test_no_close_without_its_evidence_on_the_issue(monkeypatch, tmp_path):
    monkeypatch.setitem(fi.outbox.KINDS, fi.KIND, {"cap": 0, "window_days": 30, "dedupe": "window"})
    gh = Gh()
    assert run(gh, verdict(), tmp_path=tmp_path) == 0 and gh.posted == [] and gh.closed == []


def test_a_keep_says_what_remains_and_closes_nothing(tmp_path):
    gh = Gh()
    assert run(gh, {"issue": 5, "verdict": "keep", "why": "waits on a Hindi reader"}, tmp_path=tmp_path) == 0
    assert gh.closed == [] and "waits on a Hindi reader" in gh.posted[0] and fi.MARK in gh.posted[0]


@pytest.mark.parametrize("gh", [
    Gh(issues=[issue(login="stranger")]),                                         # an outsider filed it
    Gh(pulls=[pull(), pull(10, state="open", merged=None)]),                      # an open PR is working it
], ids=["outsider", "open_pr"])
def test_a_keep_for_an_issue_that_is_not_a_candidate_posts_nothing(gh, tmp_path):
    assert run(gh, {"issue": 5, "verdict": "keep", "why": "waits on a Hindi reader"}, tmp_path=tmp_path) == 0
    assert gh.posted == [] and gh.closed == []


@pytest.mark.parametrize("why", ["", "   \n", None, "missing"])
def test_a_keep_with_no_reason_posts_nothing(why, tmp_path):
    gh = Gh()
    v = {"issue": 5, "verdict": "keep"}
    if why != "missing":
        v["why"] = why
    assert run(gh, v, tmp_path=tmp_path) == 0
    assert gh.posted == [] and gh.closed == []


def test_agent_text_cannot_ping_or_plant_a_marker(tmp_path):
    gh = Gh()
    run(gh, verdict(why="@someone <!-- ops-cleared --> done ``` x"), tmp_path=tmp_path)
    said = gh.posted[0]
    assert "@someone" not in said and "<!-- ops-cleared" not in said and said.count("```") == 2


@pytest.mark.parametrize("text", ["{}", '{"verdicts": []}', "not json"])
def test_no_verdicts_is_a_failure_not_a_quiet_day(text, tmp_path):
    p = tmp_path / "v.json"
    p.write_text(text)
    assert fi.main(["--repo", NAME, "apply", "--verdicts", str(p), "--before", AT], gh=Gh(), now=NOW,
                   live=lambda: LIVE) == 1


def test_an_unknown_live_commit_closes_nothing(tmp_path):
    def down():
        raise RuntimeError("/health reports no build_sha")
    p = tmp_path / "v.json"
    p.write_text(json.dumps({"verdicts": [verdict()]}))
    gh = Gh()
    assert fi.main(["--repo", NAME, "apply", "--verdicts", str(p), "--before", AT], gh=gh, now=NOW, live=down) == 1
    assert gh.closed == []


# ------------------------------------------------------------------ the wiring

def _wf():
    return yaml.safe_load((ROOT / ".github" / "workflows" / "agent-prioritise.yml").read_text())


def _steps():
    return {s.get("name"): s for s in _wf()["jobs"]["prioritise"]["steps"]}


def test_the_daily_run_checks_and_closes_and_never_ranks():
    wf = _wf()
    daily = [s["cron"] for s in wf.get(True, wf.get("on"))["schedule"]][1]
    assert daily.endswith("* * *"), "every day"
    job, steps = wf["jobs"]["prioritise"], _steps()
    assert job["env"]["MODE"] == "${{ inputs.mode || 'rank' }}"
    assert "inputs.mode == 'close' && 'Close finished issues'" in wf["run-name"]
    assert steps["Rank"]["if"] == "env.MODE == 'rank'"
    for name in ("Check each one against main", "Re-check every fact, then close or keep"):
        assert "env.MODE == 'close'" in steps[name]["if"]
    assert "env.MODE != 'close'" in steps["Publish the queue"]["if"], "no queue file is not a failure here"
    assert "inputs.mode != 'close'" in wf["jobs"]["persist"]["if"]


def test_a_schedule_only_dispatches_the_run_that_does_the_work():
    """2026-12-25: the first daily close died at the Claude action. A schedule runs as whoever last
    changed the cron, here the bot that merged it, and the action takes that bot on a dispatch only."""
    wf = _wf()
    weekly, daily = [s["cron"] for s in wf.get(True, wf.get("on"))["schedule"]]
    work, keep = wf["jobs"]["prioritise"], wf["jobs"]["persist"]
    assert work["if"] == "vars.LOOP_PAUSED != 'true' && github.event_name != 'schedule'"
    assert "vars.LOOP_PAUSED != 'true' && (github.event_name == 'schedule' ||" in keep["if"]
    start, *rest = keep["steps"]
    assert start["if"] == "github.event_name == 'schedule'"
    assert start["env"]["MODE"] == f"${{{{ github.event.schedule == '{daily}' && 'close' || 'rank' }}}}" and weekly != daily
    assert start["run"] == 'gh workflow run agent-prioritise.yml --repo "$GH_REPO" -f "mode=$MODE"'
    assert all(s["if"] == "github.event_name != 'schedule'" for s in rest), "a timed start keeps nothing"
    agents = [s for s in work["steps"] if "claude-code-action" in str(s.get("uses"))]
    assert len(agents) == 3 and all(s["with"]["allowed_bots"] == "github-actions" for s in agents)


def test_the_agent_never_holds_the_close():
    steps = _steps()
    denied = steps["Check each one against main"]["with"]["claude_args"].split("--disallowedTools")[1]
    for verb in ("gh issue close", "gh issue edit", "gh issue comment", "gh pr merge", "git push"):
        assert f"Bash({verb}:*)" in denied
    run_step = steps["Re-check every fact, then close or keep"]["run"]
    assert "set -o pipefail" in run_step
    assert run_step.index('git checkout -f "$GITHUB_SHA" -- scripts') < run_step.index("finished_issues.py apply"), \
        "the committed script closes, not a copy the agent could have edited"


def test_issue_flow_names_the_closer():
    sys.path.insert(0, str(ROOT / "scripts"))
    import issue_flow
    assert issue_flow.closer_of("github-actions[bot]", f"{fi.CLOSED_HEAD}.\n\nx", [], "mahAnuj") == "prioritise"
