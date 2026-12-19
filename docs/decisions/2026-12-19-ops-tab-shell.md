# /admin/ops is a side rail of server-rendered `?tab=` links over one tab table, each tab ships only the data its drill-downs read, and Gate 6 guards its colours

- **Date:** 2026-12-19
- **PR / issue:** #1133 slice 1 (PR #1474, merged 2026-11-25); recorded under #1485. The shell decision is 3.5 weeks older than this file: PR #1474 touched no file under `docs/`, and QA caught it (#1485).
- corpus: n/a -- documentation, no astrological rule

## Decision

- `src/astro_ai/ops_tabs.py` `TABS` is the one place a tab's key, label and order are written. The rail is built from it (`tab_links`), the route validates `?tab=` against it (`pick_tab`) and the template loops over what `tab_links` returns, so the rail cannot list a tab the route would refuse or the reverse. `DEFAULT` is `overview`.
- Tabs are plain links, so they are shareable and work with no JS. Each carries the picked day, else the window, as `snapshot()` already prefers them.
- An unknown `?tab=` value falls back to Overview and never 422s, the rule `?window=` and `?day=` already follow. That includes `?tab=governance` (below).

## Governance is absent on purpose

Its data does not exist: the collector is slice 8 of #1133, and the container cannot read `.github/`. The issue forbids a rail item that opens a panel with no data (slice 1: Deployments and Governance "are not shown until their data exists"). So `governance` is not in `TABS` and is an unknown value like any other. Reversal: add the tab to `TABS` and its row to `BLOB_KEYS` in the same commit as the collector, not before.

## Each tab ships only the blob keys its drill-downs read

The page's `ops-data` JSON blob was 438,553 B on every tab, of which `cycles` was 364,803 B and `issues` 65,675 B, while only the drill-downs on Runs read `cycles` and those on Overview and Backlog read `issues`. `BLOB_KEYS` lists, per tab, the keys a drill-down on that tab reads (`repo` is on all of them) and `blob_for` cuts the blob to it. An unknown tab gets Overview's keys. The script guards every omittable key (`D.cycles || []`), so a missing key is an empty drill-down, never a throw. The table is not restated here; read it in `ops_tabs.py`.

Whole-page response bytes (not the blob), as reported by QA in #1485 on PR #1474 at head 29f398f (TestClient, live switches off, committed data): Overview 170,346 B, Runs 476,692 B, Agents 87,547 B. These depend on the committed data and move with it, and Overview has grown since, through slices 2a to 2d. PR #1474's own QA comment reports only the blob (73,177 B) and a page range of "88-477 KB".

The size ceiling is `OVERVIEW_MAX_BYTES = 418_318` (#1562), the cap the issue states for slice 2 (Overview no larger than that). It is the issue's number, not the size of the old page: a later measure on main 084a5ce, in a #1133 comment, found the old page was 664,114 B, so 418,318 B was a mis-measure that was kept as the hard cap. Trigger to slim the `issues` rows `blob_for` ships: a real Overview past 380,000 B. Why one constant for every page-size test: `docs/decisions/2026-11-28-ops-recent-activity.md`.

## Enforcement

- `tests/test_ops_tab_shell.py`: `WANT_BLOB` pins the exact key set each tab ships; one test checks that a drill-down a tab renders has its data on that tab (with a companion test so that check can bite); one checks the script guards every key a tab may omit.
- Gate 6 in `scripts/verify_contrast.py` reads the custom properties `/admin/ops` and the Cycle Detail page (#1133 slice 3a) define in an inline `<style>`, which Gates 1-5 never saw: text tokens >= 4.5:1, fills >= 3:1, no undefined `var()`, no literal colour in a rule, in both themes. It has `test_gate_6_*` tests in `tests/test_ops_tab_shell.py` that make each condition go red, and `test_gate_6_passes_on_both_real_pages` in `tests/test_ops_cycle_page.py`. Its module docstring now lists it; it listed Gates 1-5 only.

## Rejected

- A rail item for Governance (or Deployments) before its data exists: the issue forbids it. Settings, which the owner's mock-up shows, is not a tab either: the PDF says nothing about its contents.
- Client-side tab switching on the one existing payload, the other option in the issue's open question 8: server-rendered links were assumed there because they work with no JS and are shareable by URL.
- Shipping the whole blob on every tab, as before: 438,553 B per tab, of which `cycles` (364,803 B) is read only on Runs and `issues` (65,675 B) on Overview and Backlog.

## Cost

0 LLM tokens, 0 new GCS reads and no new storage: `ops_tabs.py` is pure and stdlib-only, and the blob is cut from what `snapshot()` already holds.
