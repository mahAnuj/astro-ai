# Code, not the prompt, decides what a written reading may say about Sade Sati, remedies and links

- **Date:** 2026-12-30
- **PR / issue:** the PR that adds this file. No issue: the owner said yes in chat, after live test readings were read against their charts.

## Why, measured

Read live on 2026-12-27 and 2026-12-30, with made-up births:

| Reading | What it said | Cause |
| --- | --- | --- |
| daily, monthly | sent a chart that is not in Sade Sati to the Sade Sati article | The flags block said Sade Sati NO and Kantaka Shani YES, another Saturn period. The prompt asked the model to choose the link. |
| match | named Sade Sati | `matching.txt` allowed it, and nothing computes it for a match |
| match | called the site's own 5/9 Bhakoot rule classical | the note says both "Bhagya's own" and "the classical text" in one sentence |
| match | called one person by a name nobody typed | the prompt's example used two personal names |
| match | linked a 404 | the prompt gives a short address that never existed, and the page linked any address |
| dasha | gave a "Shani Gayatri Mantra" found nowhere in `knowledge/` | the prompt asked for a mantra and a Sanskrit line and supplied no source |

The prompts of the daily and monthly reading already said "if flagged YES". So wording alone does not hold.

## What decides now

- **`reading_guard.py`** takes a sentence out of the finished text when the computed facts rule it out. It never rewrites one. It runs
  when a reading is shown, so readings already saved are corrected with no new call. Each removal is logged as a count, never the words.
- **The closing link** of the daily, monthly and yearly reading is chosen by code from the flag. A link to an article that does not exist is
  not shown in any reading. The short matching address now opens its article: older saved, shared and e-mailed readings carry it.
- **`dasha_remedies.py`** writes the dasha reading's remedies: one row for each planet from `knowledge/remedies.md` (§5, §5.1, §6.3, §7.1),
  without the four additions that §11.2 records as ours. Tests hold each row to those tables, and each Devanagari mantra to the source's.
- **`/ask`** gets the same rows for the two running periods when the question is about remedies, and names no remedy without them.
- The match prompt lost its example names and its Sade Sati line.
- The daily, monthly and yearly prompts gain one clause ("If flagged NO, never mention it") and keep their closing-link rule, although
  code replaces the link. A first version told the model to write no link. The prompt evaluation judges a new prompt by the old one's
  rules, so a reading without the link lost to one with it (yearly 0.19 against 0.50, p = 0.04), and the page is the same either way.

## Saved readings

- Match, daily, monthly, yearly, dasha and Ask readings are saved under the prompt's fingerprint, so each is written again the next time
  its owner opens it: one call each, on the free tier, and none in bulk.
- Kundli readings are saved for good. `natal.txt` and `PROMPT_LOGIC_VERSION` are unchanged on purpose, so none is written again (about
  7,800 tokens each). They are corrected as they are shown.

## Rejected

- Asking the model again when a sentence breaks a rule: a second call for each miss, and it can miss again.
- More prompt wording alone: it was already there.
- Removing remedies from the dasha reading: the source has a row for every planet, so there was no need to lose them.
