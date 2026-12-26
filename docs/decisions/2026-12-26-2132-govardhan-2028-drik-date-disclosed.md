# Govardhan Puja keeps Drik Panchang's 2028 date (18 October) and the card says, as computed facts only, that this site's sunrise count finds no sunrise inside that Pratipada

- **Date:** 2026-12-26
- **PR / issue:** #2132 (supersedes follow-up 4 of `2026-12-23-2048-govardhan-puja-2027.md`)
- **corpus:** `knowledge/vedic_reference.md` L2379-2384 (the sunrise rule: the civil day on which the tithi is running at sunrise), read by `chief` 2026-12-26 and cited in the 2026-12-23 decision. Drik's own rule for placing a kshaya Pratipada, kshaya itself and pradosh: 0 hits in `knowledge/*.md`, so the row says nothing about them. `data/` absent on this runner (no source books present), so every absence is against the 11 `knowledge/*.md` files only.

## The ruling

`chief` ruled on #2132 (2026-12-26, Shape B, "Option A, narrowed"): keep `dates[2028] = "2028-10-18"` and disclose it on the row. This is not owner act #4: #1332, #2087 and #2106/#2122 had already taken the call (keep Drik's dates, declare the convention, drop every claim no held source carries), and dhanteras 2026 and 2028 already ship a Drik date that differs from the sunrise-Trayodashi day. The hedge says only what is measured, never why Drik chose the day.

## What the card now says

The govardhan-puja row's existing sentence "the day listed here and the day on which the tithi is running at sunrise need not be the same" is extended, in the same sentence (one place for the fact, not two):

> ...need not be the same: Drik Panchang (New Delhi) lists this day on 18 October 2028, while this site's New Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 and Dwitiya on 19 October, with no sunrise inside the Pratipada between them. We cite no source for the customs of this day, so this card gives none.

The closing sentence is the row's existing tail, not a second copy. `rule` is unchanged and carries neither "Purnima" nor "Amavasya", so `verify_lunar_observances` Gate B still does not read the row. No new field or mechanism: the registry has no per-year note and the card is year-blind (#2123), so the clause also shows on the 2026 and 2027 cards, which `chief` accepted.

## What was cut, and why

"Midday", "pradosh", "Drik uses/follows ..." and any account of Drik's rule. The 2026-12-23 decision records Drik's own rule as "could not verify", and `knowledge/*.md` has 0 hits for kshaya and pradosh. Such a clause would be a new unsourced astrological claim. Also not written: a verdict on which day is right, "skipped", "every year", Diwali. Hindi: nothing added (Festival has no `significance_hi`).

## Measured, not asserted

New Delhi (28.6139, 77.2090), IST, `chart._tithi_at` and `chart._sunrise_sunset`, Pratipada runs 2028-10-18 08:26:52 to 2028-10-19 05:01:07 (the instants recorded on #2132 and in the 2026-12-23 decision; not re-bisected for this change). Sunrise (re-measured 2026-12-26) 2028-10-18 06:23:44, tithi index 29 (Amavasya); sunrise 2028-10-19 06:24:21, index 1 (Dwitiya); sunrise 2028-10-17 06:23:07, index 28. Pratipada (index 0) is running at noon IST on the 18th, so it lies wholly between the two sunrises and holds none. `test_the_2028_clause_matches_the_sites_own_sunrise_count` pins the clause against those calls, builds the date text from `dates[2028]` so it goes red if the date moves, and has controls that the "Amavasya at sunrise" predicate is false for the 17th and the 19th.

Drik check: the Drik Panchang New Delhi (geoname-id 1261481) monthly calendar for October 2028, fetched 2026-12-26 into an empty temp directory and parsed with `python3 -I` as untrusted data, prints "Govardhan Puja October 18, 2028, Wednesday Kartika, Shukla Pratipada", with "Diwali October 17, 2028, Tuesday Kartika, Krishna Amavasya" and "Bhaiya Dooj October 19, 2028, Thursday Kartika, Shukla Dwitiya". The date is confirmed.

## Closed disagreement

The expected table's `note` (`tests/festival_dates_expected.json`) records that the disagreement is closed by this ruling, no longer "a product call". The follow-up 4 and the "Rejected: moving the 2028 date (a product call)" line of `2026-12-23-2048-govardhan-puja-2027.md` each carry a pointer here; its measurements are untouched.

## Overturned by

A `knowledge/*.md` or source-book passage stating the kshaya Pratipada rule (then the date follows it, via `astro-auditor`), or an owner decision that the site follows its own sunrise rule over Drik everywhere (act #4).

## Cost

No prompt, LLM call or token change. `note_en` (the only row text the rashifal prompt and daily email read) is unchanged; the clause is in `significance`, which only `/festivals` renders.
