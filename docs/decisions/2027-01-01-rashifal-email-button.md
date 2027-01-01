# The rashifal pages carry a button that opens the daily-email box with the reader's sign chosen

- **Date:** 2027-01-01
- **PR / issue:** #2429

## Decision

`rashifal_single.html` and `rashifal_grid.html` each carry one button (`data-subscribe-trigger`, string
`rashifal_email_cta`) after the reading and outside `.speakable-body`. On a sign's page it names the sign
(`data-subscribe-rashi`); the modal script selects it only while the selector still says "all" and the option exists.
The open is `trigger=button`, scored apart from the automatic (`auto`) and story (`story`) offers.

## Why, measured

Sign-ups were 1 in 28 days (`measurements/ga4-events.json`). The only offer on these pages was the automatic box on a
later visit. The button uses the existing trigger path and classes already in `app.css`, so no CSS rebuild and no new
tokens. Rejected: prefilling over a chosen sign or a looked-up preference (the reader's own choice wins).
