# No Kaal Sarp surface claims more absence or association than vedic_reference.md records

- **Date:** 2026-11-28
- **PR / issue:** #1522 (follow-up to #1514 and #1519)

## Why, measured

After #1514/#1519 reframed Kaal Sarp, the independent QA round and the auditor found copy that
still claimed more than `knowledge/vedic_reference.md` section 3.4 records. We hold Rao's
*Lessons on Vedic Astrology* and not BPHS, Brihat Jataka, Saravali, Phaladeepika or Jataka
Parijata, so the supportable statements are "we cannot say whether they name it" and "we cite no
source". Fixed in #1522:

- "The remedy industry ... is associated in popular accounts with Trimbakeshwar; we have not
  traced that to a book we hold" (article, remedies page, FAQ answer) asserted an association no
  held book records. Now: "We cite no source for any temple or ritual remedy sold around it,
  Trimbakeshwar included."
- "We hold no source for the removal pujas" (caveat EN and HI, `vedic_reference.md` 3.3 and 8.1)
  became "We cite no source for ...", a statement about our citations, not about the corpus.
- The `vedic_reference.md` 3.3 line "it does NOT guarantee misfortune" and the article's "never a
  guaranteed misfortune" were unsourced negatives. Now labelled as the site's own view (no held
  book says it), and phrased as what we do not treat it as.
- "post-classical" and "modern schools" in the article's Partial Kaal Sarp section implied a
  dating we cannot source. Dropped.
- `/kaal-sarp-check`: the `<title>` and the 400-path meta description said
  "classical-source-checked" / "classical-source transparency" while the page says we hold none
  of the classical texts. The two meta descriptions are now one constant, and the POST result
  page description is 160 characters or fewer.
- The checker caveat (`ksy_caveat_body_2`, EN and HI) now says what the article says: Rao
  distinguishes the two node orders, Kala Sarpa and Kala Amrita. It gives no direction detail,
  because section 3.4 records the direction rule as not verified. "at Trimbakeshwar or elsewhere"
  is dropped from `ksy_caveat_body_3` (EN and HI) because 3.4 records no Trimbakeshwar link. This
  closes the item-1 residual from the QA FAIL at e5f8e96.

Rule: **no surface claims more absence than `vedic_reference.md` section 3.4 records.** Static
copy; 0 tokens per call and per day.

## Rejected

- **Restoring "Trimbakeshwar is a popular association, not an origin":** not recorded in
  `vedic_reference.md`, so it would be a new unsourced claim.
- **Extending `scripts/verify_seo_copy.py` with a POST fixture:** the result page needs a birth
  geocode and an ephemeris run; the behaviour suite already posts to it with a pinned fixture.
- **Rewording the title to win rank:** lesson #311 scored a title change on the Manglik page a
  MISS. The title edit here removes a claim; it is not an SEO move and promises no rank change.

## Not measured

The Manglik and Pitru dosha POST result pages (same `dosha_check_form.html` path) were not
audited for the same class of copy. That is a separate issue.

## Addendum 2026-11-29 (#1593)

- **The rule now also covers `kaal-sarp-dosh-remedies.html`.** The issue listed two "we hold no
  source" claims there; there are three (the "In short" callout, the paragraph under the first
  heading, and the sources paragraph near the foot). All three now read "we cite no source", and
  `test_kaal_sarp_unsourced_quotes.py` bans "hold no source that they cure it" and "hold no source
  for KSD remedies". The "we hold no source for what a fair price is" lines are untouched: they say
  we have no pricing source, not that a book is silent.
- **The Trimbakeshwar trigger rule is gone from `rahu-remedies`.** Both FAQ answers ("Which is the
  strongest remedy for Rahu?" and "Do I need to visit Trimbakeshwar for Kaal Sarp remedy?") and the
  body sentence under heading 6 asserted a rule for when Nagbali is needed (full Kaal Sarp + active
  Rahu Mahadasha + repeated life shocks, "classical tradition prescribes"). `vedic_reference.md`
  section 3.4 records no such rule; each now says we cite no source for one. Pinned by
  `test_rahu_remedies_trimbakeshwar_faq_states_no_trigger_rule`.
- **NOT changed here (to be filed separately):** the "classical" label on Rao's deity table and the
  Beej mantras, and the "for severe cases" Trimbakeshwar framing in both remedies pages' headings,
  summaries and `llm_summary`.

corpus: `knowledge/vedic_reference.md` section 3.4 records no remedy efficacy claim and no rule for when a
Trimbakeshwar Nagbali is needed; the copy now says we cite none.

Static copy; 0 tokens per call and per day.

## Addendum 2026-11-29 (#1599)

- **The "for severe cases" Trimbakeshwar framing is gone from the remedies pages.** The H2 on
  `rahu-remedies` ("for severe Kaal Sarp / heavy Rahu affliction") and on
  `kaal-sarp-dosh-remedies` ("for severe cases"), and the `summary` and `llm_summary` of both
  articles, stated when a Nagbali is needed directly above copy saying we cite no source for any
  such rule. Each now says we cite none.
- **The Gaya trigger rule is gone from `pitru-dosh-remedies`.** The "Do I need to go to Gaya?"
  FAQ opened "Only for serious Pitru Dosh" and closed "annual Pitru Paksha observance is often
  sufficient"; section 4 called Gaya "the classical prescription" and "the most complete Pitru
  Dosh remedy"; the intro, `summary` and `llm_summary` said "for serious cases". The corpus holds
  no Gaya fact (`grep -i gaya src/astro_ai/knowledge/*.md` finds nothing), and `vedic_reference.md`
  line 1298 says only that Pitru Dosh is "Mentioned in some classical compilations" and to "Cite
  cautiously". Same class, same fix.
- **Same class on `kaal-sarp-dosh-remedies`, beyond the issue's list:** "big remedy for full
  KSD", "Include tri-pindi shraddha if Pitru Dosh also present" and "Save the Trimbakeshwar
  pilgrimage for when you're certain" (template and FAQ). Pinned by
  `test_trigger_rules_for_trimbakeshwar_and_gaya_are_not_stated`, `test_gaya_faq_states_no_trigger_rule`
  and specific phrases in `_BANNED`. A bare "for severe cases" is not banned: `manglik-remedies`
  uses it for Kumbh Vivah, which that page labels folk-remedial.
- **NOT changed here (separate issues):** the "Pitru Dosh: 6 classical remedies" label, the
  "Classical signatures" FAQ, `kaal-sarp-dosh.html` "most powerful site", ketu-remedies "Visit Gaya
  at least once", and the ksd-remedies pullquote "Nagbali works because ...". The "fair price"
  lines (#1525, #1528) and each page's "adds travel" tail are untouched.

corpus: `knowledge/vedic_reference.md` sections 3.3 and 3.4 record no Trimbakeshwar trigger rule
and no Gaya fact. `data/` is absent from the runner, so this is a statement about what the
reference records, not a corpus absence.

Static copy; 0 tokens per call and per day. `llm_summary` feeds the natal prompt only when a
chart selects these topics; measured delta is in the PR.
