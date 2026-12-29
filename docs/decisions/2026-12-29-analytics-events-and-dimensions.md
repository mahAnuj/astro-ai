# The steps before a completion are counted, and GA4 can split every event we send

- **Date:** 2026-12-29
- **PR / issue:** this PR; answers #1834

## Why, measured

The owner, 2026-12-29: *"we need to make sure we have proper events getting fired from the code and corresponding
variables created in analytics"*.

`measurements/ga4-events.json`, 2026-11-29 to 12-26: 20 event names arrive, and GA4 could report on two of their
parameters (`from_path`, `to_path`). So `tool_submitted` 234 could not say which tool. And the site sent nothing for a
step that did not finish: `subscribe_completed` 1 could not be told from "nobody saw the box", a form half filled in and
left was invisible, and a refused kundli form sent no error at all.

## In GA4 (property 543505751), registered 2026-12-29

Figures split from that day on; GA4 never fills a dimension backwards, and an earlier event reads `(not set)`.

| Name | Scope | Parameter | On |
|---|---|---|---|
| `from_path`, `to_path` | event | same | since 2026-11-08: `cta_click`, sign-up and sign-in events |
| `tool` | event | `tool` | `tool_started`, `tool_submitted`, `tool_error` |
| `kind` | event | `kind` | `tool_error`, `subscribe_failed`, `signin_failed`, `numerology_completed` |
| `event_type`, `mode` | event | same | `muhurat_searched` |
| `check` | event | `check` | `dosha_check_completed` |
| `lang` | event | `lang` | completions, `subscribe_completed` (the email's language) |
| `to_lang` | event | `to_lang` | `language_switched` |
| `trigger` | event | `trigger` | the four `subscribe_*` events |
| `feedback_type` | event | `type` | `feedback_sent` |
| `site_lang` | user | `lang` | every event: the language the site is read in |
| `has_chart` | user | `has_chart` | every event: a saved kundli, yes or no |
| `valid_count`, `days` | metric | same | `muhurat_searched` |

`method` and `content_type` (`share`, `login`) are GA4's own dimensions and need nothing.

**Never register these**, though the code sends the first four: `category` (the topic of a question, health among them;
`measurements/ask-audit.json` has the counts without a visitor beside them), `mahadasha` / `antardasha`, `score_band` and
`age_bucket` (all worked out from birth details), and GA4's own `search_term` (what someone typed).

## In the code

| Event | Sent when | Question it answers |
|---|---|---|
| `subscribe_shown` `{trigger, from_path}` | the sign-up box opens | do readers see the offer, and where |
| `subscribe_dismissed` `{trigger, from_path}` | it is closed without signing up | seen and turned down, or never seen |
| `subscribe_failed` `{trigger, from_path, kind}` | the sign-up is refused or the connection is lost | do we lose people who said yes |
| `signin_shown` `{from_path}`, `signin_failed` `{kind}` | the same for Google sign-in | 0 sign-ins since 2026-12-17: not offered, or not wanted |
| `tool_started` `{tool}` | first edit of a tool's form | started minus submitted is who gave up |
| `tool_error` `{tool: kundli}` | `validation`, `limit` (saved charts are full), `reading` (chart made, text failed) | the biggest tool had no failure count |
| `tool_error` `{tool: ask, kind: quota}` | also on a visit with no free question left | how many want more than the free limit |

`subscribe_completed` gains `trigger`. `trigger` is `auto` (the visit counter), `story` (the end of a 2027 story) or
`button`. **Shown minus completed minus dismissed** is people who left with the box open.

- **Every value comes from a fixed list and is checked in `analytics.js`**, not at the call. An address, a server message or
  a typed place has no way through. A shared chart's address is sent as `/r/`, in every path and in `page_location`.
- **A form sent exactly as it was served has no start**, so for a prefilled form `tool_submitted` can exceed `tool_started`.
- **Not counted, on purpose:** changing the city on `/panchang` (not a tool, #1226), which field stopped someone (a field
  name beside a visitor says what they would not give), and leaving a page (GA4's session figures say it).

The privacy page already covers this ("page views, feature clicks, aggregate patterns"); no wording changes.

## The daily report, and what the loop learns from it

The owner, the same day: *"also ensure that the information from new events is also used to learn and fix things"*.

- `scripts/fetch_ga4.py --journeys` asks for the new events and one split per dimension above.
- **`scripts/fetch_ga4.py --funnels`** gives the steps instead of raw counts, for `measurements/ga4-funnels.json`: per tool
  started, submitted, completed, with its errors by kind; the sign-up and sign-in boxes shown, done, closed, failed; each by
  site language, and the boxes by what opened them and on which page. The job that runs it daily and the rules that read it
  come with the loop's own change.
- **It counts sessions, and only from 2026-12-30**, the first whole day after the deploy. A day before that, or a dimension GA4
  does not know, is `null`: not measured, never zero.

## Tokens

0. No model call and no new request to our own server.
