"""#1186: liveness -- every event reaches an end, every ready PR merges.

Each finding is driven on fake API data until it fires, then the data is
moved to its resolved state and the finding must clear. The replay at the end
is the 2026-11-16/17 shape the owner found by hand: a QA PASS bound to the
head, gates red on that same head, the fix marked dispatched and its queue
entry dropped as "waiting to merge" (#1121, #1127, #1136, #1138).
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
_spec = importlib.util.spec_from_file_location("liveness", ROOT / "scripts" / "liveness.py")
lv = importlib.util.module_from_spec(_spec)
sys.modules["liveness"] = lv
_spec.loader.exec_module(lv)
cq = lv.cycle_queue
_fspec = importlib.util.spec_from_file_location("file_ops_findings", ROOT / "scripts" / "file_ops_findings.py")
fof = importlib.util.module_from_spec(_fspec)
_fspec.loader.exec_module(fof)

REPO = "owner/repo"
NOW = datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)
H, OLD = "a" * 40, "b" * 40
AUTHORS = {"claude[bot]", "github-actions[bot]", "shubhagya-publisher[bot]", "owner"}


def ago(hours: float) -> str:
    return (NOW - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _err(e: str | Exception) -> Exception:
    """An Exception instance is raised as given; a string is a RuntimeError (what run_gh raises)."""
    return e if isinstance(e, Exception) else RuntimeError(e)


class Api:
    def __init__(self):
        self.queue: list[dict] = []          # repo comment feed (queue entries)
        self.comments: dict[int, list[dict]] = {}
        self.prs: list[dict] = []
        self.runs = {"agent-work.yml": [], "agent-measure.yml": [], "pr-gates.yml": [], "verify-build.yml": [],
                     "agent-merge.yml": []}
        self.dispatches: list[list[str]] = []    # `gh workflow run ...` calls (#1759)
        self.dispatch_error: str | Exception | None = None   # make `workflow run` fail
        self.merge_runs_error: str | Exception | None = None  # make the agent-merge runs read fail
        self._id = 0
        self.old_runs: list[dict] = []       # gate runs older than the shared page
        self.posts: list[tuple[int, str]] = []   # comments written (#2127)
        self.post_error = ""                 # a POST whose body holds this text fails
        self.reruns: list[list[str]] = []    # `gh run rerun ...` calls (#770)
        self.rerun_error: str | Exception | None = None

    def entry(self, kind, target, *, state="", on, head="", age=8.0, note=""):
        self._id += 1
        mark = f"{cq.MARK}-{state}" if state else cq.MARK
        body = f"<!-- {mark}: kind={kind} target={target} by=qa-on-green" + (f" head={head}" if head else "") \
            + f" -->\nQueued.{note}"
        self.queue.append({"id": self._id, "body": body, "created_at": ago(age), "updated_at": ago(age),
                           "login": cq.WRITER, "issue_url": f"https://api.github.com/repos/{REPO}/issues/{on}"})

    def pr(self, num, *, head=H, ref="issue/55-x", labels=(), login="claude[bot]"):
        self.prs.append({"number": num, "head": {"sha": head, "ref": ref}, "user": {"login": login},
                         "labels": [{"name": l} for l in labels]})

    def say(self, num, body, *, login="claude[bot]", age=10.0):
        self.comments.setdefault(num, []).append({"body": body, "created_at": ago(age), "login": login})

    def gate(self, wf, head, conclusion, *, age=3.0, status="completed"):
        self.runs[wf].append({"id": len(self.runs[wf]) + 1, "head_sha": head, "status": status,
                              "conclusion": conclusion, "created_at": ago(age + 0.5),
                              "updated_at": ago(age), "name": lv.GATE_WORKFLOWS[wf]})

    def __call__(self, args):
        if args[:2] == ["workflow", "run"]:
            if self.dispatch_error:
                raise _err(self.dispatch_error)
            self.dispatches.append(args)
            return ""
        if args[:2] == ["run", "rerun"]:
            if self.rerun_error:
                raise _err(self.rerun_error)
            self.reruns.append(args)
            return ""
        if args[:3] == ["api", "-X", "POST"]:
            if self.post_error and self.post_error in args[5]:
                raise RuntimeError("post refused")
            n = int(args[3].split("/issues/")[1].split("/")[0])
            body = args[5].removeprefix("body=")
            self.posts.append((n, body))
            self._id += 1
            when = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
            self.comments.setdefault(n, []).append({"body": body, "created_at": when, "login": cq.WRITER})
            self.queue.append({"id": self._id, "body": body, "created_at": when, "updated_at": when,
                               "login": cq.WRITER, "issue_url": f"https://api.github.com/repos/{REPO}/issues/{n}"})
            return ""
        if args[0] == "api" and "/actions/workflows/agent-merge.yml/" in args[1] and self.merge_runs_error:
            raise _err(self.merge_runs_error)
        if args[:2] == ["api", "--paginate"] and "/issues/comments?" in args[2]:
            return "\n".join(json.dumps(c) for c in self.queue)
        if args[:2] == ["api", "--paginate"]:
            n = int(args[2].split("/issues/")[1].split("/")[0])
            return "\n".join(json.dumps(c) for c in self.comments.get(n, []))
        if args[0] == "api" and "/actions/runs?head_sha=" in args[1]:
            sha = args[1].split("head_sha=")[1].split("&")[0]
            return json.dumps({"workflow_runs": [r for wf in ("pr-gates.yml", "verify-build.yml")
                                                 for r in self.old_runs if r["head_sha"] == sha]})
        if args[0] == "api" and "/actions/workflows/" in args[1]:
            wf = args[1].split("/actions/workflows/")[1].split("/")[0]
            return json.dumps({"workflow_runs": self.runs[wf]})
        if args[0] == "api" and "/pulls?state=open" in args[1]:
            return json.dumps(self.prs)
        raise AssertionError(f"unexpected gh call: {args}")


def kinds(api):
    return {f["kind"]: f for f in lv.find(api, REPO, NOW, AUTHORS)}


# ------------------------------------------------------------ inbox-stale

def test_inbox_stale_fires_on_an_old_pending_entry_and_clears_once_taken_by_a_finished_run():
    api = Api()
    api.entry("pr", 649, on=649, age=7)
    f = kinds(api)["inbox-stale"]
    assert "`pr=649` on #649 (pending" in f["detail"] and "**Lever:**" in f["detail"]
    assert f["targets"] and f["level"] == "amber"
    api.queue[0]["body"] = api.queue[0]["body"].replace(f"{cq.MARK}: ", f"{cq.MARK}-taken: ") \
        + "\n\n**Taken:** agent-work run `777` started"
    api.runs["agent-work.yml"].append({"id": 777, "status": "completed"})
    assert "inbox-stale" not in kinds(api)


def test_a_taken_entry_whose_run_is_still_going_after_6h_is_stale():
    api = Api()
    api.entry("issue", 55, state="taken", on=55, age=7, note="\n\n**Taken:** agent-work run `778` started")
    api.runs["agent-work.yml"].append({"id": 778, "status": "in_progress"})
    assert "inbox-stale" in kinds(api)


def test_young_entries_and_dropped_ones_are_not_stale():
    api = Api()
    api.entry("pr", 1, on=1, age=5)
    api.entry("pr", 2, state="dropped", on=2, age=30)
    api.entry("pr", 3, state="claimed", on=3, age=2)
    assert "inbox-stale" not in kinds(api)


# --------------------------------------------------------- ready-unmerged

def _ready(api, num=1127, *, pass_age=8.0, labels=("qa-pass",)):
    api.pr(num, labels=labels)
    api.gate("pr-gates.yml", H, "success", age=9)
    api.say(num, f"QA: PASS — verified at `{H}`\nnotes", login="shubhagya-publisher[bot]", age=pass_age)


def test_ready_unmerged_fires_after_6h_and_clears_when_merged():
    api = Api()
    _ready(api)
    f = kinds(api)["ready-unmerged"]
    assert "PR #1127 at `aaaaaaa`" in f["detail"] and f["level"] == "red"
    assert "agent-merge" in f["detail"] and "dispatches one `agent-merge.yml` sweep itself" in f["detail"]
    api.prs.clear()                                 # merged: no longer open
    assert "ready-unmerged" not in kinds(api)


def test_ready_is_not_raised_before_6h_or_on_a_stale_pass_or_a_qa_fail():
    api = Api()
    _ready(api, pass_age=3)
    assert "ready-unmerged" not in kinds(api)
    api = Api()
    api.pr(1, labels=("qa-pass",))
    api.gate("pr-gates.yml", H, "success")
    api.say(1, f"QA: PASS — verified at `{OLD}`", login="shubhagya-publisher[bot]", age=20)       # an earlier commit
    assert "ready-unmerged" not in kinds(api)
    api = Api()
    _ready(api, labels=("qa-pass", "qa-fail"))
    assert "ready-unmerged" not in kinds(api)


def test_a_held_PR_is_ready_only_once_chief_cleared_ITS_head():
    api = Api()
    _ready(api, labels=("qa-pass", "needs-human-review"))
    assert "ready-unmerged" not in kinds(api), "a hold is chief's, not a stall"
    api.prs[0]["labels"].append({"name": "chief-cleared"})
    api.say(1127, f"chief-cleared at {OLD}")                      # a different head
    assert "ready-unmerged" not in kinds(api)
    api.say(1127, f"Ruling: chief-cleared at {H}")
    assert "chief-cleared" in kinds(api)["ready-unmerged"]["detail"]


def test_a_stranger_PASS_and_an_outside_author_do_not_count():
    api = Api()
    api.pr(1, labels=("qa-pass",))
    api.gate("pr-gates.yml", H, "success")
    api.say(1, f"QA: PASS — verified at `{H}`", login="someone", age=20)
    api.pr(2, head=OLD, labels=("qa-pass",), login="outsider")
    api.gate("pr-gates.yml", OLD, "success")
    api.say(2, f"QA: PASS — verified at `{OLD}`", login="shubhagya-publisher[bot]", age=20)
    assert "ready-unmerged" not in kinds(api)


# ---------------------------------------------------------- red-unhandled

def test_red_unhandled_fires_after_2h_and_clears_when_a_fix_is_queued():
    api = Api()
    api.pr(900, ref="feat/thing")
    api.gate("pr-gates.yml", H, "failure", age=3)
    f = kinds(api)["red-unhandled"]
    assert "PR #900 at `aaaaaaa`: PR gates red 3h ago; no fix dispatched" in f["detail"]
    api.entry("fix_pr", 900, on=900, head=H, age=0.2)
    assert "red-unhandled" not in kinds(api)


def test_red_under_2h_or_routed_to_a_session_is_not_raised():
    api = Api()
    api.pr(900, ref="feat/thing")
    api.gate("verify-build.yml", H, "failure", age=1)
    assert "red-unhandled" not in kinds(api)
    api = Api()
    api.pr(901, ref="feat/workflows")
    api.gate("pr-gates.yml", H, "failure", age=5)
    api.say(901, f"qa-on-green: red gates noted at {H}\n...", login=cq.WRITER)
    assert "red-unhandled" not in kinds(api), "red_gates.py routed this head to a session"


def test_a_fix_queued_for_an_OLD_head_does_not_cover_the_new_one():
    api = Api()
    api.pr(900, ref="feat/thing")
    api.gate("pr-gates.yml", H, "failure", age=3)
    api.entry("fix_pr", 900, on=900, head=OLD, age=0.5)
    assert "red-unhandled" in kinds(api)


def test_a_fix_run_that_finished_without_fixing_is_unhandled_again():
    api = Api()
    api.pr(900, ref="feat/thing")
    api.gate("pr-gates.yml", H, "failure", age=4)
    api.entry("fix_pr", 900, state="taken", on=900, head=H, age=3,
              note="\n\n**Taken:** agent-work run `55` started")
    api.runs["agent-work.yml"].append({"id": 55, "status": "completed"})
    assert "red-unhandled" in kinds(api)


def test_REPLAY_2026_11_17_pass_at_head_gates_red_fix_entry_dropped():
    """#1127's shape. Before #1185 the queue dropped the red-gates fix as
    'waiting to merge'; nothing raised anything and the PR sat ~24h."""
    api = Api()
    api.pr(1127, ref="issue/1120-ops-panel", labels=("qa-pass", "qa:in-cycle"))
    api.say(1127, f"QA: PASS — verified at `{H}`\nall green", login="shubhagya-publisher[bot]", age=26)
    api.gate("pr-gates.yml", H, "failure", age=22)
    api.say(1127, f"qa-on-green: fix dispatched at {H}\n...", login=cq.WRITER, age=22)
    api.entry("issue", 1120, state="dropped", on=1127, head=H, age=22,
              note="\n\n**Dropped:** issue #1120's PR #1127 carries `qa-pass` and is mergeable")
    found = kinds(api)
    assert "ready-unmerged" not in found, "gates are red on the head: not ready"
    f = found["red-unhandled"]
    assert "PR #1127" in f["detail"]
    assert "a fix was marked dispatched but no live queue entry carries it" in f["detail"]
    # ...and once the fix is queued again, it clears.
    api.entry("issue", 1120, on=1127, head=H, age=0.1)
    assert "red-unhandled" not in kinds(api)


def test_a_PR_whose_gates_ran_before_the_shared_page_is_still_seen():
    """Live on 2026-11-17 one page of PR-gates runs reached back ~16h. A ready
    PR stranded longer than that is the case this check exists for."""
    api = Api()
    api.pr(1136, labels=("qa-pass",))
    api.say(1136, f"QA: PASS — verified at `{H}`", login="shubhagya-publisher[bot]", age=30)
    api.old_runs.append({"id": 9, "head_sha": H, "status": "completed", "conclusion": "success",
                         "created_at": ago(31), "updated_at": ago(30), "name": "PR gates"})
    assert "PR #1136" in kinds(api)["ready-unmerged"]["detail"]


def test_measurement_PRs_are_never_findings():
    api = Api()
    api.pr(5, ref="measurements/123-1", login="shubhagya-publisher[bot]")
    api.gate("pr-gates.yml", H, "failure", age=10)
    assert kinds(api) == {}


# ----------------------------------------------------- filing and the CLI

def test_the_filer_owns_exactly_the_liveness_kinds():
    assert tuple(fof.LIVENESS_KINDS) == lv.KINDS


class Issues:
    """Enough of the issues API for file_ops_findings.carry."""

    def __init__(self, open_kinds):
        self.open = {k: 100 + i for i, k in enumerate(open_kinds)}
        self.posts: list[str] = []

    def __call__(self, args):
        if args[:2] == ["api", "--paginate"] and "/issues?state=open" in args[2]:
            return "\n".join(json.dumps({"number": n, "body": f"<!-- ops-finding: {k} -->\n<!-- ops-state: red|x -->"})
                             for k, n in self.open.items())
        if args[:2] == ["api", "--paginate"]:
            return ""
        if args[:3] == ["api", "-X", "POST"]:
            self.posts.append(args[3])
            return "{}"
        return "{}"


def test_a_liveness_run_never_clears_the_stewards_kinds_and_vice_versa():
    gh = Issues(["cache-low", "ready-unmerged"])
    fof.carry(gh, REPO, [], "now", scope="liveness")
    assert gh.posts == [f"repos/{REPO}/issues/101/comments"], "only ready-unmerged is cleared"
    gh = Issues(["cache-low", "ready-unmerged"])
    fof.carry(gh, REPO, [], "now", scope="ops")
    assert gh.posts == [f"repos/{REPO}/issues/100/comments"], "only cache-low is cleared"


def test_a_liveness_finding_is_filed_once_with_its_own_repro():
    gh = Issues([])
    f = {"kind": "red-unhandled", "level": "amber", "title": "1 red PR(s)", "detail": "d"}
    fof.carry(gh, REPO, [f, {"kind": "cache-low", "level": "red", "title": "t", "detail": "d"}],
              "now", scope="liveness")
    assert gh.posts == [f"repos/{REPO}/issues"], "the ops kind is not this run's to file"
    assert "python3 scripts/liveness.py" in fof.body_for(f, "now", "liveness")


def test_main_exit_codes(monkeypatch, tmp_path):
    monkeypatch.setenv("GH_REPO", REPO)
    out = tmp_path / "l.json"
    assert lv.main(["liveness.py", "--out", str(out)], gh=Api(), now=NOW) == 0
    assert json.loads(out.read_text())["findings"] == []
    api = Api()
    api.entry("pr", 1, on=1, age=9)
    assert lv.main(["liveness.py", "--out", str(out)], gh=api, now=NOW) == 1

    def down(args):
        raise RuntimeError("api down")
    assert lv.main(["liveness.py", "--out", str(out)], gh=down, now=NOW) == 2


# ------------------------------------------- the hourly run dispatches a sweep (#1759)
#
# agent-merge's scheduled runs came 6-11h apart and its `labeled` leg is a
# startup_failure (#1687), so a PR with a PASS on its head sat open while this
# check named it. The sweep re-reads every merge condition, so dispatching it
# cannot merge anything the cron would have refused.
#
# #1828: the dispatch no longer waits for the 6h finding. It goes out SWEEP_AFTER (1h)
# after the PASS, on the same readiness conditions, with or without a finding.

def _run(api, tmp_path, monkeypatch, **kw):
    monkeypatch.setenv("GH_REPO", REPO)
    out = tmp_path / "l.json"
    code = lv.main(["liveness.py", "--out", str(out)], gh=api, now=NOW, **kw)
    return code, out


def _sweep(api):
    return [d for d in api.dispatches if d[:3] == ["workflow", "run", "agent-merge.yml"]]


def test_one_sweep_is_dispatched_however_many_PRs_are_ready(monkeypatch, tmp_path):
    api = Api()
    _ready(api, 1)
    api.pr(2, head=OLD, labels=("qa-pass",))
    api.gate("pr-gates.yml", OLD, "success", age=9)
    api.say(2, f"QA: PASS — verified at `{OLD}`", login="shubhagya-publisher[bot]", age=8)
    assert len(kinds(api)["ready-unmerged"]["targets"]) == 2
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 1
    assert api.dispatches == [["workflow", "run", "agent-merge.yml", "--repo", REPO, "--ref", "main"]]


def test_no_sweep_without_a_ready_unmerged_finding(monkeypatch, tmp_path):
    api = Api()
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 0
    api.entry("pr", 649, on=649, age=7)                         # inbox-stale
    api.pr(900, ref="feat/thing")
    api.gate("pr-gates.yml", H, "failure", age=3)               # red-unhandled
    assert set(kinds(api)) == {"inbox-stale", "red-unhandled"}
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 1
    assert api.dispatches == []


def test_no_sweep_unless_dispatch_merge_is_passed(monkeypatch, tmp_path):
    """Off by default, so a test or a local run never starts a workflow."""
    api = Api()
    _ready(api)
    assert _run(api, tmp_path, monkeypatch)[0] == 1
    assert api.dispatches == []


def test_a_waiting_sweep_is_not_cancelled_but_a_running_one_is_queued_behind(monkeypatch, tmp_path):
    """agent-merge keeps ONE pending run per concurrency group and does not
    cancel in-progress ones: a dispatch over a waiting run would cancel it."""
    for status in ("queued", "pending", "waiting", "requested"):
        api = Api()
        _ready(api)
        api.runs["agent-merge.yml"] = [{"id": 5, "status": "completed"}, {"id": 6, "status": status}]
        assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 1
        assert api.dispatches == [], status
    api = Api()
    _ready(api)
    api.runs["agent-merge.yml"] = [{"id": 6, "status": "in_progress"}, {"id": 5, "status": "completed"}]
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert len(_sweep(api)) == 1, "a running sweep may predate the PASS; queue behind it"


def test_a_failed_dispatch_warns_and_still_reports_the_finding(monkeypatch, tmp_path, capsys):
    api = Api()
    _ready(api)
    api.dispatch_error = "HTTP 403"
    code, out = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 1, "the finding still fails the run, which is what files the issue"
    assert [f["kind"] for f in json.loads(out.read_text())["findings"]] == ["ready-unmerged"]
    assert "::warning::" in capsys.readouterr().out


def test_nothing_is_dispatched_when_the_API_could_not_be_read(monkeypatch, tmp_path):
    api = Api()
    _ready(api)

    def down(args):
        if args[:2] == ["workflow", "run"]:
            api.dispatches.append(args)
        raise RuntimeError("api down")
    assert _run(down, tmp_path, monkeypatch, dispatch_merge=True)[0] == 2
    assert api.dispatches == []


def test_an_unreadable_runs_list_still_dispatches(monkeypatch, tmp_path, capsys):
    api = Api()
    _ready(api)
    api.merge_runs_error = "HTTP 502"
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 1
    assert len(_sweep(api)) == 1
    assert "::warning::" in capsys.readouterr().out


def test_a_timed_out_dispatch_warns_and_still_reports_the_finding(monkeypatch, tmp_path, capsys):
    api = Api()
    _ready(api)
    api.dispatch_error = subprocess.TimeoutExpired(["gh"], 120)
    code, out = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 1, "the finding still fails the run, which is what files the issue"
    assert [f["kind"] for f in json.loads(out.read_text())["findings"]] == ["ready-unmerged"]
    assert "::warning::" in capsys.readouterr().out


def test_a_timed_out_runs_read_still_dispatches(monkeypatch, tmp_path, capsys):
    api = Api()
    _ready(api)
    api.merge_runs_error = subprocess.TimeoutExpired(["gh"], 120)
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 1
    assert len(_sweep(api)) == 1
    assert "::warning::" in capsys.readouterr().out

# ------------------------------------- the sweep follows the PASS by 1h, not 6h (#1828)

def _due(api, now=NOW):
    due: list[int] = []
    lv.find(api, REPO, now, AUTHORS, due)
    return due


def test_sweep_is_dispatched_at_2h_with_no_finding(monkeypatch, tmp_path):
    api = Api()
    _ready(api, pass_age=2)
    assert "ready-unmerged" not in kinds(api)
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 0, "a dispatch without a finding is a clean run"
    assert len(_sweep(api)) == 1 and len(api.dispatches) == 1


def test_find_fills_due_only_past_SWEEP_AFTER():
    for age, expect in ((0.5, []), (1.0, []), (1.5, [1127])):
        api = Api()
        _ready(api, pass_age=age)
        assert _due(api) == expect, age


def test_no_sweep_under_an_hour(monkeypatch, tmp_path):
    api = Api()
    _ready(api, pass_age=0.5)
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 0
    assert api.dispatches == []


def test_a_held_PR_is_not_swept_until_chief_cleared_its_head(monkeypatch, tmp_path):
    api = Api()
    _ready(api, pass_age=2, labels=("qa-pass", "needs-human-review"))
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.dispatches == [], "a hold is chief's, not a stall"
    api.prs[0]["labels"].append({"name": "chief-cleared"})
    api.say(1127, f"chief-cleared at {OLD}")                      # a different head
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.dispatches == []
    api.say(1127, f"Ruling: chief-cleared at {H}")
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert len(_sweep(api)) == 1


def test_nothing_not_ready_is_swept_at_2h(monkeypatch, tmp_path):
    def fresh():
        api = Api()
        _ready(api, pass_age=2)
        return api

    cases = {}
    api = fresh(); api.prs[0]["labels"].append({"name": "qa-fail"}); cases["qa-fail"] = api
    api = fresh(); api.runs["pr-gates.yml"].clear(); api.gate("pr-gates.yml", H, "failure", age=3)
    cases["red gates"] = api
    api = Api(); api.pr(1, labels=("qa-pass",)); api.gate("pr-gates.yml", H, "success")
    api.say(1, f"QA: PASS — verified at `{OLD}`", login="shubhagya-publisher[bot]", age=2); cases["PASS names an old head"] = api
    api = Api(); api.pr(1, labels=("qa-pass",)); api.gate("pr-gates.yml", H, "success")
    api.say(1, f"QA: PASS — verified at `{H}`", login="someone", age=2); cases["a stranger's PASS"] = api
    api = Api(); api.pr(2, labels=("qa-pass",), login="outsider"); api.gate("pr-gates.yml", H, "success")
    api.say(2, f"QA: PASS — verified at `{H}`", login="shubhagya-publisher[bot]", age=2); cases["outside author"] = api
    api = Api(); api.pr(3, ref="measurements/1-1", labels=("qa-pass",), login="shubhagya-publisher[bot]")
    api.gate("pr-gates.yml", H, "success"); api.say(3, f"QA: PASS — verified at `{H}`", login="shubhagya-publisher[bot]", age=2)
    cases["measurements PR"] = api
    for name, api in cases.items():
        _run(api, tmp_path, monkeypatch, dispatch_merge=True)
        assert api.dispatches == [], name


def test_a_waiting_sweep_is_not_cancelled_at_2h(monkeypatch, tmp_path):
    for status in ("queued", "pending", "waiting", "requested"):
        api = Api()
        _ready(api, pass_age=2)
        api.runs["agent-merge.yml"] = [{"id": 5, "status": "completed"}, {"id": 6, "status": status}]
        assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 0
        assert api.dispatches == [], status
    api = Api()
    _ready(api, pass_age=2)
    api.runs["agent-merge.yml"] = [{"id": 6, "status": "in_progress"}]
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert len(_sweep(api)) == 1


def test_a_failed_dispatch_at_2h_warns_and_exits_0(monkeypatch, tmp_path, capsys):
    api = Api()
    _ready(api, pass_age=2)
    api.dispatch_error = "HTTP 403"
    assert _run(api, tmp_path, monkeypatch, dispatch_merge=True)[0] == 0
    assert "::warning::" in capsys.readouterr().out


def test_ready_finding_is_silent_between_1h_and_6h_and_fires_after():
    for age in (2, 5.9):
        api = Api()
        _ready(api, pass_age=age)
        assert "ready-unmerged" not in kinds(api), age
        assert _due(api) == [1127], age
    api = Api()
    _ready(api, pass_age=6.1)
    assert "ready-unmerged" in kinds(api)
    assert _due(api) == [1127]


def test_no_sweep_at_2h_unless_dispatch_merge_is_passed(monkeypatch, tmp_path):
    api = Api()
    _ready(api, pass_age=2)
    assert _run(api, tmp_path, monkeypatch)[0] == 0
    assert api.dispatches == []


def test_a_claude_bot_PASS_alone_is_not_merge_ready():
    """2026-12-23: agent-merge takes a PASS only from the publisher App (the
    relayed independent round) or the owner, so liveness must agree."""
    api = Api()
    api.pr(1, labels=("qa-pass",))
    api.gate("pr-gates.yml", H, "success")
    api.say(1, f"QA: PASS — verified at `{H}`", login="claude[bot]", age=20)
    assert "ready-unmerged" not in kinds(api)


# ------------------------------- the independent round nobody else will queue (#2127)

ROUND = f"qa-on-green: independent round at {H}"


def _unjudged(num=2113, *, green_age=3.0, labels=("qa-pass",), writer_pass=True):
    api = Api()
    api.pr(num, labels=labels)
    api.gate("pr-gates.yml", H, "success", age=green_age)
    if writer_pass:
        api.say(num, f"QA: PASS — verified at `{H}`", login="claude[bot]", age=4)
    return api


def _rounds(api):
    return [n for n, body in api.posts if f"kind=pr target={n} by=liveness head={H}" in body]


def test_a_green_qa_pass_PR_with_only_the_writers_PASS_gets_one_independent_round(monkeypatch, tmp_path):
    """The writer cycle's own PASS is `claude[bot]`'s and agent-merge refuses it; with no
    push, no gates run follows and qa-on-green never fires again."""
    api = _unjudged()
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 0 and _rounds(api) == [2113]
    assert [b.split("\n")[0] for n, b in api.posts][1:] == [ROUND]


def test_the_independent_round_is_queued_once_per_head(monkeypatch, tmp_path):
    api = _unjudged()
    for _ in range(3):
        _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113] and len(api.posts) == 2


@pytest.mark.parametrize("why,build", [
    ("qa-on-green already queued it", lambda a: a.say(2113, ROUND, login="github-actions[bot]", age=2)),
    ("the publisher's PASS names the head",
     lambda a: a.say(2113, f"QA: PASS — verified at `{H}`", login="shubhagya-publisher[bot]", age=2)),
])
def test_no_round_when_one_was_queued_or_an_accepted_PASS_exists(monkeypatch, tmp_path, why, build):
    api = _unjudged()
    build(api)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.posts == [], why


def test_an_outsider_cannot_block_the_round_with_the_marker(monkeypatch, tmp_path):
    api = _unjudged()
    api.say(2113, ROUND, login="stranger", age=2)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113]


@pytest.mark.parametrize("kw", [
    dict(green_age=0.5),                                   # qa-on-green's hour is not up
    dict(labels=("qa-pass", "needs-human-review")),        # held: chief's to judge
    dict(labels=("qa-pass", "qa-fail")),
    dict(labels=()),
])
def test_no_round_for_a_fresh_held_failed_or_unlabelled_PR(monkeypatch, tmp_path, kw):
    api = _unjudged(**kw)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.posts == []


def test_a_round_that_could_not_be_queued_leaves_no_marker(monkeypatch, tmp_path, capsys):
    """The marker alone would read as "already had its round" for good."""
    api = _unjudged()
    api.post_error = cq.MARK
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 0 and api.posts == []
    assert "could not queue the independent round for PR #2113" in capsys.readouterr().out


def _round_entries(api):
    return [c for c in api.queue if "kind=pr target=2113" in c["body"]]


@pytest.mark.parametrize("state", ["", "claimed", "taken", "folded"], ids=["pending", "claimed", "taken", "folded"])
def test_a_drained_round_with_no_marker_gets_only_its_marker(monkeypatch, tmp_path, state):
    """#2153: the marker POST failed, the entry was drained, and the queue's duplicate check
    sees only pending entries, so a second round used to be queued for the same head."""
    api = _unjudged()
    api.entry("pr", 2113, state=state, on=2113, head=H, age=2)
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 0 and _rounds(api) == []
    assert [b.split("\n")[0] for n, b in api.posts] == [ROUND]


def test_a_dropped_round_is_queued_again_for_the_same_head(monkeypatch, tmp_path):
    api = _unjudged()
    api.entry("pr", 2113, state="dropped", on=2113, head=H, age=2)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113]
    assert [b.split("\n")[0] for n, b in api.posts][1:] == [ROUND]


def test_a_round_for_an_older_head_does_not_stand_in_for_this_one(monkeypatch, tmp_path):
    api = _unjudged()
    api.entry("pr", 2113, state="taken", on=2113, head=OLD, age=2)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113]


@pytest.mark.parametrize("kind,target", [("fix_pr", 2113), ("issue", 2113), ("pr", 2114)])
def test_only_a_pr_round_for_this_pr_stands_in_for_its_round(monkeypatch, tmp_path, kind, target):
    """Same head, but another kind of entry or another PR: this PR's round has not been queued."""
    api = _unjudged()
    api.entry(kind, target, state="taken", on=2113, head=H, age=2)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113]


