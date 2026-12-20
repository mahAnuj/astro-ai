# verify_workflows skips heredoc bodies and gains `[last-command]` and `[gnu-regex]` checks

- **Date:** 2026-12-20
- **PR / issue:** #317

## Why, measured

- `strip_shell_comments` had no heredoc handling: a bare apostrophe in a heredoc body
  ("don't") opened a quote that never closed, so every later comment stayed in and a prose
  mention of `steps.<id>.outputs` in a comment read as a self-reference. Bodies are now
  skipped but kept verbatim, because GitHub interpolates `${{ }}` inside them and a heredoc
  can be a script that runs later. Across the 167 `run:` blocks the stripped text changes
  in 2 (both inside heredoc bodies: `main-red-report.yml`, `verify-production.yml`).
- A step ending on `[ test ] && action` exits 1 when the test is false, and `set -e` does
  not help. New check 6 flags it; `agent-sync.yml:341` ends `|| true` and is clean.
- `\+` / `\?` in a sed/grep basic regex is GNU-only. New check 7 flags it unless an ERE,
  PCRE or fixed-string flag is present. Both checks start at 0 findings on all 19 workflows.
- Rejected: flagging `\+` anywhere in a `run:` block (it appears in two comments and would
  be the false positive the harness already warns about); blanking heredoc bodies (check 1
  would stop seeing `${{ }}` inside them).
- Not caught, stated in the gate's docstring: a final `if`/`for`/`{ }` body ending in
  `[ ] && x`, `\+` inside multi-line quoted scripts or sed replacements, `\|`, and
  variable-built heredoc delimiters.
