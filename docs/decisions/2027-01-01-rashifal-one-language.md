# A daily rashifal reading in two languages is asked for again, then refused

- **Date:** 2027-01-01
- **PR / issue:** branch `claude/english-rashifal-language-yaqw0p`; no issue

## Why, measured

The English readings of 2027-01-01 had Hindi in Aries (all eight lines) and Scorpio (the opening).
Of the 14 published days 2026-12-17 to 12-30, one more had it: 2026-12-18, in 10 of 12 signs. No Hindi
reading in those 14 days (168) held an English word.

Both days came from the backup writer. `rashifal_single.txt` tells every call, English ones included,
"In Hindi use these labels: काम, पैसा, ...", and the writer used them. Nothing could notice:
`missing_reader_lines` accepts either language's labels, and every other check looks for a broken rule.

## What changed

1. `llm._system_prompt` leaves the Hindi-only sentences out of an English call. The prompt FILE is
   untouched, so the stored day keeps its name and the repeat work (#2399) keeps its own.
2. `rashifal_quality.wrong_language` is the check. It is used where a reading is written, where the
   nightly job publishes, and where a stored one is read.
3. The writer is asked once more with a one-line reminder, then the sign is refused. The other eleven keep
   their day, and the refused sign's own page writes it afresh when opened.

**This one blocks on the serving path, where the style rules only count.** `rashifal_quality` argues that
a flawed reading beats none. That holds for a named planet. It does not hold for a reading the reader
cannot read, and the cost is one more call on a day that needs it: about the size of a normal one, inside
the same pacing deadline. Every English call gets smaller, by the sentence it no longer carries.

## Rejected

- **Editing the prompt file.** Its fingerprint names the stored day, so the edit alone would orphan
  today's readings and the ones #2399 has already written.
- **Asking until it is right.** Twelve signs in two languages on a 200,000-token day leaves no room for it.
- **Swapping Hindi labels for English ones in code.** It hides the lines' Hindi text, and does nothing for
  an opening paragraph in Hindi.
