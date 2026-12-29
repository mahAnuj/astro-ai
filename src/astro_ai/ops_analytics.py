"""The Analytics tab's sub-tabs on /admin/ops (#1133 slices 7a, 7b): Overview, Impact, Cost & Usage.

PURE, and it READS NOTHING of its own: `build(ops, links, sub, lessons_doc, now=, claude_doc=,
llm_doc=)` takes the dict `ops_data.snapshot()` already assembled and, for the Impact sub-tab
only, the parsed `lessons.json` (for Cost & Usage, `claude_usage.json` and `llm-usage.json`) the
route fetched through `ops_data._fetch` (300 s in-process cache). So the tab adds 0 GitHub calls,
0 GCS ops and 0 LLM tokens beyond what `snapshot()` already spends. The
template gets a FULLY PRE-COMPUTED dict, every key present in every state, and does no
arithmetic (the `ops_failures` / `ops_trends` rule).

THE CONTEXT KEYS. `routes/admin.py` passes `analytics` (this dict, only on `?tab=analytics`, else
None) and `a_sub` (the validated sub-tab key, always) to `admin_ops.html`. Shape:
  sub        "overview" | "impact" | "cost"   (SUBS; an unknown `?sub=` is the default)
  sub_links  [{key, label, href, current}]    one per sub-tab, carrying the window or picked day
  organic    None unless sub == "overview", else
             {state ok|unavailable, reason,
              headline  `ops_trends._organic` (the Overview Key metrics row) plus `as_of`,
              series    `ops_data._series` over the clicks rows, or {"ok": False},
              series_text, gap_days, table[{date, clicks}]}
  impact     None unless sub == "impact", else
             {state ok|unavailable, reason, window{days, label, as_of}, n, n_text,
              counts[{key, label, n}], rows[{number, issue_url, verdict, verdict_label, headline,
              at_ist, href}], shown, more, caption, other_note, confidence{state, text}, source}
  cost       None unless sub == "cost", else {quota, llm} (slice 7b; the two fail independently)
               quota  {state, reason, source, used_text, left_text, five_text, resets_text,
                       status, peak_text, rejected_text, alert, alert_text, age_text,
                       readings[{at_ist, workflow, five_text, seven_text, status}],
                       readings_more, readings_note}
               llm    {state, reason, source, window_text, as_of, calls_text, hits_text,
                       hit_rate_text, tokens_in_text, tokens_out_text, tokens_note,
                       fallbacks_text, reasons[{reason, n}], reasons_more, errors_text,
                       routes[{route, calls, hit_text, tpc_text}], routes_more, caption}
The two panels on Cost & Usage ("Claude tokens per shipped fix" and "Cost") are still drawn from
`ops` as before. CLAUDE PLAN QUOTA takes its headline numbers from `ops["claude"]` (the Overview
strip's own `_claude_view`), so the two cannot disagree; the file's `readings` add the history.
APP LLM USAGE is the committed roll-up `measurements/llm-usage.json`, a DIFFERENT source from
Monitoring's live Token budget panel: nothing is summed across the two. In that file null means
unknown, never 0: `rashifal` has 28 calls and null tokens, and only the measured calls carry
tokens, so the token totals say "summed over N of M calls". The hit rate is computed here from the
counts, and only when they are consistent (calls > 0, hits <= calls). `peak_day*` is not used.

ONE DEFINITION OF "ORGANIC". The headline IS `ops_trends._organic(ops, links)`, imported and not
recomputed, so this tab and Overview's Key metrics row cannot disagree: GSC clicks over the 7
complete days ending at GSC's OWN newest row, against the 7 before. GA4 sessions carry no channel
dimension, so GA4 cannot be "organic" and no source toggle exists. The number and its delta
are 7 days against 7; the chart is the file's own span (newest MAX_SERIES_DAYS rows). Each span is
printed and no sentence compares the two.

A DAY WITH NO ROW IS NOT A ZERO. The chart joins across it and `gap_days` counts it, printed.
The headline and the chart degrade independently: a gap inside the 7-day window blanks the
number and leaves the line drawn from the rows that exist.

IMPACT. The rows of `lessons.json` `outcomes` are the analyst's latest verdict per issue inside
the file's own `window_days`. Counts are taken from the ROWS (the file's `outcome_counts` is a
second copy in the collector's raw words; a test pins it equal to the rows after the same fold
into OTHER). The vocabulary is closed and its order fixed (VERDICTS);
a word outside it counts as OTHER and is never shown as typed. **No percentage and no hit rate**:
PENDING and OTHER are neither a hit nor a miss, so no honest denominator exists. A verdict is a
judgement, not a measured effect: no string here asserts that an agent changed traffic (a test
bans the causal words). `lessons.json` carries no confidence field, so the panel says it is not
collected. MET and MET_QUALIFIED are collected as their own words but are not chips here, so they
read OTHER ("other wording", never a hit or a miss). A new chip is a product decision.

BOUNDS. Rows are sorted newest first and capped at MAX_ROWS BEFORE the per-row dicts are built,
so a 100,000-row file costs O(file) to read and O(cap) to return. The total stays the full count
and `more` says how many are not shown.

NULL IS NEVER ZERO. A file that is absent, not an object, or whose `outcomes` is not a list gives
`unavailable` with a reason naming the file and no count at all. A list with no valid rows is a
real empty (`ok`, n 0), a different state from unreadable.

HREF SAFETY. A row's comment link is the file's `url` only when it matches
`ops_cycle._COMMENT_URL` AND its issue number equals the row's number, else "" (the number still
prints, unlinked). The issue link is built from `GH_REPO` plus the integer. Every string from the
file is trimmed text for the template's autoescape, never markup.

NEVER RAISES. `build` ends in a last-resort try/except that returns the fully keyed blank dict;
`organic`, `impact` and the two `cost` views fail independently.
"""
from __future__ import annotations

