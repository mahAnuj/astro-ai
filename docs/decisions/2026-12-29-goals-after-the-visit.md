# A goal can be about what happens after the visit

- **Date:** 2026-12-29
- **PR / issue:** this PR; adds to `2026-11-19-growth-goals-and-split.md`

## Why, measured

The owner, 2026-12-29, shown that almost nobody comes back and the daily email had one sign-up in four weeks:
*"if the loop is not identifying the issues as you found out, can you update the corresponding workflow to ensure
it does?"*

The loop had measured both. That morning's analyst report has the returning share, `subscribe_completed` 1 in 28
days and 66 kundlis, and then "Issues filed: None". Nothing after it could act: the metric keys a goal may name were
clicks, impressions, users, sessions and the growth share, so every weekly goal since 2026-W47 has been about search
or new visitors.

**The decision:**
- `scripts/growth_path.py` measures four stages by rule: `found`, `kundli`, `signup`, `return`. Each has the value
  now, and a target: the smallest rise this much traffic can tell from chance.
- Three new metric keys, `kundlis_28d`, `email_signups_28d` and `returning_share_28d`, so such a goal has a meter.
- `growth_split.py` prints the stages. Chief already reads that output in `/tmp/week.txt`.
- One weekly goal is on `kundli`, `signup` or `return`. The target is counted from today's value, so it moves up
  with the stage: there is always a next step, and never a point where these stop being anyone's job.

**The returning share leaves out automated visits.** Raw it reads 10.5% to 8.9% between the two windows. Without the
sessions `ga4-cohorts*.json` flags, 11.8% to 11.4%: most of the fall was bots arriving, not readers leaving.

| stage | 2026-11-29 to 12-26 | target |
|---|---:|---:|
| `found`: top-10 searches that rank in the top 5 | 0 | 1 |
| `kundli`: per 100 engaged sessions | 12.2 (66) | 17.2 |
| `signup`: per 100 engaged sessions | 0.2 (1) | 1.3 |
| `return`: share of a day's readers | 11.4% | 14.8% |

**Not changed:** `OBJECTIVE.md`'s quarterly lever, which is chief's.

**Still open:** a goal says what to move and does not file the work. The weekly discovery run having to answer each
stage is the next PR.

## Tokens

0 on the site. No new request: the files are already exported. Chief's review reads about 300 more tokens.
