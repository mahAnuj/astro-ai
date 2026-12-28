"""A ruling by chief at the PR's current head stops re-waking chief (#2296).

WHY A TEST. Measured 2026-12-27: PR #2136 (head ad062c1a) carried a `**chief
ruling` comment at that exact head from 2026-12-24 (insufficient-evidence) and
`steward-ineffective` still fired at 88h; PR #2109 the same (`blocked-on-owner`).
Neither ruling can change without a new head, so every later wake was a Claude
invocation with no possible act.

Drives the REAL `find_stalls` with a stubbed `gh` and no network; the comments
endpoint is answered by running the real jq filter over a REST-shaped payload."""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
from datetime import datetime, timedelta, timezone

SPEC = importlib.util.spec_from_file_location(
    "detect_stalls",
    pathlib.Path(__file__).resolve().parents[1] / "scripts" / "detect_stalls.py")
detect_stalls = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(detect_stalls)

OLD_SHA = "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"
HEAD_SHA = "ad062c1a9f3b7e5d4c2a18069b7e5d3c1f0a2b4d"
PR = 2136


def _iso(hours_ago: float) -> str:
    return (datetime.now(timezone.utc) - timedelta(hours=hours_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _c(hours_ago: float, body: str, user: str = "claude[bot]") -> dict:
    return {"user": {"login": user}, "created_at": _iso(hours_ago), "body": body}


def _fail(sha: str = HEAD_SHA) -> dict:
    return _c(30, f"QA: FAIL — verified at `{sha}`\n\nnotes")


def _stalls(monkeypatch, comments, *, pushable=True, fail_comments=False):
    pr = {"number": PR, "title": "t", "isDraft": False,
          "labels": [{"name": "qa-fail"}], "headRefName": "feat/x",
          "headRefOid": HEAD_SHA, "createdAt": _iso(100), "updatedAt": _iso(100),
          "mergeable": "MERGEABLE"}
    calls = {"comments": 0}

    def gh(*args):
        if args[:2] == ("pr", "list"):
            return json.dumps([pr])
        if args[:2] == ("pr", "view") and "commits" in args:
            return json.dumps({"commits": [{"oid": HEAD_SHA, "committedDate": _iso(40)}]})
        if args[0] == "api" and args[1].endswith("/comments"):
            calls["comments"] += 1
            if fail_comments and calls["comments"] > 1:
                raise RuntimeError("gh api comments -> 1: boom")
            jq = args[args.index("--jq") + 1]
            return subprocess.run(["jq", "-c", jq], input=json.dumps(comments),
                                  capture_output=True, text=True, check=True).stdout
        if args[0] == "api" and args[1].endswith("/timeline"):
            return "[]"
        return "[]"

    monkeypatch.setattr(detect_stalls, "gh", gh)
    monkeypatch.setattr(detect_stalls, "latest_checks", lambda sha: {"gates": "success"})
    monkeypatch.setattr(detect_stalls, "agent_pushable", lambda n: pushable)
    return detect_stalls.find_stalls(4)


def _run(monkeypatch, comments, **kw):
    return {s["kind"] for s in _stalls(monkeypatch, comments, **kw)}


def _obliged(stalls):
    return {s["kind"] for s in detect_stalls.obliged_actions(stalls)}


def test_a_chief_ruling_at_the_current_head_stops_steward_ineffective(monkeypatch):
    ruling = _c(20, f"**chief ruling — insufficient-evidence** at head `{HEAD_SHA}`")
    kinds = _run(monkeypatch, [_fail(), ruling])
    assert "steward-ineffective" not in kinds, kinds
    assert "qa-fail-unaddressed" in kinds, kinds        # the hold stays visible


def test_the_eight_character_prefix_after_head_counts(monkeypatch):
    ruling = _c(20, f"**chief ruling**\n\nblocked-on-owner, head {HEAD_SHA[:8]}.")
    assert "steward-ineffective" not in _run(monkeypatch, [_fail(), ruling])


def test_a_ruling_at_an_older_head_still_fires(monkeypatch):
    ruling = _c(20, f"**chief ruling — insufficient-evidence** at head `{OLD_SHA}`")
    assert "steward-ineffective" in _run(monkeypatch, [_fail(), ruling])


def test_a_comment_not_starting_with_chief_does_not_silence_it(monkeypatch):
    other = _c(20, f"Looking at head `{HEAD_SHA}` again.")
    assert "steward-ineffective" in _run(monkeypatch, [_fail(), other])


def test_a_chief_look_alike_from_an_untrusted_author_does_not_silence_it(monkeypatch):
    fake = _c(20, f"**chief ruling** at head `{HEAD_SHA}`", user="stranger")
    assert "steward-ineffective" in _run(monkeypatch, [_fail(), fake])


def test_a_ruling_also_stops_human_owned_stall(monkeypatch):
    ruling = _c(20, f"**chief ruling — blocked-on-owner** at head `{HEAD_SHA}`")
    kinds = _run(monkeypatch, [_fail(), ruling], pushable=False)
    assert "human-owned-stall" not in kinds, kinds
    assert "human-owned-stall" in _run(monkeypatch, [_fail()], pushable=False)


def test_an_unreadable_comment_list_keeps_the_wake(monkeypatch):
    ruling = _c(20, f"**chief ruling** at head `{HEAD_SHA}`")
    assert "steward-ineffective" in _run(monkeypatch, [_fail(), ruling], fail_comments=True)
    stalls = _stalls(monkeypatch, [_fail(), ruling], fail_comments=True)
    assert "qa-fail-unaddressed" in _obliged(stalls)


# --- #2302: the printed list said "chief already ruled" while OBLIGED_ACTIONS=1 ---

def test_a_ruled_pr_is_listed_but_not_obliged(monkeypatch):
    ruling = _c(20, f"**chief ruling — insufficient-evidence** at head `{HEAD_SHA}`")
    stalls = _stalls(monkeypatch, [_fail(), ruling])
    held = [s for s in stalls if s["kind"] == "qa-fail-unaddressed"]
    assert held and held[0].get("chief_ruled") is True      # still listed
    assert _obliged(stalls) == set(), _obliged(stalls)


def test_an_unruled_pr_is_still_obliged(monkeypatch):
    stalls = _stalls(monkeypatch, [_fail()])
    assert "qa-fail-unaddressed" in _obliged(stalls)


def test_a_ruling_at_an_older_head_leaves_it_obliged(monkeypatch):
    ruling = _c(20, f"**chief ruling — insufficient-evidence** at head `{OLD_SHA}`")
    assert "qa-fail-unaddressed" in _obliged(_stalls(monkeypatch, [_fail(), ruling]))


def test_a_chief_ruled_mark_never_drops_a_boundary_hold():
    hold = {"kind": "boundary-hold-clearable", "pr": PR, "chief_ruled": True}
    assert detect_stalls.obliged_actions([hold]) == [hold]


# --- #2302: a routed ruling opens `blocked-on-owner:` (PR #2109's shape) ---

def _routed(first="blocked-on-owner: needs the owner to merge", head=HEAD_SHA[:8],
            user="claude", lead=""):
    return _c(20, f"{lead}{first}\n\nchief ruling (Shape B), head {head}.", user=user)


def test_a_blocked_on_owner_first_line_from_a_trusted_author_counts(monkeypatch):
    stalls = _stalls(monkeypatch, [_fail(), _routed()], pushable=False)
    assert "human-owned-stall" not in {s["kind"] for s in stalls}
    held = [s for s in stalls if s["kind"] == "qa-fail-unaddressed"]
    assert held and held[0].get("chief_ruled") is True      # marked on this loop too


def test_a_blocked_on_owner_ruling_naming_another_head_does_not_count(monkeypatch):
    assert "human-owned-stall" in _run(
        monkeypatch, [_fail(), _routed(head=OLD_SHA[:8])], pushable=False)


def test_a_blocked_on_owner_ruling_from_an_untrusted_author_does_not_count(monkeypatch):
    assert "human-owned-stall" in _run(
        monkeypatch, [_fail(), _routed(user="stranger")], pushable=False)


def test_blocked_on_owner_off_the_first_line_does_not_count(monkeypatch):
    assert "human-owned-stall" in _run(
        monkeypatch, [_fail(), _routed(lead="Note.\n")], pushable=False)
