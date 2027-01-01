# The site writes the chart facts of a dasha reading, and the model writes only what they mean

- **Date:** 2027-01-01
- **PR / issue:** the PR that adds this file. No issue: the owner said yes in chat ("Yes, build it") after live test readings were read against their charts.

## Why, measured

Three rounds of fixes gave the model the right facts and took out wrong sentences with patterns (`2026-12-30-readings-match-the-chart.md`). Each
live read after a round found a new mistake, or an old one in new words:

| Live read | What it said | Why it got through |
| --- | --- | --- |
| 2026-12-30 | Saturn rules the 10th from Libra; Rahu and Saturn are enemies | the message held no rulers and no friendship |
| 2027-01-01, 07:20 UTC | Rahu and Saturn aspect the 7th house | the message gave the rule and not the houses |
| 2027-01-01, 08:20 UTC | the next period is Jupiter's, with invented dates | the smaller model wrote it |
| 2027-01-01, 16:14 UTC | "Mercury, the ruler of your 2nd house", "Venus, the ruler of your 1st house" | the facts were in the message and the model the larger one. The check knew "rules" and "ruled by", not "the ruler of" |

A check for wrong sentences needs a pattern for every way of being wrong. There is always one more.

## What decides now

- **`dasha_facts.page_facts`** writes, from the computed chart, what each of the five parts says of it: the periods and their dates, where each of the two planets
  is, its dignity, who shares its house, the houses it rules and aspects, how the two stand to each other, what comes next. English and Hindi.
  The page shows it in its own box, "From your chart", above the model's words. The same way `dasha_remedies.py` has written the remedies since 2026-12-30.
- **What a house or a planet is for** comes from `knowledge/houses.md` and `knowledge/grahas.md` §3, dignity from §8.1, friendship from §11.1, combustion from
  §12, aspects from `aspects.md`. Tests read those files and fail when a table here says something they do not.
- **The model gets those facts and nothing else of the chart**, and is asked what they mean for daily life.
- **`says_a_chart_fact`** takes out a sentence of the model's that states a house, a sign, a ruler, an aspect, a dignity, a placement, a strength, a friendship, a
  date or a length, or names a planet with no business in that part. It does not ask whether the sentence is right, because the page has said it. So the
  question is "does it speak of the chart", which a short list of words answers, and not "is it wrong", which none does.
- **A part left with under 120 characters** has the reading asked for once more, and the better of the two is kept. With fewer than three parts left, nothing is saved.
- **When the model cannot write**, the facts and the remedies are shown with a line that the longer reading is not ready, as `/kundli` does. Until now a busy
  moment gave an error page, more often since only the larger model writes these.

## Cost

No call is added to a normal reading. The user message is about 650 tokens (characters over four, for the chart in the tests), where it held the whole chart and
about 400 tokens of facts before. The system prompt is the same 944. A second call happens only after a reading that mostly repeats the chart.

## What this does not do

- A wrong MEANING is still possible: that a period "favours a move", say. Nothing computes that.
- The list of words can miss a sentence about the chart that uses none of them. Then it is a vague sentence, with no house, sign, planet out of place or number in it.
- Some good sentences go too, when they happen to use one of the words with a planet's name.
- The Hindi is composed. For the list a native reader should check (#2079).
- Kundli readings are not changed. They could follow the same way; that is a separate question for the owner.

## Rejected

- **Adding "the ruler of" to the old check.** It is the fourth pattern of its kind, and not the last.
- **Rewriting `dasha_deep_dive.txt`.** It still asks for houses and dates, and the message says who writes them now. The prompt evaluation judges a new prompt by the
  old one's rules, so one that leaves the chart out loses to one that has it (see the 2026-12-30 file, where leaving out two parts already lost). If that
  evaluation learns to read the page and not the prompt's own output, the prompt should be cut to match.
- **Keeping the model's sentence when it agrees with the chart.** That needs the old patterns again, and the reader would read each fact twice.
