# QA rejection, Production regression and Workflow failure follow the selected window

- **Date:** 2026-12-16
- **PR / issue:** #1889 (split from #1843); the rule it meets is #1133's "every panel obeys the global range".

## Why, measured

`src/astro_ai/ops_failures.py` counted these three categories at a fixed 30 days while the Monitoring tab
defaults to 7 and the Workflows tab follows `?window=`. At the live files (generated 2026-12-16) the
same page read QA rejection 40 / 3 / 0, Production regression 9 / 2 / 0 and Workflow failure 322 / 137 / 20
at 30 / 7 / 1 days: the 7-day page was showing the 30-day figure under a "7 days" selector. Data only:
no template and no route edit; the markup that labels each panel is slice 6b. **Cost: 0 LLM tokens, 0
GitHub calls, 0 GCS ops.** The functions stay pure over dicts `snapshot()` and `_fetch` already hold.

## Decisions

- **The window is rolling, and its end is each file's own `generated_at`.** `lessons.generated_at` for QA and
  regression, `workflow-runs.json`'s own `counts[str(days)]` for workflow. The cutoff is that end minus
  N x 24 h with no calendar-day rule, so there is no UTC-versus-IST edge and no `now` the route does not
  pass; `now` stays an accepted, unused argument. A row counts when `at >= cutoff` (a row exactly at the
  cutoff counts) and there is no upper bound. A page therefore does not drift while the file is cached.
- **At 30 days nothing is filtered**, which keeps today's behaviour and needs no stamp. Below 30, an
  unreadable `lessons.generated_at` makes QA and regression `unavailable` with a reason, never 0; a row
  whose `at` cannot be read is left out and counted in `reason`. A workflow lacking `counts["<days>"]` is
  "not read", never 0.
- **A picked day falls back to 7 days with a note**, the `ops_workflows._window` rule, called once with no
  file so the available windows stay `APP_WINDOWS`. The collectors write rolling windows only, so a picked
  day would claim precision they lack. `window["note"]` carries the sentence for slice 6b.
- **"Recurring" is a theme with `REPEAT_AT` (2) or more rows inside the selected window.** `repeated_themes`
  is a 30-day aggregate and is no longer read. At 30 days the two agree
  (`test_at_30_days_recurring_equals_the_collectors_repeated_themes` on the live file, and
  `test_the_repeat_threshold_matches_the_collector` for the constant, which mirrors
  `scripts/collect_lessons.py`); at 7 a theme seen twice over a month but once this week is not recurring.
- **Workflow members and `link` use `_href(days)`**, the Workflows view at the window the count was read
  at, so the target ring shows the same number.
- **`lessons.window_days` no longer changes the label**; `window_text` is `last 1 day` / `last N days` for
  all three, and the top-level `window` is `{days, label, as_of, note}` in every state.
- **Not touched:** the App category and `_app_window_text` (#1892).

## Supersedes, without editing them

- `2026-12-12-ops-failure-intelligence.md`: *"Recurring" is exactly `lessons.repeated_themes`, so a theme seen
  once is not recurring.* Recurring is now defined in the selected window; at 30 days it is still exactly
  that set, which a test pins.
- `2026-12-15-ops-failure-followups.md`: *Window alignment is split to #1889.* It is done here.
- `2026-12-15-ops-failure-followups.md`: *Workflow members link to `?tab=workflows&window=30`, not
  `?wf=<name>`.* They now link to `?tab=workflows&window=<days>`; the reason `wf=` is never used (it is the
  pause-state filter) stands.
