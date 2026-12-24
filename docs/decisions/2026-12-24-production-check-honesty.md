# The production check waits only for commits that deploy, and a slice never closes its issue

- **Date:** 2026-12-24
- **PR / issue:** this PR; closes #341, #447, #423

## Why, measured

The owner asked for the workflow fixes the loop cannot push (2026-12-24: *"Do the workflow fixes"*).

- **#341.** `verify-production` waited for `/health` to report its own commit. A commit overtaken by a
  later merge never appears there, and one that touches only `measurements/` is never built. Each
  such run waited 12 minutes and went red over a healthy site: 4 runs from 10-13 to 12-10 (38333011428,
  42868967144, 48153434043, 48460296281).
- **#447.** `close-on-evidence` reads closing words anywhere in a PR body, prose included. #405 closed on
  "part 1 of 4", and #385 and #1774 on slices whose bodies said they do not close it.
- **#423.** Two gates were excluded from `pr-gates` "because they belong in verify-production", and
  never put there. They ran nowhere from October.

**The decision:**
- The wait also ends when the commit serving **contains** this one, or when everything between them is
  under `measurements/`. An unreadable answer keeps waiting, and a timeout still fails.
- A measurements-only run hands `close-on-evidence` the commit that serves.
- A `partial/` branch never closes its own number or anything its body `refs`. An `issue/` branch still
  closes on `closes` even beside a `refs` (#1579).
- `verify_english_surface` joins `pr-gates`. It reads head tags, not prose, so it needs no LLM. Its 32
  pages match the baseline with no key once the two "no reading today" 503 titles count as one.
- `verify_hindi_surface` runs in the weekly production check only. On a merge, a wording slip would
  stop an unrelated issue from closing.

**Rejected:**
- *Lengthen the 12-minute wait.* No wait is long enough for a commit that never deploys.
- *Read the words PARTIAL or "part N of M".* The branch name already says it, and prose is the defect.
- *Drop the live assertions that repeat a tree gate (#282, item 3).* It removes checks to save 4 seconds.

## Tokens

0 expected. The weekly Hindi read hits pages `rashifal-generate.yml` wrote the day before. If all 12
were missing it would be about 40,000 input tokens, once a week.
