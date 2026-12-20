# The Analytics tab is three server-rendered sub-tabs (Overview, Impact, Cost & Usage); Agent Performance waits for 7b

- **Date:** 2026-12-20
- **PR / issue:** refs #1133 (slice 7a; 7b and slice 8 remain), refs #2012 (the Monitoring items), #1843 bullets 1 and 2 were already fixed on main

## Why, measured

`?tab=analytics` was four panels on one page (134,812 B). Slice 7a splits it with `?sub=` and
adds two panels built only from data the repo already collects.

- **Shell.** `?sub=overview|impact|cost`, a string that is membership-tested and never echoed
  (`ops_analytics.pick_sub`); an unknown value is the default. The chip row is plain server links
  with `aria-current`, the pattern of the workflow window chips (`.winsel/.win`), no script.
  Each existing panel is gated by editing its guard line only (`a_sub == 'overview'` for Google
  index status and Traffic, `a_sub == 'cost'` for Claude tokens per shipped fix and Cost); no
  panel body moved. The `chart`/`nodata` macros were hoisted above the first panel that uses them.
- **Organic traffic** reuses `ops_trends._organic`, so the number is the Overview Key metrics
  row's, not a second definition: GSC clicks over 7 complete days against the 7 before. The chart is
  the file's own span (newest 90 rows), stated apart from the 7-day window; no sentence compares
  them. A day with no row is a gap in the line and a count in the caption, never a 0. The number
  and the chart degrade independently.
- **Analyst verdicts** counts the rows of `lessons.json` `outcomes` (the file's `outcome_counts`
  is a second copy, pinned equal by a test, after folding unknown words into OTHER), in a fixed order, each as a word and a number. 25 rows
  are listed, newest first, with "N more not shown". Each links its issue and its comment; a comment
  URL is used only if it is for that issue.
- **Bytes** (offline TestClient, committed data): Overview sub 147,887 B (was 134,812, plan ceiling
  +14,000: +13,075); Impact 104,657 B at 25 rows (the chrome alone is 92,493 B, so the plan's
  100,000 ceiling for this sub was not reachable by the panel, which adds 12,164 B; a 100,000-row
  hostile file stays under `OVERVIEW_MAX_BYTES` 418,318); Cost & Usage 97,051 B. Overview,
  Agents, Workflows, Runs and Backlog are byte-identical to the merge base once the live clock is
  fixed; Monitoring changes only by the #2012 edits.
- **#2012.** The gate sentence ("1 red of 1 open PR") comes whole from `ops_failures._gate`; a gate
  row lists 25 PRs and prints "+N more"; the not-charted reason no longer ends in an instruction
  that read as one run-on sentence with the link; at phone width the Bar column leaves layout (the
  `.vh` technique, headers kept for screen readers) so the Note column is readable without
  scrolling the table (headless Chromium, 375px: table 286 px in a 294 px region, Note right
  edge 323).

## Rejected

- **No percentage and no hit rate.** 13 of 54 verdicts are scored; PENDING (21) and other wording
  (17) are neither a hit nor a miss, so any rate silently drops them and has no honest denominator.
  Counts only, every word with its number.
- A GA4/GSC source toggle (GA4 has no channel dimension, so it cannot be "organic"); a period
  selector on the chart; a traffic-versus-verdict correlation or a computed confidence level
  (no causation claim, and n scored = 13); `lessons.json` read inside `snapshot()` (seven tabs
  would pay); a clicks series in `ops_data._traffic_view`; a second hand-written SVG chart;
  client-side sub-tabs (all panels' bytes on every load, and "each h2 on exactly one tab" breaks);
  splitting the PR in two.
- **Confidence level:** `lessons.json` carries none, so the panel says "not collected".

## Deferred, and a collector gap to file

- **Agent Performance is not rendered.** Its natural content is the Agents tab's Loop scorecards,
  and the page's test pins each `<h2>` to exactly one tab; a link-only sub-tab is a "coming soon"
  panel, which slice 1 refused. 7b decides what a fourth sub-tab holds, plus the App LLM usage and
  Claude plan quota panels on Cost & Usage.
- **Separate issue to file (not done here):** 17 of 54 verdicts read OTHER because
  `scripts/collect_lessons._LEAD` has no "MET" (rows 528, 735, 782, 1071 start "MET"). The page
  prints "other wording, read the comment" and never calls it a hit or a miss; the fix belongs in
  the collector, from the analyst's own definition of MET.
- Not measured: the cold-container latency of the `lessons.json` raw-CDN fetch (same class as the
  Monitoring tab's three reads).
