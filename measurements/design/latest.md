# Design audit — shubhagya.com — 2026-12-04

Audited live, not the templates. Production `/health` reports `build_sha 461c4cc`, which is the current `main` HEAD. Screenshots came from headless Chromium at 375 px wide.

**Chief guidance.** The design row of `measurements/sync/chief-guidance.md` reads "on-objective / not due / None". It carries no instruction, so nothing conflicted and nothing was overridden.

**Does it work?** Yes. `/`, `/kundli`, `/matching` and `/numerology` return 200 in 0.6–0.7 s. `/learn` returns a 308 to `/learn/`, which returns 200. No 5xx, so there is no Engineering bug to route (#266 is not showing).

**Stale-stylesheet check (#253).** The page references `/static/css/app.css?v=47035029`, a content-hash version. The live file is byte-identical to `src/astro_ai/static/css/app.css` in the tree. It is served with `cache-control: public, max-age=31536000, immutable`. HTML is `no-store`. Returning visitors cannot be stuck on an old stylesheet while that holds.

**Result: 0 new issues filed, 1 evidence comment on an existing issue.** I found nothing I could back with a number. The labels `ui`, `skill:ui-fixer` and `design-proposal` did not appear in `gh label list` output, so I did not file for that reason as well.

**Limits of this audit.** I did not measure contrast ratios; `verify_contrast.py` is the gate for that. The 375 px view was captured at one viewport height only. Rival coverage is thin: astrosage.com/free/kundli.asp returned 404 and astro-seek.com returned 403, so nothing is claimed from those two. Only drikpanchang.com and the astrosage.com homepage were fetched.

## `/` (home)
- **Saw (375 px):**
  - The Rahu Kaal / Abhijit / Tithi strip sits at the top and the birth-details form sits above the H1.
  - The primary CTA is "Get my free Kundli instantly →", a dark button with good contrast.
  - The stats tiles are readable and the bottom tab bar is clear.
  - The Name field is autofocused and shows a focus ring.
- **Filed:** nothing new. The autofocus problem is #1269 (open, not fixed). I commented on it with the live evidence.
- **Rejected:**
  - A hero redesign. The home page ranks and I have no CTR or funnel number to beat. #244 warns against exactly this.
  - Reordering the form below the H1. Form-first looks deliberate, and #198 and #1269 already own that area.
  - The "78 explainers / Sidereal Lahiri" tiles as vanity. There is no metric to test them against.
- **Rival:** drikpanchang.com (https://www.drikpanchang.com/) leads with a full panchang summary (tithi, nakshatra, yoga, karana, festival) under a title, then tool grids. We already put a compact version of this in the top strip, so there is no gap to file.

## `/kundli`
- **Saw (375 px):** the H1 is followed by a four-field form (Name optional, date, time, place), a clear CTA and a helper line about birth-time accuracy.
  - Layout and spacing are clean.
  - The intro paragraph below the form is centered at body size across about 8 lines. Left-aligned would read slightly easier, but that is polish with no measurable effect.
- **Filed:** nothing.
- **Rejected:**
  - An "I don't know my birth time" control. The need is real: the helper text says "ask family", and the only fallback copy sits in `kundli_landing.html:146` (noon convention, unreliable ascendant). Adding a control would change what chart gets computed, which is a product and rule decision for Backend, Product and `astro-auditor`. It is not a UI fix. astrosage.com's homepage form (Name, Sex, Date, Time, Place, plus advanced settings) has no such control either, so there is no rival evidence that it matters. Worth `product-manager` considering if funnel data shows drop-off at the time field.
  - Centering-alignment polish, for lack of a metric.
- **Rival:** astrosage.com (https://www.astrosage.com/) puts a Name / Sex / Date / Time / Place form on the homepage, with place entry that requires at least 3 characters. We ask for one field fewer (no Sex). Our form is simpler and the "Advanced Settings" block is something we should not copy.

## `/matching`
- **Saw (375 px):** two stacked person blocks with a heart divider, a clear CTA, and an H1 with an "eight-fold, max 36" subtitle. The Name field is autofocused here too, and the keyboard would push the content up. Spacing is consistent. The form is long on a phone (8 fields), which is inherent to the task.
- **Filed:** nothing new. The autofocus is covered by #1269.
- **Rejected:** a collapsible "Person 2". It would add interaction cost and there is no drop-off number showing people abandon at Person 2.

## `/numerology`
- **Saw (375 px):**
  - The yellow "Numerology is a modern Western tradition, not classical Vedic Jyotish" note sits above the H1 and pushes the title and form down by about 150 px.
  - The form has two fields and a clear CTA.
  - The explainer card below is readable.
- **Filed:** nothing.
- **Rejected:** moving or shrinking the disclosure. It is the honesty note chief and the owner care about, and the page is not a measured problem. Moving it would need chief's agreement and a number.

## `/learn`
- **Saw (375 px):**
  - A dark hero, a search box, and nine category chips that wrap to 4 rows.
  - A single-column list of 78 cards, each with an SVG hero.
  - All 79 images use `loading="lazy"`. The page is 290 KB raw and 58 KB gzipped. Alt text is present on every image.
  - The images have no `width`/`height` attributes. I did not measure layout shift and the cards may reserve their own height, so I make no claim there.
- **Filed:** nothing.
- **Rejected:**
  - Making the chips a single horizontally scrolled row. It would save about 130 px before the first card, but it is a visible restructuring of a page that already ranks, and I have no CTR or scroll-depth number.
  - Adding `width`/`height` to images, because there is no CLS measurement behind it.

## Next time
The design lead needs one funnel number to file anything useful. The analyst's GA4 data on form-start rate per page, split by mobile, would let the autofocus test in #1269 and any `/kundli` time-field test be sized properly.
