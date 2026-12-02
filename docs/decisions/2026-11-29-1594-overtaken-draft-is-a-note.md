# A draft whose owning issue is CLOSED is a printed note, not a stall

- **Date:** 2026-11-29
- **PR / issue:** #1594

## Why, measured

PR #1568 (`issue/1562-overview-issue-cap`) was a draft, and issue #1562 had been CLOSED
COMPLETED on 2026-11-28 by PR #1567. `detect_stalls.py` still reported
`draft-never-readied`; the steward declined it ("overtaken, not stalled"), so
`steward-ineffective` fired at 18h and woke chief, who ruled "proceed" on 2026-11-29.
That is one chief invocation plus repeated steward runs for work that no longer exists.

**Chosen:** in the `draft-never-readied` arm, when the branch-derived issue reads exactly
`CLOSED` (`issue_is_closed`, one `gh issue view` per aged draft that names an issue), print
a one-line note and append no stall. Any other answer (OPEN, MERGED, an API error, bad
JSON, a non-dict payload) keeps reporting, because wrongly silencing a stall hides it
while the reverse costs a ruling. A reopened issue re-reports on the next run. 0 tokens.

**Rejected:**

- A new kind `overtaken-draft`, visible and not obliged. `main()` exits 1 on any stall and
  `agent-steward.yml` runs the steward step on exit 1, so it would still wake the steward
  twice a day, and it needs a `steward.md` routing row. Only the chief wake would go.
- A silent skip. A suppression nobody can see is how a detector starts lying by omission;
  the note keeps the draft on screen in the step summary.
- A batched `gh issue list --state closed`: capped by `--limit`, needs pagination and an
  unreadable-list path, for a population of about 1.
- Hoisting the check above the whole `elif` chain. Sibling arms (`draft-held-by-qa-fail`,
  `pr-conflicting`, `qa-fail-*`, `no-qa-verdict`) share the blind spot, but none has been
  measured firing on a closed issue, and #425 and #616 are standing evidence that the
  chain's ordering is the whole defect. `test_scope_is_the_draft_arm_only` pins the scope.
  File a follow-up only if one is measured.
- Suppressing on `mergeable == CONFLICTING`: a conflicting draft with an OPEN issue is real
  work (`tests/test_stall_conflicting_order.py`).

**Residual risk:** an issue closed prematurely hides its still-needed draft from the
steward. The note stays visible, and CLAUDE.md says only evidence closes issues.
