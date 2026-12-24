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
  hook     a Claude Code PreToolUse hook on `Agent` (.claude/settings.json): exit 2 stops a `qa`
           dispatch past the limit and says what to do instead.

agent-work.yml sets BUILD_STARTED_AT for a build only. A QA round or a fix run has no clock here,
and neither does a person's own session.
"""
from __future__ import annotations

import json
import os
import sys
import time

LIMIT_MIN = 45
ENV = "BUILD_STARTED_AT"

WHAT_NOW = ("Do not dispatch `qa`. Commit, push the branch, open the PR ready for review (or `gh pr ready` a "
            "draft), say in it that QA has not run, and end the run. A separate QA round starts by itself "
            "once the gates are green.")


def minutes(env=os.environ, now: float | None = None) -> int | None:
    """Whole minutes since this build's agent started. None when this is not a build."""
    raw = env.get(ENV) or ""
    if not raw.isdigit():
        return None
    return max(0, int(((time.time() if now is None else now) - int(raw)) // 60))


def status(env=os.environ, now: float | None = None) -> str:
    m = minutes(env, now)
    if m is None:
        return ""
    if m >= LIMIT_MIN:
        return f"build clock: {m} min, past the {LIMIT_MIN}-minute limit. {WHAT_NOW}"
    return f"build clock: {m} of {LIMIT_MIN} min. `qa` may be dispatched until then."


def hook(event: dict, env=os.environ, now: float | None = None) -> tuple[int, str]:
    m = minutes(env, now)
    given = event.get("tool_input")
    if m is None or m < LIMIT_MIN or not isinstance(given, dict) or given.get("subagent_type") != "qa":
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
