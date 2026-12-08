# No eligible growth issue: build the best eligible other issue, never nothing

- **Date:** 2026-12-08
- **PR / issue:** this PR; refines `2026-11-19-growth-goals-and-split.md` (it does not replace it)

## Why, measured

From 2026-12-06 00:47 UTC to 2026-12-08 14:03 UTC, `agent-work` ran 16 build cycles in a row
that built nothing (`measurements/loop.json`: outcome `nothing`, about 5 minutes each). Over the
7 days to 12-08, the build lane sat idle for 75% of the time, merged PRs fell from 65 to 27 week on
week, and empty cycles cost a median of $0.83 each at list price (`loop.json` `waste`, `tokens`).
Claude usage was 62% of the week, status `allowed`, so the limit was not capacity.

Every one of those cycles' hand-backs gives the same chain:
- `growth_split.py` said `must_pick_growth: true` (month 9 growth to 34 other, 21%).
- No growth issue was eligible. The top bundle (#1437, #1432, #1448, #1534, #953) is a
  `.github/workflows/` edit the App token cannot push (#421). #1636 and #1714 wait on owner
  clicks in Search Console. #1748 and #1749 lack an Evidence Block. Chief's picks (#1107,
  #1635, #1600, #1065) were already delivered.
- The project-manager's third slot read "best non-growth item: nothing urgent".
- The build prompt said only "when must_pick_growth is true the top item is a growth issue".

So the cycle stopped. `project-manager.md` rule 4 already said to rank the best other item
when no growth issue is eligible. The build prompt did not say it, and "urgent" was being
used as a gate rather than as an order.

The owner, shown this evaluation with the recommendation "build the best other issue (idle
cycles earn nothing, and the 60% target still steers it whenever growth work exists)", replied:
*"do both 2 and 3, open PRs"*.

**The decision:**
- With `must_pick_growth` true and no eligible growth issue, the cycle builds the best
  eligible OTHER issue, probed with the same rigour (`validate_issue.py`, provenance, Evidence
  Block).
- Urgency orders items; it never gates them.
- "Built nothing" is right only when nothing on either side is eligible, and the hand-back then
  names each blocker.
- The split still counts that cycle as other, so the next pick still leans to growth.
- The "no eligible growth issue — the 60% target needs supply" line stays, for `seo-growth` and
  chief.

**Rejected:**
- *Keep waiting for growth supply.* It idled two days, and the share did not recover.
- *Lower the 60% target.* The target is right whenever growth supply exists; the failure was
  the empty case.
- *Count an idle cycle toward growth.* That is a false meter.
