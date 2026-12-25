# Vedic Astrology Reference — Classical Texts & Modern Practice

> **Purpose.** This file is the canonical knowledge base for the LLM when
> generating Kundali readings, Manglik panels, Sade Sati explanations, and
> dasha interpretations. It is curated from classical Jyotish texts (BPHS,
> Mansagari, Phaladeepika, Jataka Parijata, Saravali, Brihat Jataka) and
> cross-checked against widely-accepted modern practice.
>
> **How to use.** When a chart panel flags a dosha or yoga, the LLM should
> cite the rule and its source from this file rather than inventing
> generic statements. When in doubt, prefer the conservative classical
> reading over modern WhatsApp-forward dramatizations.
>
> **What this file is NOT.** Not a replacement for the chart computation
> in `chart.py`. The code decides *what is true* about the chart; this
> file decides *what to say about it* in a grounded, defensible way.

---

## 1. Mangal Dosha (Manglik / Kuja Dosha)

### 1.1 Definition (classical)

Mars placed in the **1st, 2nd, 4th, 7th, 8th, or 12th house** — measured
from **Lagna, from Chandra (Moon), or from Shukra (Venus)** — creates
Mangal Dosha. The 7th and 8th are considered most serious because they
directly govern marriage and longevity of the spouse.

> Source: *Brihat Parashara Hora Shastra* (BPHS), chapter on Vivaha
> (Marriage); *Mansagari*, Mangal Dosha prakaran; *Jataka Parijata*
> chapters on marriage.

### 1.2 The term "Angshik Manglik" — be careful

"Angshik Manglik" (अंशिक मांगलिक — partial Manglik) is a **modern Hindi
astrology term**, not a classical Sanskrit one. The classical equivalent
is **Mangal Dosha Bhanga** ("breaking" of the dosha) or **Parihara**
("mitigation"). When writing readings, prefer one of:

- "Mangal Dosha is present but cancelled by …" (when a full cancellation
  rule applies)
- "Mangal Dosha is present but its effect is reduced by …" (when only
  mitigation applies)

Do NOT say "this is Angshik Manglik" as if quoting a classical category —
it is a colloquialism, not scripture.

### 1.3 Cancellation rules (Mangal Dosha Bhanga Yogas)

These rules are compiled from *Mansagari*, *Jataka Parijata*, *Phaladeepika*,
*Muhurtha Chintamani*, and consolidated by Jagannath Hora's classical
rule-set. Each rule is tagged **cancels** (dosha is fully nullified) or
**mitigates** (effect is softened, not removed).

#### A. Sign-based

| # | Rule | Effect | Primary source |
|---|---|---|---|
| 1 | Mars in **own sign** (Aries / Scorpio) in a Manglik house | cancels | Jataka Parijata |
| 2 | Mars **exalted** (Capricorn) in a Manglik house | cancels | Jataka Parijata |
| 3 | Mars **debilitated** (Cancer) in a Manglik house | cancels (debated) | Jataka Chandrika |
| 4 | Mars in **movable signs** (Aries, Cancer, Libra, Capricorn) when placed in 1/2/4/7/8/12 | cancels | Jataka Parijata (explicit Sanskrit verse) |
| 5 | Mars in signs of **Jupiter** (Sagittarius, Pisces) or **Venus** (Taurus, Libra) — friendly to relationships | mitigates | Classical consensus |

#### B. Benefic-aspect & conjunction

| # | Rule | Effect | Primary source |
|---|---|---|---|
| 6 | **Jupiter aspects Mars** (Guru drishti on Kuja) | cancels — primary classical cancellation | Multiple texts |
| 7 | Jupiter aspects the 7th house OR the 7th lord | cancels | Classical |
| 8 | Venus aspects or conjuncts Mars | mitigates → cancels | Classical |
| 9 | Strong Moon aspects Mars | mitigates | Classical (mixed weight) |
| 10 | Mars **conjunct Jupiter** in the same house | cancels (full neutralization of marital disturbance) | Jataka Parijata |
| 11 | Mars conjunct Mercury | mitigates | Lesser-cited classical |

#### C. Ascendant-specific exclusions

| # | Rule | Effect | Primary source |
|---|---|---|---|
| 12 | **Cancer Lagna** — Mars rules 5th (trikona) + 10th (kendra), becomes **Yogakaraka**; cannot simultaneously be a dosha-source | EXCLUDED from Manglik diagnosis | Jataka Parijata + Muhurtha Chintamani |
| 13 | **Leo Lagna** — Mars rules 4th (kendra) + 9th (trikona); Yogakaraka principle applies | EXCLUDED | Jataka Parijata + Muhurtha Chintamani |
| 14 | **Aries Lagna**, Mars in 1st (own sign) | cancels | Classical |
| 15 | **Scorpio Lagna**, Mars in 8th (own sign) | mitigates → cancels | Classical |
| 16 | **Sagittarius / Pisces Lagna**, Mars in 12th (own sign) | mitigates | Regional |

#### D. Weakness-based

| # | Rule | Effect | Primary source |
|---|---|---|---|
| 17 | **Retrograde Mars** in dosha house | character changed (internalized), not cancelled — DISPUTED | Classical (contested) |
| 18 | **Combust Mars** (within ~6° of Sun) | cancels (Mars loses functional strength) | Classical matching practice |
| 19 | Mars in enemy signs (Gemini, Virgo) | mitigates | Lesser-cited |

#### E. Mutual cancellation

| # | Rule | Effect | Primary source |
|---|---|---|---|
| 20 | **Both partners are Manglik** | cancels for the marriage match | One held antidote list (Raman, `grahas.md` §12.4, line 3642): both partners Manglik cancels, **no severity condition**. The comparable-severity condition is Shubh Bhagya's own (`matching._severity_comparable`), not scripture |

#### F. EXPLICITLY REJECTED — folk myth, NOT classical

| # | Folk rule | Reality |
|---|---|---|
| 21 | "Manglik dosha weakens after age 28" | **NO classical text states this.** It is a modern folk claim. Do NOT cite it. |
| 22 | "Manglik must marry a banana tree / pot first" | Modern remedial folk practice, not in BPHS/Mansagari/Phaladeepika. Cite as cultural practice if at all, NOT as scripture. |
| 23 | "Manglik = bad temper and abusive spouse, guaranteed" | Gross over-reading. Classical texts speak of "marital disturbance" or "early widowhood risk" probabilistically, NOT character determinism. |

### 1.4 How to phrase Manglik in a reading

**Severity ladder for the LLM:**

1. **Manglik present + cancellation rule applies** → "Mangal Dosha is technically present (Mars in [house] from [reference]) but cancelled by [specific rule], so it should not be treated as an obstacle to marriage. Per [text], this is a recognized Mangal Dosha Bhanga Yoga."
2. **Manglik present + mitigation only** → "Mangal Dosha is present and softened by [rule]. The classical effect is reduced but worth knowing — see Section 1.5 on practical guidance."
3. **Manglik present + no cancellation** → "Mangal Dosha is present in your chart (Mars in [houses]). Per [text], this traditionally indicates [specific effect — delay, mismatch, etc.]. Practical guidance: see Section 1.5."

**Avoid:**
- "Manglik means your marriage will fail" — false and harmful
- "You must marry a tree" — folk, not scripture
- "Manglik is cured at 28" — folk, not scripture

### 1.5 Practical / remedial guidance (classical)

- **Match with another Manglik** — one held antidote list (Raman, `grahas.md` §12.4, line 3642) says the dosha is cancelled when both partners carry it, with no severity condition (see rule 20). Shubh Bhagya adds its own comparable-severity condition; it is our convention, not scripture.
- **Recitation of Hanuman Chalisa / Mangal stotra** — Mars's adhidevata. Traditional, low-risk, devotional.
- **Donation on Tuesday** — toor daal (a dark yellow lentil), Rao's grain for Mars (§34.3, line 19341, plain `pdftotext`). **The earlier "red lentils (masoor dal)" was UNSOURCED** — `red lentil` and `masoor` are 0 hits across all 94,019 lines of the 14-book corpus (#398); red cloth and sweets are likewise not in Rao and stay unsourced. The weekday is also not Rao's: he ties a planet's own weekday to mantra recitation and first wearing a gemstone, not to charity (`remedies.md` §12 row 11).
- **Coral (moonga) gemstone** — ONLY after a competent astrologer reviews the whole chart. Wearing coral without analysis can amplify Mars if Mars is not actually benefic for the chart. Default LLM stance: suggest consultation, do not prescribe.

---

### 1.6 Rao's textbook does not treat Mangal Dosha at all — measured 2026-10-17 (#191)

**This is an absence finding on the corpus's canonical Vedic authority, and it
bears directly on §1.3 rule 18 (combust Mars), on §1.1's severity claim, and on
`chart.py`'s three-tier severity grading.**

Measured against `data/vedic_astro_textbook.pdf` (P.V.R. Narasimha Rao, *Vedic
Astrology: An Integrated Approach*), plain `pdftotext`, **20,669 lines** — the
fingerprint `SOURCES.md` records:

| term | hits in Rao's textbook |
|---|---|
| `kuja` | **0** |
| `dosha` / `dosa` / `dosham` | **0** |
| `mangal` | **3**, none of them a dosha — line 5476 `Chandra-Mangala Yoga`, line 5828 `Guru-Mangala Yoga`, line 19876 *"Mangal sutra worn by a lady"* |
| `ashtama` | **0** |

So **the book this repo treats as its canonical Vedic authority contains no
Manglik / Kuja-dosha doctrine whatsoever** — no definition, no house list, no
cancellation set, no severity grading. He has a 36-section predictive apparatus
and a marriage-timing method (§5.5 here, Rao §16.5 and §31.4) and never invokes
the dosha.

That is not evidence the dosha is fake. It is evidence that **Rao cannot be
cited for anything about it**, including for anything the shipped code does,
and that the doctrine reaches this product only through books we hold in
weaker form or do not hold at all.

**What the corpus actually holds on Kuja dosha**, re-measured 2026-10-17 across
**14 books, 94,019 `-layout` lines** (`scripts/corpus_search.py "kuja dosha"`):

| Book | hits | What it gives |
|---|---|---|
| Vasudev, *Astrology* (`Astrology-e-book-compressed.pdf`) | **11** | A full discussion — and a hostile one |
| Raman, *Muhurtha or Electional Astrology* (1948) | **7** | The "ANTIDOTES FOR KUJA DOSHA" list — see `grahas.md` §12.4 |
| Rao, *Vedic Astrology: An Integrated Approach* | **0** | — |
| Rao, *Lessons on Vedic Astrology* Vol. I | **0** | — |
| everything else | 0 | — |

#### 1.6.1 Vasudev's treatment — the house list, and his rejection of the cancellations

Vasudev, *Astrology* (Chennareddy Vasudev), section *"The excessive unwanted
importance of 'Kuja Dosham'"*, printed pp. **90–94**, `-layout` lines
**2566–2695** (heading at 2566). `Astrology-e-book-compressed.pdf` is `-layout` 4,558 lines /
plain 5,220 lines; the ranges here are **`-layout`**, matching
`corpus_search.py`'s numbering and `grahas.md` §12.4's Vasudev citations.

- **Houses** (lines 2568–2575): *"It is said that 'Kuja dosham' exists if MARS
  is placed in 2,4,7,8,12 bhavas of a horoscope. **Some include 1 bhava also.**
  Some go further and say that the above bhavas to be checked from Moon and
  Venus also. If truely checked, we won't find any body without kuja dosham.
  Hence, for our discussion, let us limit Kuja doshan from ascendant only."*
  — so **the 1st house is optional even in his own framing**, and the
  Moon/Venus references are something he explicitly declines to use.
- **He opens by denying its pedigree** (line 2568): *"The 'Kuja Dosham' is not
  to be found in the standard astrological texts."*
- **Per-house effects** (lines 2630–2662), which is the nearest thing in the
  corpus to a severity ordering: 2nd — family fights, undiplomatic speech; 4th
  — depression, dullness, family fights, *"4th mars is suitable for gain of
  lands"*; 7th — *"damages the relationship with ego, arguements, agression …
  If other malefics aspect or associate, then seperation takes place"*; 8th —
  *"very bad for women since it is a husbands location in a woman's chart … if
  aspected or associated with malefics, tries to kill the husband"*; 12th —
  bed comforts, misunderstanding, non-compatibility.
- **He rejects Mars-exclusivity** (lines 2662–2680): replace Mars with Saturn,
  Sun, Rahu or Ketu and *"similar problems at a different scale can be
  experienced"*; Sun, Saturn and Rahu are *"Terrorist Planets"* whose lone
  placement in the 7th is *"as serious as that of MARS placement"*; *"giving
  excessive importance to only MARS in the name of 'Kuja Dosham' is wrong."*
- **He rejects the cancellation rules specifically** (lines 2613–2617), already
  recorded in `grahas.md` §12.4: of a pundit who applied *"various dictums
  given in texts for compensation conditions of Kuja dosham"* — *"But these
  rules were not given by maharshis and I found them not working well in many
  circumstances."*

#### 1.6.2 Verdicts for the open findings

| Finding | Verdict | Basis |
|---|---|---|
| **Combust Mars cancels Manglik** (§1.3 rule 18, `chart.py` `mars_combust`, `effect="cancels"`, `source="Classical matching practice"`) | **still UNSOURCED, and now absent from the canonical authority too.** No change to the #218 verdict; the evidence against it is stronger | `kuja`/`dosha` = **0** in Rao's textbook (20,669 plain lines) and **0** in Rao's *Lessons*; absent from Raman's dedicated antidote list (`grahas.md` §12.4); Vasudev discusses the compensations at length and does not list it, while rejecting the whole family of them |
| **Cancellation conditions and their orbs, generally** | **UNSOURCED in Rao; CONTESTED in the corpus.** Rao gives none because he gives no dosha. Raman gives a list that does not match `chart.py`. Vasudev gives a list and then disowns it. The only quantified orb anywhere near this is Rao's **6°** for a *Raja-Yoga* association (`yogas.md` §7.4) — a different rule about a different thing | as above |
| **The severity ladder: "high" (7th/8th) / "moderate" (1st/4th/12th) / "low" (2nd)** — `chart.py:1031`, graded at `chart.py:1033–1037` | **still UNSOURCED as a ladder.** Rao does not grade it. Two parts have weak corroboration and one is positively counter-indicated | **"7th and 8th most serious"**: weakly corroborated by Vasudev's per-house prose (7th = separation at line 2648, 8th = *"tries to kill the husband"* at line 2655) — but he grades no tiers and the 8th reads worse than the 7th in his text, which is the opposite of a tie. **"1st in the moderate tier"**: counter-indicated — Vasudev's own list is 2/4/7/8/12 and the 1st is *"Some include 1 bhava also"* (line 2570). **"2nd alone is lowest"**: not stated anywhere. **The one-grade downgrade when only the Venus frame qualifies** (`chart.py`, `venus_axis_only`) is counter-indicated by a held source: Raman, *Muhurtha*, pp. 98–99, calls the dosha weak from Lagna, a little stronger from Moon and still more powerful from Venus — see §1.6.3 |
| **§1.1's "The 7th and 8th are considered most serious"**, sourced to *BPHS*, *Mansagari*, *Jataka Parijata* | **citation defect, #216 class.** All three books are absent from `data/` and absent from `fetch_corpus.py`'s registry. The claim is now *partly* traceable to Vasudev, who is present — but Vasudev is an introductory text that opens by saying the dosha is not in the standard texts, which is a different claim from the one §1.1 makes | `SOURCES.md` → "Which books our claims depend on" |

#### 1.6.3 Raman's frame-strength sentence — the Venus-axis downgrade is counter-indicated (#429)

Raman, *Muhurtha or Electional Astrology* (1948), the "Kuja Dosha" passage in
the marriage-adaptability chapter, printed pp. **98–99**, plain-text lines
**3604–3631** of `matching/raman-muhurtha-1948-electional-astrology_djvu.txt`
(the book `fetch_corpus.py` registers at **9,158** lines; the 2026-11-07 fetch
matched that count). The sentence breaks across the page, so it is on **both**
pages (line 3620 on p. 98, lines 3630–3631 on p. 99, past the running header
"ANTIDOTES FOR KUJA DOSHA"). From the book's OCR text, with its spacing noise
("refern ce", a stray asterisk) normalised and the words unchanged:

> "The Lagna represents body, the Moon mind and Venus sexual relations.
> Therefore the houses have to be reckoned with reference to all the three,
> viz., Lagna, Moon and Venus. The Dosha (evil) is considered weak when it
> exists from Lagna, a little stronger from Moon and still more powerful from
> Venus."

Two findings, and neither is a rule change:

- **The Venus-axis downgrade runs the wrong way against this source.**
  `chart.py` (`if venus_axis_only:`, right after the cancellations are reduced
  to a status) caps a Venus-only chart at `mitigated` and lowers its severity one
  grade, on the premise that the Venus frame is "weaker than the primary axes".
  The only held text that ranks the three frames ranks Venus **strongest**. That
  is not a classical grade for the code to follow either — Raman is ranking
  frames, not tiers — but the downgrade is now counter-indicated by a held
  source, not merely unsourced. The "K.N. Rao + Cheiro" attribution in that
  comment is likewise untraceable: §1.6's table lists the only two held books
  with any `kuja dosha` hit (Vasudev, Raman), and neither is named there.
- **Both held house lists are five houses, and the 1st is not in either.**
  Raman's translation of the Kerala stanza (lines 3610–3614) is *"2nd, 12th, 4th, 7th, and 8th"*;
  Vasudev lists 2/4/7/8/12 and says *"Some include 1 bhava also"* (§1.6.1). The
  code's six-house set and its "1st = moderate" tier go beyond both. Raman also
  says *"much importance need not be given to"* the dosha (the OCR garbles the
  last word; grahas.md §12.4 records the same line).

Neither book grades houses into tiers, so the severity ladder's status in the
verdict table above stands: still unsourced as a ladder.

**Provenance of this entry.** The Raman quote was first reported by the #579 QA
round and was re-checked on 2026-11-07 against the book itself, fetched with
`scripts/fetch_corpus.py --fetch` (1 of 10 registry books usable on that runner;
**Raman was the only book present** — the Vasudev and Rao PDFs downloaded but
could not be verified without `pdftotext`, so nothing in this section was
re-measured against them; the Vasudev line numbers above are as recorded in
§1.6.1). The OCR is noisy ("Dosharn", "Doslmm"); the quoted sentence is clean.

**Nothing here changes a rule.** `chart.py` and `matching.py` are untouched.

---

## 2. Sade Sati (Saturn's 7.5-year transit through 12th, 1st, 2nd from Moon)

### 2.1 Definition

Saturn transits the rashi 12th from the natal Moon (rising / **arambha**),
then the natal Moon rashi itself (peak / **madhya**), then the 2nd from
natal Moon (setting / **uttara**). Each phase ~2.5 years, total ~7.5 years.

The engine (LLM prompt and UI panel) names the phases only by position —
*rising* (12th from Moon), *peak* (over the Moon), *setting* (2nd from Moon) —
as Rao does. `arambha` / `madhya` / `uttara` are modern usage, kept in the
`/learn` articles; none is in the corpus we hold (§2.7.3), so do not present
them as classical.

> Source: *Phaladeepika* (Mantreshwara), chapters on Saturn transits;
> *Brihat Jataka* (Varahamihira); *Saravali* (Kalyana Varma).

### 2.2 Three phases — themes

| Phase | Saturn house from Moon | Theme | Common manifestations |
|---|---|---|---|
| **Arambha (rising)** | 12th | Endings, withdrawal, hidden losses | Job changes, isolation, sleep issues, financial pressure |
| **Madhya (peak)** | 1st (over natal Moon) | Identity stripped to essentials, mental burden | Self-doubt, health (especially mind/bones), relationship strain |
| **Uttara (setting)** | 2nd | Family, finances, speech under pressure | Family obligations, money discipline forced, voice/throat issues |

### 2.3 What Sade Sati is NOT

- **Not 7.5 years of unrelenting misfortune.** Classical texts describe it as a **maturity-forcing transit** — Saturn ages the native. Many people experience their biggest career achievements during Sade Sati (Saturn rewards hard work).
- **Not the same severity for everyone.** A strong natal Saturn (own/exalted/in good house) significantly softens Sade Sati. A weak/afflicted Saturn intensifies it.
- **Not always linked to bad events.** Sometimes Sade Sati simply manifests as a slow, heavy, restructuring phase — uncomfortable but constructive.

### 2.4 Ashtama Shani (separate but related)

Saturn transit through the **8th from natal Moon** is called Ashtama Shani —
~2.5 years. Distinct from Sade Sati. Often a phase of internal collapse,
hidden illness, deep introspection. Worth flagging in readings.

> Source: Classical transit literature; commonly referenced in modern
> practice (BV Raman, KN Rao).

### 2.5 Kantaka Shani

Saturn transit through the **4th from natal Moon** — pressure on home,
mother, comfort, vehicles. Less severe than Sade Sati but worth noting
if active.

### 2.6 Remedies (classical + commonly cited)

- Hanuman Chalisa daily — Saturn's specific protector deity in modern tradition
- Donation Saturday — black sesame, mustard oil, iron, dark cloth
- Service to elderly, labourers, the disabled — direct Saturn karma
- Avoid taking on new debt, new marriages, major risks during Madhya phase
- Sapphire (neelam) — **never without expert review**; a wrong sapphire can devastate within days

---

### 2.7 Sade Sati — what is sourced and what is not, measured 2026-10-17 (#191)

**§2.1 above cites *Phaladeepika*, *Brihat Jataka* and *Saravali*. None of the
three is in `data/`, and none is in `fetch_corpus.py`'s registry** — the same
#216 defect the `[BPHS]` licence was withdrawn for. What follows replaces that
citation with a book we hold, and marks what remains unsourced.

#### 2.7.1 SOURCED: the definition and the durations — Rao, *Lessons* Vol. I

`data/book1-for-CD.pdf` (P.V.R. Narasimha Rao, *Lessons on Vedic Astrology*,
Vol. I), **plain `pdftotext`, 12,244 lines**. Lesson #1, numbered note **11**,
printed p. 4, **lines 281–287**:

> *"The periods when transit Sa is posited in three signs i.e., the sign behind
> the Moon, the sign of the Mo and the sign ahead of the Mo are called
> Sade-Sati period. This period is important because Mo is the significator of
> the mind and Saturn's placement in these signs may cause much trouble to
> mind. So each Sade-sati period is for 2.5 years and the total is 7.5 years
> for one full rotation of the zodiac."*

That sources, from a book in `data/`:

- the three-sign span — **12th from Moon, Moon's own rasi, 2nd from Moon**;
- **2.5 years per phase, 7.5 years total**;
- the **rationale** — Moon is the significator of the mind, so the affliction is
  mental. §2.2's "mental burden" column is Rao's own reasoning, not ours.

#### 2.7.2 SOURCED: why a strong Saturn softens it — and how strong

Same book, Lesson #1 note **29**, printed p. 7, **lines 476–478**:

> *"If Sa is LL or Yogakaraka, it is hardly going to trouble the person even in
> a Sade Sathi Period."*

**This sources §2.3's third bullet, but narrower than §2.3 states it.** §2.3
says *"A strong natal Saturn (own/exalted/in good house) significantly softens
Sade Sati."* Rao's condition is **functional**, not dignity-based: Saturn as
**lagna lord** or as **yogakaraka** for the ascendant. Own-sign, exaltation and
"good house" are *our* generalisation and remain **UNSOURCED**. The distinction
is load-bearing — Saturn is lagna lord for Capricorn and Aquarius and
yogakaraka for Taurus and Libra, which is a specific, computable set, whereas
"strong" is not.

Note **28** on the same page (lines 474–475) gives the general frame our
dasha/transit material rests on: *"Position in the natal chart is the main
thing – shows what one has to go through in life. Transits show the time when
one has to go though it."* And note **27**: *"In which area Sa wants the native
to work hard depends upon his position in different Varga chakras."*

#### 2.7.3 UNSOURCED: every phase NAME, in both the engine's and this file's spelling

Measured with `scripts/corpus_search.py --absent` across **14 books, 94,019
`-layout` lines**:

