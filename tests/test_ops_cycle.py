"""The Cycle Detail data for /admin/ops/cycle/<run_id> (#1133 slice 3a, `ops_cycle.py`).

Unit tests on hand-written fixtures: no network, no template, no route (those are the later
steps). Every expected word, state and href is WRITTEN OUT BY HAND, never read back from the
module's own tables, so a mutated table or regex is red.

The failure-mode table is plan section 3 of #1133 slice 3: each row is a parametrised case
asserting the state, that nothing raised, and that the value never reached an href.
"""
from __future__ import annotations

import copy
import json
import os
import re
from pathlib import Path
from datetime import datetime, timezone

import pytest

from astro_ai import ops_cycle as C
from astro_ai import ops_data

REPO = "https://github.com/mahAnuj/astro-ai"
NOW = datetime(2026, 11, 28, 12, 0, 0, tzinfo=timezone.utc)
KEYS = {"state", "reason", "run", "run_url", "summary", "human", "events", "undated",
        "undated_text", "handoffs", "evidence", "deployment", "outcome", "related",
        "related_more", "notes"}
SUMMARY_KEYS = {"title", "state", "outcome", "kind", "workflow", "trigger", "conclusion",
                "minutes_text", "started_text", "when", "iso", "attribution"}
FIELD_KEYS = {"key", "label", "kind", "state", "word", "text", "href", "iso"}
EVENT_KEYS = {"stage", "label", "actor", "state", "word", "when", "at_ist", "iso", "href"}

SHA_HEAD = "1234567890abcdef1234567890abcdef12345678"
SHA_MERGE = "fedcba0987654321fedcba0987654321fedcba09"
ABSENT = "missing: not collected for this cycle"
NULL = "missing: none on record"
UNREADABLE = "missing: unreadable value in the file"

#: One well-formed value per evidence key, and a malformed one that is a string containing a
#: unique token (so "it never appears anywhere in the output" is checkable).
VALID = {
    "pr_head_sha": SHA_HEAD, "merge_sha": SHA_MERGE, "merged_at": "2026-11-28T10:25:00Z",
    "merged_by": "github-actions[bot]", "merge_via": "agent-merge", "chief_cleared": True,
    "qa_verdict_sha": SHA_HEAD, "qa_verdict_id": 4400112233, "qa_verdict_at": "2026-11-28T10:20:00Z",
    "qa_verdict_by": "claude[bot]", "verify_run": 46101563120, "verify_conclusion": "success",
    "verify_at": "2026-11-28T10:40:00Z",
}
BAD = {k: f"BADVAL-{k}" for k in VALID}
BAD["chief_cleared"] = "BADVAL-yes"
BAD["qa_verdict_id"] = "4400112233"          # a string is not an id
BAD["verify_run"] = -5
BAD["verify_conclusion"] = "SUCCESS<b>BADVAL"


def _row(run=1001, **kw):
    r = {"run": run, "workflow": "agent-work", "started": "2026-11-28T10:00:00Z",
         "trigger": "schedule", "conclusion": "success", "minutes": 30.0, "issue": 500, "pr": 600,
         "pr_merged": True, "outcome": "shipped", "attribution": "receipt", "kind": "ranked",
         "owner_helped": False}
    r.update(kw)
    return r


def _doc(*rows):
    return {"generated_at": "2026-11-28T09:00:00Z", "rows": list(rows)}


def _build(row=None, rows=None, lessons=None, run=1001):
    return C.build(run, _doc(*(rows if rows is not None else [row or _row()])), lessons, NOW)


def _fields(d) -> dict:
    return {f["key"]: f for s in d["evidence"]["sections"] for f in s["rows"]}


def _flat(d) -> str:
    return json.dumps(d, ensure_ascii=False)


# ------------------------------------------------------------------ run id

@pytest.mark.parametrize("raw,want", [
    ("1", 1), ("46637824384", 46637824384), ("9" * 18, 10**18 - 1),
])
def test_a_well_formed_run_id_parses(raw, want):
    assert C.parse_run_id(raw) == want


@pytest.mark.parametrize("raw", [
    "abc", "0", "-1", "1.5", "+7", "1e3", "", " 7", "7 ", "7\n", "%00", "../x", "1/2",
    "9" * 19, "9" * 40, "١٢", "１２", None, 7, 7.0, ["7"], b"7",
])
def test_a_malformed_run_id_is_none(raw):
    assert C.parse_run_id(raw) is None


# ---------------------------------------------------------- shape, states

def _assert_shape(d):
    assert set(d) == KEYS
    assert set(d["summary"]) == SUMMARY_KEYS
    assert set(d["human"]) == {"state", "word", "text"}
    assert set(d["deployment"]) == {"label", "state", "word", "text"}
    assert {"state", "word", "text", "headline", "href", "iso", "at_ist", "scope"} == set(d["outcome"])
    for e in d["events"] + d["undated"]:
        assert set(e) == EVENT_KEYS
    for s in d["evidence"]["sections"]:
        for f in s["rows"]:
            assert set(f) == FIELD_KEYS


