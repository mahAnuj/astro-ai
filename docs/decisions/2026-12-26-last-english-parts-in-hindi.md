# The last English parts a Hindi reader met are in Hindi

- **Date:** 2026-12-26
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #2079 (no native reader has checked the
  site's Hindi yet).

## The owner's words

Told: "A few smaller things are still in English, like planet names on the daily Hindi rashi pages and the sign-in pop-up", from a
report that listed four parts. The answer: "Fix the smaller ones".

## What changed

- **Daily sign pages and the opened card.** The nine planet names and the day's colour. They are put in when the page is shown, from
  `i18n.planet_name` and the new `i18n.day_colour_name`, so a reading that is already stored needs no new one. The card's other
  labels ("Today", the sign's name, "Open full page", "Share") were English too and are done with it. No prompt changed: 0 tokens.
- **`/kundli` before a chart is saved.** The form and the questions are in `kundli_landing.html` in both languages; the long text
  below is `hi/_kundli_landing_body.html`. The address, its canonical and what a visitor without a cookie gets are unchanged:
  `/kundli` is not a published Hindi address (`hindi_pages.HINDI_PUBLISHED`), and this does not make it one.
- **The sign-in and install boxes.** Words only. The Google button gets `data-locale="hi"`, the setting for the language of its text.
  Its text is "Google के साथ जारी रखें" ("Continue with Google"): Google writes these words, and its Hindi for "Sign in with
  Google" is "जिनमें Google से साइन इन किया गया है" ("in which Google was used to sign in"), seen on the live site after the first
  version. Google's own preview (its "Generate HTML code" page) shows the same two texts.
- **The home page's tab title**, for a reader whose language is Hindi. A search engine sends no cookie and still reads the
  English title.

English pages were rendered from the old and the new templates and compared: no difference apart from blank lines.

## Where the Hindi says less than the English, on purpose

The English is unchanged here. Each of these is a line that Hindi should not repeat as it stands:

| English | Why not repeated | Hindi |
| --- | --- | --- |
| Sign-in box: "Save unlimited charts" | an account holds 10 (`session.MAX_CHARTS`) | up to 10 charts |
| `/kundli`: born on 15 April, "sidereal Sun in Pisces" | the Sun enters sidereal Aries on 13 or 14 April, so on 15 April it is in Aries | 5 April, checked by a test |
| `/kundli`: "Every classical rule cited in your reading is sourced from BPHS, Phaladeepika, Jataka Parijata, or another canonical text" | the result page cites a modern textbook for the yogas and marks some Manglik rules as unsourced | the source is printed beside each yoga and Manglik rule, and a missing source or a disagreement is said |
| `/kundli`: "even 5 minutes changes the Lagna" | the Lagna changes sign about every two hours | 5 minutes can change it |
| Install box: "works offline" | the service worker keeps pages already opened | pages already seen open without internet |

## Rejected

- **A second page template for Hindi.** The form would then exist twice, and the two would drift.
- **A `/hi/kundli` address.** A new address for search engines is a separate decision (#124), and it was not asked for.
