# The night's figures are saved whether or not the analyst wrote a report

- **Date:** 2027-01-02
- **PR / issue:** this PR

## Why, measured

GA4, Search Console, index and server counts stood still from 2026-12-30 to 2027-01-02. Every night fetched them; the
commit job copied them only beside a report, and the analyst wrote none:

- 12-31 and 01-01: the Claude weekly limit refused the run (1 turn, no cost).
- 01-02: it reached its 60-turn limit at turn 61 and had not started the report. 12-26 ended the same way; 12-29 finished
  on turn 60. Earlier in December most nights took 27 to 49 turns.

No alarm fired: `measurement-stale` reads agents.json, which another step writes, and `traffic-drop` skips old figures.

**The decision:**
- `scripts/save_figures.py` saves every file of the run that parses, report or not, before the growth split and the lessons
  read them. A cut-off file is refused and the previous one stays.
- It records in `measurements/figures.json` when each file and the report was last saved. `figures-stale` is raised
  after 32 hours, the repo's own limit for one missed night.
- The analyst starts its report after step 1 and marks it `UNFINISHED` until the last section. Its turn limit is 80, as
  for the discovery, design and prioritise runs.

**Rejected:** re-running the missed nights. Each export covers 7 to 30 days, so the next run fills them.

**Cost:** up to 20 more turns on a heavy night, from the same Claude subscription. A 60-turn night was listed at $2.19.

## Tokens

0 Groq tokens.
