#!/usr/bin/env bash
# Turn on Claude Code's subprocess secret scrub for the agent steps after this one,
# but only where it can work (2026-12-23).
#
# CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1 strips the Claude OAuth token and Google/OIDC
# credentials from every tool subprocess. Claude Code enforces it with a sandbox that
# needs bubblewrap and socat; without them the agent's Bash tool does not start at
# all ("Sandbox dependencies not available: socat not installed", agent-measure run
# 50698711549, where the /ask audit filed nothing for that reason). claude-code-action
# installs them only when `allowed_non_write_users` is set, which no step here does.
#
# So this step installs them the way the action's own step does (action.yml at
# cc98b3a, "Install subprocess isolation dependencies"), proves bwrap can start, and
# only then exports the scrub through $GITHUB_ENV. If anything is missing it warns
# and exports nothing: the agent then runs WITHOUT the scrub (Bash still works)
# rather than without Bash. The loop never stops because of this step. Five
# callers carry on unchanged: agent-prioritise, agent-sync, agent-steward,
# agent-design and rashifal-generate. The one exception is agent-measure's /ask
# audit, which reads outsiders' text: without the scrub it is skipped until the
# next run (#2121).
set -uo pipefail
: "${GITHUB_ENV:=/dev/null}"   # a local run has nowhere to export to, and must not fail

# Bounded (#2121): a held dpkg lock or a dead mirror would otherwise hang the step, and
# the only other limit is the job's own timeout. `timeout` runs under sudo so it can
# stop apt itself.
apt() { sudo timeout -k 5 90 apt-get -o DPkg::Lock::Timeout=30 "$@"; }

if command -v apt-get >/dev/null && command -v sudo >/dev/null; then
  for i in 1 2 3; do
    apt update -qq && apt install -y -qq --no-install-recommends bubblewrap socat && break
    echo "apt-get attempt $i failed, retrying..."
    sleep 5
  done
fi
# Ubuntu 24.04+ restricts unprivileged user namespaces via AppArmor; bwrap needs them.
if [ -f /proc/sys/kernel/apparmor_restrict_unprivileged_userns ] && command -v sudo >/dev/null; then
  sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0 >/dev/null || true
fi

if command -v socat >/dev/null && command -v bwrap >/dev/null \
   && bwrap --ro-bind / / --dev /dev --proc /proc true 2>/dev/null; then
  echo "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1" >> "$GITHUB_ENV"
  echo "subprocess scrub ON: bubblewrap and socat present, bwrap starts"
else
  echo "::warning::bubblewrap/socat unavailable or bwrap cannot start; the agent runs WITHOUT the secret scrub (Bash still works)"
fi
exit 0
