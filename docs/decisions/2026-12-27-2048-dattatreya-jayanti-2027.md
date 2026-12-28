# 2026-12-27 — #2048 slice 41: /learn/dattatreya-jayanti-2027/ (the festival row is unchanged)

- **Date:** 2026-12-27
- **PR / issue:** closes #2048 (the last slice: the #2048 repro lists no festival without a 2027 page after this)

## Decision

1. Registers Article `dattatreya-jayanti-2027` (120 articles) right after `gita-jayanti-2027` and before `raksha-bandhan-2027`, NOT
   after `dattatreya-jayanti-2026` (that would shift negative-index pins). Related = gita-jayanti-2027, kartika-purnima-2027,
   vivah-muhurat-2027. `gita-jayanti-2027` gains it as its fourth related card (the inbound edge). The `== 119` article-count
   assertions in 15 test files move to 120.
2. The `dattatreya-jayanti` registry row is UNCHANGED (slug, names, dates, rule, window, copy, priority). Only a comment block is
   added above it, recording the 2026-12-27 re-read. The page carries no sentence of the row's copy (a test pins that, the
   `observance_window` included).
3. The date is the day on which the Purnima is running at sunrise (`knowledge/vedic_reference.md` §29.6). **The 2026 reasoning does
   NOT carry over**: the 2026 Purnima is a kshaya tithi with no sunrise inside it, so the sunrise rule could not place that day; the
   2027 Purnima spans exactly one sunrise, Monday's, so the rule places the day. The page says nothing of kshaya or pradosh.
4. The Purnima starts four minutes before the date turns (Sunday night). The page therefore never writes a bare "on Sunday" and never
   prints a clock time: "begins late on Sunday night, before Monday's sunrise, and ends on Monday evening, after sunset". The claims
   test re-bisects both instants on every run and pins those words as inequalities (Sunday sunset < start < 24:00; Monday sunset < end
   < 24:00), so a few minutes of almanac difference cannot falsify the wording. `sunset` is allowed on this page for that one phrase.
5. **A shadow flips, and its test is fixed.** `learn_article_for(row)` with no date returns the FIRST prefix match, which is now the
   2027 page. `tests/test_dattatreya_jayanti_2026_claims.py` now passes the printed date (`date(2026, 12, 23)`) for the 2026 page and
   expects two slugs (2027 first); with a date the helper is already year-aware (#2123).
6. astro-auditor's ruling (2026-12-27, CLEAR-WITH-DISCLOSURE) is applied: the page names the festival only as "Dattatreya Jayanti", says
   who Dattatreya is nowhere, says nothing of a guru or Jupiter, a rite, a fast, a bath, a temple, charity or kirtan, and for the
   customs of the day says to ask your family or your priest.

## Sources

- Drik Panchang, New Delhi: the date 2027-12-13 against Margashirsha Purnima, as recorded in the registry comment 2026-11-21 (year page
  and monthly page agreed). **Drik could NOT be re-read on 2026-12-27 (a fetch returned 404).** The date therefore rests on that
  recorded reading plus this site's own tithi computation, which agrees; the page says so.
- chart._tithi_at (Lahiri, IST, New Delhi), re-bisected in `tests/test_dattatreya_jayanti_2027_claims.py` on every run (never typed
  into a test):

| event | instant (IST) |
|---|---|
| Chaturdashi ends, Purnima begins | Sun 12 Dec 2027 23:55:37 |
| Purnima ends, Pratipada (waning) begins | Mon 13 Dec 2027 21:38:50 |

  Sunrises Sun / Mon / Tue 12 / 13 / 14 Dec: 07:03:44 / 07:04:24 / 07:05:02, giving Chaturdashi / Purnima / Pratipada. The Purnima spans
  exactly one sunrise (Monday's). It is also running at Monday's midday and sunset (17:25:44), and at neither on Sunday or Tuesday. 13 Dec
  2027 is a Monday. No Adhika month falls in 2027 (`tests/festival_dates_expected.json` adhik_maas 2027 is `[]`).

## Corpus

corpus: `knowledge/vedic_reference.md` L2106-2112 (tithi = Moon-Sun longitude gap changing by exactly 12 degrees), L2118-2121 (paksha:
tithis 1-15 Shukla), L2143 (the 15th tithi, Full Moon; its lord is not printed), L2374-2389 (§29.6, the sunrise rule).

0 word-bounded hits in the 11 `knowledge/*.md` files for Jayanti, Margashirsha, Avadhut, Atri, Anasuya, Girnar, Gurucharitra.
Dattatreya has 3 hits and Trimurti 1, none a source: Dattatreya is only a name on the Jupiter-remedy deity row (`remedies.md` twice,
`vedic_reference.md` once) and Trimurti a triplicity label (`rashis.md`). A term absent, not the concept. **`data/` was absent on this
runner, so every absence is against the 11 knowledge/*.md files only.**

## Cost

Tokens 0 (no prompt or LLM change; the registry row text is untouched, so the rashifal prompt and the emails read the same row), GCS 0,
articles 119 to 120, og card regenerated (`uv run --with pillow python scripts/generate_og_card.py`), no `app.css` rebuild (no Tailwind
class added), no `ARCHITECTURE.md` row (it carries no article count).

## Rejected

- Reusing the 2026 page's wording: it rests on a kshaya tithi (no sunrise inside the Purnima) that 2027 does not have.
- A "Which month" (amanta / purnimanta) section: it rests on the site's own derived reading (`vedic_reference.md` L3570), not a quoted
  rule, and the sibling Gita Jayanti page omits its equivalent.
- A bare "on Sunday" or a clock time for the start: the start is four minutes before the date turns.
- Who Dattatreya is, what Jayanti means, any birth story, lineage, form, guru or Jupiter claim, any rite, fast, bath or kirtan, and
  pradosh as a rite: 0 corpus hits that describe any of them.
- Linking from kartika-purnima-2027 instead of gita-jayanti-2027: gita is the adjacent Margashirsha page in the registry.
- Editing the registry row's 2026-specific `significance` or its `pradosh` window label: **deferred option, not done here**; a row-copy
  change would need its own exact-copy, Hindi and frozen-field tests (`tests/test_festival_copy_1879.py`).

## What could not be determined

- A primary re-read of Drik Panchang (404 on 2026-12-27).
- Any source for who Dattatreya is or how the day is kept (absent from the 11 knowledge/*.md files; `data/` absent).
