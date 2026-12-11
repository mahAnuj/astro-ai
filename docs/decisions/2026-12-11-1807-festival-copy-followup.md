# Raksha Bandhan's window follows the sunrise rule, pind daan is labelled practice, and the Nag Panchami tie to Kaal Sarp is a cited-nowhere custom

- **Date:** 2026-12-11
- **PR / issue:** #1807 (follow-up to #1806 / #1779; items 2-4 here, item 1 already landed, item 5 stays open)
- **corpus:** `knowledge/vedic_reference.md` section 29.6 (L2373-2385) sources tithi-to-civil-day by sunrise ("pick the civil day where, at the time of sunrise, the Tithi has already occurred", Rao, *Lessons*), which is what the new raksha window states. L651-659, L1298-1299 and L1400 hold no source for Nag Panchami or tarpan as a Kaal Sarp remedy ("We cite no source for the removal pujas sold around Kaal Sarp"; Kaal Sarp remedies are "Mansagari/folk practice with explicit labelling"; Pitru Dosh "cite cautiously"). `knowledge/*.md` has 0 hits for "bhadra" (outside Uttarabhadra and the Mercury yoga), "shraddha", "tarpan", "pind" and "nag panchami". `data/` was absent on the runner, so every absence is against `knowledge/*.md` only, not against the seven books.

## Why, measured

The astro-auditor's ruling on #1807 (2026-12-11, applied as written) and QA's finding on #1806 were that the slice-4 raksha-bandhan window was false and three more sentences were flat fact with no source.

**Raksha Bandhan date check (Drik Panchang, New Delhi, one page per year).** URL pattern
`https://www.drikpanchang.com/festivals/raksha-bandhan/raksha-bandhan-date-time.html?year=<YYYY>`:

| Year | Date (registry = Drik) | Purnima begins | Purnima ends | Drik rakhi window | Computed tithi at sunrise (1-based, 15 = Purnima) |
|---|---|---|---|---|---|
| 2026 | 2026-08-28 | 27 Aug 09:08 | 28 Aug 09:48 | 05:57-09:48 | 15 |
| 2027 | 2027-08-17 | 16 Aug 10:28 | 17 Aug 12:58 | 05:51-12:58 | 15 |
| 2028 | 2028-08-05 | 4 Aug 11:51 | 5 Aug 13:39 | 05:45-13:39 | 15 |

Dates are right 3 of 3 (verified-against-Drik was 0 of 3 before; the registry row now carries the comment). Recomputed with `verify_lunar_observances._tithi_idx_at`: Purnima prevails at sunrise on all three registry dates and has ended before aparahna on all three (the day before is Chaturdashi at sunrise and Purnima at aparahna). So the old `observance_window="aparahna"` was false 3 of 3: the date follows the sunrise rule.
`verify_lunar_observances.py` Gate B now reads the three raksha rows at offset +0 (`sunrise-reckoned; window 'sunrise, Purnima prevailing'`), where `aparahna` allowed offsets (0, 1); all five gates PASS.

**Drik was read through a summarising fetch, not raw HTML. QA should re-read the three pages** (Purnima begin/end and the rakhi window row for each year). Drik prints no Bhadra times, so none is claimed.

What changed, before and after:

| Where | Before | After |
|---|---|---|
| raksha `observance_window` (registry, `tests/festival_dates_expected.json`) | `aparahna` | `sunrise, Purnima prevailing` (the string kartika-purnima already uses) |
| raksha `observance`, first sentence | "The tying is done in the aparahna hours and, importantly, only after bhadra has ended -- a bhadra-period tying is traditionally avoided, so the almanac's window matters more here than for most festivals." | "Almanacs advise against tying the thread during bhadra, so the tying window they print starts once it has ended; on these dates it runs from sunrise to the end of Purnima." |
| raksha `observance`, aarti sentence | "The sister performs aarti ..." | "By common practice, the sister performs aarti ..." |
| pitru-paksha `observance`, pind sentence | "Pind daan of rice follows where the family keeps it. Portions are set aside for the crow, the cow, the dog and the fire before the household eats, and a brahmana or a guest is fed and given cloth." | "By the same practice, families that keep it also give pind of rice, set aside portions for the crow, the cow, the dog and the fire before eating, and feed a brahmana or a guest." |
| pitru-paksha `observance`, last sentence | "None of this is mourning -- it is a debt being paid on time." | "None of this is mourning." |
| mahalaya-amavasya `observance` | "Pind daan of rice follows. Portions are set aside ... fed and given cloth. Speak the names aloud if you know them." | "By the same practice, pind of rice follows, portions are set aside for the crow, the cow, the dog and the fire before anyone in the house eats, and a brahmana or a guest is fed. Many speak the names aloud when they know them." |
| `learn_registry.py` kaal-sarp-dosh `llm_summary` keypoint | "Safe remedies (if you feel it applies): Kaal Bhairava worship, Nag Panchami observance, ancestral tarpan" | "Customs some people add (we cite no source that they affect it): ..." (all three items kept) |
| `learn_registry.py` FAQ "When is Nag Panchami?" | "Traditional annual serpent-worship day, widely kept for KSD." | "Traditional annual serpent-worship day. Some add it to Kaal Sarp remedies as a custom; we cite no source for that tie." |
| `templates/learn/kaal-sarp-dosh-remedies.html` L49 | "... serpent-worship day, widely kept for Kaal Sarp." | "... serpent-worship day. Some people add it to Kaal Sarp remedies as a custom; we cite no source for that tie." |

