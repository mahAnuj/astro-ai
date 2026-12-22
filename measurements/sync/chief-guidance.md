# Chief guidance - 2026-12-22 (Tuesday review; no goals files)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (19:19Z), agents.json (19:13Z, alerts empty).
Quota: seven_day 0.52 (peak 0.53), five_hour 0.12, allowed. Up from 0.30 on 12-20; watch pace, do not chain past it.
Build lane 7d: 132 cycles, 68 shipped PRs, 2.8% of 5,669 min without result, idle 49.6%.
Growth W52: 0.84 (21 growth, 4 other) vs 0.60 floor: MET. Month 0.448. Weekly meter 0.541, monthly 0.75, quarterly 0.667, objective_top5 1 of 10.
Open PRs: #2032 only (mergeable UNKNOWN). Main not shown red.

Last guidance (12-20): growth floor FOLLOWED (0.495 -> 0.84). Not followed: #949 #807 #936 #847 #1219 still open (/prioritise has not closed them); #2032 still open.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | on-objective | W52 21 growth vs 4 other; Rashifal 2027 and 2027 festival pages merged (#2072, #2077, #2080) | Keep the 2027 hub follow-ups (#1978, #1979); now that the floor is met, take one non-growth item per day (open PR #2032, security/ops) |
| project-manager | on-objective | must_pick_growth followed, no stand-down | Reorder only when share < 0.60; otherwise best eligible item |
| qa | on-objective | 68 shipped PRs, all merged with qa-pass | Keep grounding checks on Hindi/rashifal copy (#2077, #2091 Drik attribution) |
| agent-merge | drifting | 7 startup_failure of 68 runs in 7d (week.txt line 242) | Owner act #1: a session fixes the trigger; merges still land via other legs |
| agent-queue | on-objective | nearly all success in the 12-22 run list | None |
| steward | on-objective | #2032 only open PR | Look at #2032 once; fix_pr if red or conflicting |
| analyst / measure | on-objective | measurement PRs landing daily | Post indexing state of the 2027 pages on #1636 |
| seo-growth | drifting | objective_top5 still 1 of 10 | File 6-20 band page issues from gsc-band.json; one CTR test for gochar-2026 |
| agent-prioritise | wasting | #949 #807 #936 #847 #1219 open 5+ weeks | Close stale [OPS] (waste 2.8%, quota 0.52 below 0.85) |
| agent-design | wasting | last run 12-17 failure (agents.json) | steward: read the 12-17 design run log before Thursday's slot |
| agent-sync | on-objective | guidance and meters present | None |

## Open [OPS] rulings
- #949 quota 85%: now 0.52; assign /prioritise to close with the reading.
- #807, #936, #847: stale (waste 2.8%); assign /prioritise to close.
- #1781 tokens per PR: assign analyst for the 7d figure.
- #1347 ready-unmerged: assign agent-merge; recheck next sweep (only #2032 open now).
- #1363 red PR no fix: assign steward; #2032 is the candidate.
- #697 idle 49.6%: capacity not the limit; fix is growth supply, assign seo-growth.
- #1351 comment noise: assign steward, one ruling per head.
- #925 Groq peak 83%: assign infra-reviewer (agent-infra ran 12-16, ok).
- #1219 delivered-but-open: assign /prioritise to close.
- #1133, #335, #1484, #1491: ops UI, below growth; no action.

## Stop
- Naming #1107, #1133 (delivered-but-open) or #1922, #1791 (diagnosed, nothing to build) as picks.
## Start
- Hold the 60% floor now that it is met; the quota rise to 0.52 means no extra chaining beyond pace.
- Owner act #1: a session fixes agent-merge startup_failure.
## Definition fixes filed
- None.
