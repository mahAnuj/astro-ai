"""The Monitoring tab's failure intelligence on /admin/ops (#1133 slice 6).

PURE, and it READS NOTHING of its own: `build(ops, lessons_doc, gate_doc, runs_doc, now=)`
takes the dict `ops_data.snapshot()` already assembled and the three parsed measurement files
the route fetched through `ops_data._fetch` (300 s in-process cache), so the tab adds 0 GitHub
calls, 0 GCS ops and 0 LLM tokens beyond what `snapshot()` already spends. The template gets a
FULLY PRE-COMPUTED dict, every key present in every state, and does no arithmetic (the
`ops_agents` / `ops_workflows` rule).

THE CONTEXT KEY. `routes/admin.py` passes this dict to `admin_ops.html` as `failures`, and only
on `?tab=monitoring` (None on the other six tabs). Shape, top level:
  state       "ok" | "unavailable"   ("ok" when at least one category could be read)
  reason      "" or one sentence saying why not ok
  window      {days, label, as_of, note}   the window the three file-read categories were counted
              over (1, 7 or 30); `as_of` is lessons.json's collection time; `note` is "" or the
              sentence saying a picked day does not apply (see THE WINDOW)
  categories  [{key, label, state, total, total_text, reason, caption, window_text, source,
                clusters:[{key, label, n, recurring, shown, note, members:[{label, url, at, n}]}],
                not_read:[str], link, bar_w}]    four, always, in this order
  unclassified {label, text, items:[str]}   categories no source records, named and never counted
  gate        {state, text, summary, open_prs, red_prs, rows:[{test, prs:[{n, url}], more}], as_of,
              caption}   `summary` is "1 red of 1 open PR" ("" when either count is unreadable)
  sources     [str]
A category `state` is one of ok | unavailable | not_charted_at_this_window, a closed set the
template styles from. `bar_w` is the category's bar width as an int 0..100 on ONE linear scale
shared by the `ok` categories (the largest total is 100, a nonzero total is never under 1 so it
stays visible, a total of 0 is 0: an empty bar, not a missing one), and None for every other
state, which draws no bar: the template does no arithmetic. The four count different things and
are never added; the shared scale only lets the bars be compared by eye. Every href is `?tab=...` or `https://github.com/<GH_REPO>/...`.

THE FOUR CATEGORIES, and where each number comes from:
  QA rejection           len(lessons.errors.qa_fail) inside the window. A FAIL can carry several themes, so the
                         clusters OVERLAP and do not sum to the total: the total is the row
                         count, never the sum of the themes (66 theme tags over 57 rows). It
                         counts verdicts, not distinct PRs: a PR failed twice counts twice.
  Production regression  verify_production_failed + reverts, each inside the window. A failed verify-production run
                         can ALSO be a failed run in Workflow failure: the two captions say so
                         and the page never adds the two categories (#1843).
  Workflow failure       workflow-runs.json `workflows[*].counts[str(days)].failure`, through
                         `ops_workflows._visible`. NOT agents.json: `agents.loops` keeps only the
                         last conclusion of each loop, so it cannot yield a count.
  App error              `ops["app"]["errors"]`. NOT "LLM provider error": every `error` event is
                         written by `routes/llm_support._fire_error_alert`, called from the
                         except branch of each LLM-backed route, and it records ANY exception
                         raised there (a rejected chart input included), not only a provider
                         failure. It follows the page's `?window=` / `?day=`, so it is charted
                         only at the 30-day window, and otherwise says so and draws nothing.

THE WINDOW (#1889). QA rejection, Production regression and Workflow failure follow the page's
`?window=` (1, 7 or 30 days), where they used to be fixed at 30. The window is ROLLING: its end is
the generating file's own `generated_at` (lessons.json for the first two, workflow-runs.json for
the third), never the wall clock, so a page read an hour after a collection counts what the file
holds and the figure does not drift while the file is cached. The cutoff is that end minus N x 24 h
with no calendar-day rule (so no UTC-versus-IST edge), and a row counts when its `at` is on or after
the cutoff; there is no upper bound, because the file's rows end where it was collected. At 30 days
nothing is filtered (the collector's own window, and today's behaviour, with no stamp needed). Below
30 an unreadable `generated_at` makes the category `unavailable` with a reason, never 0, and a row
whose `at` cannot be read is left out and counted in `reason`. Workflow counts are read from the
file's own `counts[str(days)]`, so a workflow that lacks that key is "not read", never 0. `?day=` is
NOT honoured here: these files hold rolling windows, so a picked day falls back to DEFAULT_APP_DAYS
and `window["note"]` says so (the `ops_workflows._window` rule, called once and shared). "Recurring"
is a theme with REPEAT_AT or more rows INSIDE the selected window, so at 30 days it equals the
collector's `repeated_themes` (a test pins that) and at 7 it is narrower; `repeated_themes` itself is
a 30-day aggregate and is no longer read. The markup (slice 6b) must show `window["note"]` and each
category's `window_text`, and must not hardcode "30 days". admin_ops.html shows them.

BOUNDS. Every list is capped and says so (a total is still the full count): members at
MAX_MEMBERS, QA theme clusters at MAX_CLUSTERS (plus `untagged`), gate rows at MAX_GATE_ROWS and
each gate row's PR links at MAX_GATE_PRS (its `more` counts the rest). A
cap is applied BEFORE the per-row dicts are built, so a hostile or runaway file costs O(file) to
read and O(cap) to return (#1843).

NOT CLASSIFIED: tool/API failure, duplicate execution and timeout. No source records them, so
they are named with no number: a figure there would be invented.

NULL IS NEVER ZERO. A file that is absent, not an object, or whose list is not a list gives
`unavailable`, never 0. A workflow whose count is not an integer is listed as not read and left
out of the total. "Nothing recorded" is never "no errors". Gate failures are a snapshot of the
OPEN PRs now, not a 30-day window, so they are a short list and not a bar.

HREF SAFETY. Every URL is built from `GH_REPO` plus an integer, or is a file-supplied URL that
starts with `https://github.com/<GH_REPO>/` and holds only URL characters; anything else is
dropped. Row text comes from comments and test names: it is passed through as text for the
template's autoescape, trimmed, and never trusted as markup.

NEVER RAISES. Each category fails on its own; `build` ends in a last-resort try/except that
returns the fully-keyed blank dict.
"""
from __future__ import annotations

