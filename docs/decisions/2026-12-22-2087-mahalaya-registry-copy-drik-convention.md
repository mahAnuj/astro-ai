# The mahalaya-amavasya registry row says what Drik prints and cites no rite, no ancestor and no fortnight

- **Date:** 2026-12-22
- **Amended 2026-12-26 (#2093):** `note_en` and `note_hi` gained one sentence each saying the day Drik Panchang lists and the day the tithi is running at sunrise can differ by one day, because the `/panchang/<date>` box printed the Drik date beside a sunrise tithi with no explanation. The `significance` sentence on `/festivals` already said it; the box did not. The date itself is still not moved.
- **PR / issue:** #2087 (flags 1 and 2 of docs/decisions/2026-12-22-2048-mahalaya-amavasya-2027.md; follows #1764 and #1879; #2088 item 1 pointers)

## Why, measured

The `mahalaya-amavasya` row in `festival_registry.py` carried copy that no held source supports, and it ships to
four places: `/panchang/<date>` (`note_en`, as the festival box), `/festivals` (`significance`, `observance`, the
window), the daily email and the rashifal prompt (`note_en` / `note_hi`, read by `llm.py` as "Today is {name} - {note}").
On 2027-09-29 the box said "Last day of Pitru Paksha" while the same page's tithi was Chaturdashi (the 2048 flag 2).

`knowledge/vedic_reference.md` L2782 says Amavasya-as-ancestral-rites is "widely held but not in these books". The corpus
holds no hit for shraddha, tarpan, sesame, kusha, aparahna or Mahalaya. The old copy asserted all of them, plus a Bengal
Mahalaya in which "the Devi is invoked", "obligation quietly discharged rather than mourning", and an observance window
"aparahna, Amavasya prevailing" (an unsourced term; the 2048 comment that called it "Amavasya through the aparahna window
on all three dates" is replaced).

## What was decided

Keep the date. Declare the convention. Drop every claim no held source carries. This is the shape #1879 already merged
for gita-jayanti and dattatreya-jayanti (Drik attribution in the note and significance, a one-line no-source
observance), so there is no new pattern.

- The registry date stays Drik Panchang's (New Delhi) 2027-09-29. This site's own sunrise reckoning puts the Amavasya on
  2027-09-30 (the 2048 decision). **No school is chosen. Moving the date to Thursday is the owner's / `chief`'s product call
  (which reckoning the site follows) and is NOT made here.** It would also put the row on Navratri's day (2027-09-30) and
  move Gates 1 and 14 of the date checks.
- The astro-auditor ruled on `knowledge/*.md` alone (`data/` absent) and fixed the replacement copy; it is applied verbatim.

| field | old | new |
| --- | --- | --- |
| `note_en` | Last day of Pitru Paksha — shraddha for every ancestor, including those whose tithi is not known. | Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha. A tithi can begin partway through one civil day and end partway through the next; the day Drik Panchang lists and the day the tithi is running at sunrise can differ by one day. |
| `note_hi` | पितृ पक्ष का अन्तिम दिन — सभी पितरों का श्राद्ध, उनका भी जिनकी तिथि ज्ञात नहीं। | दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की अमावस्या तिथि। एक तिथि किसी नागरिक दिन के बीच में आरम्भ होकर अगले दिन के बीच में समाप्त हो सकती है; दृक पंचांग जिस दिन को सूचीबद्ध करता है और जिस दिन सूर्योदय के समय तिथि चल रही होती है, उनमें एक दिन का अन्तर हो सकता है। |
| `rule` | Ashwina Krishna Amavasya (purnimanta), closing Pitru Paksha | Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi) |
| `observance_window` | aparahna, Amavasya prevailing | Amavasya tithi, as listed by Drik Panchang (New Delhi) |
| `significance` | the Sarva Pitru / Bengal Mahalaya / Devi paragraph | what Amavasya is, that a tithi can span two civil days so the listed day and the sunrise day can differ by one, and that we cite no source for the ancestral rites |
| `observance` | tarpan, sesame, kusha, facing south, pind, crow, cow, dog, fire, a brahmana fed | We cite no source for how this day is observed, so this card does not say. |

`name_en`, `name_hi`, `dates` and `priority` are untouched. The window is deliberately not "sunrise, ...": Gate B of
`verify_lunar_observances.py` would then demand the sunrise tithi, which is Thursday in 2027.

## Rejected

1. **Move the 2027 date to Thursday.** The product call above; not an agent decision.
2. **Leave the copy.** It ships unsourced shraddha / tarpan / Bengal text to the panchang page, the festivals card, the email
   and the prompt.
3. **"Drik follows rule X".** Drik's own rule page returned 404, so the row says only what Drik prints.
4. **A shared "listed by Drik" helper.** Three rows, three different sentences: KISS, YAGNI.

## Still open

- Flags 3 (the `/festivals` year-blind shadow, `learn_article_for`) and 4 (the `navratri` row on 2027-09-30) of the 2048
  decision remain open; flags 1 and 2 are resolved here.
- Follow-ups not done: the `pitru-paksha` row's own copy (same unsourced class); `learn_registry.py` L2267 ("considered the
  most powerful Pitri offering day of the year"); `templates/learn/pitru-dosh.html` L78 (the same "most powerful" phrase).
- The Hindi note is the auditor's plain-language draft and is **unreviewed by a Hindi speaker**; no gate checks Hindi grammar.

## Evidence Block
- **corpus:** knowledge/vedic_reference.md L2782 (Amavasya-as-ancestral-rites "widely held but not in these books"); L2142 and L2144 (Table 3, Amavasya the 30th tithi); L2118-2121 (Krishna 16-30, waning); L2379-2388 (a tithi may span two civil days). Shraddha, tarpan, sesame, kusha, aparahna, Mahalaya, Sarva Pitru: 0 hits in knowledge/*.md. `data/` absent: no source books were present, so every absence is against `knowledge/*.md` only. Drik Panchang (New Delhi) year and month pages, read 2026-08-07 (the registry comment's own date).
- **tokens:** 0 LLM tokens added. `note_en` is read by `llm.py` on 3 dates a year: 97 -> 266 characters, 17 -> 49 words (89 / 15 as first shipped in #2087; 266 / 49 after #2093 added the listed-day / sunrise-day sentence, about +40 tokens on each of those 3 dates a year). 0 GCS, 0 new services.
- **repro:** `uv run pytest tests/test_festival_copy_2087.py tests/test_festival_copy_1779.py tests/test_festival_copy_1807.py tests/test_mahalaya_amavasya_2027_claims.py -q`; `uv run python scripts/verify_festivals.py`; `uv run python scripts/verify_lunar_observances.py`; `uv run python scripts/mutate_behaviour_suite.py --preflight-only`; `TestClient(app).get("/panchang/2027-09-29")` and grep for "Pitru Paksha".
- **thesis:** a visitor on 2026-10-10, 2027-09-29 or 2028-09-18 sees a festival box that says what Drik Panchang prints and nothing the corpus cannot back, and the owner can still decide which day the site follows.
- **metric:** 0 occurrences of shraddha / Pitru Paksha / ancestor on the three /panchang date pages (the old note carried all three phrases); the row's six text fields cut from 1,346 to 722 characters; 12 new mutation rows.
