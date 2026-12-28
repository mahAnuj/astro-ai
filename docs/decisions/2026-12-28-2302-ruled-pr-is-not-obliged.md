# A PR chief ruled on at its current head is not an obliged action, and a routed `blocked-on-owner:` ruling counts as a ruling

- **Date:** 2026-12-28
- **PR / issue:** #2302 (the half of #2296 that did not ship)

## Why, measured

On 2026-12-27 `uv run python scripts/detect_stalls.py` printed "PR #2136: chief already ruled
at this head" and `OBLIGED_ACTIONS=1` in the same run. #2296 only `continue`d past the derived
`steward-ineffective` row; the underlying `pr-conflicting` stall (`agent_pushable: true`) stayed
in `obliged_actions()`, and `agent-steward.yml`'s accountability step woke chief again. Separately,
PR #2109 (head `53008bee`, chief ruled 2026-12-23) printed a fresh `human-owned-stall`: its ruling
comment was posted by `claude` and its first line was `blocked-on-owner:`, which is how `chief.md`
tells chief to open a routed hold, while `chief_ruled_at_head` required `**chief`.

**Chosen.** The two `ruled_at_head` branches in `find_stalls` mark the underlying stall
`chief_ruled`; `obliged_actions` drops a push-kind stall so marked. The stall stays listed.
`boundary-hold-clearable` is never dropped by the mark. `chief_ruled_at_head` accepts either opener
in `_RULING_OPENERS`, with the trusted-author gate and the head match unchanged. A push changes the
head and re-arms both.

**Rejected.** Changing `chief.md` so a routed ruling opens `**chief ruling`: `.claude/` is not this
change's to edit, and the detector should recognise what chief is already told to write. Widening the
author list: nothing new is trusted.
