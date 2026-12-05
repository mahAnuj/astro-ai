# The Workflows tab's run counts come from a separate collector file, `measurements/workflow-runs.json`

- **Date:** 2026-12-05
- **PR / issue:** #1133 (slice 4a of 4; `Refs`, never `closes`). Slice 4b, the tab, is the next cycle.

## What was decided

`scripts/collect_agent_performance.py` writes a second file, `measurements/workflow-runs.json`,
**after** `agents.json` and walled off from it. It holds, per workflow in `agents.json`'s loop
list: the 1, 7 and 30 day run counts in five buckets plus `reran`, the declared triggers, and
whether a job-level `if:` names `vars.LOOP_PAUSED`. It also holds the `LOOP_PAUSED` value the
collector was handed, and the latest 20 `verify-production` runs on a push or a dispatch.

A new file, not new keys in `agents.json`: `chief.md` runs `cat measurements/agents.json` whole
(38,121 B today), so ~26 KB of run mixes there would add about 7k Claude-subscription tokens to
every chief review for data chief never reads, and a bad block would sit beside the alert data.
If the owner prefers one file, the schema moves under `agents.json["workflow_runs"]` unchanged.

## Why, measured (2026-12-05, against the live API, read-only GETs)

Probes the design rests on:

- `actions/workflows/<file>.yml/runs` takes the file name. `total_count` caps at **2,500**
  (agent-merge: 4,187 runs in 30 days). Listing stops at **1,000** results per search: page 10
  returns 100, page 11 returns 0.
- `status=` accepts a conclusion but **not `startup_failure`**, which agent-merge produces.
  A count-per-status design would file real failures under "other". Rejected.
- **`created=A..B` with full timestamps is exact to the second and inclusive at both ends.**
  Run `47429357733` was created at `21:31:00Z`: the ranges `21:31:00Z..21:31:00Z` and
  `21:30:59Z..21:31:00Z` return it, `21:30:59Z..21:30:59Z` and `21:31:01Z..` do not. The
  `+00:00` spelling returns 0 (the `+` is read as a space), so only the `Z` form is used.
  This is what makes bisection safe: `[a, mid]` and `[mid+1s, b]` lose and repeat nothing.
- **Cross-check against the collector's own numbers, same `generated_at`:** verify-production
  1/7/30 d = 6/50/382, agent-steward 7/46/256, agent-work 19/134/692, agent-prioritise 4/28/67,
  each equal to an independent `gh api` count over the same range. The bisected agent-merge
  (4,187) and qa-on-green (2,439) 30-day totals equal the sum of six independent 5-day slices.
- **`LOOP_PAUSED` is not readable with the job token.** `GET /actions/variables/LOOP_PAUSED`
  returned 403 "Resource not accessible by integration". The collector therefore reads
  `os.environ`: absent is `null` ("not passed to the collector"), present is `true` only for
  `raw.lower() == "true"` with no trimming (as `dispatch_cycle.sh` and the expressions do), and
  a skipped job is never taken as evidence of a pause.

### Cost, measured with the runner's App token (not `GITHUB_TOKEN`; a different quota)

