# Four festival rows stop asserting Kaal Sarp, menstruation and pitru claims, and six windows become plain date selectors

- **Date:** 2026-12-11
- **PR / issue:** #1779 (slice 4 of #1764; closes #1779, #1764 stays open for slice 3, #1778)
- **corpus:** n/a -- removal and relabel only. `knowledge/vedic_reference.md` L651-659 and L1299 hold no source for Kaal Sarp's status as a Nag Panchami remedy and say "We cite no source for the removal pujas"; L1298 says Pitru Dosh is to be cited cautiously; section 29.6 (L2374-2395) sources tithi-to-civil-day by sunrise, which is all the `observance_window` values now state. `knowledge/*.md` holds no festival-ritual material (astro-auditor, 2026-12-11: shraddha, tarpan, kutup, prayaschitta, menstru, nag/rishi panchami, pitru paksha, mahalaya, aparahna, pradosh -> 0 hits). `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books.

## Why, measured

On main the issue's repro `grep -n -i -E 'Kaal Sarp|prayaschitta|pitrs are near|kutup' src/astro_ai/festival_registry.py`
printed 7 lines (nag-panchami "prescribed for Kaal Sarp yoga and for Rahu-Ketu remedies"; rishi-panchami
"prayaschitta vrat ... menstruation ... older codes"; pitru-paksha "the pitrs are near", the "kutup muhurat"
window and body; mahalaya-amavasya the same two). After: 0 lines. `grep -rn -i kutup src tests scripts | grep -v
scripts/mutations` prints 5 lines, all in `tests/test_festival_copy_1779.py` (the banned-word list and its
docstring, L7, L10, L42, L45, L127 on main at `b5fe2bf1`); `src/`, the registry and
`tests/festival_dates_expected.json` print 0. The 0 in the JSON needed it to move in the same commit (its two
`aparahna (kutup muhurat)` values, pinned equal to the registry by
`test_each_observance_window_matches_the_expected_table`). (Corrected from "also prints 0", #1807 item 1.)

Wording is the astro-auditor's (ruling on #1779, section 1), applied as written, with these engineer-chosen
edges the auditor left open:

- **Pitru Paksha count.** "sixteen days" is gone from `significance`, both notes and the registry comment
  ("runs a fortnight"): the registry's dates are 14, 14 and 15 civil days and the JSON pins 14 tithis.
- **Mahalaya Amavasya significance:** "and, by custom, it is also the day kept for anyone whose date was
  never written down ..." (one sentence, labelled).
- **Labelled, not dropped:** the pitru restraints ("Many also keep restraints ..."), the plough rule on
  Rishi Panchami ("Many keep the day on food grown without the plough"), the Rishi worship line ("By custom
  ... at midday ... with flowers and arghya", the Arundhati mantra name dropped), the Mahalaya restraint
  sentence ("Many who keep the fortnight's restraints ... end them with this day"; "auspicious" removed),
  and Nag Panchami "the Nagas of tradition" for "named in the Puranas".

**The six `observance_window` values** now state only which civil day is picked, matching the card's
"almanac reckoning" label (#1764): narak-chaturdashi `pre-dawn, Chaturdashi prevailing`, diwali `pradosh
(dusk), Amavasya prevailing`, chhath-puja `sunset, Shashthi prevailing`, pitru-paksha `aparahna, Pratipada
prevailing`, mahalaya-amavasya `aparahna, Amavasya prevailing`, raksha-bandhan `aparahna`. The auditor
checked each tithi claim against her own pyswisseph run on the registry's three dates per row (3 of 3);
that is not a Drik check.

**Raksha Bandhan is plain `aparahna`, deliberately not "aparahna, Purnima prevailing".** By the auditor's
ephemeris Purnima has already ended before aparahna opens on 2026-08-28, 2027-08-17 and 2028-08-05, so that
spelling would be false 3 of 3. `sunrise, Purnima prevailing` was also rejected for now: it states a
reckoning the row has not shown Drik uses and would tighten Gate B to offset 0. How Drik picks the day
(aparahna, sunrise Purnima, or a Bhadra fallback) is unverified; see follow-ups.

**Verifier untouched.** `scripts/verify_lunar_observances.py` `_allowed_offsets` tests only
`startswith("sunrise")`; no new value starts with it and none of the six slugs is in `INDEPENDENT_ROWS`
(Gate E), so Gates B and E behave as before. The issue's wording "the registry, verify_lunar_observances.py
and the JSON together" is superseded by that finding; `test_gate_b_window_prefix_unchanged` pins it.

**The Hindi is a plain-language draft composed by the astro-auditor. It has not been read by a Hindi
speaker.** Only the pitru-paksha `note_hi` is new Hindi; the nag and rishi notes were done in slice 2. No gate
checks Hindi grammar; the test asserts Devanagari, no doubled space, and the absence of the old phrases.

**Tokens.** Only the pitru-paksha NOTES reach the rashifal prompt (`llm.py` reads `note_{lang}` only);
`significance`, `observance` and `observance_window` are read by `routes/festivals.py` and
`festivals_index.html` alone, so every other change here is 0 tokens per call. Measured on the pitru-paksha
note, before -> after: characters EN 133 -> 126, HI 99 -> 103 (the Hindi note is 4 characters longer, not
shorter), both 232 -> 229; tiktoken `o200k_base` (a proxy for Groq's tokenizer, not the real count) EN 31 ->
28, HI 34 -> 34, both 65 -> 62. That is -3 tokens a call, on the three dates the row holds (one a year),
against about 3,330 input tokens a call and a 200,000 TPD limit. No model or chain change.

## Rejected

- **Edit only the issue's four rows and leave the extras.** The pitru NOTE is the LLM-path leak ("No new
  beginnings" reached the prompt), and the plough rule left as THE rule in the Rishi Panchami body would
  contradict the slice-2 note in the same row.
- **Take slice 3's rows too (diwali "the classical instruction", narak "which the texts rate", chhath "the
  tradition's own reading", raksha-bandhan "bhadra-period tying is traditionally avoided").** Same file,
  open issue #1778; the new test therefore bans "classical" on the four body-edited rows only.
- **Spell raksha-bandhan "aparahna, Purnima prevailing".** False 3 of 3 (above).
- **Change `verify_lunar_observances.py` or add the six rows to `INDEPENDENT_ROWS`.** Nothing keys on the
  new strings; widening Gate E is a verification expansion for its own issue.
- **Remove the `observance_window` field or hide it on the card.** It stays as the date's audit trail; the
  gates and the kalabhairav equality test read it.

## Follow-ups, not part of this change

- #1778 (slice 3): the "classically" / "No fast" / "prescribed window" family, including diwali, narak,
  chhath and the raksha-bandhan body line "a bhadra-period tying is traditionally avoided" (Bhadra is absent
  from `knowledge/*.md`).
- Verify the raksha-bandhan date and window against Drik; the registry holds no verification comment for
  that row (the comment block above it belongs to Onam).
- `tests/festival_dates_expected.json` Chhath `note` ("sandhya arghya ...") and `why` prose, and the
  registry `#` comments above chhath and narak: not window values, not rendered.
- `src/astro_ai/learn_registry.py` L774 and `templates/learn/kaal-sarp-dosh*.html` still link Nag Panchami
  to Kaal Sarp remedies: the same unsourced link on a /learn surface (#1522 area).
- A Hindi reader for every `note_hi` changed in slices 1, 2 and 4.