def test_ok_state_has_every_key():
    d = _build()
    assert d["state"] == "ok" and d["reason"] == "" and d["run"] == 1001
    assert d["run_url"] == f"{REPO}/actions/runs/1001"
    _assert_shape(d)


@pytest.mark.parametrize("doc", [None, [], "x", 5, {}, {"rows": None}, {"rows": "x"}, {"rows": {"a": 1}}])
def test_an_unreadable_loop_json_is_unavailable_with_no_row_data(doc):
    d = C.build(1001, doc, None, NOW)
    assert d["state"] == "unavailable"
    assert d["reason"] == "unavailable: loop.json could not be read"
    _assert_shape(d)
    assert d["run"] is None and d["events"] == [] and d["handoffs"] == [] and d["related"] == []
    assert d["evidence"] == {"sections": []}


def test_a_readable_file_without_the_run_is_notfound():
    d = _build(run=424242)
    assert d["state"] == "notfound"
    _assert_shape(d)
    assert d["run"] is None


@pytest.mark.parametrize("run", [None, "1001", 0, -1, True, 1.0, "abc"])
def test_a_run_that_is_not_a_positive_int_is_notfound_not_a_crash(run):
    d = C.build(run, _doc(_row()), None, NOW)
    assert d["state"] == "notfound"


def test_only_agent_work_rows_are_cycles():
    for wf in ("agent-measure", "verify-production", None, 5):
        d = _build(_row(workflow=wf))
        assert d["state"] == "notfound", wf


@pytest.mark.parametrize("bad", [None, 7, "str", [], [1], 1.5, True])
def test_garbage_rows_are_skipped_and_the_page_still_builds(bad):
    d = _build(rows=[bad, _row(), bad])
    assert d["state"] == "ok"
    _assert_shape(d)


def test_a_row_whose_run_is_not_an_int_is_not_a_cycle():
    for run in ("1001", 1001.0, True, None, [1001]):
        assert _build(rows=[_row(run=run)])["state"] == "notfound"


def test_a_duplicate_run_id_shows_the_first_row_and_says_so():
    d = _build(rows=[_row(issue=111), _row(issue=222, pr=None)])
    assert "issue #111" in d["summary"]["title"]
    assert "issue #222" not in _flat(d)
    assert d["notes"] == ["2 rows share this run id; the first is shown."]


def test_no_duplicate_means_no_duplicate_note():
    assert not [n for n in _build()["notes"] if "share this run id" in n]


def test_a_cycle_with_no_pr_says_merge_and_qa_evidence_do_not_apply():
    d = _build(_row(pr=None, pr_merged=None))
    assert any("no PR" in n for n in d["notes"])
    # #1652: and every one of the 13 rows agrees, in its own word. "not collected" would say
    # the collector still owes the cycle a reading.
    fields = [f for sec in d["evidence"]["sections"] for f in sec["rows"]]
    assert len(fields) == 13
    assert {f["kind"] for f in fields} == {"na"}
    assert {f["text"] for f in fields} == {"not applicable: this cycle has no PR"}
    assert {(f["state"], f["word"]) for f in fields} == {("info", "not applicable")}
    assert ABSENT not in _flat(d["evidence"]) and "not collected" not in _flat(d["evidence"])


def test_a_value_found_on_a_row_with_no_pr_is_not_shown():
    d = _build(_row(pr=None, pr_merged=None, **VALID))
    fields = [f for sec in d["evidence"]["sections"] for f in sec["rows"]]
    assert {f["kind"] for f in fields} == {"na"}
    assert SHA_HEAD not in _flat(d["evidence"]) and all(f["href"] == "" for f in fields)


def test_a_pr_cycle_whose_evidence_is_not_collected_yet_still_says_so():
    """na is for a cycle with no PR only: a real PR whose row lacks the keys is a gap."""
    fields = [f for sec in _build(_row())["evidence"]["sections"] for f in sec["rows"]]
    assert {f["kind"] for f in fields} == {"absent"}


def test_the_run_id_digit_rule_is_one_constant_and_the_template_agrees():
    from astro_ai import ops_activity
    assert ops_activity.RUN_ID_DIGITS == 18
    assert C.parse_run_id("9" * 18) == 10**18 - 1 and C.parse_run_id("9" * 19) is None
    html = (Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates"
            / "admin_ops.html").read_text()
    m = re.search(r"\^\[1-9\]\[0-9\]\{0,(\d+)\}\$/\.test\(s\) \? link\(\"/admin/ops/cycle/", html)
    assert m and int(m.group(1)) == ops_activity.RUN_ID_DIGITS - 1


def test_a_19_digit_agent_work_run_is_not_a_cycle_and_annotate_sets_no_cycle_on_it():
    big = 10**18
    rows = [_row(run=big), _row(run=big - 1, started="2026-11-28T09:00:00Z")]
    assert C._is_cycle(rows[0]) is False and C._is_cycle(rows[1]) is True
    assert C.cycle_for_pr(rows) == {600: big - 1}
    out = C.annotate([{"run": big, "workflow": "agent-work"}, {"run": big - 1, "workflow": "agent-work"}],
                     rows, "failed")
    assert [r.get("cycle") for r in out] == [None, big - 1]


