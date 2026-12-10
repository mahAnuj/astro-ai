# The hourly liveness run dispatches one agent-merge sweep when it finds a ready PR

- **Date:** 2026-12-10
- **PR / issue:** #1759

## Why, measured

`scripts/liveness.py` already finds `ready-unmerged` (gates green, a trusted `QA: PASS` on the head,
no hold, more than 6h old) and files an issue naming the lever, "dispatch agent-merge". Nothing
acted on it. agent-merge has two edges, and both were slow or dead:

- **Schedule.** `gh api "repos/mahAnuj/astro-ai/actions/workflows/agent-merge.yml/runs?event=schedule"`
  on 2026-12-10 returned eight scheduled runs, newest first: 12-10 11:29, 12-09 23:14, 12-09 07:51,
  12-08 23:20, 12-08 11:44, 12-08 00:42, 12-07 11:23, 12-07 01:59 (UTC). The gaps are 8.5h to 15.4h,
  not the `*/30` the cron asks for; GitHub throttles it (#357).
- **`labeled`.** The `pull_request_target` leg is a `startup_failure` (#1687), so a `qa-pass` label
  starts nothing.

PR #1795 is the case as the architect's plan on #1759 records it: `qa-pass` and unmerged. I did not
re-read it (the PR read was refused by the CLI on the runner), so that is the plan's figure, not mine.

The change: when `find()` returns a `ready-unmerged` finding, `main()` runs
`gh workflow run agent-merge.yml --repo R --ref main` once, after the findings JSON is written.
`dispatch_merge_sweep` (modelled on `chief_clear.dispatch_sweep`, #759) first reads the last 20
agent-merge runs and skips when one is `queued`, `pending`, `waiting` or `requested`: agent-merge's
concurrency group keeps one pending run and does not cancel in-progress ones, so a dispatch over a
waiting run would cancel it. `in_progress` does not block; the dispatch queues behind it, and that
running sweep may predate the PASS. An unreadable runs list dispatches anyway. Both calls are
warning-only; the exit code stays `1 if findings else 0`, and a could-not-read run (exit 2) returns
before any dispatch. The sweep re-reads every merge condition, so this cannot merge what the cron
would have refused; it only removes the wait.

Token cost: 0 (no model call). API cost: one extra read, and one dispatch only on an hour that has a
`ready-unmerged` finding.

## Rejected

- **A new step in `agent-queue.yml`.** The step that runs `liveness.py` cannot gain flags or env, and
  adding a step is a `.github/workflows/` edit, which no agent can author (owner act #1, #421).
- **A `--dispatch` flag.** It would need that same workflow edit to pass it.
- **An env check inside `main()`.** `GITHUB_ACTIONS` is `true` under pytest in CI, so the tests
  would dispatch for real. The `__main__` block reads it and passes `dispatch_merge`; `main()`
  defaults to off.
- **Dispatching every hour regardless.** A sweep with nothing ready is wasted runner time and would
  cancel a waiting one.
- **Skipping on `in_progress` too.** A running sweep may have listed PRs before the PASS landed;
  skipping would wait out another cron gap. The group queues the new run behind it.
- **Fixing the `labeled` leg.** That is a workflow edit (#1687), and the hourly sweep does not depend
  on it.

## Residue

`find()` does not exclude a PR that agent-merge refuses on size ("too large to automerge"), so one
such PR stays `ready-unmerged` and the hourly run dispatches a sweep that does nothing, every hour.
That is bounded at one run an hour and is exactly what the finding's issue then names. I did not
widen `find()` here.

## What overturns it

A recovered `pull_request_target` leg, or a cron that fires on time, would make the dispatch
redundant; it is harmless then (it queues one no-op sweep) but should be removed rather than left.
