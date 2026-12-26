# A reader who opens a Hindi page stays in Hindi

- **Date:** 2026-12-26
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #124 (the /hi pages).

## The owner's words

Offered: "Visitors from Google: someone who lands on a Hindi page gets the English home page next. Should I fix both next?" The
answer: "Yes, fix both".

## What changed

The four Hindi pages (`/hi/rashifal`, the twelve sign pages, `/hi/rashifal/2027` and its planets page) store Hindi in the
`__session` cookie when the reader has no language stored. Every other page already reads the language from that cookie.

- **Picking a language in the menu still wins.** A stored language is never overwritten, so a reader who picked English and
  opens a Hindi link sees that one page in Hindi and stays in English after it.
- **A saved chart does not count as a choice of English.** The chart form never asked for a language, and a Hindi reader who got
  the English home page made their chart there. They get Hindi after their next Hindi page.
- **Search engines see no change.** They keep no cookies, so each address answers in its own language with its own canonical.
- **English visitors see no change.** No English page writes a language, and `?lang=hi` still covers only the page it opens.
- **Caches.** The answer that writes the cookie is no-store. No page of ours is publicly cacheable, and the service worker keeps
  no HTML. `tests/test_hindi_stays_on.py` holds both.
- **The privacy page** names this among the things that save to the cookie. The 365 days and the rest of that line are as before.

## Rejected

- **Adding `?lang=hi` to the links on Hindi pages.** Every template would have to remember it, and the published pages redirect it.
- **A second cookie.** Firebase Hosting passes on only the one named `__session`.
