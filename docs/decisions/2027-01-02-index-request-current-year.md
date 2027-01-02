# The request-indexing list asks first for a not-indexed page naming this year or next

- **Date:** 2027-01-02
- **PR / issue:** #2472

## Why, measured

`docs/decisions/2026-11-28-index-request-successor-pages.md` (#1571) selected pages naming
`today.year + 1` only, and accepted that on 2027-01-01 it would select 2028 pages (none exist).
That reverses badly: the same day, every page naming 2027 (the new CURRENT year) lost the lift.
Running `rank_requests` on the committed `measurements/index-status.json` with
`today=date(2027, 1, 2)`: before, `/rashifal/2027` and `/hi/rashifal/2027` were not in the top 10;
after, they are slots 0 and 1, followed by three ask-first `/learn/*-2027` pages, then the
lost-impressions pages.

**The rule.** A not-indexed row whose `/learn/<slug>` or allow-listed year-hub slug
(`YEAR_HUBS`) names `today.year` OR `today.year + 1` (digit-bounded) is ask-first. It is a
boolean, so a slug naming both years (`griha-pravesh-muhurat-2026-2027`) gets ONE reason line,
`names 2026 and 2027: ask before it has impressions`, and one slot. Everything else from #1571
and #2307 is unchanged: blocked, canonical-mismatch and not-inspected rows are skipped,
stale-only rows never qualify, and the lift is capped at `limit // 2`, which bounds what the
wider rule can take from stale pages.

**Rejected.** The issue's optional third item (a page under 14 days old whose inspection says
"URL is unknown to Google"): it needs the page's first-seen date, which the collector does not
record, and it is not what lost `/rashifal/2027`. Left out on purpose.

Cost: 0 LLM tokens; 0 extra inspection calls (the same rows are inspected; only the order of
the request list changes).
