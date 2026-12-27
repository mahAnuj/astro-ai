# Panchang and Kundli Matching are in Hindi, and two wrong English lines are right

- **Date:** 2026-12-27
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #2079 (no native reader has checked the
  site's Hindi yet).

## The owner's words

Told: Panchang and Kundli Matching are still mostly English; the English `/kundli` puts the Sun in Pisces for a 15 April birth; the
sign-in box promises unlimited saved charts. The answer: "Do all three".

## What changed

- **Two English lines.** `/kundli`: 5 April in place of 15 April (the Sun enters sidereal Aries on 13 or 14 April; a test computes
  5 April over a century). Sign-in box: "Save up to 10 charts" (`session.MAX_CHARTS`). No other English page changed.
- **`/panchang`** and its dated pages: cards, notes, Choghadiya, festivals, the sentence under the heading, the city form, and the
  refusals for a wrong city or date. The long text is `templates/hi/_panchang_body.html`.
- **`/matching`**: the form, the page a wrong place gives, and the whole result. The long text is `templates/hi/_matching_body.html`.
- **Computed words** are put into Hindi when the page is shown, by `panchang_hi.py` and `matching_hi.py`, as `kundli_hi.py` does.
  `chart.py`, `muhurat.py` and `matching.py` keep writing English, because the same strings go into prompts. No prompt changed: 0
  tokens, and no cached reading is lost.
- **A matching reading** is shown without markdown marks in both languages (`parse_natal_reading`, as `/kundli` does since #2280).

- **The written reading's terms** (a second PR the same day): on the live page the model had left "Bhakoot dosha", "Nadi dosha" and
  "Manglik" in English letters inside a Hindi reading. `matching_hi.reading_text` puts a fixed list of terms into Hindi when the
  reading is shown, so cached readings are covered too. Words that are also people's names (Guna, Tara) are not on the list.

A matching note is built from sentences. `matching_hi.match_text` replaces it sentence by sentence, and if one is not known the whole
note stays in English: half a note would hide what the other half says. A test runs every note the rules can write.

English pages were rendered from the old and the new templates with the same stand-in data (153 renders) and compared: no difference.

## Where the Hindi differs from the English, on purpose

The English is unchanged here. Each of these is a line that Hindi should not repeat as it stands:

| English | Why not repeated | Hindi |
| --- | --- | --- |
| `/panchang`: Udveg is neutral (twice in the text) | the table on the same page marks it "Avoid" (`muhurat._CHOGHADIYA_AUSPICIOUSNESS`) | with Rog and Kaal, to avoid |
| `/matching`: Nadi "cancellations Bhagya applies": different padas, or same rashi with different nakshatras | neither gives points back since #170, and the second is not applied at all | same nakshatra with a different pada-level nadi is reported as slight; the score does not change |
| `/matching`: two Bhakoot cancellations | `_bhakoot_dosha` checks four | all four, and that a cancellation adds no points |
| `/matching`: Tara position 8 "per BPHS", "most free tools mark it neutral" | BPHS is not held; the second part has no source | the rule as the held text gives it: 3, 5 and 7 are unfavourable |
| `/matching`: yoni "friend/enemy pairings" | only the enemy pairs are scored | enemy pairs |
| `/matching`: Deva-Rakshasa is the most difficult gana pair | Manushya-Rakshasa scores 0 as well | Rakshasa with Deva or Manushya |
| `/matching`: "we cross-link to Manglik Check and Sade Sati Check from the results page" | the results page has no such links | "see these two as well" |

## Rejected

- **Translating with the model.** It would cost tokens on every page and could say something the rules do not.
- **A second template per page for Hindi.** The form and the values would exist twice and drift apart.
- **`/hi/panchang` and `/hi/matching` addresses.** A new address for search engines is a separate decision (#124), not asked for.
