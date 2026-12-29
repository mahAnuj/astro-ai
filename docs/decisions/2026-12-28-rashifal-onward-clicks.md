# On the rashifal pages, `cta_click` counts a link to any other page of ours

- **Date:** 2026-12-28
- **PR / issue:** this PR; the weekly check that reads it follows in its own PR

## Why, measured

The owner, 2026-12-28, asked whether the loop finds *"where the user are dropping from funnel and how to
recover it"*, and said yes to counting which links rashifal readers follow and to a weekly check on top.

`measurements/ga4.json`, 2026-11-28 to 12-25, without Direct: `/hi/rashifal` is the second busiest landing on
the site (79 sessions, 47 engaged, 24 seconds on average). `cta_click` recorded 28 clicks in that window and
**none** from it, because the event counted only on `/learn/` and the year page, and there only a link to a tool.
So the loop could see that these readers leave and not where the others go.

**The decision:** on `/rashifal` and `/hi/rashifal`, a sign's page and the year page, a click on a link to any
other page of ours sends `cta_click` with `from_path` and `to_path`.
- **The same event, not a new one.** Both parameters are already registered in GA4 and
  `measurements/ga4-events.json` already carries the split, so nothing has to be set up.
- **The two kinds stay apart by `from_path`.** Clicks to tools from `/learn/` are counted as before. The event's
  total now also holds rashifal moves, so a rise in the total from 2026-12-28 is not a rise in tool use.
- **The site's menu, tab bar and footer still never count.** The page's own title block does: it sits in a
  `<header>` inside `<main>` and holds "Don't know your sign?".
- **Paths only.** No query string, no hash (the hash is the reader's sign), no link text. A saved chart's
  address (`/r/<id>`) is never sent, because the id opens the chart.

**Not counted:** opening a sign's reading on the hub. It opens in place, so it is not a second page.

## Tokens

0. No model call and no new request on the site.

## Correction (#2320, 2026-12-29)

The line "Not counted: opening a sign's reading on the hub. It opens in place" was true on 2026-12-28 when it was
written. Later that day `2026-12-28-today-to-2027-step.md` made a tap on a sign open its own page:
`src/astro_ai/templates/rashifal_grid.html` links each sign to `/rashifal/<slug>` (`/hi/rashifal/<slug>` in Hindi).
That tap is now a link to another page of ours, and the rule above counts it as `cta_click`
(`static/analytics.js` is unchanged). So a rise in rashifal `cta_click` from `/rashifal` after 2026-12-28 is largely
readers opening their sign, not readers going somewhere new.
