# /hi/learn/rashifal-2027/ gives each area a plain reading, rendered from the same items as the English page

- **Date:** 2026-12-22
- **PR / issue:** #2073 (the Hindi slice, the last one; the English slice is `2026-12-22-2073-rashifal-readings.md`, PR #2077), and #2075 item 1 (the translation disclosure). Native review of the Hindi is **not** done here: it is tracked in #2079.

## Why, measured

The Hindi hub still answered each area with the legacy placement-and-verdict paragraph. Measured on origin/main 8eabe71b: 20 of 72
blocks said "बताने को कुछ नहीं है", 12 folds said "क्षेत्र के बारे में कथन नहीं", "पूर्वानुमान" stood in two places, every sign's six
blocks sat behind one closed `<details>`, and the owner had already said the English page "still reads same". #2077 fixed the
English page; this slice does the same in Hindi, from the astro-auditor's Hindi ruling of 2026-12-22.

**What the page does now.** Per sign: the `<h3>` (still no id), a four-sentence summary under its own `<h4>`, then six `<h4>`
areas, each a paragraph of two to four sentences followed by ONE closed Source `<details>` holding the quoted per-house results
and, where the block prints an aspect or an overlay, the transit-rule line. The page also gains a top note, "इस पृष्ठ को कैसे पढ़ें",
which links the personal-year page through `chart_href(request, '/yearly')`.

| measured on the rendered page (TestClient) | before (8eabe71b) | after | delta |
|---|---|---|---|
| `/hi/learn/rashifal-2027/` bytes | 244,715 | 378,281 | +133,566 (+54.6%) |
| same, `gzip -9` | 44,892 | 48,825 | +3,933 (+8.8%) |
| `templates/hi/rashifal-2027.html` bytes | 122,387 | 256,437 | +134,050 |
| same, `gzip -9` | 10,833 | 14,786 | +3,953 |
| `/learn/rashifal-2027/` bytes, `gzip -9` | 269,072, 50,536 | 269,072, 50,536 | 0 (byte-identical) |
| "बताने को कुछ नहीं" / "कथन नहीं" / "अपने शब्द" on the page | 20 / 12 / 1 | 0 / 0 / 0 | |
| "पूर्वानुमान" on the page | 2 | 1 (the table intro, outside the area region; see Risks) | -1 |
| "अनुवाद" on the page | 0 | 74 (intro 1, top note 1, 72 Source summaries) | +74 |
| "दुर्दशा" / "उपक्रमों" / "साझेदारी" on the page | 6 / 3 / 14 | 0 / 0 / 0 | |
| `<h4>` / closed Source folds in the article | 72 / 12 | 84 / 72 | |

The weight ceilings the architect set were gzip 62,000 B and raw 400,000 B for the rendered Hindi page; the page is at 48,825 and
378,281. The raw growth is Devanagari at three bytes a character; gzip is low because the clauses repeat. **Tokens: 0 per request,
0 per day.** Static HTML pasted from a test emitter: no LLM call, no GCS read, no runtime ephemeris, no new service.

## How it is held: one structure, two renderers

The English `_block` is split in `tests/test_rashifal_2027_claims.py` into `_block_items` (which items a block has, in planet
order; the overlay priority and its first-condition-wins rule; the four-sentence cap that leaves Aries Health's overlay out; the
rest sentence and its true-by-recomputation assert) and a thin English renderer. The summary's facts are exposed as
`_summary_facts`. **The English page is unchanged and proved so**: the emitter's stdout and stderr diff empty before and after the
split, and the English template and the rendered page are byte-identical (269,072 B). The Hindi emitter in
`tests/test_rashifal_2027_hi_claims.py` renders the SAME items through Hindi clause tables keyed by the same ids (`_HI_E1` x 27,
`_HI_E2_CLAUSE`, `_HI_E2_ADDON`, `_HI_OVERLAY`, `_HI_S_REST`, `_hi_summary_parts`). Its output is pasted into the template, never
hand-edited; the one hand-typed block is the top note.

