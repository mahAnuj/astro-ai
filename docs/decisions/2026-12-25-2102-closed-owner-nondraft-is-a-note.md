# A non-draft PR whose owning issue is CLOSED is a printed note, not a stall

- **Date:** 2026-12-25
- **PR / issue:** #2102, #2110 (widens 2026-11-29-1594-overtaken-draft-is-a-note.md)

## Why, measured

PR #2032 (`issue/2030-recurring-test-fixture`, non-draft, no labels, `CONFLICTING`, nine
checks green on a head unchanged since 2026-12-20) was superseded: its issue #2030 was
CLOSED on 2026-12-20 by merged PR #2033, whose diff already held the only file #2032
changes. The steward stood down correctly (2026-12-20) and chief ruled "proceed, no
dispatch" (2026-12-21), yet `detect_stalls.py` kept reporting `no-qa-verdict` (58h, then
64h) and `steward-ineffective`, which obliges another steward wake and a Shape B escalation
to chief on the same unchanged SHA. The only remaining act is closing the PR, which no
agent may do. #1594 had exempted only the draft arm. The `qa-on-green` path cannot rescue
it either (#657: it aims at a closed issue and is refused).

**Chosen:** one guard in `find_stalls`, after `checks` / `green` are known and before the
arm chain. For a non-draft PR whose branch names an issue, which carries neither `qa-pass`
nor `qa-fail`, and which would otherwise report `pr-conflicting`, `no-checks-ever` or
`no-qa-verdict` (CONFLICTING, no checks, or all green), a branch-derived issue reading
exactly `CLOSED` prints `(PR #n: owning issue #i is CLOSED -- overtaken, not stalled; close
the PR)` and appends no stall. `issue_is_closed` is unchanged, so every unreadable answer
keeps reporting. The lookup is made only for a PR that reaches one of those arms (`and`
short-circuits, `issue_is_closed` last): a healthy PR, a draft, a verdict-labelled PR or a
branch with no issue number costs no `gh` call. 0 tokens. A note and not a kind, for the
reason in #1594: `main()` exits 1 on any stall and exit 1 runs the steward.

**Rejected:**

- #2110's suggestion, parse the steward's comment for "superseded/duplicate" at the current
  head. That is agent prose, so a wording change silently re-opens the defect; it covers
  only `CONFLICTING` while #2102's repro is also reachable unconflicted; and it needs the
  steward to have woken and commented first, which is the very wake being avoided.
- A new kind `pr-superseded` routed to the owner. Exit 1 still runs the steward and it needs
  a `steward.md` routing row; only the chief wake would go (the #1594 argument).
- Hoisting the check above the whole chain. It would hide `mergeable-but-open`,
  `boundary-hold-clearable` and the `qa-fail-*` kinds, which carry a verdict a person or
  chief must still act on, and #425 / #616 are standing evidence that the chain's ordering
  is the whole defect.
- A batched `gh issue list --state closed`: capped by `--limit`, needs pagination and an
  unreadable-list path, for a population of about 1.
- A per-arm copy of the check: three copies of one rule is how a rule ends up in six places.

**Scope limit:** a PR carrying `qa-pass` or `qa-fail` keeps reporting on a closed issue,
including a CONFLICTING `qa-pass` one (it reaches `pr-conflicting`, which this guard does
not touch). Pinned by `test_verdict_labelled_prs_on_closed_issue_still_report`. File a
follow-up only if one is measured.

**Residual risk:** an issue closed prematurely hides its still-needed PR from the steward.
The note is printed on every run, so the PR stays on screen in the step summary, and the
stall returns on the next run if the issue is reopened. CLAUDE.md says only evidence
closes issues.
