# Crawlers are pointed at the panchang days within a year of today; a person can open any day

- **Date:** 2026-12-30
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat (*"Yes, do both"*, 2026-12-30).

## Why, measured

Google Cloud request logs, about 30 days to 2026-12-30, the site's own checks left out:

- 82,149 outside page loads, 32,585 of them panchang dates outside 2026 and 2027.
- Those dates were 96% of what Claude's crawler read here and 75% of what Perplexity's read.
- Google showed none of them in search from 2026-11-30 to 2026-12-27. The near dates do show, so they stay open.

`/panchang/{date}` answers for 1900 to 2100 and every page linked to the day before, the day after and its month, so a crawler that
follows links never came to an end.

## What it does

- `src/astro_ai/panchang_window.py` holds the one window: 365 days either side of the city's today.
- **Links stop there.** Further out the same day controls are buttons of a small form. A person still steps day by day to any year and
  any date still opens by its address. A crawler finds no address to follow.
- **robots.txt** closes `/panchang/` and opens the months around today again, worked out from today's date on every request. `/panchang`
  itself has no trailing slash and is not touched. The months reach a week past the links, so a crawler's old copy of the file never
  refuses a page the site links to.

## What it does not do

Programs that call themselves a browser do not have to follow robots.txt (one of them made 19,360 of the page loads). They now find
no links to follow, but nothing refuses them.

That crawlers spend the saved visits on the rashifal, festival and Learn pages is a hope, not a finding. Count again from the same logs
about 30 days after this is live, before the logs of the first days are deleted.

## Rejected

- **A noindex tag on the far dates.** A crawler refused by robots.txt never reads the tag, and one that is let in to read it has already
  made the visit.
- **Refusing the far dates (404).** People look up a birth date.
- **`rel="nofollow"` on the links.** It is a hint, and the address is still there for a program to take.
- **Whole years in robots.txt.** Shorter, but the open span would jump from one to two years ahead each January.
