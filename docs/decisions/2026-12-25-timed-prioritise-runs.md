# A schedule in agent-prioritise.yml only starts the real run

- **Date:** 2026-12-25
- **PR / issue:** this PR; fixes the daily close from #2144

## Decision

A scheduled run of `agent-prioritise.yml` does one thing: it dispatches the same workflow with
`mode=close` (daily) or `mode=rank` (Sundays). The dispatch sits in the `persist` job, which
already holds `actions: write`, so no permission changes. The two agent steps that lacked it now
name `github-actions` in `allowed_bots`, exactly as the evidence step does.

## Why

The first daily close (run 51749740224, 2026-12-25) failed before it checked anything:
`User does not have write access on this repository`. GitHub runs a schedule as the account that
last changed the cron line. #2144 changed it and `agent-merge` merged it as `github-actions[bot]`,
and the Claude action does not accept that account on a `schedule` event. It does accept it on a
`workflow_dispatch`: the evidence retrofit has run that way since 2026-11-11.

The weekly ranking is in the same file, so Sunday's run would have failed the same way.

## Watch for

Any workflow whose cron line `agent-merge` lands and whose agent step runs on the schedule itself.
Changing other lines of the file is safe: `agent-work.yml` was edited this week and still runs as
the owner.

## Measurement

`gh run list --workflow agent-prioritise.yml` shows a `Close finished issues` run with event
`workflow_dispatch` and conclusion `success` every day, and an `Agent prioritise` one on Sundays.
