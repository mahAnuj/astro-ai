#!/usr/bin/env python3
"""Detect a stalled delivery pipeline. Deterministic: no judgment, no model.

WHY THIS EXISTS
---------------
Every loop in this repo takes work from the BACKLOG. Not one watches whether
the pipeline is flowing. So between 2026-10-08 and 10-10, each of these sat
unnoticed and none of them produced a red run:

  * PR #319 carried `qa-pass`, had green gates, and could never merge: a
    `cancelled` check run from `cancel-in-progress` voted forever. agent-merge
    declined correctly and exited 0 nine hours running.
  * PR #303 sat as a draft from 18:09 because /agent-cycle opened it before QA
    and nothing ever ran `gh pr ready`.
  * #268, #304 and #270 each had a merged PR and a green production
    verification and stayed open, because the close chain was broken in three
    different places.
  * agent-work's measurement fetch returned HTTP 403 on every run since it was
    wired. The step is `continue-on-error`, so every run went green.

`chief` is the role meant to resolve a deadlock, and `chief.md` says "You
cannot initiate. If no escalation arrives, you produce nothing." That was
deliberate — an agent that can decide it needs authority is the failure this
repo has twice. The consequence is that the one role able to act could not
notice.

THIS SCRIPT IS THE MISSING ESCALATION, AND IT IS NOT AN AGENT ON PURPOSE.
An agent that decides whether the system is stuck can decide that it is not.
Every condition below is computable from the GitHub API, and each one is here
because it actually happened.

EXIT CODES, matching the house convention
  0  no stalls
  1  stalls found (the caller escalates)
  2  could not determine — NOT a pass

USAGE
  uv run python scripts/detect_stalls.py [--hours N] [--json]
"""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

REPO = "mahAnuj/astro-ai"

#: The loop's own Apps, as agent-merge.yml's AGENT_AUTHORS spells them.
LOOP_BOTS = ("claude[bot]", "github-actions[bot]", "shubhagya-publisher[bot]")

# A PR needs longer than a gate run to be judged stalled. pr-gates takes ~8-11
# min and the agent cycle can push again mid-flight, so anything under an hour
# is normal operation rather than a stall.
DEFAULT_HOURS = 4


def gh(*args: str) -> str:
    """`gh` with the repo pinned. Raises on failure so exit 2 is reachable."""
    out = subprocess.run(("gh", *args), capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args)} -> {out.returncode}: {out.stderr.strip()[:300]}")
    return out.stdout


def age_hours(iso: str) -> float:
    return (datetime.now(timezone.utc) - datetime.fromisoformat(iso.replace("Z", "+00:00"))).total_seconds() / 3600


def latest_checks(sha: str) -> dict[str, str]:
    """One conclusion per check NAME, the latest.

    A name recurs on a SHA and an older entry never disappears, so a
    `cancelled` run from `cancel-in-progress` votes forever unless reduced.
    That is exactly what blocked PR #319, and agent-merge now reduces the same
    way. Reading it differently here would make this detector disagree with the
    gate it is watching.
    """
    raw = json.loads(gh("api", f"repos/{REPO}/commits/{sha}/check-runs", "--paginate"))
    newest: dict[str, dict] = {}
    for c in sorted(raw.get("check_runs", []), key=lambda c: (c.get("started_at") or "", c.get("id") or 0)):
        newest[c["name"]] = c
    return {n: (c.get("conclusion") or "pending") for n, c in newest.items()}


def agent_pushable(pr: int) -> bool:
    """Can an /agent-cycle actually update this PR's branch?

    No, if the diff touches `.github/workflows/**`. The Claude App's token lacks
    the `workflows` scope, so GitHub refuses the push outright:

        refusing to allow a GitHub App to create or update workflow
        .github/workflows/x.yml without `workflows` permission

    That refusal is not a bug to route around — the scope would let the App
    rewrite `pr-gates.yml` and `agent-merge.yml`, which ARE the enforcement, so
    `verify_no_relaxation.py` would be running inside a file the pushing agent
    could edit. chief declined to recommend granting it on 2026-10-11.

    This matters to the DETECTOR because `draft-never-readied` and
    `no-qa-verdict` both route to "dispatch a cycle". On a workflow-file PR that
    dispatch cannot succeed, so the stall persists, `steward-ineffective` fires
    at 18h, and chief is woken to rule the same un-dispatchable answer on every
    run. A stall nothing in the loop can clear is a HUMAN stall, and saying so
    is the difference between an escalation and a treadmill. (PR #315.)

    Fails OPEN — an API error returns True, because wrongly marking a clearable
    PR human-owned hides a real stall, while the reverse merely costs a ruling.
    """
    try:
        files = json.loads(gh("pr", "view", str(pr), "--repo", REPO, "--json", "files"))
    except RuntimeError:
        return True
    paths = [f.get("path", "") for f in files.get("files", [])]
    return not any(q.startswith(".github/workflows/") for q in paths)


def issue_is_closed(issue: int) -> bool:
    """Is the issue a draft's branch names already CLOSED?

    WHY (#1594). `draft-never-readied` routes to "dispatch a cycle at the owning
    issue", and never asked whether that issue still exists as work. Measured
    2026-11-29: PR #1568 was a draft whose issue, #1562, had been CLOSED
    COMPLETED the day before by PR #1567. The steward correctly declined
    ("overtaken, not stalled"), so `steward-ineffective` fired and woke chief
    to rule on a defect that no longer existed.

    True ONLY for an exact `CLOSED`. Fails toward reporting: an API error, bad
    JSON, a non-dict payload or any other state (OPEN, MERGED, a missing key)
    returns False, because wrongly silencing a real stall hides it while the
    reverse merely costs a ruling.
    """
    try:
        doc = json.loads(gh("issue", "view", str(issue), "--repo", REPO, "--json", "state"))
    except Exception:  # noqa: BLE001 - RuntimeError from gh, bad JSON: "could not tell", report the stall
        return False
    return isinstance(doc, dict) and doc.get("state") == "CLOSED"


def _utc(iso) -> datetime | None:
    """Parse an API timestamp to an aware datetime, or None if unreadable. Compared as
    datetimes, never strings: a `+05:30` offset sorts later as text and earlier in UTC."""
    try:
        d = datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else None


def superseded_measurement_pr(n: int, created_at: str) -> bool:
    """Is PR `n` a measurements-only PR that a newer `measurement <date>` commit overtook?

    WHY (#1675). Each daily measurement PR carries a snapshot of `measurements/`; once a
    later one merges, the older PR CONFLICTS and carries nothing main lacks. It was
    reported `pr-conflicting` (obliged), but `merge_main_into_branch.py` refuses
    `measurements/**` (exit 2) and no agent may hand-resolve it, so the steward could only
    decline and `steward-ineffective` woke chief to rule on closed work (PR #1671).

    True ONLY when every file is under `measurements/` AND main has a commit under
    `measurements/` with a `measurement ` subject committed after the PR was opened.
    Fails toward reporting: any error, odd shape, empty or truncated file list, path that
    could leave `measurements/`, or unreadable date returns False -- wrongly silencing a
    PR that carries `src/` changes hides a real conflict, the reverse costs a ruling.
    """
    try:
        doc = json.loads(gh("pr", "view", str(n), "--repo", REPO, "--json", "files"))
        files = doc["files"] if isinstance(doc, dict) else None
        # `gh` returns at most 100 files; a full page may hide a `src/` file past the cut.
        # An empty list is not "all under measurements/" (all([]) is True).
        if not isinstance(files, list) or not files or len(files) >= 100:
            return False
        for f in files:
            p = f.get("path") if isinstance(f, dict) else None
            if not isinstance(p, str) or p.startswith("/") or ".." in p.split("/"):
                return False
            if posixpath.normpath(p) != p or not p.startswith("measurements/"):
                return False
        opened = _utc(created_at)
        if opened is None:
            return False
        commits = json.loads(gh("api", f"repos/{REPO}/commits?sha=main&path=measurements"
                                f"&since={created_at}&per_page=30"))
        if not isinstance(commits, list):
            return False
        # `since` is not trusted: re-check the subject and the date client-side.
        for c in commits:
            commit = c.get("commit", {})
            subject = str(commit.get("message", "")).split("\n", 1)[0]
            when = _utc((commit.get("committer") or {}).get("date"))
            if subject.startswith("measurement ") and when is not None and when > opened:
                return True
        return False
    except Exception:  # noqa: BLE001 - RuntimeError from gh, bad JSON, odd shape: "could not tell", report it
        return False


