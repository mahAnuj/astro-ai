# /prioritise report, 2026-12-27. Verified against origin/main = b5d25974 (production serves d79b8e81)

Produced by project-manager, read-only. Dispatching session closes the stale list after re-checking each item.

## Inputs and environment gaps
- Cache used: `measurements/prioritise/latest.md` (2026-12-20, 10c99c0c) is newer than `BACKLOG.md` (2026-08-25, 36 issues). Neither gave a verdict without re-checking.
- 128 open issues, 24 parked, 104 active (`gh issue list --limit 400`).
- In flight: PR #2301 (`partial/2048-gita-jayanti`, qa-pass, QA round 21:06Z); #2196 draft; #2136 and #2109 qa-fail routed to chief; #2032 conflicting, old.
- Production reachable: `/health` build_sha d79b8e816ab2… (Vivah Panchami slice). main is 173 commits past the last scan.
- `data/` absent (`fetch_corpus.py` 0/10): no astrological verification done; every astrological point is "not source-checked".
- `validate_issue.py` returned NO-REPRO on every growth issue (shell/jq repros). Premises established per #281 by production curl, `uv run` repros, `detect_stalls.py` / `detect_ops_regressions.py`, `measurements/*.json`, git ancestry.
- Provenance: `resolve_provenance.py` printed trusted for the growth issues; not run on #2302, #2294 (both filed by the repo's own bot).
- `/tmp/measure/report.md` (analyst 2026-12-27) read and ranked against. `chief-guidance.md` is dated 2026-12-22 (stale); PM row followed.

## 60/40 split (growth_split.py)
- Today growth 1 / other 0 / exempt 0. Week W53 1/0/0. Month 141 growth, 172 other, 19 exempt, share 0.45. `must_pick_growth` true, `growth_met` false.
- Weekly goals W53 empty (chief posts Sunday). Monthly m1-m4, quarterly q1-q3 exist; `objective_top5` 1 of 10.
- No exempt issue: no severity:blocker, no live-harm [OPS] priority:high.
- Supply finding for seo-growth and chief: after #2048's last slice there is no eligible growth issue the loop can build.

## Queue (5 items; growth first)
Not queued, in flight: PR #2301 (slice 40, qa-pass, QA round running). A cycle adopts it; no new slice beside it (slice 39/40 mutation anchors collided on the same registry file).

1. **#2048 final slice: `dattatreya-jayanti`** (growth, /feature, `issue/2048-…`, `closes #2048`). Start only after #2301 merges. Repro prints 2 at b5d25974. Date 2027-12-13, so impressions unlikely this season; ends the lane that took 22 of 41 build runs on 12-24 and 49 comments in 7 days (#1351). Small. Needs a date source in a comment, astro-auditor on rite sentence, prove_rows. Tokens 0.
2. **#2302 detect_stalls re-wakes chief for a PR it already ruled on** (other, /bug, small). `detect_stalls.py` prints "PR #2136: chief already ruled at this head" then `OBLIGED_ACTIONS=1`, plus a fresh `human-owned-stall` for #2109 whose ruling began `blocked-on-owner:`. Only buildable lever on RED #1351. Evidence Block FAILs (6 problems); retrofit before building: repro `uv run python scripts/detect_stalls.py | grep -E "chief already ruled|OBLIGED_ACTIONS"` expect `OBLIGED_ACTIONS=0` (today 1); metric; corpus n/a; tokens 0; gsc n/a. Needs `tests/test_stall_chief_ruled_at_head.py` + `scripts/mutations/` row + prove_rows. Do not widen agent powers.
3. **#2294 + #2088 items 1 and 3: festival QA follow-up bundle** (other, /bug, small, priority:low). `festival_registry.py:1326/:1332` and live `/learn/kalabhairav-jayanti-2027/` carry "a fierce form of Shiva"; QA found 0 Bhairava hits in `knowledge/*.md`. Reword to name the day only, or source it. Same file as #1: build after #2301 merges, never as a parallel PR. Retrofit repro: `grep -c -i bhairav src/astro_ai/knowledge/*.md` expect 0 today, 0 occurrences of the sentence after. Needs astro-auditor.
4. **#2044 split into buildable sub-issues** (filing step, product-manager or /discover, no build). Owner-filed security umbrella, still needs-evidence. Buildable: rate limit on `/subscribe` and `/feedback` (none found by grep); origin check + once-a-day guard on admin POSTs; server-side Ask budget. Excluded: double opt-in (act #4/#5), workflow items (act #1).
5. **#2126 relay forgery gap** (security, priority:medium). A PR's own tests run with the QA round's token and `QA_VERDICT_LOG`, so a hostile PR can forge a `QA: PASS` the relay re-posts as the publisher App. Not exercised end to end. Named sites are workflow files (act #1). Route to chief; at most a `scripts/relay_qa_pass.py` identity check after an architect design.

