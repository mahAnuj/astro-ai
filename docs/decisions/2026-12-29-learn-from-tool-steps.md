# The biggest loss inside a tool or a sign-up becomes one task

- **Date:** 2026-12-29
- **PR / issue:** this PR; extends `2026-12-29-every-gap-has-an-owner.md`

## Why

The owner, 2026-12-29, as new Analytics fields began to count: *"also ensure that the information from new events is
also used to learn and fix things"*. `signup` says that 1 in 540 engaged sessions joins the daily email. It cannot say
whether the box is never shown, never opened or fails on sending, and those are three different fixes.

**The decision:**
- `measurements/ga4-funnels.json` holds, per tool or sign-up, the sessions that reached each step, and the first full
  day it counted. `scripts/growth_path.py` turns every two neighbouring steps into a row with a rate and a target.
- **One is asked about per discovery run:** the one that loses the most sessions, in a funnel nobody is changing.
  It is answered like a stage of the path (an issue with the target, or a date and a reason), with the same red run and
  the same `growth-gap` alarm when it is not.
- **Scored on the same number.** Every step is written to `funnels` in `growth.json`. The analyst scores the shipped fix
  there, once, and `scripts/collect_lessons.py` already carries its HIT or MISS into `measurements/lessons.md`, which
  the planners read before choosing work.
- **Not measured is never zero.** A window starts no earlier than the field's first day. A step needs 40 sessions, 14
  days and a target within 20 points before it is asked about, so the first one can come up around 2027-01-15.

**Rejected:**
- *An issue for every weak step.* Five tools would file ten issues on the first day, most on a handful of visits.
- *Ranking by the lowest rate.* A box shown to 45 people would outrank one that loses 400.

## Tokens

0 on the site and on Groq. The file is a few hundred tokens for the discovery run and the analyst.
