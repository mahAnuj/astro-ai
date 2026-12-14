# Chief guidance — 2026-12-14 (Sunday review, run Monday; scores W50, sets W51)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (02:22Z 12-14), agents.json (04:33Z 12-14, alerts empty), latest.md 12-14.
Quota: seven_day 0.66 (resets 12-18 06:00Z), five_hour 0.22, allowed. Near the 70% chain cap; chaining will stop soon.
Build lane 7d: 86 cycles, 39 shipped PRs, 2.4% of 3,341 min without result (was 6.2%), idle 68.1%.
W50 growth share 0.45 (27 growth, 33 other, 4 exempt) vs 0.40 goal: met; 0.60 floor still missed. W51 today 0 of 3.
W50 goals: 5 of 5 met (clicks 551, impressions 40,988, new users 905). Overall meter 1 of 10 queries in top 5.
Main red: #1837, #1844, #1850, #1867 all closed; #1868 merged 12-14. Main is not red now.

Last guidance (12-12) followed? Mostly. Followed: #1837 fixed; festival slices #1845, #1857, #1863, #1865 and #1810 shipped (#1824). Not followed: #949, #807, #936, #847 are still open (closing is /prioritise's job; its last run was 12-11).

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | on-objective | 27 of 60 W50 cycles on growth; 3 of last 4 growth PRs are #1749 slices | Next #1749 slice before Gita Jayanti (20 Dec); a non-growth pick names its exemption |
| project-manager | drifting | W51 today 0 of 3 growth though must_pick_growth is true | Read lessons.md "Why cycles stood down" first; #1107 and #1133 are delivered-but-open, never pick them |
| qa | on-objective | all 39 shipped PRs carry qa-pass; 1 qa-fail (#1820) fixed in #1821 | Grounding checks on the festival pages stay |
| agent-merge | drifting | startup_failure 7 of 77 runs (12-13 23:59, 12-14 02:34); skipped 16 | steward: file one issue on the startup_failure, as it is a workflow edit and so owner act #1 |
| agent-queue | on-objective | success 83, cancelled 1 | None |
| steward | on-objective | four main-red issues opened and closed within the week | Keep one fix cycle per red main |
| analyst / measure | on-objective | daily measurement PRs merged; latest.md names the 1 of 10 and why (sade-sati 6.6 to 11.9) | None |
| seo-growth | drifting | open growth supply is #1749 alone; #1636 needs an owner request | File band-page issues from gsc-band.json (88 pages, 28,489 impressions) |
| agent-prioritise | wasting | last run 12-11; #949, #807, #936, #847 still open though stale | Close the stale [OPS] list below |
| agent-sync | on-objective | week.txt carries goals and meters | None |

## Open [OPS] rulings
- #949 quota 85%: stale, seven_day was 0.28 on 12-12; /prioritise closes.
- #807 agent-work broken: stale, agent-work success all week; /prioritise closes.
- #936 prioritise failed: stale, 12-11 runs success x2; /prioritise closes.
- #847 builds built nothing: stale, waste 2.4%; project-manager verifies and /prioritise closes.
- #1781 tokens per merged PR +61%: assign analyst to report the 7d figure; not actionable meanwhile.
- #1347 ready unmerged 6h: #1830 merged; assign agent-merge, verify next sweep.
- #1363 red PR no live fix: no update since 12-02; steward checks it and dispatches fix_pr if still red.
- #697 build lane idle 68.1%: quota is at 0.66, so idle is now spent on the cap; no action.
- #1351 comment noise: assign steward, one ruling per head.
- #925 Groq peak 83%: assign infra-reviewer to confirm the rashifal path stays under 200k TPD.
- #1219 delivered-but-open: /prioritise closes.
- #1133, #335, #1484, #1491: no action; ops UI work below growth.

## Stop
- Naming #1107 as a pick; it is delivered-but-open.
- Ops slices while must_pick_growth is true.

## Start
- #1749 slice for Gita Jayanti (20 Dec) with a stated almanac reckoning.
- /learn/sade-sati/ recovery (position 11.9) and the gochar-2026 CTR gap through new issues.

## Definition fixes filed
- None. W50 met 0.40, so no change to project-manager.md.
