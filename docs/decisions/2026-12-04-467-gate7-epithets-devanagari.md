# Gate 7 families B, C, E, F and G are widened in place for epithets, the comma and Devanagari

- **Date:** 2026-12-04
- **PR / issue:** #467

## Why, measured

At d72ace9, nine rewrites of claims #398 retired all escaped `READER_FORBIDDEN` in
`scripts/verify_natal_prompt.py`: `Mahadev` and `Shankar` for the Moon (B), `Pavanputra` and
`Sankat Mochan` for Saturn (C), `Charity to lepers` with no donor verb (E), `according to BPHS
remedial tradition` and `per the BPHS remedy tradition` (G), `Vishnu Chalisa ... universal Saturn
practice` (F), and the Hindi `चंद्र के लिए शिव को दूध चढ़ाएं` (B). The issue's four-sentence repro
one-liner printed 4 (all escape); it prints 0 after this change. The architect also found that the
comma, not only the epithet, was the leak in B: the Moon window stopped at a comma, so `For the
Moon, worship Shiva on Mondays.` and `Worship Shiva for the Moon.` were green with the plain name.

The fix widens rows B, C, E, F and G in place, so `READER_FORBIDDEN` is still 25 rows and
`len(READER_FORBIDDEN) == len(GATE7_SAMPLES)` holds. Zero new hits on the live tree (5,837 units,
25 families, as before). Zero tokens: a CI gate, no LLM call.

Every ban restates `src/astro_ai/knowledge/remedies.md` §7.1 (planet-to-deity table, l.303-316):
Moon is Gauri, Lalita, Saraswati, Krishna; Saturn is Vishnu, Brahma; Hanuman and Rudra are Mars's;
Shiva is the Sun's. Mars to Hanuman, Sun to Shiva and Saturn to Vishnu stay legal and are pinned in
`GATE7_LEGAL`. `data/` was absent on the runner, so nothing was checked against the PDFs.

Left out on purpose, each measured or sourced: `Rudra` (Mars, §7.1) and `Parameswara` (Jupiter) are
Shiva names given to other planets; `Kesari` is Gajakesari yoga (34 hits); a bare `Mahavir` is the
Tirthankara and Mahavir Jayanti, so it is a Hanuman name only behind a lookahead; `Shankaracharya`
must not match. Python's `\b` and `\w` stop at a Devanagari vowel sign (`बजरंगबली` becomes `बजर`) and
`[ऀ-ॿ]` swallows the danda, so the Hindi patterns use neither, and their windows stop at `।`.

Tests: `tests/test_gate7_reader_forbidden_widening.py`, one function per claim; mutation rows in
`scripts/mutations/2026_12_04_467_gate7_reader_forbidden.py`; samples in `mutate_natal_prompt_gate.py`.

## Rejected

- **A bare hymn-type ban beside Saturn** (`Chalisa|Kavach|Stotram|Ashtakam`): `GATE7_LEGAL` pins
  `For Saturn delays: Shani chalisa, ...` and `Hanuman Chalisa daily...` as correct. F takes a
  Vishnu-qualified hymn only, which is the escape measured.
- **Widening `_HYMN`, `MILK_TO_SHIVA` or `HYMN_CERTIFIED`**: Gate 6 shares them, and the summaries
  carry legal text (a Nag Panchami serpent milk offering) that the wider reading would condemn.
- **A generic epithet table or a deity database**: it lags the next spelling by construction. #464
  (a structural check) is the real answer to that, and is not part of this change.
- **Banning bare `Mahavir` / `महावीर`**: Jain pages and the festival registry use it.
- **Hindi `कोढ़`, `अछूत`, `बाहरी`, `सोम`**: nukta letters have two spellings (U+095D versus
  U+0922 U+093C), and `सोम` is Monday as much as the Moon.
- **NFC-normalising every unit**: a gate-wide change to fix one letter.
- **A new `READER_FORBIDDEN` row per family**: it breaks the one-sample-set-per-row invariant
  `mutate_natal_prompt_gate.py` checks, and the claim is the same claim.
