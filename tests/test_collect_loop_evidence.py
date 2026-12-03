"""The collector's cycle-evidence pass (#1133 slice 3b): 13 per-PR fields on loop.json rows.

WHY THESE EXIST. Slice 3a built the Cycle Detail page to read 13 fields the collector did not
write; 3b writes them. The failures that matter are the quiet ones:

  * a `validate_loop` that rejects the new keys ("extra fields") stalls loop.json: the
    collector exits 1, the old file stands, and every later row is lost with it;
  * a value the page cannot read, so the collector and the page disagree and every field
    shows "unreadable" (the contract test below feeds REAL response shapes through
    `collect()`, `validate_loop` and `ops_cycle.build`);
  * "could not read" written as null, which the page then shows as "none on record";
  * `github-actions[bot]`'s own hold comment, which quotes `chief-cleared at <sha>`,
    read as chief's ruling.

The fixtures under tests/fixtures/loop_measurements/ are REAL responses (PR #1650 and #1590,
fetched 2026-12-02 with `gh api`, trimmed to the keys read). Expected values are written out
by hand, never read back from the module's own tables. Hermetic: nothing here can reach
the network.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from astro_ai import ops_cycle, ops_data

ROOT = Path(__file__).resolve().parent.parent
FIX = Path(__file__).resolve().parent / "fixtures" / "loop_measurements"

_spec = importlib.util.spec_from_file_location("collect_loop_measurements",
                                               ROOT / "scripts" / "collect_loop_measurements.py")
cm = sys.modules.get("collect_loop_measurements") or importlib.util.module_from_spec(_spec)
if "collect_loop_measurements" not in sys.modules:
    sys.modules["collect_loop_measurements"] = cm
    _spec.loader.exec_module(cm)

NOW = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)
OWNER = "mahAnuj"
HEAD_1650 = "e45cba8683aac59659d8cf97706e0bccf9317170"
MERGE_1650 = "3017cfb59188999af787dc962054ff64199e2e13"
HEAD_1590 = "b432ad2b093e2c3466caa2c04306518e40c84d4e"


@pytest.fixture(autouse=True)
def _no_network(monkeypatch):
    def refuse(self, *a, **k):
        raise AssertionError("an evidence test reached for the network")
    monkeypatch.setattr(cm.GhSource, "_run", refuse)


def _fx(name):
    return json.loads((FIX / name).read_text())


class Fake(cm.Source):
    """Responses from a dict; a value that is an Exception is raised. Every call is recorded
    so a test can say what was NOT asked. Exact paths, or a `*` suffix."""

    def __init__(self, data=None):
        self.data, self.calls = dict(data or {}), []

    def get(self, path, paginate=False):
        self.calls.append(path)
        for k, v in self.data.items():
            if path == k or (k.endswith("*") and path.startswith(k[:-1])):
                if isinstance(v, Exception):
                    raise v
                return copy.deepcopy(v)
        raise cm.ApiError(404, path, "no fake")


def err(status=403):
    return cm.ApiError(status, "x", "nope")


def pulls(n=1650, **kw):
    d = _fx("pulls_1650.json") if n == 1650 else {}
    return {f"pulls/{n}": {**d, **kw}}


COMMENTS = "issues/{}/comments*"
VERIFY = "actions/workflows/verify-production.yml/runs*"


def world_1650():
    return {**pulls(), COMMENTS.format(1650): _fx("issues_1650_comments.json"),
            VERIFY: _fx("verify_runs_3017cfb5.json")}


def _row(run=1001, pr=1650, **kw):
    base = {"run": run, "workflow": "agent-work", "date": "2026-12-02", "started": "2026-12-02T04:00:00Z",
            "trigger": "schedule", "conclusion": "success", "minutes": 30.0, "issue": 1133, "pr": pr,
            "pr_merged": True, "outcome": "shipped", "attribution": "receipt", "kind": "ranked",
            "owner_helped": False}
    return {**base, **kw}


def _listing():
    return {"actions/workflows/agent-work.yml/runs*": {"workflow_runs": []}}


def run_collect(src, rows, now=NOW):
    # `tokens` and `agents` present: a snapshot written after those fields, so no log is read.
    return cm.collect(src, {"rows": rows, "tokens": {}, "agents": {}}, now, OWNER)


def ev(row):
    return {k: row[k] for k in cm.EVIDENCE_FIELDS if k in row}


# --------------------------------------------------------------------------- #
# the table
# --------------------------------------------------------------------------- #

def test_the_collector_and_the_page_name_the_same_13_fields_in_the_same_order():
    page_order = [k for _, fields in ops_cycle.SECTIONS for k, *_ in fields]
    assert list(cm.EVIDENCE_FIELDS) == page_order
    assert set(cm.EVIDENCE_FIELDS) == set(ops_data.EVIDENCE_KEYS) and len(page_order) == 13


def test_every_field_has_one_check_and_belongs_to_exactly_one_group():
    assert set(cm.EVIDENCE_CHECKS) == set(cm.EVIDENCE_FIELDS)
    grouped = [k for g in cm.EVIDENCE_GROUPS.values() for k in g]
    assert sorted(grouped) == sorted(cm.EVIDENCE_FIELDS)


@pytest.mark.parametrize("key,bad", [
    ("pr_head_sha", "E45CBA8683AACD59659D8CF97706E0BCCF9317170"), ("merge_sha", 1650),
    ("qa_verdict_sha", "abc123"), ("merged_at", "2026-12-02 06:06:22"), ("merged_at", "2026-13-02T06:06:22Z"),
    ("qa_verdict_at", 20261202), ("merged_by", "../../etc"), ("qa_verdict_by", "a b"),
    ("qa_verdict_id", "7336634559"), ("qa_verdict_id", True), ("verify_run", 0),
    ("verify_conclusion", "SUCCESS"), ("merge_via", "github-actions"), ("chief_cleared", "yes"),
    ("chief_cleared", 1),
])
def test_a_malformed_value_fails_its_check(key, bad):
    assert not cm.evidence_ok(key, bad)


def test_null_is_always_allowed_and_a_well_formed_value_passes():
    assert all(cm.evidence_ok(k, None) for k in cm.EVIDENCE_FIELDS)
    assert cm.evidence_ok("merged_by", "github-actions[bot]") and cm.evidence_ok("chief_cleared", False)
    assert cm.evidence_ok("merged_at", "2026-12-02T06:06:22Z") and cm.evidence_ok("verify_run", 46822058320)


# --------------------------------------------------------------------------- #
# the contract between 3a (the page) and 3b (the collector), on real shapes
# --------------------------------------------------------------------------- #

def test_a_collection_over_real_shapes_validates_and_the_page_reads_every_field_as_a_value():
    rows = [_row(1001), _row(1002, kind="qa-round", outcome="judged", owner_helped=None, started="2026-12-02T05:00:00Z")]
    doc, stats = run_collect(Fake({**_listing(), **world_1650()}), rows)
    assert cm.validate_loop(doc) == []
    assert stats["evidence"] == 26 and stats["evidence_deferred"] == 0
    cycle = ops_cycle.build(1001, doc, None, NOW)
    got = {f["key"]: f for sec in cycle["evidence"]["sections"] for f in sec["rows"]}
    assert len(got) == 13
    assert {k: f["kind"] for k, f in got.items()} == dict.fromkeys(cm.EVIDENCE_FIELDS, "value")
    assert ev(doc["rows"][0]) == {
        "qa_verdict_sha": HEAD_1650, "qa_verdict_id": 7336634559, "qa_verdict_at": "2026-12-02T06:06:03Z",
        "qa_verdict_by": "claude[bot]", "pr_head_sha": HEAD_1650, "merge_sha": MERGE_1650,
        "merged_at": "2026-12-02T06:06:22Z", "merged_by": "github-actions[bot]", "merge_via": "agent-merge",
        "chief_cleared": False, "verify_run": 46822058320, "verify_conclusion": "success",
        "verify_at": "2026-12-02T06:12:22Z"}
    assert got["merge_sha"]["text"] == MERGE_1650[:12]
    assert got["qa_verdict_id"]["href"].endswith("/pull/1650#issuecomment-7336634559")
    assert got["verify_run"]["href"].endswith("/actions/runs/46822058320")


def test_the_trust_boundary_pr_reads_chief_cleared_from_chiefs_comment_not_the_bots_hold():
    comments = _fx("issues_1590_comments.json")
    # the hold comment really does quote the phrase (PR #1590, comment 7247766612)
    hold = next(c for c in comments if c["id"] == 7247766612)
    assert hold["user"]["login"] == "github-actions[bot]" and f"chief-cleared at {HEAD_1590}" in hold["body"]
    out = cm.evidence_comments(comments, HEAD_1590, OWNER, True)
    assert out == {"qa_verdict_sha": HEAD_1590, "qa_verdict_id": 7247925317,
                   "qa_verdict_at": "2026-11-29T00:10:20Z", "qa_verdict_by": "claude[bot]",
                   "merge_via": "agent-merge", "chief_cleared": True}
    # with chief's own ruling taken out, the bot's hold comment alone clears nothing
    only_hold = [c for c in comments if c["id"] != 7247934942]
    assert cm.evidence_comments(only_hold, HEAD_1590, OWNER, True)["chief_cleared"] is False


def test_a_row_with_all_13_fields_passes_validate_loop():
    """The stall proof: without the strip, every row with evidence fails 'extra fields',
    the collector exits 1 and loop.json never updates again."""
    doc, _ = run_collect(Fake({**_listing(), **world_1650()}), [_row()])
    (row,) = doc["rows"]
    assert len(ev(row)) == 13 and cm.validate_loop(doc) == []
    stripped = {k: v for k, v in row.items() if k not in cm.EVIDENCE_FIELDS}
    assert set(stripped) == set(cm.LOOP_FIELDS)


def test_the_committed_loop_json_still_validates():
    doc = json.loads((ROOT / "measurements" / "loop.json").read_text())
    assert cm.validate_loop(doc) == []


def _valid_doc(**kw):
    doc, _ = run_collect(Fake({**_listing(), **world_1650()}), [_row()])
    doc["rows"][0].update(kw)
    return doc


@pytest.mark.parametrize("change", [
    {"qa_verdict_sha": "a" * 40},                                   # not the PR head
    {"qa_verdict_by": None},                                        # half-null QA group
    {"verify_at": None},                                            # half-null verify group
    {"merge_sha": None},                                            # merged_at set, merge_sha null
    {"merged_at": None},
    {"pr_head_sha": "NOT-A-SHA"},
    {"merged_at": "yesterday"},
    {"verify_conclusion": "SUCCESS"},
    {"chief_cleared": "yes"},
    {"pr": None, "pr_merged": None, "outcome": "failed", "owner_helped": None},   # evidence on a no-PR row
])
def test_contradictory_or_malformed_evidence_is_refused(change):
    assert cm.validate_loop(_valid_doc(**change))


def test_the_no_pr_case_is_refused_for_the_evidence_alone():
    doc = _valid_doc(pr=None, pr_merged=None, outcome="failed", owner_helped=None)
    assert cm.validate_loop(doc) == ["rows[0] carries evidence but names no PR"]
    for k in cm.EVIDENCE_FIELDS:
        del doc["rows"][0][k]
    assert cm.validate_loop(doc) == []


def test_a_partial_group_is_refused_but_an_absent_group_is_fine():
    doc = _valid_doc()
    del doc["rows"][0]["qa_verdict_at"]
    assert any("partial" in e for e in cm.validate_loop(doc))
    doc = _valid_doc()
    for k in cm.VERIFY_GROUP:
        del doc["rows"][0][k]
    assert cm.validate_loop(doc) == []


def test_verify_without_a_merge_commit_is_refused():
    doc = _valid_doc(merge_sha=None, merged_at=None)
    assert any("verify_*" in e for e in cm.validate_loop(doc))


def test_merged_by_or_via_without_a_merge_commit_is_refused():
    # An explicit null contradicts a merger; an ABSENT group does not (#1662).
    kill = {"merge_sha": None, "merged_at": None, "verify_run": None, "verify_conclusion": None,
            "verify_at": None}
    doc = _valid_doc(merged_by="claude[bot]", merge_via=None, **kill)
    assert any("merged_by/merge_via is set without a merge commit" in e for e in cm.validate_loop(doc))
    doc = _valid_doc(merged_by=None, merge_via="agent-merge", **kill)
    assert any("merged_by/merge_via is set without a merge commit" in e for e in cm.validate_loop(doc))
    doc = _valid_doc(merged_by=None, merge_via=None, **kill)
    assert cm.validate_loop(doc) == []


def test_a_merger_with_the_verify_group_absent_is_not_refused():
    doc = _valid_doc()
    for k in cm.VERIFY_GROUP:
        del doc["rows"][0][k]
    assert doc["rows"][0]["merged_by"] and cm.validate_loop(doc) == []


# --------------------------------------------------------------------------- #
# evidence_pr
# --------------------------------------------------------------------------- #

def test_an_open_pr_has_no_evidence_yet():
    assert cm.evidence_pr({"state": "open", "head": {"sha": HEAD_1650}, "merge_commit_sha": MERGE_1650}) is None


def test_a_merged_pr_gives_head_merge_time_and_merger():
    assert cm.evidence_pr(_fx("pulls_1650.json")) == {
        "pr_head_sha": HEAD_1650, "merge_sha": MERGE_1650, "merged_at": "2026-12-02T06:06:22Z",
        "merged_by": "github-actions[bot]"}


def test_a_closed_unmerged_pr_is_head_and_nulls():
    d = {**_fx("pulls_1650.json"), "merged_at": None, "merged": False, "merged_by": None}
    assert cm.evidence_pr(d) == {"pr_head_sha": HEAD_1650, "merge_sha": None, "merged_at": None,
                                 "merged_by": None}


def test_a_malformed_field_is_omitted_not_nulled():
    d = {**_fx("pulls_1650.json"), "merged_by": {"login": "bad login!"}}
    out = cm.evidence_pr(d)
    assert "merged_by" not in out and out["merge_sha"] == MERGE_1650
    d = {**_fx("pulls_1650.json"), "merge_commit_sha": "1650"}
    out = cm.evidence_pr(d)
    assert "merge_sha" not in out and "merged_at" not in out        # half a merge is not a reading
    assert "pr_head_sha" in out


def test_a_pr_number_is_never_a_sha():
    d = {**_fx("pulls_1650.json"), "head": {"sha": 1650}}
    assert "pr_head_sha" not in cm.evidence_pr(d)


# --------------------------------------------------------------------------- #
# evidence_comments
# --------------------------------------------------------------------------- #

def _c(id, who, body, at="2026-12-02T06:00:00Z"):
    return {"id": id, "user": {"login": who}, "created_at": at, "body": body}


def qa_line(sha=HEAD_1650, verdict="PASS"):
    return f"QA: {verdict} — verified at `{sha}`\nnotes"


NONE_QA = dict.fromkeys(cm.QA_GROUP)


def test_the_qa_line_is_the_one_qa_verdict_sh_writes():
    """Built from the script's own `body=` line, so the two cannot drift apart silently."""
    src = (ROOT / "scripts" / "qa_verdict.sh").read_text()
    assert 'body="QA: $VERDICT — verified at \\`$FULL\\`"' in src
    out = cm.evidence_comments([_c(5, "claude[bot]", qa_line())], HEAD_1650, OWNER, False)
    assert out["qa_verdict_id"] == 5 and out["qa_verdict_by"] == "claude[bot]"