def test_last_resort_returns_unavailable_with_every_key(monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("boom")
    monkeypatch.setattr(C, "_summary", boom)
    d = _build()
    assert d["state"] == "unavailable" and d["reason"] == "unavailable: could not be computed"
    _assert_shape(d)


# -------------------------------------------------- summary words and states

@pytest.mark.parametrize("outcome,state,word", [
    ("shipped", "ok", "shipped"), ("pr open", "watch", "PR open"), ("failed", "bad", "failed"),
    ("nothing", "info", "nothing to ship"), ("judged", "info", "judged"),
    ("unknown", "watch", "outcome unknown"),
])
def test_each_known_outcome_has_its_state_and_word(outcome, state, word):
    s = _build(_row(outcome=outcome))["summary"]
    assert s["outcome"] == {"state": state, "word": word}
    assert s["state"] == state


@pytest.mark.parametrize("outcome", ["SHIPPED", "merged", "", None, 5, ["shipped"], {"a": 1}, True])
def test_an_unrecognised_outcome_is_unavailable_and_never_green(outcome):
    s = _build(_row(outcome=outcome))["summary"]
    assert s["outcome"] == {"state": "unavailable", "word": "outcome not recognised"}
    assert s["state"] == "unavailable"


@pytest.mark.parametrize("kind,label", [
    ("issue", "Build cycle"), ("ranked", "Ranked build cycle"), ("qa-round", "QA round"),
    ("fix-pr", "Fix cycle"), ("unknown", "Agent cycle"),
])
def test_each_known_kind_has_its_label(kind, label):
    s = _build(_row(kind=kind))["summary"]
    assert s["kind"] == {"state": "info", "word": label}
    assert s["title"].startswith(label)


@pytest.mark.parametrize("kind", ["wat", "", None, 5, ["issue"], "RANKED"])
def test_an_unrecognised_kind_reads_not_recognised_and_is_not_green(kind):
    s = _build(_row(kind=kind, outcome="shipped"))["summary"]
    assert s["kind"] == {"state": "unavailable", "word": "kind not recognised"}
    assert s["state"] == "unavailable", "a shipped outcome must not paint a cycle of unknown kind green"


def test_summary_title_names_issue_and_pr():
    assert _build(_row(kind="issue"))["summary"]["title"] == "Build cycle on issue #500 and PR #600"


def test_hostile_strings_are_capped_and_stripped_of_controls():
    hostile = "<script>alert(1)</script>\x00\x1b[31m‮" + "x" * 500
    d = _build(_row(trigger=hostile, attribution=hostile, conclusion=hostile))
    s = d["summary"]
    assert len(s["trigger"]) <= 40 and len(s["attribution"]) <= 30
    for v in s.values():
        if isinstance(v, str):
            assert not re.search(r"[\x00-\x08\x0b-\x1f\x7f‮]", v)
    assert s["conclusion"] == "unknown"
    ev = {e["actor"] for e in d["events"]}
    assert all(len(a) <= 40 for a in ev)


@pytest.mark.parametrize("bad", [True, False, "7", 1.5, 0, -3, [7], {"a": 1}, None])
def test_an_issue_or_pr_that_is_not_a_positive_int_is_absent_and_never_linked(bad):
    d = _build(_row(issue=bad, pr=bad, pr_merged=None))
    assert d["summary"]["title"] == "Ranked build cycle"
    assert "/issues/" not in _flat(d) and "/pull/" not in _flat(d)
    assert [h["word"] for h in d["handoffs"]] == ["missing: no issue recorded", "missing: no PR recorded"]
    assert all(h["href"] == "" for h in d["handoffs"])


# ----------------------------------------------------------- the human line

@pytest.mark.parametrize("val,state,word,text", [
    (True, "watch", "a person helped", "a person merged or committed"),
    (False, "info", "loop identities only", "only loop identities"),
    (None, "unavailable", "not recorded", "not recorded"),
    ("true", "unavailable", "not recorded", "not recorded"),
    (1, "unavailable", "not recorded", "not recorded"),
    ([True], "unavailable", "not recorded", "not recorded"),
])
def test_owner_helped_is_its_own_line_in_three_words(val, state, word, text):
    assert _build(_row(owner_helped=val))["human"] == {"state": state, "word": word, "text": text}


def test_a_cycle_a_person_helped_is_never_called_autonomous_anywhere():
    d = _build(_row(owner_helped=True))
    assert "autonom" not in _flat(d).lower()


def test_the_human_line_is_not_part_of_the_outcome_or_the_summary_state():
    a, b = _build(_row(owner_helped=True)), _build(_row(owner_helped=False))
    assert a["summary"] == b["summary"]


# ------------------------------------------------------------------- events

def test_events_are_chronological_with_actor_and_timestamp():
    r = _row(**VALID)
    qa = _row(run=2002, kind="qa-round", outcome="judged", started="2026-11-28T10:10:00Z", issue=None)
    d = _build(rows=[r, qa])
    # started 10:00, QA round 10:10, QA verdict 10:20, merged 10:25, ended 10:30, verify 10:40Z
    assert [e["stage"] for e in d["events"]] == ["started", "qa-round", "qa-verdict", "merged", "ended", "verified"]
    assert [e["iso"] for e in d["events"]] == [
        "2026-11-28T10:00:00Z", "2026-11-28T10:10:00Z", "2026-11-28T10:20:00Z",
        "2026-11-28T10:25:00Z", "2026-11-28T10:30:00Z", "2026-11-28T10:40:00Z"]
    assert [e["actor"] for e in d["events"]] == [
        "schedule", "agent-work", "claude[bot]", "github-actions[bot]", "agent-work", "verify-production"]
    assert [e["at_ist"] for e in d["events"]] == [
        "28 Nov 15:30", "28 Nov 15:40", "28 Nov 15:50", "28 Nov 15:55", "28 Nov 16:00", "28 Nov 16:10"]
    assert d["events"][1]["href"] == "/admin/ops/cycle/2002"
    assert d["undated"] == [] and d["undated_text"] == ""


def test_events_given_out_of_order_are_sorted_not_kept_in_file_order():
    r = _row(merged_at="2026-11-28T09:00:00Z", merged_by="mahAnuj")
    d = _build(r)
    assert [e["stage"] for e in d["events"]] == ["merged", "started", "ended"]


def test_equal_times_keep_the_stage_order():
    r = _row(minutes=0, qa_verdict_at="2026-11-28T10:00:00Z", merged_at="2026-11-28T10:00:00Z",
             verify_at="2026-11-28T10:00:00Z")
    assert [e["stage"] for e in _build(r)["events"]] == ["started", "ended", "qa-verdict", "merged", "verified"]


@pytest.mark.parametrize("started", [None, 123, "", "yesterday", "2026-11-28", ["x"], {"a": 1}, True])
def test_an_unreadable_start_is_listed_as_no_readable_time_never_placed_by_guess(started):
    d = _build(_row(started=started))
    assert d["events"] == []
    assert [e["stage"] for e in d["undated"]] == ["started"]
    assert d["undated"][0]["iso"] == "" and d["undated"][0]["at_ist"] == ""
    assert d["undated_text"] == "1 event: no readable time"
    assert d["summary"]["started_text"] == "no readable time"


def test_an_undated_event_never_sits_among_the_dated_ones():
    qa = _row(run=2002, kind="qa-round", outcome="judged", started="garbage", issue=None)
    d = _build(rows=[_row(), qa])
    assert [e["stage"] for e in d["events"]] == ["started", "ended"]
    assert [e["stage"] for e in d["undated"]] == ["qa-round"]


def test_a_run_end_is_start_plus_minutes():
    d = _build(_row(minutes=90.4))
    end = [e for e in d["events"] if e["stage"] == "ended"][0]
    assert end["iso"] == "2026-11-28T11:30:24Z"
    assert d["summary"]["minutes_text"] == "90 min"


@pytest.mark.parametrize("m", [-1, float("nan"), float("inf"), True, "5", None, [5], {"a": 1}])
def test_unusable_minutes_means_no_end_event_and_not_recorded(m):
    d = _build(_row(minutes=m))
    assert [e["stage"] for e in d["events"]] == ["started"]
    assert d["summary"]["minutes_text"] == "not recorded"


def test_qa_round_events_are_capped():
    qas = [_row(run=3000 + i, kind="qa-round", outcome="judged", issue=None,
                started=f"2026-11-28T10:{i:02d}:00Z") for i in range(12)]
    d = _build(rows=[_row(), *qas])
    assert len([e for e in d["events"] if e["stage"] == "qa-round"]) == 5
    assert len([h for h in d["handoffs"] if h["consumer"].startswith("QA round")]) == 5


def test_a_qa_round_on_another_pr_is_not_a_sibling():
    other = _row(run=2002, kind="qa-round", outcome="judged", pr=999, issue=None)
    d = _build(rows=[_row(), other])
    assert [e["stage"] for e in d["events"]] == ["started", "ended"]


# ---------------------------------------------------------------- handoffs

def test_handoffs_name_producer_consumer_and_link_the_artefact():
    qa = _row(run=2002, kind="qa-round", outcome="judged", issue=None, started="2026-11-28T10:10:00Z")
    d = _build(rows=[_row(), qa])
    assert d["handoffs"] == [
        {"producer": "issue #500", "consumer": "run 1001", "artefact": "issue #500",
         "href": f"{REPO}/issues/500", "state": "info", "word": "handed over"},
        {"producer": "run 1001", "consumer": "PR #600", "artefact": "PR #600",
         "href": f"{REPO}/pull/600", "state": "ok", "word": "merged"},
        {"producer": "PR #600", "consumer": "QA round, run 2002", "artefact": "run 2002",
         "href": "/admin/ops/cycle/2002", "state": "info", "word": "judged"},
    ]


@pytest.mark.parametrize("merged,state,word", [
    (True, "ok", "merged"), (False, "watch", "not merged"),
    (None, "unavailable", "merge state not recorded"), ("yes", "unavailable", "merge state not recorded"),
])
def test_the_pr_handoff_never_reads_merged_without_a_true(merged, state, word):
    h = _build(_row(pr_merged=merged))["handoffs"][1]
    assert (h["state"], h["word"]) == (state, word)


# ----------------------------------------------------------------- evidence

def test_the_sections_cover_exactly_the_evidence_keys():
    assert {k for _, fields in C.SECTIONS for k, _l, _c in fields} == set(ops_data.EVIDENCE_KEYS)
    assert set(ops_data.EVIDENCE_KEYS) == set(VALID)


@pytest.mark.parametrize("state", ["absent", "null", "unreadable", "value"])
@pytest.mark.parametrize("key", sorted(VALID))
def test_every_evidence_key_is_present_in_every_state_with_its_own_word(key, state):
    row = _row()
    if state == "null":
        row[key] = None
    elif state == "unreadable":
        row[key] = BAD[key]
    elif state == "value":
        row[key] = VALID[key]
    d = _build(row)
    fields = _fields(d)
    assert set(fields) == set(VALID), "every evidence key renders in every state"
    f = fields[key]
    assert set(f) == FIELD_KEYS and f["key"] == key and f["kind"] == state
    if state == "absent":
        assert (f["state"], f["word"], f["text"]) == ("unavailable", "missing", ABSENT)
    elif state == "null":
        assert (f["state"], f["word"], f["text"]) == ("unavailable", "missing", NULL)
    elif state == "unreadable":
        assert (f["state"], f["word"], f["text"]) == ("unavailable", "missing", UNREADABLE)
        assert f["href"] == ""
        assert "BADVAL" not in _flat(d) and "-5" not in f["text"], "an unreadable value is never shown"
    else:
        assert (f["state"], f["word"]) == ("ok", "recorded")
        assert not f["text"].startswith("missing")


def test_the_three_missing_words_are_pairwise_distinct():
    assert len({ABSENT, NULL, UNREADABLE}) == 3
    row = _row(pr_head_sha=None, merge_sha=BAD["merge_sha"])
    f = _fields(_build(row))
    assert len({f["qa_verdict_sha"]["text"], f["pr_head_sha"]["text"], f["merge_sha"]["text"]}) == 3


def test_a_row_with_no_evidence_says_missing_everywhere_and_shows_no_sha():
    d = _build(_row())
    fields = _fields(d)
    assert {f["kind"] for f in fields.values()} == {"absent"}
    assert {f["text"] for f in fields.values()} == {ABSENT}
    assert all(f["href"] == "" for f in fields.values())
    assert not re.search(r"[0-9a-f]{40}", _flat(d))
    assert "missing" in _flat(d)
    assert [e["stage"] for e in d["events"]] == ["started", "ended"], "no evidence time becomes an event"


def test_a_row_with_every_evidence_field_renders_the_shas_as_commit_links():
    d = _build(_row(**VALID))
    f = _fields(d)
    assert f["qa_verdict_sha"]["text"] == SHA_HEAD[:12]
    assert f["qa_verdict_sha"]["href"] == f"{REPO}/commit/{SHA_HEAD}"
    assert f["pr_head_sha"]["href"] == f"{REPO}/commit/{SHA_HEAD}"
    assert f["merge_sha"]["text"] == SHA_MERGE[:12]
    assert f["merge_sha"]["href"] == f"{REPO}/commit/{SHA_MERGE}"
    assert f["qa_verdict_id"]["href"] == f"{REPO}/pull/600#issuecomment-4400112233"
    assert f["verify_run"]["href"] == f"{REPO}/actions/runs/46101563120"
    assert f["merged_by"]["text"] == "github-actions[bot]" and f["merged_by"]["href"] == ""
    assert f["qa_verdict_by"]["href"] == "", "logins are text, never links"
    assert f["merge_via"]["text"] == "agent-merge"
    assert f["chief_cleared"]["text"] == "cleared, bound to the head commit"
    assert f["verify_conclusion"]["text"] == "success"
    assert f["merged_at"]["text"] == "28 Nov 15:55 IST" and f["merged_at"]["iso"] == "2026-11-28T10:25:00Z"


def test_chief_cleared_false_is_a_value_not_a_missing():
    f = _fields(_build(_row(chief_cleared=False)))["chief_cleared"]
    assert (f["kind"], f["text"]) == ("value", "no clearance evidence found")


@pytest.mark.parametrize("bad", [
    SHA_HEAD.upper(), SHA_HEAD[:39], SHA_HEAD + "a", "g" * 40, "../../etc/passwd",
    SHA_HEAD + "\n", " " + SHA_HEAD, "javascript:alert(1)", {"sha": SHA_HEAD}, [SHA_HEAD], 12345, True, "",
])
@pytest.mark.parametrize("key", ["pr_head_sha", "merge_sha", "qa_verdict_sha"])
def test_a_sha_that_is_not_forty_lowercase_hex_is_never_shown_or_linked(key, bad):
    d = _build(_row(**{key: bad}))
    f = _fields(d)[key]
    assert (f["kind"], f["text"], f["href"]) == ("unreadable", UNREADABLE, "")
    assert "/commit/" not in _flat(d)
    if isinstance(bad, str) and bad.strip():
        assert bad not in _flat(d)


@pytest.mark.parametrize("bad", [
    "", "a" * 40, "-bad name", "evil/../x", "bot[bot", "x[bot][bot]", "name<script>", "a b",
    "café", "a\n", 5, ["x"], True,
])
@pytest.mark.parametrize("key", ["merged_by", "qa_verdict_by"])
def test_a_login_outside_githubs_alphabet_is_never_shown(key, bad):
    d = _build(_row(**{key: bad}))
    f = _fields(d)[key]
    assert (f["kind"], f["text"], f["href"]) == ("unreadable", UNREADABLE, "")
    if isinstance(bad, str) and bad.strip():
        assert bad not in _flat(d)


@pytest.mark.parametrize("ok", ["claude[bot]", "mahAnuj", "github-actions[bot]", "a", "a" * 39])
def test_a_well_formed_login_reads_as_a_value(ok):
    assert _fields(_build(_row(merged_by=ok)))["merged_by"]["text"] == ok


def test_an_unreadable_evidence_time_is_not_an_event():
    d = _build(_row(merged_at="BADVAL-time", qa_verdict_at=12345, verify_at="2026-13-45T00:00:00Z"))
    assert [e["stage"] for e in d["events"]] == ["started", "ended"]


def test_the_verify_event_carries_its_own_conclusion():
    d = _build(_row(verify_at="2026-11-28T10:40:00Z", verify_conclusion="failure"))
    e = [e for e in d["events"] if e["stage"] == "verified"][0]
    assert (e["state"], e["word"]) == ("bad", "failure")


def test_deployment_is_always_a_labelled_missing_row_apart_from_verification():
    for row in (_row(), _row(**VALID)):
        d = _build(row)
        assert d["deployment"] == {"label": "Deployment", "state": "unavailable", "word": "missing",
                                   "text": "Deployment: not recorded per cycle (slice 4)"}
        titles = [s["title"] for s in d["evidence"]["sections"]]
        assert titles == ["QA binding", "Merge", "Verification"]


# ------------------------------------------------------------------ outcome

LESSONS = {"outcomes": [
    {"number": 500, "verdict": "HIT", "headline": "Bar met",
     "at": "2026-11-20T01:00:00Z", "url": f"{REPO}/issues/500#issuecomment-123"},
    {"number": 501, "verdict": "WAT", "headline": "x", "at": "2026-11-20T01:00:00Z",
     "url": f"{REPO}/issues/501#issuecomment-124"},
    {"number": 502, "verdict": "MISS", "headline": "y", "at": "2026-11-20T01:00:00Z",
     "url": "https://evil.example/issues/502#issuecomment-1"},
    {"number": 503, "verdict": "PENDING", "headline": "z", "at": "nope",
     "url": f"{REPO}/issues/999#issuecomment-5"},
]}


@pytest.mark.parametrize("lessons", [None, {}, [], "x", 5, {"outcomes": None}, {"outcomes": "x"}, {"outcomes": {}}])
def test_an_unreadable_lessons_file_reads_not_read(lessons):
    o = _build(lessons=lessons)["outcome"]
    assert (o["state"], o["word"], o["text"]) == ("unavailable", "not read", "outcome measurement: not read")


def test_no_verdict_yet_is_a_different_word_from_not_read():
    o = _build(_row(issue=777), lessons=LESSONS)["outcome"]
    assert (o["state"], o["word"]) == ("info", "no verdict yet")
    assert o["text"] == "no analyst verdict on record for #777 yet"
    assert o["text"] != _build(lessons=None)["outcome"]["text"]


def test_an_empty_outcomes_list_is_read_with_no_verdict_not_unread():
    o = _build(lessons={"outcomes": []})["outcome"]
    assert o["word"] == "no verdict yet"


def test_a_cycle_with_no_issue_has_no_verdict_to_look_up():
    o = _build(_row(issue=None), lessons=LESSONS)["outcome"]
    assert o["word"] == "no issue" and o["state"] == "info"


def test_a_known_verdict_shows_its_headline_time_and_comment_link():
    o = _build(lessons=LESSONS)["outcome"]
    assert (o["state"], o["word"]) == ("ok", "hit")
    assert o["text"] == "analyst verdict for #500: hit"
    assert o["headline"] == "Bar met"
    assert o["href"] == f"{REPO}/issues/500#issuecomment-123"
    assert o["at_ist"] == "20 Nov 06:30 IST" and o["iso"] == "2026-11-20T01:00:00Z"
    assert o["scope"] == "an analyst verdict is per issue, not per cycle"


def test_met_reads_ok_and_a_qualified_met_reads_watch_not_ok():
    """#2017: the collector now emits MET and MET_QUALIFIED; an unlisted key reads
    "not recognised". A qualified MET (#528: thesis NOT met) is never green."""
    lessons = {"outcomes": [
        {"number": 600, "verdict": "MET", "headline": "MET", "at": "2026-11-20T01:00:00Z",
         "url": f"{REPO}/issues/600#issuecomment-1"},
        {"number": 601, "verdict": "MET_QUALIFIED", "headline": "MET ... NOT met",
         "at": "2026-11-20T01:00:00Z", "url": f"{REPO}/issues/601#issuecomment-2"}]}
    met = _build(_row(issue=600), lessons=lessons)["outcome"]
    qualified = _build(_row(issue=601), lessons=lessons)["outcome"]
    assert (met["state"], met["word"]) == ("ok", "met")
    assert (qualified["state"], qualified["word"]) == ("watch", "met_qualified")


def test_an_unknown_verdict_is_text_only_and_not_green():
    o = _build(_row(issue=501), lessons=LESSONS)["outcome"]
    assert (o["state"], o["word"]) == ("unavailable", "not recognised")
    assert "wat" not in o["text"].lower()


def test_a_lessons_url_that_is_not_this_repos_comment_for_this_issue_is_not_linked():
    off_host = _build(_row(issue=502), lessons=LESSONS)["outcome"]
    other_issue = _build(_row(issue=503), lessons=LESSONS)["outcome"]
    assert off_host["state"] == "bad" and off_host["href"] == ""
    assert other_issue["href"] == "" and other_issue["iso"] == ""


def test_the_outcome_is_not_the_deployment_or_verification():
    d = _build(lessons=LESSONS)
    assert d["deployment"]["word"] == "missing", "a HIT verdict does not make deployment known"


# ------------------------------------------------------------------ related

def test_related_cycles_are_capped_newest_first_and_the_overflow_counted():
    others = [_row(run=10 + i, issue=500, pr=None, outcome="nothing", kind="issue",
                   started=f"2026-11-28T09:{i:02d}:00Z") for i in range(14)]
    undated = _row(run=99, issue=500, pr=None, started="garbage")
    d = _build(rows=[_row(), *others, undated])
    assert [r["run"] for r in d["related"]] == [23, 22, 21, 20, 19, 18, 17, 16, 15, 14]
    assert d["related_more"] == 5
    assert d["related"][0] == {
        "run": 23, "href": "/admin/ops/cycle/23", "why": "same issue", "title": "Build cycle",
        "state": "info", "word": "nothing to ship", "when": "2h ago", "at_ist": "28 Nov 14:43",
        "iso": "2026-11-28T09:13:00Z"}


def test_an_undated_sibling_is_last_and_says_so():
    a = _row(run=11, issue=500, pr=None, started="2026-11-28T09:00:00Z")
    b = _row(run=12, issue=500, pr=None, started="garbage")
    d = _build(rows=[_row(), b, a])
    assert [r["run"] for r in d["related"]] == [11, 12]
    assert d["related"][1]["when"] == "no readable time" and d["related"][1]["iso"] == ""
    assert d["related_more"] == 0


def test_siblings_share_a_pr_or_an_issue_and_never_include_this_cycle():
    same_pr = _row(run=11, issue=None, pr=600)
    same_issue = _row(run=12, issue=500, pr=None)
    neither = _row(run=13, issue=1, pr=2)
    d = _build(rows=[_row(), same_pr, same_issue, neither])
    assert sorted((r["run"], r["why"]) for r in d["related"]) == [(11, "same PR"), (12, "same issue")]


def test_a_sibling_with_an_unknown_kind_or_outcome_is_not_recognised_not_green():
    odd = _row(run=11, kind="wat", outcome="wat")
    r = _build(rows=[_row(), odd])["related"][0]
    assert (r["title"], r["state"], r["word"]) == ("kind not recognised", "unavailable", "outcome not recognised")


# --------------------------------------------------- cycle_for_pr, annotate

def test_cycle_for_pr_picks_the_earliest_started_non_qa_row():
    rows = [
        _row(run=3, pr=600, started="2026-11-28T10:00:00Z"),
        _row(run=1, pr=600, started="2026-11-28T08:00:00Z"),
        _row(run=2, pr=600, started="2026-11-28T07:00:00Z", kind="qa-round"),
        _row(run=4, pr=600, started="garbage"),
        _row(run=5, pr=601, started="2026-11-28T08:00:00Z", workflow="agent-measure"),
        _row(run=6, pr=None), "junk", None,
    ]
    assert C.cycle_for_pr(rows) == {600: 1}


@pytest.mark.parametrize("rows", [None, {}, "x", 5, []])
def test_cycle_for_pr_on_a_non_list_is_empty(rows):
    assert C.cycle_for_pr(rows) == {}


def test_annotate_shipped_returns_copies_and_never_touches_the_live_rows():
    loop = [_row(run=1, pr=600)]
    live = [{"pr": 600, "title": "t"}, {"pr": 999}, "junk", None]
    before = copy.deepcopy(live)
    out = C.annotate(live, loop, "shipped")
    assert live == before, "the shared live rows are not mutated"
    assert all(o is not r for o, r in zip(out, live[:2]))
    assert out == [{"pr": 600, "title": "t", "cycle": 1}, {"pr": 999}]
    assert "cycle" not in live[0]


def test_annotate_failed_links_only_a_run_that_is_an_agent_work_row():
    loop = [_row(run=1), _row(run=2, workflow="agent-measure")]
    live = [{"run": 1, "workflow": "agent-work"}, {"run": 2, "workflow": "agent-measure"},
            {"run": 3}, {"run": "1"}, {"run": True}]
    out = C.annotate(live, loop, "failed")
    assert out[0] == {"run": 1, "workflow": "agent-work", "cycle": 1}
    assert all("cycle" not in o for o in out[1:])
    assert all("cycle" not in r for r in live)


@pytest.mark.parametrize("kind", ["shipped", "failed"])
@pytest.mark.parametrize("rows,loop", [(None, []), ("x", []), ([{"pr": 1}], None), ([{"pr": 1}], "x")])
def test_annotate_never_raises_on_non_lists(kind, rows, loop):
    assert isinstance(C.annotate(rows, loop, kind), list)


# -------------------------------------------------------------- never raises

WEIRD = [None, True, -1, 0, 1.5, float("nan"), "", "x" * 1000, [], [1], {}, {"a": 1}, "<script>"]


@pytest.mark.parametrize("v", WEIRD)
def test_no_field_value_can_make_build_raise(v):
    row = {"run": 1001, "workflow": "agent-work", **{k: v for k in
           ("started", "trigger", "conclusion", "minutes", "issue", "pr", "pr_merged", "outcome",
            "attribution", "kind", "owner_helped", *VALID)}}
    d = C.build(1001, _doc(row, {"run": 1002, "workflow": "agent-work", "pr": v, "issue": v,
                                  "started": v, "kind": v, "outcome": v}), {"outcomes": [v, {"number": v}]}, v)
    assert d["state"] == "ok", "a hostile value costs a field, never the page (not the last-resort path)"
    _assert_shape(d)


@pytest.mark.parametrize("now", [None, "x", 5, [], datetime(2026, 1, 1)])
def test_a_bad_now_is_tolerated(now):
    assert C.build(1001, _doc(_row()), None, now)["state"] == "ok"


# ------------------------------------------------- the Runs strip (3b budget)

def _evidence_row(**kw):
    return _row(**VALID, **kw)


def test_loop_view_rows_carry_no_evidence_keys_and_keep_the_rest():
    doc = _doc(_evidence_row(), _row(run=1002))
    before = copy.deepcopy(doc)
    v = ops_data._loop_view(doc, "2026-11-28")
    assert doc == before, "the strip never edits the parsed file in place"
    for r in v["rows"]:
        assert not (set(r) & set(ops_data.EVIDENCE_KEYS))
    first = v["rows"][0]
    assert (first["run"], first["pr"], first["issue"], first["outcome"]) == (1001, 600, 500, "shipped")
    assert first["date_ist"] == "2026-11-28" and first["time_ist"] == "15:30"


def test_loop_view_today_rows_are_stripped_too():
    v = ops_data._loop_view(_doc(_evidence_row()), "2026-11-28")
    assert v["today"] and not (set(v["today"][0]) & set(ops_data.EVIDENCE_KEYS))
    assert not (set(v["today_shipped"][0]) & set(ops_data.EVIDENCE_KEYS))


@pytest.fixture
def _offline(monkeypatch):
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    ops_data._app_cache.clear()
    yield
    ops_data._app_cache.clear()


def _runs_page(monkeypatch, rows):
    from fastapi.testclient import TestClient
    from astro_ai.main import app
    from astro_ai.routes import deps
    files = {"loop.json": {"generated_at": "2026-11-28T09:00:00Z", "rows": rows}}
    monkeypatch.setattr(ops_data, "_fetch", lambda name: files.get(name))
    ops_data._app_cache.clear()
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    return TestClient(app).get("/admin/ops?tab=runs", auth=("admin", pw))


def test_runs_page_bytes_do_not_grow_when_rows_carry_evidence(monkeypatch, _offline):
    plain = [_row(run=1000 + i, pr=600 + i) for i in range(40)]
    rich = [dict(r, **VALID) for r in plain]
    a = _runs_page(monkeypatch, plain)
    b = _runs_page(monkeypatch, rich)
    assert a.status_code == b.status_code == 200
    assert len(a.content) == len(b.content), "evidence fields must not reach the Runs blob"
    assert SHA_MERGE not in b.text and "46101563120" not in b.text
