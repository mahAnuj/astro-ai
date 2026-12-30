"""scripts/file_ops_findings.py -- the carrier the ops detector never had.

Owner, 2026-11-03: "the agent monitoring the ops dashboard should look at these
data to take action and finetune". The detector existed; nothing ran it. These
tests drive the carrier against an in-memory GitHub so its anti-noise rules --
one issue per kind, comment only on change, one 'cleared' note -- are proven."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("file_ops_findings", ROOT / "scripts" / "file_ops_findings.py")
fo = importlib.util.module_from_spec(_spec)
sys.modules["file_ops_findings"] = fo
_spec.loader.exec_module(fo)

REPO = "o/r"


class FakeGh:
    def __init__(self):
        self.issues: dict[int, dict] = {}
        self.n = 700
        self.at: dict = {}          # (issue, comment index) -> created_at
        self.closed: dict = {}

    def __call__(self, args):
        if args[:3] == ["api", "-X", "POST"] and args[3].endswith("/issues"):
            self.n += 1
            title = args[5][len("title="):]
            body = args[7][len("body="):]
            labels = [a[len("labels[]="):] for a in args if a.startswith("labels[]=")]
            self.issues[self.n] = {"title": title, "body": body, "by": fo.WRITER, "comments": [],
                                   "labels": labels}
            return "{}"
        if args[:3] == ["api", "-X", "POST"] and args[3].endswith("/labels"):
            n = int(args[3].split("/issues/")[1].split("/")[0])
            for a in args:
                if a.startswith("labels[]=") and a[9:] not in self.issues[n]["labels"]:
                    self.issues[n]["labels"].append(a[9:])
            return "{}"
        if args[:3] == ["api", "-X", "DELETE"] and "/labels/" in args[3]:
            n = int(args[3].split("/issues/")[1].split("/")[0])
            name = args[3].rsplit("/", 1)[1]
            if name not in self.issues[n]["labels"]:
                raise RuntimeError("404")
            self.issues[n]["labels"].remove(name)
            return "{}"
        # Comments go through scripts/outbox.py (#1188), on the same REST endpoint as
        # before; `--jq .id` returns the new comment's id.
        if args[:3] == ["api", "-X", "POST"] and args[3].endswith("/comments"):
            n = int(args[3].split("/issues/")[1].split("/")[0])
            self.issues[n]["comments"].append(args[5][len("body="):])
            return str(n * 1000 + len(self.issues[n]["comments"]))
        if args[:2] == ["api", "--paginate"] and "/comments?since=" in args[2]:
            n = int(args[2].split("/issues/")[1].split("/")[0])
            # Stamped long ago, so the outbox's 24h cap never binds across these
            # simulated runs; `dedupe: last` does not read the clock at all.
            return "\n".join(json.dumps({"id": n * 1000 + k + 1, "created_at": "2020-01-01T00:00:00Z",
                                         "user": {"login": self.issues[n]["by"]}, "body": b})
                             for k, b in enumerate(self.issues[n]["comments"]))
        if args[:2] == ["api", "--paginate"] and "state=all" in args[2]:
            return "\n".join(json.dumps({"number": k, "state": "open", "created_at": "2020-01-01T00:00:00Z",
                                         "user": {"login": v["by"]}, "body": v["body"]})
                             for k, v in self.issues.items())
        if args[:2] == ["api", "--paginate"] and "/comments" in args[2]:
            n = int(args[2].split("/issues/")[1].split("/")[0])
            if "created_at" in args[-1]:          # quiet_since(): one JSON object a line
                return "\n".join(json.dumps({"created_at": self.at.get((n, k), "2026-12-01T00:00:00Z"), "body": b})
                                 for k, b in enumerate(self.issues[n]["comments"]))
            return "\n".join(self.issues[n]["comments"])
        if args[:2] == ["api", "--paginate"] and "/issues?" in args[2]:
            # The API's own `creator=` filter, honoured as GitHub does: drop it
            # from the URL and every author's issue comes back.
            m = re.search(r"[?&]creator=([^&]+)", args[2])
            return "\n".join(json.dumps({"number": k, "body": v["body"], "labels": v["labels"],
                                         "created_at": v.get("created_at", "")})
                             for k, v in self.issues.items() if m is None or v["by"] == m.group(1))
        if args[:3] == ["api", "-X", "PATCH"]:
            n = int(args[3].rsplit("/", 1)[1])
            self.closed[n] = args
            return "{}"
        raise AssertionError(args)


def F(kind="claude-quota", level="amber", title="Claude weekly quota 90% used", detail="levers"):
    return {"kind": kind, "level": level, "title": title, "detail": detail, "where": "/admin/ops"}


def test_a_new_finding_files_ONE_issue_with_its_marker():
    gh = FakeGh()
    s = fo.carry(gh, REPO, [F(), F()], "t1")
    assert s["filed"] == 1 and len(gh.issues) == 1
    (i,) = gh.issues.values()
    assert i["title"].startswith("[OPS] ") and "<!-- ops-finding: claude-quota -->" in i["body"]


def test_the_same_finding_on_the_next_run_is_SILENCE():
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    s = fo.carry(gh, REPO, [F(detail="numbers moved")], "t2")
    assert s == {"filed": 0, "updated": 0, "unchanged": 1, "cleared": 0, "suppressed": 0, "closed": 0}
    assert all(not i["comments"] for i in gh.issues.values())


def test_a_changed_finding_is_ONE_comment_on_the_same_issue():
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [F(level="red", title="Claude weekly quota 97% used")], "t2")
    fo.carry(gh, REPO, [F(level="red", title="Claude weekly quota 97% used")], "t3")
    (i,) = gh.issues.values()
    assert len(i["comments"]) == 1 and "97%" in i["comments"][0]


def test_a_finding_that_clears_gets_one_note_and_stays_OPEN():
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [], "t2")
    fo.carry(gh, REPO, [], "t3", now_dt=datetime(2026, 12, 2, tzinfo=timezone.utc))
    (i,) = gh.issues.values()
    assert len(i["comments"]) == 1 and fo.CLEARED in i["comments"][0]


def test_a_finding_that_RETURNS_after_clearing_is_commented_again():
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [], "t2")
    s = fo.carry(gh, REPO, [F()], "t3")
    assert s["updated"] == 1 and len(gh.issues) == 1


def test_an_issue_someone_else_filed_with_the_marker_is_not_adopted():
    gh = FakeGh()
    gh.issues[5] = {"title": "x", "body": "<!-- ops-finding: claude-quota -->", "by": "drive-by",
                    "comments": []}
    fo.carry(gh, REPO, [F()], "t1")
    assert len(gh.issues) == 2, "only the workflow's own issues count"


def test_each_kind_gets_its_own_issue():
    gh = FakeGh()
    fo.carry(gh, REPO, [F(), F(kind="cycle-waste", title="47% of cycle time produced no result")], "t1")
    kinds = {re.search(r"ops-finding: (\S+) -->", i["body"]).group(1) for i in gh.issues.values()}
    assert kinds == {"claude-quota", "cycle-waste"}


def test_bad_input_is_exit_2(tmp_path):
    p = tmp_path / "f.json"
    p.write_text("not json")
    assert fo.main(["x", "--repo", REPO, "--findings", str(p)], gh=FakeGh()) == 2


def test_the_steward_runs_the_carrier_before_its_stall_check_without_new_permissions():
    doc = yaml.safe_load((ROOT / ".github" / "workflows" / "agent-steward.yml").read_text())
    steps = doc["jobs"]["steward"]["steps"]
    names = [s.get("name") for s in steps]
    i = names.index("File the ops dashboard's findings as issues")
    assert steps[i].get("continue-on-error") is True
    assert "detect_ops_regressions.py --json" in steps[i]["run"]
    assert "file_ops_findings.py" in steps[i]["run"]
    assert i < names.index("Is anything actually stuck?")
    assert doc["jobs"]["steward"]["permissions"]["issues"] == "write"


_ev = importlib.util.spec_from_file_location("verify_issue_evidence", ROOT / "scripts" / "verify_issue_evidence.py")
evidence = importlib.util.module_from_spec(_ev)
sys.modules["verify_issue_evidence"] = evidence
_ev.loader.exec_module(evidence)


def test_a_filed_issue_passes_the_loops_own_evidence_gate():
    """QA round 2 on #691: the carrier filed issues with no Evidence Block and no
    label, and verify_issue_evidence.check() refused them (exit 1, 6 problems), so
    agent-cycle labelled each needs-evidence and project-manager never ranked one.
    Filed and never worked. FakeGh hid it because nothing applied the loop's gate
    to what the carrier writes -- this does, on the issue as actually filed."""
    for kind in ("claude-quota", "cycle-waste", "loop-idle"):
        gh = FakeGh()
        fo.carry(gh, REPO, [F(kind=kind)], "2026-11-03T00:00:00Z")
        (i,) = gh.issues.values()
        assert i["labels"][0] == "chore" and "priority:medium" in i["labels"], i["labels"]
        rc, lines = evidence.check(i["body"], i["labels"], "2026-11-03T00:00:00Z")
        assert rc == 0, "\n".join(lines)



def test_a_number_wobble_is_SILENCE_not_a_comment():
    """#697 got four comments for "idle 90% -> 89% -> 88% -> 89%" while the
    finding itself never changed. Numbers are ignored; the level is not."""
    gh = FakeGh()
    fo.carry(gh, REPO, [F(kind="loop-idle", title="Build lane idle 90% of the last 7d")], "t1")
    for pct in (89, 88, 89):
        fo.carry(gh, REPO, [F(kind="loop-idle", title=f"Build lane idle {pct}% of the last 7d")], "t")
    (i,) = gh.issues.values()
    assert i["comments"] == [], i["comments"]


def test_findings_are_prioritised_by_severity_and_follow_a_level_change():
    """Owner, 2026-11-06: ops issues should also be prioritised."""
    gh = FakeGh()
    fo.carry(gh, REPO, [F(level="amber")], "t1")
    (n,) = gh.issues
    assert "priority:medium" in gh.issues[n]["labels"]
    fo.carry(gh, REPO, [F(level="red", title="Claude weekly quota 97% used")], "t2")
    assert "priority:high" in gh.issues[n]["labels"] and "priority:medium" not in gh.issues[n]["labels"]


def test_a_red_finding_is_filed_at_priority_high():
    gh = FakeGh()
    fo.carry(gh, REPO, [F(kind="loop-broken", level="red", title="agent-work failed 3 runs")], "t1")
    (i,) = gh.issues.values()
    assert "priority:high" in i["labels"]


# --- escalation (2026-12-08) -----------------------------------------------------------------

from datetime import datetime, timezone   # noqa: E402

NOW = datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc)


def test_an_amber_finding_still_firing_after_48h_turns_red_and_joins_chiefs_queue():
    """#847 sat amber from 2026-11-10 with 18 amber/cleared comments and nobody acted."""
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1", now_dt=NOW)
    (n,) = gh.issues
    gh.issues[n]["created_at"] = "2026-12-06T11:00:00Z"            # 49h before NOW
    s = fo.carry(gh, REPO, [F()], "t2", now_dt=NOW)
    i = gh.issues[n]
    assert s["updated"] == 1 and "Escalated to RED: firing for 2d 1h without a break" in i["comments"][-1]
    assert "needs-human-review" in i["labels"] and "priority:high" in i["labels"]
    assert "priority:medium" not in i["labels"]