Probed and not queued: #267, #124, #1922, #2074, #1979 residue, #1636, #1714, #1834, #2103.

## Stale list: proposed closures (nothing closed by the agent)
Commands run at origin/main b5d25974; production d79b8e81.

| # | Kind | Evidence |
|---|---|---|
| #2193 | already fixed | `grep -c "no general answer" src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html` → 0; production curl of `/learn/7th-lord-placement-marriage-guide/` also 0, `Your 7th lord by Ascendant` 1. |
| #1783 | already fixed | `grep -c -i arghya templates/learn/makar-sankranti-2027.html` → 0; registry row no longer says "offer arghya … at sunrise". PR #1817 merge 51ec5c45 is an ancestor of live d79b8e81. `refs #1783`, so close-on-evidence will not close it. |
| #1517 | already fixed | `qa-on-green.yml` lines 66-74 key concurrency per branch and path; comment cites #1290 and #1517. File read, not a run. |
| #2103 | already fixed | PR #2108 (516ff95f, ancestor of live) shipped Moon per-house line and §2A-quinquies; no-promise clause on main at `llm.py` ~1146-1150. qa-fail/qa:independent labels stale (only QA clears). |
| #212 | overtaken | Daily budget moved off Groq: `gh run list --workflow=rashifal-generate.yml --limit 12` success every run 12-18 to 12-27; `llm-usage.json` rashifal 25 calls 100% hit. |
| #1920 | already fixed | `/rashifal/2027` 200, 12 per-sign sections, FAQPage, links to/from gochar-2027, home link, in sitemap. PRs ca0c06cc (#1925), 126750dc (#2253) ancestors of live. Caveat: hub moved from `/learn/rashifal-2027*` (now 301); analyst should score `/rashifal/2027` and `/hi/rashifal/2027`. AC5 indexing is an owner act. |
| #1978 | already fixed | Production `/rashifal/2027` life-area words present; `/hi/rashifal/2027` 200 with FAQPage. PRs #2016 #2023 #2061 #2072 #2022 ancestors of live. Hindi review on #2079/#2007. Not source-checked. |
| #1714 | already fixed (buildable part) | PR #1716 (285ee9b7) ancestor of live; in-body `/muhurat` and `/dasha` links present. Remaining AC1 is Search Console owner act: close once the single owner-act issue exists. |
| #1791 | diagnosed, nothing to build | 12-11 diagnosis found removed wording not the cause; chief says stop naming it. Not re-measured. |
| #2019 | overtaken (item 1) | Sitemap lines pointed at `/learn/rashifal-2027/` now 301; sitemap lists `/rashifal/2027`. Items 2-3 not re-probed. |
| #2270 | does not reproduce | `detect_stalls.py` prints "(draft #2196: owning issue #2173 is CLOSED -- overtaken, not stalled; close the PR)"; no `draft-never-readied`/`steward-ineffective` row. |
| #697 #925 #1781 #1219 | does not reproduce [OPS] | `detect_ops_regressions.py --json` prints only `outbox-noise`; last `ops-cleared`: #697 12-11, #925 12-19, #1781 12-12, #1219 11-18; >7 days quiet. |
| #807 #847 #936 #949 #1347 #1363 | [OPS] <7 days quiet | Same detector output; auto-close 12-31 to 01-03. Optional. |
| PR #2032, draft #2196 | overtaken PRs | `detect_stalls.py`: owning issues #2030 / #2173 CLOSED. |
| #1490 #1843 #2012 | already closed today | Closed by finished-work check at 4e244eaf. |

