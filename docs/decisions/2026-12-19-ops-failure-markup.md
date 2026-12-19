# The Monitoring tab draws failure intelligence as one table, native disclosures and a snapshot panel

- **Date:** 2026-12-19
- **PR / issue:** #1133 (slice 6b; slices 7 and 8 remain, so `refs`, never `closes`). Builds on
  `2026-12-12-ops-failure-intelligence.md`, `2026-12-15-ops-failure-followups.md` and
  `2026-12-16-ops-failure-window.md`.

## Why, measured

`ops_failures.build` already computed the four failure categories, their clusters and the gate view,
and `admin_ops.html` ignored the dict. This slice draws it. **Cost: 0 LLM tokens, 0 GitHub calls, 0 GCS
ops**: the route is unchanged and the template prints an already-built dict.

Bytes of `/admin/ops?tab=monitoring` on the committed `measurements/` (TestClient, `agent_status.snapshot`
stubbed, `urlopen` raising), the template at the slice-5 head against this slice:

| window | before | after | growth |
| --- | --- | --- | --- |
| 1 | 119,612 B | 129,210 B | +9,598 B |
| 7 | 120,037 B | 131,310 B | +11,273 B |
| 30 | 121,452 B | 142,460 B | +21,008 B |

The other six tabs measured byte-identical (overview 239,684; agents 111,576; workflows 128,859; runs
720,711; backlog 171,679; analytics 134,850), because the `<style>` and both panels are gated on
`tab == 'monitoring'`. With every list at its cap (13 QA clusters of 25 members, 25 + 25 regression
members, 25 workflows, 10 gate rows) the page is 256,333 B, the failure panel 120,874 B of it, against
the 418,318 B `ops_tabs.OVERVIEW_MAX_BYTES` ceiling. The architect's 94,828 B baseline was measured on another
fixture; the tests measure their own bare page (`ops_failures.build` returning None), which is the only
number that matters.

## Decisions

- **Two panels, two h2s.** "Failures by kind" is windowed; "Failing tests on open PRs" is a snapshot of the
  open PRs now and says "now, not a window". One panel would mix the two scopes under one label.
- **No second window picker.** The categories follow the existing `?window=` picker in Token budget, which
  sits directly above. The panel says so in one sentence and names which categories are rolling and which
  are calendar days; the window label printed is the dict's, never typed in the template.
- **The chart is a table.** One row per category, always four: category, failures, window, a bar, a note.
  The bar is a 100-unit SVG per row whose width is the dict's `bar_w` (step 1, one linear scale shared by
  the readable categories), so the template does no arithmetic. Every figure is also a cell, so a screen
  reader and a sighted reader read the same text and colour carries nothing.
- **Unavailable and not charted are words.** `total_text` is printed as given ("unavailable", "not
  charted"), the reason sits in the note cell, and no bar is drawn. App error at the default 7-day window is
  the common case and reads "not charted" with a link to the longest window.
- **Clusters are native `<details>`**, closed by default, reusing `q-fold`. No script, no JS drill-down, no
  `ops_json` blob growth. A recurring cluster carries the word "recurring" in a bordered chip.
- **The four are never added.** A fixed sentence says they count different things and share a bar scale only
  so they can be seen side by side.
- **A tab-gated `<style>` with its own `fi-` prefix**, tokens only, no Tailwind class, so `app.css` is
  unchanged and no CSS rebuild is needed. `verify_contrast` gate 6 reads only the first `<style>`, so
  `tests/test_ops_failures_page.py` carries the tokens-only and defined-token checks for this block.

## Rejected

- A chart library or a data-drill sheet: the issue forbids a library, and a sheet needs the members shipped
  to the client twice.
- One SVG for all four bars: needs a per-bar `y` the template may not compute.
- Own-scale bars or a log axis: both make 5 failed runs look like 395.
- A pooled total or stacked bar: already refused by `2026-12-12-ops-failure-intelligence.md`.
- A Jinja macro or `{% include %}`: every tab here is inline and its CSS tab-gated.

## What no gate sees

The look of the table and bars, light and dark, and 375px overflow are browser-only. Checked in headless
Chromium at 375x812 and 1280x800, light and dark: `document.documentElement.scrollWidth` equalled the
viewport in all eight renders. The tables scroll inside `.tscroll`.
