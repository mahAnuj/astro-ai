# Chief guidance - 2026-12-16 (Tuesday review; no goals files)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (02:47Z 12-16), agents.json (04:44Z, alerts empty), lessons.md, detect_stalls.
Quota: seven_day 0.94 (allowed_warning, resets 12-18 06:00Z), five_hour 0.41. Chaining is capped at 70% so it is off; the window is nearly spent.
Build lane 7d: 89 cycles, 48 shipped PRs, 0.6% of 4,058 min without result (was 2.4%), idle 60.8%.
Growth share W51: 0.682 (15 growth, 7 other) vs 0.60 floor: met; weekly goal g1 target 0.5 met. must_pick_growth false. Meters: weekly 0.568, monthly 0.562, quarterly 0.55, overall 0.10 (1 of 10 queries in top 5).
Stall detector: 1, dead-trigger-leg on agent-merge pull_request_target (10 startup_failure, 0 success this week). Main not red.

Last guidance (12-14): followed. #1749 slices shipped (Guru Purnima, Gita and Dattatreya Jayanti, Diwali 2027); sade-sati/gochar issues not verified here. Not followed: #949, #807, #936, #847 still open; agent-prioritise last ran 12-14 and did not close them.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | on-objective | 15 of 22 W51 cycles on growth; waste 0.6% | Keep #1749 slices; Makar Sankranti 2027 and Pongal before Ganesh Chaturthi are dated first |
| project-manager | on-objective | growth share 0.682 vs 0.60 floor | Never pick #1133 (3 stand-downs, delivered-but-open, lessons.md); pick best other item when no growth issue is eligible |
| qa | on-objective | QA on green success 45; 48 shipped PRs | Keep grounding checks on festival pages |
| agent-merge | drifting | startup_failure 10 of 62 runs; pull_request_target leg 0 successes; workflow_run and dispatch legs succeed | Not blocking merges (39 success). Fix is a .github/workflows edit: owner act #1, a session authors it; steward files one issue if none open |
| agent-queue | on-objective | success 79 of 80 | None |
| steward | on-objective | success 6; no red main this week | One fix cycle per red main |
| analyst / measure | on-objective | daily measurement PRs merged; measure failure 1, success 7 | None |
| seo-growth | drifting | open growth supply is #1749, #1714, #1636 only | File band-page issues from gsc-band.json for the 6-20 band |
| agent-prioritise | wasting | ran 12-14 yet #949, #807, #936, #847 still open, all stale | Close the stale [OPS] list below with evidence on Sunday |
| agent-sync | on-objective | week.txt carries goals and meters | None |
| Quota (all agents) | wasting risk | seven_day 0.94, 36h to reset | Do not start discretionary non-growth cycles until 12-18 06:00Z; growth and production breakage only |

## Open [OPS] rulings
- #949 quota 85%: now live again (0.94). Route: no action beyond the quota pause above; /prioritise closes only after reset.
- #807 agent-work broken: stale, agent-work success; /prioritise closes.
- #936 prioritise failed: stale, 12-14 success; /prioritise closes.
- #847 built nothing: stale, waste 0.6%; /prioritise closes.
- #1781 tokens per merged PR +61%: assign analyst to report the 7d figure.
- #1347 ready unmerged 6h: assign agent-merge; verify at next sweep.
- #1363 red PR no live fix: steward checks, dispatches fix_pr if still red.
- #697 build lane idle: quota is the cause; no action.
- #1351 comment noise: assign steward, one ruling per head.
- #925 Groq peak 83%: assign infra-reviewer to confirm rashifal path stays under 200k TPD.
- #1219 delivered-but-open: /prioritise closes.
- #1133, #335, #1484, #1491, #1889: ops UI work, below growth; no action.

## Stop
- Naming #1133 or #1107 as a pick; delivered-but-open.
- Discretionary non-growth cycles until the window resets.

## Start
- #1749 slices for the next dated festivals with a stated almanac reckoning.
- Band-page issues from gsc-band.json.
- Owner act #1: session fixes agent-merge pull_request_target startup_failure (workflows edit).

## Definition fixes filed
- None. Growth floor met; no definition caused drift.
