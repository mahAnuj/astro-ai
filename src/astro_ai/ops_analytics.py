"""The Analytics tab's sub-tabs on /admin/ops (#1133 slice 7a): Overview, Impact, Cost & Usage.

PURE, and it READS NOTHING of its own: `build(ops, links, sub, lessons_doc, now=)` takes the dict
`ops_data.snapshot()` already assembled and, for the Impact sub-tab only, the parsed
`lessons.json` the route fetched through `ops_data._fetch` (300 s in-process cache). So the tab
adds 0 GitHub calls, 0 GCS ops and 0 LLM tokens beyond what `snapshot()` already spends. The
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
`cost` has no key of its own: its two panels are drawn from `ops` as before.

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
`organic` and `impact` fail independently.
"""
from __future__ import annotations

import logging
import re
from datetime import date
from urllib.parse import urlencode

from astro_ai.ops_activity import _issue_url, _text
from astro_ai.ops_cycle import _COMMENT_URL
from astro_ai.ops_data import APP_WINDOWS, DEFAULT_APP_DAYS, _ist, _series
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


# --------------------------------------------------------------------- build

def _blank(sub: str = DEFAULT_SUB, reason: str = "the analytics view could not be computed") -> dict:
    sub = pick_sub(sub)
    return {"sub": sub, "sub_links": sub_links(sub, DEFAULT_APP_DAYS, ""),
            "organic": _organic_blank(reason) if sub == "overview" else None,
            "impact": _impact_blank(reason) if sub == "impact" else None}


def build(ops, links, sub, lessons_doc, now=None) -> dict:
    """The Analytics tab's dict; never raises (see the module docstring). `links` is
    `ops_tabs.tab_links(...)`. `now` is accepted for the pattern's sake and unused: every figure
    is as of its own file."""
    try:
        sub = pick_sub(sub)
        app = ops.get("app") if isinstance(ops, dict) else None
        day = app.get("day") if isinstance(app, dict) else ""
        out = {"sub": sub,
               "sub_links": sub_links(sub, ops.get("app_days") if isinstance(ops, dict) else None, day),
               "organic": None, "impact": None}
        # Only the selected sub-tab pays for its view; the two fail independently.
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
        return out
    except Exception:  # noqa: BLE001 - the page never fails
        log.debug("ops_analytics.build failed", exc_info=True)
        return _blank(sub if isinstance(sub, str) else DEFAULT_SUB)
