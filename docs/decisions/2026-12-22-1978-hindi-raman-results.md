# /hi/learn/rashifal-2027/ quotes the classical text's own per-house result under each life-area block, in Hindi

- **Date:** 2026-12-22
- **PR / issue:** #1978 (`refs`, not `closes`: the Hindi wording is unreviewed by a native reader, and the owner's product point from `2026-12-21-1978-raman-results.md` is still open)

## Why, measured

The English hub has quoted Raman's per-house results under each life-area block since #2061 (`2026-12-21-1978-raman-results.md`).
The Hindi hub still printed houses and verdicts only, so the owner's 2026-12-19 complaint (the blocks say which house a planet
is in and how the table rates it, and nothing about what that transit does) was answered in English and not in Hindi. This slice
prints the same results on the Hindi page, from the astro-auditor's ruling of 2026-12-22 (all 36 section 2A-quater rows filled;
Saturn 4, 5 and 6 recovered from the page image).

**What the page does.** After the first `<p>` of each of the 72 Hindi blocks, one bare `<p>` per (planet, house) placed in the
area's houses, in the ruling's fixed frames:

- planet: `शास्त्रीय ग्रंथ में भाव {N} में {शनि|गुरु} का फल "{Q}" बताया गया है। यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।`
- nodes: `शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव {N} के लिए "{Q}" बताती है।` and the same second sentence.
- on exactly Jupiter 1st, Jupiter 9th and Saturn 11th, one more sentence naming the table's verdict (`अनुकूल` or
  `अनुकूल नहीं`, computed from the table) and saying the printed result points both ways and this page does not reconcile them.
  The word "मिश्रित" is never used.

The English house gloss in brackets is dropped from the Hindi frame (subset rule: dropping is allowed, adding is not). The intro
grows from three one-sentence paragraphs to five, plus a one-paragraph Rahu/Ketu declaration naming no book. The first `<p>` of
every block is untouched, so the existing strict-subset test against the English blocks still holds.

**Measured on the pasted page.**

| | before | after | delta |
|---|---|---|---|
| frames (whole page) | 0 | 77 in 53 non-empty blocks (19 blocks print none), at most 3 per block | |
| carrying the mixed sentence | 0 | 8 | |
| Saturn-9th frames (carry दुर्भाग्य) | 0 | 2 | |
| distinct (planet list, house) strings | 0 | 27 (22 of the 77 frames are Saturn) | |
| `templates/hi/rashifal-2027.html` bytes | 86,722 | 122,387 | +35,665 (+41.1%); the frames alone are +34,005 |
| same, `gzip -9` | 9,169 | 10,852 | +1,683 (+18.4%) |
| rendered `/hi/learn/rashifal-2027/` bytes (TestClient) | 209,355 | 244,715 | +35,360 (+16.9%) |
| same, `gzip -9` | 43,392 | 44,892 | +1,500 (+3.5%) |
| `/learn/rashifal-2027/` rendered | 216,038 | 216,038 | 0 |

The raw template grows more than the English page did (+15,975 B) because Devanagari is three bytes a character; gzip is near
equal because the repeated tail sentence compresses. Houses 3, 8 and 12 are in no area, so only 9 of the 12 houses are printed.

**Tokens: 0 per request, 0 per day.** Static HTML in a template: no LLM call, no GCS read, no runtime ephemeris.

**Metric.** The same 28-day Search Console window on `/hi/learn/rashifal-2027/` as the 2026-12-20 decision (about 2027-01-31),
plus the numbers above (77 frames, 8 mixed, +35,665 B).

## How it is held

