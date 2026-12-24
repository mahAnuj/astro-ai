# /learn/devuthani-ekadashi-2027 states Drik's date and a computed window, and the registry row cites no custom

- **Date:** 2026-12-24
- **PR / issue:** #2048 (slice 35, refs only)

## Why, measured

**The date** is Drik Panchang's for New Delhi, read 2026-12-24 by the astro-auditor: Devuthani Ekadashi, Wednesday 10 November 2027,
printed against Kartika, Shukla Ekadashi (day pages for 9, 10 and 11 Nov 2027: Dashami upto 07:34 AM, Ekadashi upto 09:11 AM with
sunrise 06:39 AM, Dwadashi upto 10:07 AM; Tulsi Vivah, Thursday 11 November 2027). `lunar_dates.shukla_tithi_date(2027, "Kartika", 11)`
is 2027-11-10. This site's sunrise rule (`knowledge/vedic_reference.md`, "Look at the sunrise to determine a Tithi") agrees.

**The window** (`chart._tithi_at`, bisected, New Delhi): Ekadashi begins Tue 9 Nov 07:35:05 IST and ends Wed 10 Nov 09:11:47 IST;
sunrises 06:38:28 / 06:39:14 / 06:40:00; tithi at sunrise 9 / 10 / 11, so exactly one sunrise falls inside it. The page says
"Tuesday morning" and "Wednesday morning" and prints no clock time (pinned as inequalities in the claims test).

**Sourced:** the 12 degree definition of a tithi, the sunrise rule, the eleventh tithi in the Rao table. **Unsourced (0 hits in the 11
`knowledge/*.md` files; `data/` was absent, so `corpus_search --absent` proves nothing here):** Devuthani, Devutthana, Prabodhini,
Tulsi customs, shaligram, yoganidra, parana, a Smarta / Vaishnava fork, abujha as a rule (named only in an audit row marked
UNSOURCED), Panchak as a rule (only Raman's numeric Panchaka is held), the wedding season, and Ekadashi as a fast (L2781 says the
books do not source it). The one Chaturmas sentence the page may print: "We have not found a Chaturmas rule in the books this site
holds; by the custom this site follows, the pause is lifted at Devuthani Ekadashi."

## Decisions

1. **The slug leaves `_ABUJHA_SLUGS`** (`tests/test_festival_abujha_copy.py`). Keeping an abujha sentence would force "abujha",
   "almanac custom" and "Panchak" into a card whose other fields say "we cite no source". Four slugs remain, so the markers test is
   still live. Retirement is pinned in `tests/test_festival_copy_2048_devuthani_ekadashi.py`.
2. **The new Article sits right after `devshayani-ekadashi-2027`, not last.** Appending would have shifted ~100 `ARTICLES[-n]` pins in
   15 test files; no test reads a positive index. Only the article-count pins moved, 113 to 114 (15 files, not the 3 the plan listed).
3. **The inbound edge is a fourth `related` card on the Devshayani Article**, not a template edit (those templates are heavily pinned).

## Rejected

A Dwadashi parana window (a time-of-day rule for breaking a fast, not in the books); clock times for the window (they would invite a
mismatch with Drik's 07:34 / 09:11); a shared Ekadashi macro; a Tulsi Vivah page (its own slice); the #2133 convention sentence
(derived, not sourced); leading with "Prabodhini" (0 hits; the name stays in `name_en` as data).

Tokens: 0 per call, 0 per day (`llm_summary=""`). GCS ops added: 0.
