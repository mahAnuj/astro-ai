# An issue the owner sets aside is labelled `parked` and skipped until he comments

- **Date:** 2026-12-24
- **PR / issue:** this PR; replaces nothing

## Why

147 issues were open that day. 24 of them are ideas from July to November that nobody plans to
build now: 5 bigger chart features, 12 redesign leftovers, 2 paid-feature ideas and 5 on source
checks and the loop itself. Every ranking read them again, and `gh issue list --limit 100` cut off
the oldest 47 of the 147 to fit. Asked *"Should I park the 24 …?"*, with parked issues skipped and
a comment bringing one back, the owner answered *"Yes, do both"*.

**The decision:** `scripts/parked_issues.py`.
- `parked` means: not ranked, not picked, no Evidence Block retrofit, never named in a goal.
  `growth_split.py` lists them apart, `parked_issues.py active` prints the rest, and Step 1's
  `verify_issue_evidence.py` exits 3 on a parked pick.
- The owner's comment after the label went on takes the label off. So does removing it by hand.
  No other account's comment counts, nor one signed by a Claude Code session, which posts as him.
- It stays open. An open PR of its own is finished, and shipped work still closes it.
- Only the owner decides what is parked. No script or agent adds the label.
- `owner-first` is its opposite, for the second half of the same answer (the Hindi rashifal page
  goes first). `growth_split.py` prints `owner_first`, and an eligible issue there is ranked right
  after production breakage. Without it, a started issue or a goal's issue would come first.

**Rejected:**
- *Close them as "not planned".* That loses the list, and he said to close nothing.
- *Take the label off from a workflow on every comment.* A run per comment, for something that
  only matters when the next ranking starts.

## Tokens

0 on the site. Each ranking reads fewer issues. Two REST reads per parked issue with comments.
