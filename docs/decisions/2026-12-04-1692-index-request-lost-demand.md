# The request-indexing list ranks by demand across two windows and lifts pages that lost it

- **Date:** 2026-12-04
- **PR / issue:** #1692 (found from #1690)

## Why, measured

`rank_requests()` sorted `request_indexing` by the current window's impressions only. The four
pages in #1690 (`pushya-nakshatra`, `jupiter-remedies`, `santan-prapti-children-in-kundli`,
`chandra-moon-in-vedic-astrology`) had 183, 66, 38 and 36 impressions in the previous window
and 0 in the current one, so a page fell off the list at the moment it dropped out of the
index. Replayed (#1696) over the committed `measurements/index-status.json` rows, each given
`impressions_prev` from `measurements/gsc-trend-page.json` via `load_impressions(...,
"impressions_prev")`, then the stale-or-not-indexed set the picker builds (inspected, not blocked,
not canonical mismatch: 182 of 215 rows, 4 of them ask-first next-year pages): a sort-key change
alone, ordered by `_demand`, then priority, then URL, ranks the four pages 18, 29, 37 and 38 of
182. With the ask-first tier in front of that sort (the order the shipped code puts them in),
22, 33, 40 and 41. Either way a key change cannot reach a 10-row list, so a lifted tier is
required.

## The rule

- Rows sort by `_demand` = the larger of `impressions` and `impressions_prev`, then priority,
  then URL.
- `_lost`: `not_indexed is True`, `impressions` is an int equal to 0, `impressions_prev` is an
  int above 0. An unknown (`None`) is never lost. A blocked, canonical-mismatch or
  not-inspected row never reaches the picker, so it is never lifted.
- At most `LOST_MAX = 4` lost pages are lifted, behind the ask-first (next-year) tier. The
  lifted tier (ask-first plus lost) is cut to `limit - 2`, so two of the ten slots always go to
  stale pages. Ask-first keeps its own cap of `limit // 2`.
- The cut is `max(limit - 2, limit // 2)` (#1696), so a small limit still lifts: limit 2 lifts one
  ask-first page, as before #1692, limit 1 lifts none, and limit 10 is unchanged at 8.
- `impressions_prev` comes from `gsc-trend-page.json` beside the impressions file, so no flag
  and no workflow change. A missing, malformed or wrong-shape file gives `None` for every row:
  the ranking is current-window only, as before, with exit status unchanged. The document
  records `impressions_prev_source`.

## Rejected

- **Sort key alone.** Ranks the four pages 18, 29, 37, 38 of 182, or 22, 33, 40, 41 behind the
  ask-first tier (above).
- **A `--impressions-prev` flag or a workflow edit.** The sibling file is already written by the
  same collector job; a flag adds a second path to keep in step, and workflow edits are outside
  what an engineer can author.
- **A blended score** (weights on current and previous). Unexplainable in the panel, and the
  weights would be unsourced.
- **A separate `must_request` key.** The panel and the owner read one list; a second list is a
  second thing to forget.
- **Widening the list past 10.** The owner's daily Request-indexing quota is about 10.
- **Counting a partial drop as lost** (a page at 5 now, 183 before). It still has demand and is
  ranked by it; only a page with nothing left is lifted.
- **Hand-editing `measurements/index-status.json`.** Generated, overwritten on the next run.

Tokens: 0 LLM tokens.