def test_nothing_unjudged_reads_no_queue(capsys):
    api = _unjudged()
    reads = []
    real = cq.entries
    cq.entries = lambda *a, **k: reads.append(1) or real(*a, **k)
    try:
        lv.queue_independent_rounds(api, REPO, [])
    finally:
        cq.entries = real
    assert reads == [] and api.posts == []


def test_an_unreadable_queue_falls_through_to_the_enqueue(monkeypatch, capsys):
    api = _unjudged()
    real, calls = cq.entries, []

    def flaky(*a, **k):
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("comments feed down")
        return real(*a, **k)

    monkeypatch.setattr(cq, "entries", flaky)
    lv.queue_independent_rounds(api, REPO, [(2113, H)])
    assert "could not read the queue" in capsys.readouterr().out
    assert _rounds(api) == [2113]
    assert [b.split("\n")[0] for n, b in api.posts][1:] == [ROUND]


def test_a_failed_marker_then_a_drained_entry_still_makes_one_round(monkeypatch, tmp_path):
    api = _unjudged()
    api.post_error = "qa-on-green: independent round"
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert _rounds(api) == [2113] and [c for c in api.queue if ROUND in c["body"]] == []
    entry = _round_entries(api)[-1]
    entry["body"] = entry["body"].replace(f"{cq.MARK}: ", f"{cq.MARK}-taken: ")
    api.post_error = ""
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert len(_round_entries(api)) == 1
    assert [c for c in api.queue if c["body"].startswith(ROUND)]


