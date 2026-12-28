# An agent run that wrote nothing is red, and `claude_args` opens with a flag

- **Date:** 2026-12-28
- **PR / issue:** this PR

## Why, measured

The owner, 2026-12-28: *"I want you to make sure loop is working as expected"*.

Four agent steps in a row ended green with nothing written, and no alert fired:

| run | step | tool calls refused |
|---|---|---|
| Dec 24, agent-design 51689096308 | the audit | 7 |
| Dec 25, agent-sync 51858102495 | the sync, then chief's review | 5, 11 |
| Dec 27, agent-sync 52162640548 | chief's Sunday review | 14 |

So the week of Dec 28 had no growth goals, last week had no score, and every planner went on reading chief's
guidance of Dec 22.

**The cause is two changes that only fail together.**

1. *Since mid November five workflows ran with none of their flags.* Their `claude_args` opened with a comment.
   The action strips a line that starts with `#`, and until 2026-11-10 that worked: agent-design and
   agent-discover had the same leading comment and kept every flag. On 2026-11-12 the action made auto mode its
   default, and from 11-13 the same text lost everything. The pattern fits one reading: where a step sets no
   `allowed_bots`, the action now puts its own mode in front of our text, so the comment no longer starts its
   line, is not stripped, and hides what follows (read from the runs, not from the action's source). #1174 then
   gave agent-sync, -infra and -research the same leading comment on 11-17. Each run prints the options it really
   used: those five had no `maxTurns`, `allowedTools` or `disallowedTools`. The steps with `allowed_bots`
   (measure, prioritise, steward, work) and the ones with no comment (rashifal-generate, the /ask audit) had them.
   For six weeks nothing visible broke, because auto mode lets most calls through. It also means those five ran
   without their deny lists.
2. *Since 2026-12-23 the secret scrub (#2114) is on in agent-sync and agent-design* (and in four
   workflows that kept their flags: measure, prioritise, steward, rashifal-generate). With it on, auto mode does
   not apply, so a call that no rule allows is refused, and there were no rules. The same scrub in the workflows
   that kept their flags refuses nothing it should not.

**The decision:**
- Comments sit above `claude_args`, never on its first line. `tests/test_claude_action_permission_mode.py` fails
  a step whose arguments do not open with a flag.
- `scripts/agent_left_nothing.py` runs right after the agent in agent-design, -infra, -research and -sync. It
  fails the run when the file it was asked for is missing, and names the tools that were refused, never the
  command (for Bash, the program when it is a known one). agent-discover and agent-prioritise already failed on a missing report.
- A Tuesday or Friday review sets this week's goals when the week has none, so one bad Sunday no longer costs a week.

**Nothing is loosened.** The scrub stays as it is, and the five workflows get their own deny lists back.

**Rejected:**
- *Turning the scrub off where it broke.* It exposed the fault; it is not the fault.
- *Printing the agents' full output to see what was refused.* The logs are public.

## Tokens

0 on the site. One more GitHub read in each agent-sync run. The five workflows also get `--effort high` back, so
their Claude use may rise; read it in `measurements/claude_usage.json`.
