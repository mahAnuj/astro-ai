# 2026-12-27 — #2048 slice 38: /learn/kalabhairav-jayanti-2027/ and the kalabhairav-jayanti card copy

- **Date:** 2026-12-27
- **PR / issue:** #2048 (refs, never closes; slice 38 of the 2027 festival pages)

Status: backend half landed (registry copy, Article, tests, mutation rows); the template, hero and og card follow in the
frontend dispatch, so the claims tests that render the page are RED until then (by design, as in slices 36 and 37).

## Decision

1. The `kalabhairav-jayanti` row stops asserting customs no held source carries: night worship with a lamp and a vigil, the Kal
   Bhairav temples at Ujjain and Varanasi, a day-long fast, lamp and flowers, the Bhairava Ashtakam. Its copy now says the day is
   observed as the day of Bhairava, a fierce form of Shiva, the reckoning, and that no custom is cited. Slug, names, dates, rule,
   window ("evening, Ashtami running after sunset") and priority are unchanged.
2. Registers Article `kalabhairav-jayanti-2027` (117 articles) right after `kartika-purnima-2027`; related = kartika-purnima-2027,
   tulsi-vivah-2027, vivah-muhurat-2027. `kartika-purnima-2027` gains it as its fourth related card (the inbound edge).
3. The convention is the day on which Ashtami is running after sunset. At the 21 Nov sunrise Ashtami is running but ends before
   sunset, so a sunrise-tithi reckoning would pick the 21st; the copy says so and does not say which a temple or almanac follows.
   Nothing is claimed about pradosh, nishita or midnight (tests/test_festival_kalabhairav_copy.py bans them).
4. The month is named both ways: Margashirsha Krishna Ashtami (purnimanta) = Kartika Krishna Ashtami (amanta), the same night.

## Sources

- Drik Panchang, New Delhi: the date 2027-11-20, as recorded in the registry comment 2026-11-21. **Drik was not re-fetched on
  2026-12-27 (404)**, so no fresh Drik read is claimed.
- chart._tithi_at (Lahiri, IST, New Delhi), computed 2026-12-27 by the astro-auditor and re-run by the engineer:

| event | instant (IST) |
|---|---|
| Saptami ends, Ashtami begins | Sat 20 Nov 2027 about 19:18 |
| Ashtami ends, Navami begins | Sun 21 Nov 2027 about 17:21 |

  Sunrises 20 / 21 Nov (06:47:04 / 06:47:52) give Saptami / Ashtami; sunset 20 Nov 17:25:59 Saptami, 21 Nov 17:25:41 Navami. The
  registry comment's 19:16 / 17:19 are the earlier read of the same night; the page rounds to words and prints no clock time.
  20 Nov 2027 is a Saturday (datetime).

## Corpus

corpus: knowledge/vedic_reference.md (§ on the Ashtami tithi, tithi = 12 degrees of Moon-Sun separation); the page asserts no rite, no custom and no window.

0 word-bounded hits in the 11 `knowledge/*.md` files for Kalabhairav, Kal Bhairav, Bhairava, Ujjain, Varanasi, Ashtakam (a term
absent, not the concept). **`data/` was absent on this runner, so every absence is against the 11 knowledge/*.md files only.**

## Cost

Tokens 0 (no prompt or LLM change; the card text reaches the rashifal prompt and email only as shorter notes), GCS 0.

## Rejected

- Keeping the temples and vigil copy with a "tradition holds" hedge: still an uncited claim.
- A statement that starting new work on Ashtami is or is not advised: no source.
- Moving the date to the sunrise Ashtami (21 Nov): Drik's date is the 20th and the row's window already says after sunset.
- The Hindi note is an UNREVIEWED draft; only script, danda and attribution words are asserted.

## Follow-ups

Frontend dispatch: template, hero (`title-kb27`), og card, then page-level mutation rows. A Hindi-speaker review of `note_hi`.
