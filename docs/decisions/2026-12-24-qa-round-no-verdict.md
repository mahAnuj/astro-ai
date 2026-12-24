# A QA round that writes no verdict is run again

- **Date:** 2026-12-24
- **PR / issue:** this PR; refines #1207 for `pr` queue entries only

## Why, measured

PR #2148's QA round (run 51561735852) launched its `qa` agent in the background, said "I'll wait for
its report" and ended after 7 turns. The run was green, no verdict was written, and the queue dropped
the entry as "a green run that wrote nothing repeats itself". `qa-on-green` dispatches once per
commit, so nothing else was going to ask for that round. Of the 31 rounds since 2026-12-10 that
ended green, 2 wrote no verdict (the other: run 50775808201 on #2056).

The rule to run agents in the foreground was only in `agent-cycle/build.md`, which a QA round is told
not to read.

**The decision:**
- `agent-cycle.md` Step 0c says it for the QA round.
- The queue retries a QA round that wrote nothing, at most twice, then drops it and goes red, as it
  does for a run that died. An `issue` cycle that wrote nothing is still dropped at once: it looked
  and found nothing to do, and #1207 measured that a retry repeats it.

**Rejected:**
- *Rely on the instruction alone.* #761's round ended the same way with the rule against waiting
  already in the file.

## Tokens

0 on the site. At most two more QA rounds for a commit whose round wrote nothing.