import logging
import re
from datetime import timedelta
from typing import Any

from astro_ai.ops_data import DEFAULT_APP_DAYS, GH_REPO, _dict_rows, _ist
from astro_ai.ops_workflows import _href, _visible, _window

log = logging.getLogger(__name__)

WINDOW_DAYS = 30          # the widest window, and the collectors' own
WINDOW_LABEL = "last 30 days"
#: A theme is recurring at this many rows in the window. Mirrors REPEAT_AT in
#: scripts/collect_lessons.py (line 73); a module under src/ cannot import scripts/, so
#: tests/test_ops_failures.py pins that the two agree at 30 days.
REPEAT_AT = 2
_REPO_URL = f"https://github.com/{GH_REPO}/"
_URL_OK = re.compile(re.escape(_REPO_URL) + r"[A-Za-z0-9._~/#?=&%:@+\-]{0,300}")
_THEME = re.compile(r"[A-Za-z0-9][A-Za-z0-9 _\-]{0,31}")
_SHA = re.compile(r"[0-9a-f]{7,40}")
_WORKFLOW_FILE = re.compile(r"[A-Za-z0-9._\-]{1,80}")

#: Caps, stated beside every capped list so the page never implies the shown rows are all.
MAX_MEMBERS = 25
MAX_CLUSTERS = 12
MAX_SOURCES = 8
MAX_GATE_ROWS = 10
MAX_GATE_PRS = 25
_TEXT_MAX = 160

#: Named, never counted: no source records them (the architect's plan, #1133 slice 6).
UNCLASSIFIED = ("Tool / API failure", "Duplicate execution", "Timeout")
UNCLASSIFIED_TEXT = "not classified yet: no source records it"

SOURCES = ("measurements/lessons.json", "measurements/workflow-runs.json",
           "measurements/gate_failures.json", "App health (the events log)")

