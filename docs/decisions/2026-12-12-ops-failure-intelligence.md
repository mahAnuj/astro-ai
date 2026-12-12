# The Monitoring tab gains a failure view: four categories, three unclassified, never pooled

- **Date:** 2026-12-12
- **PR / issue:** #1133 (slice 6, `refs`, does not close it). This file records the data side
  (`src/astro_ai/ops_failures.py` and the route read); the markup is the next commit and extends it.

## Why, measured

The #1133 mock-up wants failures grouped by kind. Nothing assembled that. The view reads three
committed files through `ops_data._fetch` (300 s cache) and the App health dict `snapshot()` already
holds: 0 GitHub calls, 0 GCS reads beyond `snapshot()`'s own, 0 LLM tokens. They are read on
`?tab=monitoring` only (`failures` is None on the other six tabs); `gate_failures.json` joined
`ops_data.FILES` so a checkout holding only it still finds `measurements/`.

Totals on the committed files (2026-12-12): QA rejection 57 (66 theme tags over 57 rows, 19 untagged),
production regression 13 (13 verify-production failures + 0 reverts), workflow failure 297 over 11
workflows, gate failures none red over 2 open PRs.

## Decisions

- **Workflow failure comes from `workflow-runs.json`, not `agents.json`** (a deviation from the issue
  text). `agents.json.loops` keeps only the last conclusion of each loop, so it cannot yield a count;
  `workflows[*].counts["30"].failure` can, filtered through `ops_workflows._visible` (drops `zz-probe-*`).
- **QA clusters overlap and the category total is the row count.** A FAIL can carry several themes, so
  the clusters do not sum to the total, and the caption says so. "Recurring" is exactly
  `lessons.repeated_themes`, so a theme seen once is not recurring.
- **The app-error row is labelled "App error (LLM-backed routes)", not "LLM provider error".**
  `events.error_breakdown` counts every `type == "error"` event, and the only writer is
  `routes/llm_support._fire_error_alert`, called from the except branch of each LLM-backed route; it
  records any exception raised there (a rejected chart input too), so provider failures are a subset.
- **App errors are charted only at the 30-day window.** `ops["app"]` follows `?window=` and `?day=`; at
  any other window the row reads "counted over N days in App health; open window=30 to chart it" and
  draws nothing, never a 0.
- **Gate failures are a list, not a bar.** `gate_failures.json` is a snapshot of the open PRs now, not a
  30-day window. `fetch_failed > 0` reads "logs not fetched", never "none red"; red PRs with no test name
  read "no failing test name was read".
- **Tool/API failure, duplicate execution and timeout are named, with no number.** No source records them.
- **Null is never zero.** An absent file, a non-object, a non-list or a non-integer count is
  `unavailable` (a workflow with one is listed as not read and left out of the total).
- **Hrefs** are built from `GH_REPO` plus an integer; a file-supplied URL is kept only when it starts
  with `https://github.com/<GH_REPO>/` and holds only URL characters.

## Rejected

- **Charting `errors.ops_findings`.** Empty, and it is not a failure kind.
- **A pooled "all failures" total.** The four categories count different things.

## What no gate sees

- The revert row shape `{sha, message}` is ASSUMED from `scripts/collect_lessons.py`: the committed file
  holds no revert. The gate row shape `{test, prs}` is read from `collect_gate_failures.py`, not seen
  with data.
