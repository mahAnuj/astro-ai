# gita-jayanti and dattatreya-jayanti stop asserting customs and stories no held source carries

- **Date:** 2026-12-14
- **PR / issue:** #1879 (follow-up to #1764 / #1777 / #1778 and to PR #1878, slice 14 of #1749)
- **corpus:** `knowledge/vedic_reference.md` holds only what the new copy keeps: Ekadashi is the 11th tithi and Purnima (Paurnami) the 15th, the full moon (Rao Table 3, L2139 and L2143); Shukla is the waxing fortnight, tithis 1-15 (L2118-2121); a tithi is a stretch in which the Moon-Sun longitude gap changes by 12 degrees (L2106-2112); a tithi can span two civil days (L2388-2389) and the same tithi can land on different civil dates in different places (L2395-2396). `grep -n -i -E "gita jayanti|mokshada|kurukshetra|pradosh|pradosha|kshaya" src/astro_ai/knowledge/*.md` has no festival hit (the only substring is `akshaya`, L3117), and Dattatreya appears only as a Jupiter-remedy deity name (`remedies.md` L311, L525; `vedic_reference.md` L1390). **`data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books.**

## Why, measured

QA of PR #1878 found that `festival_registry.py` still told users, on the `/festivals` card and through `note_en` / `note_hi` into the rashifal prompt and the daily email, that the Gita was spoken at Kurukshetra, that the Ekadashi fast is kept "with no grains or beans, and parana the next morning", and that the Gita is read in homes, temples and ISKCON centres. The new `gita-jayanti-2026` page deliberately says none of it, and the card links to it. The decision doc for #1878 said "Tracked in #1764", but #1764 closed on 2026-12-10 and its slices did not list the row. The astro-auditor's ruling (2026-12-14) found the same class in the sibling `dattatreya-jayanti` row, whose date is 2026-12-23: a three-faced deity, "teacher of teachers", four states, "the Purnima that holds at dusk", Ganagapur and Narasobawadi, kirtan, a fast, the Guru Charitra and Avadhuta Gita and a river bath, none of it in the corpus.

The ruling's wording is applied verbatim (the eight strings, four fields on two rows); `dates`, `rule`, `observance_window`, `slug` and both names are untouched (a test pins them).

| Field | Before | After |
|---|---|---|
| gita `note_en` | "The day the Bhagavad Gita is held to have been spoken at Kurukshetra -- Gita recital, and the Mokshada Ekadashi fast." | "Gita Jayanti, listed on Mokshada Ekadashi -- the 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day." |
| gita `significance` | Krishna to Arjuna at Kurukshetra, "a large annual festival" | two names Drik prints for one day; Ekadashi = 11th tithi of the Shukla fortnight; a tithi can span two civil days; the date is Drik's for New Delhi |
| gita `observance` | no grains or beans, parana, Gita read in homes and temples, ISKCON | a one-line "this site holds no source for how the day is kept ... ask your priest" |
| dattatreya `note_en` | "Birth day of Dattatreya, the three-faced deity -- worship and recital of the Avadhuta Gita or Guru Charitra." | "Dattatreya Jayanti, listed on Margashirsha Purnima -- the full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day." |
| dattatreya `significance` | three faces, teacher of teachers, four states, a Purnima "that holds at dusk" | the festival named for Dattatreya, Drik lists it on Margashirsha Purnima; in 2026 the Purnima misses both sunrises and this site holds no source for the rule that then picks the day, so 23 December is Drik's |
| dattatreya `observance` | Ganagapur, Narasobawadi, kirtan, fast, Guru Charitra, river bath | the same one-line no-source statement |

The 2026 Purnima window (23 Dec late morning to 24 Dec early morning, before sunrise) is the auditor's `chart._tithi_at` computation (10:47:38 to 06:58:17 IST, sunrise 24 Dec 07:10:41), stated in words only, with no clock times. Drik's dates were read from its year pages on 2026-12-14 through a summarising fetch: Gita Jayanti 2026-12-20, Dattatreya Jayanti 2026-12-23.

**Tokens (`o200k_base` via tiktoken, a proxy for the Groq tokenizer; 0 new calls).** Only `note_en` / `note_hi` ever reach an LLM (`llm.py` "Today is {name} -- {note}"), and `significance` / `observance` never do.

| Field | Before | After | Delta |
|---|---|---|---|
| gita `note_en` | 32 | 37 | +5 |
| gita `note_hi` | 37 | 40 | +3 |
| dattatreya `note_en` | 28 | 40 | +12 |
| dattatreya `note_hi` | 30 | 48 | +18 |

That is +8 and +30 tokens in the rashifal prompt only on the days the row is today's festival (2026-12-20, 2026-12-23 and the 2027 and 2028 dates), against 8,000 TPM per model and 200,000 TPD. The issue's "fewer tokens" estimate was wrong for the two notes; the four-field totals (gita 223 to 231, dattatreya 250 to 259) are close to flat because `observance` shrank.

## Decisions and what was left alone

- **The Hindi is a plain-language draft by the auditor, unreviewed by a Hindi speaker.** No gate checks Hindi grammar; the test asserts only Devanagari, the closing danda, no Latin letters and the absence of the old claims (as #1777 did). It needs a Hindi reader.
- **`dattatreya-jayanti.observance_window="pradosh, Purnima prevailing"` is deliberately left.** It labels how Drik picks the civil day (the hub shows it as "almanac reckoning: ..." with the tooltip "Not a puja time"), it is pinned by `scripts/verify_lunar_observances.py` (L652) and `tests/festival_dates_expected.json` (L332), and changing it needs the gate and the table together. It is not a corpus claim and nothing here restates it as one. The developer header comments above the rows still say "kshaya" and "pradosh"; they are not user-facing.
- **Rejected: `observance=""`.** The template guards on `{% if f.observance %}`, so an empty string would hide the section, but the one-line no-source statement follows the Vasant Panchami precedent and keeps the splice tests meaningful.
- **Rejected: one shared "no source" constant for both rows.** DRY on the shape, not on knowledge; two literals read more clearly.
- **Out of scope, to be filed separately:** `learn_article_for` matches by slug prefix and is year-blind, so after 2026-12-20 the `/festivals` card shows 2027-12-09 and still links the 2026-only page. It exists only once #1878 merges and its tests pin it. Also `lunar_observances._TARGETS[14]` says Purnima "at sunrise", which is false for the 2026-12-23 row (observed by Pass 2, the gap pass, not at sunrise); the Pass-2 day choice is itself an unsourced Drik convention.
- Gate: `tests/test_festival_copy_1879.py` (phrase test, catches only the wordings it names) and `scripts/mutations/2026_12_14_1879_gita_dattatreya_copy.py` (16 rows).
