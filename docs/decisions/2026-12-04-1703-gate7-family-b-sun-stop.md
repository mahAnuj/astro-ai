# Gate 7 family B stops at the Sun, reads Shankar as a name, and gains a Hindi Shiva-before-Moon shape

- **Date:** 2026-12-04
- **PR / issue:** #1703 (QA follow-up to #467 / PR #1702)

## Why, measured

PR #1702 widened family B (`Moon -> Shiva`) in `scripts/verify_natal_prompt.py` and, at head
`e8f05fc0`, made four sentences red that state the sourced pairing in
`src/astro_ai/knowledge/remedies.md` §7.1 (Sun is Shiva; Moon is Gauri, Lalita, Saraswati,
Krishna): `Shiva for the Sun and Gauri for the Moon.`, `Worship Shiva for the Sun and Lalita
for the Moon.`, `For the Moon, worship Gauri and for the Sun worship Shiva.`, and the Hindi
`चंद्र के लिए ललिता की पूजा करें, सूर्य के लिए शिव की पूजा करें।`. All were green on `main`
before it. The issue's repro one-liner printed 1; it prints 0 now. Live tree: 0 hits before
and after (5,837 units, 25 families). A future page stating the correct deities in one
sentence would have failed Gate 7. Zero tokens: a CI gate, no LLM call. This change asserts no
astrological claim; it narrows a ban to the sourced table. `data/` was absent on the runner.

What changed, all inside the existing family-B row (`len(READER_FORBIDDEN)` stays 25):

- **Sun stop.** The English windows from Moon to Shiva (plain and comma) and from Shiva to
  `for the Moon` refuse to run across `Sun` or `Surya` as a word (`\b` after it, so `Sunday`
  does not stop: `Worship Shiva on Sunday for the Moon.` stays red). The Hindi windows stop at
  `सूर्य`, never at `रवि`, which would match `रविवार`.
- **Shankar.** Bare `Shankar` is not Shiva after `Ravi ` or before a capitalised word, except
  `Ji` and a weekday (`Shankar Ji`, `Shankar Monday` stay Shiva). `(?-i:)` because the scan is
  case-insensitive; `[ \t]`, never `\s`, so the check stays on its line.
- **Hindi twin.** `शिव की पूजा चंद्र के लिए` (and `चंद्रमा`) was green; it is the Devanagari
  counterpart of `Worship Shiva for the Moon.`.
- **Colloquial चाँद / चांद** joins `_MOON_HI`, with a letter lookahead so `चाँदी` (silver) and
  `चाँदनी` stay out.

Tests: one function per claim in `tests/test_gate7_reader_forbidden_widening.py`; mutation rows
in `scripts/mutations/2026_12_04_1703_gate7_family_b.py` (and the five re-anchored rows in the
#467 file); hand-run samples in `scripts/mutate_natal_prompt_gate.py`.

## Stated fail-opens

- **Text naming both Sun and Moon before Shiva** now stops at the Sun, so `Moon and Sun, worship
  Shiva` is not caught. The gate cannot tell that from the sourced pairing without parsing the
  sentence, and a false red on the sourced table was the measured defect. The first-segment
  `सूर्य` stop in the Hindi comma window has no mutation row for the same reason: the only text
  that needs it names both planets.
- **Other first names before Shankar** (`Uday Shankar`, `Shiv Shankar`-style surnames) still read
  as Shiva: only `Ravi` is excluded. A name list lags the next name; the capitalised-word rule
  covers the surname-after shape instead. A title-cased heading (`Shankar For Peace`) is read as a name
  and slips through.

## Rejected

- **A negative lookahead for `for the Sun` only**, as the issue suggested: it misses
  `Moon ... Surya ... Shiva` and the Hindi shapes. A `Sun|Surya` word stop covers both.
- **Stopping at `रवि` in Hindi**: it matches `रविवार` (Sunday) and would hide
  `चंद्र के लिए रविवार को शिव की पूजा`.
- **A bare `Sun` stop with no `\b`**: `Sunday` would stop the window.
- **Banning `Shankar` outright or adding a surname table**: Shiva is called Shankar in prose
  (`Moon → Shankar` is pinned red).
- **A new `READER_FORBIDDEN` row for the Hindi twin**: it breaks the one-sample-set-per-row
  invariant `mutate_natal_prompt_gate.py` checks, and the claim is the same claim.
