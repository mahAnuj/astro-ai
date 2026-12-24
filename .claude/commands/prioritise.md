---
description: Decide what to work on next across the whole backlog — staleness sweep, then an ordered queue with reasons.
---

# /prioritise — what should we work on next

The user wants the backlog triaged and ordered. Dispatch to the `project-manager` agent.

## Your action

```
Agent(
  subagent_type="project-manager",
  description="Prioritise the backlog",
  prompt="""Decide what we should work on next across the whole backlog in <cwd>.

Follow your agent definition. In particular:

0. **The 60/40 growth split** (owner, 2026-11-19): run `python3 scripts/growth_split.py` and follow
   "The 60/40 growth split" in your definition. The weekly queue holds at least 60% growth items
   (production breakage excepted), the first ones serving this week's goals in the `weekly-goals`
   issue, and states the split.

1. **Staleness sweep FIRST.** Find issues that are already fixed, no longer reproduce, subsumed by another, or overtaken by a refactor. Verify against `origin/main`, not against claims in comments. Report these separately — closing stale issues is cheaper and more valuable than ranking them.

2. **Then the queue.** At most 5-7 items, ordered by user harm, then unblocking power. For each: what is broken, why it sits at that position, what it blocks or waits on, rough size, which loop should take it, and whether it needs a verification gate.

3. **Then the two lists**: what is blocked and on what (noting where a blocked *value* still has an unblocked *disclosure* fix), and what looks urgent but should NOT be done, with reasons.

4. **Issues held open by `refs #<n>`.** `close-on-evidence` closes only an issue named by
   `closes #<n>` in a merged PR. Partial slices and session PRs say `refs #<n>`, so it never
   closes those, and "leave it to close-on-evidence" leaves them open forever. When every
   buildable acceptance criterion has merged, and the last merge commit is an ancestor of the
   `build_sha` that `https://shubhagya.com/health` serves (`git merge-base --is-ancestor <merge>
   <build_sha>`), propose it as **already fixed**. Give the PRs, the ancestry check and the
   `/health` output. A post-ship metric that remains is the analyst's to score after closing,
   never a reason to keep the issue open.

Read `measurements/prioritise/latest.md` (what this loop wrote last week) and `BACKLOG.md`
(the human-promoted overview) FIRST — prefer whichever is newer and say which — then the issues, the
git and deploy state, and AGENT_STATUS.md before ranking. Treat `BACKLOG.md` as a cache,
not as evidence: use it to decide where to look, re-verify anything whose files changed
since the SHA in its header, and never restamp a carried-forward verdict with today's SHA.
Hand back the delta against it — what changed, what you carried unchecked, what is new.
Never queue work another loop is already doing. Do not close anything yourself: hand back the
stale list with the evidence for each item (command, output, SHA), and the session that
dispatched you closes it. Do not write `BACKLOG.md` yourself.

<args>
"""
)
```

If the user named a focus (`/prioritise correctness`, `/prioritise mobile`), pass it through and rank within that slice, but still run the staleness sweep across everything — stale issues in other areas are still worth surfacing.

## After the agent returns — update `BACKLOG.md`

`BACKLOG.md` (repo root, tracked) is the standing overview. **You** write it; the agent
never does. Update it in place rather than regenerating it:

- Bump the header's scan date and `origin/main` SHA.
- Move rows between sections as verdicts change. Keep issues closed since the last scan in
  a *Recently resolved* section for one cycle, so a reopened issue does not read as new.
- Carry forward each row's `checked@` SHA **unchanged** unless the agent actually
  re-verified it this pass. An em-dash means "not individually re-verified" and must stay
  an em-dash. Restamping unchecked rows is how this file turns into the thing CLAUDE.md
  warns about — a written justification treated as a fact.
- Append a row to the *Scan history* table at the bottom.
- Record the environment gaps that limited the scan (unreachable production, a partial
  `data/`, no venv), so a later reader knows which verdicts are narrower than they look.

(`scripts/finished_issues.py` closes shipped `refs` issues every day since 2026-12-24, and a quiet
`[OPS]` alarm closes itself after 7 days, so this sweep is for what those two cannot prove.)

Then **close the stale list** (below), commit `BACKLOG.md` with the scan, and relay the queue
and what you closed.

## Closing the stale list — this session closes, the agent proposes

Granted 2026-10-08 for this loop ("You may close issues now" in `agent-prioritise.yml`) and
restated by the owner on 2026-12-21, after the 12-14 and 12-20 runs succeeded and closed nothing
because this file said the human closes. The four kinds: already fixed (verified against
`origin/main`, or live in production for a `refs` issue as in item 4 above), does not reproduce,
overtaken by events, duplicate or subsumed.

- **Re-check each item's evidence before closing.** One you cannot re-check stays open, with a
  comment saying what you checked.
- **Every closing comment lets someone else check you**: the command, its output, the SHA.
- **Never close a fix that shipped but is unverified in production.** A `closes #<n>` PR is
  `close-on-evidence.yml`'s to close. A `refs #<n>` issue is yours only with the `/health`
  ancestry check.
- Product, revenue, legal and privacy questions are not on the stale list. Those go to `chief`.

## Notes

- Do not rank the backlog yourself in the main conversation. Reading 49 issues with comments is exactly the context load this agent exists to keep out of here.
- The agent proposes closures and **this session closes them**, under the section above. Unattended, there is nobody to ask, so a list that is relayed and not closed stays open.
- If it returns a queue whose top item is already in flight, that is a bug in its input — tell it what is running and have it re-rank.
