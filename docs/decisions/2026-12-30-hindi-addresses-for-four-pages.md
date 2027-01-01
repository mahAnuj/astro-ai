# Home, Kundli, Matching and today's Panchang get Hindi addresses of their own

- **Date:** 2026-12-30
- **PR / issue:** this PR

## Why, measured

The owner, 2026-12-30, to "Should I start its first two steps, Google addresses for the four Hindi pages and shared
links we can count?": *"Yes, start both steps"*.

The four pages were put into Hindi whole on 2026-12-26 and 27, but only for a reader who had chosen Hindi, at the
English address. A crawler keeps no choice, so Google never saw that Hindi. Hindi search is where the site is shown:
from 2026-11-30 to 12-27 (`measurements/`) `/hi/rashifal` had 12,772 showings and 160 clicks,
while the English addresses of these four had: `/` 340 showings and 17 clicks, `/kundli` 405 and 2,
`/matching` 89 and 2, `/panchang` none. The Hindi twins had none, because they had no address. Those are the figures
to compare with.

**The decision:** `/hi`, `/hi/kundli`, `/hi/matching` and `/hi/panchang` are published (`hindi_pages.py`). Each calls the
English page's own handler, so there is one page to maintain. They are in the sitemap, and both languages carry the
same three language tags.

- **The rule for a Hindi page was checked for each** (`hindi_pages.py`, rules 1 to 4). One gap was found and fixed: the
  home page's description for Google was in English. In the page itself no English word is left but names. **No native
  reader has checked the Hindi.** Articles linked from these pages are in English, and the pages say so.
- **Today's panchang only.** `/panchang/<date>` answers for about 73,000 days, and in the 30 days to 2026-12-30
  dated pages took 32,585 of the site's 82,149 outside page loads (PR #2394). A Hindi twin of every date would open that again. `/hi/panchang/<date>` still goes to the English address, and
  the day links on the Hindi page do too: a reader who has Hindi stored reads them in Hindi.
- **Links follow the reader, identity follows the address.** For a Hindi reader every link to these pages opens the
  Hindi address (`url_in`). What a page says it is (canonical, page data, where its own form posts) follows the address
  it was served at (`lang_prefix_for`), as QA required on #124.
- **The match form on the Hindi page posts to `/hi/matching`**, so a reader whose stored language is English still gets a
  Hindi result from a Hindi form.
- **`?lang=hi` on the four now redirects** to the Hindi address, as on the other published pages.

**For whoever reads the figures:** from the deploy, Hindi visits to these pages leave the English addresses' rows and
get their own. A fall on `/kundli` or `/matching` in GA4 or Search Console must be read together with its `/hi` row.

**What was rejected:** publishing Muhurat, Festivals, Numerology or the Learn articles, which are still mostly English.

## Tokens

0 for the pages. A Hindi match reading costs what it cost at the English address, and the two share one cache entry.