#: The one workflow the merge-starvation stall is about. A fix PR touching any
#: other workflow file proves nothing about why `mergeable-but-open` PRs sit.
_MERGE_WORKFLOW = ".github/workflows/agent-merge.yml"


def owner_workflow_fix_in_flight() -> int | None:
    """Number of an open PR that is the owner's fix to `agent-merge.yml`, or None.

    WHY (#1387). When `agent-merge` itself is the defect (#1335, chief's ruling
    on #1352: option 1, irreducible act #1), every `qa-pass` + green PR reads
    `mergeable-but-open`, each obliges a dispatch no agent can perform (the gate
    is a workflow file; the App token is refused on those), and chief was woken
    on every steward run to rule the same ruled thing. Measured 2026-11-25:
    OBLIGED_ACTIONS=4 for five such PRs while the owner's fix, #1405, sat open.

    THREE FACTS, ALL READ FROM THE API, NONE FROM TEXT. The PR is authored by the
    repo owner, touches `agent-merge.yml`, and carries `qa-pass` (which only
    `qa_verdict.sh` writes). No title, body or comment is read, so nothing an
    author writes can suppress a wake; an outside PR fails the author test, and a
    PR QA has not passed fails the label test.

    SELF-EXPIRING: it answers only while that PR is open. When it merges and a
    `mergeable-but-open` remains, the stall obliges again -- a genuinely new
    misread wakes chief.

    FAILS OPEN, the opposite way round from `agent_pushable`'s reasoning but the
    same principle: not knowing means "not suppressed", because hiding a real
    stall costs more than a spurious ruling. Any error, missing key or bad JSON
    returns None. One bounded call, made lazily by the caller.
    """
    owner = REPO.split("/")[0].casefold()
    try:
        prs = json.loads(gh("pr", "list", "--repo", REPO, "--state", "open",
                            "--author", REPO.split("/")[0], "--limit", "50",
                            "--json", "number,author,labels,files"))
    except Exception:  # noqa: BLE001 - any failure is "could not tell", never a crash
        return None
    if not isinstance(prs, list):
        return None
    found: list[int] = []
    for p in prs:
        if not isinstance(p, dict) or not isinstance(p.get("number"), int):
            continue
        author = p.get("author")
        if str(author.get("login", "") if isinstance(author, dict) else "").casefold() != owner:
            continue
        if "qa-pass" not in {l.get("name") for l in (p.get("labels") or []) if isinstance(l, dict)}:
            continue
        if not any(isinstance(f, dict) and f.get("path") == _MERGE_WORKFLOW
                   for f in (p.get("files") or [])):
            continue
        found.append(p["number"])
    return min(found) if found else None


#: The #354 trust boundary, as `agent-merge.yml`'s TRUST_BOUNDARY env sets it.
#: Duplicated here deliberately and said so: this script cannot read the
#: workflow's env block, and a detector that GUESSED the boundary would be the
#: thing that routed a `.github/workflows/` PR to chief. If TRUST_BOUNDARY
#: changes there, change this with it.
BOUNDARY = ("src/astro_ai/prompts/", "src/astro_ai/knowledge/",
            ".github/workflows/", "src/astro_ai/events.py",
            "src/astro_ai/notify.py", "src/astro_ai/email_sender.py",
            "src/astro_ai/storage.py")

#: WIDENED TO THE WHOLE BOUNDARY -- granted by the user 2026-11-01 (#610).
#:
#: The user's words, verbatim: "do not hold chief for TRUST_BOUNDARY as well.
#: I want the loop to not hold on me".
#:
#: It was `("src/astro_ai/prompts/", "src/astro_ai/knowledge/")` -- chief.md's
#: Shape C -- with this reasoning: "The other five are not decidable by an
#: agent for blast radius, not seniority: a workflow edit can grant the loop
#: powers, and email/notify reach real people." That reasoning is recorded
#: rather than deleted, because it is the argument against this grant and the
#: user has overridden it knowingly.
#:
#: WHY THIS CONSTANT AND NOT JUST `agent-merge`. Honouring `chief-cleared` at
#: the merge gate is necessary and NOT sufficient: nothing would ever ASK chief
#: to rule. This tuple is what decides whether a boundary hold is reported
#: `boundary-hold-clearable` (the steward dispatches chief) or
#: a `human-only` kind that said "A HUMAN decides this one", so leaving it
#: narrow would route every workflow, notify and email PR to the owner and the
#: loop would still hold on them -- which is the thing being fixed. That arm is
#: gone entirely since the 2026-11-01 grant; see the `needs-human-review`
#: branch below.
#:
#: One real limit survives and no grant can move it: the App token has no
#: `workflows` permission (#421), so chief can MERGE a `.github/workflows/` PR
#: a human or a session pushed and still cannot author one.
CHIEF_DECIDABLE = BOUNDARY


def boundary_paths(pr: int) -> set[str]:
    """Which trust-boundary paths this PR touches. Empty set on any failure.

    Fails CLOSED, unlike `agent_pushable` two functions up, and the asymmetry is
    the point. There, an API error returning "clearable" merely costs a ruling.
    Here it would decide that a PR touching nothing dangerous may be cleared by
    an agent — so a files read that 403s must land the PR in front of a human,
    never in front of chief. An empty set means "could not tell", and the caller
    reads it as human-only.
    """
    try:
        files = json.loads(gh("pr", "view", str(pr), "--repo", REPO, "--json", "files"))
    except RuntimeError:
        return set()
    return {q for f in files.get("files", [])
            if isinstance(q := f.get("path", ""), str) and q.startswith(BOUNDARY)}


#: The first line `scripts/qa_verdict.sh` writes: "QA: FAIL — verified at `<sha>`".
#: The sha is optional-backtick because the script quotes it and a hand-written
#: verdict may not; 7+ hex chars because a comment may carry a short sha.
_VERDICT_LINE = re.compile(r"^QA: (PASS|FAIL) — verified at `?([0-9a-f]{7,40})`?")

#: Who may move the verdict clock. REST reports `claude[bot]` /
#: `github-actions[bot]`; `gh pr view --json` drops the `[bot]` suffix. Both
#: spellings of these two identities and NOTHING else: the comment is the
#: source of truth now, so a look-alike pasted by anyone else must not be able
#: to re-date a verdict (or, via its sha, mark a head as already judged).
_VERDICT_AUTHORS = frozenset({"claude[bot]", "claude",
                              "github-actions[bot]", "github-actions",
                              # the relayed independent PASS (relay_qa_pass.py, 2026-12-23)
                              "shubhagya-publisher[bot]", "shubhagya-publisher"})


def _newest_verdict(pr: int) -> tuple[str, str, str] | None:
    """`(created_at, verdict, sha)` of the newest trusted QA verdict COMMENT.

    None means "no such comment" -- the caller falls back to the label event.
    RAISES RuntimeError when the comments cannot be read, so "could not ask" is
    never mistaken for "no verdict" (the same asymmetry `boundary_paths` keeps).

    WHY A COMMENT AND NOT THE LABEL EVENT (#678, #502). `qa_verdict.sh` adds
    `qa-fail`, and GitHub emits no `labeled` event when the label is already
    there, so every FAIL after round 1 was dated at round 1 and the commits a
    later round HAD judged were counted as "no round has seen them". The
    comment is written on every round, first, and carries the sha examined.

    `--jq` emits one object per line (JSONL), so `--paginate` is safe: a jq
    expression returning one array per page is not valid JSON once concatenated.
    Only the first line of each body is kept -- it is all the match needs.
    """
    out = gh("api", f"repos/{REPO}/issues/{pr}/comments", "--paginate", "--jq",
             '.[] | {u: .user.login, t: .created_at, l: (.body | split("\\n")[0])}')
    found: list[tuple[str, str, str]] = []
    for line in out.splitlines():
        try:
            c = json.loads(line)
        except ValueError:
            continue
        if not isinstance(c, dict) or c.get("u") not in _VERDICT_AUTHORS:
            continue
        m = _VERDICT_LINE.match(c.get("l") or "")
        if m and c.get("t"):
            found.append((c["t"], m.group(1), m.group(2)))
    return max(found) if found else None


def verdict_sha(pr: int) -> str | None:
    """The sha the newest trusted QA verdict comment says it examined, or None
    (no such comment, or the comments could not be read)."""
    try:
        v = _newest_verdict(pr)
    except RuntimeError:
        return None
    return v[2] if v else None


