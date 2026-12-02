# /admin/ops gains a Cycle Detail page at /admin/ops/cycle/<run_id>, that shows missing evidence as missing

- **Date:** 2026-12-01
- **PR / issue:** #1133, slice 3a (`Refs #1133`, not `closes`). The collector fields that fill the evidence rows (`merge_sha`, `qa_verdict_sha`, `merged_by`, `verify_run`) are slice 3b, a separate PR, so acceptance criteria 2 to 6 of slice 3 are NOT met on real data by this change.

## Why, measured

The PDF's "build the Cycle Detail page first" item (section 3A and 9) asks for one page per
cycle that says what happened, who did it, and what is bound to which commit. Before this
slice `grep -c "/admin/ops/" src/astro_ai/routes/admin.py` was 0 and nothing linked to a
single cycle.

**One cycle is one `agent-work` row of `loop.json`; its `run` is the cycle id.** No new ID
scheme, no new store. A workflow run that is not an agent-work row (a failed `agent-measure`)
has no cycle, so it is a 404 here and is never linked from anywhere.

**404 versus 200 "unavailable".** A malformed id (`../../etc/passwd`, `%00`, 40 nines, 19
digits, non-ASCII digits) or a well-formed id with no agent-work row is `404`. `loop.json`
unreadable is `200` with a short "unavailable" page, because a 5xx would be booked against
the route by `http_errors` for a fault that is the file's, not the route's. The path
parameter is a `str` parsed by `ops_cycle.parse_run_id` (`[1-9][0-9]{0,17}`): declaring it
`int` would turn a malformed id into a 422, which the page's house rule ("degrade, never
422") forbids. QA ran 17 hostile ids: all 404, none echoed unescaped.

**Missing is never inferred.** Each evidence field reads in one of four kinds, each in its own
words: a well-formed value; `absent` ("not collected for this cycle"); `null` ("none on
record"); `unreadable` (fails its check, never shown, never a link). A SHA must be 40
lowercase hex and a login inside GitHub's alphabet before it can reach an href. QA ran a real
merged cycle with no evidence fields: every row read "missing", and a PR number did not
produce a merge SHA.

**The new fields are stripped from the Runs blob (`EVIDENCE_KEYS`).** `_loop_view` spreads
`**r`, so once 3b lands the 13 evidence fields would ride along in every Runs row. QA measured
`/admin/ops?tab=runs`: 555,303 B on `main` and on this head with today's committed
`loop.json`; with the 13 fields set on all 478 merged rows, 738,377 B on `main` (+183,074) and
555,303 B here (+0). Removing the strip is caught by the tests.

**The route reads only `_fetch("loop.json")` and `_fetch("lessons.json")`** (300 s in-process
cache), never `snapshot()` (which can call GitHub live). With `urlopen`, httpx, `requests`,
`subprocess`, sockets, `snapshot` and every storage write patched to raise, all pages still
render. 0 LLM tokens, 0 new GCS reads, 0 GitHub reads at request time, 0 storage, no
`.github/workflows/` edit.

**Links into the page.** Recent activity (`ops_activity._run_url`) and, since QA round 1, the
drill sheet: a cycle row links by its own `run`, a merged-PR row and a failed-run row link by
the `cycle` that `ops_cycle.annotate()` sets on `today_shipped` and `today_failed` only when
the run is an agent-work row. One helper, `cyc()` in `admin_ops.html`, builds the href from a
number that passes the route's own run-id rule, so a link cannot land on a 404. A PR or issue
number is never used as a run id (pinned by `test_cycle_rows_link_by_their_own_run_and_pr_and_run_rows_by_the_annotated_cycle`).
Cost: 435 bytes of template; every `test_ops_*` byte cap still holds (1678 tests pass).

**The page is standalone** (it does not extend `base.html`): its own inline `<style>` with the
`/admin/ops` tokens, no Tailwind class, no external font or script, `noindex`, `<main
id="main-content">` for the repo-wide skip-link test. `scripts/verify_contrast.py` Gate 6 now
reads it too and goes red on a lowered token (QA sabotaged `--ink-dim` in a copy: red, naming
`admin_ops_cycle.html`).

**Rejected.** Putting the page behind the Runs tab as a JS panel: it would add every cycle's
timeline to the Runs blob (555 KB already). Adding the collector fields in the same PR: a
`validate_loop` failure would stall `loop.json` for the whole dashboard, so 3b is its own PR.
Showing "deployed" from `verify-production` here: that is slice 4 (Deployments); the row reads
"not recorded" and is kept apart from Verification and Outcome (PDF section 10).

**Not decided here.** Whether a "no PR" cycle should draw 13 evidence rows right after saying
the evidence does not apply (#1652, `priority:low`).