@pytest.mark.parametrize("comment", [
    _c(5, "claude[bot]", qa_line(verdict="FAIL")),                       # a FAIL is not a PASS
    _c(5, "claude[bot]", qa_line(sha="d" * 40)),                         # a different SHA
    _c(5, "claude[bot]", f"QA: PASS {HEAD_1650}"),                       # the unbound format
    _c(5, "github-actions[bot]", qa_line()),                             # the bot never speaks for QA
    _c(5, "someone-else", qa_line()),
    _c(5, "claude[bot]", "see QA: PASS — verified at `" + HEAD_1650 + "`"),   # not the first line
    _c(5, "claude[bot]", qa_line(), at="last tuesday"),
])
def test_what_is_not_a_bound_pass_is_null_never_a_value(comment):
    assert cm.evidence_comments([comment], HEAD_1650, OWNER, False) == {
        **NONE_QA, "merge_via": None, "chief_cleared": False}


def test_the_last_matching_pass_wins_and_the_owner_may_speak_for_qa():
    out = cm.evidence_comments([_c(5, "claude[bot]", qa_line()), _c(9, OWNER, qa_line())],
                               HEAD_1650, OWNER, False)
    assert (out["qa_verdict_id"], out["qa_verdict_by"]) == (9, OWNER)


def test_chief_clearance_is_bound_to_the_head_and_to_its_speaker():
    phrase = f"chief-cleared at {HEAD_1650}"
    assert cm.evidence_comments([_c(1, "claude[bot]", phrase)], HEAD_1650, OWNER, False)["chief_cleared"] is True
    assert cm.evidence_comments([_c(1, OWNER, phrase)], HEAD_1650, OWNER, False)["chief_cleared"] is True
    for c in (_c(1, "github-actions[bot]", phrase), _c(1, "claude[bot]", f"chief-cleared at {'d' * 40}"),
              _c(1, "stranger", phrase)):
        assert cm.evidence_comments([c], HEAD_1650, OWNER, False)["chief_cleared"] is False


