# The festival card links the article whose slug year matches the date it prints

- **Date:** 2026-12-24
- **PR / issue:** #2123

## Why, measured

`festival_registry.learn_article_for(fest)` returned the first article whose slug equals
the festival slug or starts with `<slug>-`, whatever year the card showed. Once a festival
had both a 2026 and a 2027 page, or a 2027 page and a card already showing the 2028 date,
the card linked the wrong year (QA of PR #2119: `/festivals` after 28 October 2027 printed
17 October 2028 and linked `narak-chaturdashi-2027`).

Cards whose linked article slug year differed from the printed date year, over
`upcoming()` at four horizons, measured before the fix: 0 at 2026-12-24, 2 at 2027-05-01,
13 at 2027-10-01, 25 at 2028-04-20 (all 25 linked cards at that horizon). After: 0, 0, 0, 0,
with 11, 25, 9 and 0 linked cards respectively.

`learn_article_for(fest, on=None)` now takes the date the caller prints. An article whose
slug carries a year (`-2027`, or both ends of `-2026-2027`) is eligible only when `on.year`
is one of them; a year-less slug is always eligible; an exact-year match beats a year-less
one. Nothing eligible returns None and the card shows no link. `on=None` keeps the old
first-match behaviour. `next_with_articles` and `routes/festivals.py` pass the date.

## What this lifts

The 2027 slice decisions (`docs/decisions/*-1749-*-2027.md`) listed a "year-aware helper"
as rejected, as out of scope for one slice of #2048. That rejection is lifted: the lookup
is shared by every slice, so the fix belongs in the helper, not in each slice.

## Consequence

The homepage "Coming up" strip and `/festivals` no longer link a 2027 page from a 2028
card. Karva Chauth and Diwali 2027 no longer sit behind their 2026 pages once the card
prints a 2027 date, so route-level pins that encoded the old shadowing were updated to the
measured behaviour. Before the 2028 pages exist a 2028 card is link-less rather than wrong.

Token cost: none, no LLM call.