_OVERLAP_CAPTION = ("a FAIL can carry several themes; clusters do not sum to the category")
# One sentence, used by two captions, so the rule changes in one place. Static on purpose: a
# computed overlap would be a third figure drawn from two files at two windows (#1843).
_VP_OVERLAP = ("verify-production failed runs are counted in both Workflow failure and "
               "Production regression: do not add the two categories")


def _window_label(days: int) -> str:
    return f"last {days} day" + ("" if days == 1 else "s")


def _is_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _text(v: Any, limit: int = _TEXT_MAX) -> str:
    """A row string as short single-line text, or "". Never markup: the template escapes it."""
    if not isinstance(v, str):
        return ""
    s = " ".join(v.split())
    s = "".join(ch for ch in s if ch.isprintable())
    return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"


def _safe_url(url: Any, fallback: str | None = None) -> str | None:
    """`url` only when it is on this repository's GitHub, else `fallback` (itself built here)."""
    if isinstance(url, str) and _URL_OK.fullmatch(url):
        return url
    return fallback


def _pr_url(n: Any) -> str | None:
    return f"{_REPO_URL}pull/{n}" if _is_int(n) and n > 0 else None


def _run_url(n: Any) -> str | None:
    return f"{_REPO_URL}actions/runs/{n}" if _is_int(n) and n > 0 else None


def _cat(key: str, label: str, state: str = "unavailable", reason: str = "", **kw) -> dict:
    d = {"key": key, "label": label, "state": state, "total": None, "total_text": "unavailable",
         "reason": reason, "caption": "", "window_text": WINDOW_LABEL, "source": "",
         "clusters": [], "not_read": [], "link": "", "bar_w": None}
    d.update(kw)
    return d


def _unavailable(key: str, label: str, reason: str, source: str, **kw) -> dict:
    return _cat(key, label, "unavailable", reason, source=source, **kw)


# ------------------------------------------------------------------ QA rejection

def _qa_themes(row: dict) -> list[str]:
    t = row.get("themes")
    if not isinstance(t, list):
        return []
    out: list[str] = []
    for x in t:
        if isinstance(x, str) and _THEME.fullmatch(x) and x not in out:
            out.append(x)
    return out


def _qa_member(row: dict) -> dict:
    n = row.get("number")
    summary = _text(row.get("summary"))
    head = f"#{n}" if _is_int(n) and n > 0 else "a PR"
    at = row.get("at") if isinstance(row.get("at"), str) else ""
    return {"label": f"{head}: {summary}" if summary else head,
            "url": _safe_url(row.get("url"), _pr_url(n)), "at": _text(at, 32), "n": None}


def _window_rows(rows: list[dict], doc: dict, days: int) -> tuple[list[dict], int, str]:
    """(rows inside the window, rows left out for no readable `at`, why-unavailable or "").

    Rolling, ended at `doc`'s own `generated_at` (see THE WINDOW). At WINDOW_DAYS nothing is
    filtered. `at` is compared as an instant, never as a string, and a bad value never raises."""
    if days >= WINDOW_DAYS:
        return rows, 0, ""
    gen = doc.get("generated_at") if isinstance(doc, dict) else None
    end = _ist(gen) if isinstance(gen, str) else None
    if end is None:
        return [], 0, (f"lessons.json has no readable generated_at, so the {_window_label(days)} "
                       "window cannot be placed; that is not zero")
    cutoff = end - timedelta(days=days)
    kept: list[dict] = []
    unread = 0
    for r in rows:
        at = r.get("at")
        t = _ist(at) if isinstance(at, str) else None
        if t is None:
            unread += 1
        elif t >= cutoff:
            kept.append(r)
    return kept, unread, ""


def _unread_reason(n: int) -> str:
    return f"{n} row(s) with no readable time left out" if n else ""


