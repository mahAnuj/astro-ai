# 2027-01-01 — The rashifal hub remembers the sign a browser last read (#2430)

**Date:** 2027-01-01

**Status:** accepted.

## Decision
A sign's page writes its slug to `localStorage` key `bhagya_rashifal_sign`. The hub (`/rashifal`, `/hi/rashifal`)
carries a server-rendered, `hidden` line, identical for every visitor and so cacheable; a script right after it shows it
when the stored value matches one of the twelve cards (`[data-rashi="<v>"] a`). The link comes from that card's own
`href` (so `/hi/` is free) and the name from its title span; stored text is never put into HTML or a URL. "Change"
removes the key and hides the line. `data-cta="rashifal-mine"` and `rashifal-mine-change` feed `analytics.js`.

## Why
A returning reader should reach their sign in one tap, with no sign-up.

## No server trace
Nothing is sent: no cookie, no request parameter, no event carries the sign.

## Rejected
- A cookie or server-side preference: the page would vary per visitor and could not be cached, and it is a privacy commitment.
- Redirecting the hub to the sign's page: the hub is the page search engines and assistants read.
- Building the URL from the stored value: a tampered value could point anywhere; matching a card cannot.
