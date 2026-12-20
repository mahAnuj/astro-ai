# /hi/learn/rashifal-2027/ carries the same six life areas per sign as a strict subset of the English blocks, in fixed Hindi sentence frames

- **Date:** 2026-12-20
- **PR / issue:** #1978 (the Hindi hub slice, `refs`, not `closes`: the owner's call on whether houses-only is acceptable and the Raman Ch. XII per-house prose, whose source is absent, stay open)

## Why, measured

`2026-12-20-1978-rashifal-life-areas.md` shipped the six blocks on the English hub only. The Hindi hub (`/hi/learn/rashifal-2027/`)
had the table, the Sade Sati glance and a three-question FAQ (#1979, #2022) and no per-sign prose. The metric is the one the
English decision set, applied to the Hindi URL: 28 days of Search Console impressions and clicks on `/hi/learn/rashifal-2027/`
after deploy (scored by the analyst, about 2027-01-31). The Hindi URL is unknown to Google today, so there is no before number.

**The ruling carried over unchanged.** The astro-auditor's ruling for the English blocks (houses, gloss words, the verdict
belongs to the house, not the area) is not re-argued. What the astro-auditor ruled for the Hindi is translation fidelity only:
`profession` to व्यवसाय, `career` dropped, `karma` to कर्म, `service` to सेवा, `wealth` to धन, `income` to आय, `gains` to
लाभ, `marriage` to विवाह, `body` to शरीर, `health` to स्वास्थ्य, `family` to परिवार, `speech` to वाणी, `mother` to माता,
`fortune` to भाग्य, `purva punya` to पूर्वपुण्य. Dropping a word is allowed (the Hindi is a subset); adding a Hindi gloss with no
English counterpart is not. `career` is dropped, not replaced, because करियर and कैरियर are on `_HI_BANNED` and no ban was loosened.

**The subset decision.** A Hindi block is a strict subset of the English block it translates: the same planets, houses,
verdicts and date windows, in one fixed frame per sentence. It drops exactly one English sentence, "X are in neither the 10th nor
the 6th". The sentence naming the absent planets adds nothing a reader cannot see from the planets that are named, and each
frame the Hindi does carry is a sentence a test can parse strictly. The empty block names all four planets in its own sentence.

**What changed on the page.** One new h2, three intro paragraphs, a six-line key with the Marriage count as digits ("12 में से 6"),
and twelve `<h3>` (no id) each followed by a closed `<details class="mb-2">` fold with one fixed caveat and six `<h4>` + `<p>` blocks.
The twelve `<tr id>` rows stay the only anchors (`test_hindi_row_ids_are_the_twelve_slugs_each_on_its_own_row`). The caveat is the
English one and nothing more. QA (2026-12-20) failed an earlier draft that added "Saturn, Rahu and Ketu are table-favourable in the 6th
because the 6th is an upachaya": no ruling, no English counterpart, no source for the reason, and `houses.md` lists the 10th as an
upachaya too while the table counts those planets unfavourable there. It was removed, and a test pins its absence.

**The empty-block total is 19, not 20.** The #2019 item 2 note and the plan both said 20. `_AUDITOR_EMPTY`'s own per-area sets
are 3 (Career) + 2 (Money) + 6 (Marriage) + 3 (Health) + 2 (Family) + 3 (Luck) = 19, and the Hindi page agrees with both the sky
and that table. The test asserts the real per-area sets and the total 19, so a block that stops being empty, or starts being, is red.

**`_hi_faq` narrowing.** `_hi_faq` used to assert `"<details" not in` the whole article region. That would have failed on the
twelve folds. It now strips the exact `<details class="mb-2">...</details>` folds and asserts no other `<details>` remains in the
article, so a stray accordion inside the article is still red. The folds were not moved after `</article>`: the FAQ test, the
sitemap and the JSON-LD parse that boundary.

**The lastmod finding (#2019 item 1).** Item 1 said the English template's `{# lastmod: 2026-12-20 #}` moved the Hindi sitemap
`<lastmod>` while the Hindi page was byte-identical to main. #2022 overtook that: the Hindi JSON-LD `dateModified` was set to
2026-12-20 there, and the Hindi page now does change on 2026-12-20, so the shared stamp is true. Nothing was changed for it here
(the English header is untouched: `verify_learn_lastmod`'s CEILING refuses a hand bump). `test_sitemap_lists_both_hub_urls_with_identical_hreflang_and_lastmod`
still pins equal stamps. **No `ARCHITECTURE.md` section 10 row**: this directory is where a decision after 2026-11-09 goes.

**How it is kept true.** The h2, intro and fold are emitter output (`uv run python tests/test_rashifal_2027_hi_claims.py`,
`<!-- INTRO -->` and `<!-- LIFE AREAS -->`) pasted verbatim. Nine new page tests in `tests/test_rashifal_2027_hi_claims.py` never
call the emitter: structure (12 folds, 72 h4 in order, no id on an h3, one table, 15 `<details>`); a strict-grammar parser that raises
on any sentence outside the pinned frames, compared with `_expected_area` for all 72 blocks; Hindi equals English, parsed;
the nineteen empty blocks and the Marriage digit; three blocks typed in Hindi (Gemini Career, Gemini Family, Aries Marriage); the
key's gloss words mapped back to the English words the auditor allows, in order; fixed strings counted; no area word outside headings
and key lines (exact strings stripped with asserted counts, no ban loosened); and the barred wordings (होगा, संभावना, मिश्रित, "आपके भाव N" and others).
`scripts/mutations/2026_12_20_1978_hindi_life_areas.py` breaks each claim and names the test that must go red.

**Tokens and cost.** 0 per request, 0 per day: static HTML, no Groq call, no GCS read, no ephemeris call at runtime.

corpus: n/a for new rules; the translation adds no astrological claim beyond `2026-12-20-1978-rashifal-life-areas.md` (houses.md, the 1st to 11th House sections and Rao 7.2; vedic_reference.md section 2A, Raman Ch. XII)

The `data/` books were ABSENT on the runner, so nothing here was checked against Raman or Rao directly, and no absence claim is made about any book.

**Risks, stated.** The Hindi grammar has not been read by a native speaker: UNREVIEWED in the test file now lists अनुकूल नहीं, आधुनिक प्रचलन,
the FAQ phrases, शरीर, माता, पूर्वपुण्य and व्यवसाय, and the new sentence frames are built from repo words but are new
sentences; a review issue (the #2007 precedent) is owed. Nineteen of the 72 blocks are the repeated "nothing to report" sentence
(#2019 item 2). Whether Google weights closed `<details>` text is undetermined.
