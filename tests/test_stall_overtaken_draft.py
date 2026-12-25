"""A draft whose owning issue is already CLOSED is overtaken, not stalled (#1594).

WHY THIS TEST EXISTS
--------------------
`draft-never-readied` fired for any aged draft and never asked whether the issue named
by the branch was still open. Measured 2026-11-29: PR #1568 (`issue/1562-...`) was a
draft, 30h+ old, and issue #1562 had been CLOSED COMPLETED the day before by PR #1567.
The steward correctly declined ("overtaken, not stalled"), so `steward-ineffective`
fired at 18h and woke chief, who ruled "proceed".

The arm now prints a one-line note and reports NO stall when the owning issue is
exactly `CLOSED`. It is a note and not a new kind because `main()` exits 1 on any
stall, and exit 1 is what runs the steward step. Every other answer (open, merged,
unreadable) keeps reporting, because a wrong "closed" hides a real stall while a wrong
"open" only costs a ruling.

The fake `gh` dispatches on `args` (as tests/test_stall_conflicting_order.py does), so
the closed-issue tests go red on the unfixed script by behaviour, not by a missing name.

#2102 / #2110 widen it to a NON-draft PR. Measured 2026-12-20..23: PR #2032 was CONFLICTING and
green, its issue #2030 CLOSED by merged #2033, and it re-fired `no-qa-verdict` and
`steward-ineffective` every run. Same note, same reasoning (exit 1 runs the steward), scoped to
the three arms that name unlabelled work: `pr-conflicting`, `no-checks-ever`, `no-qa-verdict`.
A `qa-pass` / `qa-fail` PR keeps its arm, and the issue lookup is made only for a PR that would
otherwise report one of those three.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import pathlib
from datetime import datetime, timedelta, timezone

import pytest

SPEC = importlib.util.spec_from_file_location(
    "detect_stalls", pathlib.Path(__file__).resolve().parents[1] / "scripts" / "detect_stalls.py")
det = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(det)


def _pr(number=1568, *, branch="issue/1562-overview-issue-cap", draft=True, hours=30.0, labels=(),
        mergeable="MERGEABLE"):
    created = datetime.now(timezone.utc) - timedelta(hours=hours)
    return {
        "number": number, "title": f"PR {number}", "isDraft": draft,
        "labels": [{"name": n} for n in labels],
        "headRefName": branch, "headRefOid": f"sha{number}",
        "createdAt": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updatedAt": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mergeable": mergeable,
    }


GREEN = {"gates": "success", "suite": "success"}


def _install(monkeypatch, prs, *, issue_answer=None, calls=None, checks=None):
    """Stand in for the network. `issue_answer` is what `gh issue view` returns, or an
    exception instance to raise. `calls` collects every `issue ...` invocation. `checks` is
    what the head SHA's latest check runs read (default none, as before)."""
    monkeypatch.setattr(det, "latest_checks", lambda sha: dict(checks or {}))
    monkeypatch.setattr(det, "conflict_age", lambda n, age, sha: age)
    monkeypatch.setattr(det, "agent_pushable", lambda n: True)
    monkeypatch.setattr(det, "boundary_paths", lambda n: set())

    def gh(*args):
        if args[:2] == ("pr", "list"):
            return json.dumps(prs)
        if args[0] == "issue":
            if calls is not None:
                calls.append(args)
            if isinstance(issue_answer, Exception):
                raise issue_answer
            return issue_answer if issue_answer is not None else "[]"
        return "[]"

    monkeypatch.setattr(det, "gh", gh)


def _state(s: str) -> str:
    return json.dumps({"state": s})


def _kinds(stalls, number=1568):
    return {s["kind"] for s in stalls if s.get("pr") == number}


def _main_out() -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = det.main(["detect_stalls.py", "--hours", "4"])
    return rc, buf.getvalue()


def test_closed_owner_draft_is_not_a_stall(monkeypatch, capsys):
    _install(monkeypatch, [_pr()], issue_answer=_state("CLOSED"))
    stalls = det.find_stalls(4)
    assert _kinds(stalls) == set(), "an overtaken draft was reported as a stall (#1594)"
    assert "steward-ineffective" not in {s["kind"] for s in stalls}
    assert det.obliged_actions(stalls) == []
    note = capsys.readouterr().out
    assert "1568" in note and "1562" in note and "CLOSED" in note, "the suppression must stay visible"
    assert "PR #1568" not in note, "the note must not read as a STALL line for the PR"


