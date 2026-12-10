# Eight festival notes stop asserting astrology no held source carries

- **Date:** 2026-12-10
- **PR / issue:** #1777 (slice 2 of #1764; closes #1777, #1764 stays open for slices 3 and 4)
- **corpus:** n/a -- removal and relabel only. `knowledge/vedic_reference.md` L651-659 and L1299 hold no source for Kaal Sarp's classical status and say "We cite no source for the removal pujas"; L2754 marks Chaturmas as a muhurat blocker UNSOURCED. `knowledge/*.md` holds no festival-ritual material (astro-auditor, 2026-12-09: kalas, spring, plough, Jupiter-on-Guru-Purnima all 0 hits). `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books.

## Why, measured

`note_en` / `note_hi` are the only registry text an LLM prompt or an email reads (`llm.py`
`Today is {name} -- {note}`; `festivals.py` copies both into `FESTIVALS_BY_DATE`), so a claim there
reaches users beyond the /festivals card. On main, the issue's repro regex over `note_en` matched eight
rows' claims: Nag Panchami "the day for ... Kaal Sarp and Rahu-Ketu remedies" (against L659 and L1299, the
worst of them: it is astrology, in the LLM path), Guru Purnima "Jupiter's energy is strongest", Sharad
Purnima "sixteen kalas", Holi "arrival of spring", Hanuman Jayanti "especially powerful", Dussehra "start
anything new today, it carries the blessing of dharma", Rishi Panchami "eat only what the plough has not
touched", Devshayani Ekadashi "weddings and housewarmings pause until Kartika" as a fact.

Wording is the astro-auditor's (ruling on #1764, "Notes" table), applied verbatim, with three
engineer-chosen edges the auditor left open:

- **Guru Purnima:** the auditor's "simpler" option: the first sentence stays, the Jupiter sentence goes. No
  "carries no sourced planetary strength" meta-sentence is added.
- **Rishi Panchami:** the auditor gave only the Hindi and "Many keep a restricted diet." for the English. EN
  now reads "...bathe and honour the seven sages. Many keep a restricted diet." (the ", and" before the
  dropped clause went with it); HI keeps its first clause and ends "कई लोग इस दिन सीमित आहार लेते हैं।".
- **Devshayani Ekadashi:** the auditor gave a fragment ("add 'by regional custom; confirm with your
  priest'"). EN now ends "...pause until Kartika, by regional custom; confirm with your priest." and HI
  "...कार्तिक तक स्थगित, क्षेत्रीय प्रथा के अनुसार; पुरोहित से पुष्टि करें।". The claim is kept, labelled, not
  dropped: the wedding pause is a widely known custom, and what is unsourced is stating it as a rule.

**The Hindi is a plain-language draft composed by the astro-auditor, extended by the engineer for
rishi-panchami and devshayani-ekadashi. It has not been read by a Hindi speaker.** No gate checks Hindi
grammar; the test asserts only that `note_hi` is non-empty Devanagari with no doubled space.

**One mismatch with the issue's repro.** The issue says its regex prints `[]` after the fix. The regex
includes the bare word `weddings`, and the auditor's own replacement for devshayani-ekadashi keeps
"weddings and housewarmings pause until Kartika, by regional custom". So the regex prints
`['devshayani-ekadashi']` after the fix, correctly: the other seven are gone. The test file asserts the
labelled form instead (`by regional custom`, `confirm with your priest`, `क्षेत्रीय प्रथा`, `पुरोहित`).

The `observance_window` values, `rule=`, dates, `significance`, `observance` and every abujha sentence are
untouched (the diff is 16 `note_en` / `note_hi` lines).

**Tokens.** tiktoken `o200k_base` (a proxy for Groq's tokenizer, not the real count), `note_en` +
`note_hi` per row, before -> after (EN / HI):

| row | EN | HI |
|---|---|---|
| nag-panchami | 27 -> 25 | 31 -> 25 |
| guru-purnima | 22 -> 14 | 32 -> 21 |
| sharad-purnima | 25 -> 32 | 27 -> 35 |
| holi | 17 -> 17 | 27 -> 21 |
| hanuman-jayanti | 19 -> 20 | 27 -> 26 |
| dussehra | 20 -> 21 | 26 -> 22 |
| rishi-panchami | 36 -> 31 | 43 -> 42 |
| devshayani-ekadashi | 27 -> 36 | 35 -> 49 |

Sum over the eight rows, both languages: 441 -> 437 (about flat). The issue's "tokens: 0 ... gets fewer
tokens" is not true row by row: sharad-purnima grows by up to 8 tokens (EN +7, HI +8) and
devshayani-ekadashi by up to 14 (HI +14, EN +9) on that festival's one day a year, against about 3,330
input tokens a call and a 200,000 TPD limit (well under 0.5% on those days). No model or chain change.
`significance` / `observance` are not read by `llm.py` or `festivals.py`, so nothing else moves.

## Rejected

- **Scan all five text fields in the new test.** The bodies still carry slice 3 (#1778) and slice 4
  (#1779) text ("classically", "No fast", the Nag Panchami Kaal Sarp body sentence); the test scans the two
  note fields only, so it is green now and each later slice tightens its own copy.
- **Fix the nag-panchami body Kaal Sarp sentence here.** It is slice 4 (#1779): body copy, sensitive row.
  The note, which reaches the LLM, is fixed first; the card body still says it until then.
- **Touch `observance_window`.** Pinned by four gates and ruled out of every slice.
- **Add a "Jupiter is the graha of teachers, but no planetary strength is sourced" sentence to Guru
  Purnima.** A meta-sentence is a longer prompt line to say nothing; the auditor offered dropping it.
- **A shared banned-phrase table for all rows.** Slices 3 and 4 would edit one file concurrently; each
  slice owns its own test file and mutation file.

## Follow-ups, not part of this change

- #1778 (slice 3): "classically" / "No fast" body copy and the "prescribed window" sweep.
- #1779 (slice 4): sensitive and source-contradicting body rows (Nag Panchami Kaal Sarp body, Rishi
  Panchami menstruation clause, Pitru Paksha, Mahalaya Amavasya).
- A Hindi reader for all `note_hi` strings changed in slices 1 and 2.