#: What a ruling comment's first line may start with. `chief.md` tells chief to
#: open a routed hold with `blocked-on-owner:`, and the comment is posted by the
#: trusted `claude` account, so `**chief` alone missed it (PR #2109, head
#: `53008bee`, first line `blocked-on-owner: ...`, body `head 53008bee`; #2302).
#: The author gate and the head match still apply to both openers.
_RULING_OPENERS = ("**chief", "blocked-on-owner:")


def chief_ruled_at_head(pr: int, head: str) -> bool:
    """Has `chief` already ruled on this PR at exactly this head? (#2296)

    True when a trusted account's comment whose FIRST LINE starts with
    `**chief` or `blocked-on-owner:` (`_RULING_OPENERS`, #2302) names the PR's
    current head: the full sha, or its 8-character prefix right
    after the word `head`. A ruling cannot change without a new head, so waking
    chief or the steward again is a Claude invocation with no possible act
    (PR #2136 at ad062c1a, ruled 2026-12-24, still woke them 88h later; PR #2109
    the same). A push changes the head, which re-arms the wake.

    Reads only. A failed read answers False, so "could not ask" keeps the old
    behaviour (wake) rather than silencing a stall on a guess.
    """
    if not head or len(head) < 8:
        return False
    short = head[:8]
    named = re.compile(rf"{re.escape(head)}|\bhead\s+`?{re.escape(short)}")
    try:
        out = gh("api", f"repos/{REPO}/issues/{pr}/comments", "--paginate", "--jq",
                 '.[] | {u: .user.login, f: (.body | split("\\n")[0]), b: .body}')
    except RuntimeError:
        return False
    for line in out.splitlines():
        try:
            c = json.loads(line)
        except ValueError:
            continue
        if (isinstance(c, dict) and c.get("u") in _VERDICT_AUTHORS
                and str(c.get("f") or "").startswith(_RULING_OPENERS)
                and named.search(str(c.get("b") or ""))):
            return True
    return False


def qa_fail_age(pr: int) -> float | None:
    """Hours since the newest QA verdict, or None if it cannot be dated.

    Source of truth: the newest `QA: PASS|FAIL — verified at <sha>` comment by
    `claude[bot]` / `github-actions[bot]` (#678). The `labeled qa-fail` timeline
    event is the fallback ONLY when no such comment exists -- a PR whose
    verdict predates the comment format. It is NOT a substitute for the comment:
    it never moves on a repeat FAIL, so on a PR with several rounds it dates the
    verdict at round 1. Do not widen the fallback to "when the comment is
    older"; that re-creates the defect.

    Dated rather than merely detected, because when is the whole question: a
    head newer than the verdict means somebody fixed it and it needs
    re-reviewing, while a head older than the verdict means nobody has touched it.
    """
    try:
        verdict = _newest_verdict(pr)
        if verdict:
            return age_hours(verdict[0])
        events = json.loads(gh("api", f"repos/{REPO}/issues/{pr}/timeline",
                               "--paginate", "--jq",
                               '[.[] | select(.event=="labeled")'
                               ' | select(.label.name=="qa-fail") | .created_at]'))
    except RuntimeError:
        return None
    if not isinstance(events, list) or not events:
        return None
    return age_hours(sorted(events)[-1])


#: Who applies `needs-human-review` for the loop. `agent-merge` labels with
#: `github.token`, so the timeline names `github-actions[bot]`. A label an OWNER or
#: any other account applied was a person's decision and carries its own reason.
_HOLD_APPLIERS = frozenset({"claude[bot]", "claude", "github-actions[bot]", "github-actions"})

#: A reason is written BEFORE the label (`agent-merge` comments, then `gh pr edit`),
#: so it can predate the event by a few seconds; ten minutes is slack, not a window
#: anyone relies on. Anything older belongs to an earlier application of the label.
_REASON_SLACK = timedelta(minutes=10)


def _label_application(pr: int) -> tuple[str, str] | None:
    """`(actor, created_at)` of the NEWEST `labeled needs-human-review` event, or None.

    RAISES RuntimeError when the timeline cannot be read, so "could not ask" is
    never mistaken for "no event" (the asymmetry `_newest_verdict` keeps). The
    newest, not the first: a label removed and re-applied is a new hold and needs
    its own reason.
    """
    out = gh("api", f"repos/{REPO}/issues/{pr}/timeline", "--paginate", "--jq",
             '.[] | select(.event=="labeled") | select(.label.name=="needs-human-review")'
             ' | {a: .actor.login, t: .created_at}')
    found: list[tuple[datetime, str, str]] = []
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        when = _utc(e.get("t")) if isinstance(e, dict) else None
        if when is not None:
            found.append((when, str(e.get("a") or ""), e["t"]))
    if not found:
        return None
    _, actor, t = max(found)
    return actor, t


def _hold_reason_exists(pr: int, label_t: str) -> bool:
    """Did a trusted account write a comment naming `needs-human-review` at or
    just before the label was applied? RAISES RuntimeError on a failed read."""
    applied = _utc(label_t)
    if applied is None:
        raise RuntimeError(f"unreadable label time {label_t!r}")
    out = gh("api", f"repos/{REPO}/issues/{pr}/comments", "--paginate", "--jq",
             '.[] | {u: .user.login, t: .created_at,'
             ' m: (.body | contains("needs-human-review"))}')
    owner = REPO.split("/")[0]
    for line in out.splitlines():
        try:
            c = json.loads(line)
        except ValueError:
            continue
        if not isinstance(c, dict) or not c.get("m"):
            continue
        if c.get("u") not in _VERDICT_AUTHORS and c.get("u") != owner:
            continue
        when = _utc(c.get("t"))
        if when is not None and when >= applied - _REASON_SLACK:
            return True
    return False


def unexplained_hold(pr: int, hours: float) -> dict | None:
    """A stall dict when the loop put `needs-human-review` on PR `pr` and no
    comment says why, else None (#456). RAISES RuntimeError when either read fails.

    A hold with no stated reason is a hold nobody can rule on: chief and the owner
    see a label, not a cause. `agent-merge` always writes the reason first, so a
    missing one means some other path applied the label. Only a LOOP-applied
    label is judged; a person's is theirs to explain.
    """
    event = _label_application(pr)
    if event is None or event[0] not in _HOLD_APPLIERS:
        return None
    held = age_hours(event[1])
    if held < hours:
        return None
    if _hold_reason_exists(pr, event[1]):
        return None
    bpaths = boundary_paths(pr)
    return dict(
        kind="hold-without-reason", pr=pr, age_h=round(held, 1),
        detail=(f"needs-human-review applied by {event[0]} {held:.0f}h ago with no "
                f"comment saying why; the diff touches "
                f"{', '.join(sorted(bpaths)) or 'paths that could not be read'}. "
                f"Say which hold it is, or remove the label."),
        boundary_paths=sorted(bpaths), checks={})


def head_pushed_hours_ago(pr: int) -> float | None:
    """Hours since this PR's head commit. None if it cannot be read."""
    try:
        out = json.loads(gh("pr", "view", str(pr), "--repo", REPO, "--json", "commits"))
    except RuntimeError:
        return None
    commits = out.get("commits") or []
    if not commits:
        return None
    return age_hours(commits[-1].get("committedDate") or "")