import logging
import math
import re
from datetime import date
from urllib.parse import urlencode

from astro_ai.ops_activity import _issue_url, _text
from astro_ai.ops_cycle import _COMMENT_URL
from astro_ai.ops_data import APP_WINDOWS, CLAUDE_QUOTA_ALERT, DEFAULT_APP_DAYS, _ist, _series
from astro_ai.ops_failures import _window_label
from astro_ai.ops_trends import _daily, _int, _iso, _organic

log = logging.getLogger(__name__)

#: The one place the sub-tab keys, labels and order live (like `ops_tabs.TABS`).
SUBS: tuple[tuple[str, str], ...] = (
    ("overview", "Overview"),
    ("impact", "Impact"),
    ("cost", "Cost & Usage"),
)
DEFAULT_SUB = "overview"

#: The analyst's verdict words, in the order the chips print. Closed: anything else is OTHER.
VERDICTS: tuple[tuple[str, str], ...] = (
    ("HIT", "hit"),
    ("PARTIAL", "partial"),
    ("MISS", "miss"),
    ("INCONCLUSIVE", "inconclusive"),
    ("PENDING", "pending"),
    ("UNSCOREABLE", "unscoreable"),
    ("PROVISIONAL", "provisional"),
    ("OTHER", "other wording"),
)
_VERDICT_LABEL = dict(VERDICTS)

MAX_SERIES_DAYS = 90      # the newest rows the chart draws; the template draws no more
MAX_ROWS = 25             # verdict rows shown; the count is still every row
_HEADLINE_MAX = 160
_AT_KEY = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")

IMPACT_SOURCE = "measurements/lessons.json (outcomes)"
IMPACT_CAPTION = ("These are the analyst's own verdicts on issues, each linked to its comment. "
                  "A verdict is a judgement on one issue, not a measured effect, and nothing "
                  "here ties any agent to a change in traffic.")
OTHER_NOTE = ("other wording: the analyst's comment opened with a word this page does not "
              "recognise (for example a headline beginning MET). Read the comment; it is "
              "neither a hit nor a miss here.")
