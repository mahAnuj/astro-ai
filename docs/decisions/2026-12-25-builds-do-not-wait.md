# A build does not run the sweep or wait past minute 45

- **Date:** 2026-12-25
- **PR / issue:** this PR; refines `2026-12-24-build-clock.md` (#821)

## Decision

The build clock's hook now also reads `Bash` calls, and it runs for the agents a build dispatches
as well as for the build itself. In a build:

- a local mutation sweep is refused at any minute (`--preflight-only` is fine)
- past minute 45, a run of the whole suite or a wait is refused, and a dispatched agent is told to
  report back so the lead can push

`scripts/prove_rows.py` takes the sweep's place in a build. It proves the rows a change adds, in
seconds: each named test passes on the code as it is and fails with the row's edit made in a copy.

## Why

The build for #2179 ran 91 minutes with the clock on. Its engineer had the code done at minute 24
and then waited 67 minutes for its own sweep of 412 rows and for four runs of the whole suite. Only
the lead read the clock, and the lead was waiting for the engineer. The token expired at minute 60,
so the push failed and the rescue step opened the PR.

`backend-engineer.md` told every engineer to run the sweep. `pr-gates` runs it on every PR anyway,
on eight machines, and runs the whole suite too, so the local runs decided nothing.

## What does not change

Every row and every test still runs on GitHub before a merge. QA rounds, fix runs and a person's
session have no clock, so nothing is refused there.

## Not solved

A build that writes code for an hour without waiting is still not stopped.

## Measurement

Builds past 60 minutes: 79 of 218 before (2026-12-10 to 12-24), 1 of 12 since the clock. Read again
on 2027-01-08 with `gh run list --workflow agent-work.yml`.