def conflict_age(pr: int, pr_age: float, head_sha: str) -> float:
    """An UPPER BOUND, in hours, on how long this PR has been CONFLICTING (#457).

    THE DEFECT. `pr-conflicting` was stamped with the PR's own age. A PR can be
    days old and conflicted for an hour -- `main` moves under every open branch
    -- and `steward-ineffective` escalates at 18h on the premise that the steward
    "had at least three runs and cleared nothing". Measured on #410: 79h old,
    conflicted ~1h, and the detector told the steward to ESCALATE TO CHIEF for
    "outliving 3+ runs" of a conflict that had existed for one.

    GitHub exposes no "became conflicting at" timestamp, so this takes the
    SMALLEST of three facts, each of which the conflict cannot be older than:

      1. the PR's age;
      2. the newest check-run `started_at` on the head SHA. `pull_request`
         workflows run against the MERGE REF, which GitHub cannot compute while
         the PR conflicts (see the no-checks arm in `find_stalls`), so a check
         that STARTED on this head proves the PR was mergeable at that moment;
      3. the head commit's age, when the head has more than one parent. A merge
         of `main` resolved any conflict that existed when it was made.

    A BOUND, not a measurement, and where it is wrong it is wrong SMALL: a
    `workflow_dispatch` or rerun is not merge-ref bound and can start a check on
    a head that already conflicts, and a merge of something other than `main`
    proves nothing about `main`. Either makes the bound younger than the true
    conflict, so `steward-ineffective` can fire LATE and never early -- a delayed
    escalation, not a false one. The 18h threshold is untouched. `agent-merge`'s own `merge` check run is left
    out for the reason `find_stalls` leaves it out of `checks`: it is not a
    gate, and the sweep can start one on a conflicting head.

    NEVER RAISES. A bound that cannot be read is skipped and the others stand;
    all unreadable gives `pr_age`, which is the previous behaviour exactly.
    """
    bounds = [pr_age]
    try:
        out = gh("api", f"repos/{REPO}/commits/{head_sha}/check-runs", "--paginate", "--jq",
                 r'.check_runs[] | "\(.name)\t\(.started_at)"')
        started = []
        for ln in out.splitlines():
            name, _, ts = ln.partition("\t")
            if name != "merge" and ts and ts != "null":
                started.append(ts)
        if started:
            bounds.append(age_hours(max(started)))
    except Exception:  # noqa: BLE001 - see docstring: a skipped bound, never a crash
        pass
    try:
        meta = json.loads(gh("api", f"repos/{REPO}/commits/{head_sha}",
                             "--jq", "{parents: (.parents | length)}"))
        parents = int(meta.get("parents", 1))
        if parents > 1:
            head_age = head_pushed_hours_ago(pr)
            if head_age is not None:
                bounds.append(head_age)
    except Exception:  # noqa: BLE001 - same
        pass
    return max(0.0, min(bounds))


def post_verdict_commits(pr: int, fail_age: float) -> tuple[int, int] | None:
    """`(non_merge, merge)` counts for commits newer than the verdict.

    WHY THIS EXISTS: "the head is newer than the verdict" is NOT "the findings
    were fixed", and `qa-fail-refixed` used to assert the second from the first.
    Measured 2026-10-20 on PRs #418 and #419: the only commits after their
    verdicts were `Merge origin/main` clearing a conflict, so both were routed as
    refixed, and the routed comment would have told a QA round that the fix had
    landed. A round on unaddressed findings returns the same FAIL at full cost.

    Merge-ness comes from the PARENT COUNT via the commits API, not from a
    headline starting with "Merge" -- a commit can say anything. Returns None
    when the parents cannot be read, so the caller hedges instead of guessing.
    """
    try:
        out = json.loads(gh("pr", "view", str(pr), "--repo", REPO, "--json", "commits"))
    except RuntimeError:
        return None
    newer = [c for c in (out.get("commits") or [])
             if (age_hours(c.get("committedDate") or "") or 0) < fail_age]
    if not newer:
        return (0, 0)
    merge = non_merge = 0
    for c in newer:
        sha = c.get("oid")
        if not sha:
            return None
        try:
            meta = json.loads(gh("api", f"repos/{REPO}/commits/{sha}",
                                 "--jq", "{parents: (.parents | length)}"))
        except RuntimeError:
            return None
        if int(meta.get("parents", 1)) > 1:
            merge += 1
        else:
            non_merge += 1
    return (non_merge, merge)


