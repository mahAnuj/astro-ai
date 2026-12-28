# The Kalabhairav Jayanti row and page no longer say who the day is for

- **Date:** 2026-12-28
- **PR / issue:** #2294; follows `2026-12-27` slice 38 of #2048, which stripped the customs and kept this one clause

## Why, measured

Slice 38 of #2048 removed the temples, the fast, the vigil and the Ashtakam from the `kalabhairav-jayanti` row and kept one
sentence: "observed as the day of Bhairava, a fierce form of Shiva". It stayed on the grounds that it was attributed and not
asserted. That ground does not hold: the sentence still tells the reader who the day is for, and `knowledge/*.md` (11 files,
word-bounded) has 0 hits for Bhairava, Bhairav and Kalabhairav. A zero proves the term is absent from those files, not the concept;
`data/` was absent on the runner, so no book was searched.

**The decision:** the clause is dropped from `note_en`, `note_hi` and the opening of `significance` in `festival_registry.py`
(these reach `/panchang/<date>`, `/festivals`, the daily email and the rashifal prompt) and from the "date and where it comes from"
section of `learn/kalabhairav-jayanti-2027.html`. What remains is the date, the Ashtami after sunset, Drik Panchang (New Delhi) as
the source, and "we cite no source for the customs of this day". The name "Kalabhairav" stays: it is the festival's name.

**Rejected:**
- Finding a source for the clause: none is held; the owner can add one by adding a book to `knowledge/`.
- Hedging it ("tradition holds that..."): a hedge still puts the claim on the page and still has no source behind it.

**Guarded by** `test_no_deity_identification_in_the_row_kalabhairav_jayanti` and `test_kb_the_page_names_no_deity`, each with a
control that the removed wording trips the same pattern. Mutation rows: `scripts/mutations/2026_12_28_2294_kalabhairav_deity.py`.
Token cost: the rashifal prompt note for this row shrinks; no call is added.
