# Makar Sankranti and Pongal stop prescribing a time and a rite, and two notes stop repeating the festival's name

- **Date:** 2026-12-11
- **PR / issue:** #1783 (slice 5 of #1764) and #1794 item 1; refs #1783 #1794. #1794 items 2 and 3 are out of scope.
- **corpus:** n/a -- relabel and removal only. `knowledge/*.md` holds no festival-ritual material (astro-auditor, 2026-12-11: arghya at sunrise, Pongal's first serving, the Naga milk offering and the Kojagari vigil have no source there). `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books. The wording is the astro-auditor's final ruling, applied as written.

## Why, measured

- **Makar Sankranti.** The `observance` told the reader to "Bathe early ... and offer arghya to the Sun at
  sunrise", and the /learn page `makar-sankranti-2027.html` carried the same bullet with "at sunrise" while
  its own "What this page does not give" callout says it gives no time window for the bath. Now: "Traditionally
  the day begins with an early bath, at a river where one can be reached, and an offering of water to the Sun."
  on both surfaces; "arghya" and "at sunrise" are gone.
- **Pongal.** `observance` asserted "set outdoors at sunrise", "the boiling over is the point, not an accident"
  and that the first serving "goes to Surya" as the rule. Now the rice is "In many Tamil households", the first
  serving is "By household custom ... offered to Surya, often on a banana leaf ...; practice varies", the kolam
  has no "before dawn", and the cattle are "bathed and garlanded". The `significance` thanked "Surya, to the
  rain and to the cattle"; it now reads "a thanksgiving for the harvest just taken in, in which Surya and the
  cattle are honoured", and the Tamil saying is quoted and glossed ('Thai pirandhaal vazhi pirakkum', a Tamil
  saying meaning 'when Thai is born, a way opens'). The /learn page's Pongal bullet carries the same labelled
  banana-leaf sentence, with no time of day.
- **Maha Shivratri page.** "This site's festival table names the observance window nishita (midnight)" now reads
  "gives the almanac reckoning for the night as nishita (midnight)", the same relabel slice 1 (#1764) gave the
  /festivals card. `tests/test_maha_shivratri_2027_claims.py` still passes: exactly one "nishita", with
  "about 00:32 IST" and the approximation label in the one sentence.
- **#1794 item 1, the repeated name.** `llm.py` builds `Today is {name} — {note} Weave this in if it fits.`, and
  the nag-panchami note began "Naga Panchami —" and the sharad-purnima note "Ashwina full moon (Kojagari
  Purnima) —", so the line named the festival twice. The notes now lead with the content ("Kept as the worship
  of the Nagas; by custom, milk is offered at a Naga image or an anthill." and "The Ashwina full moon night; by
  custom kheer is left in the moonlight, and many keep the Kojagari night vigil (jagaran) for Lakshmi."), each
  with its custom labelled "by custom" / "प्रथा के अनुसार". The test builds the line through the real
  `_build_rashifal_day_signals` and counts the name stem in it. Two repeats survive by the auditor's wording and
  are named here rather than hidden: the sharad-purnima name carries "(Kojagari)" and the note says "Kojagari
  night vigil"; the Hindi note says "आश्विन पूर्णिमा की रात" beside the name "शरद पूर्णिमा (कोजागरी)". The test
  pins the stems "panchami" and "sharad" (and "पञ्चमी", "पंचमी", "शरद"), not those two.

Row-local only: no `observance_window`, date, priority or comment changed, and no registry line outside the
four rows was touched or reflowed (PR #1816 edits other rows of the same file).

**The Hindi is a plain-language draft composed by the astro-auditor. It has not been read by a Hindi speaker.**
No gate checks Hindi grammar; the test asserts Devanagari, no doubled space, the exact string and the label.

**Existing pins moved.** Five mutation rows anchored on the exact old wording being replaced here, so the
anchor pre-flight refused the sweep: `2026_12_09_1749_maha_shivratri_2027.py` (the "names the observance
window" anchor), `2026_12_09_1764_festival_copy_slice1.py` (the Mattu Pongal line), and three rows in
`2026_12_10_1777_festival_copy_slice2.py` (the nag-panchami and sharad-purnima notes, and the Kojagari row).
Each now anchors on the new text and restores the same defect. No test file was edited, and
`tests/test_festival_copy_1779.py` was not touched.

**Tokens.** Only the two NOTES reach the rashifal prompt (`llm.py` reads `note_{lang}`); `significance`,
`observance` and the /learn pages are read by `routes/festivals.py` and the page alone, so every other change is
0 tokens per call. Measured with tiktoken `o200k_base` (a proxy for Groq's tokenizer, not the real count),
before -> after, characters and tokens:

| row | EN chars | EN tokens | HI chars | HI tokens |
|---|---|---|---|---|
| nag-panchami | 97 -> 91 | 25 -> 26 | 77 -> 86 | 25 -> 27 |
| sharad-purnima | 103 -> 132 | 32 -> 37 | 93 -> 113 | 35 -> 39 |

That is +1 / +2 and +5 / +4 tokens, +12 for the four notes, so these two rows are not cheaper: the labels and
the full-sentence wording cost tokens. A call carries only the one festival of that date, each row holds three
dates (one a year), against about 3,330 input tokens a call and a 200,000 TPD limit: at most +5 tokens a call
(sharad-purnima, English; +4 in Hindi), on three dates a year. No model or chain change.

## Rejected

- **Take raksha-bandhan and pitru-paksha too.** PR #1816 (#1779's slice) owns those rows in the same file.
- **Edit `tests/test_festival_copy_1779.py`.** The same PR owns it; nothing in it pins these rows.
- **Match on `name_en.split()[0]` for the repeat test.** "nag" sits inside "Nagas", which the note rightly keeps,
  so the test pins "panchami" and "sharad".
- **Keep "at sunrise" on the page bath bullet.** The page's own callout says it gives no time window.

## Follow-ups, not part of this change

- #1794 items 2 and 3.
- The Ram Navami page (`tests/test_ram_navami_2027_claims.py` L94) still says the festival table "names the
  observance window madhyahna (midday)"; the same relabel is due there, and `_MIDDAY` pins the old sentence, so
  it needs its own change.
- A Hindi reader for every `note_hi` changed in slices 1, 2, 4 and 5.
