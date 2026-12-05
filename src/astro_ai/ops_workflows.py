"""The Workflows tab's run-mix donut, workflow table and Deployments list on /admin/ops
(#1133 slice 4b).

PURE, and it READS NOTHING of its own: `build(ops, runs_doc, loop_doc, flt=, now=)` takes the
dict `ops_data.snapshot()` already assembled, the parsed `workflow-runs.json` (slice 4a's
collector) and the RAW parsed `loop.json`, both fetched by the route through
`ops_data._fetch` (300 s in-process cache), so the tab adds 0 GitHub calls, 0 GCS ops and
0 LLM tokens. The template gets a FULLY PRE-COMPUTED dict, every key present in every
state, and does no arithmetic (the `ops_loop_health` / `ops_cycle` rule).

THE CONTEXT KEY. `routes/admin.py` passes this dict to `admin_ops.html` as `workflows`, and
only on `?tab=workflows` (None on the other six tabs). Shape, top level:
  state        "ok" | "unavailable" | "invalid"   (the file `workflow-runs.json`)
  reason       "" or one sentence saying why not ok
  as_of        "as of 3h ago" ("" when the file has no readable time); as_of_iso, stale
  window       {days, label, ends_text, ends_iso, note, links:[{days,label,href,current}]}
  donut        {state, reason, total, total_text, read, of, read_text, segments:[{key, label,
                count, pct_text, fill, arc, dash, gap, offset, title}], reran, reran_text,
                not_read:[{workflow, name, why_text}], invalid:[{workflow, name}], ring:{...},
                aria, caption, source}
  table        {state, reason, rows:[{workflow, name, url, triggers, last:{text, iso, word,
                state}, runs:{n, failed, text, state}, status:{key, word, sub}}], n_all,
                filter, filters:[{key, label, count, href, current}], paused:{...},
                hidden_note, empty_text}
  deployments  {state, reason, label, sub, rows:[{id, url, sha, sha_url, event, at_ist, iso,
                conclusion:{word, state}, cycle:{state, text, href}}], notes:[str]}
Every href is `https://github.com/<GH_REPO>/...`, `/admin/ops/cycle/<digits>` or
`?tab=workflows&...`; none is built from a row string beyond a regex-validated workflow
file name, a 40-hex SHA or a positive int.

NOT A SEGMENT: `reran`. A re-run has a conclusion too, so it is already inside one of the five
buckets; a segment for it would count the run twice and the ring could not sum to its total
(the 4a decision record). It is printed beside the total instead.

NULL IS NEVER ZERO. A workflow whose `counts` is null (or whose `why` is set) is left out of
the total and named with a word from the closed `WHY_TEXT`; the raw string from the file is
never printed. A bucket that does not add up is `invalid`, left out and named, never repaired.

PAUSE STATE has one rule (`_status`): `loop_paused.value` null reads "unavailable", never
"active"; identity checks only, so the string "false" is not a pause.

THE WINDOW is a rolling "last N x 24 h ending at collection time", NOT IST calendar days. A
picked past day (`ops["app"]["day"]`) does not apply to it, so it falls back to
`DEFAULT_APP_DAYS` and says so.

DEPLOYMENTS are the last `verify-production` runs, not a Cloud Build record: no row says
"deployed". The join to a cycle reads the RAW loop.json, because `ops["loop"]["rows"]` has
`merge_sha` stripped (`ops_data.EVIDENCE_KEYS`).

NEVER RAISES. Each panel degrades alone; `build` ends in a last-resort try/except.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timezone
from urllib.parse import urlencode

from astro_ai.ops_activity import (
    RUN_ID_DIGITS, _actions_run_url, _pos_int, _stamp, _text,
)
from astro_ai.ops_cycle import _SHA, _concl_state, cycle_for_pr
from astro_ai.ops_data import (
    APP_WINDOWS, DEFAULT_APP_DAYS, GH_REPO, HIDDEN_WORKFLOW_PREFIXES, _age, _dict_rows, _ist,
)
from astro_ai.ops_loop_health import _wf_state, _wf_url, _word

log = logging.getLogger(__name__)

#: The collector's five buckets, in the order the ring draws them. Tied to
#: `scripts/collect_agent_performance.BUCKETS` by a test, not an import: the Docker image
#: copies only `src/`.
BUCKETS = ("success", "failure", "cancelled", "skipped", "other")
LABELS = {"success": "Success", "failure": "Failed", "cancelled": "Cancelled",
          "skipped": "Skipped", "other": "Other"}
#: Existing tokens only (all five are in `verify_contrast.OPS_FILLS`): no new colour.
FILLS = {"success": "var(--shipped)", "failure": "var(--failed)", "cancelled": "var(--nothing)",
         "skipped": "var(--c2)", "other": "var(--open)"}
OTHER_TITLE = "Other: still in progress, queued, or any outcome not listed"

#: `why` from the collector -> words for the page. Closed: a string outside it reads
#: "unreadable" and is never printed. Tied to `collect_agent_performance.WHY` by a test.
WHY_TEXT = {"budget": "the collector ran out of time", "rate": "GitHub's rate limit was hit",
            "api": "GitHub did not answer", "truncated": "more runs than GitHub will list",
            "mismatch": "its counts did not agree", "invalid": "its counts failed validation"}
UNREADABLE = "unreadable"
ABSENT_TEXT = "not in workflow-runs.json"

FILTERS = (("all", "All"), ("active", "Active"), ("paused", "Paused"))
_FILTER_KEYS = frozenset(k for k, _ in FILTERS)

MAX_DEPLOYMENTS = 20
SOURCE = "measurements/workflow-runs.json"
_WF_KEY = re.compile(r"[A-Za-z0-9._-]{1,80}\.yml")
_TRIGGER = re.compile(r"[a-z_]{1,32}")
_EVENTS = {"push": "push", "workflow_dispatch": "dispatch"}
_COUNT_KEYS = ("total", *BUCKETS, "reran")

# Ring geometry: r = 100 / 2 pi, so the circumference is exactly 100 and a dash IS a percent.
_RING_R = 15.9155
_RING_GAP = 0.5


def pick_filter(raw) -> str:
    """The key for a raw `?wf=` value; never raises. Membership only: an unknown value is
    All and the raw value is never echoed (the `ops_activity.pick_filter` rule)."""
    try:
        key = str(raw or "").strip().lower()
    except Exception:  # noqa: BLE001 - an object whose __str__ raises is still just unknown
        return "all"
    return key if key in _FILTER_KEYS else "all"


def _visible(name) -> bool:
    return isinstance(name, str) and not name.startswith(HIDDEN_WORKFLOW_PREFIXES)


def _int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _now(ops, now) -> datetime:
    if isinstance(now, datetime):
        return now
    n = ops.get("now_ist") if isinstance(ops, dict) else None
    return n if isinstance(n, datetime) else datetime.now(timezone.utc)


def _name(f: str) -> str:
    return f[:-4] if f.endswith(".yml") else f


def _href(days: int, wf: str | None = None) -> str:
    q = [("tab", "workflows"), ("window", days)] + ([("wf", wf)] if wf else [])
    return "?" + urlencode(q)


# ---------------------------------------------------------------- the file

def _file_state(doc) -> tuple[str, str]:
    """(state, reason) for workflow-runs.json as a whole."""
    if not isinstance(doc, dict):
        return "unavailable", "workflow-runs.json could not be read"
    if doc.get("ok") is not True:
        why = doc.get("why")
        if why == "invalid":
            return "invalid", "the collector wrote an invalid document, so no counts are shown"
        if isinstance(why, str) and why in WHY_TEXT:
            return "unavailable", f"the collector could not count runs: {WHY_TEXT[why]}"
        return "unavailable", "workflow-runs.json holds no readable collection"
    if not isinstance(doc.get("workflows"), dict):
        return "unavailable", "workflow-runs.json has no workflows object"
    return "ok", ""


def _window(ops, doc, state: str) -> dict:
    """The window in force. In the file's `windows` and in `APP_WINDOWS` (the set
    `snapshot()` already validated), else the default."""
    listed = doc.get("windows") if isinstance(doc, dict) and state == "ok" else None
    avail = [w for w in listed if _int(w) and w in APP_WINDOWS] if isinstance(listed, list) else []
    avail = avail or list(APP_WINDOWS)
    app = ops.get("app") if isinstance(ops, dict) else None
    picked = bool(isinstance(app, dict) and app.get("day"))
    want = ops.get("app_days") if isinstance(ops, dict) else None
    note = ""
    if picked:
        # The file holds rolling windows only: a picked day would claim precision it lacks.
        days = DEFAULT_APP_DAYS
        note = ("The picked day does not apply here: run counts are rolling windows "
                "ending at collection time.")
    elif _int(want) and want in avail:
        days = want
    elif DEFAULT_APP_DAYS in avail:
        days = DEFAULT_APP_DAYS
    else:
        days = avail[0]
    gen = doc.get("generated_at") if isinstance(doc, dict) else None
    end = _ist(gen) if isinstance(gen, str) else None
    ends_text = (end.strftime("%Y-%m-%d %H:%M") + " IST") if end else ""
    iso = end.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if end else ""
    unit = lambda d: f"{d} day" + ("" if d == 1 else "s")  # noqa: E731
    return {"days": days, "label": f"last {unit(days)}", "ends_text": ends_text, "ends_iso": iso,
            "note": note,
            "links": [{"days": d, "label": unit(d), "href": _href(d), "current": d == days}
                      for d in avail]}


def _read(entry, win: int):
    """(kind, payload) for one workflow's entry in the file.
    "read" -> the counts dict; "not_read" -> words; "invalid" -> a reason. A null count is
    NOT zero: it is "not_read", and nothing here ever builds a zero for it."""
    if not isinstance(entry, dict):
        return "invalid", "its entry is not an object"
    counts = entry.get("counts")
    if counts is None or entry.get("why") is not None:
        why = entry.get("why")
        return "not_read", WHY_TEXT.get(why, UNREADABLE) if isinstance(why, str) else UNREADABLE
    c = counts.get(str(win)) if isinstance(counts, dict) else None
    if not isinstance(c, dict) or not all(_int(c.get(k)) for k in _COUNT_KEYS):
        return "invalid", "its counts are malformed"
    if sum(c[b] for b in BUCKETS) != c["total"] or c["reran"] > c["total"]:
        return "invalid", "its buckets do not add up"
    return "read", c


def _triggers(entry) -> str:
    t = entry.get("triggers") if isinstance(entry, dict) else None
    if not isinstance(t, list):
        return "unavailable"
    ok = [x for x in t if isinstance(x, str) and _TRIGGER.fullmatch(x)]
    if t and not ok:
        return "unavailable"
    return ", ".join(x.replace("_", " ") for x in ok) if ok else "none listed"


# ------------------------------------------------------------------- rows

def _universe(ops, doc, state: str) -> tuple[list[str], dict[str, dict]]:
    """(workflow file names in display order, {name: agents.json row}). The union of the two
    files' visible workflows, so one file failing leaves rows with the other's columns."""
    agents = ops.get("agents") if isinstance(ops, dict) else None
    rows, dup, order = {}, set(), []
    if isinstance(agents, dict) and agents.get("ok") is True:
        for r in _dict_rows(agents.get("loops")):
            wf = r.get("workflow")
            if not _visible(wf) or not _WF_KEY.fullmatch(wf):
                continue
            if wf in rows:
                dup.add(wf)       # which copy is right is unknowable (the ops_loop_health rule)
            else:
                rows[wf] = r
                order.append(wf)
    for wf in dup:
        del rows[wf]
    extra = sorted(n for n in (doc.get("workflows") if state == "ok" else {})
                   if _visible(n) and _WF_KEY.fullmatch(n) and n not in order)
    return order + extra, rows


def _last(row, now) -> dict:
    if row is None:
        return {"text": "unavailable", "iso": "", "word": "", "state": "unavailable"}
    st = _stamp(row.get("last_run") if isinstance(row.get("last_run"), str) else None, now)
    state, _ = _wf_state(row)
    concl = row.get("last_conclusion")
    return {"text": f"{st[1]} · {st[2]} IST" if st else "no run recorded",
            "iso": st[3] if st else "",
            "word": "none recorded" if concl in (None, "") else _word(concl),
            "state": state}


def _status(entry, lp) -> dict:
    """Pause state, ONE rule. `pausable` False -> active (its jobs never read LOOP_PAUSED);
    null or absent -> unavailable; `loop_paused.value` null -> unavailable; True -> paused;
    False -> active. Identity checks, never truthiness (the string "false" is not a pause)."""
    pausable = entry.get("pausable") if isinstance(entry, dict) else None
    if pausable is False:
        return {"key": "active", "word": "active", "sub": "ignores LOOP_PAUSED"}
    v = _paused_value(lp)
    if pausable is not True or v is None:
        return {"key": "unavailable", "word": "unavailable", "sub": ""}
    return ({"key": "paused", "word": "paused", "sub": ""} if v
            else {"key": "active", "word": "active", "sub": ""})


def _paused_value(lp):
    """`loop_paused.value` as a real bool, else None: "false", 1 and "" are unreadable."""
    v = lp.get("value") if isinstance(lp, dict) else None
    return v if isinstance(v, bool) else None


def _runs_cell(kind: str, payload, state: str) -> dict:
    if state != "ok":
        return {"n": None, "failed": 0, "text": "unavailable", "state": "unavailable"}
    if kind == "read":
        n, f = payload["total"], payload["failure"]
        return {"n": n, "failed": f, "text": f"{n}" + (f" · {f} failed" if f else ""),
                "state": "read"}
    if kind == "not_read":
        return {"n": None, "failed": 0, "text": f"not read: {payload}", "state": "not_read"}
    if kind == "invalid":
        return {"n": None, "failed": 0, "text": f"unreadable: {payload}", "state": "invalid"}
    return {"n": None, "failed": 0, "text": f"not read: {ABSENT_TEXT}", "state": "not_read"}


def _collect(ops, doc, state, win, now):
    """(rows, reads) for the universe; `reads[name]` = (kind, payload)."""
    names, agents_rows = _universe(ops, doc, state)
    wfs = doc.get("workflows") if state == "ok" else {}
    lp = doc.get("loop_paused") if state == "ok" else None
    rows, reads = [], {}
    for name in names:
        entry = wfs.get(name) if name in wfs else None
        kind, payload = _read(entry, win) if name in wfs else ("absent", ABSENT_TEXT)
        reads[name] = (kind, payload)
        rows.append({
            "workflow": name, "name": _name(name), "url": _wf_url(name),
            "triggers": _triggers(entry) if state == "ok" and name in wfs else "unavailable",
            "last": _last(agents_rows.get(name), now),
            "runs": _runs_cell(kind, payload, state),
            "status": _status(entry, lp) if state == "ok" and name in wfs
            else {"key": "unavailable", "word": "unavailable", "sub": ""},
        })
    return rows, reads


# ------------------------------------------------------------------ donut

def _pct_text(n: int, total: int) -> str:
    if not total:
        return "0%"
    p = n * 100 / total
    return "<1%" if n and p < 1 else f"{p:.0f}%"


def _donut(state, reason, win, reads, rows, doc, now) -> dict:
    of = len(rows)
    read = {k: p for k, (kind, p) in reads.items() if kind == "read"}
    # With the file unreadable every workflow is "absent" for the same one reason, which the
    # panel already states; naming all 19 as "not in the file" would say it 19 times.
    listing = state == "ok"
    not_read = [{"workflow": k, "name": _name(k), "why_text": p}
                for k, (kind, p) in reads.items() if listing and kind in ("not_read", "absent")]
    invalid = [{"workflow": k, "name": _name(k)}
               for k, (kind, _) in reads.items() if listing and kind == "invalid"]
    total = sum(c["total"] for c in read.values())
    reran = sum(c["reran"] for c in read.values())
    counts = {b: sum(c[b] for c in read.values()) for b in BUCKETS}
    ring_ok = state == "ok" and bool(read)
    nonzero = sum(1 for b in BUCKETS if counts[b]) if ring_ok else 0
    segs, cum = [], 0.0
    for b in BUCKETS:
        n = counts[b] if ring_ok else 0
        pct = n * 100 / total if total else 0.0
        dash = max(pct - _RING_GAP, 0.0) if nonzero > 1 else pct
        segs.append({"key": b, "label": LABELS[b], "count": n, "pct_text": _pct_text(n, total),
                     "fill": FILLS[b], "arc": n > 0,
                     "dash": f"{dash:.2f}", "gap": f"{100 - dash:.2f}",
                     "offset": f"{25 - cum:.2f}",
                     "title": OTHER_TITLE if b == "other" else LABELS[b]})
        cum += pct
    win_label = f"last {win} day" + ("" if win == 1 else "s")
    if state != "ok":
        d_state, d_reason = "unavailable", reason
    elif not read:
        d_state, d_reason = "unavailable", "no workflow's run counts could be read"
    else:
        d_state, d_reason = "ok", ""
    gen = doc.get("generated_at") if isinstance(doc, dict) else None
    age = _age(gen if isinstance(gen, str) else None, now)
    end = _ist(gen) if isinstance(gen, str) else None
    ends = (end.strftime("%Y-%m-%d %H:%M") + " IST") if end else "an unreadable time"
    legend = ", ".join(f"{s['label']} {s['count']}" for s in segs)
    return {
        "state": d_state, "reason": d_reason, "total": total if ring_ok else None,
        "total_text": f"{total} runs" if ring_ok else "unavailable",
        "read": len(read), "of": of,
        "read_text": f"{len(read)} of {of} workflows read",
        "segments": segs,
        "reran": reran if ring_ok else None,
        "reran_text": (f"of which re-run {reran} (run_attempt > 1, counted once by its "
                       "conclusion above)") if ring_ok else "",
        "not_read": not_read, "invalid": invalid,
        "ring": {"r": _RING_R, "cx": 18, "cy": 18, "size": 36, "stroke": 5,
                 "empty": ring_ok and total == 0},
        "aria": (f"Workflow runs by outcome, {win_label} to {ends}, in runs: {legend}; "
                 f"total {total} across {len(read)} of {of} workflows. "
                 "The same numbers are in the table below.") if ring_ok
        else f"Workflow runs by outcome: unavailable. {d_reason}.",
        "caption": (f"Workflow runs by outcome over the {win_label} ending {ends}; a rolling "
                    "window, not calendar days. Each run of a workflow file counts once."),
        "source": SOURCE,
        "as_of": f"as of {age['text']}" if gen and age["hours"] is not None else "",
        "stale": bool(age["stale"]) if gen and age["hours"] is not None else False,
    }


# ------------------------------------------------------------------ table

def _table(state, reason, win, rows, doc, flt, now) -> dict:
    lp = doc.get("loop_paused") if state == "ok" else None
    v = _paused_value(lp)
    by = {k: sum(1 for r in rows if r["status"]["key"] == k) for k in ("active", "paused", "unavailable")}
    n_unavail = by["unavailable"]
    counts = {"all": len(rows), "active": by["active"], "paused": by["paused"]}
    # The paused chip says "unavailable" when the file cannot say, never a count of 0.
    p_why = _text(lp.get("why"), 80) if isinstance(lp, dict) else ""
    read_at = _stamp(lp.get("read_at") if isinstance(lp, dict) else None, now)
    read_text = f"read {read_at[1]}" if read_at else "read time unavailable"
    if v is None:
        p_state = "unavailable"
        p_label = "Paused: unavailable"
        p_note = (f"The paused state is unavailable: {p_why or 'the file does not say'} "
                  f"({read_text}).")
    else:
        p_state = "read"
        p_label = f"Paused: {by['paused']}"
        p_note = f"LOOP_PAUSED was {'true' if v else 'false'} ({read_text})."
    filters = []
    for key, label in FILTERS:
        lab = (p_label if key == "paused" else f"{label}: {counts[key]}")
        filters.append({"key": key, "label": lab, "count": counts[key] if key != "paused" or v is not None else None,
                        "href": _href(win, key), "current": key == flt})
    shown = rows if flt == "all" else [r for r in rows if r["status"]["key"] == flt]
    hidden = ""
    if flt != "all" and n_unavail:
        hidden = ("1 workflow's state is unavailable and is not listed." if n_unavail == 1
                  else f"{n_unavail} workflows' state is unavailable and are not listed.")
    if shown:
        empty = ""
    elif flt == "paused" and v is None:
        empty = "The paused state is unavailable, so no workflow can be listed as paused."
    elif flt == "all":
        empty = "No workflows were read."
    else:
        empty = f"No {flt} workflows in the data read."
    return {
        "state": "ok" if rows else "unavailable",
        "reason": "" if rows else "no workflow rows could be read from agents.json or workflow-runs.json",
        "rows": shown, "n_all": len(rows), "filter": flt, "filters": filters,
        "paused": {"state": p_state, "label": p_label, "why_text": p_why,
                   "read_text": read_text, "note": p_note},
        "hidden_note": hidden, "empty_text": empty,
    }


# ------------------------------------------------------------ deployments

def _sha_to_prs(loop_doc) -> dict[str, set[int]]:
    """{merge_sha: {pr}} from the RAW loop rows."""
    out: dict[str, set[int]] = {}
    rows = loop_doc.get("rows") if isinstance(loop_doc, dict) else None
    for r in _dict_rows(rows):
        sha, pr = r.get("merge_sha"), _pos_int(r.get("pr"))
        if isinstance(sha, str) and _SHA.fullmatch(sha) and pr is not None:
            out.setdefault(sha, set()).add(pr)
    return out


def _cycle_cell(sha: str, prs: dict, by_pr: dict) -> dict:
    found = prs.get(sha, set())
    pr = next(iter(found)) if len(found) == 1 else None
    run = by_pr.get(pr) if pr is not None else None
    if run is None:
        return {"state": "none", "text": "no matching cycle", "href": ""}
    return {"state": "linked", "text": f"PR #{pr} · cycle {run}", "href": f"/admin/ops/cycle/{run}"}


def _deployments(state, doc, loop_doc, now) -> dict:
    base = {"label": "verify-production runs, not a deploy record",
            "sub": ("A green run means production satisfied its checks at that moment. It does "
                    "not prove this commit is what is live (/health build_sha does), and the "
                    "weekly schedule drift check is excluded."),
            "rows": [], "notes": []}
    if state != "ok":
        return {**base, "state": "unavailable", "reason": "workflow-runs.json could not be read"}
    dep = doc.get("deployments")
    if dep is None:
        return {**base, "state": "not_collected", "reason": "not collected: the collector wrote no deployments"}
    runs = dep.get("runs") if isinstance(dep, dict) else None
    if not isinstance(runs, list):
        return {**base, "state": "unavailable", "reason": "the deployments block is unreadable"}
    loop_rows = loop_doc.get("rows") if isinstance(loop_doc, dict) else None
    cycles_ok = isinstance(loop_rows, list)
    prs = _sha_to_prs(loop_doc) if cycles_ok else {}
    by_pr = cycle_for_pr(loop_rows) if cycles_ok else {}
    out, bad = [], 0
    for r in runs[:MAX_DEPLOYMENTS]:
        r = r if isinstance(r, dict) else {}
        rid, sha, st = r.get("id"), r.get("head_sha"), _stamp(r.get("created_at"), now)
        if (_pos_int(rid) is None or rid >= 10 ** RUN_ID_DIGITS or not isinstance(sha, str)
                or not _SHA.fullmatch(sha) or st is None):
            bad += 1
            continue
        concl = r.get("conclusion")
        word = _word(concl if concl is not None else r.get("status"))
        out.append({
            "id": rid, "url": _actions_run_url(rid),
            "sha": sha[:12], "sha_url": f"https://github.com/{GH_REPO}/commit/{sha}",
            "event": _EVENTS.get(r.get("event"), "unavailable") if isinstance(r.get("event"), str) else "unavailable",
            "at_ist": f"{st[2]} IST", "iso": st[3],
            "conclusion": {"word": word, "state": "running" if concl is None else _concl_state(word)},
            "cycle": _cycle_cell(sha, prs, by_pr) if cycles_ok
            else {"state": "unavailable", "text": "unavailable", "href": ""},
        })
    dropped = dep.get("dropped") if isinstance(dep, dict) else 0
    notes = []
    unread = bad + (dropped if _int(dropped) else 0)
    if unread:
        notes.append(f"{unread} row{'' if unread == 1 else 's'} unreadable, not shown.")
    if not cycles_ok:
        notes.append("cycle links unavailable: loop.json could not be read.")
    return {**base, "state": "ok", "reason": "", "rows": out, "notes": notes}


# ------------------------------------------------------------------ build

def _blank(state: str, reason: str) -> dict:
    """Every key `build` returns, empty, so the template never meets a missing one."""
    donut = _donut("unavailable", reason, DEFAULT_APP_DAYS, {}, [], None, datetime.now(timezone.utc))
    return {
        "state": state, "reason": reason, "as_of": "", "as_of_iso": "", "stale": False,
        "window": _window({}, None, "unavailable"),
        "donut": donut,
        "table": {"state": "unavailable", "reason": reason, "rows": [], "n_all": 0, "filter": "all",
                  "filters": [], "paused": {"state": "unavailable", "label": "Paused: unavailable",
                                            "why_text": "", "read_text": "", "note": ""},
                  "hidden_note": "", "empty_text": reason},
        "deployments": {"state": "unavailable", "reason": reason, "label": "", "sub": "",
                        "rows": [], "notes": []},
    }


def build(ops, runs_doc, loop_doc, *, flt: str = "all", now=None) -> dict:
    """The Workflows tab's three panels. Never raises.

    `runs_doc` is the parsed workflow-runs.json and `loop_doc` the RAW parsed loop.json
    (either may be None); `flt` is a key from `pick_filter`."""
    try:
        now = _now(ops, now)
        flt = flt if flt in _FILTER_KEYS else "all"
        state, reason = _file_state(runs_doc)
        win = _window(ops, runs_doc, state)
        rows, reads = _collect(ops, runs_doc, state, win["days"], now)
        gen = runs_doc.get("generated_at") if isinstance(runs_doc, dict) else None
        age = _age(gen if isinstance(gen, str) else None, now)
        known = bool(gen) and age["hours"] is not None
        out = {
            "state": state, "reason": reason,
            "as_of": f"as of {age['text']}" if known else "",
            "as_of_iso": (_stamp(gen, now) or ("", "", "", ""))[3] if known else "",
            "stale": bool(age["stale"]) if known else False,
            "window": win,
            "donut": _donut(state, reason, win["days"], reads, rows, runs_doc, now),
            "table": _table(state, reason, win["days"], rows, runs_doc, flt, now),
            "deployments": None,
        }
        try:
            out["deployments"] = _deployments(state, runs_doc, loop_doc, now)
        except Exception as exc:  # noqa: BLE001 - the donut and table must still render
            log.warning("Deployments could not be computed: %s", exc)
            out["deployments"] = _blank("unavailable", "could not be computed")["deployments"]
        return out
    except Exception as exc:  # noqa: BLE001 - last resort: the page must render
        log.warning("Workflows tab could not be computed: %s", exc)
        return _blank("unavailable", "unavailable: could not be computed")
