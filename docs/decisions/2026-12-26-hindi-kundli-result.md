# The kundli result is in Hindi for Hindi readers, and readings lose the prompt's marks

- **Date:** 2026-12-26
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #2079 (no native reader has checked the
  site's Hindi yet), #129 and #131 (the same page).

## The owner's words

Offered: "Kundli result: sign and planet names and the yogas are in English, and stray marks like ** show in the text. Should I
fix both next?" The answer: "Yes, fix both".

## Where the marks came from, measured

One made-up birth on the live site, both languages. `chart.format_life_chapters_for_prompt` tags each life chapter `[PAST]`, `[NOW]`
or `[LATER]` so that the model picks the right tense, and the model copied the tags into the Life Stages text, in Hindi as
"[ LATER ]" and in English as "**[PAST] Age 0 to 10:**". The page shows plain text, so the markdown showed too. It was never a
Hindi fault: English readings had both.

## What changed

- **`llm.parse_natal_reading`** takes the tags and the markdown marks off when a reading is shown: the result page, a shared copy,
  the e-mail. The words are not touched, and the stored reading and its quality verdict are not either.
- **`kundli_hi.py`** holds the Hindi for the computed words: names, 25 yoga effects and their sources, 15 Manglik rules. `chart.py` keeps
  its English, which is also what the prompt reads. Each Hindi line says what the English line says and no more, the disclosures
  included. A sweep of 4,000 made-up charts fails the suite when a rule has no Hindi form.
- **`result.html`** and the dasha strip and chart drawings it includes say the rest in Hindi. English pages keep their markup.
- **The "For more, see our ... guide" line**, which the prompt gives the model in English, is put into Hindi when the reading is
  shown, and the link says that the article is in English.

## Rejected

- **Telling the model in `natal.txt` to leave the tags out.** The prompt is part of every natal cache key, so one changed line would
  throw away every stored reading, and it would still be a request the model may miss. No prompt changed: 0 tokens per call.
- **Cleaning the text before it is stored.** Readings are kept for good, so the ones already written would keep the marks.

## Not changed

- `/kundli` for a visitor with no saved chart is an English page, and so are the Cosmic Card picture and the e-mail's chart names.
