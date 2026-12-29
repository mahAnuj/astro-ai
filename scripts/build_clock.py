#!/usr/bin/env python3
"""A build pushes and opens its PR by minute 45, and leaves the judging to a separate QA round (#821).

WHY
---
`claude-code-action` mints one GitHub token when the agent starts, and it expires after an hour.
Past that, nothing the build does can be pushed or posted: the work waits for the rescue step at
the end of the job. Measured 2026-12-10 to 12-24, on 218 build runs:

  * 79 ran past 60 minutes, and 14 hit the job's two-hour limit. 0 of 41 QA and fix runs did.
  * 50 of the 78 PRs they made were opened only by the rescue step.
  * 5 of the 78 got a verdict inside the run, and since 2026-12-23 no such verdict lets a PR
    merge: `qa-on-green` starts a separate round for every PR whatever the build did.
  * 52 of the 78 had their first commit by minute 45.

So a QA round started late in a build costs the most and counts for the least.

THE RULE
--------
Past LIMIT_MIN minutes a build starts no `qa` agent. It pushes, opens its PR ready for review, and
ends. `qa-on-green` sends a QA round once the gates are green, as it already does.

  status   one line on the clock, or nothing outside a build. scripts/pre_qa_check.py prints it.
  hook     a Claude Code PreToolUse hook on `Agent` and `Bash` (.claude/settings.json), which also
           runs for the agents a build dispatches. Exit 2 stops the call and says what to do
           instead. It stops a `qa` dispatch past the limit, a local mutation sweep at any time,
           and past the limit a run of the whole suite or a wait.

WHY THE BASH HALF (2026-12-25): the build for #2179 ran 91 minutes with this clock on. Its engineer
had the code done at minute 24, then waited 67 minutes for its own sweep and four runs of the whole
suite. Only the lead read the clock, and the lead was waiting for the engineer. GitHub runs both on
every PR. `scripts/prove_rows.py` proves the rows a change adds in seconds.

agent-work.yml sets BUILD_STARTED_AT for a build only. A fix run has no clock here, and neither does
a person's own session.

A QA ROUND HAS ONE TOO (#2222, 2026-12-25). Run 51814695193, the round for PR #2200, took 87 minutes:
its `qa` agent ran `prove_rows.py` over 14 mutation files, the token had died at minute 60, the
verdict got HTTP 401, the run ended green, and the PR could not merge. A round is the one run where
QA_VERDICT_LOG is set (agent-work.yml exports it for `--qa-pr`), and that is how it is told apart.
Its start is the first hook call, written once to QA_VERDICT_LOG + ".started" in the runner's temp
directory. From QA_LIMIT_MIN the hook stops starting anything optional and slow: a `qa` dispatch, a
sweep, the whole suite, a wait, `prove_rows.py`. One Bash call is capped at ten minutes, so a round
that obeys ends near minute 50, inside the token's life. Everything that posts or reads still runs:
`qa_verdict.sh`, `gh`, `git` and a narrow pytest. Before the limit a round is refused nothing.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time

from outside_guard import printed

LIMIT_MIN = 45
ENV = "BUILD_STARTED_AT"
QA_LIMIT_MIN = 40
QA_LOG = "QA_VERDICT_LOG"

_ARGS = r"(?P<args>[^;&|\n)]*)"
_SWEEP = re.compile(r"python[\d.]*\s+(?:-\S+\s+)*\S*mutate_behaviour_suite\.py" + _ARGS)
_PYTEST = re.compile(r"(?:^|[;&|(\n]\s*|\buv run (?:-\S+ )*|\btimeout \S+ |-m )pytest\b" + _ARGS)
_PROVE = re.compile(r"python[\d.]*\s+(?:-\S+\s+)*\S*prove_rows\.py" + _ARGS)
_NARROW = re.compile(r"(?:^|\s)(?:-k|-h|--help|--version|--co|--collect-only|--lf|\S*(?:\.py|tests/\w)\S*)")
# A command that only posts or records: its first word, after an optional `cd <dir> &&`.
_POSTS = re.compile(r"\s*(?:cd\s+\S+\s*&&\s*)?(?:(?:bash\s+)?(?:\S*/)?qa_verdict\.sh|gh|git)(?=\s|$)")
_WAIT = re.compile(r"\b(?:until|while)\b[\s\S]*?\bdo\b[\s\S]*?\bsleep\b|\bsleep\s+(?:\d{3,}|[6-9]\d|\d+[mh])\b")

SWEEP_SAY = ("A build does not run the mutation sweep: it takes an hour here, and GitHub runs it on every PR (#821). "
             "Prove the rows you added with `uv run python scripts/prove_rows.py scripts/mutations/<area>.py`. "
             "`--preflight-only` is still fine.")

QA_SAY = ("This QA round has run {m} minutes, past its {limit}-minute clock (#2222): the token that posts the "
          "verdict dies at minute 60. Stop the optional checks. Post the verdict NOW with "
          "`scripts/qa_verdict.sh`, and list whatever did not finish as NOT RUN. The CI `mutants (0..11)` "
          "shards cover the rest. `gh`, `git`, `qa_verdict.sh` and a narrow pytest still run.")

WHAT_NOW = ("Do not dispatch `qa`. Commit, push the branch, open the PR ready for review (or `gh pr ready` a "
            "draft), say in it that QA has not run, and end the run. A separate QA round starts by itself "
            "once the gates are green.")


def minutes(env=os.environ, now: float | None = None) -> int | None:
    """Whole minutes since this build's agent started. None when this is not a build."""
    raw = env.get(ENV) or ""
    if not raw.isdigit():
        return None
    return max(0, int(((time.time() if now is None else now) - int(raw)) // 60))


def qa_minutes(env=os.environ, now: float | None = None) -> tuple[int, str]:
    """(minutes since this QA round's first hook call, "") or (0, "") when this is not a QA round.

    The start is the marker file's content: the first call creates it, exclusively, so two hooks
    racing cannot both set it. Any file trouble means no clock, never a blocked round."""
    log = env.get(QA_LOG) or ""
    if not log or env.get(ENV):
        return 0, ""
    now = time.time() if now is None else now
    marker = log + ".started"
    try:
        fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        try:
            with open(marker) as f:
                raw = f.read().strip()
        except OSError:
            return 0, ""
        # Empty or partial: a parallel hook is between create and write. That is minute 0.
        return (max(0, int((now - int(raw)) // 60)), QA_LOG) if raw.isdigit() else (0, QA_LOG)
    except OSError:
        return 0, ""
    try:
        with os.fdopen(fd, "w") as f:
            f.write(str(int(now)))
    except OSError:
        pass
    return 0, QA_LOG


def status(env=os.environ, now: float | None = None) -> str:
    m = minutes(env, now)
    if m is None:
        qm, kind = qa_minutes(env, now)
        if not kind:
            return ""
        if qm >= QA_LIMIT_MIN:
            return f"QA clock: {qm} min, past the {QA_LIMIT_MIN}-minute limit. " + QA_SAY.format(m=qm, limit=QA_LIMIT_MIN)
        return f"QA clock: {qm} of {QA_LIMIT_MIN} min. Start a long optional check only if it can finish before then."
    if m >= LIMIT_MIN:
        return f"build clock: {m} min, past the {LIMIT_MIN}-minute limit. {WHAT_NOW}"
    return f"build clock: {m} of {LIMIT_MIN} min. `qa` may be dispatched until then."


def slow(cmd: str) -> str | None:
    """`sweep`, `suite`, `wait` or `prove` for a command that would hold a build or a QA round up, else None."""
    cmd = printed(cmd)
    if any(not re.search(r"--preflight-only|--help|-h\b", s["args"]) for s in _SWEEP.finditer(cmd)):
        return "sweep"
    if any(not _NARROW.search(p["args"]) for p in _PYTEST.finditer(cmd)):
        return "suite"
    if _WAIT.search(cmd):
        return "wait"
    if any(not re.search(r"(?:^|\s)(?:--help|-h)\b", p["args"]) for p in _PROVE.finditer(cmd)):
        return "prove"
    return None


def _qa_hook(event: dict, given: dict, m: int) -> tuple[int, str]:
    if m < QA_LIMIT_MIN:
        return 0, ""
    if event.get("tool_name") == "Bash":
        cmd = str(given.get("command") or "")
        # QA finding on #2222: slow() scans quoted text, so a verdict note saying "full `uv run pytest`
        # NOT RUN" was refused at minute 50 -- the very wording qa.md asks for. Judge the first word only,
        # never the quotes: `bash -c '...prove_rows...'` still starts with `bash` and stays refused.
        if _POSTS.match(printed(cmd)):
            return 0, ""
        what = slow(cmd)
    else:
        what = "qa" if given.get("subagent_type") == "qa" else None
    return (2, QA_SAY.format(m=m, limit=QA_LIMIT_MIN)) if what else (0, "")


def hook(event: dict, env=os.environ, now: float | None = None) -> tuple[int, str]:
    m = minutes(env, now)
    given = event.get("tool_input")
    if not isinstance(given, dict):
        return 0, ""
    if m is None:
        qm, kind = qa_minutes(env, now)
        return _qa_hook(event, given, qm) if kind else (0, "")
    if event.get("tool_name") == "Bash":
        what = slow(str(given.get("command") or ""))
        if what == "sweep":
            return 2, SWEEP_SAY
        if what == "prove":       # a build's own rows: seconds, and the one thing it is told to run
            return 0, ""
        if what and m >= LIMIT_MIN:
            return 2, (f"This build has run {m} minutes, past the {LIMIT_MIN}-minute limit (#821), so nothing waits "
                       "any more. GitHub runs the whole suite on the PR. Commit what you have. If another agent "
                       "dispatched you, report back now, saying what was and was not run; it pushes and opens the PR.")
        return 0, ""
    if m < LIMIT_MIN or given.get("subagent_type") != "qa":
        return 0, ""
    return 2, f"This build has run {m} minutes, past the {LIMIT_MIN}-minute limit (#821). {WHAT_NOW}"


def main(argv: list[str], stdin=sys.stdin) -> int:
    if argv[1:] == ["status"]:
        print(status() or "not a build: no clock")
        return 0
    if argv[1:] == ["hook"]:
        try:
            event = json.load(stdin)
        except ValueError:
            return 0
        rc, say = hook(event if isinstance(event, dict) else {})
        if say:
            print(say, file=sys.stderr)
        return rc
    print("usage: build_clock.py status | hook")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
