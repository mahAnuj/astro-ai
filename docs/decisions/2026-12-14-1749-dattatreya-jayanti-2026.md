# /learn/dattatreya-jayanti-2026 states one date, a source, a Purnima window in words with no clock time, and says that no New Delhi sunrise falls inside the Purnima so the date is Drik Panchang's and not this site's; it asserts no story, rite, deity detail or hour

- **Date:** 2026-12-14
- **PR / issue:** #1749 (refs, never closes)
- **corpus:** Purnima = the 15th tithi, Full Moon, Rao Table 3 (`knowledge/vedic_reference.md` L2143; no lord printed); Shukla tithis 1-15 (L2118-2121); a tithi is a period in which the Moon-Sun longitude difference changes by exactly 12 degrees, section 29.1 (L2106-2112); the day a tithi belongs to is the day it is running at sunrise, and a tithi can span two civil days, section 29.6 (L2374-2389); dates differ in different places (L2395-2396); amanta against purnimanta (L2406-2419). Dattatreya Jayanti as a festival, Margashirsha as its month, and every rite are [UNSOURCED]: absent from `knowledge/*.md`. `data/` was absent on the audit runner and on this one, so every absence is against `knowledge/*.md` only.

## Why, measured

`festival_registry` carries `dattatreya-jayanti` with `dates[2026] = 2026-12-23` and `rule = "Margashirsha Purnima"`, and
`templates/learn/` had no page for it. Slice 15 of #1749, after Gita Jayanti (slice 14).

**Cost.** 0 LLM tokens per call and per day (`llm_summary=""`, static template, the claims test renders it with the
storage and LLM entry points patched to raise). 0 GCS operations, nothing paid.

**The auditor's ruling (astro-auditor, 2026-12-14, binding, CLEAR-WITH-DISCLOSURE).** `chart._tithi_at`, New Delhi,
Lahiri, reproduced to the second by the architect: the Purnima (Shukla index 14) begins Wednesday 2026-12-23 10:47:38
IST and ends Thursday 2026-12-24 06:58:17 IST. The tithi at sunrise on Tuesday / Wednesday / Thursday is 12 / 13 / 15
(Wednesday 07:10:13, Thursday 07:10:41): no sunrise falls inside the Purnima, and it ends 12m24s (743.7 s) before
Thursday's sunrise. At Dibrugarh (27.4728, 94.9120) Thursday's sunrise is about 05:57 and the Purnima is running, so
S5 is a place fact, pinned in the test; the page prints no city. Sentences S1-S6 are the auditor's, verbatim, each
exactly once. S4 (no sunrise inside this Purnima, so the sunrise rule does not place the day, and 23 December is Drik
Panchang's date, not one this site derives) and S5 (the sunrise that picks the day is local; where it falls inside the
Purnima the rule itself gives Thursday; this page is for New Delhi) carry the page. Forbidden: the story, avatar,
Trimurti, the deity's form, Atri, Anasuya, guru and Jupiter claims, the meaning of Jayanti, any rite, pradosh, sunset,
dusk, evening-as-rule, a begin-day or gap convention, kshaya, vriddhi, madhyahna, "most of Wednesday", "every almanac
agrees", clock times and durations, any December date but 23, any year but 2026, Gita Jayanti and neighbouring
festivals, Agrahayana and Pausha, a city list. The page never says the sunrise rule picks Wednesday or Thursday for
Delhi and never says this site computes 23 December.

**Deviations from the plan, stated.** (1) The page writes the apostrophe in S3-S6 as `&rsquo;`, house style; the test
pins the sentences with the typographic apostrophe. (2) The reused "Sunrise in YOUR city" tip loses "and sunset", because
`sunset` is on this page's ban list and the tip is not an auditor sentence to exempt. (3) The ban list `DJ_BAN` is written
fresh and is NOT a copy of the slice 6-14 lists, which ban words this ruling needs ("full moon" in S2, and
"agree", "east", "region", "becomes", "sleep", which other festivals' lists carry); it is the auditor's FORBIDDEN list class by class, never
loosened, and the one exemption is the exact name `Dattatreya Jayanti`, removed by a COUNTED strip (one mention in S1).

**Not asserted, recorded.** `lunar_dates.shukla_tithi_date(2026, "Margashirsha", 15)` returns 2026-12-23 through a gap
convention this site has no source for; the page and its test do not assert it. `tests/test_festival_independent_tithi.py`
pins the registry row's `pradosh` window; the page does not restate it. The `/festivals` card's "pradosh, Purnima
prevailing" is attributed to the almanac and not restated here. `templates/learn/jupiter-remedies.html` L111 ("Dattatreya
classical guru-deity, Trimurti, Gurudev Datta mantra") is UNSOURCED against `knowledge/*.md`; it is out of scope here and
belongs to a separate issue.

**Year-blind `/festivals` shadow.** `learn_article_for` matches by slug prefix only, so after 2026-12-23 the card shows
the 2027 date (2027-12-13) and still links this 2026 page. Both halves are pinned (`test_dj_the_festivals_card_links_here_...`); the shared helper is untouched.

**Links.** Outbound exactly `/festivals` and `/panchang`. Inbound: one dateless sentence on `diwali-muhurat-2026`
(`gita-jayanti-2026` was rejected as host: its claims test bans "dattatreya"). `tests/test_learn_inbound_links.py` counts
93; the og card carries `article_count` 93. Hero: fifteen dots, the fifteenth larger and gold, no text or figure.

**Rejected.** Printing a clock time or a duration (the auditor forbids both); naming a city for S5 (a list invites
omissions); asserting the gap-convention helper; copying the registry row's copy (it names the deity and a pradosh
window).

**Could not verify.** Drik Panchang was NOT re-read on 2026-12-14 (404; neither the auditor nor the architect could). The
date rests on the 2026-11-21 registry reading, the ephemeris and `tests/festival_dates_expected.json`. `data/` absent.

## Evidence Block
- **corpus:** knowledge/vedic_reference.md L2106-2112 (12 degrees), L2118-2121 (paksha), L2143 (Table 3, Purnima the 15th tithi), L2374-2389 (sunrise rule), L2395-2396, L2406-2419 (amanta/purnimanta). Dattatreya Jayanti, Margashirsha as its month, every rite: [UNSOURCED], data/ absent.
- **tokens:** 0 measured. llm_summary="" keeps the slug out of chart.topic_summaries_for_chart; static template; no LLM call is touched.
- **repro:** `uv run pytest tests/test_dattatreya_jayanti_2026_claims.py -q` -> 11 passed; chart._tithi_at bisection: Purnima Wed 10:47:38 -> Thu 06:58:17 IST, sunrises Tue/Wed/Thu tithi 12/13/15.
- **thesis:** a reader searching "Dattatreya Jayanti 2026" gets one date, its source, an honest statement that no New Delhi sunrise falls inside the Purnima, and nothing the corpus lacks.
- **metric:** 1 of 1 festival pages added (93 articles, was 92); 0 clock times, 0 December dates other than 23.