The Hindi frames come from the emitter in `tests/test_rashifal_2027_hi_claims.py` (`_HI_RAMAN`, one dict keyed by (list, house),
27 entries, the ruling's phrases verbatim) and are pasted, never hand-edited. The one hand edit is the JSON-LD `dateModified`.
The new tests never call the emitter: they re-type the ruling a second time (`_T_HI_RAMAN`, `_T_HI_INTRO_NEW`, `_T_RK_DECL`) and
compare the PAGE with it, with section 2A-quater (re-read by heading, English side) and with the English page block for block
through that typed map. Strict grammar: any `<p>` after a block's first that is not an exact frame raises, so a reworded,
shortened or stray paragraph is red. Eight new tests; the four edited existing helpers or tests are `_hi_folds` (accepts the
frames, parses them strictly), `_strip_hi_area_strings` (strips the exact frame strings, each asserted by count, and
`_HI_AREA_WORDS` is NOT loosened), the wording test (below), and the fixed-strings test (the declaration once, the frame tail 77
times). Eighteen mutation rows (`scripts/mutations/2026_12_22_1978_hindi_raman_results.py`) each name the test that must go red.
One stale row in `2026_12_20_1978_hindi_life_areas.py` was re-anchored (its `old` spanned the `</p>` and `<h4` boundary where
frames now sit) and one whose `old` was the retired third intro sentence was re-pointed at the new one; neither target test was
weakened.

**The दुर्भाग्य carve-out.** दुर्भाग्य is on `_HI_BANNED` (the page claims nothing about luck) and is also the classical text's
own word for Saturn in the 9th ("loss of money, ill-health and misfortune"). The ruling keeps it literal: it is printed in the
two Saturn-9th frames (Cancer and Leo, Luck) and nowhere else. `_HI_BANNED` is untouched and बदक़िस्मती is not substituted. The
wording test now asserts `text.count("दुर्भाग्य") == 2 == text.count(<the exact Saturn-9th frame>)`, strips exactly those two
frames, and runs the unchanged ban list over the rest. A third occurrence anywhere (a mutation row puts one in the intro) is red.

**Money and wealth are one word.** The English quotes use "money" and "wealth" separately; the ruling deliberately renders both as
धन (`धन की हानि` stands for "loss of wealth" and "loss of money" alike). Keyed by (list, house), not by English quote, so the
collapse cannot make two entries ambiguous.

**The quotes are checked against section 2A-quater, not against the book.** `data/` is absent on the loop's runners, so no
Hindi phrase and no English quote could be compared with the source. The English side of `_T_HI_RAMAN` is compared with the
section's rows; the Hindi side is the ruling's wording, pinned to it.

**Lastmod (#2019 item 1).** The hub pair's sitemap stamp is line 1 of `templates/learn/rashifal-2027.html`
(`{# lastmod: 2026-12-21 #}`), shared by both URLs and pinned equal by test. It is NOT bumped: `verify_learn_lastmod.py` refuses a
header newer than the merge base's when the English template body is unchanged, and this slice changes no English body. Once
this merges the Hindi page's body has changed on 2026-12-22, after the stamp, so the stamp understates by a day, the harmless
direction. The Hindi template's own JSON-LD `dateModified` is bumped 2026-12-20 to 2026-12-22 by hand, and a new test pins it
not older than the sitemap `<lastmod>`.

## Rejected

- **Bump the English `lastmod` header to 2026-12-22.** The gate refuses it, and a no-op English edit to unlock it is the
  inflated-lastmod defect the gate exists to stop. Splitting the two stamps needs `routes/seo.py` and a test change.
- **Key the Hindi map by English quote.** Quotes repeat in part across lists ("loss of wealth" is Saturn 10th and inside the
  nodes' 2nd). (list, house) is unambiguous.
- **One shared English/Hindi frame function with a language switch.** The frame text and the quote change together per language;
  the shared knowledge (which placements, which rows are mixed) is already imported from the claims module.
- **Keep the Hindi house gloss in the frame.** Dropped by the ruling: fewer new words to review, and the h4 and key already say it.
- **Show the English quote beside the Hindi.** Fails the surface gate and the mostly-Devanagari test, and doubles the page.
- **Translate at request time with an LLM.** The text is fixed, 27 strings; zero tokens as a static template is the point.
- **Add the new words to `UNREVIEWED`.** Its check is a plain substring test and पद, सुख and जोखिम sit inside longer repo words.
  A separate whole-word tuple, `UNREVIEWED_FRAME_WORDS`, asserts the ruling's no-precedent words really have no whole-word
  precedent (and the precedent words still do).
- **Edit `_HI_BANNED` or write बदक़िस्मती for दुर्भाग्य.** Forbidden by the ruling.
- **Append the Hindi frame to the block's first `<p>`.** Breaks `_hi_parse_area`; a mutation row pins it.

## Risks

- **The Hindi is not reviewed by a native reader, and the quotes are the book's blunt words in a second language.** A Hindi-review
  issue is owed (the #2007 precedent) and the PR must say so. Words flagged by the astro-auditor for review:
  - higher doubt: पुरस्कार, दुर्दशा, अलगाव, "तक पहुँच", मुनाफ़ा beside लाभ, उपक्रमों, बड़ा कष्ट, खराब स्वास्थ्य, आनंद,
    "अनुकूल नहीं गिनती है";
  - lower doubt: भय (vs डर), खतरा, हानि, शोक/दुख/पीड़ा/कष्ट, ग़लतफ़हमियाँ, संतान का जन्म, संपत्ति, पद तथा प्रतिष्ठा, आर्थिक,
    पूर्वानुमान, उद्धृत, सामान्य कथन, एक ही सूची, बिठाता, and the money-and-wealth to धन collapse.
- **दुर्भाग्य is on the page** in two frames, against the page's own "no luck" wording rule. It is the classical text's word, kept
  literal on the ruling's authority; whether a Hindi reader reads it as the page's claim is a native-review question.
- **Read-aloud.** The blunt quotes sit inside `.speakable-body`, so Assistant read-aloud could voice them. The English page has had
  the same exposure since #2061; not changed here, flagged for `chief`.
- **Whether Google weights closed `<details>` text** (#2019 item 2) is still open; the frames inherit it.
- **The Hindi template is 41% larger** (the rendered page 17%). No size gate exists for `/hi/learn/` pages; none was added.

`ARCHITECTURE.md` is not edited: no section-1 count changes and section 10 is frozen.

**Update 2026-12-22 (#2073, Hindi slice).** The frames moved into one closed Source fold per area, the Jupiter 6th quote is now "शोक और संताप" (दुर्दशा retired) and the Jupiter 11th quote "मुनाफ़ा और हाथ में लिए गए कार्यों में सफलता" (उपक्रमों retired), on the astro-auditor's ruling; दुर्भाग्य now appears in four places, not two. See `2026-12-22-2073-hindi-readings.md`. The text above is left as written.
