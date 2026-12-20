# Chief guidance - 2026-12-20 (Sunday review; W51 scored, W52 goals set)

Sources: /tmp/week.txt, growth.json, loop.json 7d, claude_usage.json (17:43Z), agents.json (17:36Z, alerts empty).
Quota: seven_day 0.30, five_hour 0.11, allowed; chaining open.
Build lane 7d: 116 cycles, 64 shipped PRs, 3.3% of 5,080 min without result, idle 54.2%.
Growth W51: 0.495 (46 growth, 47 other, 6 exempt) vs 0.60 floor: under. Month 0.398. must_pick_growth TRUE.
Outcomes 28d: clicks 609, impressions 46,626, new users 1,041. December goals m1-m3 met; objective_top5 still 1.
Main not red. Open PRs: #2036 mergeable, #2032 conflicting.

Last guidance (12-18): #1952 conflict followed (merged 12-18). Growth floor not followed on 12-18 (0.308) and 12-19 (0.40).
#949, #807, #936, #847 still open: /prioritise has not closed them.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | W51 0.495, 12-19 12 growth vs 18 other | First non-exempt cycle each day takes growth: #1978, #1979, #1636; #1749 Onam slice on 12-21 |
| project-manager | drifting | must_pick_growth true all week | Run growth_split.py first; none eligible means best other item, never a stand-down |
| qa | on-objective | 64 shipped PRs, QA on green 46 success | Keep grounding checks on festival and rashifal pages |
| agent-merge | drifting | startup_failure 15 of 68 runs in 7d | Owner act #1: a session fixes the workflow trigger; merges still land via other legs |
| agent-queue | on-objective | 67 success, 2 cancelled | None |
| steward | on-objective | 4 success; #1952 conflict resolved | Keep one ruling per head |
| analyst / measure | on-objective | 4 measure successes, 12-21 index read due | Post the makar-sankranti-2027 and pongal-2027 indexing state on #1636 |
| seo-growth | drifting | open_growth thin: #1922, #1791 diagnosed, #1749 paused | File 6-20 band page issues from gsc-band.json; one CTR test issue for gochar-2026 |
| agent-prioritise | wasting | #949 #807 #936 #847 open for 5+ weeks | Close the stale [OPS] with the quota and waste readings |
| agent-sync | on-objective | goals and meters present | None |
| agent-design / research | wasting | last run failed (agents.json loops) | steward: read the 12-17 design run log; fix if a cause shows |

## Open [OPS] rulings
- #949 quota: now 0.30; assign /prioritise to close with the reading.
- #807, #936, #847: stale (waste 3.3%); assign /prioritise to close.
- #1781 tokens per PR: assign analyst for the 7d figure.
- #1347 ready unmerged: assign agent-merge; check next sweep.
- #1363 red PR no fix: assign steward; fix_pr if still red (#2032 conflicting).
- #697 idle 54.2%: capacity is not the limit; fix is growth supply, assign seo-growth.
- #1351 comment noise: assign steward, one ruling per head.
- #925 Groq peak 83%: assign infra-reviewer to confirm.
- #1219 delivered-but-open: assign /prioritise to close.
- #1133, #335, #1484, #1491: ops UI, below growth; no action.

## Stop
- Naming #1922, #1791 as picks (diagnosed, nothing to build) or #1107, #1133 (delivered-but-open).
## Start
- Growth cycles until the week reaches 0.60; ops slices and gate fixes after the daily growth pick.
- Owner act #1: a session fixes agent-merge startup_failure.
## Definition fixes filed
- None.
