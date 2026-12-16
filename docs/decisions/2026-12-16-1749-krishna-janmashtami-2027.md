# /learn/krishna-janmashtami-2027 states one date, a source, a computed Ashtami window in words, the sunrise rule that gives Wednesday, one disclosed Tuesday-night sentence and one disclosed other-almanac sentence; it asserts no second date, no tradition, no rule that decides the festival, no custom, no lore and no hour

- **Date:** 2026-12-16
- **PR / issue:** #1749 (refs, never closes)
- **corpus:** Ashtami = the 8th tithi, and the 23rd in the waning fortnight, Rao Table 3 (`knowledge/vedic_reference.md` L2126-2143; Rao prints Rahu as its lord: not printable); tithi = 12 degrees of Moon-Sun longitude (L2106-2112); paksha, tithis 1-15 Shukla and 16-30 Krishna (L2118-2121); L1672 is a data pin only (the Rohini span; never printed); the day a tithi belongs to is the day it is running at sunrise, and a tithi can span two civil days (L2374-2389); amanta against purnimanta (L2406-2419). Janmashtami as a festival, nishita, smarta, Vaishnava as an almanac reckoning, Mathura, dahi handi and Rohini's tie to the festival are [UNSOURCED]: absent from `knowledge/*.md` (Vaishnava occurs there three times, in `remedies.md`, as a planet-pair deity class; Rohini 21 times, as nakshatra data only; Bhadrapada and Shravana as nakshatra names, not lunar months: different subjects, not bridged). `data/` was absent on the audit runner and on this one, so every absence is against `knowledge/*.md` only.

## Why, measured

`festival_registry` carries `krishna-janmashtami` with `dates[2027] = 2027-08-25`, `rule = "Bhadrapada Krishna Ashtami"`,
and `templates/learn/` had no page for it. Slice 18 of #1749, after Nag Panchami 2027 (slice 17, #1900). An Ashtami with
exactly one sunrise inside it that also runs through the night before.

**Cost.** 0 LLM tokens per call and per day (`llm_summary=""`, static template; the claims test renders it with the
storage and LLM entry points patched to raise). 0 GCS operations, nothing paid. `app.css` is not rebuilt: no new class.
Article count 95 -> 96; the og card carries `article_count` 96.

**The auditor's ruling (astro-auditor, 2026-12-16, binding, CLEAR-WITH-DISCLOSURE).** `chart._tithi_at`, New Delhi,
Lahiri, bisected: the Ashtami (index 22) begins Tuesday 2027-08-24 20:25:10 IST and ends Wednesday 2027-08-25 19:20:26
IST (Tuesday's sunset 18:52:08, Wednesday's 18:51:05: it begins 1 h 33 min after one and ends 29 min after the other, so
it covers all of Wednesday's daylight). The tithi at sunrise on Tuesday / Wednesday / Thursday is 21 / 22 / 23 (05:54:44 /
05:55:15 / 05:55:46): exactly one sunrise, Wednesday's, is inside it. Clock 00:00 Wednesday is 22 and 00:00 Thursday is 23;
the night midpoints (00:23:41 Wednesday, 00:23:25 Thursday) read 22 and 23, so the Ashtami is running through midnight on
the night that begins on Tuesday evening and has ended before midnight on the night that begins on Wednesday evening.
Noon and the start of madhyahna give Wednesday too; `adhik_maas.intercalary_months(2027) == ()` and `(2028) == ()`, so
there is no Adhika month fork. Drik Panchang was read as WebFetch SUMMARIES of its year calendar, twice, not as raw HTML:
"Krishna Janmashtami" against 25 August 2027, Wednesday, "Bhadrapada, Krishna Ashtami", no entry against 23, 24, 26 or
27 August. **Drik's dedicated Janmashtami page returned 404 on seven URLs**, so its own Ashtami times, its Nishita Puja
time, its Rohini times and any Smarta or Vaishnava text are unread, and no second date can be sourced. No clock time is
printed. Sentences S1-S9b (with S2b) and the closing callout are the auditor's, verbatim, each exactly once; S1, S7 and S8
stand alone in their own paragraphs, S7 with no leading connective and no reason word. The word `midnight` is S7's alone
(exactly twice); `Krishna` appears exactly once (S1).

**Things the architect and auditor flagged, handled in the open.**