| | measured | plan's estimate / ceiling |
|---|---|---|
| quota-spending requests (the file's `requests`) | **196** | ~200-230 estimated; `RUNS_BUDGET` 260 |
| the crawl's wall clock | **381 s** (PR author), **408.5 s** (measured by QA on PR #1711) | 90-240 s estimated; `RUNS_SECONDS` 600 (was 420) |
| the whole script, incl. the existing ~115 requests | 7 min 35 s | none |
| `workflow-runs.json` | **26,472 B** (27 workflows, 20 deployments) | ~20-25 KB |
| workflows read | 27 of 27 | |

The budget held, so the plan's fallback was **not** applied. **The wall clock is the thin part:**
a full 100-row page costs ~2 s server-side (a `per_page=1` call costs ~0.34 s), the crawl is
serial, and 381 s (408.5 s as QA measured it) left 39 s (11.5 s) of margin before a slow day
nulls the largest workflows with `why: "budget"`. That outcome is safe (null, never a short count) but it would blank the
agent-merge row. Options, in order of cost:

1. `WINDOWS = (1, 7)`: measured **52 requests, 81.5 s, 21,252 B**, no other change (the crawl
   range, the validator and the file's `windows` all read it). Loses the 30 d donut.
2. Raise `RUNS_SECONDS`: the `commit` job has no step timeout and the step is `continue-on-error`.
3. The plan's section 7 escalation: carry completed UTC days forward, recrawl two days (~25
   requests). Stateful, so not v1.

**Update 2026-12-05 (#1712):** option 2 was applied: `RUNS_SECONDS` is now 600, at least 1.4x
the slowest measured crawl (408.5 s), pinned by
`test_the_wall_clock_ceiling_keeps_headroom_over_the_measured_crawl`. Option 1 stays rejected
(it loses the 30 d donut) and option 3 stays deferred.

The rate floor (`RATE_FLOOR = 250` of the shared 1,000/h `GITHUB_TOKEN` budget) could not be
measured from here; the App token's meter fell by about 500 during the two crawls.

## How it runs, and the workflow edit it does NOT need

`agent-measure.yml`'s step "Collect agent performance" already runs
`python3 scripts/collect_agent_performance.py --repo "$GH_REPO" --out measurements/agents.json`.
`--runs-out` defaults to `measurements/workflow-runs.json`, so **the existing step writes the new
file with no workflow edit**, and `publish_measurements.sh --path measurement` publishes the
whole directory. Nothing under `.github/workflows/` is touched.

## The one owner follow-up (owner act #1: the loop cannot author a workflow file, #421)

Until it lands, `loop_paused` reads `{"value": null, "why": "not passed to the collector"}` on
real data and the tab will say "unavailable". In the "Collect agent performance" step's `env:`:

```yaml
          LOOP_PAUSED: ${{ vars.LOOP_PAUSED }}
```

The same line `qa-on-green.yml` and `agent-steward.yml` carry. Extend `tests/test_loop_pause.py`,
which pins which steps carry the variable, in the same PR. The value is as old as the last
collection, so the page must show its `read_at`, never "now".

## Choices that a reader may want to check

- **Buckets (`CONCLUSION_BUCKET`).** `success`; `failure` = `failure`, `timed_out`,
  `startup_failure`; `cancelled` apart (most are concurrency supersedes); `skipped`; `other` =
  everything else, including in-progress and queued runs, whose conclusion is null. The five sum
  to `total` by construction and the validator re-checks it.
- **`reran` is a stat, not a bucket** (`run_attempt > 1`, any conclusion). Making Retry a donut
  segment, as the mock-up does, would count a run twice, once by its conclusion and once as a
  retry, and the segments could not sum to the total.
- **Not read is `null` with a word from a closed set** (`budget`, `rate`, `api`, `truncated`,
  `mismatch`, `invalid`), never zero. A workflow whose API answer is `total: 0` is a real zero
  (the eight `zz-probe-*` rows). A missing key, a null and a zero are three statements.
- **Cheapest first.** Page 1 of every workflow's 30-day range is read first (it is reused), then
  workflows are counted in ascending size, so a budget cut drops the largest and says so.
- **Mismatch.** The distinct run ids must equal the sum of the ranges' `total_count`, else
  `mismatch`. A run repeated across pages is therefore a loud null, not a silent double count.
- **No free text from GitHub.** The jq asks for ids, conclusions, statuses, attempts, SHAs, events
  and timestamps only: no run name, title, branch or actor. Workflow keys, triggers, SHAs, ids
  (at most 18 digits, as `ops_activity.RUN_ID_DIGITS`) and words are regex-checked, and gh's
  stderr never reaches the file. `deployments.dropped` counts a malformed deploy row that was
  dropped rather than repaired.
- **Deployments** are `verify-production` runs on a `push` or a `workflow_dispatch` (agent-merge
  dispatches it after merging). The weekly `schedule` run is a drift check and is excluded. They
  are verification runs, not a Cloud Build record; 4b must say so.
- **Triggers and `pausable`** come from a line regex (the `commit` job has no PyYAML), compared in
  the tests with `yaml.safe_load` over every file in `.github/workflows/`. A file that is not in
  the tree (the `zz-probe-*` workflows) reads `null`, never `[]` or `false`.
- **An invalid document is written as `{"ok": false, "why": "invalid"}`, not omitted:** a missing
  file reads as "the collector never ran", a different fact. `agents.json` is written first and
  `main()` still returns 0.
- **Rolled back by deletion:** `agents.json` is untouched, nothing reads the new file yet, and a
  push of `measurements/` alone builds nothing.

## Rejected

Per-status count requests (`startup_failure`, the 2,500 cap, no `run_attempt`, ~285 requests); one
repo-wide `actions/runs` listing (capped at 1,000 against ~16.6k runs a month); counting 1 d and 7 d
but estimating 30 d (two definitions of "failed"); Retry as a segment; reading `LOOP_PAUSED` with a
PAT or an App token (a new secret and scope, owner act #3); inferring a pause from a skipped
`agent-queue` or `measure` job; editing `agent-measure.yml` here.

## Tests

`tests/test_collect_agent_runs.py` (102 tests, hermetic: an in-memory GitHub that applies the
probed inclusive range, the 1,000 listing cap and the 2,500 `total_count` cap) and 19 mutation rows
in `scripts/mutations/2026_12_05_1133_ops_workflow_runs_collector.py`, each re-breaking a guard
and naming the test that goes red. The tab renders within 64 B with and without the file, because
nothing reads it until 4b.