## Blocked
- #1636 #1714 #1920: owner Search Console "Request indexing". Not indexed: `/rashifal/2027`, `/hi/rashifal/2027`, `/muhurat`, `/dasha`, `/panchang`, `/learn/griha-pravesh-muhurat-2026-2027/`, `ganesh-chaturthi-2027`, `krishna-janmashtami-2027`, `kartika-purnima-2027`. File ONE owner-act sub-issue (style of #2287).
- #2228 privacy severity:high: GA4 popstate and owner console redaction (#2287). Nothing buildable.
- #1351 RED: noisy posters are workflow steps (act #1); #2302 removes the chief-wake share. Owner act: reroute the two agent-merge posters through `outbox.py`.
- #2126 #2117 #2062 #403: workflow edits (act #1); #2117 looks overtaken (agent-measure.yml ~516-528) but wait for the 12-28 audit run.
- #402 #741: owner relax AC4 or accept #706/#758 as delivered.
- #2109 and other qa-fail PRs: chief's (eval_prompts.py under `.github/workflows/`; #2136 `data/` premise).
- #1834 owner GA4 dimensions. #2007 #2079 native Hindi reader. #1105 owner (lifecycle rule, privacy wording, product).
- #1979 residue: og:image art, homepage FAQPage owner call, remaining title edits on ranking pages (4 of 4 MISSed). File two sub-issues so #1979 can close.
- #1029 #1028 #751 #777 #178 #175 #201 #150 #151: `data/` absent or source decision.
- #1659 #1687 #1352 #1304 #568 #1467 #1468 #2045 #1288 #1505 #1587: workflow/gcloud/chief ruling (#1587 asks for a relaxation `verify_no_relaxation.py` reds).

## Explicitly not recommended
- #267 6-20 band slices: every band page with a named query gap already has a slice; 13 slices of 12-25/26 unmeasured, score 2027-01-25; title/meta edits 8 MISS.
- #124 more Hindi pages: no queries without a page; would cannibalise `/hi/rashifal`.
- #1922, #2074: no changeable lever / re-read 12-29. #1834 owner. #1636/#1714 only owner acts.
- #1107 #1133 #1461 #335 #1256 #1254; redesign epic #233/#242-#251; parked proposals; #1190 and always-on spikes.
- A `/hi/rashifal` ranking issue by title alone: file after recrawl of the 12-24 12-reading ship.

## Deltas
- BACKLOG.md (2026-08-25) read for no verdict. 143 open in latest.md → 128 open (104 active). #1490 #1843 #2012 closed today; #1861 #1437 #1448 #1534 #953 #1432 #1076 #1469 closed since 12-20.
- Changed since 12-20: #1920/#1978 → propose-close; #1979 item 2 shipped; #2270 → does-not-reproduce; #2048 replaced #1749; #2228 gained #2286/#2287; #1636 gained #2279.
- New: #2294 #2302 #2270 #2287 #2263 #2193 #2155 #2126 #2117 #2088 #2074 #2079 #2103.
- Carried unchecked: every em-dash row.

