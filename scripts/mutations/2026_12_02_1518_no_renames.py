"""#1518: the remaining `git diff --name-only` readers must see a rename as a delete plus an add."""

MUTATIONS = [
    ("prompt eval: rename detection is left on, so a renamed-away prompt's old name is never evaluated",
     "scripts/eval_prompts.py",
     'git("diff", "--name-only", "--no-renames", f"{base}...HEAD"',
     'git("diff", "--name-only", f"{base}...HEAD"',
     "test_eval_prompts_sees_the_old_name_of_a_renamed_prompt"),
    ("mutation harness scoper: rename detection is left on, so a moved harness is scoped instead of running every row",
     "scripts/mutate_behaviour_suite.py",
     '["git", "diff", "--name-only", "--no-renames", base, "HEAD"]',
     '["git", "diff", "--name-only", base, "HEAD"]',
     "test_the_mutation_harness_scoper_sees_both_sides_of_a_rename"),
    ("relaxation gate: rename detection is left on, so a renamed detector escapes rule 7",
     "scripts/verify_no_relaxation.py",
     'git("diff", "--name-only", "--no-renames",',
     'git("diff", "--name-only",',
     "test_the_relaxation_gate_sees_both_sides_of_a_rename"),
]
