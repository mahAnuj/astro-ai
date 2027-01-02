"""prompteval watches the message builders (2026-12-23). tests/test_prompteval_watches_builders.py.

The gate's failure mode is a green run that evaluated nothing, so the rows
break the path list and the reporting rather than any computation.
"""

_F = ".github/workflows/pr-gates.yml"

MUTATIONS = [
    # The defect itself, restored: only the .txt files are watched, so a PR that
    # changes what the model receives through llm.py sails past a green gate.
    ("prompteval: the trigger narrows back to the prompt files alone",
     _F, "    src/astro_ai/prompts/\n    src/astro_ai/llm.py\n"
         "    src/astro_ai/knowledge_lookup.py\n",
     "    src/astro_ai/prompts/\n",
     "test_the_message_builders_are_watched"),

    # The knowledge renderer drops out on its own -- the natal remedy block and
    # the rashifal Moon line both come from this file.
    ("prompteval: the knowledge renderer stops being watched",
     _F, "    src/astro_ai/knowledge_lookup.py\n", "",
     "test_the_message_builders_are_watched"),

    # Widening the list must not cost the files it already had.
    ("prompteval: the prompt files themselves stop being watched",
     _F, "    src/astro_ai/prompts/\n", "",
     "test_the_prompt_files_are_still_watched"),

    # A gate that fires but does not say what fired leaves a reader unable to
    # tell which file bought a 45-minute eval.
    ("prompteval: the triggering file is no longer named in the log",
     _F, '            git diff --name-only --no-renames origin/main...HEAD -- "${paths[@]}"',
     '            echo "something changed"',
     "test_a_changed_builder_sets_changed_true"),

    # THE SECOND GATE, and the one widening the first alone would have missed.
    # `scope` forces code=true when a watched file differs; the eval's own step
    # is gated on that code=true. A narrower list here silently disables the
    # eval for the difference, and both jobs still go green.
    ("prompteval: the scope gate goes back to watching only the prompt files",
     _F, '          if git diff --quiet origin/main...HEAD -- "${prompt_paths[@]}"; then',
     "          if git diff --quiet origin/main...HEAD -- src/astro_ai/prompts/; then",
     "test_one_list_serves_both_the_scope_gate_and_the_eval_gate"),
]
