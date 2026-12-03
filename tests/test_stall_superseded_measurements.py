"""A measurements-only PR that main has overtaken is closed work, not a stall (#1675).

WHY THIS TEST EXISTS
--------------------
Each daily measurement PR carries a snapshot of `measurements/`. Once a later `measurement
<date>` commit lands on main the older PR CONFLICTS and holds nothing main lacks. It was
reported `pr-conflicting` (obliged), but `merge_main_into_branch.py` refuses `measurements/**`
and no agent may hand-resolve it, so the steward could only decline and `steward-ineffective`
woke chief to rule on closed work (PR #1671).

`find_stalls` now prints a note and reports NO stall when the PR is CONFLICTING, EVERY file is
under `measurements/`, and a newer `measurement ` commit exists on main. Everything else keeps
reporting, and every unreadable answer fails toward reporting.

The fake `gh` dispatches on `args` (as tests/test_stall_overtaken_draft.py does), so the
suppression tests go red on the unfixed script by behaviour, not by a missing name.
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

_NOW = datetime.now(timezone.utc)
_CREATED = _NOW - timedelta(hours=30)


def _iso(d: datetime) -> str:
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def _pr(number=1671, *, mergeable="CONFLICTING", branch="measurements/123-1", draft=False):
    return {
        "number": number, "title": f"PR {number}", "isDraft": draft, "labels": [],
        "headRefName": branch, "headRefOid": f"sha{number}",
        "createdAt": _iso(_CREATED), "updatedAt": _iso(_CREATED), "mergeable": mergeable,
    }


def _files(*paths):
    return json.dumps({"files": [{"path": p} for p in paths]})


def _commit(subject="measurement 2026-12-03", when=None):
    when = when or _iso(_CREATED + timedelta(hours=10))
    return {"sha": "abc", "commit": {"message": subject + "\n\nbody", "committer": {"date": when}}}


def _install(monkeypatch, prs, *, files=None, commits=None, calls=None):
    """`files` / `commits` are the raw answers (a string, or an exception to raise)."""
    monkeypatch.setattr(det, "latest_checks", lambda sha: {})
    monkeypatch.setattr(det, "agent_pushable", lambda n: True)
    monkeypatch.setattr(det, "boundary_paths", lambda n: set())
    monkeypatch.setattr(det, "conflict_age", lambda n, age, sha: age)

    def answer(a):
        if isinstance(a, Exception):
            raise a
        return a

    def gh(*args):
        if args[:2] == ("pr", "list"):
            return json.dumps(prs)
        if args[:2] == ("pr", "view") and "files" in args:
            if calls is not None:
                calls.append(args)
            return answer(files if files is not None else "[]")
        if args[0] == "api" and "/commits?" in args[1]:
            if calls is not None:
                calls.append(args)
            return answer(commits if commits is not None else "[]")
        return "[]"

    monkeypatch.setattr(det, "gh", gh)


def _kinds(stalls, number=1671):
    return {s["kind"] for s in stalls if s.get("pr") == number}


def _main_out() -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = det.main(["detect_stalls.py", "--hours", "4"])
    return rc, buf.getvalue()


def _superseded(monkeypatch, **kw):
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json", "measurements/b/c.md"),
             commits=json.dumps([_commit()]), **kw)


def test_superseded_measurements_conflict_is_not_a_stall(monkeypatch, capsys):
    _superseded(monkeypatch)
    stalls = det.find_stalls(4)
    assert _kinds(stalls) == set(), "an overtaken measurements PR was reported as a stall (#1675)"
    assert det.obliged_actions(stalls) == []
    note = capsys.readouterr().out
    assert "1671" in note and "overtaken" in note, "the suppression must stay visible"
    assert "STALL" not in note


def test_superseded_measurements_exit_zero_and_oblige_nothing(monkeypatch):
    """Exit 0 is what keeps `agent-steward.yml` from running the steward step."""
    _superseded(monkeypatch)
    rc, out = _main_out()
    assert rc == 0
    assert "OBLIGED_ACTIONS=0" in out


def test_superseded_draft_is_covered_too(monkeypatch):
    _install(monkeypatch, [_pr(draft=True)], files=_files("measurements/a.json"),
             commits=json.dumps([_commit()]))
    assert _kinds(det.find_stalls(4)) == set()


def test_mixed_files_still_report_pr_conflicting(monkeypatch):
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json", "src/x.py"),
             commits=json.dumps([_commit()]))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))


@pytest.mark.parametrize("path", ["measurements/../src/a.py", "measurements/../a.json",
                                  "/measurements/a.json", "measurements/./a.json",
                                  "measurements//a.json", "measurements", "src/measurements/a.json"])
def test_path_that_could_leave_measurements_still_reports(monkeypatch, path):
    _install(monkeypatch, [_pr()], files=_files(path), commits=json.dumps([_commit()]))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))
    assert det.superseded_measurement_pr(1671, _iso(_CREATED)) is False


def test_dotdot_inside_a_filename_is_not_traversal(monkeypatch):
    """A segment check, not a substring check: `a..b.json` is an honest filename."""
    _install(monkeypatch, [_pr()], files=_files("measurements/a..b.json"),
             commits=json.dumps([_commit()]))
    assert det.superseded_measurement_pr(1671, _iso(_CREATED)) is True


def test_empty_file_list_still_reports(monkeypatch):
    """all([]) is True, so an empty list would read as 'every file is under measurements/'."""
    _install(monkeypatch, [_pr()], files=_files(), commits=json.dumps([_commit()]))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))


def test_hundred_files_is_truncated_and_still_reports(monkeypatch):
    """`gh` caps at 100 files, so a full page may hide a src/ file past the cut."""
    _install(monkeypatch, [_pr()], files=_files(*[f"measurements/f{i}.json" for i in range(100)]),
             commits=json.dumps([_commit()]))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))
    _install(monkeypatch, [_pr()], files=_files(*[f"measurements/f{i}.json" for i in range(99)]),
             commits=json.dumps([_commit()]))
    assert _kinds(det.find_stalls(4)) == set()


@pytest.mark.parametrize("commits", [
    [],
    [_commit(subject="fix: something")],
    [_commit(subject="Measurement 2026-12-03")],
    [_commit(when=_iso(_CREATED - timedelta(hours=1)))],
    [_commit(when=_iso(_CREATED))],
    [{"commit": {"message": "measurement x", "committer": {}}}],
    [_commit(when="not a date")],
    [_commit(when="2026-12-03T10:00:00")],
], ids=["none", "other-subject", "case", "older", "same-instant", "no-date", "bad-date", "naive-date"])
def test_no_newer_measurement_commit_still_reports(monkeypatch, commits):
    """`since` is not trusted: the subject and the date are re-checked client-side."""
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json"), commits=json.dumps(commits))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))


def test_offset_timestamp_is_compared_in_utc(monkeypatch):
    """`+05:30` reads later as TEXT but is 5.5h EARLIER in UTC: it must not count."""
    created = datetime(2026, 12, 2, 12, 0, 0, tzinfo=timezone.utc)
    older_in_utc = "2026-12-02T16:00:00+05:30"   # = 10:30Z, before `created`
    newer_in_utc = "2026-12-02T18:00:00+05:30"   # = 12:30Z, after `created`
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json"),
             commits=json.dumps([_commit(when=older_in_utc)]))
    assert det.superseded_measurement_pr(1671, _iso(created)) is False
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json"),
             commits=json.dumps([_commit(when=newer_in_utc)]))
    assert det.superseded_measurement_pr(1671, _iso(created)) is True


def test_mergeable_pr_makes_no_lookup(monkeypatch):
    calls: list = []
    _install(monkeypatch, [_pr(mergeable="MERGEABLE")], files=_files("measurements/a.json"),
             commits=json.dumps([_commit()]), calls=calls)
    det.find_stalls(4)
    # `agent_pushable` is stubbed, so any files or commits call here came from the guard.
    assert calls == [], "a non-conflicting PR must not trigger a files or commits lookup"


UNREADABLE_FILES = [RuntimeError("gh: HTTP 504"), "not json {", "[]", json.dumps({"message": "nope"}),
                    json.dumps({"files": "x"}), json.dumps({"files": [None]}),
                    json.dumps({"files": [{"path": 5}]})]


@pytest.mark.parametrize("answer", UNREADABLE_FILES,
                         ids=["raises", "bad-json", "list", "no-files", "files-str", "file-none", "path-int"])
def test_unreadable_files_keep_the_stall(monkeypatch, answer):
    _install(monkeypatch, [_pr()], files=answer, commits=json.dumps([_commit()]))
    assert "pr-conflicting" in _kinds(det.find_stalls(4))
    assert det.superseded_measurement_pr(1671, _iso(_CREATED)) is False


UNREADABLE_COMMITS = [RuntimeError("gh: HTTP 504"), "not json {", json.dumps({"message": "nope"}),
                      json.dumps([None]), json.dumps([{"commit": None}])]


@pytest.mark.parametrize("answer", UNREADABLE_COMMITS, ids=["raises", "bad-json", "dict", "none-item", "no-commit"])
def test_unreadable_commits_keep_the_stall(monkeypatch, answer):
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json"), commits=answer)
    assert "pr-conflicting" in _kinds(det.find_stalls(4))
    assert det.superseded_measurement_pr(1671, _iso(_CREATED)) is False


def test_unreadable_created_at_keeps_the_stall(monkeypatch):
    _install(monkeypatch, [_pr()], files=_files("measurements/a.json"), commits=json.dumps([_commit()]))
    assert det.superseded_measurement_pr(1671, "garbage") is False
