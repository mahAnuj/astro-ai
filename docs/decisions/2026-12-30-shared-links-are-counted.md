# A link shared on WhatsApp carries three fixed words, so its visits can be counted

- **Date:** 2026-12-30
- **PR / issue:** this PR

## Why, measured

The owner, 2026-12-30, to "Should I start its first two steps, Google addresses for the four Hindi pages and
shared links we can count?": *"Yes, start both steps"*.

`measurements/ga4.json`, 2026-11-30 to 12-27: 34 `share` events (every share button together). How many visits
they brought is unknown. WhatsApp sends no referrer, so a visit from a shared link is "Direct" in GA4, mixed
with bots and typed addresses. "Organic Social" shows 4 sessions.

**The decision:** every link we put in a WhatsApp message ends in
`utm_source=whatsapp&utm_medium=social&utm_campaign=share` (`src/astro_ai/share_links.py`). GA4 files a visit
whose medium is exactly `social` under "Organic Social", which `scripts/fetch_ga4.py` already exports by day and
by landing page. So there is no new event, field or setting, and the landing page says what was shared.

- **Three fixed words, the same on every link.** The address is readable by everyone the link is passed on to.
  No name, id, sign, date or language goes in it. `static/analytics.js` keeps `utm_*` and still masks a shared
  kundli's id and removes `q`, `city`, `email` and `token`.
- **Only links that leave the site.** A marked link between our own pages would start a new visit in the middle
  of the reader's own. So "Share these dates" on the muhurat page stays unmarked: it is a link the reader opens
  here, and the address they copy from it cannot be told from any other.
- **Google sees one page.** The canonical tag is built from the path alone, so a marked address points at the
  plain one.

**What the count is not.** Links shared before this date carry no mark. A reader who copies the address bar is
not counted, and one who opens a marked link and passes it on is, which is still a share.

**What was rejected:** a short link of our own that redirects (a new route and a stored record per share, for the
same number), and a different campaign word per page (the landing page already says it).

## Tokens

0. No model call and no new request on the site.