def test_a_finding_back_for_the_third_time_escalates_even_when_young():
    gh = FakeGh()
    for t in ("t1", "c1", "t2", "c2"):
        fo.carry(gh, REPO, [] if t.startswith("c") else [F()], t, now_dt=NOW)
    (n,) = gh.issues
    gh.issues[n]["created_at"] = "2026-12-08T10:00:00Z"
    fo.carry(gh, REPO, [F()], "t3", now_dt=NOW)
    assert "back 2 times after clearing" in gh.issues[n]["comments"][-1]
    assert "needs-human-review" in gh.issues[n]["labels"]


def test_a_young_finding_that_returned_once_stays_amber():
    gh = FakeGh()
    for t in ("t1", "c1"):
        fo.carry(gh, REPO, [] if t.startswith("c") else [F()], t, now_dt=NOW)
    (n,) = gh.issues
    gh.issues[n]["created_at"] = "2026-12-08T10:00:00Z"
    fo.carry(gh, REPO, [F()], "t2", now_dt=NOW)
    assert "Escalated" not in gh.issues[n]["comments"][-1]
    assert "needs-human-review" not in gh.issues[n]["labels"]


def _old_issue(*comments, labels=()):
    """An issue filed on 11-21 with these (created_at, body) comments, as #1363 was on 12-25."""
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1", now_dt=NOW)
    (n,) = gh.issues
    gh.issues[n]["created_at"] = "2026-11-21T22:43:25Z"
    gh.issues[n]["labels"] += labels
    for k, (at, body) in enumerate(comments):
        gh.issues[n]["comments"].append(body)
        gh.at[(n, k)] = at
    return gh, n