def test_closed_owner_only_drafts_exit_zero_and_oblige_nothing(monkeypatch):
    """Exit 0 is what keeps `agent-steward.yml` from running the steward step."""
    _install(monkeypatch, [_pr()], issue_answer=_state("CLOSED"))
    rc, out = _main_out()
    assert rc == 0
    assert "OBLIGED_ACTIONS=0" in out
    assert "STALL" not in out


def test_open_owner_draft_still_reports_and_escalates(monkeypatch):
    _install(monkeypatch, [_pr()], issue_answer=_state("OPEN"))
    assert _kinds(det.find_stalls(4)) == {"draft-never-readied", "steward-ineffective"}


UNREADABLE = [
    RuntimeError("gh: HTTP 504"),
    "not json {",
    "[]",
    json.dumps({"message": "nope"}),
]


@pytest.mark.parametrize("answer", UNREADABLE, ids=["raises", "bad-json", "list", "no-state"])
def test_unreadable_state_keeps_the_stall(monkeypatch, answer):
    """Fails toward noise: an unreadable state must never suppress a stall."""
    _install(monkeypatch, [_pr()], issue_answer=answer)
    assert "draft-never-readied" in _kinds(det.find_stalls(4))
    assert det.issue_is_closed(1562) is False


def test_merged_or_other_state_is_not_closed(monkeypatch):
    _install(monkeypatch, [_pr()], issue_answer=_state("MERGED"))
    assert "draft-never-readied" in _kinds(det.find_stalls(4))
    for s in ("MERGED", "OPEN", "closed", "", "CLOSED "):
        monkeypatch.setattr(det, "gh", lambda *a, s=s: _state(s))
        assert det.issue_is_closed(1562) is False, repr(s)
    monkeypatch.setattr(det, "gh", lambda *a: _state("CLOSED"))
    assert det.issue_is_closed(1562) is True


def test_no_branch_issue_makes_no_lookup(monkeypatch):
    calls: list = []
    _install(monkeypatch, [_pr(branch="claude/x")], issue_answer=_state("CLOSED"), calls=calls)
    assert "draft-never-readied" in _kinds(det.find_stalls(4))
    assert calls == [], "a branch with no issue number must not trigger an issue lookup"


def test_one_lookup_per_draft(monkeypatch):
    calls: list = []
    _install(monkeypatch, [_pr()], issue_answer=_state("OPEN"), calls=calls)
    det.find_stalls(4)
    assert len(calls) == 1
    assert calls[0][:3] == ("issue", "view", "1562")


def test_scope_keeps_a_draft_held_by_qa_fail(monkeypatch):
    """A draft carrying `qa-fail` is the gate, whatever state its issue is in (#425)."""
    _install(monkeypatch, [_pr(labels=("qa-fail",))], issue_answer=_state("CLOSED"))
    assert "draft-held-by-qa-fail" in _kinds(det.find_stalls(4))


# ---- #2102 / #2110: the same exemption for a NON-draft PR ---------------------------------

# (mergeable, checks, the arm the PR would report if its issue were open)
NONDRAFT_ARMS = [
    pytest.param("CONFLICTING", GREEN, "pr-conflicting", id="conflicting-green"),
    pytest.param("MERGEABLE", GREEN, "no-qa-verdict", id="mergeable-green"),
    pytest.param("MERGEABLE", {}, "no-checks-ever", id="mergeable-no-checks"),
]


@pytest.mark.parametrize("mergeable,checks,arm", NONDRAFT_ARMS)
def test_closed_owner_nondraft_is_not_a_stall(monkeypatch, capsys, mergeable, checks, arm):
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False, mergeable=mergeable)
    _install(monkeypatch, [pr], issue_answer=_state("CLOSED"), checks=checks)
    stalls = det.find_stalls(4)
    assert _kinds(stalls, 2032) == set(), f"an overtaken PR was reported as {arm} (#2102)"
    assert det.obliged_actions(stalls) == []
    note = capsys.readouterr().out
    assert "2032" in note and "2030" in note and "CLOSED" in note, "the suppression must stay visible"