CONFIDENCE = {"state": "unavailable",
              "text": "Confidence level: not collected (lessons.json carries none)"}


def pick_sub(raw) -> str:
    """The sub-tab key for `?sub=`. Membership-tested, never echoed; anything else is the default."""
    return raw if isinstance(raw, str) and raw in dict(SUBS) else DEFAULT_SUB


def sub_links(sub, app_days, day) -> list[dict]:
    """The chip row: one link per sub-tab, carrying the window or the picked day.

    Takes values `snapshot()` already validated, and re-checks them anyway: a day must be an ISO
    date and a window one of APP_WINDOWS (a bool is not a window), so no raw query string reaches
    an href through here. A picked day wins over the window, as in `ops_tabs.tab_links`."""
    cur = pick_sub(sub)
    if isinstance(day, str) and _iso(day) is not None:
        extra = ("day", day)
    else:
        w = app_days if type(app_days) is int and app_days in APP_WINDOWS else DEFAULT_APP_DAYS
        extra = ("window", w)
    return [{"key": k, "label": lab,
             "href": "?" + urlencode([("tab", "analytics"), ("sub", k), extra]),
             "current": k == cur} for k, lab in SUBS]


# ------------------------------------------------------------------ Overview

def _organic_blank(reason: str) -> dict:
    # a real unavailable headline, so the template never meets None where it reads `headline`
    return {"state": "unavailable", "reason": reason,
            "headline": {**_organic({}, []), "as_of": "unavailable"},
            "series": {"ok": False}, "series_text": "", "gap_days": 0, "table": []}


def _days(n: int) -> str:
    return f"{n} calendar day" + ("" if n == 1 else "s")


def _organic_view(ops, links) -> dict:
    ops = ops if isinstance(ops, dict) else {}
    head = _organic(ops, links)
    tr = ops.get("traffic") if isinstance(ops, dict) else None
    counts, skipped = _daily(tr.get("gsc_rows") if isinstance(tr, dict) else None, "clicks")
    dropped = tr.get("gsc_dropped") if isinstance(tr, dict) else None
    if _int(dropped) is not None and dropped <= 10_000:
        skipped += dropped
    ordered = sorted(counts)
    total = len(ordered)
    ordered = ordered[-MAX_SERIES_DAYS:]
    rows = [{"date": d, "clicks": counts[d]} for d in ordered]
    series = _series(rows, "clicks") if rows else {"ok": False}
    gap = 0
    text = ""
    if rows:
        first, last = date.fromisoformat(ordered[0]), date.fromisoformat(ordered[-1])
        gap = (last - first).days + 1 - len(rows)
        text = f"{len(rows)} daily rows, {ordered[0]} to {ordered[-1]}, {_days(gap)} without a row"
        if gap:
            text += f"; the line joins across {_days(gap)} with no row, not plotted as 0"
        if total > len(rows):
            text += f"; newest {len(rows)} of {total} rows shown"
        if skipped:
            text += f"; {skipped} row(s) skipped"
    head = {**head, "as_of": f"newest row {ordered[-1]}" if ordered else "unavailable"}
    ok = head["state"] == "ok" or bool(series.get("ok"))
    return {"state": "ok" if ok else "unavailable",
            "reason": "" if ok else head["n_text"], "headline": head, "series": series,
            "series_text": text, "gap_days": gap, "table": rows}


# -------------------------------------------------------------------- Impact

def _impact_blank(reason: str) -> dict:
    return {"state": "unavailable", "reason": reason,
            "window": {"days": None, "label": "window unreadable", "as_of": "unavailable"},
            "n": None, "n_text": "unavailable", "counts": [], "rows": [], "shown": 0, "more": 0,
            "caption": IMPACT_CAPTION, "other_note": OTHER_NOTE, "confidence": dict(CONFIDENCE),
            "source": IMPACT_SOURCE}


