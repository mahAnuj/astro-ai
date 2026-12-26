# A Moon sign's reading may join several positions into one story, written by code and marked as ours

- **Date:** 2026-12-26
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat. Related: #1978, #2073 (the pages it changes), #2079
  (native review of the Hindi).

## The owner's words

Shown an astrologer's video on one sign's 2027 and told that our page gives one-planet results only, the owner wrote on 2026-12-26:

> "Can't we enhance our template that builds story in manner done by the astrologer. This would help in every Rashi prediction via
> website"

The question put to the owner was whether we may draw conclusions across planets, marked as our own reading, or keep the one-planet
rule. The owner was promised a read of sample stories before any of this goes live, so the PR carries `needs-human-review` and
goes live on the owner's word.

## What was wrong, measured

`/learn/rashifal-2027/` was correct and hard to read. For Aries it gave 14 paragraphs in six areas, each a list of "planet X is in
house N; the classical text links that with ...". Nothing said what the year adds up to, which weeks are easier, or what to do.
An astrologer's reading of the same sky opens with the point, then goes through work, money, home, dates and advice.

## What replaces the rule

`2026-12-22-2073-rashifal-readings.md` barred "any net verdict across planets, any date outside the five, any remedy, any event
noun". For generated stories, and only there:

- **Allowed now:** what Saturn and Jupiter add up to in a stretch; the most open and the most demanding stretch of a sign's own
  year; one practical suggestion; "may" sentences in everyday words, each tied to the house's meaning.
- **Still barred:** a score or a comparison between signs, a date that is not a sign change, a remedy, any promise, and any health,
  money or death outcome stated as coming.
- **Required:** every sentence carries the positions it rests on (`Sentence` cannot be built without them), and every story ends
  with the line that it is our own reading, that it shows tendencies, and that the birth chart and dasha come first.

The older per-area text is unchanged and keeps its own rules and tests. It now sits in a closed fold under the story.

## How it is built

`src/astro_ai/rashi_story.py`: positions for a `Period` -> the house of each slow planet from the Moon sign -> words for that planet
in that house (`rashi_story_text.py`, 48 cells in English and Hindi: what it may feel like and what to do) -> what Saturn and Jupiter add up to (`state_of`) and how a
sign's stretches rank against each other (`rank`) -> headline, year in short, work, money, home, dates, what to do, basis. Neither
file names a sign or a year; a month works too (`test_a_month_works_as_well_as_a_year`).

**Told, not listed.** A first version was correct and still read as a list, so these are now tests: one thread for the year,
stated in the opening and picked up by the topic it belongs to; topics say how that part of life goes and leave the dates to the
list; each stretch says what it may feel like and what to do; no sentence comes twice in one story; no "Rahu here" without the
place; how planets look at each other stays in the closed "What this is based on". Two signs share at most 23% of their
four-word runs in 2027 (limit in the test: 30%).

What rests on which source:

| part | source |
|---|---|
| favourable or not | `vedic_reference.md` 2A (the table `chart.py` already carries) |
| the quoted result per house, in "What this is based on" | `vedic_reference.md` 2A-quater, compared word for word by a test |
| what a house and a planet stand for | `houses.md` (Rao's twelve houses), `grahas.md`; printed in the fold, each word looked up by a test |
| where Jupiter and Saturn look, and that Jupiter's look protects | `aspects.md` |
| Sade Sati | `vedic_reference.md` 2.7 |
| **the joined conclusion, the ranking of stretches and the advice** | **ours**, and the page says so |

`rank` gives two for each of Saturn and Jupiter in a favourable house, one for each node, one more when Jupiter looks at the Moon
sign or at Saturn, one less while Saturn is on the Moon sign. The weights are ours: the source calls Jupiter, Saturn and Rahu the
most powerful and gives no numbers. The rank is never printed. "Most open" needs Saturn or Jupiter well placed and "most
demanding" needs neither, so the words cannot be earned by ranking alone.

Three classical lines are not quoted because they would only frighten a reader with nothing to do about it (Saturn in the 2nd and
7th, the nodes in the 8th). The story says that the text is harsh there and is not repeated.

## The classical results against two older texts (2026-12-26)

The per-house results come from Raman. They were compared with *Brihat Samhita* chapter 104 (Varahamihira, Iyer's 1884 translation:
Jupiter and Saturn; it has no Rahu or Ketu) and *Phaladeepika* chapter 26, slokas 18 to 24 (Mantreswara: Jupiter, Saturn, Rahu),
both read online as extracts and not on the printed page.

- **Favourable or not: every one of the 24 Jupiter and Saturn houses agrees with both texts**, and *Phaladeepika* 23.7 to 23.10 gives
  the same lists of favourable houses.
- **Same direction, another matter.** Jupiter in the 4th: trouble through relatives (ours: money and expenses). Jupiter in the 1st
  and 9th: neither text has our "rewards" or our "risk of losing position". Saturn in the 4th: separation from family and loss
  (ours: expenses, sickness, worry).
- **Rahu: 11 of 12 houses agree. The 10th differs**: *Phaladeepika* gives gain, Raman gives enmity. The story names both sides
  ("openings ... and some rivalry").
- **Not checked: Ketu.** Neither text gives Ketu its own list. Raman's gives one list for both nodes, and the story follows it.

## Cost and weight

No model call and no storage read. The 24 files under `templates/rashi_story/2027/` are written by
`scripts/build_rashi_story.py 2027` and included by the two pages, so a visit computes nothing. **Tokens: 0.** Page text, gzip -9:
English 10,956 to 21,656 bytes, Hindi 14,914 to 29,702. The Hindi article is about 416 KB raw, above the 400,000 bytes the
2026-12-22 design aimed at; gzip stays small because the frames repeat. The facts are not written into the page as attributes:
that alone cost the Hindi page 10 KB compressed, because one sign then no longer fits gzip's window.

## Rejected

- **A model writes the story.** Twelve signs in two languages would fit a scheduled job, but each sentence would then need checking
  against its fact by hand. Written by code, the check is a test.
- **Moving the older per-area emitter out of `tests/`.** About 150 mutation rows are anchored on it and on its pages. The story has its own
  module instead, and the emitter stays where it is until the older text is retired.
- **Copying the video's points.** Its method (point first, then areas, dates, advice) is a common form; its wording, script and
  claims are not used, and nothing here names it.

## What monthly and daily readings still need

Words for the Sun, Mars, Mercury and Venus in each house (48 more cells; the classical results are in `vedic_reference.md`
2A-quinquies), the same four bodies in `sky()`, and the Moon for a daily one. The story, the dates and the checks are already
written for any `Period`.
