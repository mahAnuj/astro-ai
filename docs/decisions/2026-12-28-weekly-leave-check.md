# Once a week the loop picks the busiest page where readers leave and files one fix for it

- **Date:** 2026-12-28
- **PR / issue:** this PR; reads the clicks from `2026-12-28-rashifal-onward-clicks.md`

## Why, measured

The owner, 2026-12-28: *"is the software factory loop engine not working like we are working now to find where
the user are dropping from funnel and how to recover it"*, and "yes" to a weekly check that picks one page and
one fix with a target.

Three things were already told to look at funnels, and none raised `/hi/rashifal`, which on 2026-11-28 to 12-25
was the second busiest landing (80 sessions, 24 seconds on average; `measurements/2026-12-28.md`, Lever 2 table):
- the analyst (item 5, "Funnel") reads kundli, matching and numerology;
- `seo-growth` ("the step that loses the most people") reads event totals, which are not per page;
- no export said how many of a page's readers reached a second page. `bounce_rate` means "not engaged", and
  `pages_per_session` is a mean that one long visit can carry.

Also from that report: 308 of 602 Direct sessions sit in groups with no engagement at all, and of the page edits
with a traffic metric 13 are a MISS and none a clean HIT.

**The decision:**
- `fetch_ga4.py --leaving` counts, for the 15 busiest landings, the sessions that reached a second page.
  Direct is left out. For the daily hub, a sign's own page is not a second page: since
  `2026-12-28-today-to-2027-step.md` a tap on a sign opens it, and before that the same reading opened in
  place, so counting it would score a change of layout as readers won.
- `scripts/leave_check.py` picks one page by rule in `agent-discover` (Mondays). On a page opened for a quick
  answer, a reader who read and left is not counted as lost.
- **Too little data is an answer.** A page is picked only if its traffic could show a rise of 20 points or less
  in 28 days. The target is the smallest rise it could show, at least 10 points.
- `seo-growth` writes the one fix. It must change what the reader can do next, not the title or the text.
- The issue is an ordinary `growth` issue: ranked, built, judged and merged as the others are, with no new hold.
  The analyst scores it from `measurements/ga4-leaving.json`.
- **The table reaches the report only when the run wrote one.** `leave_check.py report` adds the table to an existing /tmp/report.md that lacks the heading, and creates nothing: a run with no report is a failure in agent-discover's "Publish the report" step, and tests/test_leave_check.py pins that no file appears. The pick is still in /tmp/leave-check.json and the step summary.
- One pick a week, and a page is left alone while its fix is built or scored.

**Rejected:**
- *A new agent or workflow.* `agent-discover` already has the day, the data access and the role.
- *Let the agent choose the page from a table.* That is what did not happen.
- *Rank by the share that leaves.* The worst shares are pages with a handful of visits.
- *Pick on 28 days.* A page that got busy last week is diluted by three quiet ones.

## Tokens

0 on the site. 16 GA4 requests per run, no new model run: `seo-growth` already runs that day.
