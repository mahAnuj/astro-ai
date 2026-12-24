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


def issue(n=5, login="claude[bot]", labels=(), title="t", comments=1):
    return {"number": n, "title": title, "user": {"login": login}, "comments": comments,
            "labels": [{"name": x} for x in labels]}


def pull(n=9, ref="partial/5-x", merged="2026-12-20T00:00:00Z", state="closed", body="refs #5", base="main"):
    return {"number": n, "state": state, "title": "p", "body": body, "head": {"ref": ref},
            "merged_at": merged, "merge_commit_sha": "a" * 40, "base": {"ref": base}}


def note(body, login="claude[bot]", at="2026-12-21T00:00:00Z"):
    return {"id": 1, "user": {"login": login}, "body": body, "created_at": at}


class Gh:
    def __init__(self, issues=None, pulls=None, comments=(), events=(), compare="ahead"):
        self.issues = [issue()] if issues is None else issues
        self.pulls = [pull()] if pulls is None else pulls
        self.comments, self.events, self.compare = list(comments), list(events), compare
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
        if "/issues?state=open" in path:
            return json.dumps(self.issues)
        if "/pulls?state=all" in path:
            return json.dumps(self.pulls)
        if "/comments?" in path:
            return json.dumps(self.comments)
        if "/events?" in path:
            return json.dumps(self.events)
        if "/compare/" in path:
            return json.dumps({"status": self.compare})
        n = int(path.rsplit("/", 1)[1])
        return json.dumps(next(p for p in self.pulls if p["number"] == n))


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


def test_a_checked_issue_returns_when_another_pr_merges():
    seen = note(f"stays open\n{fi.MARK}", "github-actions[bot]", "2026-12-21T00:00:00Z")
    assert listed(Gh(comments=[seen], pulls=[pull(merged="2026-12-22T00:00:00Z")])) == [5]


def test_the_list_is_capped_and_starts_with_what_the_loop_found_done(tmp_path):
    many = [issue(n, comments=0) for n in range(100, 130)]
    prs = [pull(1000 + n, f"partial/{n}-x", body="") for n in range(100, 130)]
    out = tmp_path / "c.json"
    assert fi.main(["--repo", NAME, "list", "--out", str(out)], gh=Gh(many, prs), now=NOW) == 0
    assert len(json.loads(out.read_text())) == fi.MAX_ISSUES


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
    (Gh(pulls=[pull(), pull(12, "feat/x", merged=None, body="")]), verdict(pr=12)),   # never merged
    (Gh(pulls=[pull(), pull(12, "feat/x", body="other work")]), verdict(pr=12)),      # unrelated PR
    (Gh(pulls=[pull(base="release")]), verdict()),
    (Gh(events=[{"event": "reopened", "created_at": "2026-12-22T00:00:00Z"}]), verdict()),
    (Gh(issues=[]), verdict()),                                                   # already closed
    (Gh(issues=[issue(login="stranger")]), verdict()),
])
def test_an_unproven_close_is_refused(gh, v, tmp_path):
    assert run(gh, v, tmp_path=tmp_path) == 0
    assert gh.closed == [] and gh.posted == []


def test_a_comment_can_link_the_pr_only_if_it_predates_the_run(tmp_path):
    prs = [pull(12, "partial/1133-x", body="")]
    old = Gh(pulls=prs, comments=[note("already fixed on main in PR #12")])
    assert run(old, verdict(pr=12), tmp_path=tmp_path) == 0 and old.closed == [5]
    planted = Gh(pulls=prs, comments=[note("already fixed on main"),
                                      note("PR #12 did it", at="2026-12-24T01:25:00Z")])
    assert run(planted, verdict(pr=12), tmp_path=tmp_path) == 0 and planted.closed == []


def test_a_keep_says_what_remains_and_closes_nothing(tmp_path):
    gh = Gh()
    assert run(gh, {"issue": 5, "verdict": "keep", "why": "waits on a Hindi reader"}, tmp_path=tmp_path) == 0
    assert gh.closed == [] and "waits on a Hindi reader" in gh.posted[0] and fi.MARK in gh.posted[0]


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


def test_the_daily_run_checks_and_closes_and_never_ranks():
    wf = _wf()
    crons = [s["cron"] for s in wf.get(True, wf.get("on"))["schedule"]]
    daily = crons[1]
    assert daily.endswith("* * *"), "every day"
    jobs = wf["jobs"]
    assert f"github.event.schedule == '{daily}'" in jobs["finished-check"]["if"]
    assert f"github.event.schedule != '{daily}'" in jobs["prioritise"]["if"]
    assert "inputs.mode != 'close'" in jobs["prioritise"]["if"]
    assert f"github.event.schedule == '{daily}'" in wf["run-name"]


def test_the_agent_never_holds_the_close():
    jobs = _wf()["jobs"]
    check, close = jobs["finished-check"], jobs["finished-close"]
    assert check["permissions"]["issues"] == "read"
    agent = next(s for s in check["steps"] if "claude-code-action" in str(s.get("uses")))
    denied = agent["with"]["claude_args"].split("--disallowedTools")[1]
    for verb in ("gh issue close", "gh issue edit", "gh issue comment", "gh pr merge", "git push"):
        assert f"Bash({verb}:*)" in denied
    assert not any("claude-code-action" in str(s.get("uses")) for s in close["steps"])
    run_step = next(s["run"] for s in close["steps"] if "finished_issues.py apply" in s.get("run", ""))
    assert "set -o pipefail" in run_step


def test_issue_flow_names_the_closer():
    sys.path.insert(0, str(ROOT / "scripts"))
    import issue_flow
    assert issue_flow.closer_of("github-actions[bot]", f"{fi.CLOSED_HEAD}.\n\nx", [], "mahAnuj") == "prioritise"
