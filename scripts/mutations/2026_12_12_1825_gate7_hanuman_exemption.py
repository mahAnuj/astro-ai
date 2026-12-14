"""#1825: Gate 7 family C's Hanuman exemption is a shape (label sentence + later route
sentence, bounded span), not "popular|folk" and "Mars" anywhere on the line.

2026-12-12. Each row reverts ONE fragment of `_labelled_honestly` or the constants above it in
scripts/verify_natal_prompt.py and names the test in tests/test_gate7_hanuman_exemption.py
that must go red."""

_F = "scripts/verify_natal_prompt.py"
_T = "tests/test_gate7_hanuman_exemption.py"

MUTATIONS = [
    ("#1825 C: _LABEL is the bare word popular|folk again, so 'not scripture, whatever popular opinion says' is a label",
     _F,
     'r"\\b(?:is|are|as|called|calls\\s+it)\\s+an?\\s+(?:popular|folk)(?:\\s+[\\w-]+){0,2}"\n'
     '    r"\\s+(?:tradition|practice|belief|custom)\\b", re.IGNORECASE)',
     'r"popular|folk", re.IGNORECASE)',
     "test_a_denial_and_a_route_without_a_label_are_red"),
    ("#1825 C: the label sentence no longer needs the denial, so 'classical Saturn remedy, a popular tradition' passes",
     _F,
     'if _LABEL.search(t) and _DISCLAIM.search(t)]',
     'if _LABEL.search(t)]',
     "test_label_and_route_without_a_denial_of_classical_status_are_red"),
    ("#1825 C: _ROUTE is the bare name Mars again, so 'Mars is a planet.' counts as the route sentence",
     _F,
     'r"\\b(?:through|via)\\s+Mars\\b|\\bMars\\s+(?:carries|with)\\s+Saturnine\\b", re.IGNORECASE)',
     'r"\\bMars\\b", re.IGNORECASE)',
     "test_a_label_and_denial_without_a_later_route_sentence_are_red"),
    ("#1825 C: the route sentence may precede the label, so 'runs through Mars' before the label passes",
     _F,
     '            if m > l:\n',
     '            if True:\n',
     "test_a_label_and_denial_without_a_later_route_sentence_are_red"),
    ("#1825 C: the exemption covers the whole line, so a wrong sentence appended to the honest paragraph is green",
     _F,
     'lo, hi = max(l - 1, 0), min(m + 1, len(sents) - 1)',
     'lo, hi = 0, len(sents) - 1',
     "test_a_wrong_sentence_appended_to_the_honest_paragraph_stays_red"),
    ("#1825 C: the span reaches the whole line backwards, so a wrong sentence PREPENDED to the honest paragraph is green",
     _F,
     'lo, hi = max(l - 1, 0), min(m + 1, len(sents) - 1)',
     'lo, hi = 0, min(m + 1, len(sents) - 1)',
     "test_a_wrong_sentence_prepended_to_the_honest_paragraph_stays_red"),
    ("#1825 C: the span reaches the end of the line, so a wrong sentence two past the route sentence is green",
     _F,
     'lo, hi = max(l - 1, 0), min(m + 1, len(sents) - 1)',
     'lo, hi = max(l - 1, 0), len(sents) - 1',
     "test_the_span_is_bounded_so_a_distant_line_sentence_is_red"),
    ("#1825 C: the span starts at the label, so the honest paragraph's lead-in sentence is red on the live page",
     _F,
     'lo, hi = max(l - 1, 0), min(m + 1, len(sents) - 1)',
     'lo, hi = l, min(m + 1, len(sents) - 1)',
     "test_the_honest_paragraph_is_green_and_matches_the_live_page"),
    ("#1825 C: _labelled_honestly is the old two-keyword test again, so 'not folk at all. Mars has nothing to do with it.' is green",
     _F,
     '    pos = start - a\n',
     '    return all(re.search(p, line, flags=re.IGNORECASE) for p in (r"popular|folk", r"\\bMars\\b"))\n'
     '    pos = start - a\n',
     "test_both_keywords_in_a_contradicting_sentence_are_red"),
]