`grep -rn -i "widely kept for" src/astro_ai/templates/learn/kaal-sarp-dosh-remedies.html src/astro_ai/learn_registry.py | wc -l` was 2, is 0. No `note_en` / `note_hi` moved, so the rashifal prompt (`llm.py` reads only those two fields) is unchanged: 0 tokens per call and per day. The L774 line is an `llm_summary` (+5 tokens by `o200k_base` if ever injected); `chart.py` does not name `kaal-sarp-dosh`, and `scripts/measure_natal_request.py` output was identical before and after.

## Item 1 already landed

The slice-4 record's "also prints 0" claim for the `kutup` grep was corrected in `a3f73d2e` (PR #1812); `grep -rn -i kutup src tests scripts | grep -v scripts/mutations | wc -l` prints 5 on main and still prints 5 here. That record is not edited again.

## Supersedes

`docs/decisions/2026-12-11-1779-festival-copy-slice4.md`: its paragraph "Raksha Bandhan is plain `aparahna`" and its follow-up bullet "Verify the raksha-bandhan date and window against Drik". Both are answered above (the date is right; the window was wrong). The old file is left as written.

## Rejected

- **Leave raksha at `aparahna`.** False 3 of 3 by recompute; the card says "almanac reckoning", so it must name the selector the date follows.
- **`aparahna, Purnima prevailing`.** False 3 of 3: Purnima ended before aparahna on all three dates and prevails at aparahna only the day before.
- **`Purnima after bhadra ends`, or any Bhadra wording in the window.** It is Drik's real rule, but Drik gives no Bhadra times on any of the three pages, so it cannot be checked, and `test_no_observance_window_reads_as_a_worship_time` bans "bhadra" in a window.
- **Move the raksha date to the day before.** Contradicts Drik 3 of 3; the date is right, only the label was wrong.
- **Delete the bhadra advice.** It is Drik's stated advice ("most texts, including Vratraj"); kept as an attributed almanac statement.
- **A shared `WINDOW_SELECTORS` constant** for registry, JSON and tests: the JSON is deliberately typed independently of the registry, and unifying them makes the cross-check compare a file with itself.
- **The optional "we cite no source for these" H2 on `kaal-sarp-dosh.html`**: the section is already labelled tradition; no corpus basis requires it.

## Not done

- **Item 5** (the Hindi `note_hi` of pitru-paksha read by a Hindi speaker): not buildable by an agent; #1807 stays open.
- Raksha `significance` ("the older sense of the raksha sutra", Shravani Upakarma): unsourced in `knowledge/*.md`, outside this ticket. Flagged so silence is not read as approval.
- pitru-paksha `significance` ("obligation and remembrance"): same.
- `templates/learn/santan-prapti-children-in-kundli.html` L159 frames Pitru Dosh as "the classical framing" and recommends Pind Daan; `vedic_reference.md` L1298 says it is less systematic in the classical canon. Its own issue.
- The kaal-sarp-dosh-remedies article title ("Classical Practices That Actually Work") and the `llm_summary` of that article ("Nag Panchami annual observance (fast + serpent milk offering)"): not ruled on by the auditor; left alone.
- Bhadra start and end times: not on Drik's pages, so not claimed. The 2028 margin is 8 minutes (Purnima end 13:39 against a computed aparahna start 13:47), so "ended before aparahna" depends on how aparahna is defined while "Purnima at sunrise" does not.
- Drik's New Delhi times only; other cities differ.
