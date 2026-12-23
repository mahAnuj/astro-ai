"""Session workflow PR of 2026-12-08: /prioritise waits for its sub-agent, five exports reach
the analyst (#1437, #1448, #1534, #953, #1364), #1518's last rename-blind diff, #1288's
paginated marker read. Exercised by tests/test_measure_exports_wired.py. One area file."""

MUTATIONS = [
    ("prioritise: the foreground-dispatch instruction is dropped",
     ".github/workflows/agent-prioritise.yml",
     "            with `run_in_background: false`, wait for its full report, and write\n",
     "            and write\n",
     "test_prioritise_does_its_own_work_and_cannot_background_a_sub_agent"),
    ("measure: the cohort export is never run",
     ".github/workflows/agent-measure.yml",
     "          uv run python scripts/fetch_ga4.py --days 28 --cohorts > /tmp/ga4-cohorts.json \\\n",
     "          true \\\n",
     "test_each_export_runs_non_fatally_and_reaches_the_analyst_and_the_commit"),
    ("measure: the five new exports never reach measurements/",
     ".github/workflows/agent-measure.yml",
     "          cp -f /tmp/gsc-query-page.json /tmp/gsc-page-daily.json /tmp/ga4-page-locations.json \\\n",
     "          cp -f /tmp/gsc-page-daily.json /tmp/ga4-page-locations.json \\\n",
     "test_each_export_runs_non_fatally_and_reaches_the_analyst_and_the_commit"),
    ("#1518: pr-gates' prompts diff follows renames again",
     ".github/workflows/pr-gates.yml",
     # Re-anchored 2026-12-23: the step now diffs a PATH LIST (`"${paths[@]}"`)
     # rather than `src/astro_ai/prompts/` literally, so the old anchor stopped
     # resolving. `--no-renames` is the thing #1518 is about and it is unchanged.
     "            git diff --name-only --no-renames origin/main...HEAD -- \"${paths[@]}\"\n",
     "            git diff --name-only origin/main...HEAD -- \"${paths[@]}\"\n",
     "test_the_prompts_diff_lists_both_sides_of_a_rename"),
    ("#1288: a failed marker read counts as zero and wakes chief again",
     ".github/workflows/agent-merge.yml",
     "                  | awk '/^FAILED$/ {bad=1; next} NF {n++} END {if (bad) print \"unreadable\"; else print n+0}')\n",
     "                  | awk 'NF {n++} END {print n+0}')\n",
     "test_the_chief_woken_marker_is_counted_across_every_page"),
]