Drift between the two languages is caught by four proofs in the new `tests/test_rashifal_2027_hi_readings_2073.py`, which types the
ruling a SECOND time (`_T_*`) and compares the PAGE with it, not with the emitter's tables:

1. **Key alignment, both ways.** The Hindi tables' keys equal the keys of the English independently typed tables (27 clauses,
   the two aspect clauses, 5 add-ons, 4 overlays); the emitter's tables equal the typed copies.
2. **Concept lexicon, both ways.** A closed table of 84 concepts (English pattern, Hindi alternatives) is applied to every English
   clause and its Hindi twin; the SET of concepts must be equal and every leftover word must be in a small stoplist. It catches an
   omitted concept, an added one and a swapped polarity (हानि for लाभ); a test proves it is not vacuous. **It checks content, not
   idiom, grammar or tone**: that is the native review.
3. **Item sequence on the page.** All 72 blocks parse back (strict grammar, anything else raises) to the oracle's items, with the
   typed clause, the mixed tail on exactly the 3 mixed cells, 8 rest sentences on exactly the English page's 8 blocks, 11 overlays,
   19 aspect-only blocks, and 12 summaries with the counts, verbs and dates the tables give. The rewritten
   `test_hindi_area_blocks_say_what_the_english_blocks_say_as_a_strict_subset` (name kept for the test-count floor) compares the
   Hindi items with the items parsed from the English PAGE.
4. **Source line.** Each Hindi occupation sentence resolves (planet, house) -> English clause -> Raman's verbatim result -> its line
   in `knowledge/vedic_reference.md` (section 2A-quater, re-read by heading; Jupiter L3193-3204, Saturn L3210-3221, nodes L3236-3247),
   and the Hindi Source frame carries the typed Hindi quote for the same cell. The aspect sentences resolve through the typed 12 x 12
   table, and the rule line through Rao 25.3 (L1044).

Eleven tests are added (6,639 -> 6,650 by `verify_test_floor.py`, 0 removed); the rewritten ones keep their names. Mutation rows:
29 new in `scripts/mutations/2026_12_22_2073_hindi_readings.py`. Of the 31 rows in the two older Hindi files that no longer anchored, 27 were re-anchored on the new
text (the 'verdict printed in a block' row now swaps a clause concept instead) and 4 were retired with the reason written in the file (the nothing-to-report sentence in two Aries Marriage rows and a Gemini Health row, and the Marriage count; the two caveat rows were re-pointed at the disclosure, not dropped). The anchor
pre-flight passes at 6,643 rows (6,618 before). `mutate_behaviour_suite.py --changed-since origin/main`: 289 of 289 caught. It
reported 3 mis-pointed rows (caught, but by another test than the one named): two were mine (the emitter-table rows named the
lexicon tests; they now name the key-alignment test and each was run red against it by hand) and one is older and not touched
here (`#1920: the hub drops its link to the personal 12-month outlook`, whose named test passes with the link removed since #2077;
the English template is unchanged by this slice). The full sweep was not re-run after the re-pointing.

## What the astro-auditor ruled (2026-12-22)

- Every English clause id has a Hindi rendering; the Hindi adds no astrological claim. The Source quotes for Jupiter 6 and Jupiter
  11 change: **दुर्दशा -> संताप** (दुर्दशा means a ruined state of affairs, an external plight, and reads harder than "misery") and
  **उपक्रमों -> "हाथ में लिए गए कार्यों"** (उपक्रम reads as a corporate or public-sector undertaking). The ripple was done in
  `_HI_RAMAN`, the typed `_T_HI_RAMAN`, `UNREVIEWED_FRAME_WORDS`, the template frames and the mutation rows. The 2026-12-22
  decision record `2026-12-22-1978-hindi-raman-results.md` is left as written; this record supersedes its doubt-word list.
- **The heading is "विवाह और रिश्ते"**, not "विवाह और साझेदारी": the English moved from "partnerships" to "relationships" (the 7th
  row of `vedic_reference.md` 5A.2, "Spouse, marital bliss, relationships", L867), and साझेदारी means a business partnership.
  Fallback if a native reader dislikes रिश्ते: "विवाह और संबंध". The internal key stays "Marriage and partnerships".
