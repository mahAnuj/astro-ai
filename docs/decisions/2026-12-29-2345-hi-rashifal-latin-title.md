# The Hindi rashifal hub's title and description each carry one Latin form, "Aaj Ka Rashifal"

- **Date:** 2026-12-29
- **PR / issue:** #2345

## Why, measured

Of 7,537 query-visible impressions on `/hi/rashifal`, 6,827 are Latin-script queries
("aaj ka rashifal") sitting at position 18-28, and neither the `<title>` nor the meta
description contained a Latin form (production, 2026-12-29: the title is
`आज का राशिफल — 29 दिसंबर 2026 · अपनी राशि चुनें · Shubh Bhagya`). The page was
invisible to the audience that searches in Latin script.

**Decision.** On the Hindi branch only, the title becomes `आज का राशिफल (Aaj Ka Rashifal) — …`
and both description branches (readings present, none yet) open with the same
`आज का राशिफल (Aaj Ka Rashifal) — `. One Latin form per element, once. The H1
(`rashifal_title`, i18n) stays Devanagari and English output is byte-identical.

**Thesis and metric.** A Latin form in the title lifts the `aaj ka rashifal` row to
position <= 20 and clicks from 28.1 to >= 30 over the 17-day window the issue names
(guard: the Devanagari rows must not lose clicks).

**Rejected.** Keyword lists in the title or description; repeating the phrase;
hidden text; changing `rashifal_title` (it is the H1 and would put Latin in the page
heading); dropping the subtitle to make room; a new i18n key for a string that exists once.

**How this differs from the `lessons.md` MISSes.** Those were page-level CTR edits at
position 6-9, where the query already matched. This is a match edit at rank 22-28, where
the question is whether the page is eligible for the Latin query at all.

**Honest risk.** It may still miss: rank 22-28 can be a ranking-strength problem a
title cannot move. No astrological claim is made or changed.
