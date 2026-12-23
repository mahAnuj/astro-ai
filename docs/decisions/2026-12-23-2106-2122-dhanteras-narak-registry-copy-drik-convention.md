# The dhanteras and narak-chaturdashi registry rows say what Drik prints and cite no custom, legend or reckoning

- **Date:** 2026-12-23
- **PR / issue:** #2106 (dhanteras) and #2122 (narak-chaturdashi); flag 1 of docs/decisions/2026-12-23-2048-dhanteras-2027.md and of docs/decisions/2026-12-23-2048-narak-chaturdashi-2027.md; follows #2087 (mahalaya-amavasya, the same shape) and #1879

## Why, measured

Both rows in `festival_registry.py` carried copy that no held source supports, and it ships to four places: `/panchang/<date>`
(`note_en`, the festival box), `/festivals` (`significance`, `observance`, the window), the daily email and the rashifal prompt
(`note_en` / `note_hi`, read by `llm.py` as "Today is {name} - {note}").

The corpus (`knowledge/*.md`, 11 files; `data/` absent, so no source books were present and every absence is against
`knowledge/*.md` only) holds 0 hits for pradosh, arunodaya, Dhanvantari, yama deepam, abhyanga, ubtan, apamarga, Narakasura,
Satyabhama, Kali Chaudas or Roop Chaudas. The only sourced rule is the sunrise rule, `vedic_reference.md` L2374-2386. The old
copy asserted all of those, plus two reckoning claims the corpus cannot back: that pradosh "rather than sunrise places"
Dhanteras (and "that is the rule working correctly, not a slip"), and that Narak Chaturdashi is "fixed by the Chaturdashi
prevailing before dawn rather than at sunrise" (with a registry window "pre-dawn, Chaturdashi prevailing"). The code comments
above both rows repeated those claims; they are rewritten here too.

## What was decided

Keep the dates. Declare the convention. Drop every claim no held source carries. Same shape as #2087 and #1879; no new pattern.
The astro-auditor ruled on `knowledge/*.md` alone and fixed the replacement copy; it is applied verbatim.

- **The registry dates stay Drik Panchang's (New Delhi).** Measured against this site's own sunrise reckoning: narak-chaturdashi
  agrees on all three years (2026-11-08, 2027-10-28, 2028-10-17). **dhanteras agrees only in 2027.** Its 2026 (2026-11-06) and
  2028 (2028-10-15) dates sit one day before the sunrise-Trayodashi day (2026-11-07, 2028-10-16), because Drik places them by a
  rule this site cannot source. **The row attributes the dates to Drik only and never claims the site derived them. Moving them is
  a product call for `chief` / the owner (which reckoning the site follows) and is NOT made here.**
- The windows are deliberately not "sunrise, ...": Gate B of `verify_lunar_observances.py` would then demand the sunrise tithi,
  which is the day after for Dhanteras 2026 and 2028.

| field | dhanteras old | dhanteras new |
| --- | --- | --- |
| `note_en` | First day of the Diwali sequence — Dhanvantari's day. Buy metal, light the yama deepam, and do Kubera-Lakshmi puja at pradosh. | Listed by Drik Panchang (New Delhi): the Trayodashi (13th) tithi of the Krishna paksha. |
| `note_hi` | दीपावली पर्व का प्रथम दिन — धन्वन्तरि जयन्ती। धातु खरीदें, यम दीपक जलाएँ, प्रदोष काल में कुबेर-लक्ष्मी पूजन करें। | दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की त्रयोदशी तिथि। |
| `rule` | Kartika Krishna Trayodashi (purnimanta) | Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi) |
| `observance_window` | pradosh (dusk) | Trayodashi tithi, as listed by Drik Panchang (New Delhi) |
| `significance` | Dhanvantari Jayanti, the churning of the ocean, Ayurveda, "pradosh ... the rule working correctly" | what Trayodashi is (13th tithi, 28th of the lunar month), that the listed day and the sunrise day can differ by one, and that we cite no source for the customs |
| `observance` | buying metal, Lakshmi and Kubera at pradosh, thirteen diyas, a yama deepam facing south | We cite no source for how this day is observed, so this card does not say. |

