# A sudden drop in visits raises an alarm two days sooner, from a file nothing else reads

- **Date:** 2026-12-28
- **PR / issue:** this PR

## Why, measured

The owner, 2026-12-28: *"you also have to regularly check the analytics"*.

Every export stops three days ago (`_gapi.window`), because GA4 can take 24 to 48 hours to finish a day, and a
half-counted day reads as a decline. That rule is right for scoring and stays. But nothing at all looked for
visits stopping: `detect_ops_regressions.py` had no traffic check, and `verify-production` sees only the site
going down, not a lost analytics tag or search sending nobody.

**The decision:**
- `fetch_ga4.py --provisional` writes sessions a day up to today to `measurements/ga4-provisional.json`, marked
  provisional. It keeps each day's first reading, so how much a day still grows can be measured.
- `traffic-drop` (amber) fires when the day before yesterday had under half the sessions of the middle one of the
  14 days before it. Yesterday and today are saved and never judged.
- **Only the alarm reads the file.** Not the analyst, the growth split, a goal or `/admin/ops`; a test holds this.

Half, because normal days vary: 31 to 101 sessions over the 28 settled days to 12-25, and on the 14 of those with
a full base the lowest was 0.75 of its usual. Those were settled figures; the first readings kept from now on will
show whether an unfinished day before yesterday needs a lower line.

**What it cannot see:** a slow decline, or one page losing its readers. The weekly reports do that.

**Rejected:** *shortening the three-day wait everywhere* (it would score healthy changes as regressions); *judging
yesterday* (near zero is what an unfinished day looks like).

## Tokens

0. One GA4 request per measurement run.