def test_merged_automatically_counts_only_from_the_bot_and_only_on_a_merged_pr():
    line = "Merged automatically: `pr-gates` green on `x`"
    bot = [_c(1, "github-actions[bot]", line)]
    assert cm.evidence_comments(bot, HEAD_1650, OWNER, True)["merge_via"] == "agent-merge"
    assert cm.evidence_comments(bot, HEAD_1650, OWNER, False)["merge_via"] is None
    for who in (OWNER, "claude[bot]", "stranger"):
        assert cm.evidence_comments([_c(1, who, line)], HEAD_1650, OWNER, True)["merge_via"] is None


def test_hostile_comment_shapes_do_not_raise():
    junk = [None, 5, "x", {}, {"body": 5}, {"body": "QA: PASS", "user": None}, {"body": "x", "user": {"login": 5}}]
    assert cm.evidence_comments(junk, HEAD_1650, OWNER, True) == {
        **NONE_QA, "merge_via": None, "chief_cleared": False}


# --------------------------------------------------------------------------- #
# evidence_verify
# --------------------------------------------------------------------------- #

def _v(id=1, sha=MERGE_1650, event="workflow_dispatch", status="completed", conclusion="success",
       at="2026-12-02T06:12:22Z"):
    return {"id": id, "head_sha": sha, "event": event, "status": status, "conclusion": conclusion,
            "updated_at": at}


