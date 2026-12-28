"""A ruling by chief at the PR's current head stops re-waking chief (#2296).

PR #2136 (head ad062c1a) and PR #2109 each carried a chief ruling at the exact
head, and `steward-ineffective` / `human-owned-stall` kept waking chief anyway."""

MUTATIONS = [
    ("detect_stalls: a chief ruling at the head no longer stops steward-ineffective",
     "scripts/detect_stalls.py",
     '            if ruled_at_head(st["pr"]):\n                print(f"  (PR #{st[\'pr\']}: chief already ruled at this head -- not "\n                      "waking',
     '            if False:\n                print(f"  (PR #{st[\'pr\']}: chief already ruled at this head -- not "\n                      "waking',
     "test_a_chief_ruling_at_the_current_head_stops_steward_ineffective"),
    ("detect_stalls: a chief ruling at the head no longer stops human-owned-stall",
     "scripts/detect_stalls.py",
     '            if ruled_at_head(st["pr"]):\n                print(f"  (PR #{st[\'pr\']}: chief already ruled at this head -- not "\n                      "re-routing',
     '            if False:\n                print(f"  (PR #{st[\'pr\']}: chief already ruled at this head -- not "\n                      "re-routing',
     "test_a_ruling_also_stops_human_owned_stall"),
    ("detect_stalls: a ruling at ANY head silences the wake (head not compared)",
     "scripts/detect_stalls.py",
     '    named = re.compile(rf"{re.escape(head)}|\\bhead\\s+`?{re.escape(short)}")',
     '    named = re.compile(r"")',
     "test_a_ruling_at_an_older_head_still_fires"),
    ("detect_stalls: the ruling's author is not checked",
     "scripts/detect_stalls.py",
     '        if (isinstance(c, dict) and c.get("u") in _VERDICT_AUTHORS\n                and str(c.get("f")',
     '        if (isinstance(c, dict)\n                and str(c.get("f")',
     "test_a_chief_look_alike_from_an_untrusted_author_does_not_silence_it"),
    ("detect_stalls: any comment naming the head silences the wake (**chief prefix dropped)",
     "scripts/detect_stalls.py",
     '                and str(c.get("f") or "").startswith(_RULING_OPENERS)\n',
     '',
     "test_a_comment_not_starting_with_chief_does_not_silence_it"),
]