def test_closed_owner_nondraft_exits_zero(monkeypatch):
    """Exit 0 is what keeps `agent-steward.yml` from running the steward step."""
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False, mergeable="CONFLICTING")
    _install(monkeypatch, [pr], issue_answer=_state("CLOSED"), checks=GREEN)
    rc, out = _main_out()
    assert rc == 0
    assert "OBLIGED_ACTIONS=0" in out
    assert "STALL" not in out


@pytest.mark.parametrize("mergeable,checks,arm", NONDRAFT_ARMS)
def test_open_owner_nondraft_still_reports_and_escalates(monkeypatch, mergeable, checks, arm):
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False, mergeable=mergeable)
    _install(monkeypatch, [pr], issue_answer=_state("OPEN"), checks=checks)
    kinds = _kinds(det.find_stalls(4), 2032)
    assert arm in kinds
    if arm != "no-checks-ever":  # that kind is deliberately not steward-clearable
        assert "steward-ineffective" in kinds


@pytest.mark.parametrize("answer", UNREADABLE, ids=["raises", "bad-json", "list", "no-state"])
def test_unreadable_state_keeps_the_nondraft_stall(monkeypatch, answer):
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False, mergeable="CONFLICTING")
    _install(monkeypatch, [pr], issue_answer=answer, checks=GREEN)
    assert "pr-conflicting" in _kinds(det.find_stalls(4), 2032)


def test_no_branch_issue_makes_no_lookup_nondraft(monkeypatch):
    calls: list = []
    pr = _pr(2032, branch="claude/x", draft=False, mergeable="CONFLICTING")
    _install(monkeypatch, [pr], issue_answer=_state("CLOSED"), calls=calls, checks=GREEN)
    assert "pr-conflicting" in _kinds(det.find_stalls(4), 2032)
    assert calls == [], "a branch with no issue number must not trigger an issue lookup"


def test_verdict_labelled_prs_on_closed_issue_still_report(monkeypatch):
    """A verdict label keeps its own arm: only the three unlabelled-work arms are exempt."""
    cases = [
        (("qa-pass",), "MERGEABLE", "mergeable-but-open"),
        (("needs-human-review", "qa-pass"), "MERGEABLE", "boundary-hold-clearable"),
        (("qa-fail",), "MERGEABLE", "qa-fail-unaddressed"),
    ]
    for labels, mergeable, kind in cases:
        calls: list = []
        pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False,
                 mergeable=mergeable, labels=labels)
        _install(monkeypatch, [pr], issue_answer=_state("CLOSED"), calls=calls, checks=GREEN)
        monkeypatch.setattr(det, "qa_fail_age", lambda n: 30.0)
        monkeypatch.setattr(det, "head_pushed_hours_ago", lambda n: 40.0)
        monkeypatch.setattr(det, "verdict_sha", lambda n: None)
        monkeypatch.setattr(det, "owner_workflow_fix_in_flight", lambda: None)
        assert kind in _kinds(det.find_stalls(4), 2032), labels
        assert calls == [], f"{labels}: a verdict-labelled PR must not trigger an issue lookup"


def test_no_lookup_for_pr_that_would_not_report(monkeypatch):
    """MERGEABLE with a failing check and no label reaches no arm, so it costs no `gh` call."""
    calls: list = []
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False)
    _install(monkeypatch, [pr], issue_answer=_state("CLOSED"), calls=calls,
             checks={"gates": "failure", "suite": "success"})
    assert _kinds(det.find_stalls(4), 2032) == set()
    assert calls == []


def test_one_lookup_per_reportable_nondraft(monkeypatch):
    calls: list = []
    pr = _pr(2032, branch="issue/2030-recurring-test-fixture", draft=False, mergeable="CONFLICTING")
    _install(monkeypatch, [pr], issue_answer=_state("OPEN"), calls=calls, checks=GREEN)
    det.find_stalls(4)
    assert len(calls) == 1
    assert calls[0][:3] == ("issue", "view", "2030")