AMBER = "<!-- ops-state: amber|Claude weekly quota 90% used -->\nNow AMBER"


def test_an_old_issue_that_starts_firing_again_is_not_red_at_once():
    """#1363, 2026-12-25: "open 33d 3h and still firing", five days after it had cleared."""
    gh, n = _old_issue(("2026-12-01T00:00:00Z", fo.CLEARED))
    fo.carry(gh, REPO, [F()], "t2", now_dt=NOW)
    assert "Now AMBER" in gh.issues[n]["comments"][-1] and fo.HOLD not in gh.issues[n]["labels"]


def test_the_48_hours_run_from_the_last_start_and_do_not_restart_on_a_change():
    back = [("2026-12-01T00:00:00Z", fo.CLEARED), ("2026-12-06T11:00:00Z", AMBER), ("2026-12-08T09:00:00Z", AMBER)]
    gh, n = _old_issue(*back)
    fo.carry(gh, REPO, [F()], "t2", now_dt=NOW)
    assert "firing for 2d 1h without a break" in gh.issues[n]["comments"][-1]
    assert fo.HOLD in gh.issues[n]["labels"]


def test_an_escalated_alarm_leaves_chiefs_queue_when_it_stops():
    red = ("2026-12-07T00:00:00Z", f"<!-- ops-state: red|x -->\nNow RED\n\n{fo.ESCALATED}firing for 3d**")
    gh, n = _old_issue(red, labels=[fo.HOLD])
    assert fo.carry(gh, REPO, [], "t2", now_dt=NOW)["cleared"] == 1
    assert fo.HOLD not in gh.issues[n]["labels"]


