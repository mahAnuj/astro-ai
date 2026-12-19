# The Agents tab gains an agent roster and four per-loop reliability scorecards, none pooled and none per agent

- **Date:** 2026-12-12
- **PR / issue:** #1133 (slice 5, `refs`, does not close it); rider #1833 (the Issue-flow skipped-days line shows in every branch). #1484 (375px drawer and sticky header) is deferred, see below. The data is `src/astro_ai/ops_agents.py` (commits f5664567 and eff8dc09); the markup, CSS and the rider are this commit.

## Why, measured

The Agents tab held one panel, "Agents right now": the live grid of agent cards. The #1133 mock-up
wants an agent roster and a reliability scorecard per loop. They now sit beneath the grid, which is
byte-for-byte unchanged: **Agent roster**, then **Loop scorecards**. 0 LLM tokens, 0 GitHub calls,
0 GCS operations, no script and no Tailwind class (`app.css` is not rebuilt, `verify_css_build`
stays green): the tab reads `loop.json` and `lessons.json` through `ops_data._fetch`'s 300 s cache.

**Both h2s render in every state** (file absent, `[1]`, `{}`, rows not a list, no readable collection
time) and the body degrades inside them to "unavailable, not zero", so a bad file cannot take a panel
off the page and `test_ops_tab_shell` keeps seeing them.

**One card per loop, never pooled.** The loops are the collector's `kind`: ranked cycles, issue
cycles, QA rounds, PR-fix cycles. They differ in what a task is, in minutes and in the outcome
vocabulary, so there is no "all loops" line anywhere (`test_no_pooled_all_loops_line`). A cycle whose
kind is `unknown` is counted in one sentence and is in no card; the cards' n plus that count equals
the window's rows (`test_the_unclassified_row_...`). Eight rows per card: Task success, First-pass
QA, Failure rate, Retry rate, Median minutes, Human intervention, Regression rate, Cost per
successful task. Every row prints its definition, its n, its window and **"not measurable per
agent"** in a sixth column, so the acceptance wording is literal and testable. A rate under 10 rows
prints "k of n" and says "a count, not a rate"; a zero denominator prints "not measurable", never 0.

**The roster is the same snapshot as "Agents right now"**, so the two cannot disagree. The grid keeps
refreshing; the table is as of page load and says so. Last activity is the only per-agent figure
that exists: success, retry, regression and cost are not measurable per agent, because the
build-side agents run inside one `agent-work` job and `agents_called` counts calls, not outcomes.

**No good/bad colour on any metric.** No source states a benchmark, so none is invented. The roster's
state is a word beside a dot (`test_a_state_is_a_word_beside_the_dot_never_colour_alone`), the dot
using the same state tokens as the grid.

### Page bytes (measured 2026-12-12, `TestClient`, real committed measurements, the 15 agent cards of
`agent_status.AGENTS` served as the snapshot)

| tab | before | after | change |
|---|---|---|---|
| overview | 240,792 | 240,792 | 0 |
| agents | 93,596 | 118,706 | +25,110 |
| workflows | 125,003 | 125,003 | 0 |
| runs | 652,216 | 652,216 | 0 |
| backlog | 170,073 | 170,071 | -2 (the rider moved one line) |
| analytics | 131,010 | 131,010 | 0 |
| monitoring | 116,379 | 116,379 | 0 |

The pinned bound is measured the way the 4b test does it: the Agents tab with `ops_agents.build`
returning its unavailable dict against the real thing. **Growth 22,235 B, pinned at <= 25,000**, and
the tab stays under `ops_tabs.OVERVIEW_MAX_BYTES` (418,318). The architect's estimate was 18-22 KB;
the first draft measured 30,132 B and was trimmed three ways: cells are styled by `nth-child`
instead of a class on every one of the 47 rows, the second `<style>` keeps its explanation in a Jinja
comment (which does not ship), and rows are one line each. About 8 KB of the growth is the eight
definitions repeated on four cards: that is the acceptance, so it stays. The per-card
`calls_text` ("calls, not outcomes: ...") is still in the dict and no longer printed: it was the
optional line the plan said to cut first.

### The groups are four, not five

The mock-up has an "On request" group. `agent_status.GROUPS` has four (build, decide, measure,
operate) and `UNSCHEDULED` has been empty since the 2026-11-19 restructure. The chips are "All" plus
the groups actually present in the data (precedent:
`2026-11-27-ops-loop-agent-system-health.md`); no fifth, always-empty chip is drawn.

### The rider, #1833

The Issue-flow panel's one skipped-days sentence used to sit inside the chart branch, so a window
whose days were all zero plus one unreadable day showed "No issues opened or closed" and said
nothing about the dropped day. The single line moved to the top of the panel body, guarded
`F and F.skipped_days`. One copy only: a second would make the #1560 mutation anchor count 2. The
error branch's dict carries no `skipped_days` (that is `ops_data._issue_flow_view`, not a template
fix), so a window where every day is unreadable still prints no count; this is left for the
data side.

## Rejected

- **Per-agent success, retry, regression or cost columns.** Unmeasurable (a shared run); any figure
  would be invented. The roster prints last activity only.
- **A pooled "all loops" line or a target line.** Violates the acceptance and hides that the loops
  differ.
- **Per-loop regression from `lessons.json`.** Its lists name no loop, kind or PR; it is a repo-wide
  sentence beneath the cards, labelled as such.
- **A client-side group filter or sortable columns.** Plain server links work with no script and are
  shareable.
- **A chart or sparkline per loop.** No acceptance criterion; extra bytes.
- **Appending the CSS to the shared `<style>`.** It would tax the six other tabs; it is its own
  `{% if tab == 'agents' %}<style>`.
- **Reusing the `.loops` table class.** It forces an uppercase 11px `!important` style onto every
  `<th>`, which makes a metric name read as a column header.
- **#1484 (drawer with a menu button, sticky header): deferred.** It is new markup in the shell of all
  seven tabs, "sticky header" is ambiguous, and the only check is a browser screenshot. It needs its
  own PR.
  Superseded for the 375px drawer by `2026-12-19-ops-rail-menu.md`.

## What no gate sees

- **Colour, dot shape, row height and the 375px layout.** Browser-only. Looked at in headless
  Chromium (system `/usr/bin/chromium` through the Python Playwright driver): 1280x800 and 375x812,
  light and dark. `document.documentElement.scrollWidth` was 1280 and 375, nothing outside a
  `.tscroll` crossed the viewport edge, and at 1280 neither table scrolls (scrollWidth equals
  clientWidth); at 375 both scroll inside their own `.tscroll`. None of this is in a gate.
- **`verify_contrast` gate 6 reads only the first `<style>`.** The tab-gated block is not scanned by
  it, so `tests/test_ops_agents_page.py` checks it: no literal colour, every `var(--x)` defined in
  the first block.
- **Whether `owner_helped` true means the owner.** The collector says "anyone outside the loop
  identities", and the definition says "someone outside the loop finished it".
- **That `rounds_per_issue` is oldest-first.** The same assumption `ops_kpis` already makes; the
  First-pass window text says the verdict list is 30 days and undated.
