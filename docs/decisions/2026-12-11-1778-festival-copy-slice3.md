# Eleven festival rows stop saying "classically", "No fast is ..." and "prescribed"; each claim is a labelled custom or gone

- **Date:** 2026-12-11
- **PR / issue:** #1778 (slice 3 of #1764; closes #1778, #1764's own closure is the owner's or the loop's call)
- **corpus:** `knowledge/vedic_reference.md` section 29.6 (L2374-2395) sources one festival selector: the tithi at sunrise picks the civil day. `knowledge/*.md` holds no festival-ritual material (astro-auditor ruling on #1764, section (c): its greps found no hit for the festival, puja-time or fasting terms in these rows). `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books. The wording below is the auditor's custom-only phrasing; where she named a sentence and gave no text, the replacement is a plain deletion of the claim.

## Why, measured

On main (`b5fe2bf1`) `grep -n -i -E 'classically|classical |no fast is|prescribed|observance window is' src/astro_ai/festival_registry.py`
printed 18 lines, 15 of them card copy on eleven rows. After: 3 lines, all non-copy (the module docstring L1,
the `rule:` field comment L106, and the date-reckoning code comment L346, was L347, "That split is the classical rule, not
a data error", which is about Drik's Parashurama/Akshaya split and is not rendered). The page-level check
`/festivals` rendered at two reading dates (2027-03-01 and 2027-05-01, which together list all eleven rows)
counts 0 for `classically|no fast is|prescribed`; `test_the_festivals_page_renders_the_new_copy` asserts it.

| row | field | was | now |
| --- | --- | --- | --- |
| holi | significance | "Classically the festival closes the winter and opens the harvest season, and its licence" | "Its licence" (season claim gone) |
| holi | observance | "lit in the prescribed window after sunset, avoiding bhadra" | "by custom, the pyre is lit after sunset and clear of bhadra, as the almanac gives it" |
| akshaya-tritiya | significance | "The classical instruction on the day is about giving; buying gold is a later commercial custom laid over that." | "Giving is the day's customary act; buying gold is also done." |
| akshaya-tritiya | observance | "Daan is the prescribed act" | "Daan is the customary act" |
| ganga-dussehra | significance | "the ten faults ... that the classical texts say a bath today addresses" | "Ten is the number the day is built on: the tenth tithi, and the dasha of its name." |
| ganga-dussehra | observance | "the tradition is explicit that the remembrance carries where the river does not"; "No fast is prescribed; the day is one of giving rather than abstaining." | sentence dropped; "Giving is the day's custom." |
| guru-purnima | significance | "The classical sense of guru is wider than teacher" | "A guru is understood widely" |
| onam | observance | "No fast is kept." | dropped |
| ganesh-chaturthi | observance | "is the classical recitation" | "is commonly recited" |
| navratri | significance | "Classically it is a stretch of discipline" | "It is kept as a stretch of discipline" |
| navratri | observance | "within the prescribed pratipada window" | "within the pratipada window the almanac gives" |
| dussehra | observance | "The observance window is aparahna, the late afternoon, when the Ravana effigies burn" | "The Ravana effigies are burned" (the card already prints "almanac reckoning: aparahna", so no information is lost) |
| sharad-purnima | significance | "the one night of the year the classical texts say the Moon shows all sixteen of its kalas, with the monsoon just cleared and the air at its most transparent. It is also Kojagari Purnima" | "The Ashwina full moon is Kojagari Purnima" |
| diwali | observance | "Lakshmi Puja is performed in the pradosh window at dusk, with a sthir lagna preferred"; "the classical instruction is that Lakshmi enters where things are in order" | "The almanac gives a pradosh window at dusk for the Lakshmi Puja, and a sthir lagna where it offers one"; "it is the custom to welcome Lakshmi into a tidy home" |
| govardhan-puja | significance | "the lesson drawn classically is a plain one about where sustenance actually comes from" | "a lesson often drawn is where sustenance comes from" |

Only string literals changed. `git diff -U0` on the registry shows no line containing `observance_window=`,
`rule=`, `dates=`, `note_en=`, `note_hi=` or `abujha`; `scripts/verify_festivals.py` and
`scripts/verify_lunar_observances.py` stay green because none of their inputs moved.

**Hindi.** `Festival` has `note_en` / `note_hi` but `significance` and `observance` exist in English only, and
every one of these rows' notes was already clean after slices 1-2. So no Hindi sentence changed and there is
nothing here for a Hindi reader; the test only asserts each `note_hi` still carries Devanagari.

**Tokens.** 0 per call, 0 per day. `significance` and `observance` are read by `routes/festivals.py` and
`festivals_index.html` alone; `llm.py` and `festivals.py` read `note_en` / `note_hi`, which this change does
not touch. No model or chain change.

**Two edges the auditor left to the engineer.** She named the dussehra "observance window is aparahna"
sentence without giving text; the replacement above only drops the claim. Her diwali wording ("relabel: the
almanac gives a pradosh window") is applied as the pair of sentences in the table. Both want an auditor glance
in QA. **"clear of bhadra" (holi) is still a custom the corpus does not source**: it is the auditor's labelled
wording, kept as ruled, and is a candidate for the follow-up below.

## Rejected

- **A per-row test for each of the eleven rows.** One global test says the standing rule (no row's note or body
  contains "classical", "no fast is" or "prescribed"); `rule` and the code comments are not scanned.
- **Rewriting the Hindi.** There is none to rewrite (above).
- **Touching `observance_window`, `rule=`, dates, notes or the abujha sentences.** The issue forbids it, and
  `verify_lunar_observances.py` Gate B derives behaviour from the window string.
- **Cleaning the L346 code comment.** Not rendered; YAGNI.

## Follow-ups, not part of this change (same class, not in #1778; one new issue)

- raksha-bandhan "only after bhadra has ended — a bhadra-period tying is traditionally avoided" and its
  "aparahna hours".
- ganesh-chaturthi "in the madhyahna hours / window" and "Looking at the moon on Chaturthi night is
  traditionally avoided".
- narak-chaturdashi / dhanteras "pradosh window ... Dhanvantari".
- sharad-purnima observance "the tradition holds the night's rays to be medicinal, and ayurveda uses the
  practice for respiratory and pitta complaints": a health-efficacy claim that wants its own ruling.
- guru-purnima "monastics traditionally stay in one place"; holi "Ash ... is traditionally applied".
- holi "clear of bhadra" (above).
