# Gate 9: a /learn page may not point at a practice it has no heading for

- **Date:** 2026-12-11
- **PR / issue:** #464

## Why, measured

Gate 7 asks "does this string appear?". #451 round 3 pasted `monthly service is sufficient`
back onto a fixed page and `verify_natal_prompt.py` stayed green: the defect is a relation
(this text names a practice, its page has no section for it), which no single regex sees.
An FAQ answer renders twice, in the accordion and in the FAQPage JSON-LD, so a dangling
pointer there is also a wrong answer detached from the page in a search result.

**What was built.** `gate_9_no_dangling_page_references` in `scripts/verify_natal_prompt.py`
(no new module; one function, two helpers `learn_pages` / `learn_faq_strings`, and the
constants). Two constructions, each a closed phrase list:

- a POINTER: "the | this | that | see (the)" + up to two words + a practice noun + optional
  "section/list/table/box/note" + optional "described/mentioned/..." + a point word
  (above, earlier, below, later, on this page, in this page/article/guide);
- a SUFFICIENCY claim: a frequency (monthly, weekly, daily, ... once-a-X) + optional word +
  a practice noun or `service`/`fasting`/`recitation` + optional "is/are/..." +
  sufficient/enough/adequate. The repro in the issue is this shape, not a pointer: "a monthly
  service is sufficient" has no above/below, so a pointer-only rule would have left the one
  named mutant green.

**The referent is a heading (`<h2>`-`<h4>`) of the same article, never a body word.** Measured
on the Ketu page: its headings name no service or puja, but line 131 says "worldly service",
so a body-keyword test stays green on the repro. That is exactly the false sense of safety the
issue describes. Direction counts for templates: `above`/`earlier` needs a heading before the
phrase, `below`/`later` one after it; `on this page` and sufficiency accept any heading, and so
does an FAQ string (it has no position in the body). A heading matches on the first four letters
of the noun, with `pooja`->`puja`, `jaap`->`japa`, `yagya`->`yajna`.

**Excluded nouns.** `remedies` and `practices` are the page's own subject and sit in nearly
every remedies heading, so they would find a referent trivially; `path`, `service` (as a
pointer noun) and `gem` are ordinary words ("career path below", "government service").
`service` is allowed only after a frequency.

**Live measurement (2026-12-11).** 86 templates, 440 FAQs (880 question and answer strings),
2 referring phrases, 0 dangling: `diwali-muhurat-2026.html:40` "the Lakshmi Puja below" and
`mars-remedies.html:85` "see mantra section below", both satisfied by a later heading. There is
nothing to fix in any page's text. A broader first draft (generic nouns, "X section
above/below", gemstone) found 25 pointers with 2 false positives
(`manglik-remedies.html` "the seven practices below"; `saturn-remedies.html` "see gemstone
section above" whose heading says "Blue sapphire"); the loosest sweep ("above/below/this page")
found ~280 hits, nearly all legitimate. That is why the list is closed.

**Recall limit, stated.** The gate catches exactly the constructions above. It does not catch a
dangling reference worded another way, a Hindi pointer (no Hindi pointer word was checked),
`summary` / `seo_description` / `festival_registry.py` / i18n text, or a referent that is a
synonym of the heading (it would be a false positive, fixed by adding the alias).

**Gate fails closed**: no pages, no FAQ strings, or an FAQ slug with no template is red with a
"checking nothing" message, the same family as Gate 7. Cost: 0 LLM tokens, 0 GCS reads, CI
only (not in the Docker image), well under 1 s.

## Rejected

- Keyword presence in the page body (the Ketu "worldly service" case above).
- NLP, dependency parsing, an LLM judge: non-deterministic, costs tokens or a dependency, and
  cannot be mutation-tested.
- A generic "X section above/below" rule: 9 live pointers, 1 false positive, needs an alias
  table, and no live defect to justify it. Revisit when a real dangling section pointer ships.
- Treat every FAQ pointer word as an error: 4 live FAQ answers (`rahu-remedies`,
  `ketu-remedies`, `surya-sun-remedies`) say "in this guide / on this page / above". They are
  fine on the page and detach in the JSON-LD; rewriting them to stand alone is a product
  decision for the owner, not a gate.
- Extending Gate 7's `READER_FORBIDDEN`: a pattern cannot know a page's headings.
- A new `verify_*.py`: it would change the architecture-counts row and `pre_qa_check` for no
  benefit.
- Section `id=` as a referent: 1 `id=` in 86 templates.
- The Hanuman-exemption keyword check (also in #464): a different failure shape
  (`_labelled_honestly` is satisfiable by a sentence that says the opposite), needing its own
  false-positive sweep; deferred to its own issue.
