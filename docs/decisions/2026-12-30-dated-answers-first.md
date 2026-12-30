# The pages assistants open begin with a dated sentence, and give one reason to come

- **Date:** 2026-12-30
- **PR / issue:** the PR that adds this file. The owner asked in chat (*"Yes, do both"*, 2026-12-30).

## Why, measured

Google Cloud request logs, about 30 days to 2026-12-30: ChatGPT opened the home page about 1,120 times for people and the 2027
transits article 327 times; Meta's assistant opened the 12 sign pages about 320 times and the transits article 68 times. In
`measurements/ga4-trend.json` (2026-11-30 to 2026-12-27) the channel "AI Assistant" has **8 sessions, 5 of them engaged**: 2 began on
the home page, 2 on the transits article, 1 on `/rashifal`.

The home page's panchang named no date and no end time. The sign pages began with a reading that said nothing checkable about the day.

## What each page opens with

- **Home:** the band under the header names the date (from 1024px; a phone shows Rahu Kaal alone there so that the birth form stays on
  its first screen). "Today in Mumbai" begins with one sentence: date, tithi and its end, what follows it, nakshatra and its end, Rahu Kaal.
- **Each sign, English and Hindi:** above the reading, the Moon's sign at noon in India, its house from this sign, Chandra Bala, and the
  areas with support. All of it is the panel's own figures in words.
- **The hub, English and Hindi:** the Moon's sign and the six signs it is strong for.
- **The 2027 transits article:** where Jupiter, Saturn, Rahu and Ketu are today and which changes sign next, with its date.

Each gives one reason to come that a quoted answer cannot replace: your own kundli, free and with no signup.

`dated_answers.py` holds no rule of its own. Ends come from `day_lines` (checked against 31 published times), the Moon's strength from
the table in `knowledge/vedic_reference.md` 2A that the panel reads, the planets from the same ephemeris call as the kundli. No model
is called and nothing is stored.

## Kept as it was

- The today to 2027 step on the sign pages keeps both its places and its counting (2026-12-28, first 200 readers). The kundli line
  stands after it.
- The transits article's own dates. The new line stands above its title, outside the text whose dates are pinned one by one.

## How it is scored

"AI Assistant" sessions in `measurements/ga4-trend.json` for the 28 days after deploy: **17 or more, from 8**. 17 is the smallest count
that chance alone would not explain against 8. That dated first lines bring people is a guess; the openings are what we know.

## Rejected

- **Text only assistants see.** Every sentence is on the page for a person.
- **llms.txt or special markup.** No big assistant asked for llms.txt in those 30 days, and Google says its search needs neither.
- **A dated title or description for the home page.** It would change how the page looks in Google, which nobody asked for.