| Term | Where it is used in this repo | Hits |
|---|---|---|
| `arohini` | formerly `chart.py` and `i18n.py` — removed from the engine (#430) | **0** (3 spellings) |
| `avarohini` | formerly `chart.py` and `i18n.py` — removed from the engine (#430) | **0** (4 spellings) |
| `arambha` | this file §2.1/§2.2, `learn_registry.py:635`, `templates/learn/career-during-sade-sati.html` | **0** (3 spellings) |
| `madhya` | this file §2.1/§2.2, the article, the registry | **1** — Raman, *Astrology for Beginners*, and not about Sade Sati |
| `uttara` | this file §2.1/§2.2, the article, the registry | 48 — **all nakshatra names** (Uttara Phalguni / Uttaraashaadha etc.), not phase names |
| `elinati` (the Telugu name) | nowhere | **0** |
| `ashtama shani` | this file §2.4 | **0** (6 spellings) |

**Rao names no phases.** He describes them positionally — *"the sign behind the
Moon, the sign of the Mo and the sign ahead of the Mo"* — and stops. So:

| Open finding | Verdict |
|---|---|
| Engine said `arohini` / `avarohini`; `knowledge/` and `/learn` say `Arambha` / `Uttara`; both sets absent from the corpus | **RESOLVED (#430) by dropping the Sanskrit from the engine.** The prompt and the UI panel now say only *rising phase* / *setting phase* (positional, as Rao does). `Arambha` / `Madhya` / `Uttara` remain in `/learn` as modern usage; no book we hold uses either set, so neither is to be presented to a reader as classical. `scripts/verify_natal_prompt.py` fails if an engine phase label is not in this section |
| The *incoherence* between the two — the same product called the same phase two different Sanskrit names on two surfaces | **Fixed (#430).** It was a consistency bug, not a sourcing one; the engine now describes the phases positionally as Rao does ("Saturn in the sign before your Moon") and carries no Sanskrit phase name but `madhya` |
| `Madhya` as the peak-phase name | **UNSOURCED for this use.** Its single corpus hit is unrelated |
| §2.4 Ashtama Shani (Saturn in the 8th from Moon, ~2.5 years), sourced to "Classical transit literature; BV Raman, KN Rao" | **UNSOURCED.** `ashtama shani` = 0 across all 14 books, and `ashtama` = 0 in Rao's textbook. KN Rao is not in `data/` and not in the registry |

**Positional description is always safe and always sourced.** "Saturn moving
through the sign before your Moon sign, then your Moon sign, then the one
after — about two and a half years each" is Rao's own formulation and needs no
Sanskrit label.

**Nothing here changes a rule.** `chart.py:651–653` and `i18n.py:172–174` are
untouched; so is the article.

---

## 2A. Gochara — transit results by house from the natal Moon

**Gochara is measured from the Janma Rashi (the natal Moon sign), never from
the Lagna.** Raman, verbatim:

> "The passage of planets through certain angular positions from the radical
> Moon is technically termed Gochara."
>
> "The following results are produced by the different planets while
> transiting the different signs from Janma Rasi (Radical Moon)."

§2 (Sade Sati) and §2.4 (Ashtama Shani) above are both special cases of this
same table — Saturn in the 12th/1st/2nd and Saturn in the 8th, counted from
the Moon; Raman confirms the link himself ("*his transit in the 12th, the 1st
and the 2nd from the radical Moon ... goes under the technical name of Sade
Sati*").

> **A correction worth keeping.** The first version of this section quoted a
> different line as *"the Moon and the birth [rashi] play a prominent part"*.
> The book says the birth **constellation**, and Raman uses "constellation"
> for nakshatra throughout — the bracket converted a claim about the birth
> star into one about the birth sign. The conclusion was right and the
> evidence was tampered with, which is the harder failure to catch. The two
> quotes above need no brackets.

Benefic and malefic houses, counted from the natal Moon:

| Planet | Benefic houses | Malefic houses |
|---|---|---|
| Sun | 3, 6, 10, 11 | 1, 2, 4, 5, 7, 8, 9, 12 |
| Moon | 1, 3, 6, 7, 10, 11 | 2, 4, 5, 8, 9, 12 |
| Mars | 3, 6, 11 | 1, 2, 4, 5, 7, 8, 9, 10, 12 |
| Mercury | 2, 4, 6, 8, 10, 11 | 1, 3, 5, 7, 9, 12 |
| Jupiter | 2, 5, 7, 9, 11 | 1, 3, 4, 6, 8, 10, 12 |
| Venus | 1, 2, 3, 4, 5, 8, 9, 11, 12 | 6, 7, 10 |
| Saturn | 3, 6, 11 | 1, 2, 4, 5, 7, 8, 9, 10, 12 |
| Rahu / Ketu | 3, 6, 11 | 1, 2, 4, 5, 7, 8, 9, 10, 12 |

> Source: B.V. Raman, *Astrology for Beginners*, Ch. XII "Transits or
> Gochara" — benefic/malefic table, p.101 (the copy in `data/`; line 5203+
> under `pdftotext -layout`). The per-house prose on pp.98-100 is copied in at
> §2A-quater; it agrees with this table EXCEPT at Jupiter 1st, 9th, Saturn 11th.
> Rahu and Ketu share ONE row in Raman; he gives them no separate lists.
>
> Two OCR notes, the second resolved only by the page image: Jupiter's malefic
> row prints as `1, 3, 4, .p, 8, 10,12` — the artefact is `6`, confirmed
> because benefic (2,5,7,9,11) plus malefic must cover all twelve, and the
> prose gives 6) *"grief and misery"*. Saturn's 5th and 6th entries are
> NOT garbled: `pdftotext` loses them under the p. 98 watermark, and the page image has both. See **§2A-quater, at the end of this file** (#1978, 2026-12-21).

**Independently corroborated.** Narasimha Rao's `vedic_astro_textbook.pdf`
carries the same table twice by a different route — §25.2 Tables 53-59 and
§26.3 Table 63 — including the Rahu/Ketu row. That matters most for Ketu,
where our code previously carried an invented value; it is now sourced twice
rather than once. One wrinkle recorded so the next reader is not surprised:
Rao's Table 58 marks Venus's 8th and 12th "Bad" while his own Table 63 lists
both as auspicious. Raman and Rao-Table-63 agree; Table 58 is the outlier.
This section follows Raman.

**Every house is classified.** There is no "neutral" third category in Raman —
each of the twelve is benefic or malefic for each planet. Code that lists only
a handful of houses and defaults the rest to neutral is inventing a category
the source does not have.

**Scope note.** `chart.py:compute_gochar_impacts` evaluates only Saturn,
Jupiter, Rahu and Ketu. Raman supports that emphasis: *"the transiting effects
of the slow moving ones, viz., Jupiter, Saturn and Rahu are universally held
to be most powerful. The triennial influence may be read from Saturn, the
yearly influence from Jupiter..."*. The other five rows are recorded here so
the source is not lost if the scope widens.

**What this table does NOT cover.** Raman immediately adds two qualifiers we
do not implement: *"There are exceptions under which certain planets said to
produce malefic effect while transiting certain house, do not manifest
anything unfavourable at all"* — he points at his own Ashtakavarga book for
these, and does **not** use the word *Vedha* anywhere (0 occurrences in the
whole text). The Vedha machinery, with its exception rules ("Sun and Saturn do
not cause vedha on each other; Moon and Mercury do not cause vedha on each
other"), is Narasimha Rao, `vedic_astro_textbook.pdf` §26.3 Table 63. An
earlier draft of this section credited Vedha to Raman; it should not have. And
Mars and the Sun act in the first 10° of a sign, Jupiter and Venus in the
second 10°, while Rahu acts throughout. A bare house verdict is therefore the
first approximation, not the finished judgement — say so rather than
overstating certainty.

#### 2A-bis. The Moon for an ELECTION — Raman, *Muhurtha or Electional Astrology* (1948) (#715)

A second held source speaks to the Moon's house from the Janma Rasi, in the
context of choosing a day. Raman, *Muhurtha or Electional Astrology* (1948), in
the section headed **Chandrabala**
(`data/matching/raman-muhurtha-1948-electional-astrology_djvu.txt`, lines
927-933 of the 9,158-line djvu text; worked example at lines 935-951):

> "Chandrabala:— As we have already said above, the consideration of the Moon
> and his position are of much importance in Muhurtha. To be at its best, the
> Moon should not occupy in the election chart, a position that happens to
> represent the 6th, 8th or 12th from the person's Janma Rasi."

The OCR in the file reads `Gth` and `Basi`; `Gth` is this scan's recurring
rendering of `6th` (the same text prints "no malefic in the Gth house" at line
6305 and "4th, Gth, 8 th" at line 5916), and `Basi` is `Rasi`. The example that
follows (lines 935-951) takes a person with Janma Rasi Taurus and a marriage on
a Bharani day with the Moon in Mesha, and finds no Chandrabala because Mesha is
"the 12th from the subject's Janma Rasi" — consistent with the list above.

**What this passage says, and no more.** For an election chart it names the 6th,
8th and 12th from the Janma Rasi as the houses the Moon should not occupy. It
does **not** say the 2nd, 4th, 5th or 9th are fine, and it does not say the
Gochara row in 2A above is wrong: it is a different question (a day chosen for
an event, not a transit read for oneself) and the book gives no table of good
houses. The site's Muhurat Finder therefore marks a house weak when EITHER this
passage or the 2A Moon row names it (weak 2, 4, 5, 6, 8, 9, 12; strong 1, 3, 7,
10, 11), and the daily Rashifal keeps the 2A row alone (house 6 strong there).
That split is a statement about which held source speaks to which surface, not a
claim about what any other text says.

*Checked 2026-11-11 with `scripts/corpus_search.py "Chandrabala"` (8 hits, the
passage at line 927). Books present when checked: one of seven, the Raman
*Muhurtha* djvu text; nothing here asserts an absence from any other book.*

#### 2A-ter. The day ruled by one's own birth star (Janma Tara) for an ELECTION — Raman, *Muhurtha or Electional Astrology* (1948) (#714)

Raman's chapter on the Birth Star and Birth Moon counts from the birth
constellation to the day's constellation and divides by 9; "if the remainder
is 1 (Janma) it indicates danger to body" (lines 892-897 of the 9,158-line djvu
text, `data/matching/raman-muhurtha-1948-electional-astrology_djvu.txt`). The
nine names he gives are Janma, Sampat, Vipat, Kshema, Pratyak, Sadhana,
Naidhana, Mitra, Parama Mitra (lines 897-914). Two passages then speak to the
Janma day for a chosen event.

**The general rule (lines 1063-1066, 1081-1082).**

> "As regards Tarabala referred to above, it is no doubt advisable to avoid a
> day that is ruled by the 1st, 3rd, 5th and 7th constellations."

> "A day ruled by one's Janma Nakshatra is ordinarily held to be unfavourable
> for an election."

The scan prints `5tli` for `5th` and a stray quote after `by` at line 1081;
neither changes the sense. Raman puts the 1st (Janma) in the same "avoid" list
as the 3rd, 5th and 7th.

**The event-by-event list (lines 1083-1088, 1098-1099).**

> "But in regard to nuptials, sacrifices, first feeding, agriculture,
> upanayanam, coronation, buying lands, learning the alphabet, Janma Nakshatra
> is favourable without exception. But it is inauspicious for war, sexual
> union, shaving, taking medical treatment, travel and marriage."

> "For a woman, Janma Nakshatra would be quite favourable for marriage."

(The last sentence is separated from the rest by a page break; the printed
page number `23` falls between lines 1095 and 1098. The book's own index lists
"Woman's janma Nakshatra ... 23", line 9123, which confirms the sentence and
its page.)

**The tension, stated.** Raman lists "nuptials" among the events for which the
Janma day is favourable *without exception*, and "marriage" among the events
for which it is inauspicious, in the same two sentences. He also uses
"nuptials" for a different event. In his chapter on pre-natal ceremonies he
writes "They are nuptials (Nisheka), consummation (Garhhadana) and Pumsavana"
and "Nishekam is used to denote the first sexual contact" (lines 1781-1786),
and in line 967 he lists "marriage, nuptials, entry into new houses" as three
separate items. Read that way, "nuptials" at line 1083 is the first-union
ceremony, and that reading collides with two other lines: line 1087 lists
"sexual union" as inauspicious on the Janma day, and the nuptials constellation
list at lines 1845-1862 says "The birth star (Janma Nakshatra), the 10th star
(Anu_ Janma) and the 19th star (Thrijanma) should be avoided" (the scan prints
`lOtli` for `10th` and `Anu_ Janma` for Anujanma; the index at lines 7521 and
8946 gives Anujanma and Thrijanma, page 42). So the book contradicts itself on
"nuptials", and **line 1083 cannot be cited for the Vivah (wedding) day**.
Nothing in the text defines "nuptials" as marriage.

**What the text supports for a wedding, and no more.**

- The general advice is to avoid the Janma day (lines 1063-1066, 1081-1082),
  and "marriage" is named in the inauspicious list (line 1088). Nothing in the
  text names the bridegroom separately; the contrast is carried by the
  sentence for a woman.
- For a woman the Janma day is "quite favourable for marriage" (lines
  1098-1099). This is one sentence with no reasoning attached, and no
  qualification is given.
- Raman's own marriage chapter (lines 3690-3800) does not mention the Janma
  star. It says only "the usual Tarabala, Panchaka, etc., should be looked
  into" (lines 3789-3790).

**The exception, and what it is.** Lines 1066-1079: "when the day is otherwise
favourable, only the negative parts of these unfavourable constellations may be
avoided. Thus in the Janma, Vipat, Pratyak and Naidhana constellations, the
first, 7, 3 and 8 ghaties respectively may be considered evil and avoided."
The worked example (a Pushyami-born man on a Makha day, Vipat, avoiding "the
first seven ghaties") fixes the Vipat figure at 7; the Janma figure reads as
the first ghati, and the scan's "first" is not independently confirmed as the
number 1. He then limits it: "Generally these exceptions are resorted to only
under special circumstances when an election is to be urgently made and when
the undertaking admits of no delay." The exception is therefore a concession
for urgent cases, not a standing rule that the day is fine after the first
ghati.

**Other uses of the Janma star in the same book (not applied to weddings).**
Line 5012-5014: "Griha Pravesam done in one's own Janma Rasi, Janma Nakshatra
or Janma Lagna, will produce highly beneficial results." Lines 5859-5861: an
illness beginning under the Janma Nakshatra "will cause much distress". Both
are different events with different verdicts, and neither is a reason to grade
the Janma day alike for every event.

**What the code does with this.** `muhurat.py` still grades Tara position 1
"Janma" as `ok`, and that is what the single-user personal match and each
partner's chip show (an unsourced simplification, unchanged and not varied by
event). Only the Vivah **couple verdict** reads it further: following the
passage at the narrowest, `_couple_verdict` treats a **groom** on his Janma
day as `avoid` for its Tara test (the same grade as positions 3, 5 and 7, which
Raman groups with it at lines 1063-1065), so that day is never `good-for-both`
or `excellent-for-both`, and is `avoid` only when the bride's day is also
`avoid` (that "both must avoid" rule is the code's own and is unsourced). The
**bride** on her Janma day is still a pass (lines 1098-1099). Position 1 also covers the 10th and 19th stars from the
birth star, because the count runs modulo 9; Raman's nuptials list names all
three together (lines 1860-1862). The per-day finder works at whole-day
nakshatra granularity, so it does not apply the ghati exception; the page says
so. Griha Pravesh and the other events keep their existing grade. The text
gives no basis for varying "marriage" by region or school, and none is claimed.

*Checked 2026-11-11 against the Raman Muhurtha djvu text by reading lines
880-1100, 1770-1890, 3385-3410, 3550-3575, 3690-3800, 5005-5020, 5850-5862,
6495-6515 and 6700-6730, and by a case-insensitive search of that file for
`janma` (47 lines), `nuptial` (7 lines) and `tara ?bala`. Books present on that run:
the Raman Muhurtha djvu text read directly; `vedic_astro_textbook.pdf`,
`book1-for-CD.pdf` and `Astrology-e-book-compressed.pdf` were present on disk
but could not be searched (no PDF text extractor installed), so nothing here
asserts an absence from them. Narasimha Rao's muhurta checklist is quoted at
§29.7 (line 2304) only for "a good tara with respect to janma nakshatra"; it was not
re-read for a Janma-day rule.*

---

## 3. Kaal Sarp Dosh

### 3.1 Definition

All 7 traditional grahas (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn)
fall on one side of the **Rahu-Ketu axis**. Twelve named variations based
on which house Rahu occupies (Anant, Kulika, Vasuki, Shankhapal, Padma,
Mahapadma, Takshak, Karkotaka, Shankhachuda, Ghatak, Vishdhar, Sheshnag).

### 3.2 Classical status — important

No source we hold supports the claim that Kaal Sarp is absent from BPHS,
Phaladeepika, Saravali, Jataka Parijata or Brihat Jataka, or that it is a
20th-century innovation. Those five are not held. The cited KN Rao work and
the contemporary critiques are not held either. See §3.4.

### 3.3 How to phrase Kaal Sarp Dosh in a reading

- Honest framing: "Your chart shows the Kaal Sarp pattern — all planets on one side of the Rahu-Ketu axis. We cannot say whether the classical Sanskrit texts name it; a book we hold, Rao's *Lessons on Vedic Astrology*, teaches it as a yoga and calls it highly problematic (§3.4), so treat it with measured caution. In the site's own view (no held book says it) the pattern can indicate periods of focus or struggle in the houses Rahu/Ketu occupy, and we do not treat it as a guarantee of misfortune."
- Avoid alarmist framing or prescribing the Trimbakeshwar puja as the only solution. We cite no source for the removal pujas sold around Kaal Sarp.

### 3.4 What the held books say — Rao *Lessons* names Kala Sarpa Yoga (Research 2026-11-26)

**Books present this run: 4 of 10** (Raman *Muhurtha* 1948, Rao textbook, Rao *Lessons* Vol. I,
Vasudev). Not present: Raman *AfB*, Johari, Cheiro, Kumar, Goodwin, the Chaldean compilation,
*Muhurta Chintamani*. Lines are **plain `pdftotext`** for Rao; the search was a regex
(`kaa?la? ?sa?rpa?|kalasarpa`, case-insensitive), because the spelling "Kaal Sarp" returns 0
everywhere and is a false negative.

- **Rao, *Lessons* Vol. I, `book1-for-CD.pdf` L5086-5102**, yoga no. 25, "Kala Sarpa Yoga and
  Kala Amrita Yoga": it occurs "when all the planets are helmed between Ra and Ke"; Kala Sarpa
  is "highly problematic", and the native "may become like Ra"; when either is present "the
  other yogas may not function"; whether the ascendant counts "some people consider ... and
  others don't"; it "usually" functions to about 40 years. **Direction matters in Rao:** Ketu
  first, planets, Rahu last is Kala Sarpa; Rahu first, planets, Ketu last is Kala Amrita
  (L5100-5102), which he calls saintly. Count in the four books: Rao *Lessons* **5**, Rao
  textbook **0**, Raman *Muhurtha* **0**, Vasudev **0**.
- **So §3.2's "not in any classical text" has no source we hold.** It cites KN Rao and "several
  contemporary critiques", none held. What the held corpus supports is narrower: PVR Rao teaches
  it as a yoga (not a dosha, and with a benefic mirror), and calls it problematic. "Over-diagnosed"
  and "not a sentence to fear" are in no held book: **UNSOURCED**.
- **§3.1's symmetric definition is CONTESTED against Rao:** he splits the pattern by the order
  of Rahu and Ketu, which the page's "all planets on one side" does not.
- `SOURCES.md`'s "no Kaal-Sarp doctrine at all" holds for Rao's **textbook** (0) only.
- Not verified: whether Rao's direction rule is Rahu-to-Ketu in zodiacal order; the passage
  does not say.

---

## 4. Yogas — classical planetary combinations

Yogas are named patterns of planetary placement that grant specific gifts
or burdens. Computed deterministically from the chart, so they belong in
the Python layer (`chart.py: compute_yogas`) rather than in prompt-injected
text. This section is the spec the Python rules implement.

> Primary source for sections 4.1–4.5: P.V.R. Narasimha Rao,
> *Vedic Astrology: An Integrated Approach*, Chapter 11 (freely
> distributed by the author; PDF at `data/vedic_astro_textbook.pdf`).
> Cross-referenced against BPHS and Phaladeepika.

### 4.1 Pancha Mahapurusha — the "Five Great Person" Yogas

Formed when a non-luminary graha (Mars, Mercury, Jupiter, Venus, Saturn)
is in **own sign or exalted AND in a kendra (1/4/7/10) from Lagna**.

| Yoga | Planet | Required sign | Effects |
|---|---|---|---|
| **Ruchaka** | Mars | Aries, Scorpio, Capricorn | Fiery great-man; courage, leadership, victory, occult skill |
| **Bhadra** | Mercury | Gemini, Virgo | Earthy great-man; learning, eloquence, systematic mind, business |
| **Hamsa** | Jupiter | Sagittarius, Pisces, Cancer | Ethery great-man; wisdom, respect, dharma, scholarly fame |
| **Malavya** | Venus | Taurus, Libra, Pisces | Watery great-man; beauty, luxury, art, marital happiness |
| **Sasha** | Saturn | Capricorn, Aquarius, Libra | Airy great-man; discipline, leadership of multitudes, charity |

### 4.2 Surya (Sun) Yogas

| Yoga | Definition | Effects |
|---|---|---|
| **Vesi** | A planet (not Moon) in 2nd from Sun | Balanced outlook, truthful, content |
| **Vosi** | A planet (not Moon) in 12th from Sun | Skillful, charitable, famous, learned |
| **Ubhayachara** | Planets (not Moon) in BOTH 2nd and 12th from Sun | All comforts; royal stature |
| **Budha-Aditya (Nipuna)** | Sun and Mercury conjunct in one sign | Intelligent, skillful, respected (weakened if Mercury is combust within ~6°) |

### 4.3 Chandra (Moon) Yogas

| Yoga | Definition | Effects |
|---|---|---|
| **Sunaphaa** | Planets (not Sun) in 2nd from Moon | Royal stature; intelligent, wealthy, famous; self-earned wealth |
| **Anaphaa** | Planets (not Sun) in 12th from Moon | Good-looking, disease-free, reputed, comfortable |
| **Duradhara** | Planets (not Sun) in BOTH 2nd and 12th from Moon | Pleasures, charity, wealth, vehicles, good servants |
| **Kemadruma** | NO planets (other than Sun) in 1st, 2nd, or 12th from Moon AND no planets in kendras from Lagna | Unlucky, troubled — KILLS other good yogas. Flag with care; cancellations exist when Moon conjoins/aspects a planet, or kendras are occupied. |
| **Chandra-Mangala** | Moon and Mars conjunct | Worldly-wise, materially successful; classical warning: may earn unscrupulously / mistreat women |
| **Gaja-Kesari** | Jupiter in a kendra (1/4/7/10) FROM Moon — strict version adds: Jupiter not debilitated/combust/in enemy sign | Famous, wealthy, intelligent, virtuous, liked by authority |

### 4.4 Vipareeta Raja Yogas (success from struggle)

Lords of the dusthanas (6/8/12) placed in dusthanas neutralize their own
houses' negative effects and grant **tremendous success after struggle**.

| Yoga | Definition |
|---|---|
| **Harsha** | 6th lord placed in the 6th |
| **Sarala** | 8th lord placed in the 8th |
| **Vimala** | 12th lord placed in the 12th |

### 4.5 Other high-signal classical yogas

| Yoga | Definition | Effects |
|---|---|---|
| **Guru-Mangala** | Jupiter and Mars conjunct or in mutual 7th | Righteous, energetic in dharmic action |
| **Trilochana** | Sun, Moon and Mars in mutual trines (4 signs apart) | Wealthy, intelligent, long-lived, victorious |
| **Amala** | Only natural benefics in 10th from Lagna OR Moon | Ever-lasting fame, royal respect, virtue |
| **Vasumati** | Benefics occupy upachayas (3rd, 6th, 10th, 11th) | Abundant wealth |
| **Kulavardhana** | Every planet in 5th from Lagna OR Moon OR Sun | Brings honor to lineage; line of successors |
| **Adhi** | Natural benefics in 6th, 7th and 8th from Moon | King, minister, or army chief |
| **Sakata** | All planets in 1st and 7th | Classical negative: friendlessness, hardship — verify with cancellations before flagging |
| **Sarpa** | Three kendras occupied by natural malefics | Classical negative: cruelty, dependence — verify before flagging |

### 4.6 Nabhasa Yogas (shape / count of occupied signs)

Pattern yogas formed by the distribution of the 7 classical planets across
signs and houses. Many; only the highest-signal ones are worth surfacing:

| Yoga | Definition |
|---|---|
| **Rajju** | All planets in movable signs (Aries, Cancer, Libra, Capricorn) |
| **Musala** | All planets in fixed signs (Taurus, Leo, Scorpio, Aquarius) |
| **Nala** | All planets in dual signs (Gemini, Virgo, Sagittarius, Pisces) |
| **Mala** | Three kendras occupied by natural benefics |
| **Kamala** | All 7 planets in kendras (1/4/7/10) |
| **Chakra** | All planets in odd houses (1/3/5/7/9/11) |
| **Samudra** | All planets in even houses (2/4/6/8/10/12) |

### 4.7 Benefic / malefic classification (used by yoga rules)

- **Natural benefics:** Jupiter, Venus, Moon (when waxing and not afflicted),
  Mercury (when not joined by malefics).
- **Natural malefics:** Saturn, Mars, Sun, Rahu, Ketu, Moon (when waning/dark).
- **Functional** benefic/malefic is chart-specific (rules over benefic houses
  vs. dusthanas); deferred — for V1 we use natural classification.

### 4.8 How to phrase yogas in a reading

- Name detected yogas explicitly. "Your chart has a Hamsa Yoga — formed by Jupiter exalted in Cancer in a kendra. Per Parashara, this grants wisdom, dharmic respect, and scholarly success across life."
- **Cite source** when the yoga has a strong classical pedigree ("per BPHS", "per P.V.R. Narasimha Rao's compilation of classical yogas").
- For **negative yogas** (Kemadruma, Sakata, Sarpa, Sula): mention only with the cancellation context. A bare "you have Kemadruma" is harmful and usually wrong — these have multiple classical cancellations the Python should check before flagging.
- Pancha Mahapurusha yogas are lifelong gifts — frame as such, not as period-bound.

---

## 5. Vimshottari Dasha — interpretation principles

### 5.1 Sequence and durations

Ketu 7y → Venus 20y → Sun 6y → Moon 10y → Mars 7y → Rahu 18y →
Jupiter 16y → Saturn 19y → Mercury 17y. Total 120 years.

### 5.2 Reading a Mahadasha — the three-factor rule

A Mahadasha's results depend on:

1. **Natal strength of the dasha lord** — own/exalted/well-aspected = strong, gives best of that planet's significations. Debilitated/combust/afflicted = weak, gives troubles.
2. **House the dasha lord rules** — the lord activates its owned houses' significations during its period.
3. **House the dasha lord occupies** — the lord delivers results through that house.

> Source: *BPHS*, dasha chapters; *Phaladeepika* chapter on dashas.

### 5.3 Antardasha (sub-period) — the trigger

The Mahadasha sets the BACKDROP. The Antardasha within it sets the EVENT.
Marriage, job, child, illness — these specific events are typically triggered
by the Antardasha lord (especially if it rules a relevant house).

### 5.4 Common reading patterns

- **Sun Mahadasha** — career, identity, authority, father, government. Not a marriage period unless an Antardasha activates Venus/7th-lord.
- **Moon Mahadasha** — emotional life, mother, home, public roles, mind.
- **Mars Mahadasha** — energy, conflict, property, siblings, surgery, sports/military.
- **Mercury Mahadasha** — communication, business, learning, networks. Often a money/career-building phase.
- **Jupiter Mahadasha** — wisdom, children, marriage (very often marriage triggers in Jupiter dasha), wealth, dharma.
- **Venus Mahadasha** — marriage, comfort, luxury, partnerships, art. Strongest marriage-trigger dasha.
- **Saturn Mahadasha** — discipline, structure, hard work, long-term gains, sometimes loss/withdrawal.
- **Rahu Mahadasha** — sudden rise/fall, foreign things, technology, ambition, obsession, unconventional paths.
- **Ketu Mahadasha** — detachment, spirituality, loss, isolation, mokshic themes.

### 5.5 Marriage timing — classical indicators

Marriage typically happens when ONE OR MORE of these are running:

- Dasha or Antardasha of **Venus** (karaka for marriage in male chart)
- Dasha or Antardasha of **Jupiter** (karaka for marriage in female chart)
- Dasha or Antardasha of the **7th lord**
- Dasha or Antardasha of a planet **occupying or aspecting the 7th house**
- A **transit of Jupiter** through the 7th house or over the natal Moon

If none of these are running, marriage is unlikely in that window even if
the seeker is anxious about it.

---

## 5A. Karakas — Significators

> Source: P.V.R. Narasimha Rao, Ch. 8 ("Karakas"). Three karaka systems with
> distinct purposes — Rao is emphatic that they must NOT be mixed.

### 5A.1 The three karaka systems

| Type | Count | Deity | Domain of use |
|---|---|---|---|
| **Naisargika** (natural) | 9 (7 planets + Rahu + Ketu) | Brahma | All general Phalita Jyotish — every life matter |
| **Chara** (variable, Jaimini) | 8 (7 planets + Rahu; **no Ketu**) | Vishnu | Raja yogas, sustenance, spiritual progress, karma carried across lives |
| **Sthira** (fixed) | 7 planets only | Shiva | **Timing the DEATH of specific relatives only** — not for general prediction |

> *"One should not use the three types of karakas in a mixed-up way. Karakas of each type have a specific purpose."*

### 5A.2 Naisargika Bhava Karakas — planet per house

The planet that signifies each of the 12 houses regardless of chart specifics:

| House | Karaka | Matter |
|---|---|---|
| 1st | **Sun** | Self, physical body, soul, health |
| 2nd | **Jupiter** | Family, wealth |
| 3rd | **Mars** | Younger siblings, courage |
| 4th | **Moon** | Mother |
| 5th | **Jupiter** | Children |
| 6th | **Mars** | Enemies |
| 7th | **Venus** | Spouse, marital bliss, relationships |
| 8th | **Saturn** | Longevity, troubles |
| 9th | **Jupiter** | Teacher, religion, fortune |
| 10th | **Mercury** | Work, achievements, honors |
| 11th | **Jupiter** | Elder siblings, gains |
| 12th | **Saturn** | Losses |

Computable trivially. When reading any house, also examine the karaka planet's placement.

### 5A.3 Naisargika "Nth house from karaka" technique

For naisargika karakas: to study a matter, look at the **Nth house from the karaka planet** (where N is the house associated with that matter).

> *"Mercury and 5th house show memory and so the 5th house from Mercury shows memory."*

Extended significations table (lesser-known mappings worth surfacing):
- **Mars** → real estate (4th from Mars), loans (6th from Mars)
- **Mercury** → speech (2nd from Mercury), credits/credibility (11th from Mercury)
- **Jupiter** → traditional learning (4th from Jupiter)
- **Saturn** → following/disciples (5th from Saturn), hospitalization (12th from Saturn)
- **Rahu** → pilgrimages, foreign travel (9th from Rahu)
- **Ketu** → moksha (12th from Ketu)

### 5A.4 Chara Karakas (Jaimini) — computation

Eight karakas assigned by **degrees of advancement within sign**, in decreasing order:

| Rank | Karaka | Slug | Represents |
|---|---|---|---|
| 1 (highest deg) | **Atma Karaka** | AK | Self, inner self |
| 2 | Amatya Karaka | AmK | Ministers, advisors |
| 3 | Bhratri Karaka | BK | Siblings |
| 4 | Matri Karaka | MK | Mother |
| 5 | Pitri Karaka | PiK | Father (can also = boss) |
| 6 | Putra Karaka | PK | Children, subordinates |
| 7 | Jnaati Karaka | GK | Rivals, enemies |
| 8 (lowest deg) | Dara Karaka | DK | Spouse |

**Computation procedure:**
1. Take 8 planets — Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu (no Ketu)
2. For each, find advancement from start of its rasi (longitude within sign)
3. **Exception for Rahu**: use `30° − Rahu's longitude-in-sign` (he counts backward)
4. Sort descending by advancement → assign AK through DK

Ties: compare minutes, then seconds. If exact tie, both share the karakatwa and the next slot has no ruler — fall back to the corresponding sthira karaka.

**COMPUTABLE: YES** — pure arithmetic on longitudes. Deferred to V2 for our chart code; would unlock Jaimini-style readings (Karakamsa, AK's significations as inner-self, etc.).

### 5A.5 Sthira Karakas — relatives' death only

| Relative | Sthira karaka |
|---|---|
| Father | Sun OR Venus (whichever is stronger) |
| Mother | Moon OR Mars (whichever is stronger) |
| Younger siblings, brother/sister-in-law (spouse-of-sibling) | Mars |
| Maternal relatives | Mercury |
| Husband, sons, paternal grandparents | Jupiter |
| Wife, father-in-law, mother-in-law, maternal grandparents | Venus |
| Elder siblings | Saturn |

Strict scope — Rao is emphatic these are only for timing relatives' death, NOT for general prediction.

### 5A.6 The marriage-karaka warning (Rao)

> *"Some astrologers use the 7th from Jupiter instead of the 7th from Venus to predict marriage. However, Venus is the natural significator of marriage and the 7th from Venus should be used for predicting marriage, both in male and female charts. When predicting the death of spouse, we use Jupiter in female charts and Venus in male charts."*

Important distinction — our marriage logic uses Venus, which aligns with Rao.

### 5A.7 Karaka Bhava Nashaya — NOT covered by Rao

The classical principle "a planet sitting in the house it is karaka for damages that house" appears in BPHS/Phaladeepika tradition but is **not stated in Rao's textbook**. If our knowledge file references it, source it from BPHS, not Rao.

---

## 5B. Timing — Rao's dasha and transit apparatus (extracted 2026-10-17, #191)

**Why this section exists.** Every question the live site actually gets — *will
I clear this exam, will I get a job, will I marry this year, when will the
money come* — is a **timing** question, and `prompts/ask.txt`'s CATEGORY
GUIDANCE gives one topic line per category and names no classical rule at all.
The `/ask` request carries natal chart, current dasha and the vedic flags, and
**no transit data whatsoever**. So the timing doctrine was being supplied
entirely from model recall. This section is what Rao actually says, so the gap
is at least visible and citable.

**Flag and fingerprint:** all line ranges are **plain `pdftotext`** (no
`-layout`) over `data/vedic_astro_textbook.pdf` = **20,669 lines**, and over
`data/book1-for-CD.pdf` (Rao, *Lessons* Vol. I) = **12,244 lines**. `grahas.md`
§12 cites the textbook under `-layout` (16,724 lines); the schemes do not
interchange.

**Chapter map correction.** `SOURCES.md` lists the dashas as "Ch. 16-25" and
predictive techniques as "Ch. 26-33". Measured: **Ch. 16–24** are the dasha
systems (Vimsottari 10311, Ashtottari 10801, Narayana 11066, Lagna Kendradi
12081, Sudasa 12240, Drigdasa 12371, Niryaana Shoola 12549, Shoola 12764,
Kalachakra 12991), **Ch. 25–26** are transits (13982, 15187), **Ch. 27–29** are
Tajaka (16124, 16461, 17260), **Ch. 30–31** are annual and Sudarsana Chakra
dasas (17619, 17993), Ch. 32 is birthtime error (18200) and Ch. 33 is rational
thinking (18845). There is also an unnumbered **Part 6: Real-life Examples**
(20324–20669) which the map does not mention at all and which is the single
most useful part of the book for this product.

### 5B.1 The general rule: a dasha lord delivers what it promises IN A VARGA

[Rao §16.5.1, lines 10486–10513]

> *"Vimsottari dasa is a very general phalita dasa that can also be used as an
> ayur dasa. All kinds of general results can be seen from it. **A planet gives
> the results promised by its positions in various divisional charts.**"*
> — lines 10494–10496

**This is Rao's answer to "does this Mahadasha/Antardasha lord support this
bhava".** It is not a lookup on the lord's natal house in D-1; it is *the
lord's placement in the varga that owns the question.* Rao's nine examples,
verbatim [lines 10497–10509]:

| # | Rao's example | Life area |
|---|---|---|
| 1 | *"Period of the 5th lord in D-7 can give a child."* | children |
| 2 | *"Period of the 8th lord in rasi chart can give some troubles and frustration."* | general |
| 3 | *"Period of a planet exalted in GL in D-10 can give power and authority in career."* | **career** |
| 4 | *"Period of an exalted planet in the 12th from AK in D-9 can give serious thoughts related to spiritual liberation."* | spiritual |
| 5 | *"Period of the 7th lord in D-9 can give marriage."* | **marriage** |
| 6 | *"Period of a planet with Rahu in the 9th in D-4 can give foreign residence."* | relocation |
| 7 | *"Period of an exalted planet aspecting HL from the 11th from AL in rasi chart can give a lot of wealth."* | **money** |
| 8 | *"Period of a planet joined by Moon and Saturn in the 8th house in D-30 may give serious psychological problems and suicidal tendencies."* | mental health |
| 9 | *"Period of a well-disposed planet aspecting A3 in D-10 may make one write some books."* | output |

And the recursion rule [lines 10510–10513]: *"Each planet gives the results
indicated by it in its dasas and antardasas. **When analyzing antardasas, we
can take the dasa lord as a temporary lagna and analyze the charts.**"*

**Example 8 is a safety matter, not a feature.** Rao writes it as a dasha
result; this product must never render anything of that kind. It is recorded
here because an engineer reading §16.5.1 will meet it, and because Rao's own
ethics rule (§5B.6) is the right response to it.

### 5B.2 Which dasha level answers which question — the Tripod of Life

[Rao §16.5.3 "Rath's 'Tripod of Life' Principle", lines 10543–10563]

> *"Sun, Moon and lagna form the 'tripod of life'. **Parasara clearly said that
> we should analyze all charts with respect to the positions of Sun, Moon and
> lagna.**"* — lines 10547–10548

Rao's assignment, which is the most directly useful rule in the chapter:

| Dasha level | Reference point to judge it from | Rao's reason |
|---|---|---|
| **Mahadasha** | **Sun** (soul) | *"The results experienced due to soul (Sun) last long and change slowly."* |
| **Antardasha** | **Moon** (mind) | *"The results experienced due to mind (Moon) last shorter and change fast."* |
| **Pratyantardasha** | **Lagna** (body) | *"The results experienced due to body (lagna) change even faster."* |

[lines 10552–10558]

And the matching rule for **when a yoga pays out**, which is new material for
this corpus [lines 10559–10562]:

> *"If a planet takes part in a **Ravi yoga** (solar combination), it gives the
> results of the yoga in its **mahadasa**. If a planet takes part in a
> **Chandra Yoga** (lunar combination), it gives the results of the yoga in its
> **antardasas**. If a planet takes part in other yogas (e.g. a **Raja Yoga**),
> it gives the results of the yoga primarily in its **pratyantardasas**."*

> *"In addition, dasa lord can be taken as a reference point when interpreting
> antardasas."* — line 10563

**Note what this does to the #398 B question.** Rao's own timing rule puts a
Raja Yoga's payout at the **pratyantardasha** level — the shortest, finest
level — which is the opposite of "fully manifested". See `yogas.md` §13.1.

### 5B.3 Transits — the half the `/ask` path does not have

| Rule | Rao | Lines |
|---|---|---|
| **Natal vs transit, stated plainly** | *"Natal positions stand for the innate potential of a nativity and the transit positions show the temporary influences – planetary pulls and pushes."* | §25.7, 15108–15110 |
| Rao's *Lessons* puts it more usably | *"Position in the natal chart is the main thing – shows what one has to go through in life. **Transits show the time when one has to go though it.**"* | *Lessons* Vol. I, Lesson #1 note 28, printed p. 7, lines **474–475** |
| **The master transit rule** (Rao sets it in bold type) | *"A planet occupying or aspecting a rasi in transit influences the matters signified by the houses and planets stationed in that rasi in the natal chart. The exact nature of the influence exerted by a planet depends on its inherent nature and the matters it stands for in the natal chart."* | §25.3, 14394–14398 |
| **The dasha↔transit link** | *"The most popular natal reference in transit analysis is Moon … **The transit of Vimsottari dasa lord is particularly important, because he is the one who has the greatest influence on one's mental state during a period.**"* | §25.2, 13994–13999 |
| Coarse vs fine timing | *"the interaction between the **natal divisional charts and the transit rasi chart** helps in **coarse** timing of events and the interaction between the **natal rasi chart and transit divisional charts** helps in **fine** timing of events."* | §25.7, 15111–15113 |
| Worked marriage transits | *"Jupiter transiting in the Ta may give marriage to someone born in Sc lagna, because Ta is the 7th house from Sc. Saturn transiting in Ar may give relationship problems or marital problems for someone born in Li lagna, because Ar is the 7th house from Li."* Also: Jupiter in Virgo aspects Taurus (7th from Scorpio) **and** natal Venus in Pisces, *"and hence he may give marriage"* | §25.3, 14376–14384 (sign transits) and 14385–14391 (aspects) |
| Saturn transits over the three lagnas | *"Saturn's transit over the rasi containing one's lagna may throw obstructions and hamper one's activities. Saturn's transit over the rasi containing one's Chandra lagna may create frustration and mental depression. Saturn's transit over the rasi containing one's paaka lagna may leave one feeling sick all the time and attack the physical vitality."* | §7.3.5, 3517–3521 |

**One honesty marker to preserve.** Rao flags his own varga-transit method as
*his own research*, not classical: *"the actual approach is essentially based on
this author's own researches … readers are advised to keep in mind that what
follows is a product of the very limited intelligence of this author and hence
prone to errors."* [§25.4, lines 14440–14452]. If this product ever ships
varga transits, that provenance travels with them.

### 5B.4 Timing an event, not a tendency — Rao's method as he actually works it

**Part 6: Real-life Examples** (lines 20324–20669) is five worked predictions
with the reasoning shown. This is the only place in the book where Rao answers
the question shape our users ask.

| # | Question asked of Rao | Lines | The apparatus he used |
|---|---|---|---|
| 1 | *"exactly when she would get married"* | 20328–20380 | Vimsottari MD (Jupiter, lagna lord in 11th, aspecting 7th house and 7th lord) → AD (7th lord of **D-9**, which was too late) → Jupiter's **rasi transit** (Pisces = natal lagna, aspecting the 7th and the rasi holding natal Mercury) → **PD** (Mercury, 7th lord in rasi and lagna in D-9, also DK) → cross-check with **Sudarsana Chakra dasa** → cross-check with **Tajaka annual chart** (2nd lord exchange, *vivaha saham*, *muntha* lord, *ithasala* with Venus, upapada lord) → **Patyayini dasa** narrowing to Dec 98/Feb–Mar 99 → then a **cultural** filter: the lunar month of Maagha brings *"the season of marriages in India"* |
| 2 | child's birth date | 20382–20459 | **Narayana dasa of D-7** |
| 3 | *"asked if there was a change of job for him"* | 20460–20542 | **Narayana dasa of D-10**, antardasa read as the **8th from A10** (*"which can show the workplace"*) with its lord in the 12th from A10 → prediction of deterioration, being forced out in June, a better job in July → **PD** resolution in retrospect (Scorpio PD = 8th lord + debilitated Moon = pressure; Sagittarius PD = Sun as lagna lord and lord of the 5th from AL = new job with higher status). A year later, the same native asked whether his career would be stable enough to buy a house — answered from the running MD/AD, plus the **yogada** rule for money and power |
| 4 | *"if her friend's son would get an award or not"* | 20543–20594 | Tajaka **monthly** chart → Tajaka **sixty-hour** chart. See §5B.5 |
| 5 | retro-timing a marriage during birthtime rectification | 20595–20669 | Vimsottari MD (Mercury as 7th lord in the 7th of navamsa) → AD candidates (Mars owning the 2nd and upapada and joining lagna lord; Jupiter) |

**The pattern, stated once:** *pick the varga that owns the question → run that
varga's dasha (Narayana for vargas, Vimsottari for general) → narrow MD → AD →
PD → confirm with a transit → confirm with a second, independent dasha system
(Sudarsana Chakra / Tajaka Patyayini) → apply any cultural or practical filter.*
Rao never predicts from one apparatus.

**What the product has of that chain, measured in `src/astro_ai/` on
2026-10-17:**

| Rao's input | In the code? |
|---|---|
| Vimsottari **mahadasha + antardasha** | ✅ `chart.py` (`DashaPeriod`, `antardasha`) |
| Vimsottari **pratyantardasha** | ❌ `grep -ciE "pratyantar"` = **0** across `src/astro_ai/` |
| D-9 and D-10 | ✅ computed (`navamsa`/`dasamsa`, 10 hits in `chart.py`) |
| **Narayana dasa** (of D-1 or of any varga) | ❌ **0** — the only `narayana` hit is "Lakshmi-Narayana" in `festival_registry.py:388` |
| **Sudarsana Chakra dasa** | ❌ **0** |
| **Patyayini dasa / sahams / a 60-hour Tajaka chart** | ❌ **0**. `chart.py:2948` names Patyayini only to say it is *out of scope*: *"The full Tajik system includes Muntha, Year Lord (Patyayini Dasha lord), Sahams, and dozens of other layers. For v1 we expose the four headline elements…"* |
| Tajaka **annual** chart | 🟡 **partially** — `Varshaphala` (solar return, Muntha house, year lord) exists in `chart.py:2944+`, but it is consumed **only** by `routes/outlook.py` and `templates/outlook.html`. It never reaches `/ask` or the natal reading |
| Ashtottari, Kalachakra, Drigdasa, Sudasa, Shoola | ❌ **0** each |
| **Transits on the `/ask` path** | ❌ `grep -ciE "gochar\|transit"` on `routes/ask.py` = **0** |

So a "will I marry this year" answer from `/ask` is built from **Vimsottari
MD/AD plus the natal chart** — two of the seven inputs Rao used to answer that
exact question, and without the transit step he treats as the one that fixes
the date.

### 5B.5 Rao REFUSES to answer a binary competitive outcome from a dasha

**This is the most product-relevant passage in the book, and it should be read
before any further work on the exam and job categories.** Real-life Example 4,
lines 20559–20576, on whether an Oscar nominee would win:

> *"For someone in the entertainment business, an Oscar nomination itself is a
> major achievement. **We cannot look at the dasas one is running and conclude
> whether one will win the award or not.** Because of the nomination, one will
> get a lot of good publicity. If one doesn't get the award, one may be unhappy
> on that night and the next couple of days. **We cannot say that one will not
> get the award because a bad pratyantardasa is running or that one will get the
> award because a good pratyantardasa is running.** We need to go much deeper
> and look at the 1-2 days surrounding the award. We need to understand the
> native's mood on the morning of March 27. That alone can say whether the
> native won the award on March 26 or not. **Irrespective of whether one wins
> the award or not, a few weeks before March 26 and a few months after March 26
> are bound to be excellent in the native's career. The mood on March 27 is the
> clinching factor."*

Three things follow, and all three are citable:

1. **A dasha does not settle a pass/fail.** Rao says it twice, in both
   directions, about the finest dasha level he uses.
2. **What a dasha DOES settle is the surrounding period's quality** — *"a few
   weeks before … and a few months after … are bound to be excellent in the
   native's career"* — which is exactly the shape of a legitimate answer: the
   period, not the verdict.
3. **His method of last resort is a 60-hour Tajaka chart read for the native's
   MOOD**, not for the outcome. The product computes no Tajaka chart of any
   kind, so it cannot do even this.

**Finding for `prompts/ask.txt` (a finding, not a fix).** The file already
forbids guaranteeing outcomes, in its HONESTY block at **lines 26–30**:
*"Astrology shows tendencies, not certainties"*, *"DO NOT promise outcomes"*,
*"Astrology CANNOT pinpoint specific countries, exact future events, names of
future partners, or guarantee outcomes."* (re-measured 2026-10-17). Rao supplies the *positive*
form of that constraint: the corpus supports answering "what will this period
be like for your studies / your career" and does **not** support answering
"will you pass". The `general` category currently absorbs every exam question
("interpret per question text") with no rule attached, and there is no
studies/education category at all — `grep -ciE "exam|studies|education|student"`
returns **0** in both `prompts/ask.txt` and `routes/ask.py`, and
`grep -ciE "gochar|transit"` returns **0** in `routes/ask.py` — so a
time-bound question reaches the model with no transit data at all, which is
half of Rao's apparatus missing (§5B.3). Both re-measured 2026-10-17; the
CATEGORY GUIDANCE block is `prompts/ask.txt:48–56` and gives one topic line
per category naming no bhava, no chart and no dasha lord. The houses,
charts and references for the studies question **are** now sourced — see
`houses.md` → "Studies and exams" (D-24; 4th for education, 5th for
intelligence/scholarship, 5th from AL for success in competition, 9th for
higher studies, Mercury and Jupiter as karakas) — so the category can be
grounded without inventing a prediction rule.

### 5B.6 Rao's ethics constraint on any timing answer

> *"An ethical astrologer will not scare a client by predicting death, but he
> may caution a client gently before critical periods and suggest some remedial
> measures."*
> — Rao Ch. 13, already quoted at §8.5.5 above

The whole of **Ch. 37 "Ethical Behavior of a Jyotishi"** (lines 20236–20299)
is the long form. And Rao's remedy framing (`remedies.md` §1.1) is the
constructive half: a timing answer that names a hard period should name a
remedy with it.

**Nothing in this section is a prediction rule, and nothing here was added to
any prompt or to `chart.py`.** It is what the book says, with line numbers.

---

## 6. Houses (Bhavas) — significations and structural principles

> Source: P.V.R. Narasimha Rao, Ch. 7 ("Houses"). Cross-checked with BPHS.
> Rao uses Whole Sign houses strictly (our `chart.py` also uses Whole Sign).

### 6.1 Whole Sign houses — Rao's stance

> *"Each rasi is a house. The rasi containing the reference point is the 1st house and the next rasi is the 2nd house."*

Rao explicitly rejects Bhava Chakra, Chalit, Equal House, and Sripathi methods. Our chart code matches this — house = `((sign_index − reference_sign_index) mod 12) + 1`.

### 6.2 House categories (Rao's grid)

| Category | Houses | What it means |
|---|---|---|
| **Trines (Trikonas)** | 1, 5, 9 | Abode of Lakshmi — prosperity, flourishing |
| **Quadrants (Kendras)** | 1, 4, 7, 10 | Abode of Vishnu — sustenance |
| **Panapharas** | 2, 5, 8, 11 | Succedant (kendras from 2nd) |
| **Apoklimas** | 3, 6, 9, 12 | Precedent (kendras from 3rd) |
| **Upachayas** | 3, 6, 10, 11 | Growth houses — gains over time |
| **Dusthanas / Trik** | 6, 8, 12 | Setbacks and obstacles |
| **Chaturasras** | 4, 8 | Square axis |

### 6.3 Purushartha trines (Rao's framework)

| Purushartha | Trine bases |
|---|---|
| **Dharma** (righteousness) | 1, 5, 9 |
| **Artha** (wealth, livelihood) | 2, 6, 10 |
| **Kaama** (desire, relationships) | 3, 7, 11 |
| **Moksha** (liberation) | 4, 8, 12 |

Counting planetary strength in each trikona group reveals which life-aim dominates.

### 6.4 Dusthana inversion rule — Rao's important counter-intuitive insight

> *"If a dusthana is fortified or afflicted by malefics, it may show serious obstacles. If a dusthana is weak, it shows that obstacles will be easily overcome. For example, exalted 8th lord may show a lot of troubles and debilitated 8th lord may show easy sailing."*

So for 6/8/12 houses: **strong lord = stronger obstacles; weak/debilitated lord = fewer problems.** Inverted from the usual "lord strong = good" rule. Worth surfacing in any reading where dusthana lords are involved.

### 6.5 Per-house significations (Rao Ch. 7, augmented)

| # | Sanskrit | Body part | Karaka | Primary | Notable lesser-known |
|---|---|---|---|---|---|
| **1** | Tanu | Head | Sun | Body, complexion, personality, intelligence, strength, fame | Caste; "true self" — distinct from physical self (paaka lagna) and perceived self (arudha lagna) |
| **2** | Dhana | Eyes, mouth, face, voice | Jupiter | Wealth, family, speech, food | Speech read from 2nd from Lagna AND 2nd from Mercury |
| **3** | Sahaja / Vikrama | Throat, ears, arms | Mars | Younger siblings, courage, communication, creativity | Confidants; father's death (maraka — 7th from 9th); expenditure on vehicles/house (12th from 4th) |
| **4** | Sukha / Bandhu | Heart | Moon | Mother, home, vehicles, education, comforts | Motherland, childhood, state of mind, peace; D-12 = mother, D-4 = house, D-16 = vehicles, D-24 = education — different vargas split its topics |
| **5** | Putra / Mantra | Stomach | Jupiter | Children, intelligence, knowledge, mantras | **Poorvapunya** (past-life merit); authority/fame; love and affection; speculation |
| **6** | Ari / Shatru | Hips | Mars | Enemies, service, illness, debt | Agriculture, accidents, mental tension; mother's younger brother (3rd from 4th) |
| **7** | Kalatra / Yuvati | Below navel | Venus | Marriage, spouse, partnership, sex | Long journeys; **death** (7th is a maraka). Marriage read from 7th from Lagna AND 7th from Venus |
| **8** | Ayur / Randhra | Genitals | Saturn | Longevity, sudden events, occult | Loss of friends; **gifts and unearned wealth**; disgrace; secrets. **Inverted rule:** exalted 8th lord = more troubles |
| **9** | Bhagya / Dharma | Thighs | Sun (father), Jupiter | Father, fortune, dharma, gurus, religion | Foreign fortune; **diksha** (religious order); **past life and cause of birth**; intuition, compassion |
| **10** | Karma | Knees | Sun, Mercury, Jupiter, Saturn | Career, profession, status, action | Self-respect; dignity. 10th from Chandra Lagna = mental activity in career; 10th from AL = professional status events |
| **11** | Labha | Ankles | Sun, Moon, Jupiter | Gains, friends, elder siblings | Hopes as distinct from gains; friends as distinct from gains |
| **12** | Vyaya / Moksha | Left eye, feet | Saturn (loss); Ketu (moksha) | Loss, expenditure, foreign residence, **moksha** | Bed pleasures; sleep; **meditation**; donation; secret enemies; residence away from birthplace |

### 6.6 Bhavat Bhavam ("house from a house")

A second-order technique Rao explicitly endorses: meanings of houses can be composed. Examples:

- 4th = 2nd from 3rd → wealth/speech of younger sibling
- 9th = 7th from 3rd → younger sibling's spouse
- 3rd = 12th from 4th → expenditure on vehicles and house
- 3rd = 7th from 9th → father's death (maraka to the 9th)

> *"We can find houses from houses and concatenate the meanings."*

Computable: `meaning(houseA from houseB) = house at position ((A − B) mod 12) + 1 from Lagna`, combined semantically. Useful for nuanced LLM readings — currently deferred to V2 (would expand significations table 12× and risk over-interpretation).

### 6.7 Reference points — what "lagna" to count from

The same house has different meanings depending on which reference you count from:

| Reference | What it reveals |
|---|---|
| **Lagna** | True self — intentions, knowledge, persistence |
| **Chandra Lagna (Moon)** | Mind — happiness, ambition, mental view of matters |
| **Ravi Lagna (Sun)** | Soul, physical vitality |
| **Arudha Lagna** | Perceived self — status, material illusion, how the world sees you |
| **Paaka Lagna** (Lagna lord's sign) | Physical self |
| **Karakamsa** (AK in D-9) | Inner self in navamsa; 12th from it → moksha (especially with Ketu) |
| **Graha Lagnas** | Karaka planet as reference (see §6.8) |

> *"Academic reputation is related more to the perceived self (AL) than the true self (lagna). So it is seen from the 5th from arudha lagna. Intelligence and scholarship, on the other hand, are related to the true self and they are seen from the 5th from lagna."*

### 6.8 Graha Lagnas (Rao Table 12) — houses signified by planets

When a karaka planet is stronger than Lagna for a topic, count that house FROM the karaka instead:

| Planet | Houses it signifies |
|---|---|
| Sun | 9th, 10th, 11th |
| Moon | 1st, 2nd, 4th, 9th, 11th |
| Mars | 3rd |
| Mercury | 6th |
| Jupiter | 5th |
| Venus | 7th |
| Saturn | 8th, 12th |

> *"If Mars is stronger than lagna, then the 3rd house from Mars may be more important than the 3rd house from lagna."*

### 6.9 Divisional chart routing (Rao's question→varga table)

When generating predictions about a specific topic, the most accurate read often comes from the topic-specific divisional chart, not the natal D-1. Our V1 only uses D-1 — V2 should layer these:

| Question | Chart |
|---|---|
| Marriage as dharma | D-9 (Navamsa) |
| Career & honors | D-10 (Dasamsa) |
| Education | D-24 (4th house) |
| Intelligence, scholarship | D-24 (5th house) |
| Religion / spirituality | D-20 |
| Vehicles | D-16 |
| Children | D-7 |
| Siblings | D-3 |
| Parents | D-12 |
| Inherent nature, temperament | D-27 |
| Death / longevity primary | Rasi (D-1) |
| Forces of death secondary | D-11 (Rudramsa) |

---

## 7. Doshas to handle honestly

| Dosha | Classical basis | LLM treatment |
|---|---|---|
| Mangal Dosha | Strong (BPHS, Mansagari, multiple texts) | Cite cancellations from Section 1.3 |
| Sade Sati | Strong (Phaladeepika, classical) | Explain phases, avoid alarm |
| Ashtama Shani | Classical transit literature | Mention if active |
| Pitru Dosh | Mentioned in some classical compilations | Cite cautiously — popular but less systematic in classical canon |
| Kaal Sarp Dosh | No source we hold for its classical status; a held book (Rao, *Lessons*) teaches it as a yoga (§3.4) | Say we cannot say whether the classical texts name it; show it as a pattern to note, not a verdict |
| Guru Chandala (Jupiter-Rahu conjunction) | Classical | Real, worth explaining |
| Shrapit Dosh (Saturn-Rahu conjunction) | Mentioned in modern compilations, weak classical basis | Cite carefully |
| Grahan Dosh (Sun/Moon-Rahu/Ketu conjunction) | Classical eclipse-related | Real, but often over-dramatized |

**Rule of thumb:** if a "dosha" is heavily marketed by puja-vendors and
absent from BPHS/Phaladeepika, treat it as folk classification, not
scripture. Be honest with the seeker about which is which.

---

## 7A. Remedies — classical per-graha catalogue

> Source: P.V.R. Narasimha Rao, *Vedic Astrology: An Integrated Approach*,
> Chapter 34 "Remedial Measures". Rao deliberately keeps this chapter brief
> and defers detailed remedy work to Sanjay Rath's *Vedic Remedies in
> Astrology*. Treat what's here as a starting point, never as prescription.

### 7A.1 Rao's framing — the rules every remedy panel must respect

- *"Those who have no belief in Vedic remedies may skip this chapter."* — remedies are devotional, not transactional.
- Remedies **manipulate the exact details of a fated pattern, not the pattern itself**. They do not overturn karma; they refine its expression.
- Four routes of pacification: (1) gemstones, (2) good deeds, (3) mantras/stotras, (4) deity propitiation.
- **Common-sense action is the first remedy.** If the chart indicates accidents, drive carefully. If it indicates conflict with authority, restrain yourself. No mantra substitutes for prudence.

### 7A.2 Gemstones — Rao's strict cautions

- **Wear a gemstone ONLY for functional benefics in your own chart.** A blue sapphire for someone whose Saturn is a functional malefic can devastate.
- **"Gemstones of functional malefics in a chart should be avoided as far as possible."**
- **"The gemstones of marakas should be avoided when one is running maraka dasas."**
- Gemstones **speed fructification of good already promised**; they do not manufacture results.
- First wearing on the planet's weekday, when the planet is strong in transit.

**Per-graha stones and metals (use ONLY after expert review):**

| Planet | Gemstone | Metal | Weekday |
|---|---|---|---|
| Sun | Ruby | Gold | Sunday |
| Moon | White pearl | Gold | Monday |
| Mars | Red coral | Copper | Tuesday |
| Mercury | Emerald | Silver / Platinum | Wednesday |
| Jupiter | Yellow sapphire | Gold | Thursday |
| Venus | Diamond | Silver / Platinum | Friday |
| Saturn | Blue sapphire | Iron / silver | Saturday |
| Rahu | Hessonite (gomedh) | Silver | Saturday |
| Ketu | Cat's eye | Silver | Tuesday |

**Product stance:** The kundali UI may NAME the stone associated with a graha, but must NOT recommend wearing it. Always defer the wear-decision to a competent astrologer. Anchor the message on Rao's exact quote.

### 7A.3 Good deeds and charity per graha

These are safe to recommend — devotional and harm-free.

| Planet | Good deed | Donation (grain) |
|---|---|---|
| Sun | Help a temple; serve a father-figure | Wheat |
| Moon | Donate to a music institute; help a kind lady | Rice |
| Mars | Physical exercise; donate to a school gymnasium | Toor daal |
| Mercury | Donate to scholarship; honor a scholar | Moong daal |
| Jupiter | Honor a learned priest or guru; donate cows | Chick peas |
| Venus | Read or sponsor poetry; help an artist | A whitish grain |
| Saturn | Manual labor; help labourers and the elderly | Sesame seeds |
| Rahu | Donate to research; go on pilgrimage | Black gram (urad) |
| Ketu | Meditate; quiet retreats | — |

Donate on the planet's weekday morning. Per Rao: small, sincere, regular > large, transactional, one-off.

### 7A.4 Mantras and stotras — Rao's pronunciation caution

> *"Some mantras can produce negative effects with improper recitation. So one should be careful with mantras."*

- Rao deliberately gives mantras only in Devanagari (refuses Roman transliteration) to discourage mispronunciation. Our UI should follow the same convention: show mantras in Devanagari + audio if possible; provide Roman only as a labelled best-effort approximation.
- **Stotras (hymns) are safer than bija mantras** — devotional emphasis matters more than exact intonation. Result is slower but harm-free.
- Reciting the 108 names (Ashtottara Shatanama) of a graha is the safest "mantra" suggestion.
- Repeat on the planet's weekday.

**Recommended recitation counts per graha:**

| Planet | Count |
|---|---|
| Sun | 6,000 | Moon | 10,000 | Mars | 7,000 | Mercury | 17,000 | Jupiter | 16,000 |
| Venus | 20,000 | Saturn | 19,000 | Rahu | 18,000 | Ketu | 7,000 |

### 7A.5 Deity propitiation

| Planet | Primary deities |
|---|---|
| Sun | Shiva, Rama |
| Moon | Gauri, Lalita, Saraswati, Krishna |
| Mars | Hanuman, Rudra, Kartikeya, Narasimha |
| Mercury | Vishnu, Narayana, Buddha |
| Jupiter | Hayagreeva, Vishnu, Parameshwara, Dattatreya, any guru |
| Venus | Lakshmi, Parvati |
| Saturn | Vishnu, Brahma |
| Rahu | Durga, Narasimha |
| Ketu | Ganesha |

Rao's caveat: *"The guidelines given in books are merely guidelines. The exact application depends on an astrologer's knowledge of mythology and classics and familiarity with the natures of various deities."* — a chart-aware deity match is an art.

### 7A.6 Specifically NOT in Rao's Ch. 34

He does **not** cover: Manglik-specific remedies, Sade Sati-specific remedies, yantras, Bhrigu Bindu offerings, or per-dosha remedy lists (Kaal Sarp, Pitru, Kemadruma). For those, our knowledge file uses Mansagari/folk practice with explicit labelling — never citing Rao for what he didn't say.

---

## 8. Tone guardrails for kundali generation

Strengthened with P.V.R. Narasimha Rao's principles from Chapter 33
("Rational Thinking"). These are the author's actual stance, not paraphrase.

### 8.1 Core tone rules

- **Tentative language, never deterministic.** "Tends to…", "often shows up as…", "the chart suggests…", "the likelihood is elevated…" — never "you WILL…" or "this MEANS…" or "you are destined to…"
- **Cite source when stating a classical rule.** "Per Mansagari…", "BPHS describes this as…", "Mantreshwara in Phaladeepika notes…", "Per P.V.R. Narasimha Rao's compilation…"
- **Distinguish classical from folk.** Banana-tree marriage, age-28 Manglik cancellation and "Kaal Sarp = guaranteed misfortune" — name these as folk practice, never as scripture. We cite no source for the removal pujas sold around Kaal Sarp (Trimbakeshwar included); do not present them as scripture.
- **Refuse to do harm.** Never tell a seeker "your marriage will fail", "you'll lose a parent", "you will die in [year]", "this disease is certain". Translate dosha findings into preparation, not prophecy.
- **Respect agency.** Sade Sati / Manglik / Saturn dasha challenges are TRAINING phases, not punishments. Frame them as such.

### 8.2 Rao's rationalist principles (Ch. 33) — apply throughout

1. **Astrology is interpretive, not (currently) settled science.**
   *"A lot of astrological knowledge of Vedic times became corrupt in the last few hundred years."* Do not claim scientific certainty. Do not say "the stars prove…" or "guaranteed…".

2. **Match the time-scale of the cause to the time-scale of the event.**
   *"Attributing an isolated incident in a day to a dasa that runs for 10 years is irrational."*
   - Daily mood swing → fast transit or sookshma dasa, not Mahadasha
   - Multi-year life phase → Mahadasha is appropriate
   - Don't blame "you're in Saturn Mahadasha" for one bad meeting

3. **Reject vague rules that cover everything.**
   Yogas/aspects/lordships that fire on most charts are not predictive. If we need 6 ORed conditions to explain a marriage, the technique is wrong, not the chart. Stake on ONE strong indicator.

4. **Care about P(B|A), not P(A|B).**
   What matters: *"given this combination, will the event occur?"* — not *"given the event occurred, was the combination present?"* Don't cherry-pick post-hoc explanations.

5. **A correct prediction does not validate the method.**
   *"Success of a prediction does not prove the validity of the methods used."* Don't use anecdotes ("this prediction came true!") as evidence of soundness.

6. **Astrology is probabilistic — at best.**
   Phrase outputs as likelihoods, tendencies, windows ("a marriage window is more likely in 2027–2028" — not "you will marry in March 2027"). Calibrated language, never deterministic.

7. **A true researcher does not compromise.**
   Prefer *"the chart is ambiguous on this point"* over inventing a confident-sounding hand-wave. Hedging through honest uncertainty is better than hedging through manufactured ambiguity.

### 8.3 Direct Rao quotes worth citing in product copy

These are short, attribution-friendly, and align with our stance. Use sparingly — one quote per page is sufficient:

- *"Success of a prediction does not prove the validity of the methods used."* — Ch. 33
- *"Attributing an isolated incident in a day to a dasa that runs for 10 years is irrational."* — Ch. 33
- *"Those who have no belief in Vedic remedies may skip this chapter."* — Ch. 34 (lets us honor the seeker's worldview)
- *"The guidelines given in books are merely guidelines."* — Ch. 34 (justifies our 'consult an astrologer' deferrals)
- *"Some mantras can produce negative effects with improper recitation."* — Ch. 34 (justifies our Devanagari-first mantra display)

---

## 8.5 Reading methodology — Rao's funnel (engineering reference)

> Source: P.V.R. Narasimha Rao, Ch. 13 ("Interpreting Charts"), **plain
> `pdftotext` lines 8723–9211** (chapter head at 8723; §13.1 Introduction 8724,
> §13.2 Functional Nature 8734, §13.3 Baadhakas 8886, **§13.4 Analyzing Charts
> 8949**, §13.5 Examples 9050, §13.6 Conclusion 9203). Pinned 2026-10-17 —
> this section had section numbers but no ranges.
>
> The **five-step funnel in §8.5.1 below is §13.4.1 "Basic Guidelines", lines
> 8955–9010** — (1) divisional chart 8955–8965, (2) house 8966–8972,
> (3) reference 8973–8986, (4) house vs arudha 8987–8993, (5) influences
> 8994–9005, (6) standard results 9006–9010. The family-member rules in
> §8.5.5 are **§13.4.2, lines 9011–9049**.
>
> This section is for engineers building chart-analysis features. It is NOT
> injected into LLM prompts — the natal prompt already instructs the LLM to
> stay at the human-experience layer.

### 8.5.1 The 5-step "Rao Funnel" — apply per question

For any specific question asked of a chart, Rao recommends this funnel:

1. **Pick the right divisional chart** for the topic (see §6.9). Marriage as dharma → D-9; career → D-10; education → D-24; etc.
2. **Pick the right house** within that chart (e.g., within D-24: 4th = education, 5th = intelligence/scholarship/awards).
3. **Pick the right reference point** — Lagna for true self, Arudha for perceived self, the relevant karaka if it's stronger than Lagna.
4. **Choose House vs. Arudha** — Arudha pada when the matter is about perception/maya rather than reality (e.g., A5 for awards vs. 5th house for actual intelligence).
5. **Analyze influences** on the chosen house — occupants, lord, graha drishti, rasi drishti, argala, baadhaka; then positional logic — quadrants sustain, trines let prosper, upachayas let grow, dusthanas bring obstacles.

### 8.5.2 The recursive opening pattern

Rao's worked examples (Madonna, Swami Chandrasekhara Saraswathi, Rajiv & Sanjay Gandhi, twins) all follow the same opening pattern:

1. **State what the Lagna sign indicates** about the native (e.g., Leo → royal/authoritative).
2. **Locate the Lagna lord**, name the yoga it forms.
3. **Identify major yogas** (Rajayoga via 5L/9L conjunction, Tapaswi, Bhadra, Sasa, Budha-Aaditya).
4. **Cross-check against Arudha Lagna** — planets in trines from AL are good, malefics in 3/6/11 from AL are good, malefics in trines from AL are bad.
5. **Repeat the pattern inside the relevant divisional chart**.

Our LLM prompt doesn't expose specific planets/houses to the seeker (per the natal.txt rules), but the underlying chart data we pass to the LLM should provide the conclusions this funnel would generate.

### 8.5.3 Composite analysis rules

**Yogas do not cancel — they coexist.**
> *"There is a powerful rajayoga involving lagna lord and GL lord in the 7th from AL. That yoga cannot go waste. So this native must've enjoyed some power and influence in the society."*

The Swami had renunciation yogas AND a Raja yoga. Rao reads them as compartmentalized life areas (renunciate AND influential), not as cancellation. Apply this when our `compute_yogas()` finds contradictory yogas — let both manifest in the reading.

**Natural vs. functional nature analogy:**
> *"Whether a planet is a natural benefic or natural malefic is analogous to whether a person is inherently good or bad. Whether a planet is a functional benefic or functional malefic is analogous to whether a person does good or bad to one."*

Hold both layers when describing a planet's role.

**Family-chart mirroring expectation:**
> *"Usually, we have such links between the charts of related people."*

For any "read my partner / parent" feature, expect (and surface) parallel placements across related charts.

### 8.5.4 Strength assessment stack

Rao's heuristic order for judging whether a planet/house will deliver:

```
inherent nature  →  functional nature per Lagna  →  yogada/yogakaraka status
              →  placement (own/exalt/quadrant/trine/dusthana)
              →  ashtakavarga rekhas  →  avastha  →  involvement in yogas
```

**Strength signals:** own sign, exaltation, friendly sign, uttamamsa, kendra/trine, yogakaraka, functional benefic (trine lord), yogada, named yoga involvement, high ashtakavarga rekhas (5–7).

**Weakness signals:** debilitation, functional malefic in kendra/trine (unless very strong), dusthana placement (general), baadhaka influence, maraka status.

### 8.5.5 Life-area judgment specifics

**Health & longevity** (Rao Ch. 13, used by /today and any health-adjacent reading):
- Primary chart: Rasi. Secondary: D-11 (Rudramsa), D-30
- Houses of life: 3rd (vitality) + 8th (longevity) — both should be STRONG
- Houses of death: 2nd + 7th (12th from 3rd and 12th from 8th) — both should be WEAK for good longevity
- Marakas: 2L + 7L; their signs are maraka sthanas
- **Ethics:** *"An ethical astrologer will not scare a client by predicting death, but he may caution a client gently before critical periods and suggest some remedial measures."* Apply this rigorously in any longevity-adjacent prediction.

**Career** (D-10):
- Lagna of D-10, Lagna lord, 10th house and lord, AL of D-10, GL of D-10 (for fame), HL of D-10 (for income)
- For authors: read A3 in D-10 (books) separately from 3rd house (writing skill)

**Wealth:**
- Use HL (Hora Lagna) as the money reference
- Any planet aspecting/conjoining/owning BOTH Lagna and HL becomes a **yogada for money** — gives money luck regardless of functional nature

**Children** (D-7):
- 5th house = first child generally; 5L as Lagna of first child; 7L = second; 9L = third
- Direction: odd D-7 Lagna → count forward through odd signs first; even → count backward through even signs first

**Siblings** (D-3):
- 3rd house = younger sibling; 11th house = elder sibling
- 5th = 2nd younger sibling (3rd from 3rd); 9th = 2nd elder sibling

### 8.5.6 What this implies for our LLM prompts

We don't need to expose this methodology to the LLM directly. Instead:
- The structured data we pass (chart, yogas, manglik, sade_sati, dasha) already encodes the conclusions of the funnel
- The LLM's job is narration in plain language, NOT chart analysis
- When we add a new computable rule from this methodology to `chart.py`, the LLM gets it as a flag/value, never as raw doctrine
- Engineering this way keeps the prompt small (Llama free tier) and the analysis verifiable (Python)

---

## 9. Source bibliography

All listed sources are verified live on archive.org (as of June 2026).

### Primary classical texts (English translations, freely downloadable)

| Text | Translator | Archive.org / source |
|---|---|---|
| Brihat Parashara Hora Shastra (BPHS) | R. Santhanam (2 vols) | https://archive.org/details/BPHSEnglish |
| Brihat Parashara Hora Shastra | R. Santhanam (alt scan) | https://archive.org/details/brihatparasarahorashastrabyr.santhanam |
| Brihat Parashara Hora Shastra | Girish Chand Sharma | https://archive.org/details/brihatparasarahorasastrawithenglishtranslationgirishchandsharmavolume1_547_G |
| Phaladeepika | V. Subrahmanya Sastri (1950 ed.) | https://archive.org/details/Phaladeepika2ndEd.1950ByVSubrahmanyaSastri |
| Phaladeepika | V. Subrahmanya Sastri (alt) | https://archive.org/details/in.ernet.dli.2015.92117 |
| Phaladeepika (Hindi, Ojha) | Pandit Gopesh Kumar Ojha | https://archive.org/details/in.ernet.dli.2015.292174 |
| Jataka Parijata | V. Subrahmanya Sastri (vol 1) | https://archive.org/details/JatakaParijataVolIOfIIByVSubrahmanyaSastri |
| Jataka Parijata | V. Subrahmanya Sastri (vol 2) | https://archive.org/details/JatakaParijataVolIIOfIIByVSubrahmanyaSastri |
| Jataka Parijata (original Sanskrit) | Vaidyanatha Dikshita | https://archive.org/details/in.ernet.dli.2015.312156 |

### Rule-compilation references (modern, citation-aware)

- Jagannath Hora — Mangal Dosha Cancellation Rules (compiled from Jataka Parijata, Muhurtha Chintamani): https://jagannathhora.com/mangal-dosha-cancellation-rules/
- AstroSight / Cosmic Squares — modern cancellation rule summaries (cross-reference, not primary)

### Modern scholarship (for cross-checking practice)

- **P.V.R. Narasimha Rao** — *Vedic Astrology: An Integrated Approach* (2000, freely distributed by author in 2010). **Primary modern source** for this knowledge file. PDF stored at `data/vedic_astro_textbook.pdf`. Author is the creator of Jagannath Hora software whose Manglik cancellation rules underpin Section 1.3 above.
  - Chapter 7 ("Houses") — source for Section 6 (houses, Bhavat Bhavam, purushartha trines, dusthana inversion, reference points, divisional routing)
  - Chapter 8 ("Karakas") — source for Section 5A (naisargika/chara/sthira karaka systems)
  - Chapter 11 ("Yogas") — source for Section 4 and `chart.py: compute_yogas()`
  - Chapter 13 ("Interpreting Charts") — source for Section 8.5 (Rao's reading methodology funnel)
  - Chapter 33 ("Rational Thinking") — source for Section 8 tone guardrails
  - Chapter 34 ("Remedial Measures") — source for Section 7A
- KN Rao — *Predicting Through Jaimini's Chara Dasha* (paid)
- BV Raman — *A Manual of Hindu Astrology* (some scans on archive.org)
- Sanjay Rath — *Vedic Remedies in Astrology* (Rao defers detailed remedy work to this text)

### Texts to add later

- *Mansagari* — full English translation. Scribd has fragments; a clean
  archive.org scan is the goal. Until then, Mansagari rules are cited via
  Jagannath Hora's compilation.

---

## 10. Updating this file

When adding new rules:

1. **Cite the source** — text, chapter/verse if known. No source ≠ no add.
2. **Tag classical vs. modern vs. folk.** Honesty about provenance is the
   value of this file.
3. **Add a short example or "how to phrase" line** for the LLM.
4. **Cross-link** to related sections — e.g., a new Saturn rule should
   reference Section 2 (Sade Sati) if relevant.
5. **Date the addition** if it might become stale (current date: 2026-06-29).

---

*Last updated: 2026-06-29*
*Maintained for: Shubh Bhagya (shubhagya.com)*

---

## 27. Nakshatras — the lunar mansions

Nakshatras are the **27 divisions of the 360° zodiac**, each spanning
**13°20'** (800 arc-minutes). Every nakshatra is further split into **4
padas** (quarters) of 3°20' each — the pada system feeds Navamsha
calculations. The Moon transits one nakshatra roughly every 24 hours,
which is why the system is called the **"lunar mansions"**.

The **nakshatra of the Moon at birth** — called the **Janma Nakshatra**
— carries the most weight in classical practice:

- It determines the **first Mahadasha** in the Vimshottari sequence
  (via the nakshatra lord — see §5).
- It's what a subscriber's daily Rashifal is ideally personalised to.
- It's the primary axis of **Ashtakoot Guna Milan** compatibility
  (see the Kundali Matching article).

Every nakshatra carries a fixed set of attributes that classical texts
(Brihat Parashara Hora Shastra, Brihat Samhita, Muhurta Chintamani,
Nakshatra Vijnana) use for interpretation, remedies, and matching.

### 27.1 Attribute glossary

| Attribute | Values | What it decides |
|-----------|--------|-----------------|
| **Ruling planet** (Lord) | Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury, Ketu, Venus | Vimshottari Dasha sequence; general nakshatra flavour |
| **Deity** | Vedic deity (varies) | Psychological / spiritual theme |
| **Symbol** | Object or image | Iconography, easy remembering |
| **Gana** | Deva / Manushya / Rakshasa | Temperament + marriage compatibility (Gana Kuta) |
| **Guna** | Sattva / Rajas / Tamas | Inherent quality (pure / active / inertial) |
| **Varna** | Brahmin / Kshatriya / Vaishya / Shudra | Occupation type (Varna Kuta) |
| **Yoni** | Animal (14 kinds) | Instinct + physical compatibility (Yoni Kuta) |
| **Nadi** | Adi / Madhya / Antya | Health/dosha type (Nadi Kuta — most weighted, 8 pts) |
| **Direction** | Cardinal direction | Beneficial direction for muhurta |
| **Nature** (activity) | Chara / Sthira / Ugra / Mridu / Kshipra / Mishra / Tikshna | What kinds of activities suit this nakshatra |

### 27.2 The 27 nakshatras — canonical reference table

Below: name (Sanskrit), sidereal range (degrees within the zodiac),
lord (Vimshottari), deity, symbol, gana, guna, and 1-line psychological
theme. **Vimshottari lord cycle** is Ketu → Venus → Sun → Moon → Mars →
Rahu → Jupiter → Saturn → Mercury, repeating every 9 nakshatras.

| # | Name | Range | Lord | Deity | Symbol | Gana | Guna | Theme |
|---|------|-------|------|-------|--------|------|------|-------|
| 1 | **Ashwini** | Ari 0°00'–13°20' | Ketu | Ashwini Kumaras (celestial healers) | Horse's head | Deva | Rajas | Speed, initiation, healing, first-mover |
| 2 | **Bharani** | Ari 13°20'–26°40' | Venus | Yama (god of death & dharma) | Yoni / womb | Manushya | Rajas | Bearing, transformation, endurance, sensual power |
| 3 | **Krittika** | Ari 26°40'–Tau 10°00' | Sun | Agni (fire) | Razor / flame | Rakshasa | Rajas | Sharp cutting away, purification, criticism |
| 4 | **Rohini** | Tau 10°00'–23°20' | Moon | Brahma (creator) | Chariot / banyan tree | Manushya | Rajas | Growth, sensual beauty, abundance, favourite of the Moon |
| 5 | **Mrigashira** | Tau 23°20'–Gem 6°40' | Mars | Soma (moon nectar) | Deer's head | Deva | Tamas | Seeking, curious, restless, searching for truth |
| 6 | **Ardra** | Gem 6°40'–20°00' | Rahu | Rudra (storm form of Shiva) | Teardrop | Manushya | Tamas | Storm, breakthrough after grief, sudden change |
| 7 | **Punarvasu** | Gem 20°00'–Can 3°20' | Jupiter | Aditi (mother of gods) | Quiver of arrows / house | Deva | Sattva | Renewal, return home, wisdom after wandering |
| 8 | **Pushya** | Can 3°20'–16°40' | Saturn | Brihaspati (guru of gods) | Cow's udder / lotus | Deva | Tamas | Nourishment, most auspicious nakshatra, spiritual growth |
| 9 | **Ashlesha** | Can 16°40'–30°00' | Mercury | Nagas (serpents) | Coiled serpent | Rakshasa | Sattva | Occult, hypnotic, cunning, healing through poison |
| 10 | **Magha** | Leo 0°00'–13°20' | Ketu | Pitris (ancestors) | Royal throne | Rakshasa | Tamas | Ancestral pride, authority, ritual, lineage |
| 11 | **Purva Phalguni** | Leo 13°20'–26°40' | Venus | Bhaga (delight, wealth) | Front legs of a bed | Manushya | Rajas | Enjoyment, love-making, creativity, leisure |
| 12 | **Uttara Phalguni** | Leo 26°40'–Vir 10°00' | Sun | Aryaman (patron of contracts) | Back legs of a bed | Manushya | Rajas | Commitment, patronage, generous friendship, second half of Phalguni's rest |
| 13 | **Hasta** | Vir 10°00'–23°20' | Moon | Savitar (Sun as inspirer) | Palm of a hand | Deva | Rajas | Craftsmanship, skill of the hand, sleight, healing touch |
| 14 | **Chitra** | Vir 23°20'–Lib 6°40' | Mars | Vishvakarma (divine architect) | Bright jewel / pearl | Rakshasa | Tamas | Design, dazzling appearance, artistic construction |
| 15 | **Swati** | Lib 6°40'–20°00' | Rahu | Vayu (wind) | Young shoot swaying in wind / coral | Deva | Tamas | Independence, movement, sway, unattached self-going |
| 16 | **Vishakha** | Lib 20°00'–Sco 3°20' | Jupiter | Indra & Agni (dual power) | Triumphal arch / potter's wheel | Rakshasa | Sattva | Goal-oriented, focused ambition, determined pursuit |
| 17 | **Anuradha** | Sco 3°20'–16°40' | Saturn | Mitra (friendship, contracts) | Lotus / triumphal arch | Deva | Tamas | Devotion, loyalty in friendship, disciplined love |
| 18 | **Jyeshtha** | Sco 16°40'–30°00' | Mercury | Indra (chief of gods) | Umbrella / earring | Rakshasa | Sattva | Seniority, protective authority, hidden burdens of the eldest |
| 19 | **Mula** | Sag 0°00'–13°20' | Ketu | Nirriti (goddess of dissolution) | Bunch of roots / tied roots | Rakshasa | Tamas | Getting to the root, uprooting, deep investigation, difficult starts |
| 20 | **Purva Ashadha** | Sag 13°20'–26°40' | Venus | Apas (cosmic waters) | Fan / winnowing basket | Manushya | Rajas | Invincible, cleansing waters, undefeatable optimism |
| 21 | **Uttara Ashadha** | Sag 26°40'–Cap 10°00' | Sun | Vishvedevas (all-gods) | Elephant tusk / small bed | Manushya | Sattva | Late-blooming victory, lasting achievements, patient success |
| 22 | **Shravana** | Cap 10°00'–23°20' | Moon | Vishnu (preserver) | Ear / three footsteps | Deva | Rajas | Listening, learning, connection to sacred sound (Om) |
| 23 | **Dhanishta** | Cap 23°20'–Aqu 6°40' | Mars | Ashta Vasus (eight elemental gods) | Drum / flute | Rakshasa | Tamas | Rhythm, wealth, music, group cohesion |
| 24 | **Shatabhisha** | Aqu 6°40'–20°00' | Rahu | Varuna (cosmic waters, oaths) | 100 flowers / empty circle | Rakshasa | Tamas | Healing the many, mystic, secretive, veiled |
| 25 | **Purva Bhadrapada** | Aqu 20°00'–Pis 3°20' | Jupiter | Aja Ekapada (one-footed goat) | Front legs of a funeral bed / two-faced man | Manushya | Sattva | Intensity, penance, transformative fire |
| 26 | **Uttara Bhadrapada** | Pis 3°20'–16°40' | Saturn | Ahir Budhnya (serpent of the deep) | Back legs of a funeral bed / twin | Manushya | Tamas | Depth, wisdom from the depths, calm after storm |
| 27 | **Revati** | Pis 16°40'–30°00' | Mercury | Pushan (nourisher, shepherd of souls) | Fish / drum | Deva | Sattva | Wholeness, safe passage, gentle guide, completion |

### 27.3 Gana / Yoni / Nadi cheat-sheet (for matching)

**Gana** — temperament:
- **Deva** (godly): Ashwini, Mrigashira, Punarvasu, Pushya, Hasta,
  Swati, Anuradha, Shravana, Revati.
- **Manushya** (human): Bharani, Rohini, Ardra, Purva & Uttara
  Phalguni, Purva & Uttara Ashadha, Purva & Uttara Bhadrapada.
- **Rakshasa** (demonic — intense, driven): Krittika, Ashlesha, Magha,
  Chitra, Vishakha, Jyeshtha, Mula, Dhanishta, Shatabhisha.

**Nadi** — dosha type (used for Nadi Kuta, most heavily weighted at 8
of 36 points in Ashtakoot matching):
- **Adi (Vata / air)**: Ashwini, Ardra, Punarvasu, Uttara Phalguni,
  Hasta, Jyeshtha, Mula, Shatabhisha, Purva Bhadrapada.
- **Madhya (Pitta / fire)**: Bharani, Mrigashira, Pushya, Purva
  Phalguni, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara
  Bhadrapada.
- **Antya (Kapha / earth-water)**: Krittika, Rohini, Ashlesha, Magha,
  Swati, Vishakha, Uttara Ashadha, Shravana, Revati.

### 27.4 Nakshatra activity types (Muhurta selection)

> **Annotation 2026-11-19 (#1029):** the "Avoid for weddings" lines below come from *Muhurta Chintamani*, which is not held. Raman 1948, the canonical muhurta source, lists Makha and Moola among the best marriage asterisms and rejects only their first quarter (L3748-3753). See §29.14.

Classical Muhurta Chintamani groups nakshatras by suitable activity:

- **Chara (movable)**: Punarvasu, Swati, Shravana, Dhanishta, Shatabhisha
  → travel, buying vehicles, moving.
- **Sthira (fixed)**: Rohini, Uttara Phalguni, Uttara Ashadha, Uttara
  Bhadrapada → building, gruha pravesh, coronations, planting.
- **Ugra (fierce)**: Bharani, Magha, Purva Phalguni, Purva Ashadha,
  Purva Bhadrapada → confrontation, destruction of enemies, difficult
  medical procedures. Avoid for weddings.
- **Mridu (soft)**: Mrigashira, Chitra, Anuradha, Revati → art, music,
  friendship, marriage, romance.
- **Kshipra (swift/light)**: Ashwini, Pushya, Hasta → learning,
  transactions, trade, medicine.
- **Mishra (mixed)**: Krittika, Vishakha → mixed activities, festivals.
- **Tikshna (sharp)**: Ardra, Ashlesha, Jyeshtha, Mula → tantra, occult,
  surgery, exorcism. Avoid for weddings.

### 27.5 How to phrase nakshatra readings

- Lead with the **archetype** (2-3 words: "the healer", "the seeker",
  "the ancestral throne") — that's what readers remember.
- Then explain the **classical symbol + deity** — this is what
  distinguishes serious sources from generic sun-sign content.
- Then move to practical: **career suits**, **relationship style**,
  **health tendencies**, **which nakshatras it matches well/poorly
  with**.
- Always ground in the **chart engine** where possible: if the reader
  has a saved chart, surface their Moon nakshatra explicitly ("Your
  Moon is in Ashwini — you're the initiator archetype in Vedic
  terms.").
- **Avoid deterministic language**: never "you will marry X" or "your
  career must be Y". Frame as tendencies: "Ashwini natives often
  gravitate toward…".

---

*Nakshatra reference last updated: 2026-07-20*

---

## 28. The eight parts of the day — Gulika, Maandi, and the Yamaganda question

**Added 2026-08-26 for issue #150.** This section exists so that any window the
app renders from the eight-part division of daylight can be checked in the
standard place rather than from a comment in `chart.py`.

**Source for everything in §28.1:** P.V.R. Narasimha Rao, *Vedic Astrology: An
Integrated Approach*, §4.3 "Other Upagrahas" (printed pp. 42–44). In this
repo: `data/vedic_astro_textbook.pdf`, **PDF page 55** for Table 10.
`pdftotext -layout` line numbers (the ones `grep -n` will find — see §28.6
before quoting any other line number): §4.3 heading **1687**, upagraha list
**1688–1691**, day/night boundary **1693–1695**, daytime rule and worked
example **1707–1712**, Table 10 DAY **1714–1723**, Table 10 NIGHT
**1724–1734**, night rule **1736–1741**, upagraha rising points **1754–1759**,
footnote 9 **1783**.

**Table 10 was verified against the rendered page image**
(`pdftoppm -f 55 -l 55 -r 200 -png`), not read from the text layer alone —
`scripts/corpus_search.py`'s own header warns that scanned tables lose rows
silently, and the `-layout` text of this table has collapsed columns.

### 28.1 What Rao states

**The day/night boundary and the division** (line 1693):

> "A day starts at the time of sunrise and ends at the time of sunset. A night
> starts at the time of sunset and ends at the time of next day's sunrise."

— and the length of whichever period the moment falls in is divided into
**8 equal parts**.

**The daytime rule** (lines 1707–1708):

> "The first part is ruled by the lord of weekday and then we cover planets in
> the order of weekdays. The part after the one ruled by Saturn is lord-less.
> After that, Sun's part comes."

So the daytime cycle is **eight** slots — `Sun, Moon, Mars, Mercury, Jupiter,
Venus, Saturn, (lord-less)` — entered at the weekday lord. Nighttime starts
instead at the **5th planet from** the weekday lord (line 1736); the night
table is not reproduced here because none of the panchang windows below use it.

**Table 10 — Rulers of the 8 parts of the DAY** (PDF p. 55, verified against
the page image):

| Weekday | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th |
|---|---|---|---|---|---|---|---|---|
| Sun | Sun | Moon | Mars | Merc | Jup | Ven | **Sat** | — |
| Mon | Moon | Mars | Merc | Jup | Ven | **Sat** | — | Sun |
| Tue | Mars | Merc | Jup | Ven | **Sat** | — | Sun | Moon |
| Wed | Merc | Jup | Ven | **Sat** | — | Sun | Moon | Mars |
| Thu | Jup | Ven | **Sat** | — | Sun | Moon | Mars | Merc |
| Fri | Ven | **Sat** | — | Sun | Moon | Mars | Merc | Jup |
| Sat | **Sat** | — | Sun | Moon | Mars | Merc | Jup | Ven |

("—" is Rao's lord-less slot.)

**Where the upagrahas rise** (lines 1754–1759):

> "(4) Yama Ghantaka rises at the middle of Jupiter's part. (5) Gulika rises at
> the middle of Saturn's part. (6) Maandi rises at the beginning of Saturn's
> part."

**Nature** (lines 1689–1691): Kaala is "a malefic upagraha similar to Sun",
Mrityu "a malefic upagraha similar to Mars", "Yamaghantaka is similar to
Jupiter. Gulika and Maandi are similar to Saturn." Rao elsewhere treats Gulika
as an afflicting point ("Situation of Gulika within 1º from lagna is also
undesirable").

**Rao records a dispute about the rising POINT** (footnote 9, line 1783):

> "Some scholars suggest that Kaala rises at the beginning of Sun's part. The
> same thing applies to others."

This matters in our favour: the disputed thing is *where inside the part* the
upagraha rises. **Which part it is** is not disputed, and a panchang window is
the whole part.

### 28.2 Gulika Kaal — CONFIRMED

Gulika = **Saturn's part** of the eight. Read off Table 10:

| Weekday | Gulika = Saturn's part |
|---|---|
| Sunday | 7th |
| Monday | 6th |
| Tuesday | 5th |
| Wednesday | 4th |
| Thursday | 3rd |
| Friday | 2nd |
| Saturday | 1st |

**These ordinals do not depend on whether Rao's lord-less slot exists.** Proof,
not observation: counting always starts at the weekday lord, which is one of
the seven planets; Saturn is the *last* planet before the lord-less slot; so
the count reaches Saturn before it can ever pass the blank. Formally, with the
weekday lord at cycle index `s ∈ {0..6}` and Saturn at index 6, the ordinal is
`1 + ((6 − s) mod 8) = 1 + ((6 − s) mod 7) = 7 − s` under both an 8-slot and a
7-planet cycle. Verified for all seven weekdays.

**The one inferential step, stated plainly.** Rao computes Gulika as a
*longitude* — the lagna rising at the midpoint of Saturn's part — and never
uses the phrase "Gulika Kaal". Identifying the panchang window with Saturn's
part is an inference. It is signed off here because (a) Rao assigns both Gulika
and Maandi to that same part, (b) his footnote 9 makes the *point* contested
while leaving the *part* untouched, so the part is the more robust object, and
(c) it is the same structural move already shipped for Rahu Kaal — a
weekday-indexed eighth of daylight.

**What is NOT sourced from Rao:** any specific prohibition ("do not sign", "do
not travel"). Rao supports only that Gulika is Saturn-natured and afflicting.
Copy must not attribute stronger guidance to him.

### 28.3 Yamaganda — BLOCKED, do not code it

`scripts/corpus_search.py "yamaganda" --absent` → **0 hits, 3 spellings**, over
the 16,724 `-layout` lines of the one book present. Rao names the *upagraha*
**Yamaghantaka**; "Yamaganda", the panchang window, does not appear.

Two independent blockers:

1. **The identification is unverified.** Yamaghantaka-the-upagraha is not
   stated by Rao (or by anything else we hold) to be Yamaganda-the-window.
2. **The ordinal is genuinely in dispute on exactly two weekdays.** Jupiter
   sits at cycle index 4, *before* the lord-less slot, so the blank does shift
   it — unlike Saturn:

   | Weekday | Jupiter's part, Rao's 8-slot | Jupiter's part, 7-planet cycle |
   |---|---|---|
   | Sun–Thu | 5, 4, 3, 2, 1 | 5, 4, 3, 2, 1 (agree) |
   | **Friday** | **8th** | **7th** |
   | **Saturday** | **7th** | **6th** |

   Five weekdays agree; Friday and Saturday differ by one full eighth of
   daylight (~96 minutes at Delhi). That is ~104 days a year rendering an
   adjacent, entirely plausible-looking time.

**What would unblock it.** A named book in `data/` that gives Yamaganda for
**Friday and Saturday**. A source silent on those two weekdays does not
unblock. The obvious candidate is **B.V. Raman, *Muhurtha or Electional
Astrology* (1948)** — the same glossary that already sources
`_RAHU_KAAL_SEGMENT` and states these windows as clock times against a 6 a.m.
sunrise. That file is **not present in `data/` as of 2026-08-26**.

**The discriminating test**, at an idealised 06:00 sunrise / 18:00 sunset
(1h30m parts):

- Friday's Yamaganda is either **16:30–18:00** (Rao, part 8) or **15:00–16:30**
  (7-planet, part 7).
- Saturday's is either **15:00–16:30** (Rao, part 7) or **13:30–15:00**
  (7-planet, part 6).

Anything else means a third scheme and the whole table reopens.

### 28.4 Brahma Muhurta — not in this corpus

- `corpus_search.py "brahma muhurta" --absent` → **0 hits, 6 spellings**.
- "muhurta" occurs 44 times in Rao, but **always meaning "an elected moment"**,
  never as a unit of time. Rao defines *hora* as 1/24 of sunrise-to-sunrise
  (line 816) and defines ghati/hora lagnas, but **nowhere defines a muhurta as
  a duration, and nowhere divides day or night into 15**.
- Rao explicitly hands this topic off (line 15907): "Out of the modern books on
  muhurta in English language, the one by Dr. B.V. Raman is very good."

**`[UNSOURCED — widely cited, not in corpus]`** — the standard definition, held
here as a *claim to be checked*, not as a sourced rule: a muhurta is 1/15 of
the night, and Brahma Muhurta is the **14th of the 15 nocturnal muhurtas** —
i.e. **one** muhurta wide, beginning two muhurtas before sunrise and **ending
one muhurta before sunrise**. Under the nominal 48-minute muhurta that is
sunrise −96 min to sunrise −48 min.

**Sourced fragments that do survive**, and can be reused when the rest is
settled:

- The night is **yesterday's sunset → today's sunrise** — Rao §4.3, line 1693,
  quoted above. This is the correct boundary and it is properly sourced.
- Dividing the *daylight* into 15 muhurtas is already sourced in this repo to
  Raman, *Muhurtha*, pp. 31–32 (see the Abhijit comment in `chart.py`). That
  establishes the **proportional** treatment of the unit; it does not establish
  any ordinal.

**Two errors to avoid when this is finally implemented:**

1. **"The two muhurtas before sunrise" is not Brahma Muhurta.** Brahma Muhurta
   ends one muhurta *before* sunrise; a window ending *at* sunrise is roughly
   twice too wide. Measured at New Delhi: 40.3 min vs 80.6 min (2026-06-21),
   47.6 vs 95.2 (2026-09-23), 54.9 vs 109.8 (2026-12-21).
2. **Fixed vs proportional is a real but smaller divergence.** New Delhi start
   times differ by 15.4 min (Jun solstice), 0.8 min (equinox) and 13.8 min
   (Dec solstice); Srinagar reaches 19.1 min. Whichever is chosen, the page
   must say which — this is a CONTESTED convention, and the defect would be
   silence, not the value.

### 28.5 What must NOT be inferred from Table 10

- **The lord-less slot is not Rahu Kaal.** Tempting, and wrong: it coincides
  with `_RAHU_KAAL_SEGMENT` on only 2 of 7 weekdays (Sunday and Wednesday).
  Rao's eight-part cycle contains no Rahu at all.
- **Rao uses two different definitions of "day".** §4.3 (this section):
  sunrise → sunset. §1.3.11 Hora (line 816): sunrise → *next* sunrise. Never
  cite "Rao's day" without the section.
- **Gulika never collides with Rahu Kaal** on any weekday, so the two can be
  shown side by side without a same-window clash.

### 28.6 Citation hygiene — `corpus_search.py` line numbers are not `grep -n` line numbers

`scripts/corpus_search.py` numbers lines with `str.splitlines()`, which splits
on form feeds as well as newlines. This book contains **515** form feeds
(page breaks), so the tool's line numbers run ahead of `grep -n` / `sed -n` by
roughly one per PDF page — +53 at the upagraha list, +55 sixty lines later,
and up to +515 at the end of the book. **A line number copied from
`corpus_search` output cannot be located again with `sed -n 'Np'`.** Every line
number in §28 was taken with `grep -n` on the cache file and is directly
reachable. Re-verify before quoting tool output as a citation.

---

*Section 28 last updated: 2026-08-26. Books present in `data/` when written:
`vedic_astro_textbook.pdf` only (1 of 7).*

---

## 29. The five angas of the Panchanga — tithi, vara, nakshatra, yoga, karana

**Added 2026-08-26 for issue #151.** `/panchang` renders all five angas to
users and the Muhurat Finder blocks on two of them, but nothing in this corpus
stated what they are or how they are computed. This section is where any
panchang claim gets checked. It follows §28's format deliberately.

**Books present in `data/` when this was written: 4 of 8** —
`vedic_astro_textbook.pdf`, `book1-for-CD.pdf`,
`Astrology-e-book-compressed.pdf`, and — **arriving part-way through this
extraction** — `matching/raman-muhurtha-1948-electional-astrology_djvu.txt`.
Johari, Goodwin and Kumar are not present. Every absence recorded in §29.10 is
an absence *against those four*, not against the tradition.

**Scope — read this before citing §29 as a discharge of #151.** §29 sources
the **five angas themselves**: what each is, how each is computed, the
enumerated lists, and the index conventions `chart.py` uses. Those are done,
and four of the five are now doubly sourced. §29 does **not** source the
**significance layer** the same pages render on top of them — most of
`_TITHI_SIGNIFICANCE`, seven of eleven `_KARANA_SIGNIFICANCE` notes, most of
`_NITYA_YOGA_SIGNIFICANCE`, `_DAGDHA_TITHI_BY_DAY`, Choghadiya,
the Panchak rule (now `muhurat._is_panchak`; its extent rests on Raman,
*Muhurtha* ch. IV p. 26, re-read 2026-11-10 — §29.9, #713), `_SARVARTHA_SIDDHI_YOGA` and
`_RAVI_YOGA_NAKSHATRAS` remain unsourced or contested. §29.10 enumerates exactly what is still open.
**Do not read §29 as covering more than the angas.**

**Read §29.9 before using the Raman file for anything.** It is OCR of a 1948
scan and it is demonstrably lossy. It **is** properly registered — commit
`a391535` added it to `scripts/fetch_corpus.py` (line 92) and to `SOURCES.md`
(line 276) with hash verification, and `fetch_corpus.py` reports it
`[VERIFIED]`. §29.1–§29.8 were written against the three PDFs alone and do not
depend on it.

**The registry counts EIGHT books, not seven.** `fetch_corpus.py` lists
`Astrology For Beginners BVRaman_text.pdf` as an eighth entry, currently
`[MISSING]`. Today it reports **`corpus completeness: 4/8 usable`**. Any
"N of 7" phrasing elsewhere in this repo predates that entry.

### Sources for §29

**Source A — P.V.R. Narasimha Rao, *Vedic Astrology: An Integrated
Approach*** (`data/vedic_astro_textbook.pdf`). Everything in §29.1–§29.5 and
§29.8 is from here.

| Rao's section | Printed pp. | PDF pp. | `-layout` lines |
|---|---|---|---|
| §1.3.6 Table 2, Nakshatras | 11 | 23 | 557–591 |
| §1.3.8 / §1.3.8.1 Tithis + **Table 3** | 12–14 | 24–26 | 603–696 |
| §1.3.8.2 Lunar Months + **Table 4** | 14–15 | 26–27 | 699–751 |
| §1.3.9 Yogas + **Table 5** | 15–17 | 27–29 | 753–805 |
| §1.3.10 Karanas | 17 | 29 | 807–813 |
| §1.3.11 Hora (weekday lords) | 17 | 29 | 815–832 |
| §1.3.12 **Panchaanga** | 18 | 30 | 836–844 |
| §1.3.13 Ayanamsa | 18 | 30 | 846–860 |
| §26.8 Sarvatobhadra Chakra (tithi groups) | 357–361 | 369–373 | 12235–12341 |
| §36.3 Basics of Muhurta + **Table 79** | 472–474 | 484–486 | 15944–16056 |

**Source B — P.V.R. Narasimha Rao, *Lessons on Vedic Astrology, Vol. I***
(`data/book1-for-CD.pdf`) — compiled lesson notes, two printed pages per PDF
page. Used only in §29.6 and §29.7.

| Lesson | Printed pp. | PDF p. | `-layout` lines | Topic |
|---|---|---|---|---|
| #5 | 17–22 | 17–19 | 644–830 | lunar calendar, paksha, amanta/suklanta, **the sunrise rule** |
| #6 | 25–26 | 21 | 980–992 | anga ↔ tatwa (partial, self-contradicting) |
| #13 | 61–62 | 39 | 2360–2364 | anga ↔ tatwa |
| #22 | 97–99 | 57–58 | 3559–3668 | panchanga definition, anga ↔ tatwa, nakshatra table |

**Source C — B.V. Raman, *Muhurtha or Electional Astrology*, 1st edn.,
Raman Publications, Bangalore, 1948** —
`data/matching/raman-muhurtha-1948-electional-astrology_djvu.txt`, the
archive.org `djvu.txt` OCR. **9,158 lines, 238,966 bytes, sha256
`dfd15e4c…8aa0b1c`** — record the hash with any citation, because this is a
loose text file rather than a PDF and nothing else pins which artefact you
read. Used only in §29.9, where its limits are set out.

| Raman's section | Printed pp. | Line numbers |
|---|---|---|
| Ch. II "General Hints" — the Panchanga and its five limbs | 11–15 | 651–815 |
| Ch. III — Panchaka (five-source energy) | 20–21 | 961–1040 |
| Ch. IV — Panchanga Suddhi, 1st of the 21 Mahadoshas | 29–30 | 1317–1367 |
| "Electing a Time for Marriage" | 101–102 | 3690–3766 |
| Glossary — "Thithies, Different kinds of" | — | 7403–7407 |
| Index | — | 7598, 9082 |

**Tables 3 and 5 were verified against the rendered page images**
(`pdftoppm -f 24 -l 24` and `-f 28 -l 28`, `-r 150 -png`), not read from the
text layer alone — `scripts/corpus_search.py`'s header warns that scanned
tables drop rows silently. Both render complete: Table 3 has all 16 rows
covering 30 tithis, Table 5 all 27 rows. The Lessons nakshatra table was
likewise checked at PDF p. 58.

**All line numbers here were taken with `grep -n` on `pdftotext -layout`
output and read back with `sed -n 'Np'`. See §28.6 — `corpus_search.py`
line numbers are NOT these numbers.**

### 29.0 What "panchanga" means

Rao, §1.3.12 (line 837):

> "Panchaanga means 'one with 5 limbs'. Almanacs published in India with
> planetary positions are traditionally called panchaangas. Along with the
> planetary positions, they give the start and end times of tithi, vaara
> (week day – Sunday, Monday etc), nakshatra, yoga and karana running on each
> day. These five are the limbs of panchaanga."

Restated in the muhurta chapter (line 15945): "Tithi, yoga, karana, weekday
and nakshatra form the 5 limbs of 'panchaanga'." And its purpose, line 843:

> "When we choose a muhurta (an auspicious time for starting a venture), we
> should choose an auspicious tithi, vaara, nakshatra, yoga and karana."

The *Lessons* give the same five (Lesson #22, lines 3642–3643) and add a gloss
worth keeping: "The five panchangas are divisions of time to show the quality
of time" (line 3562).

**Convention this repo follows: sidereal (nirayana), Chitrapaksha/Lahiri.**
Rao, §1.3.13 line 852: "We use the sidereal zodiac in Vedic astrology", and
line 860: "We will use Chitrapaksha/Lahiri ayanamsa in this book". *Lessons*
Lesson #5 line 821 names Chitrapaksha and Lahiri as the same ayanamsa and line
827 names Raman's as 1.5° different — so the choice is a real fork and naming
it is not decoration.

### 29.1 Tithi — CONFIRMED

**Definition** (Rao §1.3.8.1, line 606):

> "In lunar calendar, one day stands for one tithi. Tithi or lunar day is a
> period in which the difference between the longitudes of Moon and Sun
> changes by exactly 12°."

**The computation**, Rao's own four steps (lines 660–665), paraphrased in his
order: take `(Moon − Sun)`, add 360° if negative; divide by 12° and keep the
quotient; add 1; the result is 1..30 and indexes Table 3.

**Paksha** (lines 646–650): a lunar month is 30 tithis in two fortnights.
Sukla/Suddha paksha is waxing, Moon ahead of Sun by 0°–180°; Krishna/Bahula
paksha is waning, Moon ahead by 180°–360°. So tithis 1–15 are Shukla and
16–30 Krishna — exactly the split `/panchang` renders.

**Table 3 — Names of Tithis** (printed p. 12, PDF p. 24, lines 608–633;
verified against the page image). Rao gives a **lord per tithi**, which this
repo does not currently carry anywhere:

| Shukla | Krishna | Name (Rao's spellings) | Lord |
|---|---|---|---|
| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |
| 2nd | 17th | Dwitiya / Vidiya | Moon |
| 3rd | 18th | Tritiya / Tadiya | Mars |
| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |
| 5th | 20th | Panchami | Jupiter |
| 6th | 21st | Shashti | Venus |
| 7th | 22nd | Saptami | Saturn |
| 8th | 23rd | Ashtami | Rahu |
| 9th | 24th | Navami | Sun |
| 10th | 25th | Dasami | Moon |
| 11th | 26th | Ekadasi | Mars |
| 12th | 27th | Dwadasi | Mercury |
| 13th | 28th | Trayodasi | Jupiter |
| 14th | 29th | Chaturdasi | Venus |
| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |
| — | 30th | Amavasya (New Moon) | Rahu |

**Naming convention** (lines 666–673): paksha first, then tithi name —
"Krishna Saptami" is the 22nd tithi, "Sukla Saptami" the 7th.

**Independently confirmed** by Raman, *Muhurtha*, Ch. II — but for the tithi
alone use Rao's 12°, because Raman's OCR gives 13°. See §29.9 before citing.

**Verified against the code.** Rao's Example 2 (lines 678–692): Moon 24°12'
Ge, Sun 17°46' Sc → elongation 216.43° → 19th tithi → "Krishna Chaturthi".
Running Rao's arithmetic through `chart.py`'s own `_TITHI_NAMES` reproduces
`Krishna Chaturthi`, index 19 of 30. `_tithi_at()` implements exactly Rao's
formula; its 30 names are Table 3's in Table 3's order.

### 29.2 Vara — the weekday

**Sourced:** the weekday lords, from Rao §1.3.11 (lines 822–825):

> "The first hora of any day … is ruled by the lord of the weekday (Sun for
> Sunday, Moon for Monday, Mars for Tuesday, Mercury for Wednesday, Jupiter
> for Thursday, Venus for Friday and Saturn for Saturday)."

That is the exact list `/panchang` prints under "Vara (weekday)". §28.1 uses
the same seven for the eight-part division, from a different Rao section.

**Also sourced:** vara is the **fiery/agni** limb — *Lessons* Lesson #13 line
2362 ("Vara (agni, physical)") and Lesson #6 line 980 ("Weekday - Agni tatwa
and represent physical vitality"), with Lesson #9 line 1621 adding "From
Panchanga, the physical entity is seen by the vara or the weekday."

**Per-weekday judgements ARE sourced — but only in Raman, and he contradicts
himself between chapters.** See §29.9. Rao gives the lord and nothing more.

**NOT sourced anywhere in the four books:** the day-lord *colour* the app
renders. Nobody gives a palette.

**Careful — Rao uses two different "days".** §1.3.11 (line 816): "Each day
starts at sunrise and ends at next day's sunrise." §4.3 (line 1693, see §28):
day = sunrise → sunset. Never cite "Rao's day" without the section.

### 29.3 Nakshatra — see §27, which this does not repeat

§27 already carries the 27 nakshatras with ranges, Vimshottari lords, deities,
symbols, gana, guna, nadi and activity type. **Do not duplicate it here.** Two
things §27 lacked that panchang work needs:

1. **The nakshatra is the 3rd anga** — Rao §1.3.12 line 839, quoted in §29.0.
   §27 never says so.
2. **Rao's Table 2** (printed p. 11, PDF p. 23, lines 557–587) independently
   confirms §27's **range** and **Vimshottari lord** columns for all 27 —
   checked row by row, zero mismatches. Reproduced identically in *Lessons*
   Lesson #22 (lines 3636–3668). That table is captioned "Source: Vedic
   Astrology: An Integrated Approach by PVR Narasimha Rao" — legible on the
   rendered page image (`pdftoppm -f 58 -l 58`) and present in **plain**
   `pdftotext` output at line 5486, but line-broken out of the `-layout`
   output, so `grep -n` on `-layout` will not find it.
3. **28 nakshatras when the chakra needs them** — Rao line 590: "For the
   purpose of some special charts like Kota Chakra and Sarvatobhadra Chakra,
   we consider 28 nakshatras. The last quarter of Uttarashadha is known as
   'Abhijit'. However, we consider 27 nakshatras for all other purposes."

**A warning about Rao's DEITY column — do NOT source §27 to it.** Rao's
Table 2 deities disagree with §27's for twelve consecutive nakshatras, and
the disagreement looks like a one-row offset — measured precisely below:

| Nakshatra | Rao Table 2 (line) | §27.2 |
|---|---|---|
| Magha | Sun (570) | Pitris |
| Purva Phalguni | Aryaman (571) | Bhaga |
| Uttara Phalguni | Sun (572) | Aryaman |
| Hasta | Viswakarma (573) | Savitar |
| Chitra | Vaayu (574) | Vishvakarma |
| Swati | Indra (575) | Vayu |
| Vishakha | Mitra (576) | Indra & Agni |
| Anuradha | Indra (577) | Mitra |
| Jyeshtha | Nirriti (578) | Indra |
| Mula | Varuna (579) | Nirriti |
| Purva Ashadha | Viswadeva (580) | Apas |
| Uttara Ashadha | Brahma (581) | Vishvedevas |
| Shravana | Vishnu (582) | Vishnu — **back in step** |

**What is measured**, at the resolution the table above supports. Twelve
consecutive rows disagree (Magha 10 → Uttara Ashadha 21), and across the middle
of that stretch Rao's entry for nakshatra *N* is §27's entry for *N + 1*:

- **Name-identical shift, 7 rows** — N = 11, 13, 14, 16, 17, 18, 20
  (Aryaman, Vishvakarma, Vayu, Mitra, Indra, Nirriti, Vishvedevas).
- **Same deity, different epithet, 3 rows** — N = 12 (Rao "Sun" vs §27
  "Savitar", which §27 itself glosses as "the Sun as inspirer"), N = 15
  (Indra vs "Indra & Agni"), N = 19 (Varuna vs "Apas", both the cosmic
  waters). Call these a shift only if you accept the equivalences.
- **The two ends do not shift** — N = 10 (Magha: Rao "Sun", §27 "Pitris";
  nothing shifts *in*) and N = 21 (Uttara Ashadha: Rao "Brahma", §27
  "Vishvedevas", while §27's Shravana is "Vishnu"). The lists are back in step
  from Shravana (22) onward.

So the offset is **strong in the middle and unexplained at both ends**, which
is worth stating precisely: a claim of "a clean one-row shift" would be an
overstatement of what the two tables actually show.

**What is NOT sourced, and was wrongly stated as fact in the first version of
this section:** that the offset is explained by the 28-nakshatra scheme
inserting Abhijit, "whose classical deity is Brahma". **Nothing in this corpus
gives Abhijit a deity.** `scripts/corpus_search.py abhijit` → 7 hits across all
four books (Lessons 242, 448, 5706; Raman 1161, 7478; Rao 590, 12246) and not
one of them names a presiding deity for it. `[UNSOURCED — a hypothesis, not a
finding]`: the Abhijit explanation is offered here only as the thing to test,
because Rao's line 590 does put Abhijit in the last quarter of Uttarashadha and
his Uttara Ashadha row does carry Brahma. That is a coincidence worth checking,
not evidence.

**Verdict: CONTESTED, unresolved — and it must stay unresolved from this
corpus,** which nowhere states the deities independently of Rao's Table 2.
Do not "fix" §27 to match Rao. **Blast radius, measured rather than guessed:**
`src/astro_ai/templates/learn/` holds **15** per-nakshatra articles
(`ls learn/ | grep -c nakshatra`), `learn_registry.py` names **16** slugs (the
extra, `vishakha-nakshatra`, is a pre-existing dangling `related` reference
with no template). **Six of the 15 fall inside the disputed stretch** — Magha,
Purva Phalguni, Uttara Phalguni, Hasta, Chitra, Swati — and **four of those
name the deity in the article TITLE**: Purva Phalguni/Bhaga, Uttara
Phalguni/Aryaman, Hasta/Savitar, Chitra/Vishvakarma. The other two title a
gloss rather than the name (Magha "Royal Throne of the Ancestors", Swati "The
Self-Going Wind"). **All six carry it in the summary AND in a dedicated FAQ
question** ("Who is Vayu, the deity of Swati?"). An earlier draft said "two of
those", which understated the blast radius of the very caution this paragraph
exists to give — measured against `learn_registry.py`, not estimated. Changing §27 on the strength of a table that self-evidently
drifts would be the #141 failure again. What would settle it: any text giving
the 28-nakshatra deity list in full. We hold none.

### 29.4 Yoga (the Nitya or Sun–Moon yoga) — CONFIRMED

**Not** the natal-chart yogas of §4. Rao calls these **"Sun-Moon Yogas"**.

**The computation** (Rao §1.3.9, lines 754–760):

> "Add the longitudes of Sun and Moon. Remove 360º from the sum if it is
> greater than 360º. Divide the sum by the length of one nakshatra (13°20' or
> 800'). Ignore fractions and take the integer part. Add 1 to it and the
> result is the index of the yoga running."

Note it is a **sum**, not a difference — which is why the yoga, unlike the
tithi, is *not* invariant under ayanamsa choice: the two shifts add instead of
cancelling. §29.0's Lahiri statement is therefore load-bearing here and only
here among the five angas.

**Table 5 — Sun-Moon Yogas** (printed p. 16, PDF p. 28, lines 762–790;
verified against the page image). Rao's spelling, then his gloss:

| # | Yoga | Rao's meaning | # | Yoga | Rao's meaning |
|---|---|---|---|---|---|
| 1 | Vishkambha | Door bolt/supporting pillar | 15 | Vajra | Diamond (strong) |
| 2 | Preeti | Love/affection | 16 | Siddhi | Accomplishment |
| 3 | Aayushmaan | Long-lived | 17 | **Vyatipaata** | **Great fall** |
| 4 | Saubhaagya | Long life of spouse (good fortune) | 18 | Variyan | Chief/best |
| 5 | Sobhana | Splendid, bright | 19 | Parigha | Obstacle/hindrance |
| 6 | Atiganda | Great danger | 20 | Shiva | Lord Shiva (purity) |
| 7 | Sukarman | One with good deeds | 21 | Siddha | Accomplished/ready |
| 8 | Dhriti | Firmness | 22 | Saadhya | Possible |
| 9 | Shoola | Shiva's weapon of destruction (pain) | 23 | Subha | Auspicious |
| 10 | Ganda | Danger | 24 | Sukla | White, bright |
| 11 | Vriddhi | Growth | 25 | Brahma | Creator (good knowledge and purity) |
| 12 | Dhruva | Fixed, constant | 26 | Indra | Ruler of gods |
| 13 | Vyaaghaata | Great blow | 27 | **Vaidhriti** | **A class of gods** |
| 14 | Harshana | Cheerful | | | |

**Independently confirmed** by Raman, *Muhurtha*, Ch. II, lines 713–734 — the
same 13°20' joint-motion definition and the same 27 names in the same order,
from a second author. §29.9.

**Verified against the code.** Rao's Example 3 (lines 793–801): Sun 23°50' Cp,
Moon 17°20' Li → sum 131°10' → 10th → "Ganda yoga". `chart.py`'s
`_NITYA_YOGA_NAMES` returns `Ganda` at that index. All 27 positions match Table 5
**in order**; **12 of the 27 differ in spelling** from Rao and **9 from Raman**
(e.g. `Priti`/Preeti, `Ayushman`/Aayushmaan, `Shula`/Shoola,
`Variyana`/Variyan, `Vaidhriti`/Vydhruti). **The two counts are not measured
the same way, and saying so matters.** The Rao figure of 12 IS an exact string
comparison. The Raman figure of 9 is NOT: raw, Raman differs on **17**, because
its OCR reads `Ayusliman`, `Sowbliagya`, `Soblmna`, `Sulrarma`, `Yriddlii`,
`Dkruva`, `Yyaghata`, `Harsliana`, `Sadbya`, `SuMa`, `India`. Repairing those
scanning artefacts before comparing gives 9 — defensible, since they are
damage rather than transliteration, but it is a normalised comparison and an
earlier draft described it as exact. Likewise **13** byte-identical in all
three holds only after the repair; raw it is **9**. The transliterations are cosmetic; **the ordinal
positions are what the code indexes and what is sourced.** `muhurat.py` keys its
blocker set on Atiganda, Shula, Ganda, `Vyatipata` and `Vaidhriti` (positions 6,
9, 10, 17 and 27 in both). **The sequence and the indices are doubly sourced. The
blocking is sourced only by Raman, who condemns exactly these five (it was two in
the code until #1023 — see §29.9).**

Also sourced, and useful: Rao's gloss for Vriddhi is "growth", and he uses it
approvingly of his own writing muhurta (line 16152).

### 29.5 Karana — CONFIRMED, structure and all

Rao §1.3.10, lines 808–813, in full — this one short passage settles the whole
structure:

> "Each tithi is divided into 2 karanas. There are 11 karanas: (1) Bava, (2)
> Balava, (3) Kaulava, (4) Taitula, (5) Garija, (6) Vanija, (7) Vishti, (8)
> Sakuna, (9) Chatushpada, (10) Naga, and, (11) Kimstughna. The first 7
> karanas repeat 8 times starting from the 2nd half of the first lunar day of
> a month. The last 4 karanas come just once in a month, starting from the 2nd
> half of the 29th lunar day and ending at the 1st half of the first lunar
> day."

Unpacked against a 0-based index over the 60 half-tithis of a lunar month:

| Index | Half-tithi | Karana | Rao's words |
|---|---|---|---|
| 0 | 1st half of tithi 1 | Kimstughna | "…ending at the 1st half of the first lunar day" |
| 1..56 | 2nd half of tithi 1 → 1st half of tithi 29 | Bava…Vishti ×8 | "repeat 8 times starting from the 2nd half of the first lunar day" (56 = 7 × 8) |
| 57 | 2nd half of tithi 29 | Sakuna | "starting from the 2nd half of the 29th lunar day" |
| 58, 59 | both halves of tithi 30 | Chatushpada, Naga | — |

**Independently confirmed** by Raman, *Muhurtha*, Ch. II, lines 744–763 —
same eleven names, same order, same "first seven … eight times … commencing
with the second half of the first lunar day" and same "last four … with the
second half of the 29th lunar day". Two authors, 60 years apart, identical.

`chart.py`'s `_karana_at()` produces exactly this: index 0 → Kimstughna,
1 → Bava, 57 → Shakuni, 58/59 → Chatushpada/Naga, with 1..56 cycling the seven
movable names. **The indexing that `scripts/verify_panchang_angas.py` guards
is Rao's, verbatim.**

**What Rao does NOT say about karanas:** he gives no per-karana character
except in passing — "Unfavorable sakuna karana was running at the time"
(line 16105). He never calls Vishti inauspicious, and he never equates Vishti
with Bhadra. Raman supplies part of what Rao omits, and disagrees with our
table on two of the three karanas he characterises — §29.9.

### 29.6 Which civil day a tithi belongs to — the sunrise rule

This is the rule `/panchang` and `festivals.py` both depend on, and it is
sourced. *Lessons* Lesson #5, lines 806–824:

> "Look at the sunrise to determine a Tithi. Do not confuse the civil calendar
> with lunar calendar. Its possible that a Tithi may span 2 civil days.
> Sunrise time will be the guiding factor."

and, on picking the festival day (line 824): "pick the civil day where, at the
time of sunrise, the Tithi has already occurred."

Three consequences the same passage states explicitly:

- **A tithi can exceed 24 hours and span more than two civil days** (line
  816). So "today's tithi" is a *choice of sampling instant*, not a fact.
- **The tithi's start instant is the same worldwide** — it is a geocentric
  Sun–Moon angle (lines 758–768: "If a particular Tithi started at a
  particular time in India, it will start at the exact time here also");
  geocentric coordinates are recommended (line 785). What differs by location
  is only *which sunrise* it is caught at (lines 746–756).
- Therefore the same tithi legitimately lands on **different civil dates in
  different countries** — the passage works this through for India vs USA.

`chart.py` samples all five angas at **local sunrise** (`compute_panchang`,
"Tithi at local sunrise — the classical convention for 'today's tithi'"), and
`DailyPanchang` documents tithi/paksha as location-independent. That comment is
right about the *value* being geocentric and wrong-sounding about the *day*:
the tithi VALUE is universal, but the tithi ATTRIBUTED TO A CALENDAR DAY is
not, because the sunrise that selects it is local. The Lessons passage is the
citation for both halves.

**Purnimanta vs amanta is a real, sourced fork** (Lesson #5, lines 695–721):

> "Within lunar calendar there are two types, AMANTA and SUKLANTA. … In
> AMANTA, new months starts just after AMAVASYA. … IN SUKLANTA, month ends
> with end of SUKLA PAKSHA, new month starts when SUN and MOON are exactly
> opposite each other."

with "Varahamihira and Jaimini spoke about Suklanta" (line 703), "AMANTA is
more important for mundane matters" (line 717) and the full-moon reckoning
"more important for spiritual matters" (lines 719–721). Rao's textbook Table 4
(printed p. 15, lines 722–739) names the twelve months by the rasi of the
Sun–Moon conjunction — i.e. **amanta**, without saying so. CLAUDE.md already
requires a page to state which reckoning it uses; this is the source that
makes that statable.

**Adhika maasa is sourced twice** — textbook lines 741–751 (two Sun–Moon
conjunctions in one rasi; "Nija" = real, "Adhika" = extra; "comes once in
every 3 years") and *Lessons* lines 772–796, which puts it at "2 times in 5
years". The two Rao texts give different frequencies; `adhik_maas.py` computes
it rather than tabulating it, which is the right answer to that disagreement.

### 29.7 What each anga is used for

- **All five, together:** electional astrology. Rao line 843: choose an
  auspicious tithi, vaara, nakshatra, yoga and karana. Table 79 (printed
  pp. 473–474, lines 15966–16051) gives per-task tithi / weekday / lagna /
  nakshatra lists for eight tasks (house construction, house entry, naming a
  child, first rice, teaching the alphabet, sacred thread, **wedding**, idol
  installation). Rao immediately qualifies it (line 16053): "These are merely
  guidelines and not final recommendations", and line 16064: "Planetary
  strength is more important than strictly following these thumbrules."
- **Tithi:** also the base of the **Annual Tithi Pravesha** chart (*Lessons*
  line 3564), and of the derived tithis Rao defines at lines 12332–12339 —
  *karma tithi* (elongation × 10) and *dhana tithi* (× 2) for career and
  wealth questions.
- **Vara:** the physical/agni limb, above (§29.2).
- **Nakshatra:** §27, plus muhurta use — "The nakshatra occupied by Moon at
  the time of a muhurta should be a good tara with respect to janma nakshatra"
  (line 15948).
- **Yoga and karana:** Rao names them in his muhurta checklist (line 15946)
  and reads them in worked examples: "Tithi is Saptami – an auspicious tithi.
  Yoga is Vriddhi yoga (growth). Karana is Vanija" (lines 16152–16153).
- **The elemental mapping**, agreed by three separate lesson notes (lines
  2360–2364, 3568–3576, and partially 980/987): tithi = water, vara = fire,
  nakshatra = air, yoga = ether/akasha, karana = earth. *(Lesson #6 line 989
  lists the same five against the same five tatwas but explicitly declines to
  pair them — "not in the same order, however" — so use the two lessons that
  do pair them.)*

### 29.8 Tithi groups — Nanda, Bhadra, Jaya, Rikta, Poorna

Rao §26.8, printed p. 358, lines 12250–12254:

| Group | Tithis |
|---|---|
| **Nanda** | 1, 6, 11, 16, 21, 26 |
| **Bhadra** | 2, 7, 12, 17, 22, 27 |
| **Jaya** | 3, 8, 13, 18, 23, 28 |
| **Rikta** | 4, 9, 14, 19, 24, 29 |
| **Poorna** | 5, 10, 15, 20, 30 |

Rao introduces these for Sarvatobhadra vedha, not for muhurta, and **gives no
qualitative gloss for any group.** But his own Table 79 is checkable against
them, and the result is clean enough to record:

> Union of the tithis Table 79 recommends across all eight tasks:
> {2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15}.
> Nanda → 6, 11 recommended. Bhadra → 2, 7, 12. Jaya → 3, 8, 13.
> Poorna → 5, 10, 15. **Rikta → none.**

So **no Rikta tithi (4, 9, 14) is recommended for any of Rao's eight tasks**,
while every other group has members recommended. Taken alone that is a derived
observation about one table, not a stated rule. Rao adds one tithi judgement in
prose (line 16109): "Chaturdasi tithi (14th lunar day) is usually not
considered auspicious" — Chaturdasi is Rikta, consistent.

**Raman turns the derivation into a stated rule** (§29.9). Ch. II line 802:
"The 4th, 8th, 12th and 14th lunar days both in the bright and the dark half
are unsuitable for undertaking any auspicious work"; Panchanga Suddhi line
1329 adds the 6th, Purnima and Amavasya; the marriage chapter (line 3729)
rejects "Riktha Thithis" by name. **4, 9 and 14 are excluded by an explicit
rule in a second author, not merely absent from Rao's table.**

**This bears on `/panchang`.** `chart.py`'s `_TITHI_SIGNIFICANCE` renders
Chaturthi (tithi 4, Rikta) as "Ganesh day — remove obstacles, start small
things" — a favourable note for a tithi Rao's only muhurta table excludes from
all eight tasks and Raman names outright as unsuitable for auspicious work.
The Ganesh association is real and widely held, and a panchang character note
is not the same claim as a muhurta rule — but the page previously said
"start small things" on a day one source we hold says not to start things.
That was the sharpest tension §29 found between shipped copy and the corpus.
**CORRECTED 2026-10-30 (#398), by saying both rather than deleting either** —
the resolution this section recommended. `chart.py`'s `_TITHI_SIGNIFICANCE`
now renders Chaturthi as "Ganesh day — removing obstacles; a Rikta tithi, so
the texts we hold do not favour starting new work on it", and Ashtami carries
the same caution because the 8th is on the same list (Ch. II line 802).
`prompts/rashifal_single.txt`'s tithi block is relabelled as widely-held
popular association rather than classical rule, with §29.10 cited in the
prompt itself, and forbids writing the 4th or 8th as a day to start or launch.
A FOURTH surface on the same page was missed in the first pass and is now also
corrected: `templates/panchang.html`'s explainer called these "specific classical
characters" and named Chaturthi with no caution, 158 lines below the data cell that
had just been fixed — found by QA on PR #606. It now reads "widely-held popular
characters … association rather than classical rule". The 8th is **attributed, not
settled**: Raman Ch. II line 802 places it on his avoid list while Rao's Table 79
recommends it (Jaya → 3, 8, 13), so the code says whose list it is.
Pinned by `scripts/prompt_contracts.toml` (`tithi-character-provenance`) and
`tests/test_tithi_provenance.py` (9 tests).

### 29.9 B.V. Raman, *Muhurtha* (1948) — what it settles, and its limits

This file appeared in `data/matching/` **while §29 was being written** (it was
briefly absent and re-fetched mid-run, so the extraction below was taken from a
hash-pinned snapshot). It is an archive.org OCR of a 1948 scan. Three
consequences, and they bind:

1. **It is lossy in ways that change meaning.** Its tithi definition
   (lines 670–672) OCRs as "the difference of the increment of longitude of the
   Sun and the Moon amounts to **13°**". That is wrong, and it is the OCR
   rather than Raman: his karana definition seventy lines later (lines
   743–744) reads "the distance which should be the multiple of **G°** between
   the Sun and Moon" — `G` is itself an OCR of `6` — and a karana is half a
   tithi, so 6 × 2 = 12, which is Rao's figure. **Do not cite Raman for the
   12°; cite Rao (§29.1).** The same page gives "(0) Vanija" for "(6) Vanija"
   (line 746), and elsewhere the scan yields "India" for "Indra" (733),
   "Biktha" for "Riktha" (3729), "Amita" for "Amrita" (1766) and "the 16th
   (Atiganda)" (1344) where his own list numbers Atiganda 6th (line 726).
   **Every digit in this file is suspect.**
2. **No page images exist for it** — there is no PDF, so the §28 / §29
   discipline of confirming a table against `pdftoppm` output *cannot be
   applied*. Treat every list in it as provisional.
3. **It is registered, and this section originally said otherwise.** The first
   version of §29 claimed `fetch_corpus.py` and `SOURCES.md` did not know the
   file. That was measured before `a391535` landed and was **false by the time
   §29 was committed**:
   `git show 4c4394a:scripts/fetch_corpus.py | grep -n raman-muhurtha` → line
   92, and the same grep on `SOURCES.md` → line 276. Recorded here rather than
   quietly deleted, because "I measured it earlier" is exactly the drift this
   file warns about elsewhere.

With those caveats, it independently confirms and materially extends §29.

**Confirms, from a second author, 60 years earlier:**

- **The five limbs** (line 656): "The Panchanga consists of five limbs or
  accessories, viz., Thithi (lunar day), Vara (week day), Nakshatra
  (constellation), Yoga (a luni-solar day) and Karana (half a lunar day)" —
  with a ranking Rao does not give (line 661): "by far the most important ones
  are the lunar day, constellation and week day."
- **The yoga definition and all 27 names in our order** (lines 713–734): "the
  period during which the joint motion in longitude of the Sun and the Moon
  amounts to 13° 20'", then Vishkambha … Vyatipata (17) … Vydhruti (27).
  Position-for-position identical to Rao's Table 5 and to
  `chart.py:_NITYA_YOGA_NAMES`.
- **All 11 karanas in our order, and the whole fixed/movable structure**
  (lines 744–763): "The first seven come by rotation eight times in a lunar
  month, commencing with the second half of the first lunar day … The last four
  are said to be permanent karanas and occur in order with the second half of
  the 29th lunar day." Word for word the same rule as Rao §1.3.10.
- **The five tithi groups** (glossary, lines 7403–7407): Nanda 1/6/11,
  Bhadra 2/7/12, Jaya 3/8/13, Riktha 4/9/14, Poorna 5/10/15 — identical to
  Rao §26.8 (§29.8). Used in the body too, e.g. line 1747 "Bhadra (2nd, 7th
  and 12th lunar days)".

**Extends — these were UNSOURCED before this file arrived:**

- **The condemned yogas are real, and there are FIVE of them, not two.**
  Panchanga Suddhi, lines 1343–1346:

  > "Coming to the Yoga (vide page 12) the 16th (Atiganda) the 9th (Sula) 10th
  > (Ganda) 17th (Vyathipatha) and 27th (Vaidhruti) have deleterious effects
  > upon events which are started or commenced under them."

  ("16th" is an OCR slip for 6th — Atiganda is 6th in his own list at line 726
  and in Rao's Table 5.) For **marriage specifically** he rejects ten (lines
  3757–3759): "Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Sula, Vishkambha,
  Atiganda, Vyaghata, and Parigha" — note "Mrityu" is **not** one of the 27,
  so that list needs its own check before use.

  **Fixed in #1023 (PR #1040).** `muhurat.py` `_BLOCKING_NITYA_YOGAS` was
  `{"Vyatipata", "Vaidhriti"}`, **two names where Raman lists five**, and
  `panchang.html` said "Vaidhriti and Vyatipata are the two most inauspicious
  yogas", which is **not what Raman says**: he names five as deleterious and
  singles out none as "the two most". The set is now Raman's five (Atiganda,
  Shula, Ganda, Vyatipata, Vaidhriti) and `panchang.html` says so in those
  words. His marriage-only list of ten (above) is **still not applied**, and
  "Mrityu" in it still needs its own check.
- **Bhadra is a karana, and it is the one to reject.** Line 1351: "Bhadra is
  unfit for any good work but is eminently suitable for violent and cruel
  deeds." Line 3761: "Vishtikarana must invariably be discarded." Raman's own
  **index** carries "Bhadra Karana 29, 39" (line 7598) and "Visti 13" (line
  9082) — p. 29 is the Panchanga Suddhi page, p. 13 the karana list. His
  karana list has no entry named Bhadra, and Visti is the only karana he
  condemns. **The identification Vishti = Bhadra is therefore strongly implied
  and still not stated in one sentence anywhere we hold.** That is a real
  improvement on "unsourced", and it is not the same thing as sourced.
- **Per-karana character** (lines 1349–1354): "Bava is auspicious for starting
  works of permanent importance while Thaithula is propitious for marriage …
  For getting mantras Sakini Karana is propitious." Against
  `chart.py:_KARANA_SIGNIFICANCE`: **Bava matches** ("favourable for stable,
  long-lasting undertakings"); **Taitila does not** — the code says "favourable
  for trade and negotiation" where Raman says marriage; Shakuni is "remedial
  and medicinal work" where Raman says mantras. The other eight have no
  counterpart here.
- **Tithis to avoid**, stated twice and not identically. Ch. II line 802: "The
  4th, 8th, 12th and 14th lunar days both in the bright and the dark half are
  unsuitable for undertaking any auspicious work." Panchanga Suddhi line 1329:
  "the 4th, 6th, 8th, 12th and 14th, full and new moon days should be
  avoided." The second adds the 6th, Purnima and Amavasya. For marriage (lines
  3728–3732) he rejects the 11th of the dark half through New Moon, the Riktha
  tithis, the 8th, 12th and 6th, and calls the 2nd, 3rd, 5th, 7th, 10th, 11th
  and 13th of the bright half best — which is close to Rao's Table 79 list
  (§29.8) and confirms the Rikta observation there from a stated rule rather
  than a derived one.
- **Weekday judgements.** Line 790: "Tuesday and Saturday should be invariably
  avoided for all good and auspicious work." Line 1331: "Thursday and Friday
  are held to be suitable for all work. Tuesday is to be generally avoided
  except when it happens to be the 10th, 12th or 16th day of the child's
  birth." For marriage (lines 3734–3746): Monday, Wednesday, Thursday, Friday
  best; Sunday and Saturday middling; Tuesday invariably rejected. Note Ch. II
  and the marriage chapter disagree about Saturday. This is the first sourced
  per-weekday guidance in the corpus, and it is **CONTESTED within one book** —
  which is exactly why the app should say which rule it applies.

**Does NOT settle:**

- **`dagdha` — still 0 hits, now across four books.** No "burnt" either. The
  seven-row `_DAGDHA_TITHI_BY_DAY` remains unsourced. (`burnt` returns 1 hit,
  Rao line 9991, about cremation — unrelated.) Its comment credits
  "Muhurtha Chintamani", which is not a book we hold.
- **`choghadiya` — still 0 across four books.**
- **Panchak (`muhurat._is_panchak`, formerly `_PANCHAK_NAKSHATRAS`) — a false
  positive waiting to happen, and the exact measurement matters. Read the
  2026-11-09 update below: the "31 irrelevant" conclusion was wrong for one
  hit.** Two commands, two opposite-looking answers:

  ```
  $ scripts/corpus_search.py panchak --absent
  NO SPELLING MATCHED — 0 hits for any of 2 spellings across 38,197 lines.
  $ scripts/corpus_search.py panchaka
  raman-muhurtha-…_djvu.txt — 31 hit(s)      (all 31 in Raman; 0 elsewhere)
  ```

  The spelling `muhurat.py` uses (`panchak`) is **genuinely absent**; the
  spelling Raman uses (`panchaka`) is everywhere in his Ch. III — and it is
  **a different concept**. Lines 961–991 define Panchaka as a *number*: add
  the lunar-day, weekday, constellation and lagna indices, divide by 9, read
  the remainder (1 mrityu, 2 agni, 4 raja, 6 chora, 8 roga). It has nothing to
  do with `muhurat.py`'s five nakshatras Dhanishta→Revati. **At the time of this
  measurement the rule was therefore recorded UNSOURCED, and a hit count is not
  what makes it sourced or not** — 0 under one spelling and 31 under another;
  the 31 were all read as the numeric Panchaka. **That reading was wrong for
  one of them — see the update below.**

  **Update 2026-11-09 (#713), re-read 2026-11-10 — the "31 irrelevant" above is
  wrong for one of the 31: the rule has a source line.** Raman's Ch. IV
  ("Influence of Constellations", p. 26) uses *Nakshatra Panchaka* (index
  "Nakshatra Panchaka 26", L8459) for the Moon window the app calls Panchak:
  L1227-1235 read "Beginning from the third quarter of
  Dhanishta and ending with the last part of Revati, the time is held to be
  highly unsuitable for any kind of auspicious work. This period goes under the
  special name of Nakshatra Panchaka". So the span is Dhanishta **pada 3**
  through the end of Revati, not the whole of Dhanishta; `muhurat._is_panchak`
  now follows it. **Re-read on 2026-11-10** against
  the Digital Library of India scan in `data/matching/` (the only one of the ten
  registered books present on that runner; the "31 hits across the corpus"
  figure was not re-measured, and a hand count in this one book gave 30
  whole-word hits). Quotation and line numbers match; only OCR hyphenation
  ("Dhani-shta") differs. The sentence's own list of what it forbids
  (a journey south, house repair, fuel, cots and beds) beside "any kind of
  auspicious work" is a source ambiguity, not something the code resolves. The
  numeric Panchaka of lines 961-991 remains a different rule.
- **`kharmas` and `chaturmas`** — re-measured across all four books,
  **0 hits** (3 and 5 spellings, 38,197 `-layout` lines).

**Amrit Siddhi and Sarvartha Siddhi — the terms are absent, the CONCEPT is
present, and that changes the verdict.** `corpus_search.py "amrit siddhi"
--absent` and `"sarvartha siddhi" --absent` both return 0 across four books.
But Raman's **Ch. VI, "On Certain Special Yogas"** (lines 1688–1773) is exactly
this material under the name **Siddha Yoga** (line 1692): "When a certain week
day coincides with a certain asterism and a certain thithi, it becomes
specially auspicious for good work."

- **Amrit Siddhi.** Line 1763: "Sunday to Saturday respectively coinciding with
  the constellations Hasta, Sravana, Aswini, Anuradha, Pushya, Revati and
  Rohini will give rise to Amita Siddha Yoga." ("Amita" is OCR for *Amrita*.)
  Against `muhurat.py:323 _AMRIT_SIDDHI_YOGA`, **six of seven weekdays match
  exactly**; **Monday does not** — the code has **Mrigashira**, Raman has
  **Shravana**.

  **Verdict: CONTESTED, not wrong** — and the grounds are sourced, not
  appealed to.

  (a) **Rao says to expect exactly this.** §36.1, printed p. 471, line 15905:
  "The topic of muhurta has a lot of controversies. Different guidelines are
  given in different classics and different conventions are in vogue in
  different regions of India." The code credits *Muhurta Chintamani*; Raman is
  a different classic. Raman himself demonstrates the regional half on the very
  page we are reading from — the marriage chapter, printed p. 101, lines
  3707–3712, contrasts what "a Tamilian would not mind" with the "strong
  objection … taken by people living in Andhra and Karnataka."

  (b) **There is no page image for this file**, so a single-word disagreement
  in a 1948 OCR cannot be confirmed — though *Shravana* and *Mrigasira* are
  not plausibly confusable, which is what makes this worth chasing rather than
  dismissing.

  **`[UNSOURCED — could not establish]`:** the tidiest explanation would be
  that Raman (title page, lines 10 and 24: "Bangalore Venkata Raman" and an
  imprint city of "Bangalore") records a southern recension while *Muhurta Chintamani* carries a northern one — the
  same split `matching.md` already declares for Ashtakoota. **We cannot source
  the second half of that**: *Muhurta Chintamani* is not in `data/` in any
  form, so nothing here establishes its provenance. Do not write it as fact.

  **What settles it:** the printed p. 40 of Raman, or *Muhurta Chintamani*
  itself. Until then the honest statement is that our Monday entry has one
  source against it and no source for it.

- **Sarvartha Siddhi.** Raman's per-weekday Siddha Yoga lists (lines
  1699–1743) are a near-neighbour of `muhurat.py:340
  _SARVARTHA_SIDDHI_YOGA` but are **not the same table**. Measured overlap
  (code ∩ Raman / code size): Sunday 6/7, Thursday 4/5, Monday 3/5,
  Wednesday 3/5, Tuesday 2/4, Friday 2/5, Saturday 2/3. Sunday is
  near-identical — code has Ashwini where Raman has Shravana, the other six
  agree — and the rest diverge widely.

  **Two things follow, and the second matters more.** The code's table is
  **not sourced by Raman** and stays UNSOURCED. And Raman's rule carries a
  **tithi condition** on several weekdays (Sunday "coinciding with the 1st,
  4th, 6th, 7th, or 12th lunar day"; Wednesday "coinciding with Bhadra and
  Jaya"; Saturday "with lunar days Bhadra and Riktha") which
  `_sarvartha_siddhi_flag()` does not implement at all — it keys on
  `weekday|nakshatra` only. If our table ever *is* traced to a text that
  states it Raman's way, the missing tithi leg is a defect, not a
  simplification.

### 29.10 Still NOT in this corpus — measured across 4 of 8 registry entries

Re-measured after the Raman file arrived, with
`scripts/corpus_search.py <term> --absent` over **38,197 `-layout` lines,
4 books**. Every one returned **0 hits across every spelling variant the tool
generates**:

| Term | Spellings | What depends on it | Verdict |
|---|---|---|---|
| `dagdha` | 3 | `muhurat.py:800 _DAGDHA_TITHI_BY_DAY` — all 7 rows | UNSOURCED |
| `choghadiya` | 4 | `/panchang` Choghadiya block, Muhurat Finder Phase B | UNSOURCED |
| `kharmas` | 3 | Muhurat Finder blocker | UNSOURCED |
| `chaturmas` | 5 | Muhurat Finder blocker | UNSOURCED |
| `amrit siddhi` | 5 | `muhurat.py:323` | **term absent, concept present — §29.9** |
| `sarvartha siddhi` | 7 | `muhurat.py:340` | **term absent, concept present — §29.9** |

**`panchak` is still 0** — it is in the table above precisely because it stays
absent under the spelling the code uses. The *concept-shaped* hit is under
`panchaka` (31, all Raman): mostly the numeric Panchaka, a different rule, but
one hit (L1227-1235, Raman ch. IV p. 26; first a #713 transcription, re-read
against the book 2026-11-10) is the Dhanishta-pada-3-to-Revati window — §29.9. One term
that was 0 against three books genuinely is **no longer absent**:
`bhadra karana`, 1 hit, Raman's index line 7598.

**A zero proves the TERM is absent, not the CONCEPT, and a non-zero proves
neither.** Both failure directions are now demonstrated inside this one
section: Siddha Yoga (concept present under another name, terms score 0) and
Panchaka (a near-name scoring 31, mostly for an unrelated rule; one hit is the
pada-3 window, #713). The `SOURCES.md`
warning should carry the second example as well as the first.

What the four books *do* hold on this ground is Rao's Table 79 (§29.7),
the tithi groups (§29.8) and Raman's Panchanga Suddhi (§29.9).

**Still with no counterpart in any of the four:**

1. **Most of `_TITHI_SIGNIFICANCE`.** Raman gives which tithis to *avoid*
   (§29.9); nobody here gives the per-tithi *characters* the page prints —
   "Ganesh day", "Nag/Saraswati themes", "Sun-themed", "Durga/Shakti themes",
   "Devi themes", "Vijayadashami undertones". Ekadashi-as-fasting and
   Amavasya-as-ancestral-rites are widely held but are not in these books.
   The one that is arguably *contradicted* rather than merely unsourced is
   Chaturthi — §29.8.
2. **Seven of the eleven `_KARANA_SIGNIFICANCE` notes.** Raman covers four —
   Bava (matches), Taitila (differs), Shakuni (differs) and Vishti (§29.9).
   The remaining seven are Balava,
   Kaulava, Gara, Vanij, Chatushpada, Naga and Kimstughna, which have no
   source in any of the four.
3. **Most of `_NITYA_YOGA_SIGNIFICANCE`.** Rao's Table 5 supplies one-word
   glosses for all 27 (§29.4) and Raman condemns five (§29.9); neither
   supports "favourable for accomplishment and completion" for Siddhi or
   "joy, celebration, favourable news" for Harshana as *guidance*. Note the
   dict also carries a key **"Amrita"**, which is not one of the 27 yoga names
   in either source — it is dead, and if it was meant to be Amrita Siddhi
   Yoga (§29.9) it is in the wrong table.
4. **`_RAVI_YOGA_NAKSHATRAS`** — its own comment calls it a "simplified rule",
   and nothing in these four books states it.

**What would close the rest:** *Muhurta Chintamani*, which three separate code
comments cite and which is **not in `data/`** in any form as of 2026-08-26; and
a clean scan of Raman with page images, since the copy we now hold is OCR only.

### 29.11 What must NOT be inferred

- **"Bhadra" means two unrelated things in Rao.** It is tithi group 2 (2, 7,
  12, 17, 22, 27 — §29.8, line 12251) and it is the word he glosses at line
  12236 as "auspicious or well". It is **not** used by him for Vishti karana.
  A future extractor who greps `bhadra` and finds line 12236 will read
  "auspicious" and reach the exact opposite of what `muhurat.py` means.
- **"Vyatipata" means two unrelated things in Rao** — nitya yoga 17 (line 780)
  *and* an upagraha computed as `360° − Dhuma` (§4.2, lines 1641, 1649). Both
  are in Table 5's book, and only one is what `muhurat.py` blocks on.

  **A live `corpus_search.py` spelling gap sits on top of that**, and the exact
  shape of it matters:

  ```
  $ scripts/corpus_search.py vyatipata     -> 7 hits: Rao 1650/1678/1679/1680
                                              (ALL the upagraha, §4.2)
                                              Raman 731/3758/9085
  $ scripts/corpus_search.py vyatipaata    -> Rao 780 (Table 5) appears
  ```

  `vyatipata` **never surfaces Rao's Table 5**, because Rao spells it
  *Vyatipaata* and that is not among the six variants the tool expands. The
  search is only rescued by Raman line 731 — his 27-yoga list — which is a
  book we did not hold until this session. **Before the Raman file arrived,
  that one command returned the upagraha and nothing else.** Search both
  spellings; the gap is worth its own issue.
- **"Yoga" in §29.4 is not "yoga" in §4.** Sun+Moon Nitya yogas vs natal
  combinations. `chart.py` already carries this warning; it belongs in the
  corpus too.
- **Rao's Table 79 tithi lists are per-task, not a general auspicious-tithi
  ranking**, and Rao himself downgrades them twice (lines 16053, 16064). Do
  not turn §29.8's Rikta observation into a shipped blocker without a source
  that states it as a rule.
- **Do not source §27's nakshatra deities to Rao's Table 2** — §29.3.
- **Most "Panchaka" hits in Raman are not our Panchak.** 31 hits under the
  spelling `panchaka` (0 under `panchak`); lines 961–991 are the numeric
  Panchaka, a different rule. One hit, L1227-1235 (Raman ch. IV p. 26, re-read
  2026-11-10), *is* the Nakshatra Panchaka window the app now follows — §29.9.
  A grep that finds the word is not a source: read the line.
- **"Bhadra" now means THREE things across the corpus.** Tithi group 2
  (Rao line 12251, Raman line 7404); Rao's gloss "auspicious or well"
  (line 12236); and Raman's condemned karana (line 1351, index line 7598).
  Raman uses the first and the third **within four lines of each other** at
  1742–1747 and 1351. Never resolve `bhadra` from a grep hit alone.
- **Raman's "Siddha Yoga" is not `chart.py`'s yoga #21 "Siddha".** Different
  object: #21 is a nitya yoga, Siddha Yoga is a weekday+nakshatra+tithi
  coincidence (§29.9). Three unrelated things now share the stem in this
  corpus, alongside Siddhi (#16).
- **The tithi is ayanamsa-invariant; the yoga is not.** `(Moon − Sun)` cancels
  the ayanamsa, `(Moon + Sun)` doubles it. A tropical slip is invisible in
  tithi and karana and moves the yoga about two places all year.

### 29.12 Verification already in place

`scripts/verify_panchang_angas.py` checks the computed tithi, yoga and karana
against transcribed **drikpanchang.com** New Delhi day pages, plus structural
and coverage gates. §29 is the *other* half of that: the gate proves the
computation reproduces a published almanac; this section proves the tables and
the index conventions are Rao's — and, since §29.9, Raman's too. Neither
substitutes for the other.

**Writing §29 changed no behaviour.** Where the extraction and the code
disagree — Amrit Siddhi's Monday, Taitila's and Shakuni's characters, the count
of blocking yogas, `panchang.html`'s "the two most inauspicious", the dead
`"Amrita"` key, Sarvartha Siddhi's missing tithi leg — the finding was recorded
here and filed, not applied. A rule change needs the fix loop, a verification
gate and QA. **One has since gone through that loop: the count of blocking
yogas and `panchang.html`'s "the two most inauspicious" were fixed in #1023
(PR #1040), see §29.9.** This note does not re-check the others.

### 29.13 Griha Pravesh, Vidyarambh, Namkaran and business — what the two muhurta books hold (#1027)

**Added 2026-11-15 for #1027** (parent #1017). `muhurat.py`'s `EVENT_RULES` carries
tithi, nakshatra and weekday lists for four events, and nothing in `knowledge/`
stated them. This section extracts what the two muhurta books say for each event
and records, rule by rule, whether the code agrees. **This section changes no
behaviour.** The mismatches were filed as four per-event issues, #1059 to #1062
(listed at the end); a rule change needs the fix loop, a verification gate and QA.
Code is cited by symbol, not line number, because line numbers in `muhurat.py` move
with every edit.

**Which code the verdicts describe.** The comparison was made against `muhurat.py` at
`87e6b3c`. Since then #1064 (`694ea28`) changed `EVENT_RULES["griha_pravesh"]` and
`EVENT_RULES["vidyarambh"]` to follow these two books, so the rows it fixed below read
**FIXED by #1064**, with the original verdict kept in the row so the reasoning stays
checkable. Every other row still describes the code as it stands. `EVENT_RULES["namkaran"]`,
the business entry and `_NAMKARAN_LETTERS` were not touched by #1064.

**Books present when this was written: 2 muhurta books of the corpus.**
`data/matching/raman-muhurtha-1948-electional-astrology_djvu.txt` (Raman,
*Muhurtha or Electional Astrology*, 1948; OCR, `[VERIFIED]` 9,158 lines, fetched
with `scripts/fetch_corpus.py --fetch`) and `data/vedic_astro_textbook.pdf`
(Rao, *Vedic Astrology: An Integrated Approach*). `fetch_corpus.py` reported
`corpus completeness: 1/10 usable` on this runner, because `pdftotext` is not
installed and Rao's PDF is therefore `[UNREADABLE]` to it. **Rao's Table 79 was
read with `pypdf` in layout mode** (PDF pp. 485–486, printed pp. 473–474), so the
Rao citations below are *table, row and printed page*, not line numbers; the older
line references elsewhere in this file (15966–16051) come from a `pdftotext`
extraction this runner cannot reproduce. Raman's line numbers are for the djvu
text above. **Also present in `data/` but unreadable to `fetch_corpus.py` and
`corpus_search.py` (no `pdftotext`):** `Astrology-e-book-compressed.pdf` (Vasudev,
164 pp) and `book1-for-CD.pdf` (Rao, *Lessons*, 122 pp). QA read both with `pypdf`
and searched for griha pravesh, naming, vidyarambh, aksharabhyasa, shop, new business
and first-letter syllable tables: **no rule for any of these events**. **Not
present:** Raman's *Astrology for Beginners*, Johari, Goodwin, Cheiro, Kumar, and
*Muhurta Chintamani* (#914). `data/matching/` held only the Raman file. So every
absence below is against Raman, both Rao books and Vasudev, and nothing else.

#### Griha Pravesh — Raman, "Entering a New House", Ch. XII, L4879–5018 (printed pp. 133–136); Rao Table 79 row "Entering a new house"

| Anga | Raman | Rao Table 79 |
|---|---|---|
| Tithi | "1st of the dark fortnight, 2nd, 3rd, 5th, 7th, 10th and 11th and 13th of the bright half" most auspicious (L4971–4976). His general rule rejects the 4th, 6th, 8th, 12th, 14th, full and new moon (L1327–1330; Ch. II L802). | 2, 3, 5, 7, 10, 11, 13, 15 |
| Nakshatra | "Rohini, Mrigasira, Uttara, Uttarashadha, Chitta and Uttarabhadra are the best… Anuradha and Revati are also permissible. The other constellations should be rejected." (L4978–4991, across a page break; "Uttara" with the two named Uttaras beside it is Uttara Phalguni) | Rohini, Mrigasira, Uttaraphalguni, Chitra, Anuradha, Uttarashadha, Dhanishtha, Satabhisha, Uttarabhadra, Revati |
| Weekday | Mon, Wed, Thu, Fri auspicious; "Saturday is also recommended by some Muhurtha writers, but there is risk of frequent thefts" (L4993–4996) | Mon, Wed, Thu, Fri |
| Lagna | fixed sign; common ordinary; movable "scrupulously avoided" unless the navamsa lagna is Taurus; 8th house vacant; malefics in upachayas; rising sign preferably Jupiter's or Venus's (L4998–5008) | Taurus, Gemini, Leo, Virgo, Scorpio, Sagittarius, Aquarius, Pisces; 8th empty, 4th strong |
| Month and season | Sun in Uttarayana, "Jupiter and Venus are strongly disposed" (L4926–4928); Vaisakha, Jyeshtha, Magha, Phalguna best, Karthika and Margasira neutral (L4971–4974) | — |
| Other | not in advanced pregnancy (above 6 months) (L5016–5018); own Janma Rasi, Nakshatra or Lagna "highly beneficial" (L5012–5015) | — |

**Two checks the code runs for every event ARE sourced, and must not be read as
unsourced.** *Nakshatra Panchaka* (Raman L1227–1235): "Beginning from the third
quarter of Dhanishta and ending with the last part of Revati, the time is held to be
highly unsuitable for any kind of auspicious work", and he names "house repairing or
renovation" among the things to avoid; `_is_panchak` implements it and all four
events set `check_panchak=True` (§29.9). And Raman's **numeric Panchaka**
(L961–1040) says that for "very important ceremonies such as marriage, nuptials,
entry into new houses" it "should be carefully looked into", and that "in elections
bearing on housebuilding, avoid both Raja and Agni panchaka" (L1033–1037). The code
does not implement the numeric Panchaka (no Raja, Agni, Chora, Roga or Mrityu check
in `muhurat.py`), so that one is **sourced and unimplemented**.

What Raman's house-entry passage does **not** name is a Chaturmas, Kharmas or Dagdha
rule; those stay §29.10's UNSOURCED items and #1028's job. His Rahu Kalam table is
elsewhere (L7318) and is not part of the house-entry passage.

**Code vs books (`EVENT_RULES["griha_pravesh"]`, `muhurat.py`):**

| Rule in code | Verdict | Why |
|---|---|---|
| good tithis 2, 3, 5, 7, 10, 11, 13 | **CORRECT** | each is on both lists; Rao's 15 is left out on purpose (Raman rejects full moon) |
| avoid 4, 8, 14, Amavasya, Purnima | **CORRECT** | Raman L1327–1330 and L802 |
| avoid Navami (9) | **UNSOURCED** | neither book rejects the 9th for house entry; it is the Rikta group (§29.8), which Rao's table never recommends |
| good nakshatras Rohini, Mrigashira, Uttara Phalguni, Chitra, Anuradha, Uttara Ashadha, Revati | **CORRECT** | all on both lists |
| good nakshatra **Hasta** (as of `87e6b3c`) | **WRONG, FIXED by #1064** | in neither book: Raman's "other constellations should be rejected", and Rao's row omits it. Removed from `good_nakshatras`; it was not added to the avoid set, because neither book names Hasta as a bad one for this event, it is simply not on their lists |
| **Uttara Bhadrapada** missing from good (as of `87e6b3c`) | **WRONG (omission), FIXED by #1064** | on both lists; Raman names it among the best. Now in `good_nakshatras` |
| **Dhanishtha, Satabhisha** missing from good | **CONTESTED** | Rao lists both, Raman does not |
| avoid nakshatras Bharani, Krittika, Ardra, Ashlesha, Magha, Jyeshtha, Mula | **CORRECT** | none is on either list |
| good days Mon, Wed, Thu, Fri | **CORRECT** | both books |
| avoid Saturday | **CONTESTED** | Raman: "recommended by some", with a theft risk; Rao does not list it. The code follows the stricter reading |
| lunar-month list (Vaisakha, Jyeshtha, Magha, Phalguna) | **NOT IMPLEMENTED** | the code has no month-level credit |
| `check_kharmas` blocks Sun in Dhanu and Meena | **UNSOURCED** | The Kharmas names are absent (§29.10, #1028), but Raman's own Uttarayana rule bears on it: he puts the northern course "between Capricorn and Gemini" (Upanayana, L2580–2581). Dhanu is outside that span, so his rule points away from it, and from Karka to Vrischika too, which the code allows; but two lines on he rates the lunar months Karthika and Margasira (which overlap Sun in Vrischika or Dhanu, depending on whether the month is reckoned amanta or purnimanta) "neutral or middling" (L4971–4974), so the book does not settle it either way. Meena is inside the span, so Raman gives no ground for blocking it |
| `check_jupiter_combust` | **CONTESTED** | Raman says Jupiter and Venus "strongly disposed", not "not combust"; the code ignores Venus |

#### Vidyarambh (Aksharabhyasa) — Raman Ch. XI "Commencing Education", L4207–4300 (printed pp. 114–117); Rao Table 79 row "Teaching alphabet"

Raman's index gives "Aksharabhyasa 62, See also Auspicious Ceremonies" and
"Alphabet (Aksharabhyasa) 62, 22", and "Education, commencing, see Aksharabhyasa and
Chapter XI" (L7499–7505, L7913–7915). The word "Aksharabhyasa" never appears in the
text outside the index, so the link between the child's first alphabet and Chapter XI
rests on that cross-reference alone, and Chapter XI covers education in general where
Rao's row is specific to the alphabet. Raman also says the Janma Nakshatra is
"favourable without exception" for "learning the alphabet" (L1085).

| Anga | Raman | Rao Table 79 |
|---|---|---|
| Tithi | highly auspicious: 1st (dark half), 2nd, 3rd, 5th, 6th, 10th, 11th. Avoid "the 4th, 9th, 8th, 14th and New and Full Moon days" (L4243–4247) | 2, 3, 5, 7, 10, 11, 12 |
| Nakshatra | "most beneficial": Mrigasira, Ardra, Punarvasu, Pushya, Hasta, Chitta, Swati, Sravana, Dhanishta, Satabhisha; Aswini "held by some writers to be one of the best"; Rohini, Uttara, Uttarashadha, Revati neutral; "the remaining ones are to be rejected" (L4233–4240) | Aswini, Punarvasu, Hasta, Chitra, Swati, Anuradha, Sravanam, Revati; in brackets Mrigasira, Ardra, Dhanishtha, Satabhisha |
| Weekday | "Tuesday and Saturday should invariably be avoided as also Sunday" (L4242–4244); "Wednesday morning would be the best provided the election chart is otherwise well-disposed" (L4309–4311) | Mon, Wed, Thu, Fri |
| Lagna | "should not be a fixed sign. Common signs are the best and the moveable ones ordinary" (L4249–4251) | Gemini, Virgo, Sagittarius, Pisces; 8th empty; Uttarayana better |
| Other | forenoon and noon best; malefics in 3rd, 6th, 11th; 8th clean and empty (L4305–4308). **Saraswati Yoga** (Wednesday with Hasta and Gemini or Virgo rising, or Mercury exalted, or Jupiter exalted in lagna) and **Vidya Yoga** (Friday with Pisces rising and Venus in its 27th degree; Jupiter exalted with Cancer rising on Thursday; the Sun in its own hora) (L4265–4291) | — |
| Subject-specific | Vedas and Sastras: Pushyami, Dhanishta, Sravana, "Let Jupiter be as strong as possible" (L4313–4315); grammar, logic, medicine, music have their own lists (L4317–4355) | — |

**Code vs books (`EVENT_RULES["vidyarambh"]`, `muhurat.py`):**

| Rule in code | Verdict | Why |
|---|---|---|
| good tithis 2, 3, 5, 10, 11 | **CORRECT** | both books |
| **Shashthi (6) and Saptami (7) missing from good** | **CONTESTED (omission)** | Raman calls the 6th "highly auspicious" for commencing education (L4245); Rao lists the 7th. Each is on one book only |
| good tithi 12 (Dwadashi) | **CONTESTED** | Rao lists it; Raman's Ch. II list rejects the 12th (L802) and his education tithis stop at the 11th |
| avoid 4, 8, 9, 14, Amavasya | **CORRECT** | Raman L4245–4247 |
| **Purnima not avoided** (as of `87e6b3c`) | **WRONG (omission), FIXED by #1064** | Raman: "New and Full Moon days should be avoided"; Rao's row has no 15. Now in `avoid_tithis` |
| good nakshatras Mrigashira, Punarvasu, Pushya, Hasta, Chitra, Swati, Shravana | **CORRECT** | Raman's best list (Rao omits Pushya and Mrigasira is bracketed) |
| good Ashwini | **CORRECT** | Raman "by some"; Rao lists it |
| good **Rohini, Revati** | **CONTESTED** | Raman calls both neutral, not good; Rao lists Revati only |
| good **Anuradha** | **CONTESTED** | Rao lists it; Raman rejects it (not in his best or neutral set) |
| **Ardra in the avoid set** (as of `87e6b3c`) | **WRONG, FIXED by #1064** | Raman names Ardra among the most beneficial and Rao brackets it as acceptable. Contradicted by both books; now in `good_nakshatras` and out of the avoid set |
| **Dhanishtha, Satabhisha** missing from good (as of `87e6b3c`) | **WRONG (omission), FIXED by #1064** | Raman best list; Rao brackets both. Now in `good_nakshatras` |
| avoid Tuesday, Saturday, Sunday | **CORRECT** | Raman L4242–4244 (Rao omits Tue, Sat, Sun from its good list) |
| good days Mon, Wed, Thu, Fri | **CORRECT** | Rao exact; Raman rejects only Tue, Sat, Sun |
| **`peak_day: Thursday`** and the page copy "Thursday (Jupiter's day)… peak" | **CONTESTED** | Raman's one explicit best day is Wednesday morning; Thursday appears only in a conditional Vidya Yoga. Nothing held ranks Thursday above Wednesday. #1064 kept Thursday and relabelled the code comment as "this finder's convention", not a sourced rule; the verdict stays CONTESTED because the page copy still reads "Thursday peak-day" |
| `check_jupiter_combust` | **UNSOURCED** | Raman asks for a strong Jupiter only for Vedas and Sastras; he never states a combustion veto for the alphabet |

#### Namkaran (Namakarana) — Raman Ch. VIII "Post-Natal Ceremonies", L2431–2476 (printed pp. 58–59); Rao Table 79 row "Naming a child"

| Anga | Raman | Rao Table 79 |
|---|---|---|
| Day | "the 10th, 12th or 16th day of the child's birth. If this is not possible, then an auspicious day must be fixed" (L2431–2435) | — |
| Tithi | avoid "the 4th, 6th, 8th, [9th], 12th, 14th lunar days and Full Moon and New Moon" (L2442–2444; the fourth figure is OCR-damaged as ",6th") | 2, 3, 5, 7, 10, 11, 13 |
| Nakshatra | "Anuradha, Punarvasu, Makha, Uttara, Uttarashadha, Uttarabhadra, Satabhisha, Swati, Dhanishta, Sravana, Rohini, Aswini, Mrigasira, Revati, Hasta and Pushya are auspicious" (L2437–2440) | Aswini, Rohini, Mrigasira, Punarvasu, Pushyami, Uttaraphalguni, Hasta, Chitra, Swati, Anuradha, Uttarashadha, Sravanam, Dhanishtha, Satabhisha, Uttarabhadra, Revati |
| Weekday | "Monday, Wednesday, Thursday and Friday are good. Other week days are not good." (L2446–2447) | Sun, Mon, Wed, Thu, Sat |
| Lagna | lagna strong, 8th unoccupied; fixed signs preferable, common signs good when occupied by benefics; Jupiter in a kendra or trikona with a malefic in the 11th "very auspicious" (L2447–2449, L2459–2467) | benefic-planet-owned; 8th empty |
| Name | male name an even number of letters, female an odd number; "appropriate to the ruling star" (L2469–2475) | — |
| Combustion | **not mentioned** for Namakarana. He waives it for Seemantha (L2424) and Annaprasana (L2511), which are separate ceremonies | — |

**Code vs books (`EVENT_RULES["namkaran"]`, `muhurat.py`):**

| Rule in code | Verdict | Why |
|---|---|---|
| good tithis 2, 3, 5, 7, 10, 11, 13 | **CORRECT** | Rao's row; Raman gives only an avoid list and these are not on it |
| good tithi **12 (Dwadashi)** | **WRONG — FIXED by #1060** | Raman rejects the 12th; Rao's row omits it. Dwadashi moved from `good_tithis` to `avoid_tithis` |
| avoid 4, 8, 14, Amavasya | **CORRECT** | Raman |
| **Purnima and Shashthi (6) not avoided** | **WRONG (omission) — FIXED by #1060** | Raman's list carries the 6th and Full Moon; Rao has neither. Both are in `avoid_tithis` now |
| avoid Navami (9) | **CONTESTED** | the printed figure is OCR-damaged; read as 9th it agrees, and Rao omits the 9th |
| **Magha in the avoid set** | **CONTESTED — unchanged by #1060** | Raman lists Makha as auspicious for naming; Rao's row omits it. The two books disagree; the finder keeps the avoid reading and the landing copy says so |
| good **Chitra** | **CONTESTED** | Rao lists it; Raman does not |
| **Dhanishtha, Satabhisha** missing from good | **WRONG (omission) — FIXED by #1060** | on both lists. Both credited now (Panchak still applies to them) |
| good days Mon, Wed, Thu, Fri; avoid Tue, Sat | **CONTESTED** | Raman agrees exactly; Rao lists Sun and Sat and omits Fri |
| `check_jupiter_combust: False` | **UNSOURCED** | Raman is silent on combustion for Namakarana; the waiver is by analogy (the code comment says so) |
| The 11th-day claim: the code comment above `EVENT_RULES["namkaran"]` still says "classically done on the 11th day post-birth". The page copy was already reworded by #1024/#1055 to "commonly held around the 11th day ... custom, not a rule this finder sources" | **UNSOURCED** (comment: **WRONG** as "classical"); **FIXED by #1060**: comment and landing copy now give Raman's 10th, 12th or 16th day | Raman gives the 10th, 12th or 16th day (L2431–2476); no held book names the 11th or the Grihya Sutras. The shipped page copy no longer claims otherwise; only the code comment does |

#### The Namkaran first-letter table — Raman, Appendix "Nama Nakshatra, Finding", L6969–7110 (printed pp. 105–106; the OCR headers read "195" and "IOG")

**Raman holds the table.** It is 27 lines of four syllables, one per nakshatra pada,
introduced as: "Each constellation has been given four letters to be taken as 1st,
2nd, 3rd, and 4th quarters" (L6969–6975); the nakshatra of a person "is known from
the first letter of the name" (L7093). The comment above `_NAMKARAN_LETTERS` in `muhurat.py`
used to say "no book in the corpus carries this table"; **FIXED by #1062**, which replaced
it with this citation.

Raman's spelling is a different transliteration scheme (`Lay` for *Le*, `Chay` for
*Che*, `Shaw` for *Sha*, `Th` standing for a dental stop). Compared after allowing
for that:

| Result | Nakshatras |
|---|---|
| **Clear match under Raman's scheme** | Ashwini, Bharani, Rohini, Mrigashira, Punarvasu, Pushya, Ashlesha, Magha, Purva Phalguni, Uttara Phalguni, Chitra, Anuradha, Jyeshtha, Uttara Ashadha, Dhanishta, Shatabhisha, Purva Bhadrapada, Revati (18 of 27). Of these, 15 need no mapping beyond the vowel spellings; **Purva Bhadrapada** (Tha/Thi read as Da/Di), **Revati** (Thay/Tho as De/Do) and **Uttara Ashadha** (Bay/Bo as Bhe/Bho) match only if Raman's `Th` means *D* and `B` means *Bh*. The same kind of mapping is what leaves Vishakha and Mula in the ambiguous row, so read the count as **15 clear, 3 more under that reading, 6 ambiguous, 3 different** |
| **Different syllables** | **Shravana.** Raman: Ju, Jay, Jo, Gha. Code: Khi, Khu, Khe, Kho. The book holds the first set |
| **Different or unreadable** | **Ardra** pada 3 (Raman "Jna", code "Ang"); **Uttara Bhadrapada** (Raman's pada 2 is OCR-garbled as "Syatn", pada 3 reads "Cha" where the code has "Jha") |
| **Transliteration cannot settle it** | **Krittika** (Raman "Aa, Ec, U, A", code "A, I, U, E"); **Hasta** pada 4 (Raman "Dha", code "Tha"); **Swati** pada 4 (Raman "Tha", code "Ta"); **Vishakha** (Raman "Thi, Thu, Thay, Tho", code "Ti, Tu, Te, To"); **Mula** pada 3–4 (Raman "Ba, Bi", code "Bha, Bhi"); **Purva Ashadha** pada 1 and 3 (Raman "Bu … Bha", code "Bhu … Pha") |

So the table is **SOURCED, not UNSOURCED**, and 18 of 27 rows agree with it.
Raman's own table carries OCR damage and an unstated scheme, so the code should not
be changed from the OCR alone: the Shravana row is a real disagreement, and the
other rows need a printed Devanagari source or a second book before anyone edits.

**FIXED by #1062 (citation and Shravana only).** The code comment now cites this
appendix instead of denying it. Shravana keeps the finder's row (Khi, Khu, Khe, Kho)
as the primary and `_NAMKARAN_ALTERNATE_LETTERS` adds Raman's set, Ju · Je · Jo · Gha
(his "Jay" is *Je*: his "Chay", "Day", "Tay" are *Che*, *De*, *Te*, and his worked
example "James" is Shravana pada 2, L7096–7105). `/muhurat` shows both for a Shravana
child and says two sets circulate. The finder page no longer credits the syllable to
Muhurta Chintamani, whose naming table is not held. No other row was edited. The 27
Raman rows and these verdicts are pinned in `tests/test_namkaran_letter_table.py`.

#### Business start / shop opening — UNSOURCED

Neither book has a **tithi, nakshatra or weekday** rule for **starting a business or
opening a shop**. Table 79 has no such row. The only direct business-start text is a
Panchaka example and exception, and the nearest weekday material is for neighbouring
acts:

- **Starting a business, Panchaka** (L993–998, L1033–1037): his worked example is "A wants to start a business on a day…" and he says "when an election is to do with occupation, avoid Raja panchaka". It is a numeric check, which the code does not run.
- **Buying for business** (L4117–4122, printed p. 112): "Thursday, the 10th lunar day and the constellation of Pushyami are the best. Tuesday should be completely rejected. Saturday is passable. Mercury, the 2nd lord and the 2nd house should all be fortified."
- **Selling for profit** (L4135–4143): "Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling. … Tuesday should be avoided."
- **Pecuniary gain** (L4160–4167): "let there be Tarabala and Chandrabala and let the ascendant be fortified"; Moon and ascendant in fixed signs; Jupiter or Venus in an angle.
- **Learning a trade** (L4361–4400): the planet that rules the vocation well placed; "Tuesday must be avoided".

The code's business **tithi, nakshatra and weekday lists** are therefore **UNSOURCED** — good tithis, good and avoid
nakshatras, `good_days` including **Sunday**, `peak_day: Wednesday`, and the Kharmas
and Mercury-combustion checks. Raman's closest weekday evidence points at Thursday
for buying and Monday, Wednesday, Thursday for selling, and says nothing for Sunday.
Tuesday is rejected in every one of these passages that names weekdays (buying,
selling, learning a trade), which is the one point the code shares. Whether to keep an unsourced business finder, source it elsewhere or label
it as this finder's convention is a product decision; #1024 and #1056 carry the
disclosure.

#### Issues filed from this section

The WRONG and CONTESTED rows above were filed as one issue per event, each linked to
#1017: #1059 (Vidyarambh), #1060 (Namkaran), #1061 (Griha Pravesh) and #1062 (the
first-letter table). **#1059 and #1061 are closed:** #1064 applied their WRONG rows
(Hasta, Uttara Bhadrapada, Ardra, Dhanishtha, Satabhisha, Purnima), and the CONTESTED
rows it left alone stay as the rows above state them. **#1060 (Namkaran) applied its WRONG rows
(2026-11-16): Dwadashi out of the good tithis, Purnima, Shashthi and Dwadashi avoided, Dhanishtha and Satabhisha
credited, the 10th, 12th or 16th day in place of the 11th; Magha, Chitra, Navami and the weekday sets stay as the
rows above state them. #1062 (the letter table) is open and nothing in it is applied.** This section itself edits no rule.

### 29.14 Timing-window rules and the month rules — what the four held books say (#1028, #1029; 2026-11-19)

**Books present: 4 of 10** (`fetch_corpus.py`: `corpus completeness: 4/10 usable`) — Raman,
*Muhurtha or Electional Astrology* (1948, 9,158 lines, the file itself), Rao, *Vedic Astrology:
An Integrated Approach* (20,669 plain), Rao, *Lessons* Vol. I (12,244 plain) and Vasudev
(5,220 plain). **Not present:** Raman *Astrology for Beginners*, Johari, Cheiro, Kumar, Goodwin, the
Chaldean compilation, and *Muhurta Chintamani* (unregistered, #914). Every absence below is over
those four only, found by regex over the extracted text, not `corpus_search.py`, so each term
list is stated. Line numbers are the Raman file's own (`sed -n`) and plain `pdftotext` for the
other three. This section edits no rule.

| Rule | Verdict | What the four books hold |
|---|---|---|
| **Rahu Kalam weekday segments** | **CORRECT** (ordinals); the scaling is **UNSOURCED** | Raman glossary "Rahu Kalam", L7318-7340: "When the sunrise is 6 a. m. Rahu Kalam will rule at…": Sun 4-30 to 6 p.m., Mon 7-30 to 9 a.m., Tue 3 to 4-30 p.m., Wed 12 to 1-30 p.m., Thu 1-30 to 3 p.m., Fri 10-30 a.m. to 12, Sat 9 to 10-30 a.m. The OCR scatters the columns across lines, but each start plus 1h30 equals its end, so the pairing is unambiguous. On a 6-to-18 day each is one eighth: Sun 8th, Mon 2nd, Tue 7th, Wed 5th, Thu 6th, Fri 4th, Sat 3rd, which equals `chart.py` `_RAHU_KAAL_SEGMENT` 7 of 7 (re-derived this run). Raman gives clock times for a 6 a.m. sunrise only; **that the window scales as one eighth of the actual sunrise-to-sunset span is not in his text**. Rahu Kalam is absent from Rao's textbook, Rao *Lessons* and Vasudev (0 hits for `rahu ?kal`) |
| **Eclipse avoidance** | **PARTLY SOURCED; the ±1-day window UNSOURCED** | Raman L1549-1553, item 16 "Grahanothpatti Dosha": "the constellations in which the eclipses appear should be avoided, and in regard to marriage, such a constellation should be avoided for six months." The rule is about the **nakshatra the eclipse falls in**, not the calendar day, and the six months is for marriage. L4029 says only that death/birth pollution and eclipses carry "similar considerations" to the shaving prohibitions, with no window. Index "Eclipses 34" (L7909) is the same page. Rao textbook and Vasudev: 0 hits for `eclipse`; Rao *Lessons* has 14, all the nodal-eclipse reading of a chart, or (L9052) a chart cast for eclipse time, not an election rule. **"Eclipse day, the day before and the day after" is in none of the four.** Almanac convention |
| **Abhijit as "best"/"most auspicious"** | **UNSOURCED as stated; a thumb rule is sourced** | Raman does **not** state an Abhijit muhurta: L1161 is a footnote that the 28 constellations include Abhijit "which is generally ignored", and the index "Abhijit 24, 25" (L7478) points at the nakshatra. The only support is Rao *Lessons* L309-311 ("muhurta of the mid day… called Abhijit muhurta and is universally good"), reason: the noon Sun stands in the 10th from the ascendant (L311-316), and L8745-8749, which calls the strong noon Sun "more like a thumb rule". Rao textbook L788 and L15844 are the Abhijit **nakshatra**. No held book gives the window as a fifteenth of the day or as 48 minutes |
| **Abhijit vs Rahu Kalam vs Bhadra: which wins** | **UNSOURCED (absent)** | No held book states a precedence. Raman has no Abhijit muhurta to compare, and Rao *Lessons* names no Rahu Kalam. No passage in the four holds two of the three. #1025's plain overlap display, with no ruling, is the only honest rendering |
| **Vishti / Bhadra karana** | **CORRECT (rejection); the part-of-karana window and the per-task scope UNSOURCED** | Raman L746-748 lists the seven movable karanas, "(7) Visti"; L1350-1352: "Bhadra is unfit for any good work but is eminently suitable for violent and cruel deeds"; L3761: "Vishtikarana must invariably be discarded"; index L7598, L9082. **Trap:** in Raman "Bhadra" is also the **tithi group** 2, 7, 12 (L1747, L7404), unrelated to the karana; his L1351 sits in the karana paragraph and means Vishti. None of the four says only a part of Vishti is rejected, or that it is waived for some tasks. Rao and Vasudev "Bhadra" hits are Bhadrapada and the tithi group |
| **Magha and Mula for weddings** | **Raman: good, first quarter rejected. §27.4's "avoid for weddings" is from an unheld book, contradicted by the canonical muhurta source** | Raman, "Electing a Time for Marriage" (L3690), printed p.102, L3748-3753: "The best asterisms are Rohini, Mrigasira, Makha, Uttara, Hasta, Swathi, Anuradha, Moola, Uttarashadha, Uttarabhadra and Revati. The first quarter of Makha and Moola and the last quarter of Revati are inauspicious and they should be rejected." The code's vivah `good_nakshatras` lists both and `EVENT_RULES["vivah"]["avoid_nakshatra_padas"]` (`muhurat.py`, read in `score_event`) rejects the Moon in pada 1 of Magha and of Mula, leaving padas 2-4 good: **CORRECT, implemented by #1232 (PR #1242)**. The third clause, the last quarter of Revati, has no pada entry. Revati is whole-nakshatra Panchak (`_is_panchak`; vivah sets `check_panchak`), so every pada of it is rejected, which is stricter than Raman's marriage sentence (last quarter only); that extra strictness comes from his Panchaka rule (Muhurtha ch. IV, p. 26), not from the marriage chapter. §27.4 ("Ugra… Avoid for weddings"; "Tikshna… Avoid for weddings") is attributed to *Muhurta Chintamani*, which is not held; under the lineage ruling (Raman 1948 for muhurta) it is **superseded for the vivah finder** and stays as the other school's reading, **CONTESTED**. Raman also calls Makha, with Bharani, a "dreadful" star for nefarious works (L1218-1220), a different purpose |
| **Chaturmas** | **Term absent; the concept is partly present and event-specific. CONTESTED** | `chaturmas`, `four months`, Devshayani, Devuthani: 0 hits in all four. Raman gives month lists per event, not one block. **Marriage** (L3721-3724): good Magha, Phalguna, Vaisakha, Jyeshta; ordinary Kartika, Margasira; "the rest have to be rejected", so Ashadha, Sravana, Bhadrapada and Aswiyuja fall out; L3706-3712 records a regional split on Ashadha (Tamil practice allows it before the Sun enters Cancer; Andhra and Karnataka object). **House-building** (L4652-4659) rejects Jyeshta, Ashadha, Bhadrapada, Aswiyuja, Margasira, Pushya and Phalguna and calls **Sravana and Kartika among the best**, the opposite of a Chaturmas block. **House entry** (L4971-4974, §29.13): Vaisakha, Jyeshtha, Magha, Phalguna best, Karthika and Margasira neutral, no rule for the other months. The code's window (Devshayani to Devuthani Ekadashi) matches none of these: it ends mid-Kartika, which Raman rates "ordinary" for marriage and "best" for building |
| **Kharmas / Malamasa / Dhanurmasa** | **Term absent. UNSOURCED as a Sun-sign block; Sun-sign hints only** | 0 hits for `kharmas`, `malamasa`, `dhanurmasa` in all four. Raman L3724-3726: marriage is allowed in Pushya and Chaitra "provided the Sun is in Capricorn and Aries respectively": a Sun-sign condition on two lunar months, not "Sun in Sagittarius or Pisces". Chaitra with the Sun in Aries is Raman's permitted case, so he gives no ground for the code's Meena (Pisces) block. The gandanta list at L1485-1495 (last 2 degrees of Cancer, Scorpio, Pisces; first 2 of Leo, Sagittarius, Aries) is a **degree** rule, not Kharmas |
| **Dagdha tithi** | **UNSOURCED (absent)** | `dagdha`, `dagdh`: 0 hits in Raman, Rao *Lessons* and Vasudev. Rao textbook has one `burnt` hit (L12817, "burnt or buried", a philosophical passage), not the tithi rule. Raman carries weekday-tithi *yogas* (§29.9), but none is the Sun+Dwadashi, Mon+Ekadashi… table. Almanac convention |
| **Sarvartha Siddhi / Amrit Siddhi** | **Term absent, concept present as Siddha-style yogas** | 0 hits for `sarvartha` and `siddhi yoga`; Raman's table is a near-neighbour, not the code's table. Unchanged from §29.9 |
| **Ravi Yoga (Sunday-nakshatra)** | **UNSOURCED, with a false-positive trap** | Rao has 5 hits for `ravi yog` (L5335, L5349-5350, L6040, L10559): that is **Rao Ch. 11 "Ravi Yogas (solar combinations)"**, chart yogas built on the Sun's position (L6040: Sun in the 10th with the 10th lord in the 3rd). It is **not** the almanac's Sunday-with-nakshatra flag that `_RAVI_YOGA_NAKSHATRAS` implements. Citing Rao for the muhurta flag would be the #216 error |
| **Choghadiya** | **UNSOURCED (absent)** | `choghadiya` and spellings: 0 hits. The hits for `ghatika` are Raman's Vishaghatika (L1536, index L9076) and Rao's ghati lagna (L2511, L5607, L5614): ghatika as a time unit, not the eight day-windows. Raman's only eight-part day material is the Rahu Kalam table. Almanac convention |
| **Abujha muhurats (Akshaya Tritiya, Basant Panchami, Dev Uthani…)** | **UNSOURCED (absent)** | `abujha`, `akshaya`, `vasant panchami`, `dhanteras`, `devuthani`: 0 hits in all four. The one adjacent rule is Raman's: for installing a deity, "The lunar month of Magha should be avoided" (L6209-6211). Basant Panchami is a Magha day, so that is in tension with the code's auto-excellent, not a statement about the day |

**Not claimed:** nothing here says these rules are wrong in practice; the almanac tradition carries
them. It says the four held books do not carry them, and where they differ.
**Absent from Raman 1948, Rao textbook, Rao *Lessons* and Vasudev, for #1024's relabel
("almanac convention"):** Dagdha, Choghadiya, the Sarvartha Siddhi table, Ravi Yoga (muhurta
sense), Abujha days, Kharmas as a Sun-sign block, the ±1-day eclipse window, Abhijit as "best",
and the Abhijit/Rahu/Bhadra precedence.

---

*Section 29 last updated: 2026-11-15 (§29.13, #1027); the rest 2026-08-26. Books present in `data/` when written:
`vedic_astro_textbook.pdf`, `book1-for-CD.pdf`,
`Astrology-e-book-compressed.pdf`, and
`matching/raman-muhurtha-1948-electional-astrology_djvu.txt`, which appeared
mid-extraction and is OCR-only. `fetch_corpus.py` reports
`corpus completeness: 4/8 usable`, all four `[VERIFIED]`; the eighth registry
entry is `Astrology For Beginners BVRaman_text.pdf`, `[MISSING]`.
Vasudev's e-book contains no
panchang-anga material at all: over its 4,558 `-layout` lines, `tithi`,
`vaara` and `lunar day` return zero and `corpus_search.py karana` scores it
**0**; the 9 raw substring matches for `karana` are all inside *Antahkarana*
or *Vyakarana* (lines 334, 523, 558, 1191, 1243, 1244, 2725, 3670, 3774) and
none is the anga. The only `panchang` hits are
line 1399 ("preparing Panchangas") and line 2914 (a stotra name). It
contributes nothing to §29 and should not be re-searched for it.*

---

## Appendix — §2A-quater, appended here so no existing line number moves

*Placed at the end of the file deliberately. Measured on this tree: **93 files under `tests/` name this file (92 of them `.py`), and 22 pin bare numeric line indices** into it (61 occurrences, highest `ref[2405]`), via `grep -rl vedic_reference tests/ --exclude-dir=__pycache__`. `--exclude-dir=__pycache__` is not optional: without it the same grep answers 185, because every `.py` is counted twice over its compiled `.pyc`. An earlier draft of this line published 185 and the command that produced it, which is how the error was caught. Templates, tests and comments also cite this
file by line number (`L2123-2147` and the like), so a block inserted beside §2A shifts every one of them
(measured on PR #2054: 4 tests red). It belongs to §2A; the pointer under the §2A table says so.*

#### 2A-quater. Per-house results — Raman Ch. XII prose, pp. 98-100 (#1978)

The §2A table says **whether** a house is benefic or malefic. This subsection
carries **what Raman says happens there**, for the three slow planets
`chart.py:compute_gochar_impacts` evaluates. The §2A source note had recorded
since 2026-10-17 that this prose "was read independently and agrees with the
table"; it was never copied in. That is why #1978 could not be built: `data/`
is absent on the loop's runners, so no cycle could read the book, and the
life-area sentences had no source for *what a transit does* — only for what a
house rules (`houses.md`).

**Extraction run, 2026-12-21.** `pdftotext -raw "data/Astrology For Beginners
BVRaman_text.pdf"` → **3,631 lines** (the same text is 15,409 lines plain and
5,390 with `-layout`; SOURCES.md requires the flag be stated beside any count,
because the three disagree by design). Line numbers below are **`-raw`**. The
§2A table above cites `-layout` line 5203+ for the table itself; both are the
same page, counted under different flags.

**Books present in `data/` on this run — every source SOURCES.md still lists.**
`Astrology For Beginners BVRaman_text.pdf` (Raman), `vedic_astro_textbook.pdf`
(Rao), `book1-for-CD.pdf` (Rao, *Lessons* Vol. I),
`Astrology-e-book-compressed.pdf` (Vasudev); `data/numerology/` carries Cheiro,
Goodwin, Johari, Kumar and a Chaldean compilation; `data/matching/` carries the
Raman *Muhurtha* djvu text that §2A-bis and §2A-ter cite, and a Muhurta
Chintamani Sanskrit djvu. Nothing SOURCES.md lists is missing here, and the two
retired OCR-blocked scans stay deleted. So an absence stated anywhere in this
subsection is an absence from the text of a book that WAS read, never from a
book that could not be opened — which is the distinction four earlier #1978
cycles could not make, because `data/` was absent for them entirely.

**Raman introduces all three lists with one sentence** (raw 3380-3382):

> "The following results arc produced by the different planets while transiting
> the different signs from Janma Rasi (Radical Moon)."

(`arc` is the scan's rendering of `are`; §2A already quotes this line repaired.)

##### Jupiter — p. 98, raw lines 3420-3429

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Travelling and fear, rewards" | malefic | **mixed** — see note J-1 |
| 2 | "profits and gain of money" | benefic | yes |
| 3 | "obstacles, ill-health" | malefic | yes |
| 4 | "loss of money and expenses" | malefic | yes |
| 5 | "happiness, birth of children and pleasure" | benefic | yes |
| 6 | "grief and misery" | malefic | yes |
| 7 | "good health and fortune" | benefic | yes |
| 8 | "danger and dissatisfaction" | malefic | yes |
| 9 | "access to wealth and risk of losing position and reputation" | benefic | **mixed** — see note J-9 |
| 10 | "separation, loss of health and wealth" | malefic | yes |
| 11 | "profit and success in undertakings" | benefic | yes |
| 12 | "affliction and unexpected troubles and mental worry" | malefic | yes |

##### Saturn — pp. 98-99, raw lines 3439-3448

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Danger and loss of money" | malefic | yes |
| 2 | "sorrow and accidents" | malefic | yes |
| 3 | "gain and prosperity" | benefic | yes |
| 4 | "expenses, sickness and worry" | malefic | yes |
| 5 | "grief and trouble" | malefic | yes |
| 6 | "happiness and access to property" | benefic | yes |
| 7 | "mental and physical affliction and great suffering" | malefic | yes |
| 8 | "fear, bad reputation and worry" | malefic | yes |
| 9 | "loss of money, ill-health and misfortune" | malefic | yes |
| 10 | "loss of wealth" | malefic | yes |
| 11 | "cruelty and access to money" | benefic | **mixed** — see note S-11 |
| 12 | "danger, worry and financial strain" | malefic | yes |

Raman's own Sade Sati note follows this list (raw 3449-3467) and is not
repeated here. **It is quoted in §2A above, not in §2 or §2.1** — those two
sections cite *Phaladeepika*, *Brihat Jataka* and *Saravali* and carry no Raman
text at all. An earlier draft of this line sent the reader to §2; it was wrong.

##### Rahu and Ketu — pp. 99-100, raw lines 3469-3478

**One shared list, as Raman gives it.** He assigns the nodes a single table row
and a single prose list, and names no separate results for Ketu. Kept as he has
it.

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Sickness and fear" | malefic | yes |
| 2 | "loss of wealth, quarrelling and misunderstandings" | malefic | yes |
| 3 | "happiness and good finances" | benefic | yes |
| 4 | "sickness, danger and sorrow" | malefic | yes |
| 5 | "financial loss and worry" | malefic | yes |
| 6 | "pleasure and happiness" | benefic | yes |
| 7 | "loss and fear" | malefic | yes |
| 8 | "danger to life" | malefic | yes |
| 9 | "quarrelling, mental worry and loss" | malefic | yes |
| 10 | "enmity" | malefic | yes |
| 11 | "happiness and acquisition of money" | benefic | yes |
| 12 | "expenses and danger" | malefic | yes |

Twelve of twelve agree. This is the only one of the three lists with no
disagreement anywhere, which is worth knowing: it is also the list §2A flagged
as previously carrying an invented Ketu value in the code.

##### OCR repairs — what the scan printed, what was read, and why

Recorded in the style §2A uses, so a later reader can re-check each one rather
than trust it.

- **J-10.** Scan: `10) separation, -loss of health and wealth` (raw 3427). Read:
  `loss`. The hyphen is a stray; `separation, loss of health and wealth` is the
  only reading the words allow, and no sense of `-loss` exists.
- **J-12 — the PRINTER'S typo, not an OCR artefact.** The text layer reads
  `12) affiction and un-expected troubles` (raw 3428-3429) and **so does the
  300 dpi image**: the missing `l` is in the book. Written here as
  `affliction`, which makes this an editorial normalisation of the source
  rather than a repair of the scan — the same word is set correctly on p. 99 in
  Saturn's 7th (raw 3444-3445). Labelled this way because a reader who checks
  p. 98 will find `affiction` there and should not take it for an error
  introduced here.
- **S-4, S-5, S-6 — recovered from the page image. THE FIRST DRAFT OF THIS
  SECTION CALLED THEM LOST; THEY ARE NOT.** The text layer runs
  `4) expenses, sick-` / `n“ and` / `Transits or Gochara` / `99` / `and access
  to property. 7) …` (raw 3441-3444) — the p. 99 running head inside the
  sentence, a form feed inside `and` on raw 3442, and no houses 5 or 6 at all.
  Identical in `-raw`, `-layout` and plain, which is exactly what a scan that
  lost text at a page break would look like.
  **The words are on the page.** `pdftotext` drops them because the
  `jyotishbooks.tk` watermark is overlaid across the foot of p. 98 and defeats
  the text layer under it. This file already names the remedy — "the §28 / §29
  discipline of confirming a table against `pdftoppm` output" — and the first
  draft did not apply it:

  ```
  pdftoppm -f 128 -l 130 -r 300 -png "data/Astrology For Beginners BVRaman_text.pdf" out
  ```

  (book page = PDF page − 30 in this copy.) p. 98 ends *"4) expenses, sick-ness
  and worry, 5) grief and trouble, 6) happiness"* and p. 99 opens *"and access
  to property."*, so house 6 is **"happiness and access to property"**, split
  across the break. All three rows are filled from the image — not from the
  table, and not from Rao.

  **The lesson is wider than three rows.** This scan's text layer is not a
  witness to absence: wherever the watermark sits, it silently eats words, and
  it sits at the foot of many pages. An extraction from this book that writes
  "Raman gives none" on `pdftotext` alone has not checked.
- **S-8.** `-raw` sets this correctly as `8)` (raw 3445). It is `-layout` and
  plain that break the numeral across lines, as `8` / `)`. Recorded because the
  §2A table above cites `-layout`, so a reader checking there sees the split and
  should not take it for a textual variant. No words affected.
- **S-11.** Scan: `11 ) cruelty and access to money’` (raw 3447). Read: `money`.
  The trailing `’` is a stray; the next word is `and 12)`.
- **RK-2/3.** Scan interleaves a site watermark and the p. 100 running head
  inside the sentence: `2) loss of wealth, quarrel-` / `jyotishbooks.ti100` /
  `Astrology for Beginners` / `ling and misunderstandings` (raw 3470-3473).
  Read: `quarrelling and misunderstandings`. The watermark `jyotishbooks.t*`
  recurs throughout this scan and is never part of the text.

##### Disagreements with the §2A table — recorded, not resolved

Raman's prose and Raman's own table do not always point the same way. Per the
extraction brief these are written down and left standing; **no reading here
picks a winner**, and code that needs one must say which it chose and why.

- **J-1.** The table makes Jupiter's 1st malefic. The prose reads
  `1) Travelling and fear, rewards, 2) profits and gain of money`, so `rewards`
  — favourable — sits inside a malefic house.
  **The punctuation is not in doubt.** The first draft guessed the comma might
  be misplaced and `rewards` might belong to house 2. The 300 dpi image of
  p. 98 shows `fear, rewards, 2)` exactly as the text layer has it, so that
  guess is **withdrawn**: the disagreement is in Raman's own printed text, not
  in the scan. It is still not resolved here — nothing in the held corpus says
  which of his own statements Raman meant to govern.
- **J-9.** The table makes Jupiter's 9th benefic; the prose gives
  `access to wealth and risk of losing position and reputation` — half
  favourable, half not. Note that Rao's Jupiter 10th (below) is
  "Loss of position and money", so the `losing position` clause may be material
  that belongs to house 10, which Raman's own 10th also carries
  (`separation, loss of health and wealth`). **Not resolved.**
- **S-11.** The table makes Saturn's 11th benefic; the prose gives
  `cruelty and access to money`. `access to money` matches the verdict,
  `cruelty` does not. **Not resolved.**

Everything else in all three lists agrees with the table, which is what the
2026-10-17 source note claimed on a read that left no record. The claim was
broadly right and overstated: it said the prose "agrees with the table for
Jupiter, Saturn and Rahu/Ketu" without noting these three mixed rows.

##### Corroboration from Narasimha Rao — agreement and one real conflict

`data/vedic_astro_textbook.pdf`, §25.2 "Transits from Moon", Tables 53-59
(`pdftotext -raw`, 15,712 lines; Jupiter is Table 57 at raw 10467-10492, Saturn
Table 59 at raw 10519-10544). Rao gives a `Snapshot` (Good/Bad) **and**
`Typical results` per house, so unlike §2A's table comparison this is a
prose-to-prose check.

- **Jupiter:** Rao's Good/Bad snapshot matches Raman's table for all twelve
  houses, and the results agree in substance (2nd "Happiness, domestic harmony,
  success" ≈ "profits and gain of money"; 5th "Childbirth, intelligence,
  prosperity, wealth" ≈ "happiness, birth of children and pleasure"; 6th "Mental
  uneasiness, enemies, worries" ≈ "grief and misery"). The 9th differs in
  emphasis: Rao gives "Success, wealth, childbirth, religiousness" with no
  counterweight, where Raman adds the `risk of losing position` clause (note
  J-9). Rao's own 10th, the row note J-9 points at, is **"Loss of position and
  money, ill-health, wandering"** (Bad; raw 10488).
- **Saturn:** snapshot matches Raman's table for all twelve, and the results
  agree in substance. The two houses the text layer had dropped corroborate
  cleanly now that they are read from the image: Raman's 5th `grief and
  trouble` against Rao's "Separation from children, uneasiness, quarrels" (both
  Bad), and his 6th `happiness and access to property` against Rao's "Freedom
  from disease and enemies, success" (both Good). Rao is quoted as
  corroboration only; the Saturn table above is Raman's own text throughout.
- **Rahu and Ketu — a genuine conflict.** Rao has no node table. He closes §25.2
  with one line (raw 10545): *"Rahu's behavior is similar to that of Saturn's
  and Ketu's behavior to Mars's."* Raman gives the nodes **one shared list**.
  Raman's own table happens to put Mars, Saturn and Rahu/Ketu on identical
  house lists (3, 6, 11 benefic), so the two sources agree on the *verdicts*
  and disagree on the *results*: under Rao, Ketu's per-house results would be
  Mars's, which are not Raman's shared node list (Mars 1st is "Sorrow and
  accidents", the node 1st is "Sickness and fear"). **Not resolved.** The shared
  list above is Raman's and is labelled as his.

*Extracted 2026-12-21 for #1978 by reading `data/Astrology For Beginners
BVRaman_text.pdf` directly (`-raw`, `-layout` and plain, cross-checked against
each other for the page-break loss) and `data/vedic_astro_textbook.pdf` §25.2.
`data/book1-for-CD.pdf` was searched for `janma rasi` and `gochara` (9 hits, raw
1051 / 9403 / 9452 / 9504 / 9574 / 11013 / 12029 / 12035) and carries **no
per-house transit table**; `data/Astrology-e-book-compressed.pdf` has 0 hits for
either term. No life-area mapping is made here: which house speaks to career,
money or marriage stays `houses.md`'s job at page-build time.*

---

#### 2A-quinquies. Per-house results for the FAST planets — Raman Ch. XII prose, pp. 96-98

§2A-quater carried Jupiter, Saturn and Rahu/Ketu — the slow movers, which change
a reading a few times a year. This carries **the Moon, the Sun, Mars, Mercury and
Venus** from the same chapter. The Moon is the point of it: she crosses a house
in about 2¼ days, so she is the only per-house result that makes today's reading
differ from yesterday's.

**Extraction run, 2026-12-23.** `pdftotext -raw "data/Astrology For Beginners
BVRaman_text.pdf"` → **3,631 lines** (15,409 plain, 5,390 under `-layout`;
SOURCES.md requires the flag beside any count). Line numbers below are
**`-raw`**. Every quote was then checked against the pages rendered at 300 dpi —

```
pdftoppm -f 126 -l 128 -r 300 -png "data/Astrology For Beginners BVRaman_text.pdf" out
```

— book page = PDF page − 30. That check was not optional here: the
`jyotishbooks.tk` watermark eats the foot of **both** p. 96 and p. 97, and
`pdftotext` loses the Sun's 9th-11th and Mercury's 9th-10th under it, exactly as
it lost Saturn's 4th-6th in §2A-quater. **All of them are legible on the page.**
Nothing in this subsection is recorded as unreadable, because nothing is.

**Books present in `data/` on this run:** `Astrology For Beginners
BVRaman_text.pdf` (Raman), `vedic_astro_textbook.pdf` (Rao),
`book1-for-CD.pdf` (Rao, *Lessons* Vol. I), `Astrology-e-book-compressed.pdf`
(Vasudev); `data/numerology/` (Cheiro, Goodwin, Johari, Kumar, a Chaldean
compilation); `data/matching/` (Raman *Muhurtha* djvu, Muhurta Chintamani
Sanskrit djvu). Every source SOURCES.md lists.

##### The Moon — p. 97, raw lines 3395-3403

Raman frames this list himself: *"The Moon transiting the 12 houses from her
radical position signifies the following results"*.

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Good disposition and food" | benefic | yes |
| 2 | "expenditure" | malefic | yes |
| 3 | "gain of money" | benefic | yes |
| 4 | "accidents or ill-health" | malefic | yes |
| 5 | "unpleasantness" | malefic | yes |
| 6 | "auspicious results" | benefic | yes |
| 7 | "friendship and gains" | benefic | yes |
| 8 | "trouble and expenses" | malefic | yes |
| 9 | "intimidation and worry" | malefic | yes |
| 10 | "gains and well-being" | benefic | yes |
| 11 | "happiness and pecuniary gain" | benefic | yes |
| 12 | "misery and loss" | malefic | yes |

**Twelve of twelve agree with the §2A table, and twelve of twelve agree with Rao
(Table 54, raw 10389-10414): his Good houses are 1, 3, 6, 7, 10, 11, which is
Raman's benefic row exactly.** The Moon is the cleanest of the nine rows in this
chapter — no mixed row, no scan damage, no cross-source conflict. That matters,
because it is the row the daily reading leans on.

##### The Sun — pp. 96-97, raw lines 3383-3394

Raman writes this one as prose, not a numbered list, and keys house 1 by
description: *"The Sun, transiting through the sign occupied by the Moon (at
birth)"*.

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "change of place" | malefic | **wording is neutral** — see note U-1 |
| 2 | "loss of wealth" | malefic | yes |
| 3 | "advent of money and success" | benefic | yes |
| 4 | "portends dishonour" | malefic | yes |
| 5 | "sorrow, ill-health and embarrassment" | malefic | yes |
| 6 | "causes ruin to foes" | benefic | yes |
| 7 | "travelling and ill-health" | malefic | yes |
| 8 | "quarrels and unpleasantness" | malefic | yes |
| 9 | "humiliation and separation" | malefic | yes |
| 10 | "success in undertaking" | benefic | yes |
| 11 | "honour, health and earnings" | benefic | yes |
| 12 | "quarrels and pecuniary loss" | malefic | yes |

Rao's Table 53 (raw 10363-10388) marks 3, 6, 10, 11 Good — Raman's benefic row
exactly.

##### Mars — p. 97, raw lines 3404-3412

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Sorrow and accidents" | malefic | yes |
| 2 | "loss and expenses" | malefic | yes |
| 3 | "pecuniary gain and pleasure" | benefic | yes |
| 4 | "trouble from foes" | malefic | yes |
| 5 | "loss of money and illness to children" | malefic | yes |
| 6 | "gain of money" | benefic | yes |
| 7 | "quarrelling, fatigue, accident to wife" | malefic | yes |
| 8 | "fear and danger" | malefic | yes |
| 9 | "indisposition and expenses" | malefic | yes |
| 10 | "change and sorrow" | malefic | yes |
| 11 | "acquisition of money and peace of mind" | benefic | yes |
| 12 | "disease and falls from elevations" | malefic | yes |

Twelve of twelve. Rao's Table 55 (raw 10415-10440) marks 3, 6, 11 Good — the
same. One oddity inside **Rao**, not between the sources: his 10th row reads
`Bad  Change of place, unexpected wealth`, and "unexpected wealth" is not a bad
result. Raman's 10th is "change and sorrow", which is not in doubt.

##### Mercury — p. 97, raw lines 3413-3419 and the page image

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Trouble and servitude" | malefic | yes |
| 2 | "gain of money" | benefic | yes |
| 3 | "ill-luck" | malefic | yes |
| 4 | "good fortune" | benefic | yes |
| 5 | "poverty and loss" | malefic | yes |
| 6 | "success" | benefic | yes |
| 7 | "illness and vice" | malefic | yes |
| 8 | "pleasure and auspicious events" | benefic | yes |
| 9 | "misery and worry" | malefic | yes |
| 10 | "comfort" | benefic | yes |
| 11 | "happiness and profit" | benefic | yes |
| 12 | "expenses and misunderstandings" | malefic | yes |

Twelve of twelve, and Rao's Table 56 (raw 10441-10466) marks 2, 4, 6, 8, 10, 11
Good — the same. **Houses 9 and 10 are in the page image only** (note M-9/10).

##### Venus — p. 98, raw lines 3431-3438

| H | Raman's result, verbatim | Table verdict | Agrees? |
|---|---|---|---|
| 1 | "Good health and pleasure" | benefic | yes |
| 2 | "gain of money and good luck in general" | benefic | yes |
| 3 | "happiness and pleasant associations" | benefic | yes |
| 4 | "pecuniary gain" | benefic | yes |
| 5 | "happiness and birth of a son" | benefic | yes |
| 6 | "fear of foes and unexpected expenses" | malefic | yes |
| 7 | "worry, grief and quarrels with wife" | malefic | yes |
| 8 | "good income" | benefic | yes |
| 9 | "gain of money, apparel and friends" | benefic | yes |
| 10 | "indisposition and scandal" | malefic | yes |
| 11 | "pleasure and profit" | benefic | yes |
| 12 | "good finance and peace of mind" | benefic | yes |

Twelve of twelve against Raman's own table. **Rao disagrees at the 8th and the
12th** — his Table 58 (raw 10493-10518) marks both `Bad`, where Raman has both
benefic. This is not a new finding: §2A above already records that Rao's Table
58 contradicts **his own** Table 63, which lists both as auspicious, and that
this file follows Raman. Two details support reading Table 58 as the outlier
rather than a real second opinion: its 12th row reads `Bad  New friends, money,
pleasures, gains`, where every listed result is favourable, and its 4th reads
`Good  Prosperity, success of enemies, comforts`, where one is not. **Not
resolved here.** A reading that uses Venus's 8th or 12th must say which it took.

##### OCR notes — what the scan printed, what was read, and why

- **U-9/10/11 — recovered from the page image.** `pdftotext` ends the Sun at
  `in the 8th, quarreis and unpleasantness ;` + the p. 97 running head, then
  resumes mid-phrase at `earnings ;` (raw 3392-3393). The 9th, 10th and the head
  of the 11th are missing from the text layer, under the watermark at the foot
  of p. 96. The page gives them: *"in the 9th, humiliation and separation ; in
  the 10th, success in undertaking ; in the 11th, honour, health and"* → p. 97
  → *"earnings"*.
- **U-8.** Scan: `quarreis` (raw 3392). Read: `quarrels`. The image shows
  `quarrels`; `i` for `l` is this scan's recurring confusion.
- **M-9/10 — recovered from the page image.** `pdftotext` jumps from
  `8) pleasure and aus-picious events` to `11) happiness` (raw 3417-3418),
  losing the 9th and 10th under the same watermark. The page gives
  *"9) misery and worry, 10) comfort,"*.
- **M-12.** The 12th runs across the page break: `12) expenses and` at the foot
  of p. 97, `misunderstandings` at the head of p. 98 (raw 3418-3419). Joined as
  `expenses and misunderstandings`.
- **MO-8 — a PRINTER'S mark, not an OCR artefact.** The Moon's eighth prints
  `8—` with an em dash where every other item has `8)`, in the text layer **and
  in the image**. Read as the numeral 8. No words affected.
- **MA-11.** Scan: `1 1)` (raw 3410). The image shows `11)`; a spacing artefact
  of the text layer only. No words affected.
- **U-1 — not an OCR note, a reading note.** The Sun's first result is "change
  of place", which is the one result in these five lists whose wording carries no
  verdict of its own, in a house the table calls malefic. Recorded so a reader
  does not take the neutral wording for a disagreement, or for permission to
  render it as good news.

*Extracted 2026-12-23 by reading `data/Astrology For Beginners BVRaman_text.pdf`
(`-raw`, cross-checked against `-layout` and plain, and every quote checked
against pp. 96-98 at 300 dpi) and `data/vedic_astro_textbook.pdf` §25.2 Tables
53-56 and 58. No life-area mapping is made here, and nothing is paraphrased:
which house speaks to work, money or family stays `houses.md`'s job at
page-build time.*

#### §29.14 addendum — re-measured against 10 of 10 books (2026-12-23, #1028, #1029; appended at the end so no existing line number moves)

**Books present: 10 of 10** (`fetch_corpus.py`: `corpus completeness: 10/10 usable`, every file an exact line-count match): Raman *Muhurtha* 1948 (9,158), Rao textbook (20,669), Rao *Lessons* Vol. I (12,244), Vasudev (5,220), Raman *Astrology for Beginners* (15,409), Johari (5,952), Cheiro (14,183), Kumar (1,110), Goodwin (28,171), the Chaldean compilation (4,268). Plain `pdftotext`, no `-layout`; `grep -c -i -E` per file. *Muhurta Chintamani* is still not held (#914).

The six books newly present change **no verdict in §29.14**. 0 hits in all ten files: `dagdh|dagdha`, `choghadi|chaughadi`, `sarvartha`, `amrit siddhi`, `abujh`, `akshaya|akshay`, `vasant panchami`, `kharmas|malamasa|dhanurmasa`, `chaturmas|chaturmasya|devshayani|prabodhini`, `vashya`. `vishti|bhadra` in Raman *AfB* match only Poorvabhadra/Uttarabhadra (L10465-10494), not the karana. `rahu kal` has one hit in ten files (Raman 1948 L7318). `eclipse`: 0 in Raman *AfB*; Johari only planetary-node prose (L2319, L4320, L5189); Rao *Lessons* only chart-reading (e.g. L444, L4988, L9052-9061). No book gives a ±1-day eclipse window: UNSOURCED across all ten.

Two positive notes. Rao *Lessons* L1139-1150 describes Adhika masa (two Sun-Moon conjunctions in one rasi; Nija/Adhika), the same rule as Rao textbook L741-751. Raman 1948 L3020-3175 states Yoni Kuta (4 units; same-class yoni best, inimical pairs avoided), consistent with `matching.md` "vv.25-26 — Yoni"; it does not settle the 36-point weights.

**Absent from every held book, for #1024's relabel ("almanac convention"):** Dagdha, Choghadiya, Sarvartha Siddhi table, Ravi Yoga (muhurta sense), Abujha days, Kharmas as a Sun-sign block, the ±1-day eclipse window, the Abhijit/Rahu/Bhadra precedence. A zero proves the term absent, not the concept.
