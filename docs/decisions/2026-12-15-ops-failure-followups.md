# The Monitoring failure view is bounded and its captions name the overlaps; window alignment is split out

- **Date:** 2026-12-15
- **PR / issue:** closes #1833; refs #1843 (parent, stays open); the window-alignment work is #1889.

## Why, measured

QA's follow-ups on #1841 (`src/astro_ai/ops_failures.py`). Nothing renders `failures` yet (slice 6b is the
markup), so every change here is data-level and a plain revert undoes it. 0 LLM tokens, 0 new reads: the
functions are pure over dicts `snapshot()` and `_fetch` already hold.

Bounds, measured on a dev machine with `/tmp` scripts (not committed), before then after:

| input | before | after |
|---|---|---|
| `_gate`, 50,000 `by_test` rows, 3 PRs each | 0.25 s | 0.10 s |
| `_gate`, 50,000 rows, 40 PRs each | 1.57 s | 0.09 s |
| `_workflow_failures`, 100,000 failing workflows | 0.20 s, 6.89 MB returned | 0.19 s, 0.00 MB (25 members) |

The issue reported 4.1 s and 7.2 MB. The time was not reproduced on this machine with those shapes (a
runner is faster, or the issue's rows carried longer PR lists); the size was, to within 5%. The cost
that was real is the per-row sort and link building for rows that are never drawn, and the unbounded
member list, so both are now built only up to their cap.

## Decisions

- **#1833 item 1 was already fixed on main** by #1838: `admin_ops.html` reads
  `{% if F and F.skipped_days %}` above the error / empty / normal branch chain, pinned by
  `tests/test_ops_series_row_tolerance.py::test_the_empty_window_still_names_a_dropped_day`. No template
  edit here.
- **`gsc_dropped` is checked at its one read, not in the shared `_int`.** `_int` feeds `_daily`, `_bars`
  and `closers`, and `ops_data.py` records its whole-float tolerance as deliberate (#1560); tightening
  it would turn a `clicks: 12.0` day from counted into skipped. `_organic` now adds `gsc_dropped` only
  when it is an int in `0..10_000` (`_traffic_view` writes `len(raw) - len(dict_rows)`, bounded by the
  file). A float, a bool, a string, a negative and a huge count add nothing.
- **Overlap is stated, not computed.** A failed verify-production run can be in both Workflow failure and
  Production regression; both captions say not to add the two categories, from one constant. A computed
  overlap would be a third figure drawn from two files at two windows that
  can disagree with itself. QA's caption says it counts verdicts, not distinct PRs.
- **Caps.** One `MAX_MEMBERS` (25) for members, workflows and unread workflows; `MAX_CLUSTERS` (12) for QA
  themes, plus `untagged`; `MAX_GATE_ROWS` (10) built after counting. Totals are always the full count and
  the caption or note says "top N of M shown". Reverts are now sorted newest first, which their note
  already claimed.
- **Workflow members link to `?tab=workflows&window=30`, not `?wf=<name>`.** On the Workflows tab `wf=` is
  the pause-state filter (`all | active | paused`; anything else is "all"), so a name there opens no
  record. The 30-day window is the one the count came from, so the target ring shows the same number. A
  per-row anchor needs a template edit nothing consumes before slice 6b, so it goes with #1889.
- **Window alignment is split to #1889.** The unavailable app row used to say "last 30 days" whatever was
  selected; it now names the picked day, the selected N days, or "the selected window"
  (`_app_window_text`). Making QA rejection, regression and workflow follow `?window=` / `?day=` is not
  done: those rows carry only `at`, so it needs a `now` the route does not pass, a UTC-vs-IST day rule and
  a pinned test clock; `lessons.repeated_themes` is a 30-day aggregate, so "recurring" at 7 days would
  reverse `2026-12-12-ops-failure-intelligence.md` ("Recurring is exactly repeated_themes"); and the
  markup that labels each panel's window is slice 6b. Deciding the semantics before that markup exists
  risks doing it twice.
- **Not done:** capping the parsed file size in `_fetch`. Only a committed `measurements/` change reaches
  it, and that path skips the gates; noted here, not fixed.
