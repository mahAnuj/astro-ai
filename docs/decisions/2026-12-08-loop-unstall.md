# The loop never stands down on guidance alone, and what it finds escalates until someone acts

- **Date:** 2026-12-08
- **PR / issue:** the PR that adds this file; the owner approved all seven steps on 2026-12-08

## Why, measured

**What happened, 30 Nov to 8 Dec:**
- More than 50 ranked build cycles built nothing. The loop shipped 1 PR on 6 Dec and 0 on 7 and 8 Dec.
- Every report said the same thing:
  - chief's picks (#1107, #1065, #1600, #1017) were already delivered;
  - the other growth work needed a workflow edit;
  - the non-growth issues were "ranked by title only".
- **Delivered but open:** the picks were open only because `/prioritise` had failed four Sundays running (15, 22, 29 Nov, 6 Dec). It hands its work to a background sub-agent and ends before that sub-agent reports.
- **Chief's guidance froze the loop:** it named the same four picks three reviews in a row, scored g4 "missed, still open", diagnosed "pick order" twice, and wrote "no new non-growth pick today".
- **The signal existed and nobody acted:** `loop-starved` (#847, open since 10 Nov, 18 comments) and `agent-prioritise failed` (#936, since 12 Nov) flipped amber and cleared for weeks. Chief read `agents.json` alerts, which were empty.

**The decisions in this PR (scripts and agent rules):**
1. **A real non-growth fallback** (`project-manager.md`, `build.md`, CLAUDE.md). With no eligible growth issue, the cycle checks the top ten non-growth issues and ranks the first that passes. "Nothing to build" needs that list. Guidance never orders a stand-down while an eligible item exists.
2. **Chief checks before naming a pick** and scores delivered work as delivered (`chief.md`). A cause repeated word for word is tested, not restated.
3. **Escalation** (`file_ops_findings.py`): a finding still firing 48 h after its issue opened, or back for the third time, turns red and gets `needs-human-review`. Chief must rule on every open `[OPS]` issue: fix, assign or route.
4. **Stand-downs become lessons** (`collect_lessons.py`): bot comments that record a cycle standing down are grouped by issue. An issue cited 3 or more times in 7 days is listed with the owner of its fix. Live on 2026-12-08: #1107 cited 15 times, #1437 4 times, #1518 3 times.
5. **The idle restart reads unfiltered runs** (`chain_cycle.py`): the `status=completed` listing lagged and restarted the lane a minute after each empty cycle (9 in 44 minutes on 2 Dec).

**Separately, in a workflow PR:** `/prioritise` runs `project-manager` in the foreground, and the #1437 `agent-measure.yml` wiring.

**Rejected:**
- **Dropping the 60/40 split:** it is the owner's rule. The fault was the missing fallback.
- **Letting build cycles close delivered issues:** closing stays with the three mechanisms CLAUDE.md names.
