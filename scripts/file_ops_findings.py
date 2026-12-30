#!/usr/bin/env python3
"""Turn `detect_ops_regressions.py`'s findings into issues the loop works.

WHY THIS EXISTS
---------------
The detector's own header says "a carrier workflow turns findings into issues"
-- and none did. Measured 2026-11-03: nothing in `.github/workflows/` ran the
detector; only `chief` read it, and only when an escalation woke it. The owner
then asked for exactly the missing half: "the agent monitoring the ops
dashboard should look at these data to take action and finetune".

So this is the carrier, deterministic and cheap, run from `agent-steward.yml`
twice a day. Every finding becomes ONE open issue per `kind`, which
`project-manager` ranks and `/agent-cycle` works like any other. Each finding's
detail names its lever ("stop dispatching ranked cycles that end in nothing",
"more cron slots", ...), so the issue is workable, not a status line.

THE RULES THAT KEEP IT FROM BECOMING NOISE
------------------------------------------
* One issue per kind, found by a hidden `<!-- ops-finding: <kind> -->` marker on
  an OPEN issue this workflow filed (`github-actions[bot]`). Never a second.
* An existing issue gets a comment only when the finding CHANGED (level or
  title); the same finding twice a day is silence.
* A finding that has gone gets ONE "cleared" comment and is left open: a
  measurement dipping under a threshold for one run is not "fixed".
* An alarm that then stays quiet for CLOSE_AFTER is closed with the dates
  (2026-12-24). Until then nothing closed one, ever: on 2026-12-24 ten of the 14
  open alarms were not firing, seven of them for over three days, and #697 had
  been clean since 12-11. A run with an unreadable source closes nothing, and an
  alarm somebody reopened is left to them. If it fires again, a new issue is filed.
* A stopped alarm that escalated leaves chief's queue (`needs-human-review`) whether it
  clears now or already had (2026-12-28, #2328); a hold set for another reason stays.
* `unreadable` sources are not filed: the detector already counts them, and an
  issue saying "could not read a file" is the stale-measurement finding's job.
* Every issue and comment goes through `scripts/outbox.py` (#1188), which adds a
  dedupe key, a per-issue daily cap, retry on 5xx and a ledger marker. A post the
  outbox refuses is counted as `suppressed`; one it could not deliver is exit 1.

Issues filed by `github-actions[bot]` are TRUSTED by `resolve_provenance.py`
(SELF_APPS, 2026-11-02), so a cycle can work them.

EXIT CODES: 0 done (including nothing to do), 1 an API write failed, 2 bad args.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from typing import Callable

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outbox  # noqa: E402  -- the one posting path (#1188)

WRITER = "github-actions[bot]"
MARK = "ops-finding"
_KIND = re.compile(r"<!-- ops-finding: ([a-z0-9-]+) -->")
_STATE = re.compile(r"<!-- ops-state: (.*?) -->")
CLEARED = "<!-- ops-cleared -->"
CLOSED = "<!-- ops-closed -->"
#: How long an alarm must stay quiet before it closes. A week, because the weekly
#: Claude quota and the weekly loops each go quiet for days inside one cycle.
CLOSE_AFTER = timedelta(days=7)

Runner = Callable[[list[str]], str]


def run_gh(args: list[str]) -> str:
    p = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120)
    if p.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])}: {p.stderr.strip()[:200]}")
    return p.stdout


def _state(f: dict) -> str:
    """What a finding IS, for change detection: level and title. The detail
    carries live numbers that move every run and would make every run a change."""
    return f"{f['level']}|{f['title']}".replace("--", "-")


def _same(a: str | None, b: str) -> bool:
    """Whether two recorded states are the same FINDING. Numbers are ignored
    (2026-11-06): the title carries a live percentage, so #697 got four comments
    for "idle 90% -> 89% -> 88% -> 89%" while nothing about the finding changed.
    The level still counts, so amber -> red is always said."""
    norm = lambda s: re.sub(r"\d+(?:\.\d+)?", "#", s or "")
    return a is not None and norm(a) == norm(b)


#: Priority by severity (2026-11-06, owner: "such issues should also be
#: prioritised"). Both labels exist on the repository; project-manager ranks
#: on them. A red finding is a broken loop or a quota about to bind.
PRIORITY = {"red": "priority:high", "amber": "priority:medium"}


def _set_priority(gh: Runner, repo: str, number: int, level: str) -> None:
    want = PRIORITY.get(level)
    if not want:
        return
    gh(["api", "-X", "POST", f"repos/{repo}/issues/{number}/labels", "-f", f"labels[]={want}"])
    for other in set(PRIORITY.values()) - {want}:
        try:
            gh(["api", "-X", "DELETE", f"repos/{repo}/issues/{number}/labels/{other}"])
        except RuntimeError:
            pass            # 404: it was not there


def open_findings(gh: Runner, repo: str) -> dict[str, dict]:
    """kind -> {number, state, cleared} for every open ops-finding issue."""
    raw = gh(["api", "--paginate", f"repos/{repo}/issues?state=open&creator={WRITER}&per_page=100",
              "--jq", '.[] | select(.pull_request == null) | {number, body, created_at, labels: [.labels[]?.name]}'])
    out: dict[str, dict] = {}
    for line in raw.splitlines():
        if not line.strip():
            continue
        i = json.loads(line)
        m = _KIND.search(i.get("body") or "")
        if m and m.group(1) not in out:
            s = _STATE.search(i.get("body") or "")
            out[m.group(1)] = {"number": i["number"], "state": s.group(1) if s else "",
                               "created_at": i.get("created_at") or "", "labels": i.get("labels") or []}
    return out


def last_comment_state(gh: Runner, repo: str, number: int) -> tuple[str | None, bool]:
    """(the newest ops-state recorded in a comment, whether the newest marker is CLEARED)."""
    state, cleared, _ = comment_history(gh, repo, number)
    return state, cleared


def comment_history(gh: Runner, repo: str, number: int) -> tuple[str | None, bool, int]:
    """(newest ops-state, whether the newest marker is CLEARED, how many times the
    finding RETURNED after a cleared marker)."""
    raw = gh(["api", "--paginate", f"repos/{repo}/issues/{number}/comments?per_page=100",
              "--jq", f'.[] | select(.user.login == "{WRITER}") | .body'])
    state, cleared, returns = None, False, 0
    for body in raw.split("\x00") if "\x00" in raw else [raw]:
        for m in re.finditer(r"<!-- ops-state: (.*?) -->|" + re.escape(CLEARED), body):
            if m.group(0) == CLEARED:
                cleared = True
            else:
                if cleared:
                    returns += 1
                state, cleared = m.group(1), False
    return state, cleared, returns


#: ESCALATION (owner, 2026-12-08: "yes go ahead"). An amber finding nobody acts on
#: is noise with a timestamp: #847 ("build cycles built nothing") sat open from
#: 2026-11-10 with 18 amber/cleared comments and #936 ("agent-prioritise failed")
#: from 2026-11-12 with 14, while the loop shipped nothing on 7-8 Dec. A finding
#: still firing ESCALATE_AFTER after its issue opened, or back for the
#: ESCALATE_RETURNS-th time after clearing, turns RED and joins chief's queue
#: (`needs-human-review`), whose review must rule on it: fix, assign, or route to
#: the owner (chief.md, "Open ops findings").
#: The 48 hours run from when the finding last STARTED firing (2026-12-28). Counted from the
#: day its issue was filed, any single firing on an old issue was red at once: on 12-25 #1363
#: said "open 33d 3h and still firing" five days after it had cleared, over one PR.
ESCALATE_AFTER = timedelta(hours=48)
ESCALATE_RETURNS = 2
HOLD = "needs-human-review"
ESCALATED = "**Escalated to RED: "


def quiet_since(gh: Runner, repo: str, number: int) -> datetime | None:
    """When the alarm went quiet, or None: it is not quiet, or this script already
    closed it once and someone reopened it."""
    raw = gh(["api", "--paginate", f"repos/{repo}/issues/{number}/comments?per_page=100",
              "--jq", f'.[] | select(.user.login == "{WRITER}") | {{created_at, body}}'])
    since = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        c = json.loads(line)
        body = c.get("body") or ""
        if CLOSED in body:
            return None
        if CLEARED in body:
            since = datetime.strptime(c["created_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return since


def firing_since(gh: Runner, repo: str, cur: dict) -> tuple[str, bool]:
    """(when the finding last started firing, "" when it is starting now; whether the newest
    word on it was an escalation)."""
    raw = gh(["api", "--paginate", f"repos/{repo}/issues/{cur['number']}/comments?per_page=100",
              "--jq", f'.[] | select(.user.login == "{WRITER}") | {{created_at, body}}'])
    since, escalated = cur.get("created_at") or "", False
    for line in raw.splitlines():
        if not line.strip():
            continue
        c = json.loads(line)
        body = c.get("body") or ""
        if CLEARED in body:
            since = ""
        elif _STATE.search(body):
            since, escalated = since or c["created_at"], ESCALATED in body
    return since, escalated


def _leave_chiefs_queue(gh: Runner, repo: str, cur: dict) -> None:
    """Drop `needs-human-review` from an alarm that has stopped, when its escalation put it there.

    The escalation put it in chief's queue; an alarm that stopped has nothing to rule on (2026-12-28:
    five quiet alarms still carried the hold, and #2327 fixed only the ones that cleared after it
    deployed). A hold set for another reason -- the newest state comment is not an escalation -- is
    somebody else's, and stays. Once the label is gone the next run returns at the first line."""
    if HOLD not in (cur.get("labels") or []):
        return
    if not firing_since(gh, repo, cur)[1]:
        return
    try:
        gh(["api", "-X", "DELETE", f"repos/{repo}/issues/{cur['number']}/labels/{HOLD}"])
    except RuntimeError as exc:
        # Not fatal: the label is still on, so the next run reaches this helper again from the
        # "already cleared" branch of carry() and retries. Said, so a label that never goes is
        # visible in the run log rather than silent (#2329).
        # One line: a workflow command ends at the newline, and gh's stderr is untrusted text (#2380).
        msg = " ".join(str(exc).split())
        print(f"::warning::file_ops_findings.py: could not drop {HOLD} from #{cur['number']} "
              f"({msg}); it is retried next run")