def _row(o: dict) -> dict:
    n = o["number"]
    v = o["verdict"]
    m = _COMMENT_URL.fullmatch(o["url"]) if isinstance(o.get("url"), str) else None
    stamp = _ist(o["at"]) if isinstance(o.get("at"), str) else None
    return {"number": n, "issue_url": _issue_url(n), "verdict": v, "verdict_label": _VERDICT_LABEL[v],
            "headline": _text(o.get("headline"), _HEADLINE_MAX),
            # the number in the URL must be this row's, else the link points at another issue
            "href": o["url"] if m and int(m.group(1)) == n else "",
            "at_ist": stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else "no readable time"}


def _impact_view(lessons) -> dict:
    outs = lessons.get("outcomes") if isinstance(lessons, dict) else None
    if not isinstance(outs, list):
        return _impact_blank("lessons.json is absent or its outcomes list is unreadable; "
                             "that is not zero verdicts")
    seen: dict[int, dict] = {}
    dup: set[int] = set()
    skipped = 0
    for o in outs:
        n = o.get("number") if isinstance(o, dict) else None
        if not isinstance(n, int) or isinstance(n, bool) or n <= 0 \
                or not isinstance(o.get("verdict"), str):
            skipped += 1
            continue
        if n in seen:
            dup.add(n)
            continue
        seen[n] = o
    # A number that appears twice is dropped whole, like `ops_trends._daily` drops a date: the
    # copies may disagree and nothing says which is right.
    for n in dup:
        del seen[n]
    skipped += len(dup)
    valid = list(seen.values())
    tally = {k: 0 for k, _ in VERDICTS}
    for o in valid:
        tally[o["verdict"] if o["verdict"] in tally else "OTHER"] += 1
    # newest first; an ISO-Z string sorts as time, anything else sorts last
    valid.sort(key=lambda o: o["at"] if isinstance(o.get("at"), str)
               and _AT_KEY.fullmatch(o["at"]) else "", reverse=True)
    shown = [dict(o, verdict=o["verdict"] if o["verdict"] in tally else "OTHER")
             for o in valid[:MAX_ROWS]]
    rows = [_row(o) for o in shown]
    days = lessons.get("window_days")
    days = days if isinstance(days, int) and not isinstance(days, bool) and days > 0 else None
    label = _window_label(days) if days else "window unreadable"
    stamp = _ist(lessons.get("generated_at")) if isinstance(lessons.get("generated_at"), str) \
        else None
    n = len(valid)
    n_text = (f"{n} issue(s) with an analyst verdict, {label}" if days
              else f"{n} issue(s) with an analyst verdict (the file's window is unreadable)")
    if skipped:
        n_text += f"; {skipped} row(s) skipped"
    if not n:
        n_text = (f"no analyst verdicts in the {label}" if days
                  else "no analyst verdicts in the file") + (
                  f"; {skipped} row(s) skipped" if skipped else "")
    return {"state": "ok", "reason": "",
            "window": {"days": days, "label": label,
                       "as_of": stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else "unavailable"},
            "n": n, "n_text": n_text,
            "counts": [{"key": k, "label": lab, "n": tally[k]} for k, lab in VERDICTS],
            "rows": rows, "shown": len(rows), "more": n - len(rows),
            "caption": IMPACT_CAPTION, "other_note": OTHER_NOTE, "confidence": dict(CONFIDENCE),
            "source": IMPACT_SOURCE}


# ---------------------------------------------------------------- Cost & Usage

MAX_READINGS = 8          # quota readings listed, newest first
MAX_ROUTES = 20           # App LLM usage routes listed; the rest are "+N more"
MAX_REASONS = 5           # fallback reasons listed
QUOTA_SOURCE = "measurements/claude_usage.json"
LLM_SOURCE = "measurements/llm-usage.json"
NOT_REPORTED = "not reported"
NOT_AVAILABLE = "not available"
LLM_CAPTION = ("This is the committed roll-up in measurements/llm-usage.json, a different source "
               "from the live Token budget panel on the Monitoring tab; the two are not summed.")


