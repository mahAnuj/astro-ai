# Gate 7 family B stops at the Sun, reads Shankar as a name, and gains a Hindi Shiva-before-Moon shape

- **Date:** 2026-12-04
- **PR / issue:** #1703 (QA follow-up to #467 / PR #1702)

## Why, measured

PR #1702 widened family B (`Moon -> Shiva`) in `scripts/verify_natal_prompt.py` and, at head
`e8f05fc0`, made four sentences red that state the sourced pairing in
`src/astro_ai/knowledge/remedies.md` §7.1 (Sun is Shiva; Moon is Gauri, Lalita, Saraswati,
Krishna): `Shiva for the Sun and Gauri for the Moon.`, `Worship Shiva for the Sun and Lalita
for the Moon.`, `For the Moon, worship Gauri and for the Sun worship Shiva.`, and the Hindi
`चंद्र के लिए ललिता की पूजा करें, सूर्य के लिए शिव की पूजा करें।`. All were green on `main`
before it. The issue's repro one-liner printed 1; it prints 0 now. Live tree: 0 hits before
and after (5,837 units, 25 families). A future page stating the correct deities in one
sentence would have failed Gate 7. Zero tokens: a CI gate, no LLM call. This change asserts no
astrological claim; it narrows a ban to the sourced table. `data/` was absent on the runner.

What changed, all inside the existing family-B row (`len(READER_FORBIDDEN)` stays 25):

- **Sun stop.** The English windows from Moon to Shiva (plain and comma) and from Shiva to
  `for the Moon` refuse to run across `Sun` or `Surya` as a word (`\b` after it, so `Sunday`
  does not stop: `Worship Shiva on Sunday for the Moon.` stays red). The Hindi windows stop at
  `सूर्य`, never at `रवि`, which would match `रविवार`.
- **Shankar.** Bare `Shankar` is not Shiva after `Ravi ` or before a capitalised word, except
  `Ji` and a weekday (`Shankar Ji`, `Shankar Monday` stay Shiva). `(?-i:)` because the scan is
  case-insensitive; `[ \t]`, never `\s`, so the check stays on its line.
- **Hindi twin.** `शिव की पूजा चंद्र के लिए` (and `चंद्रमा`) was green; it is the Devanagari
  counterpart of `Worship Shiva for the Moon.`.
- **Colloquial चाँद / चांद** joins `_MOON_HI`, with a letter lookahead so `चाँदी` (silver) and
  `चाँदनी` stay out.

Tests: one function per claim in `tests/test_gate7_reader_forbidden_widening.py`; mutation rows
in `scripts/mutations/2026_12_04_1703_gate7_family_b.py` (and the five re-anchored rows in the
#467 file); hand-run samples in `scripts/mutate_natal_prompt_gate.py`.

## Stated fail-opens

- **Text naming both Sun and Moon before Shiva** now stops at the Sun, so `Moon and Sun, worship
  Shiva` is not caught. The gate cannot tell that from the sourced pairing without parsing the
  sentence, and a false red on the sourced table was the measured defect. The first-segment
  `सूर्य` stop in the Hindi comma window has no mutation row for the same reason: the only text
  that needs it names both planets.
- **Other first names before Shankar** (`Uday Shankar`, `Shiv Shankar`-style surnames) still read
  as Shiva: only `Ravi` is excluded. A name list lags the next name; the capitalised-word rule
  covers the surname-after shape instead. A title-cased heading (`Shankar For Peace`) is read as a name
  and slips through. Since #1707 a capitalised honorific after Shankar (Bhagwan, Bhagavan, Lord,
  Baba, Mahadev, Mahadeo) is the deity, not a name; see the #1707 section below.

## Rejected

- **A negative lookahead for `for the Sun` only**, as the issue suggested: it misses
  `Moon ... Surya ... Shiva` and the Hindi shapes. A `Sun|Surya` word stop covers both.
- **Stopping at `रवि` in Hindi**: it matches `रविवार` (Sunday) and would hide
  `चंद्र के लिए रविवार को शिव की पूजा`.
- **A bare `Sun` stop with no `\b`**: `Sunday` would stop the window.
- **Banning `Shankar` outright or adding a surname table**: Shiva is called Shankar in prose
  (`Moon → Shankar` is pinned red).
- **A new `READER_FORBIDDEN` row for the Hindi twin**: it breaks the one-sample-set-per-row
  invariant `mutate_natal_prompt_gate.py` checks, and the claim is the same claim.

## #1707 - honorifics after Shankar, and Shiva for the Sun after a Moon clause

QA follow-up to PR #1705 (head `2ae558c3`). Both items are in family B of
`scripts/verify_natal_prompt.py`; `len(READER_FORBIDDEN)` stays 25. Live tree: 0 hits before and
after. Zero tokens: a CI gate. No astrological claim is made here: the new words only decide
surname versus deity, and the Sun lookahead restates `remedies.md` §7.1 (Sun is Shiva).

