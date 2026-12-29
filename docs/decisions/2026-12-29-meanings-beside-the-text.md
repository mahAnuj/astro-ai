# A word's meaning stands beside the line that uses it, and the author's text is never edited

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 3 of 8). No issue: the owner asked in chat.

## Why, measured

The idea the owner approved ("Mool and Tika", 2026-12-29: *"Looks good, implement it"*) is the old manuscript page: the main text large,
its explanation in the margin. Seven rival sites were read before the design; none explained a term beside the line that used it.

## What was built

- `src/astro_ai/meanings.py`: 41 words (lagna, karaka, tithi, amanta ...), each with one short sentence in English and in Hindi and the
  knowledge file that uses the word that way. A meaning says what the word means. It never predicts, advises or states a rule as true.
- `beside(html)` adds up to seven notes to an article, each right after the block that first uses the word. From 1024px they stand in a
  margin on the right (CSS grid, no script); on a phone each follows its paragraph. Nothing to press. A reader who chose Hindi gets the
  meaning in Hindi, though the article is in English (added in step 4: step 3's review found the Hindi sentences written but never shown).
- **The author's text is never edited.** Notes go between blocks. A test takes the notes out of every article and compares what is left
  letter for letter.
- A note is left out where it would be noise: in headings and verses, where the article explains the word itself, on the page that is
  about the word, and within three blocks of another note.
- **Dated festival pages get a list after the text instead.** Their tests hold each page to exactly its own sentences, because a stray
  phrase there can read as a claim about a region or a school. Those guards are right, so the page adapts and not the test.
- The 120 article pictures moved to the new colours by one mapping (dark red to indigo, warm cream to the light wash, brown to ink).
  Each shape is untouched; the festival bars still measure to scale.

## Rejected

- A dotted underline to tap for a meaning: it changes the author's sentence, hides the answer behind a tap, and most readers never tap.
- One glossary page: the reader has to leave the line to understand it.
- Asking a language model for the notes per article: 41 fixed sentences cost nothing and can be checked once.