def find_stalls(hours: float) -> list[dict]:
    stalls: list[dict] = []

    prs = json.loads(gh("pr", "list", "--repo", REPO, "--state", "open", "--limit", "50",
                        "--json", "number,title,isDraft,labels,headRefName,headRefOid,"
                        "createdAt,updatedAt,mergeable,author,isCrossRepository"))

    for pr in prs:
        n, age = pr["number"], age_hours(pr["createdAt"])
        # NOT OURS, NOT OUR STALL. `steward.md` already says so; here the steward is
        # never handed one. scripts/dispatch_cycle.sh refuses it too.
        login = str((pr.get("author") or {}).get("login") or "")
        login = f"{login[4:]}[bot]" if login.startswith("app/") else login
        if pr.get("isCrossRepository") or (login and login not in LOOP_BOTS and login != REPO.split("/")[0]):
            print(f"  (PR #{n}: opened from outside the loop -- not this loop's to drive)")
            continue
        # A HELD PR THAT IS READY FOR CHIEF IS NOT TOO YOUNG (2026-11-08). The
        # age gate exists so a PR still being built is not called stuck. A PR
        # held by `needs-human-review` with `qa-pass` and no `qa-fail` has
        # nothing left to build; only chief's ruling remains. `agent-merge` now
        # dispatches the steward the moment it applies the hold, and with the
        # 4h gate in front that dispatch saw nothing. Every other young PR is
        # still skipped, and this one only reaches the boundary arm (below).
        young_held = (age < hours and not pr["isDraft"]
                      and {"needs-human-review", "qa-pass"} <= {l["name"] for l in pr["labels"]}
                      and not {"qa-fail", "chief-cleared"} & {l["name"] for l in pr["labels"]})
        if age < hours and not young_held:
            continue
        # The owning issue, taken from the branch name rather than guessed. The
        # steward routes on this, so leaving it to be inferred downstream is how
        # a dispatch lands on the wrong issue. `grep`-equivalent, not GNU sed:
        # `\+` is a GNU extension and matched nothing on BSD twice this week.
        #
        # ALL THREE CYCLE NAMESPACES, not just `issue/` -- fixed 2026-10-25.
        # Every routed action in steward.md's table is "dispatch a cycle at the
        # owning issue", so a `None` here is not a missing field, it is a stall
        # the steward can SEE and cannot ACT on. Measured the day this changed:
        # #521 and #524 sat `no-qa-verdict` for 21h with green gates and no
        # verdict either way, the steward ran at least three times against
        # both, cleared neither, and `steward-ineffective` escalated both to
        # chief -- which would have ruled the same un-dispatchable answer on
        # every run. The PRs were not held by any judgment; their branches were
        # called `partial/` and this regex returned nothing.
        #
        # NOT `^[a-z]+/(\d+)`: that matches `measurements/40140256532-1` and
        # yields issue 40140256532, so a measurement PR open long enough to be
        # judged stalled would route a dispatch at an issue that does not
        # exist. The namespaces are enumerated because only these three carry
        # an issue number by construction (agent-cycle/build.md Step 4).
        m = re.match(r"^(?:issue|partial|fix)/(\d+)", pr["headRefName"] or "")
        issue = int(m.group(1)) if m else None
        labels = {l["name"] for l in pr["labels"]}
        # A HOLD NOBODY EXPLAINED (#456). Additive, not an `elif` arm: the PR is also
        # judged by the arms below and a hold-without-reason is a second finding about
        # it, not instead of one. Could-not-ask is NEVER no-reason: a failed read says
        # so and asserts nothing, or an API blip would report a missing reason on every
        # held PR. Deliberately in neither OBLIGED_* set; the steward routes it.
        if "needs-human-review" in labels:
            try:
                held = unexplained_hold(n, hours)
            except RuntimeError as exc:
                print(f"  (PR #{n}: could not read the hold's timeline or comments "
                      f"({exc}) — not asserting a missing reason)")
                held = None
            if held:
                held.update(issue=issue, labels=sorted(labels))
                stalls.append(held)
        # Overtaken, not stalled (#1675). Before every arm so both `pr-conflicting`
        # arms are covered at one site; a note and not a kind for the reason given at
        # the closed-owner draft arm below (exit 1 runs the steward).
        if pr.get("mergeable") == "CONFLICTING" and superseded_measurement_pr(n, pr["createdAt"]):
            print(f"  (PR #{n}: CONFLICTING, measurements-only, superseded by a newer "
                  f"'measurement <date>' commit on main -- overtaken, not stalled; close the PR)")
            continue
        # `merge` is agent-merge's own check run; it is not a gate.
        checks = {k: v for k, v in latest_checks(pr["headRefOid"]).items() if k != "merge"}
        green = bool(checks) and all(v == "success" for v in checks.values())
        pushable = agent_pushable(n)
        if young_held and not green:
            continue
        # Overtaken, not stalled, for a NON-draft PR too (#2102, #2110; the draft arm
        # below is #1594). Measured 2026-12-20..23: PR #2032 was CONFLICTING and green,
        # its issue #2030 CLOSED by merged #2033; it re-fired `no-qa-verdict` and
        # `steward-ineffective` every run and woke chief on a PR only a human can close.
        # A note and not a kind, for the reason given at the draft arm (exit 1 runs the
        # steward). SCOPED to the three arms that name unlabelled work -- no `qa-pass`
        # or `qa-fail`, so `mergeable-but-open`, `boundary-hold-clearable` and the
        # `qa-fail-*` kinds are untouched -- and the lookup is made only for a PR that
        # would otherwise report one of them (CONFLICTING, no checks, or all green), so
        # a healthy PR costs no `gh` call. A CONFLICTING `qa-pass` PR on a closed issue
        # therefore still reports. `issue_is_closed` fails toward reporting.
        if (not pr["isDraft"] and issue is not None
                and labels.isdisjoint({"qa-pass", "qa-fail"})
                and (pr.get("mergeable") == "CONFLICTING" or not checks or green)
                and issue_is_closed(issue)):
            print(f"  (PR #{n}: owning issue #{issue} is CLOSED -- overtaken, "
                  f"not stalled; close the PR)")
            continue

        if pr["isDraft"] and "qa-fail" in labels:
            # A DRAFT HELD OPEN BY A VERDICT IS NOT A DRAFT NOBODY READIED, and
            # conflating them would have had the loop open a gate somebody shut
            # on purpose. `draft-never-readied` routes to "dispatch a cycle,
            # which runs QA, READIES THE PR and labels it" -- correct for a
            # cycle that died before readying, and catastrophic here.
            #
            # Measured 2026-10-20 on #425: a draft carrying `qa-fail` whose
            # independent round found a live exploitable XSS and said in as many
            # words that it should stay a draft until the sink is escaped. The
            # draft IS the gate. Readying it makes it eligible for pr-gates and
            # then for agent-merge.
            #
            # Checked BEFORE the draft branch, not inside it, because the
            # ordering is the whole defect: `isDraft` was first in the chain, so
            # the label could never be reached.
            stalls.append(dict(
                kind="draft-held-by-qa-fail", pr=n, issue=issue, age_h=round(age, 1),
                detail=(f"draft for {age:.0f}h carrying qa-fail — the draft is the gate, not an "
                        f"oversight. Fix the findings; do NOT ready it."),
                checks=checks, labels=sorted(labels), agent_pushable=pushable))
        elif pr["isDraft"]:
            # /agent-cycle opens the PR in draft BEFORE QA, deliberately, so the
            # work survives the runner. Nothing used to take it out. A draft
            # cannot merge and GitHub reports nothing about why. (PR #303, #321.)
            if issue is not None and issue_is_closed(issue):
                # Overtaken, not stalled (#1594). A note and not a new kind: main()
                # exits 1 on ANY stall and exit 1 is what runs the steward, so a
                # kind would still wake it. Printed, never silent, and the stall
                # returns on the next run if the issue is reopened.
                print(f"  (draft #{n}: owning issue #{issue} is CLOSED -- overtaken, "
                      f"not stalled; close the PR)")
            else:
                stalls.append(dict(kind="draft-never-readied", pr=n, issue=issue, age_h=round(age, 1),
                                   detail=f"draft for {age:.0f}h; gh pr ready was never run",
                                   checks=checks, labels=sorted(labels), agent_pushable=pushable))
        elif ("needs-human-review" in labels and "qa-pass" in labels
              and "qa-fail" not in labels and "chief-cleared" not in labels and green):
            # `needs-human-review` MEANS "CHIEF DECIDES" -- user, 2026-11-01.
            #
            # Their words, verbatim: "anything that is labeled as
            # needs-human-review, should be decided by chief".
            #
            # So the label's MEANING changed, not its mechanism. It still holds
            # the merge -- there has to be something to decide -- but the
            # decision is routed to chief instead of to the owner. The label
            # keeps its name deliberately: it is spelled in `agent-merge.yml`'s
            # sweep filter, its `QA verdict` step, `agent-work.yml`,
            # `steward.md`, `chief.md`, `README.md` and here, and this repo has
            # already paid for one rule living in six places (the `issue/*`
            # branch-name coupling, 2026-10-25). Renaming it is a separate
            # change from granting the authority.
            #
            # THERE IS NO LONGER A `human-only` ARM. It was reached when a
            # boundary path fell outside chief's Shape C, and before that when
            # `CHIEF_DECIDABLE` was prompts/ and knowledge/ only. Both of those
            # routed work to one person, which is what #610 and this grant
            # exist to stop. `kind` keeps the name `boundary-hold-clearable`
            # for the same reason the label does -- `steward.md` and
            # `agent-steward.yml` both match on it.
            #
            # WHAT WAS GIVEN UP, recorded rather than deleted, because it is
            # the argument against this grant: "The other five are not
            # decidable by an agent for blast radius, not seniority: a workflow
            # edit can grant the loop powers, and email/notify reach real
            # people." The owner has overridden that knowingly.
            #
            # An UNREADABLE diff still routes to chief rather than to the
            # owner. `boundary_paths` returns an empty set on any failure, and
            # chief's documented `insufficient-evidence` return is the right
            # answer to a diff it cannot read -- recorded as a ruling comment,
            # which is what keeps it auditable and stops it being re-decided
            # silently every sweep.
            bpaths = boundary_paths(n)
            stalls.append(dict(
                kind="boundary-hold-clearable",
                pr=n, issue=issue, age_h=round(age, 1),
                detail=(f"needs-human-review for {age:.0f}h with qa-pass and green gates; "
                        f"CHIEF decides this one (user grant 2026-11-01) — it touches "
                        f"{', '.join(sorted(bpaths)) or 'paths that could not be read'}. "
                        f"A ruling comment naming the head SHA plus `chief-cleared` "
                        f"releases it; the clearance does not survive a push."),
                boundary_paths=sorted(bpaths),
                checks=checks, labels=sorted(labels),
                agent_pushable=pushable))
        elif pr.get("mergeable") == "CONFLICTING" and checks:
            # CONFLICTING IS TESTED BEFORE `qa-pass and green` (#616), and the
            # order is the whole fix. `and checks` limits this arm to a PR that
            # HAS check history; a CONFLICTING PR with none is the older arm's
            # below (see the next paragraph).
            #
            # `green` is computed from check runs on the HEAD SHA, which are
            # HISTORY: they stay green after `main` moves underneath the branch
            # and the PR becomes CONFLICTING. So a PR that was green with
            # `qa-pass` and then conflicted satisfied the branch below, and the
            # branch below says "the merge GATE has a defect".
            #
            # The routing table sends the two kinds to OPPOSITE actions:
            #   mergeable-but-open  do not touch the PR, diagnose the gate,
            #                       file an issue
            #   pr-conflicting      dispatch a cycle and run
            #                       scripts/merge_main_into_branch.py --push
            #
            # Measured on PR #608 (head 0880a6a) 2026-10-31: CONFLICTING/DIRTY,
            # labels qa-pass + qa:in-cycle, both gates green from 2026-10-30,
            # reported `mergeable-but-open` with no mention of the conflict.
            # `git merge-tree --write-tree --name-only origin/main <branch>`
            # conflicted in exactly one file, `scripts/mutate_behaviour_suite.py`
            # -- a mechanical class `merge_main_into_branch.py` handles. The gate
            # was CORRECT (`agent-merge` skips a CONFLICTING PR by design,
            # #403); the stall was plain unresolved conflict, and the steward
            # was sent to diagnose a gate that had nothing wrong with it.
            #
            # The CONFLICTING test that already existed sits under
            # `elif not checks:` below, and that branch is only reached when
            # NOTHING ever ran. A PR with green history and a later conflict
            # never gets there -- which is why this arm exists -- and the
            # converse holds too: a conflicting PR with NO checks is left to
            # that arm, whose detail ("no check will ever run") is true of it
            # and would be false of this one. The `and checks` above is what
            # keeps both details accurate; without it this arm swallows that
            # case and says "history on the head SHA" about a PR with no history.
            #
            # Emitted with `conflicting=True` and the same `kind` as that
            # branch, so `steward.md`'s routing table needs no new row: one
            # cause, one kind, one action, whatever the check history says.
            #
            # `age` IS REBOUND to the CONFLICT's age here (#457): the PR's own age
            # said nothing about how long it had conflicted, and fed
            # `steward-ineffective` a 79h-old PR conflicted for one hour. This
            # arm is the last of the chain, so nothing reads `age` after it.
            age = conflict_age(n, age, pr["headRefOid"])
            stalls.append(dict(
                kind="pr-conflicting", pr=n, issue=issue, age_h=round(age, 1),
                detail=(f"CONFLICTING for {age:.0f}h. Its checks may still read green -- they "
                        f"are history on the head SHA and `main` has moved since -- so this is "
                        f"NOT a gate defect: `agent-merge` skips a conflicting PR by design "
                        f"(#403). Resolvable by scripts/merge_main_into_branch.py unless the "
                        f"conflict is in a source file, which it refuses. A push that resolves "
                        f"it makes a new head, so a `qa-pass` bound to the old SHA needs a "
                        f"fresh round -- which is correct."),
                conflicting=True,
                checks=checks, labels=sorted(labels), agent_pushable=pushable))
        elif "qa-pass" in labels and "qa-fail" not in labels and green:
            # Every merge condition satisfied, AND the PR is not conflicting --
            # the branch above now takes that case (#616). If it is still open,
            # the gate read something it did not anticipate. (PR #319, nine
            # hours.)
            stalls.append(dict(kind="mergeable-but-open", pr=n, issue=issue, age_h=round(age, 1),
                               detail=f"qa-pass, every latest check green, open {age:.0f}h",
                               checks=checks, labels=sorted(labels), agent_pushable=pushable))
        elif not checks:
            # Zero checks is not "not yet green", it is "nothing ever ran", and
            # agent-merge refuses on it forever. (PR #303's action_required.)
            #
            # TWO CAUSES, OPPOSITE FIXES, and the detail line now says which.
            #
            # 1. CONFLICTING. `pull_request` workflows run against the MERGE REF
            #    (`refs/pull/N/merge`), which GitHub cannot compute while the PR
            #    has conflicts — so `synchronize` fires and NO run is created.
            #    Not a skipped run, not a failed one: nothing, with no event
            #    anywhere saying why. Reopening does not help; only resolving the
            #    conflict does. Measured on PR #325 on 2026-10-11: `opened` ran
            #    both gates, then two pushes after `main` moved underneath it
            #    produced zero runs, and the only check suite on the head was an
            #    unrelated app's. chief had already inferred this for PR #318
            #    ("a reopen alone will not give checks while the PR is
            #    conflicting") and was right.
            #
            # 2. CREATED BY GITHUB_TOKEN. The PR object exists but GitHub
            #    suppresses its events to stop a workflow triggering itself, so
            #    no push will ever give it checks. Only a human reopening it
            #    fires `reopened`. (PR #303, #318, #322.)
            #
            # Telling them apart is the difference between "resolve the
            # conflict" and "a human must reopen it", and the steward was
            # guessing.
            conflicting = pr.get("mergeable") == "CONFLICTING"
            why = ("the PR is CONFLICTING, so GitHub cannot build the merge ref "
                   "that `pull_request` workflows run against — pushes fire no "
                   "run at all. RESOLVE THE CONFLICT; reopening will not help."
                   if conflicting else
                   "mergeable, so the PR object itself is the problem: it was "
                   "most likely created by GITHUB_TOKEN, whose events GitHub "
                   "suppresses. A HUMAN must close and reopen it.")
            if conflicting:
                # A CONFLICT IS WORK, NOT A DECISION, and routing it through
                # `no-checks-ever` made it an escalation. That kind is
                # deliberately absent from `obliged` -- it covers the
                # GITHUB_TOKEN case, which no agent can rescue -- so a
                # conflicting PR woke chief to rule on `git merge origin/main`.
                #
                # Measured 2026-10-20: #418 and #419 both sat CONFLICTING with
                # independent verdicts on them, and both were cleared by hand in
                # minutes. `scripts/merge_main_into_branch.py` does the three
                # resolutions this repo produces mechanically and REFUSES
                # anything else, so the split is safe: a source-file conflict
                # still lands in front of a person.
                #
                # `age` IS REBOUND to the conflict's age (#457), as in the arm
                # above: the PR's age is not how long it has conflicted. The
                # `continue` below ends this iteration, so nothing reads it after.
                age = conflict_age(n, age, pr["headRefOid"])
                stalls.append(dict(
                    kind="pr-conflicting", pr=n, issue=issue, age_h=round(age, 1),
                    detail=(f"CONFLICTING for {age:.0f}h, so GitHub cannot build the merge ref "
                            f"and no check will ever run. Resolvable by "
                            f"scripts/merge_main_into_branch.py unless the conflict is in a "
                            f"source file, which it refuses."),
                    conflicting=True,
                    checks=checks, labels=sorted(labels), agent_pushable=pushable))
                continue
            stalls.append(dict(kind="no-checks-ever", pr=n, issue=issue, age_h=round(age, 1),
                               detail=f"open {age:.0f}h with no check runs at all — {why}",
                               checks={}, labels=sorted(labels), agent_pushable=pushable,
                               conflicting=conflicting))
        elif "qa-fail" in labels:
            # A VERDICT FOUND DEFECTS AND THE LOOP COULD NOT SEE IT. Until
            # 2026-10-20 every use of `qa-fail` in this file was a NEGATION
            # (`"qa-fail" not in labels`), so a PR carrying it matched no
            # detector at all and was invisible to the loop permanently --
            # which is the most common state a PR is ever in. Measured the
            # moment it was noticed: #410 fired `no-qa-verdict` and
            # `steward-ineffective` while unlabelled, and fired NOTHING once its
            # FAIL was recorded. Recording the verdict correctly hid the PR.
            #
            # Two states, two different actions, and the deciding fact is
            # whether the head moved AFTER the verdict:
            #
            #   head older than the label -> nobody fixed it. Dispatch a cycle
            #                                at the findings.
            #   head newer than the label -> somebody fixed it and no verdict
            #                                has seen the fix. Dispatch QA.
            #
            # Both are obliged actions an agent can perform, which is what keeps
            # this out of chief's lap: it is work, not a decision.
            fail_age = qa_fail_age(n)
            head_age = head_pushed_hours_ago(n)
            # THE ROUND JUDGED THIS EXACT HEAD (#678, #502). The verdict comment
            # names the sha it examined; when that is the head, nothing has been
            # pushed since, whatever the head's committedDate says -- a rebase
            # or a merge-forward gives a commit a date unrelated to when the
            # branch moved. Clamping `head_age` to the verdict's age (rather
            # than adding an arm) leaves the chain below, and the order its
            # comments justify, exactly as it was: the head is "not newer than
            # the verdict", so the freshness floor and the unaddressed arm
            # decide, and `qa-fail-refixed` cannot be reached. Prefix compare,
            # because the comment may carry a short sha. A sha the comment
            # lacks, or a comment by anyone but the QA identities, leaves this
            # False and the age comparison as it was.
            vsha = verdict_sha(n)
            at_head = bool(vsha and (pr["headRefOid"] or "").startswith(vsha))
            if at_head and fail_age is not None and head_age is not None \
                    and head_age < fail_age:
                head_age = fail_age
            if fail_age is None or head_age is None:
                # Could not read one of the two. Report it rather than guessing
                # a direction -- a wrong guess here dispatches the wrong agent
                # and burns a full cycle on it.
                stalls.append(dict(
                    kind="qa-fail-unreadable", pr=n, issue=issue, age_h=round(age, 1),
                    detail=(f"carries qa-fail but the verdict time or the head commit time "
                            f"could not be read, so whether a fix has landed is unknown"),
                    checks=checks, labels=sorted(labels), agent_pushable=False))
            elif head_age < fail_age:
                # NEWER IS NOT FIXED. Ask what the new commits actually are.
                split = post_verdict_commits(n, fail_age)
                if split is None:
                    stalls.append(dict(
                        kind="qa-fail-refixed", pr=n, issue=issue, age_h=round(fail_age, 1),
                        detail=(f"qa-fail {fail_age:.0f}h ago, head pushed {head_age:.0f}h ago — "
                                f"something landed after the verdict but its commits could not be "
                                f"classified, so whether it is a FIX or a merge is unknown. Read "
                                f"them before saying either. Dispatch QA only if a fix is there."),
                        checks=checks, labels=sorted(labels), agent_pushable=pushable))
                elif split[0] == 0 and split[1] > 0:
                    stalls.append(dict(
                        kind="qa-fail-unaddressed", pr=n, issue=issue, age_h=round(fail_age, 1),
                        detail=(f"qa-fail {fail_age:.0f}h ago; the only {split[1]} commit(s) since "
                                f"are MERGES, so the findings are unaddressed — a merge forward is "
                                f"not a fix. Dispatch a cycle to fix them, NOT a QA round, which "
                                f"would return the same FAIL at full cost."),
                        checks=checks, labels=sorted(labels), agent_pushable=pushable))
                else:
                    stalls.append(dict(
                        kind="qa-fail-refixed", pr=n, issue=issue, age_h=round(fail_age, 1),
                        detail=(f"qa-fail {fail_age:.0f}h ago, head pushed {head_age:.0f}h ago — "
                                f"{split[0]} non-merge commit(s) landed after the verdict and no "
                                f"round has seen them. Dispatch QA."),
                        checks=checks, labels=sorted(labels), agent_pushable=pushable))
            elif fail_age < hours:
                # A FRESH VERDICT WITH NOTHING PUSHED IS NOT A STALL -- and the
                # PLACEMENT of this branch is the whole of it. Its premise is
                # "nobody could have fixed it yet", so it may only be reached
                # once the `head_age < fail_age` arm above has ruled out a fix
                # having landed. That arm still reports one immediately.
                #
                # THAT ORDER WAS WRONG WHEN THIS FLOOR FIRST LANDED (#659) and
                # the defect reached `main`. The branch sat FIRST in the chain,
                # so a fix pushed inside the window was suppressed for the whole
                # window: `qa-fail-refixed` never fired, `qa-on-green` then
                # declined every `qa-fail` PR (it dispatches a re-fixed one since
                # #691, 2026-11-03), and the steward runs twice a day --
                # so "push a fix, earn a fresh round" silently became "push a
                # fix, wait four hours". Measured on PRs #649 and #654, whose
                # round-2 fixes went up ~2h after their verdicts and were
                # invisible to every path at once.
                #
                # THE ORIGINAL DEFECT, which still holds and is why the floor
                # exists. PR #649: QA wrote `qa-fail` at 16:39; this detector
                # reported `qa-fail-unaddressed` at 16:41 with fail_age 0.0h;
                # that kind is in `obliged`, so `agent-steward.yml` demanded
                # proof of an action; the steward correctly had none to take two
                # minutes after a verdict; and chief was woken to rule "not a
                # stall, normal operation". Three invocations, structurally
                # guaranteed, for a PR nobody could have fixed yet.
                #
                # Every other threshold in this file is `hours`; the verdict age
                # was the one quantity compared against nothing.
                #
                # Reported, never silent: a suppressed finding nobody can see is
                # how a detector starts lying by omission.
                print(f"  (PR #{n}: qa-fail is {fail_age:.1f}h old with nothing pushed "
                      f"since, under the {hours:.0f}h floor — not yet a stall)")
            else:
                stalls.append(dict(
                    kind="qa-fail-unaddressed", pr=n, issue=issue, age_h=round(fail_age, 1),
                    detail=(f"qa-fail {fail_age:.0f}h ago and nothing pushed since ("
                            + (f"the verdict names this exact head, {vsha[:8]}"
                               if at_head else f"head is {head_age:.0f}h old")
                            + ") — the findings are unaddressed. Dispatch a cycle at them."),
                    checks=checks, labels=sorted(labels), agent_pushable=pushable))
        elif "qa-pass" not in labels and "qa-fail" not in labels and green:
            # Gates green and no verdict either way: the cycle did not reach QA.
            # Distinct from the above because the fix is a QA dispatch, not a
            # pipeline repair. (PR #315, #318, #321.)
            stalls.append(dict(kind="no-qa-verdict", pr=n, issue=issue, age_h=round(age, 1),
                               detail=f"gates green, no qa-pass or qa-fail after {age:.0f}h",
                               checks=checks, labels=sorted(labels), agent_pushable=pushable))

    # A `mergeable-but-open` STARVED BEHIND AN OWNER-AUTHORED FIX TO THE MERGE
    # WORKFLOW IS NOT A NEW MISREAD (#1387). Reclassified, still printed, and in
    # neither obliged set, so chief is not woken to re-rule #1352. The lookup is
    # lazy (one `gh` call, only when such a stall exists) and the fix PR itself
    # keeps its own kind. `is not None`, not truthiness: see the error path in
    # `owner_workflow_fix_in_flight`, which must stay None.
    fix_pr: int | None = None
    looked = False
    for st in stalls:
        if st["kind"] != "mergeable-but-open":
            continue
        if not looked:
            fix_pr, looked = owner_workflow_fix_in_flight(), True
        if fix_pr is not None and st["pr"] != fix_pr:
            st.update(
                kind="merge-starved-owner-blocked", agent_pushable=False,
                detail=(f"{st['detail']}; starved behind PR #{fix_pr}, the owner's open "
                        f"qa-pass fix to agent-merge.yml (chief ruled #1352: the owner's act "
                        f"is merging it). Not an obliged action."))

    # THE WATCHER IS NOT WATCHED. This condition is the answer to "if the steward
    # did not act, why did nothing notice".
    #
    # The steward runs 09:00 and 15:00 UTC. A stall it is capable of clearing —
    # a draft needing a cycle, a missing QA verdict — that is still here after
    # three of its runs means the steward SAW it and achieved nothing. Measured
    # 2026-10-10/11: runs 38061473379 and 38078264987 both diagnosed PR #321,
    # #318 and #315 correctly, dispatched nothing, and concluded success. Green
    # twice, pipeline still stopped. That is the defect the steward exists to
    # catch, committed by the steward.
    #
    # `chief` cannot notice this itself: it is invoked only by escalation and
    # cannot initiate, deliberately. So the detector notices, because
    # deterministic code is the one part of this system that cannot report
    # success having done nothing. It escalates PAST the steward to `chief`,
    # which holds the precedence for deciding what to do about it.
    #
    # 18h, not a run count, and the reason matters more than I first wrote.
    #
    # The first version said "three scheduled runs fit in 18 hours". That is not
    # reliable: GitHub delays free-tier crons by hours. Measured — the steward's
    # `0 9,15 * * *` fired at 14:54 and 19:03, and agent-work's `0 23 * * *`
    # fired at 02:09 and 01:38, each roughly three hours late. A run count
    # inferred from wall-clock is therefore a guess.
    #
    # The condition stands on its own without that inference: a stall the
    # steward is able to clear, still present 18 hours later, is unresolved
    # regardless of how many runs saw it. That is the signal — persistence, not
    # attendance.
    #
    # Still a duration rather than a cross-reference of run history, because
    # reading that history needs the Actions API, and the agent's own token 403s
    # on it (#323). A detector that can fail on a permission is how the
    # measurement arm stayed silent for its entire life.
    # `age_h` is the PR's age for every kind here EXCEPT `pr-conflicting`, where
    # it is `conflict_age`'s bound on how long the conflict has existed (#457):
    # "persistence" is only true of the thing that persisted, and a PR's age is
    # not a conflict's age.
    STEWARD_CLEARABLE = {"draft-never-readied", "no-qa-verdict",
                         "qa-fail-unaddressed", "qa-fail-refixed",
                         "draft-held-by-qa-fail", "pr-conflicting"}
    # A ruling by chief at the PR's CURRENT head is the end of the matter until
    # a push changes it (#2296): `steward-ineffective` and `human-owned-stall`
    # exist to wake chief, and chief has answered. The underlying stall stays
    # listed, so the hold remains visible, but it is marked `chief_ruled` and so
    # leaves the obliged set too (#2302): `obliged_actions` is what the steward's
    # accountability step reads to wake chief. One lazy lookup per PR, memoised.
    heads = {p["number"]: p.get("headRefOid") or "" for p in prs}
    ruled: dict[int, bool] = {}

    def ruled_at_head(pr_n: int) -> bool:
        if pr_n not in ruled:
            ruled[pr_n] = chief_ruled_at_head(pr_n, heads.get(pr_n, ""))
        return ruled[pr_n]

    for st in list(stalls):
        if st["kind"] in STEWARD_CLEARABLE and (st["age_h"] or 0) > 18 \
                and st.get("agent_pushable", True):
            if ruled_at_head(st["pr"]):
                print(f"  (PR #{st['pr']}: chief already ruled at this head -- not "
                      "waking chief or the steward again until a push)")
                st["chief_ruled"] = True
                continue
            stalls.append(dict(
                kind="steward-ineffective", pr=st["pr"], issue=st["issue"],
                age_h=st["age_h"],
                detail=(f"PR #{st['pr']} has been `{st['kind']}` for {st['age_h']:.0f}h. "
                        "The steward has had at least three scheduled runs in that window "
                        "and cleared nothing. ESCALATE TO CHIEF (Shape B) rather than "
                        "repeating the diagnosis."),
                checks=st["checks"], labels=st["labels"]))

    # A stall whose BRANCH no agent can update. Reported, but NOT as
    # `steward-ineffective`: the steward is not ineffective for declining work
    # it is structurally refused. Distinguishing these is chief's
    # recommendation 2 from the 2026-10-11 ruling, and it is what stops the
    # same un-pushable PR waking chief twice a day forever.
    #
    # WHAT IS AND IS NOT IRREDUCIBLE HERE -- narrowed 2026-11-01 (#610).
    # The App token is refused the `workflows` permission, so AUTHORING a
    # commit on such a branch is genuinely impossible for any agent. Nothing
    # else about these PRs is:
    #
    #   judging the diff   a QA round reads and labels; it pushes nothing, so
    #                      the refused permission never comes into it. The old
    #                      detail said "a human records the verdict", which was
    #                      never true -- `qa_verdict.sh` writes the label with
    #                      `github.token`.
    #   clearing the hold  chief's, since the user widened Shape C to the whole
    #                      boundary on 2026-11-01.
    #   merging            `agent-merge` merges with `github.token`, NOT the
    #                      App token, and that token carries `contents: write`.
    #
    # So this kind means one thing only: if the diff needs CHANGING, a human or
    # a Claude session has to push it. Saying more than that is what kept three
    # green PRs waiting on a person for a permission that was never in the way.
    for st in list(stalls):
        if st["kind"] in STEWARD_CLEARABLE and (st["age_h"] or 0) > 18 \
                and not st.get("agent_pushable", True):
            if ruled_at_head(st["pr"]):
                print(f"  (PR #{st['pr']}: chief already ruled at this head -- not "
                      "re-routing to chief until a push)")
                st["chief_ruled"] = True
                continue
            stalls.append(dict(
                kind="human-owned-stall", pr=st["pr"], issue=st["issue"],
                age_h=st["age_h"],
                detail=(f"PR #{st['pr']} has been `{st['kind']}` for {st['age_h']:.0f}h and "
                        "its diff touches `.github/workflows/**`, which the App's token is "
                        "refused on, so no agent can PUSH to this branch. That is the only "
                        "irreducible part. ROUTE TO CHIEF: a QA round can still judge the "
                        "diff and `qa_verdict.sh` can still label it, and chief clears the "
                        "boundary hold and lets `agent-merge` take it. Escalate to a human "
                        "only if the diff itself has to change."),
                checks=st["checks"], labels=st["labels"], agent_pushable=False))

    # A dead trigger leg. agent-merge's `workflow_run` leg failed 100% of the
    # time since it was written and nobody noticed, because its
    # `pull_request_target` leg worked and merges kept happening. A leg that
    # never succeeds is broken, not idle.
    for wf, leg in (("agent-merge.yml", "workflow_run"), ("agent-merge.yml", "pull_request_target")):
        try:
            runs = json.loads(gh("run", "list", "--repo", REPO, "--workflow", wf,
                                 "--limit", "40", "--json", "event,conclusion,createdAt"))
        except RuntimeError:
            continue
        leg_runs = [r for r in runs if r["event"] == leg]
        if leg_runs and not any(r["conclusion"] == "success" for r in leg_runs):
            stalls.append(dict(kind="dead-trigger-leg", pr=None, issue=None, age_h=None,
                               detail=f"{wf}: the `{leg}` leg has {len(leg_runs)} runs and zero successes",
                               checks={}, labels=[]))

    return stalls