# ------------------------------------- a ruled test-count drop re-runs the gate (#770)

def _ruled(*, ruling_age=1.0, red_age=5.0, login="claude[bot]", body=f"test-count-drop-ruled at {H}"):
    api = Api()
    api.pr(747)
    api.gate("pr-gates.yml", H, "failure", age=red_age)
    api.say(747, body, login=login, age=ruling_age)
    return api


def test_a_ruling_after_the_red_gates_reruns_them_once(monkeypatch, tmp_path):
    """PR #747: ruled 10:05Z, still red at 14:00Z, because a comment starts no run."""
    api = _ruled()
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.reruns == [["run", "rerun", "1", "--repo", REPO, "--failed"]]
    assert code == 0, "a PR just re-run is not also reported as red with no fix"
    # The re-run failed for another reason: its attempt began after the ruling.
    api.runs["pr-gates.yml"][0]["run_started_at"] = ago(0.5)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert len(api.reruns) == 1


@pytest.mark.parametrize("kw", [
    dict(ruling_age=7.0),                                       # the gate already read it
    dict(login="stranger"),
    dict(body=f"test-count-drop-ruled at {OLD}"),               # another head
    dict(body=f"> test-count-drop-ruled at {H}"),               # a quotation
])
def test_an_old_foreign_or_quoted_ruling_reruns_nothing(monkeypatch, tmp_path, kw):
    api = _ruled(**kw)
    _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert api.reruns == []


def test_a_failed_rerun_warns_and_does_not_fail_the_check(monkeypatch, tmp_path, capsys):
    api = _ruled()
    api.rerun_error = "HTTP 403"
    code, _ = _run(api, tmp_path, monkeypatch, dispatch_merge=True)
    assert code == 0 and "could not re-run PR gates 1 for PR #747" in capsys.readouterr().out


def test_neither_new_write_happens_outside_the_hourly_run(monkeypatch, tmp_path):
    for api in (_unjudged(), _ruled()):
        _run(api, tmp_path, monkeypatch)
        assert api.posts == [] and api.reruns == []
