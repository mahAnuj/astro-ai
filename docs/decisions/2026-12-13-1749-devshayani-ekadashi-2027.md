# /learn/devshayani-ekadashi-2027 states one date, a source, an Ekadashi window in words with no clock time, which day the Ekadashi belongs to, Devuthani's date and one sentence on Chaturmas, asserts no story, school, benefit or prohibition, and gives no time window

- **Date:** 2026-12-13
- **PR / issue:** #1749 (refs, never closes)
- **corpus:** Ekadashi = the 11th tithi of the waxing (Shukla) fortnight, Rao Table 3 (`knowledge/vedic_reference.md` L2139, Rao spells it "Ekadasi"; Dwadashi is L2140) and the paksha rule (L2118-2121); a tithi is a period in which the Moon-Sun longitude difference changes by exactly 12 degrees, section 29.1 (L2106-2112); the day a tithi belongs to is the day it is running at sunrise, and a tithi can span two civil days, section 29.6 (L2374-2389); purnimanta against amanta (L2406-2419). The festival, the pause and Chaturmas as a rule are NOT in the corpus: `vedic_reference.md` L2678, L2754 and L3111 record that `chaturmas`, `four months`, Devshayani and Devuthani are 0 hits in the four books searched (Chaturmas "CONTESTED", the Muhurat Finder blocker "UNSOURCED"), and `grahas.md` L674 only lists it as a finder input. `data/` was absent on the audit runner and on this one, so every absence is against `knowledge/*.md` (and that recorded four-book search) only, not against the seven books.

## Why, measured

`festival_registry` carries `devshayani-ekadashi` with `dates[2027] = 2027-07-14` and `rule = "Ashadha Shukla
Ekadashi"`, and `templates/learn/` had no page for it. `festival_registry.learn_article_for` links an article by
slug prefix (`devshayani-ekadashi-`), so the new slug `devshayani-ekadashi-2027` is linked from the `/festivals`
card with no code change. The page is item (a) of #1749 only (one article); indexing and lead time are item (b).
Slice 10, after Ugadi, Holi, Ram Navami, Hanuman Jayanti, Akshaya Tritiya, Vat Savitri Vrat and Ganga Dussehra.

**Cost.** 0 LLM tokens per call and per day: `llm_summary=""` keeps the slug out of `topic_summaries_for_chart`, the
page is a static template, and the claims test renders it with the storage and LLM entry points patched to raise.

**The auditor's ruling (astro-auditor, 2026-12-13, binding).** The date is Wednesday 14 July 2027, Ashadha Shukla
Ekadashi (Drik Panchang, New Delhi); one sunrise only, so no Smarta/Vaishnava fork is named; amanta equals
purnimanta for a Shukla fortnight, so Ganga's convention sentence is reused with the month name changed; Devuthani
Ekadashi (Kartika Shukla Ekadashi, Drik spells it "Devutthana") is printable as a date only, 10 November 2027; the
Chaturmas section is one sentence reusing `vivah-muhurat-2027.html` section 4.

**Computed window (chart._tithi_at, New Delhi, 0-based Shukla index 9 Dashami, 10 Ekadashi, 11 Dwadashi), bisected
2026-12-13 to under a second.** The start is Tuesday 2027-07-13 12:09:15 IST and the end is Wednesday 2027-07-14
13:10:37 IST. Both are inside the ruling's brackets (start in 12:00-12:30 on the Tuesday, end in 13:00-13:30 on the
Wednesday), checked before anything was written. Sunrises: Tuesday 05:31:51, Wednesday 05:32:21, Thursday 05:32:51;
tithi at sunrise 9 / 10 / 11; at 12:00 IST 9 / 10 / 11; at 00:00 on Tuesday / Wednesday / Thursday 9 / 10 / 11. The
Ekadashi began after Tuesday's sunrise, is running at Wednesday's and had ended before Thursday's, so Wednesday is
the only day it is running at sunrise (not kshaya, not viddha); Dwadashi is running at Thursday's sunrise.
`adhik_maas.intercalary_months(2027)` is `()` and `lunar_dates.shukla_tithi_date(2027, "Ashadha", 11)` is
2027-07-14. Drik lists 14 July only (read 2026-12-13); no Drik clock times were read, so the page says "computed
here, not taken from Drik Panchang" and does not claim a gap size.

