"""A `needs-human-review` hold the loop applied with no comment saying why is a stall.

WHY THIS IS A TEST, given the charter in conftest.py. #456: a hold with no stated
reason cannot be ruled on -- chief and the owner see a label and no cause.
`agent-merge` writes its reason ("Gates are green and QA passed, but this PR changes
the trust boundary...", agent-merge.yml) BEFORE it labels, so a hold without one
came from some other path.

These tests drive the REAL `unexplained_hold` and `find_stalls` with a stubbed `gh`
and no network. The timeline and comments endpoints are answered by running the real
`jq` filter the production call passes over a REST-shaped payload, so the filter is
under test as well as the Python after it. A test that monkeypatched
`_label_application` or `_hold_reason_exists` would test nothing here.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

SPEC = importlib.util.spec_from_file_location(
    "detect_stalls",
    pathlib.Path(__file__).resolve().parents[1] / "scripts" / "detect_stalls.py")
detect_stalls = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(detect_stalls)

HEAD_SHA = "33036d45115bac53b50d95d83669061d2ab911a7"
N = 700

# The opening line and the closing paragraph of agent-merge.yml's real hold comment.
REAL_HOLD_COMMENT = (
    "Gates are green and QA passed, but this PR changes the trust boundary, so "
    "`agent-merge` will not merge it unattended. It stays open for `chief` to rule on.\n\n"
    "Removing `needs-human-review` on its own does not release anything; the next run "
    "puts it back. The label is a record, not the lock — the lock is this path check.")


def _dt(hours_ago: float) -> datetime:
    return datetime.now(timezone.utc) - timedelta(hours=hours_ago)


def _iso(hours_ago: float) -> str:
    return _dt(hours_ago).strftime("%Y-%m-%dT%H:%M:%SZ")


def _label_event(hours_ago: float, actor: str = "github-actions[bot]",
                 label: str = "needs-human-review") -> dict:
    """A timeline event in the REST shape."""
    return {"event": "labeled", "label": {"name": label}, "actor": {"login": actor},
            "created_at": _iso(hours_ago)}


def _comment(hours_ago: float, user: str = "github-actions[bot]",
             body: str = REAL_HOLD_COMMENT, seconds_before: float = 0) -> dict:
    t = _dt(hours_ago) - timedelta(seconds=seconds_before)
    return {"user": {"login": user}, "created_at": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "body": body}


class World:
    def __init__(self, *, events=None, comments=None, timeline_error=False,
                 comments_error=False, files=("src/astro_ai/storage.py",)):
        self.events = events or []
        self.comments = comments or []
        self.timeline_error = timeline_error
        self.comments_error = comments_error
        self.files = files
        self.calls: list[tuple[str, ...]] = []

    def _jq(self, args, payload):
        jq = args[args.index("--jq") + 1]
        res = subprocess.run(["jq", "-c", jq], input=json.dumps(payload),
                             capture_output=True, text=True, check=True)
        return res.stdout

    def gh(self, *args):
        self.calls.append(args)
        if args[:2] == ("pr", "list"):
            return json.dumps([self.pr_obj])
        if args[:2] == ("pr", "view") and "files" in args:
            return json.dumps({"files": [{"path": p} for p in self.files]})
        if args[0] == "api" and args[1].endswith("/timeline"):
            if self.timeline_error:
                raise RuntimeError("gh api timeline -> 1: boom")
            return self._jq(args, self.events)
        if args[0] == "api" and args[1].endswith("/comments"):
            if self.comments_error:
                raise RuntimeError("gh api comments -> 1: boom")
            return self._jq(args, self.comments)
        return "[]"

    def install(self, monkeypatch, *, labels=("needs-human-review",), hours: float = 30):
        self.pr_obj = {
            "number": N, "title": "t", "isDraft": False,
            "labels": [{"name": n} for n in labels],
            "headRefName": f"issue/{N - 10}-x", "headRefOid": HEAD_SHA,
            "createdAt": _iso(hours), "updatedAt": _iso(hours), "mergeable": "MERGEABLE"}
        monkeypatch.setattr(detect_stalls, "gh", self.gh)
        monkeypatch.setattr(detect_stalls, "latest_checks", lambda sha: {"gates": "success"})
        monkeypatch.setattr(detect_stalls, "agent_pushable", lambda n: True)
        return self

    def api_calls(self, suffix):
        return [c for c in self.calls if c[0] == "api" and c[1].endswith(suffix)]


def _hold(world, monkeypatch, hours: float = 4):
    world.install(monkeypatch)
    return detect_stalls.unexplained_hold(N, hours)


def _kinds(stalls) -> set[str]:
    return {s["kind"] for s in stalls}


# --- (a) the finding, and its absence ------------------------------------------

def test_a_loop_applied_hold_with_no_comment_is_a_finding(monkeypatch):
    st = _hold(World(events=[_label_event(30)]), monkeypatch)
    assert st and st["kind"] == "hold-without-reason", st
    assert st["pr"] == N and round(st["age_h"]) == 30, st


def test_agent_merges_real_hold_comment_two_seconds_before_the_label_is_a_reason(monkeypatch):
    """agent-merge comments, THEN labels, so the reason precedes the event."""
    w = World(events=[_label_event(30)], comments=[_comment(30, seconds_before=2)])
    assert _hold(w, monkeypatch) is None


def test_an_outsider_comment_naming_the_label_is_not_a_reason(monkeypatch):
    """Anyone can type the label's name; only the loop's identities and the owner count."""
    w = World(events=[_label_event(30)],
              comments=[_comment(30, user="mallory", seconds_before=2)])
    assert _hold(w, monkeypatch)["kind"] == "hold-without-reason"


def test_the_repo_owner_explaining_the_hold_is_a_reason(monkeypatch):
    w = World(events=[_label_event(30)],
              comments=[_comment(29, user=detect_stalls.REPO.split("/")[0],
                                 body="holding for needs-human-review: touches storage")])
    assert _hold(w, monkeypatch) is None


def test_a_comment_that_does_not_name_the_label_is_not_a_reason(monkeypatch):
    w = World(events=[_label_event(30)],
              comments=[_comment(30, body="QA: PASS — verified at `abc1234`")])
    assert _hold(w, monkeypatch)["kind"] == "hold-without-reason"


def test_a_comment_two_days_older_than_the_label_is_not_its_reason(monkeypatch):
    w = World(events=[_label_event(30)], comments=[_comment(30 + 48)])
    assert _hold(w, monkeypatch)["kind"] == "hold-without-reason"


def test_a_reapplied_label_with_only_the_old_comment_is_a_finding(monkeypatch):
    """The hold was released and put back; the first application's comment does
    not explain the second. The NEWEST event is the one judged."""
    w = World(events=[_label_event(60), _label_event(30)], comments=[_comment(60)])
    st = _hold(w, monkeypatch)
    assert st and round(st["age_h"]) == 30, st


def test_the_newest_event_is_by_time_not_by_position(monkeypatch):
    w = World(events=[_label_event(30), _label_event(60)], comments=[_comment(30)])
    assert _hold(w, monkeypatch) is None


def test_a_label_applied_by_a_person_is_theirs_to_explain(monkeypatch):
    owner = detect_stalls.REPO.split("/")[0]
    assert _hold(World(events=[_label_event(30, actor=owner)]), monkeypatch) is None


def test_another_label_on_the_timeline_is_not_the_hold(monkeypatch):
    assert _hold(World(events=[_label_event(30, label="qa-pass")]), monkeypatch) is None


def test_a_hold_younger_than_the_threshold_is_not_yet_a_finding(monkeypatch):
    assert _hold(World(events=[_label_event(1)]), monkeypatch, hours=4) is None


def test_the_finding_lists_the_boundary_paths(monkeypatch):
    w = World(events=[_label_event(30)],
              files=("src/astro_ai/storage.py", "src/astro_ai/main.py"))
    st = _hold(w, monkeypatch)
    assert st["boundary_paths"] == ["src/astro_ai/storage.py"], st
    assert "src/astro_ai/storage.py" in st["detail"], st["detail"]


# --- (b) could-not-ask is never no-reason ---------------------------------------

def test_a_comments_read_error_asserts_nothing(monkeypatch, capsys):
    w = World(events=[_label_event(30)], comments_error=True).install(monkeypatch)
    stalls = detect_stalls.find_stalls(4)
    assert "hold-without-reason" not in _kinds(stalls), stalls
    assert "not asserting a missing reason" in capsys.readouterr().out


def test_a_timeline_read_error_asserts_nothing(monkeypatch, capsys):
    w = World(timeline_error=True).install(monkeypatch)
    stalls = detect_stalls.find_stalls(4)
    assert "hold-without-reason" not in _kinds(stalls), stalls
    assert "not asserting a missing reason" in capsys.readouterr().out


def test_the_helpers_raise_rather_than_return_none_on_a_failed_read(monkeypatch):
    World(timeline_error=True).install(monkeypatch)
    with pytest.raises(RuntimeError):
        detect_stalls._label_application(N)
    World(comments_error=True).install(monkeypatch)
    with pytest.raises(RuntimeError):
        detect_stalls._hold_reason_exists(N, _iso(30))


# --- (c) wiring ------------------------------------------------------------------

def test_find_stalls_reports_the_finding_with_the_fields_main_prints(monkeypatch):
    w = World(events=[_label_event(30)]).install(monkeypatch)
    hit = [s for s in detect_stalls.find_stalls(4) if s["kind"] == "hold-without-reason"]
    assert hit, "no hold-without-reason"
    st = hit[0]
    assert st["issue"] == N - 10 and "needs-human-review" in st["labels"], st
    assert st["checks"] == {}, st


def test_a_pr_without_the_label_makes_no_timeline_or_comments_call(monkeypatch):
    w = World(events=[_label_event(30)]).install(monkeypatch, labels=("qa-pass",))
    detect_stalls.find_stalls(4)
    assert not w.api_calls("/timeline") and not w.api_calls("/comments"), w.calls


def test_the_kind_is_not_obliged(monkeypatch):
    """It must not wake chief: the hold has no cause to rule on yet. The steward
    routes it instead."""
    assert "hold-without-reason" not in detect_stalls.OBLIGED_PUSH_KINDS
    assert "hold-without-reason" not in detect_stalls.OBLIGED_RULING_KINDS
    st = {"kind": "hold-without-reason", "pr": N}
    assert detect_stalls.obliged_actions([st]) == []


def test_both_reads_are_paginated(monkeypatch):
    w = World(events=[_label_event(30)], comments=[_comment(30)]).install(monkeypatch)
    detect_stalls.unexplained_hold(N, 4)
    assert all("--paginate" in c for c in w.api_calls("/timeline") + w.api_calls("/comments")), w.calls
    assert w.api_calls("/timeline") and w.api_calls("/comments")
