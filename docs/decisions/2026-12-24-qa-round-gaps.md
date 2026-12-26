# A green PR always has something that will ask for its round

- **Date:** 2026-12-24
- **PR / issue:** this PR; #657, #2127, #770, #2153

## Why, measured

Three ways a finished PR was left with nobody coming back for it:

- **#657.** `qa-on-green` aimed a round at the issue its branch names without asking whether that
  issue is open. The carrier refuses a closed one and the per-head marker is already spent. PR #636
  was aimed at closed #610 three times on 2026-11-01 and had no verdict in 14 hours.
- **#2127.** `agent-merge` takes only a PASS the publisher App relayed from an independent round. A
  ready PR whose writer cycle pushed nothing gives no new `PR gates` run, so `qa-on-green` never
  fires again and nobody queues that round. Derived from the workflow triggers, not yet observed:
  on 2026-12-24 the check finds no such PR open.
- **#770.** Chief's `test-count-drop-ruled at <head>` comment starts no run. PR #747 was ruled at
  10:05Z on 2026-11-07 and its `gates` were still red four hours later.

**The decision:**
- `qa-on-green` aims at the branch's issue only while the API says it is open. Closed, unreadable or
  really a pull request: it aims at the PR.
- The hourly `scripts/liveness.py` queues the missing independent round, one hour after the gates,
  once per head, under `qa-on-green`'s own marker. A held PR is left to chief.
  The queue entry is written before the marker. If the marker POST fails, the next run finds the
  entry for that (PR, head) in any state but `dropped` and posts only the marker (#2153).
- The same hourly run re-runs the failed `PR gates` jobs once after a ruling. It uses
  `verify_test_floor.find_ruling`, so who may rule and how is decided in one place, and the gate
  still decides whether the drop passes.

**Rejected:**
- *An `issue_comment` trigger on `pr-gates.yml`.* It would start a run for every comment on every
  issue, and anyone may comment.
- *Queue the round from `agent-merge`.* It would need the queue's write path in a second workflow;
  `agent-queue` already holds every scope this uses, so no permission changes.

## Tokens

0 on the site. At most one judge-only QA round per PR head that would otherwise never merge.