def _qa(lessons, days: int = WINDOW_DAYS) -> dict:
    key, label, src = "qa", "QA rejection", "measurements/lessons.json (errors.qa_fail)"
    win = _window_label(days)
    errors = lessons.get("errors") if isinstance(lessons, dict) else None
    rows_raw = errors.get("qa_fail") if isinstance(errors, dict) else None
    if not isinstance(rows_raw, list):
        return _unavailable(key, label, "lessons.json is absent or its QA-FAIL list is "
                            "unreadable; that is not zero", src, window_text=win)
    dict_rows = _dict_rows(rows_raw)
    rows, unread, why = _window_rows(dict_rows, lessons, days)
    if why:
        return _unavailable(key, label, why, src, window_text=win)
    by_theme: dict[str, list[dict]] = {}
    untagged: list[dict] = []
    for r in rows:
        themes = _qa_themes(r)
        if not themes:
            untagged.append(r)
        for t in themes:
            by_theme.setdefault(t, []).append(r)

    def cluster(k: str, lab: str, members: list[dict], rec: bool) -> dict:
        ordered = sorted(members, key=lambda r: str(r.get("at") or ""), reverse=True)
        shown = [_qa_member(r) for r in ordered[:MAX_MEMBERS]]
        note = (f"newest {len(shown)} of {len(members)} shown" if len(members) > len(shown) else "")
        return {"key": k, "label": lab, "n": len(members), "recurring": rec,
                "shown": len(shown), "note": note, "members": shown}

    themed = sorted(by_theme.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    clusters = [cluster(t, t, m, len(m) >= REPEAT_AT) for t, m in themed[:MAX_CLUSTERS]]
    if untagged:
        clusters.append(cluster("untagged", "untagged", untagged, False))
    skipped = len(rows_raw) - len(dict_rows)
    reason = "; ".join(x for x in (
        f"{skipped} row(s) that were not objects were left out" if skipped else "",
        _unread_reason(unread)) if x)
    caption = (f"{_OVERLAP_CAPTION}; counts QA FAIL verdicts, not distinct PRs: a PR failed "
               "twice counts twice")
    if len(themed) > MAX_CLUSTERS:
        caption += f"; top {MAX_CLUSTERS} of {len(themed)} themes shown"
    return _cat(key, label, "ok", reason, total=len(rows), total_text=str(len(rows)),
                caption=caption, window_text=win, source=src, clusters=clusters)


# ------------------------------------------------------- Production regression

def _vp_member(row: dict) -> dict:
    run = row.get("run")
    sha = row.get("sha") if isinstance(row.get("sha"), str) and _SHA.fullmatch(row.get("sha")) else ""
    head = f"run {run}" if _is_int(run) and run > 0 else "a verify-production run"
    return {"label": f"{head} at {sha}" if sha else head, "url": _run_url(run),
            "at": _text(row.get("at"), 32), "n": None}


def _revert_member(row: dict) -> dict:
    sha = row.get("sha") if isinstance(row.get("sha"), str) and _SHA.fullmatch(row.get("sha")) else ""
    msg = _text(row.get("message"))
    # `{sha, message}` is ASSUMED from scripts/collect_lessons.py: the committed file has no row.
    url = f"{_REPO_URL}commit/{sha}" if sha else None
    return {"label": " ".join(x for x in (sha, msg) if x) or "a reverted commit", "url": url,
            "at": _text(row.get("at"), 32), "n": None}


def _regression(lessons, days: int = WINDOW_DAYS) -> dict:
    key, label, src = "regression", "Production regression", "measurements/lessons.json"
    win = _window_label(days)
    errors = lessons.get("errors") if isinstance(lessons, dict) else None
    vp = errors.get("verify_production_failed") if isinstance(errors, dict) else None
    rv = errors.get("reverts") if isinstance(errors, dict) else None
    if not isinstance(vp, list) or not isinstance(rv, list):
        # one list unread would understate the total, so neither is totalled
        return _unavailable(key, label, "lessons.json is absent or one of its two lists "
                            "(verify_production_failed, reverts) is unreadable; that is not "
                            "zero", src, window_text=win)
    vp_rows, vp_unread, why = _window_rows(_dict_rows(vp), lessons, days)
    rv_rows, rv_unread, why2 = _window_rows(_dict_rows(rv), lessons, days)
    if why or why2:
        return _unavailable(key, label, why or why2, src, window_text=win)

    def cl(k, lab, rows, build_member):
        # Sliced BEFORE the member dicts are built (a runaway file costs O(cap) to return), and
        # newest first because the note says "newest".
        newest = sorted(rows, key=lambda r: str(r.get("at") or ""), reverse=True)[:MAX_MEMBERS]
        shown = [build_member(r) for r in newest]
        note = f"newest {len(shown)} of {len(rows)} shown" if len(rows) > len(shown) else ""
        return {"key": k, "label": lab, "n": len(rows), "recurring": False,
                "shown": len(shown), "note": note, "members": shown}

    total = len(vp_rows) + len(rv_rows)
    return _cat(key, label, "ok", _unread_reason(vp_unread + rv_unread), total=total,
                total_text=str(total), source=src, window_text=win,
                caption="a failed verify-production run and a reverted commit are counted "
                        f"separately and added; {_VP_OVERLAP}",
                clusters=[cl("verify-production", "verify-production failed", vp_rows, _vp_member),
                          cl("reverts", "reverted commits", rv_rows, _revert_member)])


# ------------------------------------------------------------- Workflow failure

def _workflow_failures(runs, days: int = WINDOW_DAYS) -> dict:
    key, label, src = "workflow", "Workflow failure", "measurements/workflow-runs.json"
    win = _window_label(days)
    wfs = runs.get("workflows") if isinstance(runs, dict) else None
    if not isinstance(wfs, dict) or runs.get("ok") is False:
        return _unavailable(key, label, "workflow-runs.json is absent, unreadable or reports "
                            "that it could not read; that is not zero", src,
                            window_text=win)
    members: list[dict] = []
    not_read: list[str] = []
    read = 0
    href = _href(days)        # once: urlencode per workflow was most of the cost at 100k
    for name in sorted(wfs, key=str):
        if not _visible(name):
            continue
        w = wfs[name]
        counts = w.get("counts") if isinstance(w, dict) else None
        cw = counts.get(str(days)) if isinstance(counts, dict) else None
        n = cw.get("failure") if isinstance(cw, dict) else None
        shown = name if _WORKFLOW_FILE.fullmatch(name) else _text(name, 40)
        if not _is_int(n):
            not_read.append(shown)
            continue
        read += 1
        if n:
            # The Workflows view at the window the count was read at, so the target ring
            # shows the same number. `wf=` is the pause-state FILTER there, not a name (#1843).
            members.append({"label": shown, "url": href, "at": "", "n": n})
    if not read:
        return _unavailable(key, label, f"no workflow's {days}-day count could be read; that is "
                            "not zero", src, window_text=win)
    members.sort(key=lambda m: (-m["n"], m["label"]))
    total = sum(m["n"] for m in members)        # over ALL of them, before the cap
    n_failed = len(members)
    members = members[:MAX_MEMBERS]
    note = (f"top {len(members)} of {n_failed} workflows shown, most failed runs first"
            if n_failed > len(members) else "")
    cl = [{"key": "workflows", "label": "workflows with a failed run", "n": n_failed,
           "recurring": False, "shown": len(members), "note": note, "members": members}]
    reason = (f"{len(not_read)} workflow(s) not read and left out of the total, not counted as 0"
              if not_read else "")
    return _cat(key, label, "ok", reason, total=total, total_text=str(total), source=src,
                window_text=win,
                caption="failed runs, not distinct failures: a run that was re-run counts "
                        f"once per attempt that failed; {_VP_OVERLAP}",
                clusters=cl, not_read=not_read[:MAX_MEMBERS], link=href)


# --------------------------------------------------------------------- App error

def _app_window_text(ops) -> str:
    """The window App health was counted over, never the 30-day default it was not read at."""
    app = ops.get("app") if isinstance(ops, dict) else None
    if isinstance(app, dict) and app.get("day"):
        return "the picked day"
    days = app.get("days") if isinstance(app, dict) else None
    if not _is_int(days) or not days:
        days = ops.get("app_days") if isinstance(ops, dict) else None
    return _window_label(days) if _is_int(days) and days else "the selected window"


def _app_error(ops) -> dict:
    key, label, src = "app", "App error (LLM-backed routes)", "App health (the events log)"
    app = ops.get("app") if isinstance(ops, dict) else None
    if not isinstance(app, dict) or app.get("ok") is not True or app.get("measured") is not True \
            or not _is_int(app.get("errors")):
        return _unavailable(key, label, "App health recorded nothing for this window (no store, "
                            "or no calls): that is not zero errors", src,
                            window_text=_app_window_text(ops))
    days = app.get("days")
    picked = bool(app.get("day"))
    if picked or days != WINDOW_DAYS:
        what = "the picked day" if picked else f"the {_window_label(days)}"
        return _cat(key, label, "not_charted_at_this_window",
                    f"counted over {what} in App health; not charted at this window.",
                    source=src, total_text="not charted", link="?tab=monitoring&window=30",
                    window_text=_app_window_text(ops))
    total = app["errors"]
    pairs = []
    for p in app.get("sources") if isinstance(app.get("sources"), (list, tuple)) else []:
        if isinstance(p, (list, tuple)) and len(p) == 2 and isinstance(p[0], str) \
                and _is_int(p[1]):
            pairs.append((_text(p[0], 60) or "?", p[1]))
    pairs = pairs[:MAX_SOURCES]
    cl = [{"key": "sources", "label": f"top {len(pairs)} of {total} events, by source",
           "n": sum(n for _, n in pairs), "recurring": False, "shown": len(pairs), "note": "",
           "members": [{"label": s, "url": None, "at": "", "n": n} for s, n in pairs]}]
    return _cat(key, label, "ok", "", total=total, total_text=str(total), source=src,
                caption=f"top {MAX_SOURCES} sources by event count; the total is every error "
                        "event in the window",
                clusters=cl if pairs else [])


# --------------------------------------------------------------- Gate failures

def _gate(gate_doc) -> dict:
    base = {"state": "unavailable", "text": "unavailable: gate_failures.json is absent or "
            "unreadable; that is not none red", "open_prs": None, "red_prs": None, "rows": [],
            "as_of": "", "caption": "open PRs now, a snapshot and not a window", "summary": ""}
    if not isinstance(gate_doc, dict):
        return base
    red = gate_doc.get("red_prs")
    rows_raw = gate_doc.get("by_test")
    if not isinstance(red, list) or not isinstance(rows_raw, list):
        return base
    fetch_failed = gate_doc.get("fetch_failed")
    if not _is_int(fetch_failed):
        return base
    # Count every valid row, build only the shown ones: sorting and linking each row's PR list
    # was the cost on a runaway by_test, and 10 of them are all the page draws (#1843).
    valid = []
    for r in _dict_rows(rows_raw):
        test = _text(r.get("test"), 120)
        if test:
            valid.append((test, r.get("prs")))
    rows = []
    for test, prs in valid[:MAX_GATE_ROWS]:
        nums = sorted({p for p in prs if _is_int(p) and p > 0}) if isinstance(prs, list) else []
        # Capped like the rows: 59 open PRs red on one test was 59 links in a table cell (#2012).
        rows.append({"test": test, "more": max(0, len(nums) - MAX_GATE_PRS),
                     "prs": [{"n": p, "url": _pr_url(p)} for p in nums[:MAX_GATE_PRS]]})
    stamp = _ist(gate_doc.get("generated_at")) if isinstance(gate_doc.get("generated_at"), str) \
        else None
    n_red = len([p for p in red if _is_int(p)])
    n_open = gate_doc.get("open_prs") if _is_int(gate_doc.get("open_prs")) else None
    # One sentence for the template to print, so it types neither number nor a plural.
    summary = (f"{n_red} red of {n_open} open PR" + ("" if n_open == 1 else "s")
               if n_open is not None else "")
    out = dict(base, rows=rows, red_prs=n_red, summary=summary, open_prs=n_open,
               as_of=stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else "")
    if fetch_failed:
        out.update(state="logs_not_fetched",
                   text=f"logs not fetched for {fetch_failed} failed job(s): this is not none red")
    elif valid:
        more = f"; {len(valid) - MAX_GATE_ROWS} more not shown" if len(valid) > MAX_GATE_ROWS else ""
        n_tests = len(valid)
        out.update(state="red", text=f"{n_tests} failing test{'' if n_tests == 1 else 's'} across "
                                     f"{n_red} red PR{'' if n_red == 1 else 's'}{more}")
    elif n_red:
        out.update(state="red_unnamed",
                   text=f"{n_red} open PR{'' if n_red == 1 else 's'} red; "
                        "no failing test name was read from the logs")
    else:
        out.update(state="none_red", text="none red")
    return out


# --------------------------------------------------------------------- build

def _set_bar_widths(cats: list[dict]) -> None:
    """Give each `ok` category its `bar_w` on one shared scale; every other state keeps None.

    Pre-computed here because the template may not do arithmetic. A bool or non-int total never
    enters the maximum (`_is_int`), and a category that fails the test keeps no bar."""
    ok = [c for c in cats if c["state"] == "ok" and _is_int(c["total"])]
    top = max((c["total"] for c in ok), default=0)
    for c in ok:
        c["bar_w"] = 0 if c["total"] == 0 else max(1, round(100 * c["total"] / top))


def _blank(reason: str, as_of: str = "") -> dict:
    win = _window_label(DEFAULT_APP_DAYS)
    cats = [_unavailable("qa", "QA rejection", reason, "", window_text=win),
            _unavailable("regression", "Production regression", reason, "", window_text=win),
            _unavailable("workflow", "Workflow failure", reason, "", window_text=win),
            _unavailable("app", "App error (LLM-backed routes)", reason, "")]
    return {"state": "unavailable", "reason": reason,
            "window": {"days": DEFAULT_APP_DAYS, "label": win, "as_of": as_of, "note": ""},
            "categories": cats,
            "unclassified": {"label": "Not classified yet", "text": UNCLASSIFIED_TEXT,
                             "items": list(UNCLASSIFIED)},
            "gate": _gate(None), "sources": list(SOURCES)}


def build(ops, lessons_doc, gate_doc, runs_doc, now=None) -> dict:
    """The Monitoring tab's failure-intelligence dict; never raises (see the module docstring).
    `now` is accepted for the pattern's sake and unused: every figure is as of its own file."""
    try:
        # One window for the three file-read categories: `ops_workflows._window` with no file
        # (None) keeps the available windows at APP_WINDOWS and applies the picked-day fallback.
        win = _window(ops, None, "unavailable")
        days, note = win["days"], win["note"]

        stamp = _ist(lessons_doc.get("generated_at")) if isinstance(lessons_doc, dict) \
            and isinstance(lessons_doc.get("generated_at"), str) else None
        as_of = stamp.strftime("%Y-%m-%d %H:%M IST") if stamp else ""
        cats = []
        for key, label, fn, arg, kw in (
                ("qa", "QA rejection", _qa, lessons_doc, {"days": days}),
                ("regression", "Production regression", _regression, lessons_doc, {"days": days}),
                ("workflow", "Workflow failure", _workflow_failures, runs_doc, {"days": days}),
                ("app", "App error (LLM-backed routes)", _app_error, ops, {})):
            try:
                cats.append(fn(arg, **kw))
            except Exception:  # noqa: BLE001 - one category failing must not take the rest down
                log.debug("ops_failures: %s failed", key, exc_info=True)
                cats.append(_unavailable(key, label, "this category could not be computed", "",
                                         **({"window_text": _window_label(days)} if kw else {})))
        try:
            gate = _gate(gate_doc)
        except Exception:  # noqa: BLE001
            log.debug("ops_failures: gate failed", exc_info=True)
            gate = _gate(None)
        _set_bar_widths(cats)
        ok = [c for c in cats if c["state"] == "ok"]
        return {"state": "ok" if ok else "unavailable",
                "reason": "" if ok else "none of the four failure categories could be read",
                "window": {"days": days, "label": _window_label(days), "as_of": as_of,
                           "note": note},
                "categories": cats,
                "unclassified": {"label": "Not classified yet", "text": UNCLASSIFIED_TEXT,
                                 "items": list(UNCLASSIFIED)},
                "gate": gate, "sources": list(SOURCES)}
    except Exception:  # noqa: BLE001 - the page never fails
        log.debug("ops_failures.build failed", exc_info=True)
        return _blank("the failure view could not be computed")
