# Pongal and Makar Sankranti copy keeps only what Drik Panchang prints, and says so where the corpus is silent

- **Date:** 2026-12-18
- **PR / issue:** #1953

## Why, measured

At 9d184483 the issue's grep (`first day of Thai|Magh Bihu|Pongalo`) printed 8 lines across the registry
(3), the fixture `tests/festival_dates_expected.json` (2) and the Makar Sankranti host page (3). The
astro-auditor ruled these [UNSOURCED]: the "first day of Thai, the month that opens at Makar Sankranti" rule,
"kept under many names ... Pongal in the south, Uttarayan in Gujarat, Magh Bihu in Assam", "one event under two
names", the Pongal significance and observance lines (the Tamil saying, Pongalo Pongal, clay pot, banana leaf,
sugarcane and turmeric, kolam, Mattu Pongal cattle) and the fixture's "the same day, or the next when the
sankranti moment falls after sunset".

**Caveat on the evidence: this is a term check against `knowledge/*.md` only; `data/` was absent in the
sandbox.** A zero proves the term is absent from that corpus, not that no source book names it. A book found
later reopens the line, with the book and chapter cited in the row.

What Drik Panchang's year and monthly calendar pages do print (the row's own `# verified 2026-08-07` comment) is
Pongal "on Makara Sankranti day" for 2026, 2027 and 2028. That is all the rows now assert about the pairing.

corpus: n/a -- this change removes claims knowledge/*.md does not hold and adds none; the term check is against knowledge/*.md only (data/ absent)

## Decision

- `festival_registry.py`: Pongal `rule` is `solar — listed by Drik Panchang on Makara Sankranti day` (the
  `solar` prefix stays; `test_pongal_2027_claims.py` reads it). `note_en`/`note_hi`, `significance` and
  `observance` are rewritten to the Drik attribution plus one disclosure sentence ("This site's corpus has no
  statement of how Pongal is kept, so no custom is given here"). Makar Sankranti `significance` ends at
  "drift."; its til-gur, kite, bath and "Uttarayana begins" lines are untouched (out of scope).
- `tests/festival_dates_expected.json`: the Pongal `rule` and the shared-date `why` follow; dates and
  `min_days`/`max_days` are unchanged and `scripts/verify_festivals.py` stays green.
- `learn/makar-sankranti-2027.html`: the Pongal bullet and the Magh Bihu paragraph are deleted. Line 47, the
  in-short callout and the FAQ belong to open PR #1952 and are not touched here.
- Hindi: the new `note_hi` is a plain-language draft and still needs a native-reader pass; no gate checks
  Hindi grammar.

## Token cost

`llm.py` builds `Today is {name} — {note} Weave this in if it fits.` from `note_{lang}`; the Pongal note is
the only registry field changed that the prompt reads. Measured on the whole line with tiktoken `o200k_base`
(a proxy; Groq's tokenizers differ): English 40 -> 32 tokens (note 109 -> 48 characters), Hindi 44 -> 32
tokens (note 92 -> 48 characters; UTF-8 240 -> 130 bytes). A reduction on both; no call is added.

## Tests and mutation rows

- New `tests/test_festival_copy_1953.py`. Re-pinned: `test_festival_copy_1764.py` (the `pongal` entry of
  `_KEPT` is gone: it required "pongalo pongal" and "surya"), `test_festival_copy_1783.py` (the household-custom
  test keeps its name and now guards the label plus the disclosure sentence, because a deleted test needs a
  `Test-Count-Drop` ruling; the page test asserts the bullet and paragraph are absent), and
  `test_pongal_2027_claims.py` (`n_sentences >= 8` became `== 5`: the row was 13 sentences before this change and
  the per-sentence absence check, not the count, is the protection; the pinned `lastmod: 2026-12-16` header is
  now a shape check because `sync_learn_lastmod.py` owns the date).
- Mutation rows: `2026_12_09_1764_festival_copy_slice1.py` (2 rows) and `2026_12_16_1749_pongal_2027.py` (4
  rows) re-anchored on the new strings. In `2026_12_11_1783_festival_copy_slice5.py` the four Pongal rows whose
  target text no longer exists were re-anchored on the disclosure sentence rather than retired, so the banned
  needles they guard (`set outdoors at sunrise`, `thanksgiving to surya, to the rain`, `boiling over is the
  point`) stay covered. `2026_12_18_1953_festival_copy.py` adds 13 rows for the deleted claims and the Drik
  attribution. `2026_12_01_1639` was left alone.

## Rejected

- Keeping the custom lines under a "by household custom ... practice varies" label (the #1783 ruling): a label
  does not give a claim a source, and the auditor's finding is that none exists in the corpus.
- Lowering `n_sentences >= 8` to a smaller floor: a floor only guards a vacuous loop, so an exact count with its
  history in a comment says more.
- Replacing the Pongal paragraph on the host page with a disclosure: the host page already says it gives no
  sourced statement of custom, and `/learn/pongal-2027/` carries the Pongal disclosure.
