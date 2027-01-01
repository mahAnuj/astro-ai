# Code, not the prompt, decides what a written reading may say about Sade Sati, remedies and links

- **Date:** 2026-12-30
- **Later:** how a dasha reading is written and checked changed on 2027-01-01, see `2027-01-01-site-writes-dasha-facts.md`. The rest stands.
- **PR / issue:** the PR that adds this file. No issue: the owner said yes in chat, after live test readings were read against their charts.

## Why, measured

Read live on 2026-12-27 and 2026-12-30, with made-up births:

| Reading | What it said | Cause |
| --- | --- | --- |
| daily, monthly | sent a chart that is not in Sade Sati to the Sade Sati article | The flags block said Sade Sati NO and Kantaka Shani YES, another Saturn period. The prompt asked the model to choose the link. |
| match | named Sade Sati | `matching.txt` allowed it, and nothing computes it for a match |
| match | called the site's own 5/9 Bhakoot rule classical | the note says both "Bhagya's own" and "the classical text" in one sentence |
| match | called one person by a name nobody typed | the prompt's example used two personal names |
| match | linked a 404 | the prompt gives a short address that never existed, and the page linked any address |
| dasha | gave a "Shani Gayatri Mantra" found nowhere in `knowledge/` | the prompt asked for a mantra and a Sanskrit line and supplied no source |

The prompts of the daily and monthly reading already said "if flagged YES". So wording alone does not hold.

## What decides now

- **`reading_guard.py`** takes a sentence out of the finished text when the computed facts rule it out. It never rewrites one. It runs
  when a reading is shown, so readings already saved are corrected with no new call. Each removal is logged as a count, never the words.
- **The closing link** of the daily, monthly and yearly reading is chosen by code from the flag. A link to an article that does not exist is
  not shown in any reading. The short matching address now opens its article: older saved, shared and e-mailed readings carry it.
- **`dasha_remedies.py`** writes the dasha reading's remedies, in place of the model's: one row for each planet from `knowledge/remedies.md` (§5, §5.1, §6.3, §7.1),
  without the four additions that §11.2 records as ours. Tests hold each row to those tables. The source
  tables give the mantras in Roman letters; the Devanagari is ours, and a test holds it to them letter by letter. No priest or native
  reader has checked it.
- **`/ask`** gets the same rows for the two running periods when the question is about remedies, and names no remedy without them.
- The match prompt lost its example names and its Sade Sati line.
- A shared Nadi is graded, never cancelled (`knowledge/matching.md` v.33, v.34). Both Matching pages, `/about`, the marriage delay article
  and the Ashtakoot article now say so, as the scoring already did (#2390).
- **The daily, monthly, yearly and dasha prompts are unchanged.** The page decides without them, and an unchanged prompt keeps every saved
  reading. A first version changed them (no link, no remedies section). The prompt evaluation judges a new prompt by the old one's rules,
  so readings that left those parts out lost to readings that had them (yearly 0.06 against 0.50, dasha 0.12), although code replaces
  both parts either way.

## Saved readings

- Kundli readings are the only ones kept for good (`_cached`'s `durable_key`). They are not written again; they are corrected as they are
  shown.
- Daily, monthly, yearly, dasha, match and Ask readings are held in the server's own temporary store, which every deploy empties
  (`cache.py`). So each is written again the next time its owner opens it, as after any deploy: one call each, on the free tier, and none in
  bulk. Until the next deploy they are corrected as they are shown too.
- `PROMPT_LOGIC_VERSION` is unchanged on purpose: it would have every kundli reading written again, about 7,800 tokens each.

## Three more facts the model was left to guess

Found the same day, reading the live site after the first change shipped. All were gaps in what the model is sent, so they are fixed there,
with no prompt changed:

- **The next Antardasha.** The dasha prompt says to name it, and the message never gave it. A Hindi reading named Mars after Rahu-Saturn; the
  list on the same page says Mercury. The message now gives its lord and dates (about 30 tokens). `/ask` is left as it is: its budget has no
  room for the line, and its prompt does not ask for the next Antardasha.
- **The span an outlook covers.** A year read on 30 December 2026 was written as the year 2026 and closed by looking ahead to 2027. The monthly
  and yearly messages now give the first and last day (about 35 tokens).
- **House rulers, dignity, aspects and friendship.** The dasha prompt asks for all four, and the message gave only positions. An English
  reading for a Libra Lagna said that Saturn rules the 10th (it is Cancer, the Moon's) and that Rahu and Saturn are natural enemies
  (`knowledge/grahas.md` §11.1 calls them friendly). `dasha_facts.py` now computes them. This is the largest addition, about 400 tokens on
  a dasha call, which stays near 2,000 tokens in against the 8,000 a minute each model allows.

**2027-01-01.** The aspects above were given as a rule ("every planet also aspects the 7th house from itself"). Read live in both languages, the
model took that as the 7th house of the chart, for Rahu and Saturn in the 4th. The message now lists the houses each planet aspects, and the full length
of both periods (the English called Rahu's 18 years "fourteen"). The block is shorter than before. The check takes out a sentence that gets either
wrong, and keeps three kinds of true sentence that it used to remove (#2428): an exaltation sign, a transit sign, and aspects counted from the planet.

## Which model writes a reading of one chart

The provider order was shuffled for every call, so about half of the readings went to `gpt-oss-20b`. Read live after the facts above went
in: a Hindi dasha reading called Rahu "रवि", the Sun, in every sentence and put it in Aquarius (it is in Capricorn), and the English one
gave the 6th house to Venus (it is Jupiter's). The larger model had read the same chart rightly earlier that day. That the smaller model
wrote these two is inferred from the shuffle and the wording; the page does not record its model.

- **The larger free model goes first** for a reading of one person's chart (`providers._larger_model_first`). The smaller one still answers when the
  larger has no room. The daily rashifal stays shuffled. No model is added, and nothing is paid.
- **A dasha reading is checked before it is shown** (`dasha_facts`). One that hardly names a running planet (under 3 times) and names
  another all through (6 or more) is asked for once more, then not shown at all: the page asks the reader to try again, and nothing is saved. A sentence that puts a planet in
  a sign it is not in, gives a house the wrong ruler or gives a planet an aspect it does not have, is taken out. The second call happens only after a wrong reading.
- **Only the larger model writes a dasha reading (2027-01-01).** The smaller one still stepped in whenever the larger had used its minute. Read live
  right after an English reading, a Hindi one gave Jupiter as the next period with invented dates (Mercury is next), and put Saturn in Aquarius. Two minutes after
  the last call, a Hindi reading of another chart had the periods, dates and signs right. So `dasha` waits up to 20 seconds for the larger
  model, then asks the reader to try again, in their language. No paid provider steps in. The cost: at a busy moment, or once the larger
  model's day is used up, a reader gets that page and no reading. A reading that speaks of the next period without naming its planet is asked for again too.
- The message tells the model to call no sign Rahu's or Ketu's own: a live reading called Capricorn Rahu's. This is an instruction, not a claim that they have
  none: `knowledge/grahas.md` §8 gives Aquarius and Scorpio, and marks their exaltation as contested.
- Not caught: the same mistakes worded in a way the patterns do not know, and a wrong claim of any other kind.

## Rejected

- Asking the model again when a sentence breaks a rule: a second call for each miss, and it can miss again. (A reading about the wrong planet
  is the one exception: no sentence of it can be kept.)
- More prompt wording alone: it was already there.
- Showing no remedies in the dasha reading: the source has a row for every planet, so there was no need to lose them.