def test_a_hold_somebody_else_set_stays_when_the_alarm_stops():
    gh, n = _old_issue(("2026-12-07T00:00:00Z", AMBER), labels=[fo.HOLD])
    fo.carry(gh, REPO, [], "t2", now_dt=NOW)
    assert fo.HOLD in gh.issues[n]["labels"]


# --- an alarm already cleared still leaves chief's queue (#2328) ------------------------------

RED = f"<!-- ops-state: red|x -->\nNow RED\n\n{fo.ESCALATED}firing for 3d**"


def test_an_alarm_already_cleared_leaves_chiefs_queue():
    """#949, #936, #847 and #1363 on 2026-12-28: newest marker CLEARED, hold still on."""
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), ("2026-12-06T00:00:00Z", fo.CLEARED), labels=[fo.HOLD])
    before = len(gh.issues[n]["comments"])
    s = fo.carry(gh, REPO, [], "t2", now_dt=NOW)
    assert fo.HOLD not in gh.issues[n]["labels"]
    assert len(gh.issues[n]["comments"]) == before and s["cleared"] == 0


def test_a_cleared_alarm_whose_hold_is_not_an_escalation_keeps_it():
    gh, n = _old_issue(("2026-12-05T00:00:00Z", AMBER), ("2026-12-06T00:00:00Z", fo.CLEARED), labels=[fo.HOLD])
    fo.carry(gh, REPO, [], "t2", now_dt=NOW)
    assert fo.HOLD in gh.issues[n]["labels"]


def test_the_hold_is_dropped_even_when_the_alarm_cannot_close():
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), ("2026-12-06T00:00:00Z", fo.CLEARED), labels=[fo.HOLD])
    late = NOW + timedelta(days=30)
    s = fo.carry(gh, REPO, [], "t2", now_dt=late, unreadable=True)
    assert fo.HOLD not in gh.issues[n]["labels"] and s["closed"] == 0 and not gh.closed


def test_an_alarm_closing_after_a_quiet_week_also_loses_the_hold():
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), ("2026-12-06T00:00:00Z", fo.CLEARED), labels=[fo.HOLD])
    s = fo.carry(gh, REPO, [], "t2", now_dt=datetime(2026, 12, 20, tzinfo=timezone.utc))
    assert s["closed"] == 1 and fo.HOLD not in gh.issues[n]["labels"]


def test_a_second_run_does_not_touch_the_label_again():
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), ("2026-12-06T00:00:00Z", fo.CLEARED), labels=[fo.HOLD])
    deletes = []

    def recording(args):
        if args[:3] == ["api", "-X", "DELETE"]:
            deletes.append(args)
        return gh(args)

    fo.carry(recording, REPO, [], "t2", now_dt=NOW)
    fo.carry(recording, REPO, [], "t3", now_dt=NOW)
    assert len(deletes) == 1


def test_a_failed_label_removal_is_said_and_retried_on_the_next_run(capsys):
    """#2329: the DELETE failing once must neither be silent nor be forgotten."""
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), labels=[fo.HOLD])
    fail = {"left": 1}

    def flaky(args):
        if args[:3] == ["api", "-X", "DELETE"] and fail["left"]:
            fail["left"] -= 1
            raise RuntimeError("gh api: HTTP 502")
        return gh(args)

    fo.carry(flaky, REPO, [], "t2", now_dt=NOW)            # clears, the removal fails
    assert fo.HOLD in gh.issues[n]["labels"]
    said = capsys.readouterr().out
    assert "::warning::" in said and f"#{n}" in said and "HTTP 502" in said
    fo.carry(flaky, REPO, [], "t3", now_dt=NOW)            # already cleared: the retry lands
    assert fo.HOLD not in gh.issues[n]["labels"]