def escalation(f: dict, since: str, returns: int, now: datetime) -> str | None:
    """Why this still-firing finding escalates, or None. `since`: when it last started."""
    if f.get("level") == "red":
        return None
    try:
        age = now - datetime.strptime(since, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        age = timedelta(0)
    if age >= ESCALATE_AFTER:
        return f"firing for {age.days}d {age.seconds // 3600}h without a break"
    if returns >= ESCALATE_RETURNS:
        return f"back {returns} times after clearing"
    return None


#: Exempts the issue from the traffic fields of the evidence gate; the label
#: exists on the repository (checked 2026-11-03) -- `labels[]=` on a missing one
#: is dropped by the API without an error.
LABEL = "chore"

def body_for(f: dict, now: str, scope: str = "ops") -> str:
    source, repro = SOURCES[scope]
    return (f"<!-- {MARK}: {f['kind']} -->\n<!-- ops-state: {_state(f)} -->\n"
            f"**{f['level'].upper()}: {f['title']}**\n\n{f['detail']}\n\n"
            # The loop's own intake gate (scripts/verify_issue_evidence.py) refuses an
            # issue with no Evidence Block: agent-cycle labels it needs-evidence and
            # project-manager never ranks it. QA round 2 on #691 measured exactly that
            # -- filed and never worked. `chore` (applied in carry()) exempts it from
            # gsc:/ga4:, and the shell repro yields NO-REPRO at validate_issue.py, so
            # step 0 can never close one on a probe.
            f"## Evidence Block\n"
            f"- corpus: n/a — operational measurement from measurements/*.json, no classical source involved\n"
            f"- tokens: 0 measured — no LLM path is touched; the lever is the loop's own schedule\n"
            f"- thesis: acting on the lever named above brings this reading back under its threshold\n"
            f"- metric: `{f['kind']}` fires 0 times in the next 7 days (thresholds in scripts/detect_ops_regressions.py)\n"
            f"- repro: `{repro}` -> no finding of kind {f['kind']}\n\n"
            f"Filed by {source} "
            f"at {now}. One issue per finding kind: it is commented on when the finding "
            f"changes and when it clears, never refiled. See `/admin/ops`.")


#: Kinds raised by scripts/watch_app_health.py (the live app, read from GCS).
APP_PREFIX = "app-"

#: Kinds raised by scripts/liveness.py, filed from agent-queue's hourly job
#: (#1186). `carry` comments "cleared" on every open kind a run did NOT raise,
#: so two carriers sharing one store must own disjoint kinds: the steward's
#: run (scope `ops`) never touches these, and the liveness run (scope
#: `liveness`) touches nothing else. tests/test_liveness.py pins this tuple to
#: liveness.KINDS.
LIVENESS_KINDS = ("inbox-stale", "ready-unmerged", "red-unhandled")
SOURCES = {
    "ops": ("`agent-steward`'s ops carrier from `scripts/detect_ops_regressions.py`",
            "uv run python scripts/detect_ops_regressions.py --json"),
    "liveness": ("`agent-queue`'s hourly liveness check, `scripts/liveness.py`",
                 "python3 scripts/liveness.py"),
}


def in_scope(kind: str, scope: str) -> bool:
    return (kind in LIVENESS_KINDS) == (scope == "liveness")


#: Outbox kinds (scripts/outbox.py KINDS). The change and the cleared comments share
#: one kind with `dedupe: last`, so "A, cleared, A again" is still said.
KIND_ISSUE, KIND_COMMENT = "ops-finding-issue", "ops-finding"


def _send(o: "outbox.Outcome", stats: dict, counted: str) -> None:
    """A failed post stays exit 1, as before the outbox. A deduped or capped one is
    counted as `suppressed`, never folded into `counted`."""
    if o.outcome == "failed":
        raise RuntimeError(f"outbox {o.kind} on {o.target}: {o.error}")
    stats[counted if o.outcome == "sent" else "suppressed"] += 1


def carry(gh: Runner, repo: str, findings: list[dict], now: str,
          keep_prefix: str | None = None, scope: str = "ops",
          box: "outbox.Outbox | None" = None, now_dt: datetime | None = None,
          unreadable: bool = False) -> dict:
    """`keep_prefix`: kinds that were NOT read this run (the app watcher could not
    reach the bucket). Their open issues are left untouched rather than told
    'cleared' -- an unreadable source is not a clean one.
    `unreadable`: some source could not be read this run, so silence proves nothing
    and no quiet alarm is closed.

    Every post goes through `box` (scripts/outbox.py, #1188): dedupe, a daily cap,
    retry, a ledger line. This file's own rules -- one issue per kind, a comment
    only on a change -- still decide WHETHER to speak; the outbox is the second line."""
    box = box or outbox.Outbox(gh, repo)
    stats = {"filed": 0, "updated": 0, "unchanged": 0, "cleared": 0, "suppressed": 0, "closed": 0}
    existing = open_findings(gh, repo)
    seen = set()
    for f in findings:
        kind = f["kind"]
        if kind in seen or not in_scope(kind, scope):   # one issue per kind; only this run's kinds
            continue
        seen.add(kind)
        cur = existing.get(kind)
        if cur is None:
            labels = [LABEL]
            if PRIORITY.get(f["level"]):
                labels.append(PRIORITY[f["level"]])
            _send(box.create_issue(KIND_ISSUE, f"[OPS] {f['title']}", body_for(f, now, scope), labels),
                  stats, "filed")
            continue
        last, cleared, returns = comment_history(gh, repo, cur["number"])
        # Firing now after a cleared marker is itself a return.
        why = escalation(f, firing_since(gh, repo, cur)[0], returns + (1 if cleared else 0),
                         now_dt or datetime.now(timezone.utc))
        if why:
            f = {**f, "level": "red", "detail": (
                f"{ESCALATED}{why}.** Nothing the loop does has cleared it, so it is in "
                f"`chief`'s queue now (`{HOLD}`): chief rules on it at its next review -- fix it, "
                f"assign it, or name the owner's act.\n\n{f['detail']}")}
        prev = last or cur["state"]
        if why and HOLD not in (cur.get("labels") or []):
            try:
                gh(["api", "-X", "POST", f"repos/{repo}/issues/{cur['number']}/labels", "-f", f"labels[]={HOLD}"])
            except RuntimeError:
                pass
        if _same(prev, _state(f)) and not cleared:
            stats["unchanged"] += 1
            continue
        if not prev or prev.split("|", 1)[0] != f["level"]:
            _set_priority(gh, repo, cur["number"], f["level"])
        _send(box.post(cur["number"], KIND_COMMENT,
                       f"<!-- ops-state: {_state(f)} -->\n**Now {f['level'].upper()}: "
                       f"{f['title']}** ({now})\n\n{f['detail']}"), stats, "updated")
    for kind, cur in existing.items():
        if kind in seen or not in_scope(kind, scope):
            continue
        if keep_prefix and kind.startswith(keep_prefix):
            continue
        _, cleared = last_comment_state(gh, repo, cur["number"])
        if cleared:
            _leave_chiefs_queue(gh, repo, cur)       # also for an alarm that cleared before #2327 (#2328)
            when = now_dt or datetime.now(timezone.utc)
            since = None if unreadable else quiet_since(gh, repo, cur["number"])
            if since and when - since >= CLOSE_AFTER:
                _, repro = SOURCES[scope]
                o = box.post(cur["number"], KIND_COMMENT,
                               f"{CLEARED}\n{CLOSED}\n**Closed: the `{kind}` alarm has stayed quiet since "
                               f"{since:%Y-%m-%dT%H:%MZ}** ({(when - since).days} days), and it did not fire at {now}. "
                               f"Check it: `{repro}` -> no finding of kind `{kind}`. If it fires again, a new "
                               f"issue is filed.")
                _send(o, stats, "closed")
                if o.outcome == "capped":
                    continue               # the dates were not posted, so it waits a run
                gh(["api", "-X", "PATCH", f"repos/{repo}/issues/{cur['number']}",
                    "-f", "state=closed", "-f", "state_reason=completed"])
            continue
        _send(box.post(cur["number"], KIND_COMMENT,
                       f"{CLEARED}\nThe `{kind}` finding did not fire at {now}. Left open: one "
                       f"clean reading is not a fix. It closes if it stays quiet for {CLOSE_AFTER.days} "
                       f"days, and is commented on again if the finding returns."), stats, "cleared")
        _leave_chiefs_queue(gh, repo, cur)
    return stats


def main(argv: list[str], gh: Runner = run_gh, now: datetime | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--findings", required=True, help="detect_ops_regressions.py --json output file")
    ap.add_argument("--app", help="scripts/watch_app_health.py --out file (the live app, from GCS)")
    ap.add_argument("--scope", choices=tuple(SOURCES), default="ops",
                    help="which kinds this run owns: ops (the steward) or liveness (agent-queue)")
    try:
        a = ap.parse_args(argv[1:])
        doc = json.loads(open(a.findings).read())
    except (SystemExit, OSError, json.JSONDecodeError) as exc:
        print(f"::error::file_ops_findings.py: bad input ({exc})")
        return 2
    findings = list(doc.get("findings") or [])
    unreadable = bool(doc.get("unreadable"))
    keep = APP_PREFIX            # app-* issues are left alone unless the app was READ this run
    if a.app:
        try:
            app = json.loads(open(a.app).read())
        except (OSError, json.JSONDecodeError):
            app = {"ok": False}
        if app.get("ok"):
            findings += [f for f in app.get("findings") or [] if str(f.get("kind", "")).startswith(APP_PREFIX)]
            keep = None
        else:
            print(f"app health not read ({app.get('why', 'no file')}); app-* issues left as they are")
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%MZ")
    try:
        stats = carry(gh, a.repo, findings, stamp, keep_prefix=keep, scope=a.scope,
                      now_dt=now or datetime.now(timezone.utc), unreadable=unreadable)
    except (RuntimeError, ValueError) as exc:
        print(f"::error::ops findings could not be filed: {exc}")
        return 1
    print(f"ops findings: {stats}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