- **दुर्भाग्य is allowed, by exact count 4.** It is Raman's own word for Saturn in the 9th ("misfortune"), and on `_HI_BANNED`. It
  appears in the two Source frames and the two reading sentences for Saturn in the 9th (Cancer Luck, Leo Luck), attributed, not
  asserted. The wording test strips each exact string (the frame twice, the reading sentence twice, found from the sky), runs the
  UNCHANGED ban list over the rest, and a fifth occurrence, or one in a heading, summary, aspect sentence or overlay, stays red.
  `_HI_BANNED` is not edited and बदक़िस्मती is not substituted.
- **#2075 (the disclosure).** The English words "in its own words" are gone: the intro's second paragraph and every Source
  `<summary>` ("स्रोत (हिंदी अनुवाद)") say the quoted phrases are OUR Hindi rendering (अनुवाद) of the English text of the classical
  book, not the book's own Hindi. A visitor who opens a fold from a deep link never saw the intro, hence both places. The
  disclosure is about translation, not review status. Items 2 (a tracking issue) and 3 (quotes checked only against section
  2A-quater, not the book) of #2075 are: item 2 is #2079, item 3 is a standing limitation recorded here and in #2079.

## Not checked, and not done

- **`data/` was ABSENT on this runner.** The 27 Raman cells, the 4 add-ons and the overlays are checked only against
  `knowledge/vedic_reference.md` (section 2A-quater; 25.3; 5A.2 L861-872; Rao 7.3.5 L3517-3521), `knowledge/aspects.md` and
  `knowledge/grahas.md`, never against Raman's or Rao's book. The Hindi is the auditor's rendering of English clauses already ruled.
- **The Hindi is NOT reviewed by a native reader.** **The owner's request ("owner reviews the Hindi before merge") is not satisfied
  by this slice.** Native review is tracked in #2079; the page goes live unread by a native reader unless the owner reads first. No
  `needs-human-review` label was planned; PR #2080 carried it and `chief` cleared it, as that PR's body says (corrected in #2085,
  the earlier wording said the opposite). `chief` still cannot supply a native read, so native review stays tracked in #2079.
