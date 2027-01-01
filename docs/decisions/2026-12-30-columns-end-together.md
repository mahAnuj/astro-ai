# The two columns of the home page end together

- **Date:** 2026-12-30
- **PR / issue:** the PR that adds this file. No issue: the owner sent a picture in chat.

Owner, 2026-12-30: *"also check how is hero section having this empty space, so the layout has some issue"*. On his screen the left half
of the first section was empty for about 700px while the right half went on.

## Cause

The right column holds a short birth form for a new visitor and the much taller "Your charts" box for a visitor with saved charts. The
2027 card stood under either one. Under the form it fills the column. Under the box it added 460px that nothing on the left matched.
Every check had opened the page as a new visitor.

## Decided

- With saved charts, the 2027 card is a band under both columns, from 768px up. On a phone nothing changes: form or charts, 2027, sky.
- Without a chart it stays under the form. As a band there it would leave the hole on the other side.
- After the campaign's last day (31 January 2027) a new visitor's form would stand alone, so then the introduction and its three facts
  stand under it.
- The left column's closing shloka sits at the end of the column, so a small difference opens above its rule and not under it.
- The list of other saved charts shows two rows and a half on a computer, one and a half on a tablet, and scrolls. At ten charts, the most a visitor can save, the form
  below it gives way to one line, so the list shows six rows and a half instead.
- On the panchang, moonrise and moonset take the whole row, instead of standing alone beside an empty cell.
- On the kundli, the text beside the chart is centred on it for the same reason.

## Kept from coming back

`scripts/verify_empty_columns.py` opens 17 views as each kind of visitor (0, 1, 3, 9 and 10 charts, and the campaign over) at five
widths in both languages, and fails any column with nothing in it for more than 280px. It leaves out lists of cards, whose last row may
be short, and the articles, whose right margin is kept for meanings.
It ends every finite animation before it measures: a kundli's four tiles fade in from nothing, and once a slow run measured them in
that moment (#2396).

Rejected: shortening the form that adds a chart by hiding it behind a button, because a form stays in sight (owner, 2026-12-29).
