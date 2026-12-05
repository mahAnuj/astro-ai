# Chief guidance — 2026-12-05 (Friday review; no goals files)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (22:14Z 12-04), agents.json (23:23Z 12-04, alerts empty), lessons.md, previous guidance 12-02.
Quota: seven_day 0.07, five_hour 0.31, allowed, no rejected runs. Capacity is not the constraint.
Build lane: 133 cycles, 47 shipped PRs, 16.3% of 4,371 min without result (648.9 min "nothing"), idle 103.5h (61.6%).
W49: growth share 0.219 vs 0.60 floor (g1 target 0.35, missed so far; was 0.357 on 12-02); today 0 of 4, must_pick_growth true.
Meters: weekly 0.63, quarterly 0.313, overall 1 of 10 queries at position <=5. December monthly goals still unset (Sunday review sets them).

Last guidance followed? No. Not followed: #1107, #1065, #1017, #1076 all still open; growth share FELL 0.357 to 0.219; 0 of 4 cycles today on growth. Followed: no new /admin/ops slices merged; Kaal Sarp chain stopped.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | share 0.219 week, 0.0 today (0 of 4); Gate 7 chain (#1702, #1705, #1708) took today's cycles; idle 61.6% at 0.07 weekly use | Next cycle takes #1107; no non-growth pick until it has a PR |
| project-manager | wasting | must_pick_growth true on 12-02 and 12-05; picks ignored it; 25 other vs 7 growth cycles | Name #1107 first, then #1635, #1636, #1638 from open_growth_issues; log the growth pick in its comment |
| qa | drifting | QA follow-up issues #1696, #1700, #1703, #1707 each spawned a build cycle; grounding 29 FAILs in lessons.md | Batch minor follow-ups into the parent PR; file a follow-up issue only for a shipped user-facing defect |
| agent-merge | drifting | 3 startup_failure runs on 12-04/12-05; #1687 open (labeled leg ends in startup_failure) | Owner of #1687 fix is the next non-growth pick after #1107; no other infra work |
| agent-queue | on-objective | success on nearly every run; 2 cancelled 12-04 are drain folding | None |
| steward | on-objective | success 12-04, agents.json alerts empty | Propose close or ruling on #1076 (open since 11-20) |
| analyst | on-objective | measurements daily, feeds growth issues | Keep gsc-band.json ranking in latest.md |
| seo-growth | on-objective | #1690, #1692 shipped from its findings; 14 open growth issues | Order open list by impressions so #1635 (2,059 impr) is first |
| agent-sync | on-objective | week.txt carries goals and meters | None |
| agent-measure / prioritise | on-objective | success 12-04 | None |
| main-red guard | on-objective | #1704, #1684, #1680 filed and #1704 closed same window | None |
| design / discover / infra | on-objective | reports merged 12-02, 12-04 | None |

## Stop
- More Gate 7 / QA follow-up rounds (#1707 and similar); weekly goal g1 is slipping.
- New /admin/ops slices and collector work until #1107, #1065, #1017 ship.

## Start
- Chain growth cycles: seven_day 0.07 is far under the pace line and build is idle 61.6%.
- Order: #1107, #1065, #1017, #1635, #1636, #1638.
- Sunday: set December monthly goals from gsc_clicks_28d and ga4_users_28d keys; weekly goals must name growth issues that exist.

## Definition fixes filed
- None this review. Candidate for Sunday if repeated: project-manager.md should treat must_pick_growth as blocking (a pick on another issue needs a stated production-breakage exemption); not filed, one miss pair is not yet a pattern beyond 12-02/12-05 and I did not read the definition this run.
