# The `kundli_generated` owner alert carries one QUALITY line of counts and kind names

- **Date:** 2026-12-05
- **PR / issue:** #967 (item 1; `Refs`, never `closes` -- item 2 was split to #1723)

## Why, measured

The #327 verdict on a fresh natal reading reached the events log and the weekly rate, but not the
alert the owner reads the moment the Kundli is generated. A reading that broke natal.txt's own bans
was visible only in a weekly aggregate. The alert now prints one line, composed after the cost line
and before the key:

    🧪 QUALITY pass · 7 sections · 1,012 words
    🧪 QUALITY fail · 7 sections · 1,184 words · planet=3 · house number=1
    🧪 QUALITY not rated · 7 sections
    🧪 QUALITY unchecked

**Decided**

- **Hindi prints `not rated`**, with the section count, mirroring `profiling.natal_quality`'s
  `hindi_excluded` (`lang != "en"`): the banned terms are Latin words, so a Hindi pass is a
  measurement of nothing, and `words` is None there. `tests/test_kundli_alert_quality.py` pins the
  alert's rule to profiling's. Rejected: pass/fail for Hindi (publishes the undercount the rate
  refuses to); omitting the line (the owner could not tell "Hindi" from "line missing").
- **A checker that raised, or a malformed verdict, prints `unchecked`**, never nothing, for the same
  reason. `_quality_line` never raises: it runs inside the request that renders the page.
- **`q_manglik` is not carried.** It is a chart fact, not a quality fact, and the alert is a
  documented PII-free diagnostic (#255); the rashi triple is already as much chart as it prints.
- **Order in `_render_natal_for`:** the verdict is computed first, then the alert, then the
  `form_kundli` event. The verdict is computed whether or not the probe suppresses the alert (the
  event needs it either way); the `not was_cached` guard is unchanged, so a cached re-view runs
  no check and sends no alert.
- **Closed vocabulary:** a kind appears only for a positive int count (never a bool), named with
  `_` as a space (plain-text alerts carry no `_`, #387), sorted by (-count, name); words use `{:,}`
  so no bare four-digit run reaches a year-like PII scan. Matched terms, the name and any prose
  never reach the alert.

Cost: 0 runtime tokens (no LLM call; the verdict is the one already computed). The alert grows by
one line of about 40-80 characters.
