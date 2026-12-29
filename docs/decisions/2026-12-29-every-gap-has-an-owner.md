# Every gap on the path to a regular reader has an owner, and growth work is refilled

- **Date:** 2026-12-29
- **PR / issue:** this PR; follows `2026-12-29-goals-after-the-visit.md`, reuses `2026-12-28-weekly-leave-check.md`

## Why, measured

The owner, 2026-12-29: *"if the loop is not identifying the issues as you found out, can you update the
corresponding workflow to ensure it does?"*

The loop had seen it all and nobody had to act:
- That morning's analyst report has 1 email sign-up in 28 days and a falling returning share, then "Issues filed: None".
- The discovery run must answer two sections of that report, "Search demand" and "Content opportunities". Neither
  holds what happens after the visit, so it answered everything it was asked and still left the gaps.
- Growth is 60% of the cycles, only the Monday run files it, and all the open growth issues were blocked, delivered or
  ruled out. The ranker wrote "needs supply" on 12-27. Nothing reads that.

**The decision:**
- **Each stage has an owner.** The discovery run answers `found`, `kundli`, `signup` and `return`: one `growth` issue with
  the stage's target, an issue already on it, or a date at most 35 days ahead with the reason. A line in the report
  carries the answer, and `scripts/growth_path.py` checks it on GitHub: a parked issue, a stranger's, one closed
  unbuilt, one already scored or a number GitHub does not know owns nothing. A read that fails for any other
  reason leaves the answer standing, and never stops the other figures.
- **Silence is loud.** An unanswered stage turns the run red after its report is kept. A stage with no owner for over
  8 days raises `growth-gap`.
- **Refill before it runs out.** `growth.json` counts the growth issues a cycle could still take: open, not parked, under
  4 days old, never started. Under 3, `chain_cycle.py` starts a discovery run, at most one in 72 hours and only
  inside the weekly Claude limit.

**Measured on 2026-12-29:** all four stages come out with no owner, and no growth issue is ready.

**`allowed_bots: "github-actions"`** goes on the discovery run so that the queue can start it. `agent-prioritise`,
`agent-work` and `agent-steward` carry the same line. No permission is widened: the job still cannot write code.

**Rejected:**
- *A script that files the issues itself.* It knows the number, not which change would move it. An issue without a fix is noise.
- *Counting every open growth issue as supply.* Eight were open that day and none could be built.
- *A target chosen by the agent.* A page's or stage's own traffic decides what can be told from chance.

**What would make us revisit:** the same stage put off three runs in a row, or refills whose issues nobody can build.

## Tokens

0 on the site and on Groq. A discovery run cost $2.33 of the shared Claude limit on 2026-12-29; a refill adds at most
two such runs a week.