MERGED = "2026-12-02T06:06:22Z"
NONE_V = dict.fromkeys(cm.VERIFY_GROUP)


def test_a_completed_run_on_the_merge_commit_gives_the_three_keys():
    out = cm.evidence_verify(_fx("verify_runs_3017cfb5.json")["workflow_runs"], MERGE_1650, MERGED, NOW)
    assert out == {"verify_run": 46822058320, "verify_conclusion": "success", "verify_at": "2026-12-02T06:12:22Z"}


def test_a_green_run_beats_a_newer_red_one_and_push_counts_like_dispatch():
    runs = [_v(1, event="push"), _v(2, conclusion="failure")]
    assert cm.evidence_verify(runs, MERGE_1650, MERGED, NOW)["verify_run"] == 1


def test_with_no_green_run_the_newest_completed_one_is_recorded():
    runs = [_v(1, conclusion="failure"), _v(2, conclusion="cancelled")]
    out = cm.evidence_verify(runs, MERGE_1650, MERGED, NOW)
    assert (out["verify_run"], out["verify_conclusion"]) == (2, "cancelled")


@pytest.mark.parametrize("runs", [
    [_v(sha="d" * 40)],                      # a run on another commit
    [_v(event="schedule")],                  # not a post-merge run
    [_v(event="pull_request")],
])
def test_a_run_that_is_not_on_the_merge_commit_after_a_merge_is_not_a_reading(runs):
    assert cm.evidence_verify(runs, MERGE_1650, MERGED, NOW) == {}                       # inside the grace
    late = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    assert cm.evidence_verify(runs, MERGE_1650, MERGED, late) == NONE_V                  # past it


