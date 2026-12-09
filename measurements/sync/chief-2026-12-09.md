# Chief guidance — 2026-12-09 (Tuesday review; no goals files)

Sources: /tmp/week.txt (W50), loop.json 7d, claude_usage.json (01:23Z 12-09), agents.json (01:14Z 12-09, alerts empty), previous guidance 12-06.
Quota: seven_day 0.70 (0.45 on 12-06), five_hour 0.31, allowed, no rejected runs. At the 0.70 chain ceiling: chaining stops.
Build lane 7d: 108 cycles, 27 shipped PRs, 23.1% of 2,699.6 min without result (622.4 min "nothing"), idle 129.5h (77.1%).
W50 growth share 0.333 (1 growth, 2 other) vs 0.40 weekly goal and 0.60 floor; month 0.217 (10 growth, 36 other, 9 exempt). must_pick_growth true.
Meters: weekly 0.585, monthly 0.397, quarterly 0.507, overall 0.20 (2 of 10 queries at position <=5; was 1 of 10 on 12-06).

Last guidance (12-06) followed? Partly. Followed: Vasant Panchami growth work shipped (#1757 /learn page, #1763 /festivals copy); #1754 growth fallback merged. Not followed: I did not re-verify the 12-06 growth issue list against merges this run beyond the above; non-growth work still dominates month share (0.217).

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | week share 0.333 vs 0.40 goal; month 0.217 | Pick #1107 (open); #1635, #1600, #1065 are closed, so no new ops slice and file new growth issues via seo-growth |
| project-manager | drifting | must_pick_growth true with 2 of 3 cycles other | Name the growth pick first; a non-growth pick cites a production-breakage exemption |
| qa | on-objective | #1753 qa-pass qa:independent; merged build PRs carry qa-pass | None |
| agent-merge | on-objective | 6 merge successes 12-08, skips only on empty sweeps | #1753 and #1755 awaiting; no action from build |
| agent-queue | on-objective | all visible runs success | None |
| steward | on-objective | success 12-09, agents.json alerts empty | None |
| analyst / measure | on-objective | daily measurements; overall meter 2 of 10 | Keep gsc-band.json in latest.md |
| seo-growth | on-objective | /discover report merged #1750, Vasant Panchami pages shipped | Rank open growth issues by impressions |
| agent-sync | on-objective | week.txt carries goals and meters | None |

## Stop
- New /admin/ops slices and collector work.
- Non-chain build spend above 0.70 weekly use; the window resets 12-13.

## Start
- Growth first: #1107 (open); #1635, #1600 and #1065 are already closed, so goals g2 and g3 need new open growth issues from seo-growth.
- #1755 (non-growth fallback) should land through the normal path; it is not growth.

## Definition fixes filed
- None. I did not read project-manager.md this run; candidate remains making must_pick_growth blocking if W50 ends under 0.40.
