# The English Rashifal 2027 hub reads each life area in plain sentences, pinned to the ephemeris and the audited clauses

- **Date:** 2026-12-22
- **PR / issue:** #2073 (English only; PR #2077 is the draft). The Hindi hub is the next cycle.

## Why, measured

The hub's six life-area blocks per sign (72) said where Saturn, Jupiter, Rahu and Ketu were and what the classical Gochara
table calls each house, then, for 19 of the 72 blocks, "nothing to report". A reader looking for "what does 2027 say about my
money" got a verdict on a house and no reading. The issue asked for two to four plain sentences per block.

**Decision.** Each block is now one paragraph of 2 to 4 sentences, then one closed `Source` note. Every sentence is one of the
astro-auditor's pre-approved forms (`/tmp/2073-auditor-ruling.md`, sections E1 to E4, F3), filled only with houses and windows from
the ephemeris oracle:

| Rung | What it says | Count on the page |
|---|---|---|
| 1. Occupation (E1) | Saturn, Jupiter or Rahu/Ketu is in the Nth house from your Moon sign (window); "the classical text links that with" Raman's printed result, softened only through the closed map (danger to risk, grief to sadness, ...) | 27 cells, each at least twice; 53 of 72 blocks |
| 2. Aspect (E2) | Saturn (3rd, 7th, 10th) or Jupiter (5th, 7th, 9th) also looks at an area house; one sentence per aspecting planet; no verdict, no result noun | fills all 19 empty blocks; 18 planet-house pairs occur |
| Overlays (E3, E4) | Marriage: Jupiter in the 7th, or Jupiter's gaze on it, or Saturn in the 7th (first condition wins); Health: Saturn in the 1st | 11 printed, 1 omitted for the cap (Aries Health) |
| Rest (S_REST) | "At other times of the year none of ... is in or looks at these houses." Only where a block has exactly one item and nothing lasts all year | 8 blocks, true by recomputation |
| Summary (F3) | Four sentences per sign: the table's favourable count at 1 January and at the end; Jupiter's moves; the existing Sade Sati sentence (plus "may weigh on the mind" on four signs); the five turning dates and the nodes' houses | 12 |

The two data paragraphs under each sign's heading, the table and the 12 anchors are byte-identical to before. The old
per-block placement-and-verdict paragraph and the per-sign six-area fold are gone.

### What the auditor rejected, and what stayed rejected

- **Rung 3, karaka by own house from the Moon: not built.** UNSOURCED (the corpus's karaka tables are natal), and it fires on
  0 blocks once rungs 1 and 2 are in. Only the one-clause add-on survives (Jupiter as the significator of wealth and family,
  children, fortune, gains; Saturn of service), where the aspected house is one of those.
- **"Money can go out faster than it comes in until 3 June" (owner's example): rejected as a pattern.** It adds a comparison no
  Raman result carries. Where the result names expenses, the sentence says "money going out, through loss and expenses".
- **Rahu and Ketu aspects: no sentence.** Their only aspect, the 7th, lands on the other node's house, which that node
  already occupies. Adds nothing.
- **A "steady in 2027" fallback: guarded, never printed.** UNSOURCED. The emitter raises if a block is ever empty (0 of 72 in
  2027); the wording the auditor allowed is kept in the emitter for a future year that reaches it.
- **A verdict on an aspect sentence, any net verdict across planets, any date outside the five, any remedy, any event noun not
  in the printed result: banned**, each by a test.

### Judgement calls the auditor did not make (for QA and the owner to see)

1. **The aspect sentence joins its two halves with a colon**, not the ruling's full stop, so a block with two aspecting planets
   and two occupations stays at four sentences. The words are the ruling's.
2. **One fold per area (72), not per sign (12).** The issue says "under each area", and the quote then sits next to the
   sentence it backs. Costs 72 markup repeats, which gzip collapses.
3. **Overlay priority and cap.** Marriage keeps the first of Jupiter in the 7th, Jupiter's gaze on the 7th, Saturn in the 7th, so
   Virgo and Libra Marriage drop the Saturn-in-the-7th overlay (their occupation sentence already says it). An overlay that
   would make a fifth sentence is omitted: Aries Health only.
4. **"Marriage and relationships" is the display name in the heading and key; the internal label stays "Marriage and
   partnerships"** because the Hindi test imports `_AREAS` by that label.

### Page weight (`GET /learn/rashifal-2027/`, `len(content)` and gzip)

| | raw | gzip |
|---|---|---|
| Before (main) | 216,038 B | 48,230 B |
| After | 269,072 B | 50,536 B |
| Change | +53,034 B (+24.5%) | +2,306 B (+4.8%) |

Ceiling set in the plan: gzip 62,000 B. Raw is above the plan's forecast (+25 to 35 KB), gzip is below it (+5 to 8 KB): the
72 repeated Source notes compress well. Groq tokens: 0 (static HTML pasted from a deterministic emitter, no request-time call).

### What the tests now pin

`tests/test_rashifal_2027_readings_2073.py` types a second copy of the 27 clauses (with Raman's verbatim result and its line in
`knowledge/vedic_reference.md`, re-read by heading), the 12 x 12 aspect table, the E2 to E4 sentences, the summary counts and
templates, and the wording lists, and compares them with the page and the oracle. `tests/test_rashifal_2027_claims.py`
keeps the emitter, the ephemeris tests and the bans, now scoped "outside the exact approved strings" (each string asserted to
occur exactly as often as the oracle says before it is stripped), never loosened. Mutation rows:
`scripts/mutations/2026_12_22_2073_rashifal_readings.py`.

### What is not known

- **`data/` was absent on the runner.** The 27 clauses are CORRECT against `vedic_reference.md` section 2A-quater and
  UNVERIFIED against Raman's book (ruling J). Spot-check them before the Hindi hub ships.
- **`knowledge/aspects.md` lines 126 to 130 are wrong** for Saturn in the 12th (they give the 3rd and 10th; the arithmetic gives
  the 2nd, 6th and 9th). Not cited; the typed table is authoritative. Not fixed here: `knowledge/` is a trust-boundary path, so
  the fix is a separate, chief-held change.

### What remains

The Hindi hub. Ruling I.1 (one cell table, two languages, replacing the Hindi "subset of the English" test with a per-cell id
map) and the Hindi words the owner must decide ("relationships", "supportive", "ill-will", "anxiety", "hardship") belong to that
cycle. This change touched the Hindi side in two lines only: the Hindi subset test now reads the pre-change English paragraph
rebuilt from the oracle (`_legacy_en_folds`), and one Hindi mutation row that mutated the English template was retired. The Hindi
page is unchanged.