def test_a_run_still_going_is_not_yet_a_reading():
    assert cm.evidence_verify([_v(status="in_progress", conclusion=None)], MERGE_1650, MERGED, NOW) == {}
    mixed = [_v(1, conclusion="failure"), _v(2, status="queued", conclusion=None)]
    assert cm.evidence_verify(mixed, MERGE_1650, MERGED, NOW) == {}
    # even long after the grace: a pending run is pending, not "none on record"
    late = datetime(2026, 12, 9, 12, 0, tzinfo=timezone.utc)
    assert cm.evidence_verify([_v(status="in_progress", conclusion=None)], MERGE_1650, MERGED, late) == {}


def test_no_run_is_null_only_after_the_24_hour_grace():
    edge = datetime(2026, 12, 3, 6, 6, 22, tzinfo=timezone.utc)
    assert cm.evidence_verify([], MERGE_1650, MERGED, edge) == {}                         # exactly 24 h
    assert cm.evidence_verify([], MERGE_1650, MERGED, edge + timedelta(seconds=1)) == NONE_V


def test_an_unmerged_pr_has_nothing_to_verify():
    assert cm.evidence_verify([], None, None, NOW) == NONE_V


def test_a_run_with_a_malformed_field_is_not_written():
    assert cm.evidence_verify([_v(conclusion="SUCCESS!")], MERGE_1650, MERGED, NOW) == {}
    assert cm.evidence_verify([_v(at="soon")], MERGE_1650, MERGED, NOW) == {}


# --------------------------------------------------------------------------- #
# read_evidence and add_evidence
# --------------------------------------------------------------------------- #

ALL = set(cm.EVIDENCE_FIELDS)


def test_an_open_pr_writes_nothing_and_asks_nothing_else():
    src = Fake(pulls(state="open", merged_at=None, merged=False))
    assert cm.read_evidence(src, 1650, OWNER, NOW, ALL) == {}
    assert src.calls == ["pulls/1650"]


def test_a_closed_unmerged_pr_is_nulls_and_makes_no_verify_request():
    src = Fake({**world_1650(), **pulls(merged_at=None, merged=False, merged_by=None)})
    out = cm.read_evidence(src, 1650, OWNER, NOW, ALL)
    assert out["merge_sha"] is None and out["verify_run"] is None and out["merge_via"] is None
    assert out["pr_head_sha"] == HEAD_1650
    assert not any(c.startswith("actions/") for c in src.calls)


def test_a_failed_comment_read_leaves_the_comment_group_absent_never_null():
    src = Fake({**world_1650(), COMMENTS.format(1650): err()})
    out = cm.read_evidence(src, 1650, OWNER, NOW, ALL)
    assert out["merge_sha"] == MERGE_1650                                   # the PR group survived
    assert not any(k in out for k in cm.EVIDENCE_GROUPS["comment"])        # absent, not None
    assert not any(k in out for k in cm.VERIFY_GROUP)


def test_a_failed_pulls_read_returns_nothing():
    assert cm.read_evidence(Fake({"pulls/1650": err()}), 1650, OWNER, NOW, ALL) == {}


def test_a_failed_verify_read_leaves_only_the_verify_group_absent():
    src = Fake({**world_1650(), VERIFY: err(500)})
    out = cm.read_evidence(src, 1650, OWNER, NOW, ALL)
    assert out["qa_verdict_id"] == 7336634559 and not any(k in out for k in cm.VERIFY_GROUP)


def test_a_pending_verify_run_leaves_the_verify_group_absent():
    pending = {"total_count": 1, "workflow_runs": [_v(status="in_progress", conclusion=None)]}
    out = cm.read_evidence(Fake({**world_1650(), VERIFY: pending}), 1650, OWNER, NOW, ALL)
    assert not any(k in out for k in cm.VERIFY_GROUP) and out["merge_sha"] == MERGE_1650


def test_no_run_after_24_hours_is_null_and_no_run_inside_them_is_absent():
    empty = {**world_1650(), VERIFY: {"total_count": 0, "workflow_runs": []}}
    assert not any(k in cm.read_evidence(Fake(empty), 1650, OWNER, NOW, ALL) for k in cm.VERIFY_GROUP)
    late = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    out = cm.read_evidence(Fake(empty), 1650, OWNER, late, ALL)
    assert {k: out[k] for k in cm.VERIFY_GROUP} == NONE_V


