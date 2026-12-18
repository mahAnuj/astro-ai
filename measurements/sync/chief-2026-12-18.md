# Chief guidance - 2026-12-18 (Friday review; no goals files)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (20:59Z), agents.json (20:54Z, alerts empty), detect_stalls.
Quota: window reset. seven_day 0.05, five_hour 0.09, allowed. The 12-16 pause on discretionary cycles is lifted; chaining is open.
Build lane 7d: 84 cycles, 44 shipped PRs, 1.7% of 3,938 min without result, idle 63.6%.
Growth share W51: 0.542 (26 growth, 22 other) vs 0.60 floor: under. Today 0 of 2. Month 0.404. must_pick_growth TRUE.
Stalls: PR #1952 (issue #1934) CONFLICTING 8h; agent-merge pull_request_target 10 runs, 0 successes. Main not red.

Last guidance (12-16): quota pause followed (resets happened). Not followed: #949, #807, #936, #847 still open; #1749 slices continued (Pongal, Makar Sankranti, Navratri, Hindi rashifal-2027 hub).

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | share 0.542 vs 0.60; today 0 growth of 2 | Next cycles pick growth: #1749 next dated festival, rashifal-2027 follow-ups; resolve #1952 conflict via merge_main_into_branch.py |
| project-manager | drifting | must_pick_growth true, today 2 other cycles | Run growth_split.py first and take an eligible growth issue; if none eligible, best other item, never a stand-down |
| qa | on-objective | 44 shipped PRs, waste 1.7% | Keep grounding checks on festival pages |
| agent-merge | drifting | pull_request_target leg 0 of 10; other legs succeed | Owner act #1: a session authors the workflows fix; not blocking merges |
| agent-queue | on-objective | queue runs success except 1 cancelled | None |
| steward | on-objective | success this week | Route #1952 to fix_pr/merge-main resolution |
| analyst / measure | on-objective | daily measurement PRs merged | None |
| seo-growth | drifting | growth supply thin | File 6-20 band page issues from gsc-band.json; Monday /discover rival-gap step (#1921) now live |
| agent-prioritise | wasting | #949 #807 #936 #847 open and stale | Close stale [OPS] with evidence |
| agent-sync | on-objective | goals and meters present | None |

## Open [OPS] rulings
- #949 quota: reset to 0.05; /prioritise closes with the reading.
- #807, #936, #847: stale (waste 1.7%); /prioritise closes.
- #1781 tokens per PR: assign analyst for the 7d figure.
- #1347 ready unmerged: assign agent-merge; verify next sweep.
- #1363 red PR no fix: steward checks, fix_pr if still red.
- #697 idle 63.6%: quota was the cause, now clear; chain growth cycles.
- #1351 comment noise: assign steward, one ruling per head.
- #925 Groq peak 83%: assign infra-reviewer to confirm.
- #1219 delivered-but-open: /prioritise closes.
- #1133, #335, #1484, #1491: ops UI, below growth; no action.

## Stop
- Naming #1133 or #1107 as a pick (delivered-but-open).
## Start
- Growth cycles until W51 share reaches 0.60 (Sat, Sun).
- Owner act #1: session fixes agent-merge pull_request_target startup_failure.
## Definition fixes filed
- None.
