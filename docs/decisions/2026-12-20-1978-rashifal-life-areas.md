# /learn/rashifal-2027/ shows six life areas per sign as house significations and slow-planet positions, with no per-area forecast

- **Date:** 2026-12-20
- **PR / issue:** #1978 (a houses-only slice; the issue stays open for the Hindi hub and the Raman per-house prose)

## Why, measured

The owner asked on 2026-12-19 for Career, Money, Marriage, Health, Family and Luck sections per Moon sign on the 2027
hub. `measurements/` (analyst 2026-12-20, section 4.4): the `rashifal` family of queries had about 1,769 impressions at
positions 24.8 to 47.0 in 2026-11-19..12-16, and `/learn/rashifal-2027/` has had 0 impressions so far, so the page is
indexed and unread. The metric is clicks and impressions on `/learn/rashifal-2027/` over the 28 days after deploy.

**How this differs from the 2026-12-16 decision (`2026-12-16-1920-rashifal-2027-hub.md`).** That file said "no house
signification is quoted in the hub" and listed "career, love, money, health or exam forecasts per sign" as not in the held
sources, so not written. This change reverses the first half and keeps the second: the page now **quotes house significations**
(what each house is about, only in words that both `knowledge/houses.md` and Rao 7.2 carry) and **still writes no per-area
forecast**. The old file is not edited.

**What changed.** Each of the 12 sign sections ends with a closed `<details>` fold of six blocks, in this order: Career (10th
and 6th), Money (2nd and 11th), Marriage and partnerships (7th), Health (1st and 6th), Family (2nd and 4th), Luck (9th and
5th), all counted from the Moon sign. A block says which of Saturn, Jupiter, Rahu and Ketu stands in the area's houses, on
which dates, and what the classical Gochara table counts that house as, in separate sentences, with the existing grammar
(`The classical Gochara table counts Saturn as unfavourable in the 10th house (until 3 June and from 20 October)`). A sign with
no slow planet in the area's houses says "nothing to report" and is never filled from another house. One new `<h2>` carries the
fixed caveats and a six-line key (the house gloss, shown once); each fold repeats one caveat line. English hub only.

**The verdict belongs to the house, not the area** (astro-auditor ruling on #1978). The Gochara table (Raman Ch. XII) gives one
rating per planet per house from the Moon. It has no career, money or health column, and the per-house prose that could attach
an area to a result (Raman pp. 98-100) is not in `knowledge/`. So: no sentence says an area is helped or harmed, no count, no
score, no "mixed", no "will". A reader who sees `Health`, Saturn, and "favourable in the 6th house" is told in the same fold
that the table rates the planet's house and not the area (Saturn and Rahu in the 6th are table-favourable because the 6th is an
upachaya for malefics, which printed beside "health" would otherwise read as "good health").

**Wording kept honest by exact-string stripping, never by loosening a ban.** `_BANNED` is byte-identical. The test removes the
six exact heading strings and six exact key lines (each asserted to occur 12 and 1 times) before the unchanged scan, as
`test_hanuman_jayanti_2027_claims.py` does for its one sentence. Any other `career`, `money` or `health` still fails. The
registry (title, `seo_title`, `seo_description`, summary) names no area for the same reason; the title is the ruling's.

**How it is kept true.** The fold and key are emitter output (`uv run python tests/test_rashifal_2027_claims.py`) pasted in.
New tests recompute every block from the ephemeris through `_oracle`, hold the area houses, the gloss words, the key lines and
the six "nothing to report" sign sets as typed copies of the ruling, and re-read `knowledge/houses.md` to prove each gloss word
is in both the house's section and Rao's 7.2 row (one alias, purva punya for poorvapunya). Rows in
`scripts/mutations/2026_12_20_1978_rashifal_life_areas.py` break each of those claims.

**Tokens and cost.** 0 per request, 0 per day: static HTML, no Groq call, no GCS read, no ephemeris call at runtime.

corpus: src/astro_ai/knowledge/houses.md, the 1st to 11th House sections (what each house governs) and "Rao's twelve houses, verbatim" (Rao 7.2, lines 3346-3388)
corpus: src/astro_ai/knowledge/vedic_reference.md section 2A (Raman, Ch. XII Gochara: one benefic or malefic rating per planet per house from the Janma Rasi; Saturn, Jupiter, Rahu and Ketu are the slow movers the page tracks)
corpus: src/astro_ai/knowledge/houses.md, "upachaya" for the 6th (why a favourable verdict beside Health is not "good health")

The `data/` books were ABSENT on the runner, so nothing here was checked against Raman or Rao directly, and no absence claim is made about any book.

**Not written, with the reason.**

- The 8th house in Money (`windfall` and `wealth` are banned and the 8th muddies it) and the 12th ("expenditure" beside an
  unfavourable verdict reads as a predicted loss); the 5th and 11th in Marriage (`love` is banned, friends are not marriage);
  debts in the 6th (houses.md puts them in the 6th, Rao in the 8th, so they are contested).
- Gloss words `status`, `assets`, `life partner`, `diseases`, `home` and `partners`: each is in only one of the two sources.
- Any per-area sentence from houses.md's "Interpretive reading, no source line held" lines, from the Sade Sati
  "common manifestations" column, or from Rao's effect of Saturn over the Chandra lagna.
- Marriage's six empty signs are not filled by widening the area; the page says six of twelve have nothing to report.

**Rejected.**

- Showing the gloss in every block (72 copies of six fixed strings, larger diff, no extra safety) and a visible, unfolded block
  (about 18 more phone screens for the same bytes). The fold is a one-line change to undo if the owner prefers visible text.
  Whether Google weights text in a closed `<details>` like visible text was not determined.
- A second table (area by sign): `test_rashifal_2027_mobile_table.py` pins one scroller, and a 6 by 12 grid at 375px is the
  #1969 problem again.
- A `.article-prose h4` rule in `learn_article_base.html` (77 articles share it): utility classes already in `app.css` do it,
  and `app.css` is unchanged.
- Render-time computation, as in #1920.

**Left open on #1978.** The Hindi hub blocks (no native reader, #2007, and about twenty new unreviewed Hindi phrases) and the
Raman Ch. XII per-house prose, which needs the research run. The `{# lastmod #}` header also moves the Hindi hub's sitemap
`<lastmod>` (one shared value, pinned equal by the sitemap test): a harmless false stamp on a page this change did not touch.