def test_only_the_groups_that_are_needed_are_requested():
    src = Fake(world_1650())
    cm.read_evidence(src, 1650, OWNER, NOW, {"verify_run"})
    assert [c.split("?")[0] for c in src.calls] == ["pulls/1650", "actions/workflows/verify-production.yml/runs"]
    src = Fake(world_1650())
    cm.read_evidence(src, 1650, OWNER, NOW, {"chief_cleared"})
    assert [c.split("?")[0] for c in src.calls] == ["pulls/1650", "issues/1650/comments"]


def test_a_non_list_comments_body_is_unread_not_empty():
    out = cm.read_evidence(Fake({**world_1650(), COMMENTS.format(1650): {"message": "x"}}), 1650, OWNER, NOW, ALL)
    assert not any(k in out for k in cm.EVIDENCE_GROUPS["comment"])


def _not_json():
    return json.JSONDecodeError("Expecting property name", "{not json", 1)


def test_a_non_json_pulls_read_returns_nothing_not_a_crash():
    assert cm.read_evidence(Fake({"pulls/1650": _not_json()}), 1650, OWNER, NOW, ALL) == {}


def test_a_non_json_comments_read_leaves_the_comment_group_absent_never_null():
    out = cm.read_evidence(Fake({**world_1650(), COMMENTS.format(1650): _not_json()}), 1650, OWNER, NOW, ALL)
    assert out["merge_sha"] == MERGE_1650
    assert not any(k in out for k in cm.EVIDENCE_GROUPS["comment"])
    assert not any(k in out for k in cm.VERIFY_GROUP)


def test_a_non_json_verify_read_leaves_only_the_verify_group_absent():
    out = cm.read_evidence(Fake({**world_1650(), VERIFY: _not_json()}), 1650, OWNER, NOW, ALL)
    assert out["qa_verdict_id"] == 7336634559 and not any(k in out for k in cm.VERIFY_GROUP)


def test_the_real_gh_source_turns_a_non_json_body_into_an_empty_read(monkeypatch):
    monkeypatch.setattr(cm.GhSource, "_run", lambda self, path, extra: "{not json")
    assert cm.read_evidence(cm.GhSource("o/r"), 1650, OWNER, NOW, ALL) == {}


def test_one_unparseable_pr_does_not_abort_the_collection(monkeypatch):
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 40)
    rows, data = many_prs(3)
    data = {**data, "pulls/2": _not_json()}
    doc, stats = run_collect(Fake(data), rows)
    done = {r["pr"] for r in doc["rows"] if "merge_sha" in r}
    assert done == {1, 3}
    assert not any(k in r for r in doc["rows"] if r["pr"] == 2 for k in cm.EVIDENCE_FIELDS)
    assert cm.validate_loop(doc) == []


def many_prs(n, start=1):
    """n rows on n distinct PRs, merged, newest first by number."""
    rows, data = [], {**_listing()}
    for i in range(n):
        pr = start + i
        rows.append(_row(run=10_000 + pr, pr=pr, started=f"2026-11-{1 + pr % 28:02d}T00:00:{pr % 60:02d}Z"))
        data[f"pulls/{pr}"] = {"state": "closed", "merged_at": MERGED, "merge_commit_sha": f"{pr:040x}",
                               "head": {"sha": f"{pr + 10_000:040x}"}, "merged_by": {"login": "github-actions[bot]"}}
        data[f"issues/{pr}/comments*"] = []
        data["actions/workflows/verify-production.yml/runs?head_sha=" + f"{pr:040x}" + "*"] = {
            "workflow_runs": [_v(pr, sha=f"{pr:040x}")]}
    return rows, data


def test_the_backfill_reads_at_most_the_budget_then_the_rest_then_nothing(monkeypatch):
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 40)
    rows, data = many_prs(60)
    src = Fake(data)
    doc, stats = run_collect(src, rows)
    assert sum(c.startswith("pulls/") for c in src.calls) == 40
    assert stats["evidence_deferred"] == 20
    assert sum(1 for r in doc["rows"] if "merge_sha" in r) == 40
    src2 = Fake(data)
    doc2, stats2 = run_collect(src2, doc["rows"])
    assert sum(c.startswith("pulls/") for c in src2.calls) == 20 and stats2["evidence_deferred"] == 0
    assert all(len(ev(r)) == 13 for r in doc2["rows"])
    src3 = Fake(data)
    doc3, stats3 = run_collect(src3, doc2["rows"])
    assert not any(c.startswith(("pulls/", "issues/", "actions/workflows/verify")) for c in src3.calls)
    assert stats3["evidence"] == 0
    assert cm.validate_loop(doc3) == []


