# Cost & Usage gains Claude plan quota and App LLM usage; Agent Performance is not a fourth sub-tab

- **Date:** 2026-12-29
- **PR / issue:** refs #1133 (slice 7b; slice 8 Governance remains, blocked on the owner's question 6)

## Why, measured

Slice 7a left Cost & Usage with two panels and deferred the rest to 7b (see
`2026-12-20-ops-analytics-subtabs.md`). Two sources the repo already collects had no panel on it.

- **Claude plan quota.** The headline (weekly used and left, five-hour, resets, status, peak,
  rejected runs, age) is `ops["claude"]`, the Overview strip's own `ops_data._claude_view`, so the
  two cannot disagree (a page test reads both). The panel adds the newest 8 rows of `readings` from
  `claude_usage.json`. A figure that is not a finite number in 0..1.5 prints "not reported", never
  0: `json.loads` accepts NaN and `round(nan * 100)` raises. The alert sentence is built from
  `ops_data.CLAUDE_QUOTA_ALERT`, not retyped.
- **App LLM usage.** `measurements/llm-usage.json` (written by `scripts/collect_llm_usage.py`),
  committed roll-up over its own `days`, as of its own `generated_at`. Null is unknown: `rashifal`
  has 28 calls, 28 hits and null tokens, and only 24 of 158 `natal` calls are measured, so the token
  totals say "summed over N of M calls" (65 of 227 on the committed file). Fallbacks null prints
  "unknown" and a real 0 prints 0. The 5xx total always prints beside `http_5xx_days_recorded` and
  the window dates. Routes are capped at 20 before any row is built, with the rest as a count. The
  hit rate is computed here, floored like the collector's own `int(hits / calls * 100)`, only when
  calls > 0 and hits <= calls; a test pins it equal to the file's `hit_rate_pct`. `peak_day*` is not
  used. One caption says this is a different source from Monitoring's live Token budget panel and
  that nothing is summed across the two.
- **No new read.** `llm-usage.json` joins `ops_data.FILES` and is fetched through `_fetch` (300 s
  cache) on `sub=cost` only, as is the second look at `claude_usage.json` for its readings (the
  headline file is already read by `snapshot()`). 0 GitHub calls, 0 GCS reads, 0 LLM tokens.
- **h2s in document order on Cost & Usage:** Claude tokens per shipped fix, Claude plan quota,
  App LLM usage, Cost. Fixed literals, not conditional on state; unavailable prints a sentence
  naming the file and no number. The panels reuse the tab-gated `ax-` classes, so no Tailwind class
  was added and `app.css` is unchanged.
- **Bytes** (offline TestClient, committed data): Cost & Usage 97,018 B before (97,051 in the 7a
  record; the difference is the live clock text), 102,369 B after, +5,351 B against a +10,000 B
  ceiling a test pins. A hostile file of 100,000 routes and 100,000 readings stays under
  `ops_tabs.OVERVIEW_MAX_BYTES`.

## Agent Performance: ruled out, SUBS stays at three

There is no source for an Agent Performance panel that is not already an `<h2>` on the Agents tab
(Loop scorecards), and the page's test pins each `<h2>` to exactly one tab. A link-only sub-tab is
a "coming soon" panel, which slice 1 refused. **Reopen condition:** a named per-agent measure that
is not already an `<h2>` on the Agents tab.

## Rejected

- A shared token total across the Monitoring Token budget panel and this one (two sources, two
  windows; summing would double count and hides which is live).
- Reading `llm-usage.json` inside `snapshot()` (seven tabs would pay).
- A hit rate taken from the file, or rounded: the page computes it from the counts it prints, and
  floors, so a route of 134 in 158 reads 84% here and in the file.
- Any sentence attributing traffic or quota use to an agent (the file has no such field).
- Raising `EXPECTED_TESTS`: `verify_behaviour.py` says never raise it per PR (#446); the derived
  floor in `verify_test_floor.py` covers the new tests.
