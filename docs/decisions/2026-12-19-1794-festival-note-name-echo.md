# Festival notes do not open with the festival's own name

- **Date:** 2026-12-19
- **PR / issue:** #1794 (remainder)

## Why, measured

`llm.py` (L974) builds the rashifal line "Today is {name} — {note}", and the emails and `/festivals` print `name_en` /
`name_hi` as a heading directly above the note. Four registry rows had a note that began with that name or its
qualifier, so the line said it twice: "Today is Gita Jayanti (Mokshada Ekadashi) — Gita Jayanti, listed on Mokshada
Ekadashi — the 11th tithi ...". The issue named three rows (maha-shivratri, gita-jayanti, dattatreya-jayanti); a
generic start-of-note check over all 40 rows x 2 languages found a fourth, **narak-chaturdashi** ("Choti Diwali —
..." under the name "Narak Chaturdashi (Choti Diwali)"), 8 hits in all. It was added beyond the issue's list because
the generic test below exists to forbid exactly this, and the alternative was a one-row exception in it.

The fix is deletion only: the leading name phrase and its dash or comma come off `note_en` and `note_hi`. The
Ekadashi / Purnima qualifier is not lost; it stays in `name_en` / `name_hi`. Dates, `rule`, `observance_window`,
`significance` and `observance` are untouched. Final strings:

| slug | note_en | note_hi |
|---|---|---|
| maha-shivratri | Kept as the night of Shiva. Many keep a fast, some an all-night vigil, and Om Namah Shivaya is chanted. | शिव की रात्रि के रूप में मनाई जाती है। कई लोग व्रत रखते हैं, कुछ रात भर जागरण करते हैं, और ॐ नमः शिवाय का जाप किया जाता है। |
| gita-jayanti | The 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day. | शुक्ल पक्ष की 11वीं तिथि, जैसा दृक पंचांग (नई दिल्ली) छापता है। |
| dattatreya-jayanti | The full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day. | शुक्ल पक्ष की 15वीं तिथि, पूर्ण चन्द्र; जैसा दृक पंचांग (नई दिल्ली) छापता है। |
| narak-chaturdashi | The pre-dawn oil bath, and one lamp facing south for Yama. Some years it falls on Diwali itself. | प्रातःकाल अभ्यंग स्नान और द्वार पर दक्षिणमुखी यम दीपक। कुछ वर्षों में यह दीपावली के दिन ही पड़ती है। |

## Astrology, and what is unreviewed

- **astro-auditor ruling (2026-12-19): approved, with one Hindi edit.** The reduction adds no claim. Tithi 11 is
  Ekadashi, tithi 15 is Purnima and tithis 1-15 are Shukla, the waxing fortnight (`knowledge/vedic_reference.md`
  Table 3 and the paksha definition, Rao, Lessons, Lesson 5). "As Drik Panchang (New Delhi) prints the day" is date
  provenance, not an astrological claim. The Dattatreya Hindi uses a comma and semicolon in place of the dash before
  "जैसा", which would have spliced an appositive.
- **The Hindi is an unreviewed draft**, as the 2026-12-14 record already says of the earlier wording. Every Hindi
  string is the old text minus the leading name phrase, so no new Devanagari was composed, but the gita and
  dattatreya Hindi are now noun phrases rather than sentences: grammatical, terse. No gate checks Hindi grammar.
  Shivratri Hindi was never reviewed either. A Hindi reader should look at all four.
- **Maha Shivratri's night of Shiva, fast, vigil and Om Namah Shivaya are not in `knowledge/*.md`.** They stay as
  labelled customs under the #1749 / #1764 rulings and are carried by `/learn/maha-shivratri-2027`; this change does
  not widen them.
- **`data/` was absent on the runner**, so every absence stated here (Shivratri, Gita, Dattatreya terms) is against
  `knowledge/*.md` only, not against the seven source books.

## Tokens

Measured with tiktoken `o200k_base`, a proxy for Groq's tokenizer; the "Today is {name} — " prefix is unchanged. No
new call and no prompt-template change, so the delta is only the note text on the day each festival is "today":

| row | note before -> after (tokens) | delta |
|---|---|---|
| maha-shivratri en / hi | 34 -> 29 / 49 -> 43 | -5 / -6 |
| gita-jayanti en / hi | 37 -> 24 / 40 -> 25 | -13 / -15 |
| dattatreya-jayanti en / hi | 40 -> 23 / 48 -> 29 | -17 / -19 |
| narak-chaturdashi en / hi | 30 -> 25 / 41 -> 35 | -5 / -6 |

The delta is negative everywhere (at most about -19 tokens per rashifal call on a festival day, against groq120's
8,000 TPM / 200,000 TPD), and gives back part of the +8 / +30 the #1879 rewrite added. The daily email is not
LLM-priced.

## Gate

`tests/test_festival_note_name_echo_1794.py` checks every row in both languages: a note must not begin with a whole
segment of its own name (split on "(" and "/"). It is red on exactly these 8 strings before the edit and green after,
and carries negative controls (Holi against Holika, हनुमान जयन्ती against हनुमान जी का, Choti Diwali, the गीता जयन्ती
slash form) so it cannot pass vacuously. Scope: the START of the note only; a mid-note repeat such as sharad-purnima's
Kojagari (#1817) is allowed, and spelling variants are not covered. There is **no allow-list**: a future note that
trips it is reworded. `scripts/mutations/2026_12_19_1794_festival_note_name_echo.py` restores each echo and must go
red. The #1879 pins moved with the edit: `_KEPT` / `_KEPT_HI` no longer require the qualifier in the note and check
`name_en` / `name_hi` instead, and the #1879 mutation rows were re-anchored on the new note strings.

## Rejected

- Compare only the first word or an 8-character prefix (the issue's repro): false positives (Holika / Holi) and it
  misses "Choti Diwali".
- "The name appears anywhere in the note": flags holi, pitru-paksha and sharad-purnima's deliberate Kojagari.
- De-duplicate at render time in `llm.py`: puts a heuristic on a hot path, fixes only the LLM line (the email and
  `/festivals` would still print it), and hides bad copy.
- Keep the qualifier in the note and drop it from the name: the name titles the card, the hub heading and the learn
  link, where the qualifier is useful.
- Rewrite the notes with new sentences: that adds claims, and #1879 removed exactly that.