def test_the_newest_prs_are_read_first(monkeypatch):
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 2)
    rows = [_row(1, pr=11, started="2026-11-01T00:00:00Z"), _row(2, pr=12, started="2026-11-20T00:00:00Z"),
            _row(3, pr=13, started="2026-11-10T00:00:00Z")]
    src = Fake({**_listing(), **{f"pulls/{n}": err() for n in (11, 12, 13)}})
    run_collect(src, rows)
    assert [c for c in src.calls if c.startswith("pulls/")] == ["pulls/12", "pulls/13"]


def test_an_unread_pr_is_read_before_a_newer_one_already_touched(monkeypatch):
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 1)
    rows = [_row(1, pr=11, started="2026-11-01T00:00:00Z"),
            _row(2, pr=12, started="2026-11-20T00:00:00Z", pr_head_sha=HEAD_1650)]
    src = Fake({**_listing(), **{f"pulls/{n}": err() for n in (11, 12)}})
    run_collect(src, rows)
    assert [c for c in src.calls if c.startswith("pulls/")] == ["pulls/11"]


def test_unsettled_prs_do_not_starve_the_backfill(monkeypatch):
    # 100 PRs merged an hour ago: verify is inside its grace, so no row ever settles and
    # every one stays "wanted". Newest-first alone re-reads the same 40 forever (#1662).
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 40)
    rows, data = many_prs(100)
    merged = (NOW - timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for k in list(data):
        if k.startswith("pulls/"):
            data[k]["merged_at"] = merged
        elif k.startswith("actions/workflows/verify"):
            data[k] = {"workflow_runs": []}
    untouched = lambda rs: sum(1 for r in rs if not any(k in r for k in cm.EVIDENCE_FIELDS))  # noqa: E731
    seen = []
    for _ in range(3):
        doc, _stats = run_collect(Fake(data), rows)
        rows = doc["rows"]
        seen.append(untouched(rows))
    assert seen == [60, 20, 0]
    group = cm.EVIDENCE_GROUPS
    assert all(k in r for r in rows for k in (*group["pr"], *group["comment"]))
    assert not any(k in r for r in rows for k in cm.VERIFY_GROUP)
    assert cm.validate_loop(doc) == []


def _open_rows(prs, data):
    """Rows on `prs` that are still open and newer than anything many_prs makes."""
    rows = []
    for pr in prs:
        rows.append(_row(run=10_000 + pr, pr=pr, started=f"2026-11-{20 + pr:02d}T00:00:00Z",
                         pr_merged=False, outcome="pr open", owner_helped=None))
        data[f"pulls/{pr}"] = {"state": "open"}
    return rows


def test_open_prs_do_not_starve_the_backfill(monkeypatch):
    # An open PR reads as nothing and is never "touched", so it sorted FIRST on every
    # collection: budget-many open PRs were re-read forever and the closed ones never were (#1666).
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 3)
    rows, data = many_prs(3)
    rows += _open_rows((4, 5, 6), data)
    src = Fake(data)
    doc, stats = run_collect(src, rows)
    assert sorted(c for c in src.calls if c.startswith("pulls/")) == ["pulls/1", "pulls/2", "pulls/3"]
    by_pr = {r["pr"]: r for r in doc["rows"]}
    assert all(len(ev(by_pr[n])) == 13 for n in (1, 2, 3))
    assert not any(k in by_pr[n] for n in (4, 5, 6) for k in cm.EVIDENCE_FIELDS)
    assert stats["evidence_deferred"] == 3
    src2 = Fake(data)
    doc2, stats2 = run_collect(src2, doc["rows"])
    assert sorted(c for c in src2.calls if c.startswith("pulls/")) == ["pulls/4", "pulls/5", "pulls/6"]
    assert stats2["evidence_deferred"] == 3
    assert cm.validate_loop(doc2) == []


def test_an_open_pr_is_demoted_not_excluded(monkeypatch):
    monkeypatch.setattr(cm, "EVIDENCE_BUDGET", 3)
    rows, data = many_prs(1)
    rows += _open_rows((2,), data)
    src = Fake(data)
    doc, stats = run_collect(src, rows)
    assert sorted(c for c in src.calls if c.startswith("pulls/")) == ["pulls/1", "pulls/2"]
    assert stats["evidence_deferred"] == 1
    assert cm.validate_loop(doc) == []


def test_two_collections_over_the_same_state_are_byte_identical():
    world = {**_listing(), **world_1650()}
    rows = [_row(1001), _row(1002, kind="qa-round", outcome="judged", owner_helped=None)]
    doc1, _ = run_collect(Fake(world), rows)
    doc2, s2 = run_collect(Fake(world), doc1["rows"])
    assert s2["evidence"] == 0
    doc1["generated_at"] = doc2["generated_at"]
    assert cm.dump(doc1) == cm.dump(doc2)


