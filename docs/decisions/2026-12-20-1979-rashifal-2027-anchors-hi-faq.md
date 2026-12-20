# The yearly hubs get one anchor per Moon sign (English headings, Hindi table rows), a Hindi FAQ that is a strict subset of the English one, and the daily sign pages link their own sign's anchor

- **Date:** 2026-12-20
- **PR / issue:** #1979 (slice 4: items 1 and 3 of the issue; item 2, the title and heading rewrite, is held and untouched)

## Why, measured

`/learn/rashifal-2027/` and `/hi/learn/rashifal-2027/` are one page for twelve audiences: a reader with one Moon sign scrolls
past eleven others, and a daily sign page (`/rashifal/aries`) had no way into its own sign's 2027 section. `measurements/`
(analyst 2026-12-20, section 4.4): `rashifal` queries had about 1,769 impressions at positions 24.8 to 47.0 in
2026-11-19..12-16, and the hub had 0 impressions, so the page is indexed and unread. The metric is clicks and impressions on
`/learn/rashifal-2027*` from 2027-01-31 (the 12-19 comment). No rank effect is claimed here; anchors do not change the indexed URL.

**What changed.**

- English hub: each of the twelve `<h3>` carries `id="<slug>"` and `class="scroll-mt-20"` (the sticky nav is 57-65px). One
  jump list (`<nav>` holding one `<p>` of twelve links) sits after the two callouts and before the first `<h2>`.
  **No heading, `<title>`, `seo_title` or registry string changed**: `tests/test_rashifal_2027_anchors_1979.py` holds typed copies
  of the seven `<h2>`, the twelve `<h3>` and the three registry strings, so the #1072-#1075 pattern (a heading "tidied" in the
  same commit as a structural change) is red.
- Hindi hub: each of the twelve table rows carries `id="<slug>"` and `scroll-mt-20`. **No Hindi jump list and no per-sign Hindi
  sections**: the Hindi hub is a twelve-row table that is already the first thing on the page, so a jump list adds nothing, and
  per-sign sections would be a Hindi copy of prose that has no native reader (#2007) while the life-area blocks stay open on #1978.
- Hindi FAQ, three entries, with a `FAQPage` JSON-LD block, from one `{% set hi_faqs %}` looped for both the visible accordion and
  the JSON-LD, as `learn_article_base.html` loops `article.faqs`. `dateModified` on the Hindi `Article` block moved to 2026-12-20.
- `rashifal_single.html`: one link in the bottom action row, `/learn/rashifal-2027/#<slug>` or `/hi/learn/rashifal-2027/#<slug>`
  by `lang`, new i18n key `rashifal_single_year_link` in both languages. The alias URL `/rashifal/mesha` links `#aries`.

**Slug choice.** The canonical English slug (`aries` ... `pisces`), not `mesha`. It is `rashi_slug` already (no table in the
template), it equals the `/rashifal/<slug>` URL and the `/rashifal#aries` precedent in `result.html`, and one set of twelve ids
serves both languages. Rejected: `mesha` ids (a second vocabulary for one link).

**The Hindi FAQ is a subset, not a translation.** Q1 (who is in Sade Sati) is the page's own glance sentences, character for
character, plus a "counted from the Moon sign, not the Sun sign" sentence and the page's own "3 June and 20 October decide who is
in it" sentence. Q2 (which Moon sign am I) reuses the wording of the "find your Moon sign first" callout. Q3 (where are Rahu and
Ketu) keeps **only** the two signs, Capricorn and Cancer, and "true node". **Dropped from the English Q3 and left English-only:**
"25 November 2026", "24 May 2028" and the "5 December 2026 (mean node)" sentence. The Hindi tests have no oracle for node-ingress
dates, and a Hindi date sentence with no oracle is the unpinned claim this page must not carry. So this slice does not claim full
parity with the English FAQ; `test_hindi_faq_is_a_subset_of_the_english_faq` asserts the three omissions stay omissions.
The Hindi question phrases, the FAQ heading, the "counted from the Moon sign" sentence and two frames have no i18n precedent and
are in `UNREVIEWED` in `tests/test_rashifal_2027_hi_claims.py`: the same "needs a native reader" caveat as the table (#2007).
The astrological content is unchanged; no claim is added that the English FAQ and the Hindi body did not already make.

**The link opts out of htmx boosting** (`hx-boost="false"`; `<body hx-boost="true">`). Whether htmx 2.0.4 scrolls a boosted
navigation to a cross-page fragment was not determined offline, so the link does a full browser navigation and native fragment
scroll. Cost: one full load of a static article (no LLM, no GCS).

**Duplicate sentence, and the test that had to change.** The Hindi FAQ repeats the Sade Sati glance sentence that is also in the
body. Two things followed. The 1926 mutation row that breaks that sentence anchored on it twice, so its anchor now ends with the
words that follow it in the body. And `test_the_hindi_page_pins_who_is_in_sade_sati_in_one_sentence` read all of `<main>`, so the
FAQ copy would have vouched for a broken body copy; it now reads the article only (the row is red again, measured).

**Tokens and cost.** 0 per request, 0 per day: static HTML, no Groq call, no GCS read, no ephemeris call at runtime. +1 anchor per
daily sign page. `app.css` unchanged (every class used is already in it; `verify_css_build.py` is the proof).

**Rejected.** A wrapper `<a id>` or `<span id>` before each `<h3>` (smaller test diff, but an empty element as a link target and
invisible to heading tooling; the cost taken instead is four pinned `<h3>` regexes edited to the new tag shape). A `<ul>` jump list
(forces `list-none` overrides, risks an `app.css` rebuild). Extracting a `_faq_section.html` from `learn_article_base.html`
(touches a base 77 articles share, for one caller). Putting the Hindi FAQ in the registry (the Hindi hub is not a registry
article, and `faqs` there would also render Hindi on the English page). Relying on htmx boosted-anchor scrolling.

corpus: src/astro_ai/knowledge/vedic_reference.md section 2 (Sade Sati: Saturn through the 12th, 1st and 2nd from the Moon; counted from the Moon sign)
corpus: src/astro_ai/knowledge/vedic_reference.md section 2A (Raman Ch. XII Gochara: houses counted from the Janma Rasi)

The `data/` books were not consulted by the architect or the engineer, and no absence claim is made about any book: the Hindi FAQ adds
no claim the English FAQ and the Hindi body do not already make.

**Left open on #1979.** Item 2 (title and heading text), a native reader for the Hindi hub (#2007), and Hindi node-ingress dates.