**Why no clock time, no parana window and no '13 July' is printed.** A clock time the page cannot source from Drik
invites a mismatch the "may differ" sentence has to absorb, and the ruling prints none: the words are "just after
noon on Tuesday" and "early afternoon on Wednesday, about an hour after noon", pinned by the inequalities above in
the claims test, which also asserts no `\d:\d\d`, no `N am` or `N pm`, and no `13 July` anywhere on the page, in the
template or in the registry entry. A parana window is a time-of-day rule for breaking a fast and is not in the
corpus; `parana` and `fast\b` are banned carry-overs and the page says neither. The ruling's phrase "about an hour
after midday" is written "about an hour after noon" here: `midday` is a carried-over ban (madhyahna is not in the
corpus) and the ban was kept rather than stripped; the two words say the same thing.

**Devuthani Ekadashi.** Registry `devuthani-ekadashi` 2027-11-10 (Kartika Shukla Ekadashi);
`lunar_dates.shukla_tithi_date(2027, "Kartika", 11)` agrees. By this site's ephemeris its Ekadashi spans Tuesday 9
November (07:35 IST) to Wednesday 10 November (09:11 IST), tithi at sunrise 9 / 10 / 11 on the Tuesday, Wednesday
and Thursday; that is pinned in the test as data and NOT printed. The page prints the date in one sentence, with a
digit date the strict date gate attributes to the registry phrase "Devuthani Ekadashi". "Prabodhini" and Drik's
"Devutthana" are not printed.

**Chaturmas and the pause.** One sentence: "We have not found a Chaturmas rule in the books this site holds; by the
custom this site follows, the pause is lifted at Devuthani Ekadashi." The sentence carries no word the ban regexes
catch, so the scan reads it UNSTRIPPED (stronger than stripping it), and the test shows by control that the forms
the ruling forbids ("weddings are forbidden", "Chaturmas starts") do trip. **Known limit, for QA:** "the pause" has
no antecedent on the page, because the ruling allows one sentence and forbids naming vivah, griha pravesh or a
prohibition; the heading "Chaturmas and the pause" is its only gloss. If that reads as too thin, the fix is a
ruling that allows a second sentence, not an engineer's addition.

**FORBIDDEN on the page and in the registry entry, pinned by `test_de_*`:** Smarta and Vaishnava, Padma and Hari
Shayani, monsoon, monastic and chaturmasya, Pandharpur, wari, Vitthal, Prabodhini, any benefit or fasting-merit
claim, bare "Chaturmas starts/begins/opens", the 119 day span, any 2026 or 2028 sentence, yoganidra, Shesha and the
ocean of milk, sleep and four-month imagery, the word "closes", and "vivah forbidden" assertions. `wednesday`, a
Hasta-weekday ban in the Ganga page's list, is the only carried ban dropped (Wednesday is this page's festival day);
every other ban of the Ugadi, Ram, Hanuman, Akshaya, Vat and Ganga lists is carried whole.

**The registry copy is not reused.** `festival_registry` `devshayani-ekadashi` `note_en`, `significance` and
`observance` tell a story of sleep on Shesha in the ocean of milk, count four lunar months and list the closed
seasons, all UNSOURCED (tracked in #1764). The test pins `yoganidra`, `Hari Shayani`, `chaturmasya` and `monsoon
timing` absent and every sentence of those three fields absent from the page and the entry.

**Links.** Outbound, exactly `/festivals`, `/panchang` and `/learn/ganga-dussehra-2027/`. Inbound: one dateless,
digit-free sentence on the Ganga Dussehra page (that page's href-set pin is widened to match), and the
"Devshayani Ekadashi" label in `vivah-muhurat-2027.html` section 4 is wrapped in an anchor, its "Chaturmas opens"
wording untouched (this slice does not edit that page's claims; `verify_learn_article_dates.py` still passes).
`tests/test_learn_inbound_links.py` counts 88 articles; the og card carries `article_count` 88.

**Mutation rows.** `scripts/mutations/2026_12_13_1749_devshayani_ekadashi_2027.py` owns the `def all_articles`
anchor now; the Ganga file's two LLM-path rows are re-anchored to end at the new slug, and it gains two rows for the
widened link pin.