def test_a_frozen_row_with_all_13_keys_costs_no_request():
    full = _row(**dict(zip(cm.EVIDENCE_FIELDS, [
        HEAD_1650, 7, "2026-12-02T06:06:03Z", "claude[bot]", HEAD_1650, MERGE_1650, MERGED,
        "github-actions[bot]", "agent-merge", False, 46822058320, "success", "2026-12-02T06:12:22Z"])))
    assert cm.validate_loop({"generated_at": "x", "rows": [full]}) == []
    src = Fake(_listing())
    doc, stats = run_collect(src, [full])
    assert stats["frozen"] == 0 and stats["evidence"] == 0       # the listing is empty, so no run touched it
    assert src.calls == [c for c in src.calls if c.startswith("actions/workflows/agent-work")]
    assert doc["rows"] == [full]


def test_a_row_with_no_pr_is_never_given_evidence():
    src = Fake(_listing())
    doc, _ = run_collect(src, [_row(pr=None, pr_merged=None, outcome="nothing")])
    assert ev(doc["rows"][0]) == {} and not any(c.startswith("pulls/") for c in src.calls)


def test_a_row_keeps_what_it_has_and_gains_only_what_it_lacked():
    partial = _row(pr_head_sha=HEAD_1650, merge_sha=MERGE_1650, merged_at=MERGED, merged_by="github-actions[bot]")
    doc, _ = run_collect(Fake({**_listing(), **world_1650()}), [partial])
    (row,) = doc["rows"]
    assert len(ev(row)) == 13 and cm.validate_loop(doc) == []
    # the ROW's own key order (`ev()` would re-sort it), so the file's bytes do not depend on
    # which collection filled which key
    assert [k for k in row if k in cm.EVIDENCE_FIELDS] == list(cm.EVIDENCE_FIELDS)


def test_an_existing_value_is_never_overwritten():
    doc, _ = run_collect(Fake({**_listing(), **world_1650()}), [_row(merged_by="keep-me")])
    assert doc["rows"][0]["merged_by"] == "keep-me"


def test_stats_carry_the_two_evidence_counters():
    _, stats = run_collect(Fake(_listing()), [])
    assert stats["evidence"] == 0 and stats["evidence_deferred"] == 0


# --------------------------------------------------------------------------- #
# the budget on /admin/ops: the tabs must not pay for the new keys
# --------------------------------------------------------------------------- #

def test_the_strip_holds_for_every_tab_byte_for_byte(tmp_path, monkeypatch):
    """`EVIDENCE_KEYS` is stripped in `_loop_view`; 3a measured +0 B on the Runs tab. The
    collector can now put ~+298 KB of these keys in the file (measured on the committed
    file with all 515 PR rows filled), so prove the strip for EVERY tab, not only Runs.
    A render may embed a clock, so a tolerance of 64 B is allowed between two requests;
    +298 KB is what this refuses."""
    from fastapi.testclient import TestClient
    from astro_ai import ops_tabs
    from astro_ai.main import app
    from astro_ai.routes import deps
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    committed = ROOT / "measurements"
    doc = json.loads((committed / "loop.json").read_text())
    # The committed file now carries evidence on rows the collector has already filled, so
    # the "plain" side must have the keys removed or the +200 KB precondition below measures
    # only the rows still empty (131 KB at 71b92fe1, red on main). #1675's PR met this.
    for r in doc["rows"]:
        for k in cm.EVIDENCE_FIELDS:
            r.pop(k, None)
    filled = copy.deepcopy(doc)
    full = dict(zip(cm.EVIDENCE_FIELDS, [
        HEAD_1650, 7336634559, "2026-12-02T06:06:03Z", "claude[bot]", HEAD_1650, MERGE_1650, MERGED,
        "github-actions[bot]", "agent-merge", False, 46822058320, "success", "2026-12-02T06:12:22Z"]))
    for r in filled["rows"]:
        if r.get("pr") is not None:
            r.update(full)
    assert (len(json.dumps(filled, indent=2)) - len(json.dumps(doc, indent=2))) > 200_000
    plain_dir, filled_dir = tmp_path / "plain", tmp_path / "filled"
    for d in (plain_dir, filled_dir):
        d.mkdir()
        for f in committed.iterdir():
            if f.is_file() and f.name != "loop.json":
                (d / f.name).write_bytes(f.read_bytes())
    (plain_dir / "loop.json").write_text(json.dumps(doc, indent=2))
    (filled_dir / "loop.json").write_text(json.dumps(filled, indent=2))
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)

    def size(directory: Path, key: str) -> int:
        monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(directory))
        for c in (ops_data._cache, ops_data._app_cache):
            c.clear()
        r = TestClient(app).get(f"/admin/ops?tab={key}", auth=("admin", pw))
        assert r.status_code == 200, (key, r.status_code)
        return len(r.content)

    sizes = {key: (size(plain_dir, key), size(filled_dir, key)) for key, _ in ops_tabs.TABS}
    for c in (ops_data._cache, ops_data._app_cache):
        c.clear()
    assert len(sizes) == len(ops_tabs.TABS) and all(a > 1000 for a, _ in sizes.values()), sizes
    assert all(abs(a - b) <= 64 for a, b in sizes.values()), sizes