- **Words with no whole-word i18n precedent** (the ruling's section 4, plus words measured here), listed in
  `UNREVIEWED_FRAME_WORDS` and asserted to still have none: संताप, कठोरता, बेचैनी, उदासी, अप्रसन्नता, मनमुटाव, कहासुनी, निरुत्साह,
  कुंठा, सौम्य, प्रतीक, रिश्ते, "हाथ में लिए", सूचित, "के रूप में धन के बाहर जाने", "साथ ही", "बदलाव की तारीख़ें", काफ़ी, कार्यों,
  दृष्टि, परंपरा, देरी, बोझ, मन, अनुवाद. The ruling called दृष्टि and परंपरा precedented; as whole words they are not (only
  दृष्टिकोण is), so they are listed. The ruling listed शून्य as new; it has one whole-word precedent and is on the precedent list.
- **Higher doubt (the auditor's `[REVIEW]`):** पुरस्कार (implies a prize; प्रतिफल is the alternative), अलगाव (unspecified in the
  source; वियोग stays barred), "तक पहुँच" (standard for "access to"), मुनाफ़ा beside लाभ, बड़ा कष्ट (भारी कष्ट is the alternative),
  उदासी, अप्रसन्नता, बेचैनी (चिंता is "worry", never "anxiety"), कहासुनी (बहस is the alternative), मनमुटाव, कठोरता, निरुत्साह (never
  अवसाद, now on the barred list for the area region), कुंठा, "स्वाभाविक सौम्य ग्रह" (नैसर्गिक is the traditional word), "का प्रतीक
  है" (कारक is avoided because the English avoids "karaka"), सूचित, व्यवसाय for "career", रिश्ते.
- **Flags from the ruling, unchanged.** F1: the English says "the natural benefic", which reads as the only one (it is one of
  several, `grahas.md` L50-53); the Hindi says "a" and is correct, the English should follow in a separate English change. F2: the
  rest sentence says "these houses" on the five one-house Marriage blocks, and the Hindi mirrors it (इन भावों). F3: the overlay
  softens Rao's "mental depression" to "low spirits"; the Hindi never says अवसाद. F5: `aspects.md` L126-130 (Saturn in the 12th)
  is wrong and is not used. F6: Rao's worked marriage-transit examples count from the Lagna, the page counts from the Moon sign.
- **Not covered by the ruling, so left as it was (resolved by #2082, below):** the table intro paragraph still says "घटनाओं का पूर्वानुमान नहीं"
  (the English table intro was reworded in #2077 to "not a statement about events"). It sits outside the life-area region, which
  is where the retired wording is pinned absent; a Hindi rewording needs a ruling.
- **#2082 follow-ups, 2026-12-25.** The astro-auditor ruled the Hindi table intro: "अनुकूल और अनुकूल नहीं तालिका की भावों की गिनती हैं,
  घटनाओं का पूर्वानुमान नहीं।" becomes "अनुकूल या अनुकूल नहीं का अर्थ केवल इतना है कि शास्त्रीय तालिका उस भाव को ऐसा गिनती है; यह
  घटनाओं का पूर्वानुमान नहीं है।" It is the auditor's wording, not reviewed by a native reader (#2079). The issue's metric
  (the substring "घटनाओं का पूर्वानुमान नहीं" going 1 to 0) was wrong: the new sentence ends "...नहीं है", so that substring stays at 1;
  the true check is that the old sentence goes 1 to 0 and the new one is present once. The meta description now names the six life
  areas. The `#1920` mutation row for the closing link to the 12-month outlook was caught by a different test because the "How to
  read this page" callout carries the same link; the named test now pins the link in the closing section where the row removes it.
- **Saturn as a karaka of the 6th ("service"), ruled correct, pages unchanged.** `knowledge/houses.md` L194 lists "Saturn (service,
  chronic illness)" for the 6th; `knowledge/grahas.md` L85 gives Saturn "service" and L102 calls Saturn the servant (bhritya).
  `vedic_reference.md` 5A.2 (L861-872) is the single-planet naisargika table and lists Mars (enemies) alone for the 6th; it is a
  different table and states no rival for service, so the two do not conflict. The page follows `houses.md`.
- **Not done:** no post-deploy GA4 read (the issue's metric is read 28 days after deploy), no `ARCHITECTURE.md` edit (no section-1
  count is typed here; `verify_architecture_counts.py` passes; section 10 is frozen), no English lastmod bump (the gate refuses a
  header newer than the merge base's when the English body is unchanged), the Hindi JSON-LD `dateModified` stays 2026-12-22.

## Rejected

- **Hand-written parallel Hindi with no shared structure.** It would duplicate the cap, the overlay priority and the rest rule;
  drift would be found in QA, not by a test.
- **A Hindi table in `src/` read at request time.** A request-path import for static text with no second caller.
- **Machine or LLM translation, at build or request time.** Not deterministic, spends tokens, and cannot be pinned by a test.
- **An "unreviewed" banner on the page.** It hurts trust and indexing for a disclosure the PR and #2079 already carry; the visible
  disclosure is the अनुवाद clause.
- **Keeping the per-sign closed `<details>`.** It hides the readings the issue exists to show; the Source fold is per area, next to
  the sentence it backs.
- **A size gate for `/hi/learn/` pages.** Out of scope, and a base-template change would turn it red for unrelated reasons.

## Risks

- **Idiom, grammar and register are unchecked.** The lexicon proves the concepts, not the Hindi. Where a clause already contains an
  internal "से" (the mixed and "separation" cells) the ruling calls it deliberate; a native reader may disagree.
- **Read-aloud.** Blunt Raman quotes sit inside `.speakable-body`; flagged for `chief` in #2072 and #2077, unchanged here.
- **The Saturn-in-7th overlay is never printed on the 2027 data** (Jupiter's overlays win the priority on the two blocks that fit
  both); its Hindi is pinned by the tables and the lexicon, not by a page occurrence.
- **Whether Google weights closed `<details>` text** (#2019 item 2) is still open; the Source folds inherit it.
