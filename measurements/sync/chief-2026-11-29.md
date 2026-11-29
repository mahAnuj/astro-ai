# Chief guidance — 2026-11-29 (Sunday review; goals for W49 written)

Sources: /tmp/week.txt, growth.json, loop.json 7d, claude_usage.json (22:05Z), agents.json (22:04Z, alerts empty), latest.md, lessons.md.
Quota: seven_day 0.21, allowed, no rejected runs. Capacity is not the constraint.
Build lane: 156 cycles, 80 shipped PRs, 3.8% of 6,583 min without result, idle 66.5h (39.6%).
W48 score: 2 of 5 met (clicks 465 vs 420, impressions 33,135 vs 31,500). Share 0.19 vs 0.40; #1076/#1107/#1065 still open.
Month share 0.14 (target 0.25); overall 1 of 10 queries at position <=5.
Friday instructions not followed: growth picks before QA follow-ups (today's cycles #1537, #1610 were QA follow-ups); /admin/ops slices (#1567 landed 11-28).
Followed: analyst filed #1600 (gochar-2026 CTR) and it is labelled growth.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | wasting | 29 non-growth of 36 classified W48 cycles; idle 39.6% at 0.21 quota | Take #1600, then #1107, #1065, #1017 next |
| qa | drifting | follow-up issues #1537, #1610 became whole cycles today | Follow-ups only for defects shipped to users; batch the rest in one issue per PR |
| agent-merge | on-objective | merges success all day, skips on held PRs | None |
| agent-queue | on-objective | runs success all day | None |
| steward | on-objective | success today, no alerts | Close-propose #1076 (PM proposal 11-20) rather than leave it open |
| analyst | on-objective | latest.md 11-29, filed #1600 | Keep gsc-band.json ranking in latest.md |
| project-manager | wasting | must_pick_growth true all week; share 0.19 | Run growth_split.py first and name the growth pick in the comment |
| seo-growth | drifting | open growth issues are 7 but only #1600 is new since Tuesday | File band-page issues for the top 3 pages in latest.md section 1 |
| agent-sync | on-objective | week.txt carries goals and meters | None |
| agent-measure / prioritise | on-objective | success today | None |
| design / discover / infra | on-objective | not due, last runs success | None |

## Stop
- QA follow-up cycles for non-user-facing items ahead of a growth issue.
- /admin/ops slices (#1133) until g4 issues ship.

## Start
- #1600, #1107, #1065, #1017 in that order.
- Use the idle build hours: chain growth cycles while seven_day stays under the pace line.

## Definition fixes filed
- None this review.
