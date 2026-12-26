# The home page, the footer, the bottom bar and the birth form are in Hindi for Hindi readers

- **Date:** 2026-12-26
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #124 (the /hi pages), #195 (the form button on
  the first screen), #2079 (no native reader has checked the site's Hindi yet).

## The owner's words

Offered: "Hindi readers also see the home page's headline and birth form in English, along with the footer and the phone's bottom bar.
Should I put all of those into Hindi next?" The answer: "Yes, fix the Hindi pages".

## What changed

- **The home page**, all of it below the header: headline, birth form with its hints and button, the saved-charts list, the cards, the
  Gita band, the email band. The cards were not named in the offer. They are the same kind of fixed text on the same page.
- **The footer and the phone's bottom bar**, on every page read in Hindi. Their Rashifal links open `/hi/rashifal`. Before, the bar's
  Rashifal tab took a Hindi reader to the English page, and no tab was marked current on the Hindi pages.
- **The names in the panchang strip** (weekday, tithi, nakshatra, sign), the first line of the home page and of every Rashifal page.
- **The birth form's own errors**: `ChartError` now says which failure it was (`kind`), and `/reading` and `/kundli` say it in Hindi.
- **Letter-spacing is off on Hindi pages.** It cuts the line that Devanagari hangs from.
- **On a laptop screen under 700px tall** the space above the Hindi form is smaller, because the form is 8% larger in Hindi and its
  button was cut. On a phone the button ends where it did (545px of 667).

English pages render the same markup as before, apart from one CSS rule for `html[lang="hi"]` and one class name with no English rule.

## Where the words live

In the templates, as `{% if lang == 'hi' %}...{% else %}...{% endif %}`, the pattern the sign-up and feedback boxes use. The English stays
byte for byte where the mutation rows and the wording tests look for it. `tests/test_hindi_shared_parts.py` reads the rendered page and
fails on any English word left in these parts.

## Not changed

- **`/` is still not a published Hindi address** (`hindi_pages.py`). A Hindi home page is what a reader sees after choosing Hindi.
- Its `<title>` and description stay English: search engines read this address in English.
- The sign-in and install pop-ups, and the pages behind most links (Learn articles, Panchang, Matching), are still English.
- The Gita line is a plain Hindi rendering of the verse beside it, not of the English paraphrase.
