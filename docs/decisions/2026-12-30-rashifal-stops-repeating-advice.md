# The daily readings get a subject a day and a memory, and repeated advice is rewritten

- **Date:** 2026-12-30
- **PR / issue:** the owner, 2026-12-30: *"I also feel repetition of the content throughout the every day"*, then *"Yes, build it"*

## Why, measured

Over 24-30 Dec 2026 whole sentences almost never came back (0.5% English, 0% Hindi) and about
seven messages a day did. "Rest, eat on time" was in 98% of readings, "speak softly" in 96%,
"finish old work" in 62%. Two blind AI readers scored day two's newness at 2.0 and 2.25 of 5.

What caused it, tested on 29 and 30 Dec with six signs, one change at a time. Families of
advice carried over from the day before, per reading:

| Version | Carried over |
|---|---|
| The brief as it was | 3.3 |
| Quoted example lines taken out of the prompt | 3.5 |
| + a subject and line angles each day | 2.3 |
| + the last seven days shown, and the repeat check | 0 to 0.3 |

So the example lines the writer seemed to copy ("do not rush", "it will reward finishing") were
**not** the cause. They are gone anyway. Thin daily facts and no memory were.

A blind reader then counted repeated messages directly: 9.8 a day in the published English
readings against 1.5, and 9.2 against 1.5 in Hindi, with clarity and believability no lower.
Limits: six signs, two days, AI readers, no native Hindi reader, and a trial writer that was a
larger Claude model than the nightly job's.

## What was decided

- **Subject:** the part of life the Moon is passing through, from Rao §7.2 (`houses.md`) under his
  transit rule §25.3 (`vedic_reference.md` 5B.3). Picking one signification a day is our editorial
  choice; no result is added. Four per house, checked against Rao's list by a test.
- **Line angles:** each of the eight lines speaks from one of the karakas it already rests on.
- **Unchanged verdicts are not re-announced.** They stay in the panel, and the advice must fit them.
- **The lunar-day caution stays with beginnings.** It had spread into daily "finish old work" advice
  on days Raman gives no caution.
- **A repeat never costs a day.** The writer is asked to rewrite, up to four rounds; what is left is
  published and logged. Refusing the day would hand it to the backup writer, which repeats more.
- **History is fetched by the job that runs no agent**, so the writer never holds storage credentials.

Not changed: the side panel, the remedy, and the eight lines (the owner's choices of 2026-11-09).

## 2027-01-01: the nightly writer's own trial, and what it changed

The writer the nightly job really uses (`claude-sonnet-5-5`) wrote 30 and 31 December, all twelve
signs, both languages, publishing nothing. Two blind AI readers per language counted 3.3 repeated
messages a day in English and 3.7 in Hindi (published readings: 8.8 and 7.5). The mark is 3, so it
was not released.

What still repeated was the STATE of the day and not the advice: "strength is low", "work and money
go well". In English such pairs averaged 3.2 a reading. Three causes, three changes:

- The message told the writer to name a hard (or good) day plainly on every such day. It now says so
  only on the day the tone changes.
- Nothing checked states. `rashifal_memory.STATES` does now: at most one may come back from
  yesterday, and at most one piece of advice (it was two).
- A theme could move from one line to another overnight ("have the courage to say it"). All eight
  lines now turn together, in an order where no theme is on any line two days running.

Also: each angle is given in everyday words, because the bare word was copied ("Home has an artistic
side"), and at most two of the eight lines may open on "if" (55 of 96 Hindi lines did).

**A limit worth knowing:** a first-time visitor on the second of two hard days is not told in words
that the day is hard. The counts beside the reading still show it, and the reading may not say the
opposite.

**Second trial, the same day, on two fresh days (31 December and 1 January).** Passed: 1.0 repeated
messages a day in English and 0.2 in Hindi, against 9.2 and 8.0 in the published readings read beside
them. Clear, believable and natural-sounding Hindi were level or better. Two blind AI readers per
language, all twelve signs; no native reader has checked the Hindi.

`claude-code-action` refuses to run on a branch whose workflow file differs from `main`'s, so both
trials ran under `main`'s file with the new instructions carried in the brief. The changed workflow
itself first runs in full after the merge; its history step was seen to work (14 of 14 readings).

