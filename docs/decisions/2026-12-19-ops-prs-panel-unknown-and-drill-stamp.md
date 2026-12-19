# The ops PRs panel reads an all-no-runs window as unknown, and a bar's drill stamps the row that first shipped the PR

- **Date:** 2026-12-19
- **PR / issue:** #1555 (items 1, 2 and 3; the flake and bundle items are left open)

## Why, measured

- **Item 2.** A window in which no day had a loop run printed "0 PRs ... too few to read": an
  unknown count shown as a measured zero. `ops_trends._bars` now says "no runs in these 7 days,
  so the PR count is unknown, not 0" and draws no bars. A day with runs and no ship is still a
  real 0.
- **Item 3.** `loop.json` is newest-first, so the drill's `kpiPrs()` stamped each PR with its
  NEWEST shipped row. #1391 first shipped on 2026-11-22 IST and its newest row is 2026-11-23
  01:38 IST, so the 11-22 bar opened a row dated a day after the bar. `kpiPrs(day)` now keeps
  only rows dated that day before the once-per-PR check. `ops_kpis._stats.pr_day` is the earliest
  date of a PR's shipped rows, so every PR on a bar has a shipped row dated exactly that day:
  counts and PR sets are unchanged. The Results cards call `kpiPrs()` with no argument and keep
  the newest row; they are wrapped in a function because the drill table calls `t[2](el)` and an
  element passed as `day` would have emptied them.
- **Item 1.** The bars named neither their unit nor how old their data is. A caption above the
  SVG ("Y axis: PRs shipped per IST day, 0 to N") carries the unit, because a suffix on the tick
  would clip in the 28-unit left margin at the 21px mobile axis font, and the panel prints the
  same `cycle data <age>` span Results prints (`ops.ages.Delivery`, no Python change).
- Rejected: changing the SVG geometry for the unit; a second age source for the panel.
- Cost: the Overview page grows by 344 bytes (189,830 to 190,174; ceiling 418,318). No Tailwind
  class, no CSS, so no `npm run build:css`.
- 2026-12-19 follow-up (#1974): in state `empty` the `0..top` caption, the soft gridline and both tick labels are not drawn; the scale was a scale for an unknown count (rule #1133). The baseline, the seven "no runs" columns, the table and the age span are kept. The guard is `B.state == 'ok'`, so any future state also draws no scale. The Overview page shrinks in this state; no Tailwind class, no CSS.