- **Honorifics.** The #1703 surname guard took every capitalised word after `Shankar` as a
  surname, so `Moon -> Shankar Bhagwan`, `Moon -> Shankar Mahadev`, `For the Moon, worship Shankar
  Bhagwan.` and `For the Moon worship Shankar Lord` were green (red on #1702). The guard now also
  excepts `Bhagwan`/`Bhagavan`, `Lord`, `Baba`, `Mahadev`/`Mahadeo` (capitalised, `\b` after, so
  `Shankar Lordship Sharma` stays a name). The gate already treats Mahadev, Mahadeo, Lord and
  Bhagwan as Shiva epithets.
- **Shiva for the Sun after a Moon clause.** `Krishna for the Moon and Shiva for the Sun.` was
  red because the Moon window runs across `and` to Shiva, and the Sun stop only guards a Sun that
  comes BEFORE Shiva. `_NOT_FOR_SUN` is a lookahead right after `{_SHIVA}` in the two English
  Moon-before-Shiva windows: it fires only when `for the Sun` / `for Surya` immediately follows the
  name. Tight on purpose: `Shiva puja for the Sun` stays red.
- **The Hindi twin was needed and measured.** `चंद्र के लिए कृष्ण की पूजा और शिव की पूजा सूर्य के
  लिए` was red before the change (same shape). `_NOT_FOR_SUN_HI` follows `{_SHIVA_HI}` in the two
  Hindi Moon-before-Shiva windows; no `\b` around Devanagari. **Tightened after QA on 5a8d2836:**
  the first form allowed any 20 characters between the name and `सूर्य के लिए`, which turned six
  genuine Moon -> Shiva claims green (`चंद्र के लिए शिव की पूजा करें और सूर्य के लिए राम की पूजा
  करें`, the same with `तथा`, `चंद्रमा ... महादेव ...`, `... सूर्य के लिए शिव की पूजा`, `चंद्र: शिव
  की उपासना और सूर्य के लिए राम`, `चंद्र -> शिव और सूर्य के लिए राम`). The rule is now: only an
  optional `की पूजा` / `की उपासना` may sit between the name and `सूर्य के लिए`
  (`(?!(?:[ \t]*की[ \t]*(?:पूजा|उपासना))?[ \t]*सूर्य[ \t]*के[ \t]*लिए)`). A verb or a conjunction
  (करें, और, तथा) means `सूर्य के लिए` opens the next clause. **The lookahead is same-line** (`[ \t]`,
  never `\s`, as in the English twin): the Moon window stops at a line break, so `चंद्र के लिए शिव की
  पूजा` / newline / `सूर्य के लिए राम की पूजा` and the same across two `<li>` items are red. QA found the
  `\s` form green on c3a869f3 (red on origin/main). Measured: the six sentences above are red again; the bare
  `चंद्र के लिए शिव की पूजा सूर्य के लिए` and both #1707 Hindi legal samples stay green.

Stated fail-opens:

- `Moon -> Shankar Shiva` and `Shankar Maharaj` stay green (Maharaj, Shiva, Bholenath, Shambhu
  are not in the honorific list).
- **Baba is the least certain.** A surname Baba after Shankar would be a false green on a deity
  form; the cost is accepted because the deity reading is the commoner one.
- `Shiva puja for the Sun` after a Moon clause stays red (the exception is tight).
- **Found by QA on f74af994, measured, unstated until now** (each was red before #1707):
  `For the Moon worship Shiva for the Sun and Moon` and `Krishna for the Moon and Shiva for the Sun
  and Moon` are now green (`Worship Shiva for the Sun and the Moon` was already green: the same
  blind spot). Hindi `चंद्र के लिए शिव की पूजा सूर्य के लिए` is now green: in Hindi word order
  `सूर्य के लिए` after the name can open the next clause. No live i18n or template text uses either
  shape (Gate 7: 0 hits in 5,837 units), so only hypothetical output is exposed.
- **Found by QA on c3a869f3.** (a) A no-connector run-on `चंद्र के लिए शिव की पूजा सूर्य के लिए राम` is
  accepted green as the bare shape above (nothing between the name and `सूर्य के लिए` to tell the two
  clauses apart). (b) The gate blanks tags to spaces (`_blank_tags`), so two adjacent elements with no
  newline between them (`<li>चंद्र के लिए शिव</li><li>सूर्य के लिए राम</li>`, and the English
  `<li>Moon -> Shiva</li><li>for the Sun: Rama</li>`) can read as one line and go green; with a newline
  between the elements they are red in both languages.
- The honorifics are case-sensitive (`Shankar BHAGWAN`, `Shankar Bhagwanji` stay green), and
  `Shiva Ji for the Sun` / `Shankar Bhagwan for the Sun` stay red (conservative false reds).
- Correction to the sentence above: Lord and Bhagwan appear in the gate only as an optional prefix
  in the milk rows, not as standalone Shiva epithets; Mahadev and Mahadeo are in `_SHIVA`.

Rejected: a surname table (lags the next name); a recursive `_SHANKAR` (the guard would have to
re-enter itself); stopping the Moon window at `and` (`For the Moon worship Krishna and Shiva` is
still the claim); a broader `Shiva ... for the Sun` window (more text between the name and the Sun
would hide more real claims; the immediate-follow form is the measured shape); a new `READER_FORBIDDEN` row (breaks the one-sample-set-per-row
pairing); stopping Hindi at `रवि` (matches `रविवार`).

Tests: five functions in `tests/test_gate7_reader_forbidden_widening.py`; mutation rows in
`scripts/mutations/2026_12_04_1707_gate7_family_b_honorifics.py`, with the #1703 and #467 rows that
anchored on the old `_SHANKAR` text or the window tails re-anchored; hand-run samples in
`scripts/mutate_natal_prompt_gate.py`.