1. *The registry label disagrees with its own dates (disclosed, not edited).* `festival_registry` says
   `observance_window = "nishita (midnight)"` and its `significance` says the festival "is fixed by the nishita window
   rather than by sunrise", but all three shipped dates equal the sunrise-rule day: 2026-09-04, 2027-08-25, 2028-08-13. A
   midpoint-of-night rule would give Tuesday 24 August in 2027 and no night at all in 2026 (the Ashtami ends 00:14:05 on 5
   September, six minutes before that night's 00:20:18 midpoint). The label is [UNSOURCED] (nishita: 0 hits in
   `knowledge/*.md`) and describes a rule the dates do not follow. It belongs to #1764 (the registry copy is unsourced);
   `festival_registry.py` is not edited and the page never repeats the label. S7 and S8 say instead what was measured: the
   Ashtami also runs through Tuesday night, this page uses the sunrise rule and no other, and another almanac may print a
   different day.
2. *No second date, no `ComputedSource`.* Unlike slice 17 there is ONE date, so `scripts/verify_learn_article_dates.py` is
   unchanged: `SOURCES["janmashtami"]` and `["krishna janmashtami"]` both resolve to the registry's 2027-08-25 and the page
   is strict by filename. The auditor forbids a Tuesday date outright (no source can be read, a computed date has nothing to
   be checked against, and Gate 3 would fail it); a source built to make a failing claim pass is the failure the Nag
   Panchami decision named. The Tuesday facts are weekday-only, with no month and no number, so no date regex reads them.
3. *Residual risk on S1.* If Drik's dedicated page prints Tuesday 24 August as a Smarta day, S1 remains a true statement
   of what Drik's year calendar prints and S5, S7 and S8 disclose the Tuesday overlap without naming a day; QA should
   re-read the year page and try the dedicated page, and the ruling is re-opened if a second printed date appears. A
   summary reading "No entry" on 24 August is not proof that Drik prints none there.
4. *Month names.* 25 August 2027 is amanta Shravana (`lunar_dates.nija_month(2027, "Shravana")` is 2027-08-03 to
   2027-08-31) and Drik prints the purnimanta name Bhadrapada against it: same fortnight, two names (S9b). The month
   order and the twelve names are not in the corpus, so the two names appear only as what Drik prints and what this site's
   calendar computes, never as a corpus-sourced fact; S9b carries no digit and no date.

**Deviations from the plan, stated.** (1) `seo_description` is shortened to 142 characters ("...the Ashtami of the waning
fortnight. How the date is reckoned.", the plan's "and which day it belongs to" dropped) so it sits inside the 50-160
decoded-character band `verify_seo_copy.py` checks with margin. (2) The widening of
`tests/test_ganesh_chaturthi_2027_claims.py` reached one test beyond the plan's five places (a sixth): besides the rendered-article
ban, `_check_banned` and the links test it also strips the new sentence by count in
`test_gc_no_school_region_story_or_benefit_is_on_the_page_or_in_the_registry_entry`, because that scan names Krishna too.
No test was renamed and no regex was loosened. (3) The page writes the apostrophe as `&rsquo;`, house style; the test pins
the sentences with the typographic apostrophe. (4) `JM_BAN` is written fresh from the auditor's FORBIDDEN list; `midnight`,
`Bhadrapada`, `Shravana`, `window`, `rite`, `story` and `minutes` are words the auditor's own sentences print, so they are
count-pinned instead of banned.

**Not asserted, recorded.** The Moon is in Rohini from Wednesday 12:28:16 to Thursday 11:42:41 (sidereal 40 degrees to 53
degrees 20 minutes, `vedic_reference.md` L1672): a data pin in the claims test, never printed, because its tie to the
festival is not in the corpus. The registry row's copy (`note_en`, `note_hi`, `significance`, `observance`: midnight
birth, fast, idol, bhajans, nishita, Rohini, smarta and Vaishnava lines, dahi-handi, makhan-mishri, panjiri, dhaniya) is
all [UNSOURCED] and is not reused; the claims test pins every sentence of all four fields absent from the page and the
registry entry, plus the words `makhan`, `dhaniya`, `panjiri`, `bhagavata`, `nishita`, `smarta` and `vaishnava`.

