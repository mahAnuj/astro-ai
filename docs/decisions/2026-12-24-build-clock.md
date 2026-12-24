# A build opens its PR by minute 45 and leaves the judging to a QA round

- **Date:** 2026-12-24
- **PR / issue:** this PR, #821; refines `agent-cycle/build.md` Step 3 (two or three QA rounds inside the build)

## Why, measured

A build's GitHub token expires an hour after its agent starts. From 2026-12-10 to 12-24, on 218
build runs:
- 79 ran past 60 minutes and 14 hit the two-hour limit. None of the 41 QA and fix runs did.
- 50 of the 78 PRs they made were opened only by the rescue step at the end of the job.
- 5 of the 78 got a verdict inside the run. Since 2026-12-23 no such verdict lets a PR merge, and
  `qa-on-green` starts a separate round for every PR anyway.
- 52 of the 78 had a first commit by minute 45. 17 had none by minute 60.

**The decision:** past minute 45 a build dispatches no `qa`. It pushes, opens the PR, says QA has
not run, and ends.
- `agent-work.yml` starts the clock for builds only.
- `scripts/pre_qa_check.py`, which runs before every QA dispatch, prints it.
- A `PreToolUse` hook refuses a late `qa` dispatch, so the rule does not rest on the prompt.

**Rejected:**
- *A longer-lived or refreshed token.* #810 tried; it would have put a token where a public log
  could print it.
- *A shorter job timeout.* It kills the work instead of handing it over.
- *No QA in a build at all.* A round before minute 45 still finds defects while the engineer's
  context is there.

**Not solved:** a build still waiting for its first commit at minute 60. Its work goes out through
the rescue step, as now.

**Measure:** the share of build runs over 60 minutes (36% in the window above) and of PRs opened
by the rescue step (64%), over the 14 days after this lands.

## Tokens

0 on the site. Fewer in the loop: a late round re-read the whole build's context.
