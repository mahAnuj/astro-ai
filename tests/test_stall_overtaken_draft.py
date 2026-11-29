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


def _pr(number=1568, *, branch="issue/1562-overview-issue-cap", draft=True, hours=30.0, labels=()):
    created = datetime.now(timezone.utc) - timedelta(hours=hours)
    return {
        "number": number, "title": f"PR {number}", "isDraft": draft,
        "labels": [{"name": n} for n in labels],
        "headRefName": branch, "headRefOid": f"sha{number}",
        "createdAt": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updatedAt": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mergeable": "MERGEABLE",
    }


def _install(monkeypatch, prs, *, issue_answer=None, calls=None):
    """Stand in for the network. `issue_answer` is what `gh issue view` returns, or an
    exception instance to raise. `calls` collects every `issue ...` invocation."""
    monkeypatch.setattr(det, "latest_checks", lambda sha: {})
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


def test_scope_is_the_draft_arm_only(monkeypatch):
    """Pins #1594's scope: sibling arms share the blind spot but no firing has been
    measured. Flip this deliberately if widening (#1594 follow-up)."""
    _install(monkeypatch, [_pr(draft=False)], issue_answer=_state("CLOSED"))
    assert _kinds(det.find_stalls(4)), "a non-draft PR for a closed issue must still be reported"
    _install(monkeypatch, [_pr(labels=("qa-fail",))], issue_answer=_state("CLOSED"))
    assert "draft-held-by-qa-fail" in _kinds(det.find_stalls(4))
