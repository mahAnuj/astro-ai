# The Workflows tab shows run outcomes as a ring, the workflows as a table and verify-production as Deployments

- **Date:** 2026-12-05
- **PR / issue:** #1133 (slice 4b, template half; does not close it)

## Why, measured

Slice 4a's collector writes `measurements/workflow-runs.json`: per workflow and per window
(1, 7, 30 days) the runs split into five buckets, the pause variable as it was read, and the
last 20 `verify-production` runs. Slice 4b's backend (`ops_workflows.py`) turns that into a
fully pre-computed dict; this step is the three panels that print it, above Team on
`/admin/ops?tab=workflows`.

- **Workflow runs.** A ring of plain SVG circles with the dict's `stroke-dasharray` strings (no
  chart library), `role="img"`, an `aria-label` naming the window, the unit ("in runs"), every
  count and the total, a visually hidden `<table>` with the same numbers, and a visible caption
  with period, unit and source file. **Re-runs are printed beside the total and are not a
  segment**: a re-run has a conclusion too, so it is already in one of the five buckets and a
  sixth segment would count the run twice (the 4a record). A workflow whose counts could not be
  read is named with a word and left out of the total ("N of M workflows read"); null is never 0.
  A test reads the rendered page and asserts legend == centre figure == the sum of the table's
  Runs cells.
- **Workflows.** One row per workflow with Trigger, Last run (conclusion colour from the
  collector's `last_run_health`, never from the word), Runs and Status. All / Active / Paused are
  plain server links (`?tab=workflows&window=D&wf=...`, no script). **Paused reads "unavailable"
  with the file's own reason and the read age while `loop_paused.value` is null**, which is what
  the real page says today because `agent-measure.yml` does not pass `LOOP_PAUSED` to the
  collector (owner act, unchanged from 4a: add `LOOP_PAUSED: ${{ vars.LOOP_PAUSED }}` to the
  "Collect agent performance" step and extend `tests/test_loop_pause.py`). That render is the
  specified behaviour, not a defect.
- **Deployments.** The label is "verify-production runs, not a deploy record" and no row says
  "deployed". A cycle link appears only for a commit that maps to exactly one PR and a PR that
  `ops_cycle.cycle_for_pr` can open; otherwise "no matching cycle". The word "cycle" occurs only
  in that cell (and the one "cycle links unavailable" note); the ring and table panels never
  contain it, because their numbers are workflow runs, not agent-work cycles. The page test
  exempts exactly `td.wf-cyc` and `p.wf-cyc-note`, and checks the cell text is one of the three
  wordings.
- **All three h2s render in every state** (ok, unavailable, invalid, file absent); the body
  degrades inside them, so a later `{"ok": false}` cannot take a panel off the page and
  `test_ops_tab_shell` stays green.
- **No new token, no Tailwind class**, so `app.css` is untouched. The ring's five fills are
  `--shipped`, `--failed`, `--nothing`, `--c2`, `--open`, all already in `verify_contrast.OPS_FILLS`.
  Never colour alone: the legend prints label, count and percent beside every swatch.
- **The CSS is a second `<style>` that exists only on the Workflows tab** (`{% if tab == 'workflows' %}`),
  not appended to the page's one block: appended there it added 1,744 B to all six other tabs for a
  panel they never show.

### Page bytes (TestClient, repo `measurements/` on disk, `OPS_LIVE_*` off)

| tab | before | after |
|---|---|---|
| overview | 247,650 | 247,651 |
| agents | 86,524 | 86,525 |
| workflows | 98,908 | 124,336 (+25,428) |
| runs | 603,787 | 603,788 |
| backlog | 170,985 | 170,986 |
| analytics | 130,606 | 130,607 |
| monitoring | 116,164 | 116,165 |

The six other tabs moved by 1 byte (a newline), inside the 64 B tolerance. The tab is under the
30,000 B bound over a render without the file and under `OVERVIEW_MAX_BYTES`; both are asserted
in `tests/test_ops_workflows_page.py`. Table rows are one line each (the 2b rule: whitespace
ships once per row); the first draft was 128,714 B.

### Rejected

- **A sixth "re-run" segment** (the brief's mock-up): double counts; the ring could not sum.
- **Appending the CSS to the shared `<style>`:** +1,744 B on six tabs that never use it.
- **Replacing the Team loops table:** Team carries cadence, slots due and a schedule verdict this
  file does not have, and its tests pin its strings. The new panels sit above it, Team is not
  re-indented.
- **Client-side filtering:** server links work with no script and are shareable.
- **A Retry colour or pattern fill:** the legend text carries the state.

### What no gate sees

The colours, the ring's look and whether 375px scrolls sideways are browser-only. They were
looked at in headless Chromium (light and dark, 375x812 and 1280x800; `scrollWidth` 375 at 375px,
the tables scroll inside their own `.tscroll`). The tests pin markup, numbers and hrefs, not
pixels.

No path in `TRUST_BOUNDARY` is touched.