**Year-blind `/festivals` shadow, both halves pinned, and the card's copy.** `learn_article_for` matches by slug prefix
only. The card enters the 6-month window on 2027-02-01 (`window_end(2027-02-01) == 2027-08-31`) showing 2027-08-25 and
linking this page (correct); from 2028-02-01 to 2028-08-13 it shows 2028-08-13 and still links this 2027-only page. The
shared helper is untouched; the 2026 and 2028 dates are pinned on the row. Separately, the `/festivals` card panel renders
`note_en`, `significance` and `observance` directly above the "Read the full guide" link, so from 2027-02-01 a reader sees
that unsourced registry copy beside a link to a page that asserts none of it, and the card's "fixed by the nishita window
rather than by sunrise" contradicts S7 and S8's sunrise rule on its face. That is pre-existing and belongs to #1764; this
slice states it and does not touch the registry. The homepage "Coming up" strip renders only href, name and date, no
registry copy.

**Links.** Outbound exactly `/festivals`, `/panchang` and one dateless sentence to `/learn/raksha-bandhan-2027/` ("For an
earlier festival of the same year", the precedent phrase from the Raksha Bandhan page, so it adds no claim). Inbound: the
same phrase on the Ganesh Chaturthi 2027 page between its Raksha Bandhan and Diwali sentences, hosted there rather than on
Raksha Bandhan (three outbound sentences already; this keeps the RB page and its test unedited); `test_gc_*` widened to
strip it by count, and `related` renders outside `<article>`, a weaker edge. The page never links Ganesh in its body, so
it prints or implies no Ganesh date. `tests/test_learn_inbound_links.py` counts 96 (was 95).

**Hero.** Fifteen ticks round a dark disc, the eighth longer and gold (Ashtami is the eighth tithi of a fortnight); no
text, figure, face, flute, peacock, cradle, lotus, flame, moon, wave or coil.

**Rejected.** A second (Vaishnava, ISKCON or Smarta) date or a `ComputedSource` for Tuesday (no source readable, 0 corpus
hits); stating what decides the festival (nishita, Rohini, midnight birth: not in the corpus, the page states the measured
fact and the sunrise rule); correcting the registry's `observance_window` or `significance` here (#1764, would turn this
into a copy slice); a Janmashtami FAQ about the midnight puja; a Hindi page or `llm_summary` (would put an unaudited
paragraph into every chart prompt); a year-aware `learn_article_for` (a shared-helper change affecting every festival); a
shared ban-list module (a later slice could silently narrow it); hosting the inbound on Raksha Bandhan 2027 (diff size, not
correctness).

**Could not verify.** Drik Panchang's dedicated Janmashtami page (404 on seven URLs; the year calendar was read as
WebFetch summaries, not raw HTML, and "No entry" is not proof). Whether any almanac prints a second day for 2027 (S8 says
only that one that does not use the sunrise rule may). Drik's 2026 and 2028 dates, not re-read. Other cities (New Delhi
only; no place sentence). `data/` absent: the seven books.

## Evidence Block
- **corpus:** knowledge/vedic_reference.md L2106-2112 (12 degrees), L2118-2121 (paksha), L2126-2143 (Table 3, Ashtami the 8th and 23rd tithi), L1672 (Rohini span, data pin only), L2374-2389 (sunrise rule), L2406-2419 (amanta/purnimanta). Janmashtami, nishita, smarta, Vaishnava as a reckoning, Mathura, dahi handi and Rohini's festival tie: [UNSOURCED], 0 hits in knowledge/*.md; data/ absent.
- **tokens:** 0 measured. llm_summary="" keeps the slug out of chart.topic_summaries_for_chart; static template; the claims test renders it with the LLM and storage entry points patched to raise.
- **repro:** `uv run pytest tests/test_krishna_janmashtami_2027_claims.py tests/test_ganesh_chaturthi_2027_claims.py -q`; `uv run python scripts/verify_learn_article_dates.py` (PASS, no suppression, no source added); chart._tithi_at bisection: Ashtami Tue 2027-08-24 20:25:10 -> Wed 2027-08-25 19:20:26 IST, sunrise tithi Tue/Wed/Thu 21/22/23, 00:00 Wed 22, 00:00 Thu 23.
- **thesis:** a reader searching "Krishna Janmashtami 2027" gets one Drik-attributed date, the sunrise rule that gives it, the Tuesday-night overlap in measured words, and nothing the corpus lacks.
- **metric:** 1 of 1 festival pages added (96 articles, was 95); 0 clock times, 1 August date (25).