#: Kinds whose action is a DISPATCH of a cycle. An agent must be able to push
#: the branch for the dispatch to do anything, hence the `agent_pushable` filter
#: in `obliged_actions`.
OBLIGED_PUSH_KINDS = frozenset({
    "draft-never-readied", "no-qa-verdict", "mergeable-but-open",
    "steward-ineffective", "qa-fail-unaddressed", "qa-fail-refixed",
    "draft-held-by-qa-fail", "pr-conflicting"})

#: Kinds whose action is a RULING, not a push (#709). `chief` clears a
#: trust-boundary hold by commenting `chief-cleared at <sha>` and labelling; it
#: pushes nothing, and `agent-merge` merges with `github.token`.
#:
#: THE DEFECT, MEASURED 2026-11-04 on PR #706: this kind was emitted (so the
#: stall printed) and absent from the obliged set, so `OBLIGED_ACTIONS=0`,
#: `agent-steward.yml`'s accountability step exited at `demanded == 0` and never
#: woke chief. Three steward runs were green over seven hours and the one role
#: granted this queue (CLAUDE.md, 2026-11-01) was never invoked.
#:
#: IT IS NOT FILTERED BY `agent_pushable`, on purpose. That filter exists
#: because a dispatched cycle cannot push to a `.github/workflows/**` branch.
#: Chief is not a cycle and does not push, and a workflow PR is exactly the kind
#: of hold the 2026-11-01 grant widened chief's queue to. Filtering would leave
#: those holds unwoken -- the same bug for the PRs that matter most.
OBLIGED_RULING_KINDS = frozenset({"boundary-hold-clearable"})