| field | narak-chaturdashi old | narak-chaturdashi new |
| --- | --- | --- |
| `note_en` | The pre-dawn oil bath, and one lamp facing south for Yama. Some years it falls on Diwali itself. | Listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before Amavasya. |
| `note_hi` | प्रातःकाल अभ्यंग स्नान और द्वार पर दक्षिणमुखी यम दीपक। कुछ वर्षों में यह दीपावली के दिन ही पड़ती है। | दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले। |
| `rule` | Kartika Krishna Chaturdashi (purnimanta) | Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi) |
| `observance_window` | pre-dawn, Chaturdashi prevailing | Chaturdashi tithi, as listed by Drik Panchang (New Delhi) |
| `significance` | Krishna and Satyabhama and Narakasura, "fixed by the Chaturdashi prevailing before dawn", Kali Chaudas, Roop Chaudas | what Chaturdashi is (14th tithi, 29th of the lunar month, the day before Amavasya), the listed-day versus sunrise-day sentence, and the no-source line |
| `observance` | the abhyanga snan, an oil massage and ubtan, a bath rated with the Ganga, apamarga leaves, the Yama deepak facing south | We cite no source for how this day is observed, so this card does not say. |

`name_en`, `name_hi`, `dates` and `priority` are untouched. The comment `verify_festivals.py` prints for the two Diwali / Narak
collision dates ("pre-dawn Chaturdashi and pradosh Amavasya on one Gregorian day") is reworded to "Drik lists the Chaturdashi and
the Amavasya on one Gregorian day"; its dates and verdict are unchanged.

## Rejected

1. **Move Dhanteras 2026 and 2028 to the sunrise day.** The product call above; not an agent decision.
2. **Keep the customs "as tradition".** "By tradition" is still a claim; the corpus has no source for any of it, and #2087 already
   decided that a card that cannot source a custom says so.
3. **A shared "listed by Drik" helper for the three rows.** Three rows, three different sentences: KISS, YAGNI.
4. **"Drik follows rule X".** Drik's own rule page returned 404 under #2087, so the rows say only what Drik prints.

## Still open

- `templates/learn/diwali-muhurat-2026.html` and `learn_registry.py` (~L3201-3213) assert a "Pradosh Kaal buying window", metal,
  Lakshmi puja and Naraka cleansing: a separate unsourced class, on pages this change does not edit.
- The `rishi-panchami` registry row's observance (apamarga, a ritual bath, Sapta Rishi puja) is the same unsourced-rite class (found in QA of this PR, 2026-12-23), not touched here.
- The `diwali` registry row's own copy (Lakshmi Puja at pradosh, Rama's return, account books) is the same class, not touched here.
- The Hindi notes are the auditor's plain-language draft and are **unreviewed by a Hindi speaker**; no gate checks Hindi grammar
  (cross-reference #2079 and #2007).

## Evidence Block
- **corpus:** knowledge/vedic_reference.md L2374-2386 (the sunrise rule; a tithi may span two civil days); L2141 and L2142 (Table 3, Trayodasi 13th/28th, Chaturdasi 14th/29th); L2118-2121 (Krishna 16-30, waning). Pradosh, arunodaya, Dhanvantari, yama deepam, abhyanga, ubtan, apamarga, Narakasura, Satyabhama, Kali Chaudas, Roop Chaudas: 0 hits in knowledge/*.md. `data/` absent: no source books were present, so every absence is against `knowledge/*.md` only. Drik Panchang (New Delhi) year and month pages, read 2026-08-07 (the registry comment's own date).
- **tokens:** 0 LLM calls added; about zero tokens. `note_en` is read by `llm.py` on 3 dates a year per row: dhanteras 126 -> 87 characters (21 -> 14 words, about -10 tokens), narak-chaturdashi 96 -> 113 characters (18 -> 18 words, about +4 tokens). 0 GCS, 0 new services.
- **repro:** `uv run pytest tests/test_festival_copy_2122.py tests/test_festival_copy_1779.py tests/test_festival_copy_1807.py tests/test_festival_note_name_echo_1794.py tests/test_dhanteras_2027_claims.py tests/test_narak_chaturdashi_2027_claims.py tests/test_diwali_2027_claims.py tests/test_festival_copy_2087.py -q`; `uv run python scripts/verify_festivals.py`; `uv run python scripts/verify_lunar_observances.py`; `uv run python scripts/verify_learn_article_dates.py`; `uv run python scripts/mutate_behaviour_suite.py --preflight-only`; `TestClient(app).get("/panchang/2027-10-27")` and `/panchang/2027-10-28` and grep for "Dhanvantari", "oil bath", "yama".
- **thesis:** a visitor on any of the six dates sees a festival box that says what Drik Panchang prints and nothing the corpus cannot back, and the owner can still decide which day the site follows.
- **metric:** 0 occurrences of the old customs and legends on the six /panchang date pages; the two rows' six text fields cut from 1,544 to 688 characters (dhanteras) and from 1,401 to 767 (narak-chaturdashi); 19 new mutation rows.