## Open-issue index (checked@ = b5d25974 only if verified this pass, else —)
| # | Short title | State | checked@ |
|---|---|---|---|
| 2048 | festival pages, last 2 rows | queue 1 (after #2301) | b5d25974 |
| 2302 | detect_stalls re-wakes chief | queue 2 | b5d25974 |
| 2294 | Kalabhairav "fierce form" unsourced | queue 3 | b5d25974 |
| 2088 | QA follow-up PR #2083 | queue 3 bundle | — |
| 2044 | security umbrella | queue 4 | b5d25974 |
| 2126 | relay PASS forgery | queue 5 (chief) | b5d25974 |
| 2193 | 7th-lord self-contradiction | propose close | b5d25974 |
| 1783 | festival copy QA follow-up | propose close | b5d25974 |
| 1517 | qa-on-green group | propose close | b5d25974 |
| 2103 | Moon per-house daily | propose close | b5d25974 |
| 212 | rashifal prompt growth | propose close (overtaken) | b5d25974 |
| 1920 | Rashifal 2027 hub | propose close | b5d25974 |
| 1978 | Rashifal 2027 life areas | propose close | b5d25974 |
| 1714 | /muhurat /dasha indexing | propose close (after owner-act issue) | b5d25974 |
| 1791 | rahu-ketu impressions | propose close | — |
| 2019 | QA follow-up PR #2016 | propose close (overtaken) | b5d25974 |
| 2270 | superseded draft re-fires | propose close | b5d25974 |
| 697 925 1781 1219 | [OPS] cleared >7d | propose close | b5d25974 |
| 807 847 936 949 1347 1363 | [OPS] cleared <7d | auto-close by 01-03 | b5d25974 |
| 1351 | [OPS] comment noise (RED) | blocked (act #1) | b5d25974 |
| 1979 | seo rank audit | blocked, split | b5d25974 |
| 1636 | indexing 2027 pages | blocked (owner act) | b5d25974 |
| 267 | 6-20 band | not recommended | b5d25974 |
| 124 | Hindi URLs | not recommended | b5d25974 |
| 1922 | gochar-2026 CTR | not recommended | — |
| 2074 | impressions fall | not recommended (re-read 12-29) | b5d25974 |
| 1834 | GA4 custom dimensions | blocked (owner) | — |
| 2228 2287 | /ask q= in GA4; owner console | blocked (owner act) | — |
| 2117 2062 403 | workflow edits | blocked | — |
| 402 741 740 | ask grounding | blocked (owner) | — |
| 2007 2079 | Hindi native review | blocked | — |
| 2045 | agent-gate on PRs | blocked | — |
| 1105 | privacy deletion | blocked | — |
| 1246 | weekly goals | live (W53 empty) | — |
| 1555 1491 1133 1107 | delivered per chief | carried | — |
| 1288 1505 1518 1587 1807 | QA follow-ups | blocked/carried | — |
| 1255 1207 | qa-pass | leave to close-on-evidence | — |
| 2155 2263 | QA follow-ups | carried | — |
| 1029 1028 751 777 773 581 914 175 178 201 150 151 | astrology correctness | blocked (`data/`) | — |
| 1030 | corpus fetch | carried | — |
| 1254 1256 1467 1468 | tokens | blocked | — |
| 335 340 351 365 444 453 456 459 502 567 568 634 641 648 664 700 911 918 | loop/infra chores | carried | — |
| 1304 1352 1659 | workflow/gcloud | blocked | — |
| 185 198 203 263 282 | design/infra proposals | carried | — |
| 1190 | credential proxy spike | not recommended | — |

## Scan-history row
| 2026-12-27 | origin/main b5d25974, live d79b8e81 | 104 active of 128 open | 1 eligible growth issue (#2048 final slice, after #2301), 2 other buildable (#2302 after retrofit, #2294 bundle) | 17 propose-close, 9 [OPS] | split 1/0 today, month 0.45, must_pick_growth true; `data/` absent (0/10) |

## Could not determine
- Whether #2301 will merge. Whether the 12-24 impression jump / `/hi/rashifal` ranking is durable. Whether the 12-28 `/ask` audit now runs Bash (#2117). Any astrological claim (`data/` absent). Exit codes of `resolve_provenance.py`. Delivery of #1555 #1491 #1107 #1133 #1255 #1207 #1807 #1518 (carried).