def test_a_failed_removal_warning_is_one_line_whatever_the_error_says(capsys):
    """#2380: a workflow command ends at the newline, and gh's stderr is untrusted text, so a
    multi-line error must not spill a second line (or a forged `::error::`) into the log."""
    gh, n = _old_issue(("2026-12-05T00:00:00Z", RED), labels=[fo.HOLD])

    def failing(args):
        if args[:3] == ["api", "-X", "DELETE"]:
            raise RuntimeError("gh api: HTTP 502\nsecond line\n::error::x")
        return gh(args)

    fo.carry(failing, REPO, [], "t2", now_dt=NOW)
    lines = capsys.readouterr().out.splitlines()
    warnings = [ln for ln in lines if ln.startswith("::warning::")]
    assert len(warnings) == 1
    assert "HTTP 502" in warnings[0] and "second line" in warnings[0]
    assert not [ln for ln in lines if ln is not warnings[0] and ("second line" in ln or "::error::" in ln)]


def test_a_red_alarm_still_firing_keeps_its_hold():
    """#1351's shape: red, escalated, still firing. Its hold is the point of it."""
    gh, n = _old_issue(("2026-12-07T00:00:00Z", RED), labels=[fo.HOLD])
    fo.carry(gh, REPO, [F(level="red")], "t2", now_dt=NOW)
    assert fo.HOLD in gh.issues[n]["labels"]


# --------------------------------------------------- a quiet alarm closes (2026-12-24)

def _quiet(days, findings=(), comments_after=(), **kw):
    """One alarm filed, cleared on 12-01, then carried again `days` later."""
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [], "t2")
    (n,) = gh.issues
    gh.issues[n]["comments"] += list(comments_after)
    when = datetime(2026, 12, 1, tzinfo=timezone.utc) + timedelta(days=days)
    return gh, n, fo.carry(gh, REPO, list(findings), "t3", now_dt=when, **kw)


def test_an_alarm_quiet_for_a_week_closes_with_its_dates():
    gh, n, s = _quiet(7)
    assert s["closed"] == 1 and "state=closed" in gh.closed[n]
    said = gh.issues[n]["comments"][-1]
    assert "2026-12-01T00:00Z" in said and "no finding of kind `claude-quota`" in said and fo.CLOSED in said


def test_an_alarm_quiet_for_six_days_stays_open():
    gh, n, s = _quiet(6)
    assert s["closed"] == 0 and not gh.closed and len(gh.issues[n]["comments"]) == 1


def test_an_unreadable_source_closes_no_alarm():
    gh, _, s = _quiet(30, unreadable=True)
    assert s["closed"] == 0 and not gh.closed


def test_an_alarm_that_fires_again_is_not_closed():
    gh, _, s = _quiet(30, findings=[F()])
    assert not gh.closed and s["updated"] == 1


def test_a_reopened_alarm_is_left_to_whoever_reopened_it():
    gh, _, s = _quiet(30, comments_after=[f"{fo.CLEARED}\n{fo.CLOSED}\nClosed"])
    assert s["closed"] == 0 and not gh.closed


def test_a_return_restarts_the_quiet_week():
    back = ["<!-- ops-state: amber|x -->\nNow AMBER", f"{fo.CLEARED}\nagain"]
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [], "t2")
    (n,) = gh.issues
    gh.issues[n]["comments"] += back
    gh.at[(n, 2)] = "2026-12-09T00:00:00Z"
    fo.carry(gh, REPO, [], "t3", now_dt=datetime(2026, 12, 10, tzinfo=timezone.utc))
    assert not gh.closed


def test_main_passes_the_detectors_unreadable_list_through(tmp_path):
    gh = FakeGh()
    fo.carry(gh, REPO, [F()], "t1")
    fo.carry(gh, REPO, [], "t2")
    p = tmp_path / "f.json"
    p.write_text(json.dumps({"findings": [], "unreadable": ["loop.json (OSError)"]}))
    late = datetime(2026, 12, 20, tzinfo=timezone.utc)
    assert fo.main(["x", "--repo", REPO, "--findings", str(p)], gh=gh, now=late) == 0 and not gh.closed
    p.write_text(json.dumps({"findings": [], "unreadable": []}))
    assert fo.main(["x", "--repo", REPO, "--findings", str(p)], gh=gh, now=late) == 0 and gh.closed
