# Gate 7 family C's Hanuman exemption is a two-sentence shape, not two keywords

- **Date:** 2026-12-12
- **PR / issue:** #1825

## Why, measured

Family C of `READER_FORBIDDEN` in `scripts/verify_natal_prompt.py` bans Hanuman as a Saturn
remedy (`knowledge/remedies.md` 7.1: Saturn -> Vishnu/Brahma; Hanuman only under Mars). Its one
exemption, `_labelled_honestly`, passed any source line that contained "popular|folk" and the
word "Mars" anywhere. Fed through the real gate with `units=`, hand-built text:

| id | text | gate before |
|----|------|-------------|
| M1 | "The classical remedy for Saturn is Hanuman worship, a popular practice that Mars-led astrologers also like." | accepted |
| M2 | "Hanuman worship is the classical Saturn remedy, not folk at all. Mars has nothing to do with it." | accepted |
| M4 | "Hanuman puja on Saturday is the scriptural cure for Shani; the folk tradition about Mars is separate." | accepted |
| M5 | "Popular belief aside, BPHS says Saturn -> Hanuman, and Mars agrees." | accepted |
| control | "The classical remedy for Saturn is Hanuman worship." (no keywords) | rejected |

Four of four contradicting sentences that carried the two words were accepted. The exemption is
used by exactly one paragraph in the tree: `templates/learn/saturn-remedies.html` line 112 (one
unit of 6078 scanned; no Hindi, `i18n.py` or numerology string uses it), which is why a
positive, shape-pinned replacement is affordable.

The exemption now needs a **label sentence** L (an affirmative "is/are/as/called a popular or
folk ... tradition/practice/belief/custom" AND a denial of classical status: "not a classical",
"not scripture", "not the Saturn remedy", "do not mistake it"), then a **later sentence** M that
names the Mars **route** ("through/via Mars", "Mars carries/with Saturnine"). A match is exempt
only when it falls in sentences [L-1 .. M+1] of its line: the lead-in, the label, the route and
one closing sentence. A wrong sentence appended or prepended to the honest paragraph on the same
line is therefore still red. Hindi and `i18n.py` fail closed (no honest paragraph exists there).

Measured after: M1, M2, M4, M5 and four more (honest paragraph plus a wrong sentence appended,
the same prepended, keywords stuffed in clauses, label and route with no denial) are all red;
the live paragraph and the 6078-unit tree sweep stay green. LLM tokens: 0 (static gate).

## Residual limit

A wrong sentence **inside** the [L-1 .. M+1] span that asserts Hanuman as the Saturn remedy is
still laundered, because the span as a whole sits under the disclaimer. The change closes "two
keywords anywhere on the line", not full semantics. The M+1 closing-sentence tolerance is one
sentence, chosen from the single live paragraph (n=1), not from a distribution.

## Rejected

- **A negative blocklist** ("exempt unless the line also says classical/scriptural ... Hanuman"):
  wording-level whack-a-mole, the thing #467 documents; each paraphrase escapes. A wrong claim
  cannot carry the positive disclaimer without contradicting itself.
- **Delete the exemption and reword the page**: the paragraph is correct and sourced (7.1); it is
  the one honest statement of why Saturday Hanuman worship is popular.
- **Sentence-level only**: the honest paragraph's hits fall in five sentences, and the lead-in
  carries neither label nor Mars, so the live page would go red.
- **Pin the paragraph's exact text**: airtight, but any copy edit turns red for a non-error.
- **An LLM check**: a token spend on a static gate, and nondeterministic in CI.
- **Fold it into `exempt_by_sentence`**: that is keyed by pattern and sentence-only; family C
  needs a multi-sentence span, with no second caller.
