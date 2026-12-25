# What the measurement and design runs are told, and what they collect

- **Date:** 2026-12-24
- **PR / issue:** this PR; #291, #733, #1895, #2099, #2121

## Why, measured

- **#291.** `gsc-band.json` and `gsc-all.json` have been one row per page since #272 and the prompts
  still called them queries. `ga4.json` is landing x channel: 229 rows for 157 landings on
  2026-12-24, and the run summary printed 229 as landing pages.
- **#1895.** Nothing ran `collect_signins.py`. The event log keeps 30 days, so each day it is not run
  is lost, and GA4 `login` has no control.
- **#2099.** One cohort window says how much of Direct is automated, not whether its rise is.
- **#2121.** Every full measurement run (one a day) installed a sandbox only the weekly /ask audit
  uses. If that install failed the audit still ran, with no Bash, and graded nothing.
- **#733.** The design prompt never asked for an Evidence Block. 0 of the 11 design issues open on
  2026-11-06 passed the gate, so no build cycle could take one.

**The decision:**
- Labels say pages, and landing x channel. The summary uses `landing_count`.
- `agent-measure` collects `signins.json` beside the kundli count, with the same credentials and the
  same rule: a failure keeps the previous file and never costs the analyst's run.
- `fetch_ga4.py --cohorts --previous` reads the 28 days before. `analyst.md` row 6c says what to
  report from both.
- The sandbox is installed only when the audit is due. The audit starts only once the sandbox has
  started, and a skipped audit warns and stays due. The scrub is never switched off to let it run.
- The design prompt asks for every field the gate checks, and has the agent run the gate.

**Rejected:**
- *Run the audit without the scrub when the install fails.* It reads text outsiders wrote.
- *A second cohort window inside `--trend`.* It would change a file the analyst already reads.

## Tokens

0 on the site. About 300 input tokens a design run and 150 a measurement run, on the Claude plan.
Two more GA4 requests, and about 30 bucket reads a day (one blob per day of the 30-day event log, per run; the sign-in step runs only in the once-a-day full measurement job, never on the collectors-only runs).
