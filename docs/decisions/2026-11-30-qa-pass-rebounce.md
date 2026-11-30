# A PASS at a new head re-applies `qa-pass`, so agent-merge starts on a real `labeled` edge

- **Date:** 2026-11-30
- **PR / issue:** #1575

## Why, measured

`scripts/qa_verdict.sh` `plan_flags()` adds only labels that are absent. A PASS at a NEW head
when the PR already carried `qa-pass` therefore wrote a comment and no label change, so no
`pull_request_target: labeled` edge fired and `agent-merge` waited for its throttled `*/30`
sweep. Measured on PR #1357: 7-9h from the PASS to the merge.

**Chosen (option 1):** on any PASS where the PR already has `qa-pass`, the PR-side plan also
removes it and a second `gh pr edit` re-adds it, immediately after the first and before the
issue edit. The re-add is a real `labeled` edge. Safe because `agent-merge` listens only to
`labeled` (no `unlabeled` trigger), its concurrency group has `cancel-in-progress: false`, and a
window with `qa-pass` absent fails closed. The head-bound `QA: PASS` comment check is untouched,
and the comment is still written first (#1285). A failed re-add exits 4 ("pr relabel FAILED") and
a re-run restores it, because the plan derives from the live labels. A FAIL never bounces; the
issue side never bounces (its label starts nothing). Same-head re-runs bounce too (KISS).

**Rejected (option 2):** `workflow_dispatch` of `agent-merge`. A dispatched run takes the sweep
path and picks the lowest-numbered eligible PR rather than the one just passed, and the caller
would need `actions: write`, a scope the QA lane does not hold.

Cost: 0 LLM tokens; one extra `gh pr edit` call on a re-pass.