def obliged_actions(stalls: list[dict]) -> list[dict]:
    """The stalls that oblige an action some agent can actually perform.

    `agent-steward.yml` reads `OBLIGED_ACTIONS=<len>` of this and wakes `chief`
    when it is non-zero and the steward acted on none of it.

    A push-kind stall marked `chief_ruled` (chief ruled at the PR's current head,
    #2302) is listed but not obliged: waking chief again has no possible act until
    a push changes the head. A ruling kind is never dropped here -- a hold needs a
    new ruling only when the head moves, which `chief_ruled_at_head` already keys on.
    """
    return [x for x in stalls
            if x["kind"] in OBLIGED_RULING_KINDS
            or (x["kind"] in OBLIGED_PUSH_KINDS and x.get("agent_pushable", True)
                and not x.get("chief_ruled"))]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hours", type=float, default=DEFAULT_HOURS,
                    help=f"how old before a PR counts as stalled (default {DEFAULT_HOURS})")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv[1:])

    print("Pipeline stall detector — deterministic, no model")
    print(f"  repo {REPO}, threshold {args.hours}h\n")

    try:
        stalls = find_stalls(args.hours)
    except Exception as exc:  # noqa: BLE001 — any failure means "cannot determine"
        print(f"COULD NOT VERIFY (exit 2) — {type(exc).__name__}: {exc}")
        print("This is NOT a pass. The pipeline may be stalled and unobserved.")
        return 2

    if args.json:
        print(json.dumps(stalls, indent=2))

    # THE OBLIGED COUNT, emitted from here on purpose.
    #
    # `agent-steward.yml` used to re-derive this with its own grep over the JSON,
    # which meant the routing table existed in three places — steward.md, this
    # script, and a regex in YAML — and the YAML copy silently disagreed the
    # moment `human-owned-stall` was added: it went on counting #315's
    # `no-qa-verdict` as demanding an action no agent can take, which wakes chief
    # twice a day to rule the same thing. One source, read by the step.
    #
    # A stall is obliged only if its kind routes to an action AND an agent can
    # actually perform it. `no-checks-ever` and `dead-trigger-leg` are absent:
    # they route to an escalation or an issue, not a dispatch.
    obliged = obliged_actions(stalls)
    print(f"OBLIGED_ACTIONS={len(obliged)}")
    # RULINGS ONLY CHIEF CAN MAKE (2026-11-06). The accountability step treated
    # an in-flight cycle as "nothing for chief to add", which is true for a
    # dispatch the queue will carry and false for a trust-boundary hold: no
    # cycle and no queue entry clears one. #706 sat held 52h, QA PASS bound to
    # its head, while every steward run stood down behind a running QA round.
    print(f"CHIEF_RULINGS={sum(1 for x in obliged if x['kind'] in OBLIGED_RULING_KINDS)}")

    if not stalls:
        # Say it explicitly. A detector that prints nothing when it finds
        # nothing is indistinguishable from one that did not run.
        print("PASS — no stall detected. Checked: drafts never readied, "
              "mergeable-but-open, PRs with no checks, missing QA verdicts, "
              "dead trigger legs, holds with no stated reason, and stalls no agent can clear.")
        return 0

    for s in stalls:
        where = f"PR #{s['pr']}" if s["pr"] else "workflow"
        owns = f"(issue #{s['issue']})" if s.get("issue") else ""
        print(f"STALL  {s['kind']:22} {where:10} {owns:14} {s['detail']}")
        if s["checks"]:
            print(f"       checks: {', '.join(f'{k}={v}' for k, v in sorted(s['checks'].items()))}")

    ineffective = [x for x in stalls if x["kind"] == "steward-ineffective"]
    print(f"\nFAIL - {len(stalls)} stall(s). The pipeline is not flowing.")
    if ineffective:
        print(f"       {len(ineffective)} of them have outlived three steward runs: "
              "ESCALATE TO CHIEF (Shape B). Diagnosing again is the loop that "
              "produced this finding.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