def _count(v) -> int | None:
    """`v` when it is a real non-negative int. A bool, a float, a string or a negative is not."""
    return v if type(v) is int and v >= 0 else None


def _frac_text(v) -> str:
    """A 0..1 quota fraction as a percent, or "not reported". NaN and inf pass `json.loads`, and
    `round(nan * 100)` raises, so a non-finite number is refused first (a range test alone would
    let NaN through). Null is not 0."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return NOT_REPORTED
    if isinstance(v, float) and not math.isfinite(v):
        return NOT_REPORTED
    if v < 0 or v > 1.5:
        return NOT_REPORTED
    return f"{round(v * 100)}%"


def _pct_text(v) -> str:
    """A whole percent already computed by `_claude_view`; anything else is "not reported"."""
    return f"{v}%" if type(v) is int and 0 <= v <= 150 else NOT_REPORTED


def _quota_blank(reason: str) -> dict:
    return {"state": "unavailable", "reason": reason, "source": QUOTA_SOURCE,
            "used_text": NOT_REPORTED, "left_text": NOT_REPORTED, "five_text": NOT_REPORTED,
            "resets_text": NOT_REPORTED, "status": NOT_REPORTED, "peak_text": NOT_REPORTED,
            "rejected_text": NOT_REPORTED, "alert": False, "alert_text": "",
            "age_text": "age unknown", "readings": [], "readings_more": 0, "readings_note": ""}


def _reading(r: dict) -> dict:
    stamp = _ist(r["at"]) if isinstance(r.get("at"), str) else None
    return {"at_ist": stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else "no readable time",
            "workflow": _text(r.get("workflow"), 40) or "unnamed",
            "five_text": _frac_text(r.get("five_hour")), "seven_text": _frac_text(r.get("seven_day")),
            "status": _text(r.get("status"), 40) or NOT_REPORTED}


def _quota_view(claude, doc) -> dict:
    """Claude plan quota. The headline is `ops["claude"]` (`ops_data._claude_view`), never a second
    reading of the file; `doc` adds only the newest MAX_READINGS rows of `readings`."""
    if not isinstance(claude, dict):
        return _quota_blank(f"{QUOTA_SOURCE} is absent or its latest reading is unreadable; "
                            "that does not mean none of the quota is used")
    alert = claude.get("alert") is True
    at7, in7 = claude.get("seven_resets_at"), claude.get("seven_resets_in")
    resets = (f"in {_text(in7, 20)} ({_text(at7, 30)} IST)"
              if isinstance(in7, str) and isinstance(at7, str) else NOT_REPORTED)
    age = claude.get("age")
    rej = _count(claude.get("rejected_runs"))
    pct = round(CLAUDE_QUOTA_ALERT * 100)
    out = _quota_blank("")
    out.update({
        "state": "ok", "used_text": _pct_text(claude.get("seven_used_pct")),
        "left_text": _pct_text(claude.get("seven_left_pct")),
        "five_text": _pct_text(claude.get("five_used_pct")), "resets_text": resets,
        "status": _text(claude.get("status"), 40) or NOT_REPORTED,
        "peak_text": _pct_text(claude.get("peak_seven_pct")),
        "rejected_text": f"{rej} run(s) rejected at a limit" if rej is not None else NOT_REPORTED,
        "alert": alert,
        "alert_text": (f"At or above the {pct}% alert line for the weekly window: the plan can run "
                       "out before it resets." if alert else
                       f"Below the {pct}% alert line for the weekly window."),
        "age_text": _text(age.get("text"), 30) if isinstance(age, dict) else "age unknown"})
    rows = doc.get("readings") if isinstance(doc, dict) else None
    if not isinstance(rows, list):
        out["readings_note"] = f"The readings list in {QUOTA_SOURCE} could not be read."
        return out
    valid = [r for r in rows if isinstance(r, dict)]
    # newest first; an ISO-Z string sorts as time, anything else sorts last. Capped BEFORE the
    # per-row dicts are built, so a 100,000-row file costs O(file) to read and O(cap) to return.
    valid.sort(key=lambda r: r["at"] if isinstance(r.get("at"), str)
               and _AT_KEY.fullmatch(r["at"]) else "", reverse=True)
    out["readings"] = [_reading(r) for r in valid[:MAX_READINGS]]
    out["readings_more"] = len(valid) - len(out["readings"])
    if not valid:
        out["readings_note"] = f"{QUOTA_SOURCE} lists no readings."
    return out


def _llm_blank(reason: str) -> dict:
    return {"state": "unavailable", "reason": reason, "source": LLM_SOURCE,
            "window_text": "window unreadable", "as_of": "unavailable",
            "calls_text": NOT_AVAILABLE, "hits_text": NOT_AVAILABLE, "hit_rate_text": NOT_AVAILABLE,
            "tokens_in_text": "not measured", "tokens_out_text": "not measured", "tokens_note": "",
            "fallbacks_text": "unknown", "reasons": [], "reasons_more": 0,
            "errors_text": "unknown", "routes": [], "routes_more": 0, "caption": LLM_CAPTION}


def _rate(hits, calls) -> str:
    """Hit rate from the counts, only when they are consistent; else "not available". Floored, as
    the collector's own `int(hits / calls * 100)` is (cache.py), so 134 of 158 reads 84% here and
    in the file, not 85%."""
    if calls is None or hits is None or calls <= 0 or hits > calls:
        return NOT_AVAILABLE
    return f"{100 * hits // calls}%"


def _num(v, unknown: str) -> str:
    return f"{v:,}" if v is not None else unknown


def _llm_view(doc) -> dict:
    calls = _count(doc.get("total_calls")) if isinstance(doc, dict) else None
    if calls is None:
        return _llm_blank(f"{LLM_SOURCE} is absent or its call count is unreadable; "
                          "that does not mean no calls were made")
    hits = _count(doc.get("cache_hits"))
    days = _count(doc.get("days"))
    stamp = _ist(doc.get("generated_at")) if isinstance(doc.get("generated_at"), str) else None
    routes = doc.get("by_route")
    routes = [r for r in routes if isinstance(r, dict)] if isinstance(routes, list) else None
    note = ""
    if routes is not None:
        measured = sum(m for m in (_count(r.get("measured_calls")) for r in routes) if m is not None)
        note = (f"Tokens are summed over {measured:,} of {calls:,} calls; the rest were not measured."
                if measured <= calls else
                "Tokens cover only the measured calls; the measured count in the file is unreliable.")
    fb = _count(doc.get("fallbacks"))
    rs = doc.get("fallback_reasons")
    reasons = sorted(((_text(k, 60), n) for k, v in (rs.items() if isinstance(rs, dict) else ())
                      if isinstance(k, str) and (n := _count(v)) is not None),
                     key=lambda kv: (-kv[1], kv[0]))
    total5, rec = _count(doc.get("http_5xx_total")), _count(doc.get("http_5xx_days_recorded"))
    w = doc.get("http_5xx_window")
    w = w if isinstance(w, dict) else {}
    frm = w.get("from") if _iso(w.get("from")) else None
    to = w.get("to") if _iso(w.get("to")) else None
    span = f"{frm} to {to}" if frm and to else "window dates not stated"
    errors = (f"{_num(total5, 'unknown')} server errors (5xx) over "
              f"{_num(rec, 'an unknown number of')} recorded day(s), {span}")
    shown = sorted(routes or [], key=lambda r: -(_count(r.get("calls")) or 0))[:MAX_ROUTES]
    rows = []
    for r in shown:
        c, h, m = _count(r.get("calls")), _count(r.get("hits")), _count(r.get("measured_calls"))
        tpc = _count(r.get("tokens_per_call"))
        rate = _rate(h, c)
        rows.append({
            "route": _text(r.get("route"), 60) or "unnamed route",
            "calls": _num(c, NOT_AVAILABLE),
            "hit_text": (f"{h} of {c} ({rate})" if rate != NOT_AVAILABLE else NOT_AVAILABLE),
            "tpc_text": (f"{tpc:,} over {m:,} measured" if tpc is not None and m else "not measured")})
    return {"state": "ok", "reason": "", "source": LLM_SOURCE,
            "window_text": f"last {days} days" if days else "window unreadable",
            "as_of": stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else "unavailable",
            "calls_text": f"{calls:,}", "hits_text": _num(hits, NOT_AVAILABLE),
            "hit_rate_text": _rate(hits, calls),
            "tokens_in_text": _num(_count(doc.get("total_input_tokens")), "not measured"),
            "tokens_out_text": _num(_count(doc.get("total_output_tokens")), "not measured"),
            "tokens_note": note, "fallbacks_text": _num(fb, "unknown"),
            "reasons": [{"reason": k, "n": n} for k, n in reasons[:MAX_REASONS]],
            "reasons_more": max(len(reasons) - MAX_REASONS, 0), "errors_text": errors,
            "routes": rows, "routes_more": len(routes or []) - len(rows), "caption": LLM_CAPTION}


def _cost_blank(reason: str) -> dict:
    return {"quota": _quota_blank(reason), "llm": _llm_blank(reason)}


# --------------------------------------------------------------------- build

def _blank(sub: str = DEFAULT_SUB, reason: str = "the analytics view could not be computed") -> dict:
    sub = pick_sub(sub)
    return {"sub": sub, "sub_links": sub_links(sub, DEFAULT_APP_DAYS, ""),
            "organic": _organic_blank(reason) if sub == "overview" else None,
            "impact": _impact_blank(reason) if sub == "impact" else None,
            "cost": _cost_blank(reason) if sub == "cost" else None}


def build(ops, links, sub, lessons_doc, now=None, claude_doc=None, llm_doc=None) -> dict:
    """The Analytics tab's dict; never raises (see the module docstring). `links` is
    `ops_tabs.tab_links(...)`. `now` is accepted for the pattern's sake and unused: every figure
    is as of its own file."""
    try:
        sub = pick_sub(sub)
        app = ops.get("app") if isinstance(ops, dict) else None
        day = app.get("day") if isinstance(app, dict) else ""
        out = {"sub": sub,
               "sub_links": sub_links(sub, ops.get("app_days") if isinstance(ops, dict) else None, day),
               "organic": None, "impact": None, "cost": None}
        # Only the selected sub-tab pays for its view; the views fail independently.
        if sub == "overview":
            try:
                out["organic"] = _organic_view(ops, links)
            except Exception:  # noqa: BLE001
                log.debug("ops_analytics: organic failed", exc_info=True)
                out["organic"] = _organic_blank("the organic traffic view could not be computed")
        elif sub == "impact":
            try:
                out["impact"] = _impact_view(lessons_doc)
            except Exception:  # noqa: BLE001
                log.debug("ops_analytics: impact failed", exc_info=True)
                out["impact"] = _impact_blank("the analyst verdicts could not be computed")
        elif sub == "cost":
            out["cost"] = {}
            try:
                out["cost"]["quota"] = _quota_view(ops.get("claude") if isinstance(ops, dict) else None,
                                                   claude_doc)
            except Exception:  # noqa: BLE001
                log.debug("ops_analytics: quota failed", exc_info=True)
                out["cost"]["quota"] = _quota_blank("the Claude plan quota could not be computed")
            try:
                out["cost"]["llm"] = _llm_view(llm_doc)
            except Exception:  # noqa: BLE001
                log.debug("ops_analytics: llm usage failed", exc_info=True)
                out["cost"]["llm"] = _llm_blank("the App LLM usage could not be computed")
        return out
    except Exception:  # noqa: BLE001 - the page never fails
        log.debug("ops_analytics.build failed", exc_info=True)
        return _blank(sub if isinstance(sub, str) else DEFAULT_SUB)
