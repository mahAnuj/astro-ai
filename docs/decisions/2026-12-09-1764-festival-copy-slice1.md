# Four /festivals rows state customs as customs, and the card calls the window "almanac reckoning"

- **Date:** 2026-12-09
- **PR / issue:** #1764 (slice 1 of 4; refs, does not close)
- **corpus:** n/a -- removal and relabel only. The kept sentences are tithi arithmetic (`knowledge/vedic_reference.md` L2132 and L2374-2395, Rao, *Lessons* Lesson 5) and Uttarayana (L2955, Raman, *Upanayana*). No festival-ritual material is in `knowledge/*.md` (astro-auditor, 2026-12-09: shivratri, nirjala, phalahar, prahar, nishita, jyotirlinga, mustard, saffron, kesari all 0 hits). `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books.

## Why, measured

#1749 and #1758 ruled that a festival sentence stays only as tithi arithmetic, a sourced line, or a
labelled custom that the /learn page also carries. The `/festivals` cards still held the opposite for
four rows: "Auspicious for new starts", "No fast is prescribed; this is a feast day", "Classically the
day is read as a turning of the light" (Makar Sankranti); "It is a feast; no fast is kept." (Pongal);
"Wear yellow and offer ... saffron rice or kesari sweets", "the mustard fields in bloom" (Vasant
Panchami); "the greatest of the twelve monthly Shivratris", "the Puranas", "nirjala to a phalahar diet",
"the four prahars", "Mahamrityunjaya" (Maha Shivratri). Wording is the astro-auditor's, applied
verbatim (`/tmp/auditor-1764.md`); the Hindi notes are plain-language drafts that want a Hindi reader.

The `observance_window` values (madhyahna, nishita, sunrise ...) are Drik Panchang's rules for choosing
the civil day, not puja times. The card said "observance window:", which reads as a time of worship.
It now says "almanac reckoning:" with a `title` ("How the almanac picks this civil day. Not a puja
time."). The row stays: it is the audit trail for why a date differs from the Purnima or Ekadashi on
the calendar. No `observance_window` value, `rule=`, date or abujha sentence changed (all pinned by
`tests/test_festival_kalabhairav_copy.py`, `festival_dates_expected.json`, `verify_lunar_observances.py`
and the abujha tests). The label has no i18n key: like `rule`, `significance` and `observance` it is
English on purpose (`routes/festivals.py`).

**Tokens.** Only `note_en` / `note_hi` reach a prompt (`llm.py`: `Today is {name} -- {note}`).
tiktoken `o200k_base` (a proxy for Groq's tokenizer, not the real count): vasant-panchami EN 20 -> 30,
HI 23 -> 42; maha-shivratri EN 26 -> 34, HI 30 -> 49; makar-sankranti EN 23 -> 26, HI 34 -> 37; pongal
unchanged. The auditor's replacements are longer than the imperatives they replace, so this is growth:
at most +19 tokens on a call made on that festival's day, against about 3,330 input tokens a call, a
few days a year. Against the 200,000 TPD limit it is well under 0.25% on those days; no model or chain
change. The `significance` / `observance` bodies shrank a lot but are not read by `llm.py` or
`festivals.py`, so there is no saving to claim. Not trimmed back: wording is the auditor's.

## Rejected

- **Hide the window row for unsourced rows.** Loses the date's audit trail; only the label over-claimed.
- **Change the `observance_window` values to pure date selectors.** Pinned by four gates; four values
  that read as a time of worship ("aparahna, after bhadra ends", "pradosh (dusk), Lakshmi Puja" ...) are a
  later slice, re-spelled in the registry, the verifier and the JSON table together.
- **An i18n key for the label.** One caller, and every other card field is English on purpose.
- **A shared banned-phrase table for all 40 rows.** Slices 2-4 would edit one file concurrently; each
  slice owns its own test file.
- **Bare `"observance window" not in page`.** Red on the dussehra body copy ("The observance window is
  aparahna"), which is #1778 (slice 3). The test asserts the label shape with its colon; slice 3 can
  tighten it.

## Follow-ups, not part of this change

- `learn/maha-shivratri-2027.html` says the festival table "names the observance window nishita"; the
  card now reads "almanac reckoning: nishita (midnight)". That sentence is pinned by #1749's tests.
- The corpus row for `vedic_reference.md` (madhyahna/aparahna/pradosh/nishita as tithi-selection
  windows: UNSOURCED in the held books) is a `knowledge/` edit, a trust-boundary path, so its own PR.
- Slices 2-4: notes of the other rows (the LLM path), "classically" and "No fast is" body copy, and the
  rows with sensitive claims (Nag Panchami, Rishi Panchami, Pitru Paksha).
