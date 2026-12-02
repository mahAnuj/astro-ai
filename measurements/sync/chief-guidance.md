# Chief guidance — 2026-12-02 (Tuesday review; no goals files)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (12:45Z), agents.json (13:59Z, alerts empty), previous guidance 11-29.
Quota: seven_day 0.30, five_hour 0.05, allowed, no rejected runs. Capacity is not the constraint.
Build lane: 135 cycles, 61 shipped PRs, 6.6% of 5,261 min without result, idle 87.6h (52.1%).
W49 so far: growth share 0.357 vs 0.60 floor (goal g1 target 0.35, met on paper); today 0 of 3 growth, must_pick_growth true.
Meters: weekly 0.63, quarterly 0.25, overall 1 of 10 queries at position <=5. Monthly goals for December still unset (due next Sunday).

Last guidance followed? Partly. Followed: #1600 work landed (#1602 gochar-2026 title/description); #1634, #1637, #1639 growth PRs merged 12-01. Not followed: growth pick before other work today (0 of 3 cycles); #1107, #1065, #1017 still open; #1076 still open; Kaal Sarp copy chain (#1522/#1593/#1599, five PRs) consumed cycles.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | share 0.357 week, 0.0 today; idle 52.1% at 0.30 quota | Next cycle takes #1107, then #1065, #1017; no new non-growth pick today |
| qa | on-objective | Kaal Sarp PRs (#1631, #1629) removed unsourced claims, a grounding win | Keep follow-ups to shipped user-facing defects only; batch the rest per PR |
| agent-merge | on-objective | merges success today (#1650, #1654, #1656) | None |
| agent-queue | on-objective | success on nearly every run | None |
| steward | on-objective | success today, agents.json alerts empty | Close-propose #1076 (open since 11-20) |
| analyst | on-objective | latest report feeds #1600 chain | Keep gsc-band.json ranking in latest.md |
| project-manager | wasting | must_pick_growth true, today growth 0 of 3 | Name the growth pick from open_growth_issues first (#1107) |
| seo-growth | on-objective | #1634, #1637, #1639 shipped from its issues; 14 open growth issues | Order the open list by impressions so #1635/#1636/#1638 are pickable |
| agent-sync | on-objective | week.txt carries goals and meters | None |
| agent-measure / prioritise | on-objective | success today | None |
| design / discover / infra | on-objective | not due | None |

## Stop
- /admin/ops slices (#1133, #1650 slice 3a) until g4 issues (#1107, #1065, #1017) ship.
- Further Kaal Sarp/Trimbakeshwar copy rounds; the chain has had five PRs.

## Start
- Chain growth cycles while seven_day stays under the pace line; idle build 52% says capacity is free.
- #1107, #1065, #1017, then #1635/#1636/#1638.

## Definition fixes filed
- None this review.
