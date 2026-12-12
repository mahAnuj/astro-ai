"""The Agents tab's roster and per-loop reliability scorecards on /admin/ops (#1133 slice 5).

PURE, and it READS NOTHING of its own: `build(ops, agents_now, loop_doc, lessons_doc, grp=, now=)`
takes the dict `ops_data.snapshot()` already assembled, the "Agents right now" snapshot, the RAW
parsed `loop.json` and the parsed `lessons.json`. The route fetches the two files through
`ops_data._fetch` (300 s in-process cache), so the tab adds 0 GitHub calls, 0 GCS ops and 0 LLM
tokens. The template gets a FULLY PRE-COMPUTED dict, every key present in every state, and does
no arithmetic (the `ops_workflows` / `ops_kpis` rule).

WHY THE RAW loop.json: `ops["loop"]["rows"]` has `verify_*`, `merge_*` and `qa_verdict_*`
stripped (`ops_data.EVIDENCE_KEYS`), and the regression rate needs `verify_conclusion`.

THE CONTEXT KEY. `routes/admin.py` passes this dict to `admin_ops.html` as `agents_tab`, and only
on `?tab=agents` (None on the other six tabs). Shape, top level:
  state        "ok" | "unavailable" | "invalid"   (the scorecards; the roster has its own)
  reason       "" or one sentence saying why not ok
  window       {days, label, ends_text, ends_iso, note, links:[{days, label, href, current}]}
  roster       {state, reason, rows:[{id, name, group, state, state_word,
                last:{text, iso, source}, url}], n_all, filters:[{key, label, count, href,
                current}], filter, empty_text}
  loops        [{key, label, what, n, calls_text, metrics:[{key, label, state, value_text,
                n_text, window_text, definition, per_agent}]}]   ([] unless state is ok)
  unclassified {n, text}       cycles whose kind is not one of the four cards
  skipped      {n, text}       rows with no readable start time, or not an object
  regression_repo {state, reverts, vp_failed, window, reverts_text, vp_text, text, source}
  billing_note, sources[]
A metric `state` is one of ok | few | nm | na | unavail, a closed set the template styles
from. Every href is `?tab=agents&...` or `https://github.com/<GH_REPO>/...`.

LOOPS ARE `kind`, NEVER POOLED. Ranked cycles, issue cycles, QA rounds and PR-fix cycles differ
in what a task is, in minutes (the median is 36.9 / 14.2 / 6.8 for the first three) and in
outcome vocabulary, so there is no "all loops" figure anywhere. A row whose kind is none of the
four is counted in one sentence and in no card.

NOT MEASURABLE PER AGENT, BY CONSTRUCTION. The build-side agents run inside one `agent-work`
job and `agents_called` counts calls, not outcomes, so success, first-pass, retry, human
intervention, regression and cost exist per LOOP and nowhere finer. Every metric carries
`per_agent = PER_AGENT` and the roster prints last activity only.

NULL IS NEVER ZERO. A denominator of 0 reads "not measurable"; a count that cannot be read
reads "unavailable"; a rate under `ops_kpis.MIN_N` rows is printed as "k of n" with the words
"a count, not a rate". No metric carries a good/bad colour: no source states a benchmark, and
none is invented here.

NEVER RAISES. The roster and the scorecards fail independently; `build` ends in a last-resort
try/except that returns the fully-keyed unavailable dict.
"""
from __future__ import annotations

import logging
import re
import statistics
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode

from astro_ai import agent_status
from astro_ai.ops_data import APP_WINDOWS, DEFAULT_APP_DAYS, GH_REPO, _dict_rows, _ist
from astro_ai.ops_kpis import MIN_N, _TOKEN_FIELDS, _first_verdicts, _is_int, _num

log = logging.getLogger(__name__)

#: The collector's kinds that get a card, in display order. `unknown` is the collector's own
#: "could not tell" and has no card. Tied to `collect_loop_measurements.KINDS` by a test, not
#: an import: the Docker image copies only `src/`.
KINDS = ("ranked", "issue", "qa-round", "fix-pr")
LOOPS = {
    "ranked": ("Ranked build cycles", "A build cycle that picks its own work: project-manager "
               "ranks the backlog and the cycle builds the top issue."),
    "issue": ("Issue build cycles", "A build cycle dispatched at one named issue."),
    "qa-round": ("QA rounds", "A cycle that judges one PR and writes a PASS or FAIL verdict."),
    "fix-pr": ("PR-fix cycles", "A cycle that fixes the findings on an open PR."),
}
#: THE one place "success" is defined, per loop. fix-pr has none: the collector files a
#: successful fix run as `nothing`, so its success cannot be read from the file.
SUCCESS_OUTCOME = {"ranked": "shipped", "issue": "shipped", "qa-round": "judged"}
_SUCCESS_UNIT = {"ranked": "cycles", "issue": "cycles", "qa-round": "rounds", "fix-pr": "cycles"}

PER_AGENT = "not measurable per agent"

#: The single source of every metric sentence on the page. The first-pass and cost sentences
#: reuse the wording of `ops_kpis.DEFINITIONS` (a test pins the shared phrases).
DEFINITIONS = {
    "success": ("Cycles (or rounds) of this loop whose outcome is the loop's success outcome, "
                "out of every one in the window: shipped for ranked and issue cycles, judged for "
                "QA rounds. A cycle that stood down (nothing), left a PR open or failed is not a "
                "success, and a stand-down is not counted as a failure."),
    "first_pass": ("Of the distinct PRs this loop shipped in the window that have a recorded QA "
                   "verdict, the share whose first verdict was PASS. A PR with no recorded "
                   "verdict is left out and counted separately. The verdict list covers the last "
                   "30 days and carries no dates."),
    "failure": ("Cycles whose run concluded failure or whose outcome is failed, out of every "
                "cycle of this loop in the window. A cancelled run is a superseded one: it is "
                "never counted as a failure and is shown beside the rate."),
    "retry": ("How often a run of this loop had to be re-run. loop.json records no run attempt, "
              "and one workflow (agent-work) serves all four loops, so it cannot be split per "
              "loop."),
    "minutes": ("The median of the run length in minutes over this loop's cycles in the window, "
                "from the run's start to its end."),
    "human": ("Of the PRs this loop shipped, the share that someone outside the loop finished "
              "(owner_helped true). A cycle where the collector could not read it is left out and "
              "counted as not read, never as no."),
    "regression": ("Of the cycles this loop shipped whose merge commit's verify-production run "
                   "finished, the share where it concluded failure. Counted per cycle row, so two "
                   "rows on one PR count twice. A cancelled or unread verify run is left out and "
                   "counted as not judged."),
    "cost": ("List-price Claude cost of this loop's measured runs in the window divided by the "
             "successes it produced (distinct PRs shipped; judged rounds for QA). Runs with no "
             "token data are left out and counted. List price, not spend: the loop runs on a "
             "flat subscription. The QA rounds that judge a build's PRs are in the QA-round "
             "card, so a build card understates the end-to-end cost."),
}
LABELS = {"success": "Task success", "first_pass": "First-pass QA", "failure": "Failure rate",
          "retry": "Retry rate", "minutes": "Median minutes", "human": "Human intervention",
          "regression": "Regression rate", "cost": "Cost per successful task"}
_ORDER = tuple(LABELS)

SOURCES = ("measurements/loop.json", "measurements/lessons.json", "measurements/agents.json",
           "measurements/cost.json")
_REPO_URL = f"https://github.com/{GH_REPO}/"
_GROUP_KEY = re.compile(r"[a-z]{1,16}")
_ACTIVE = ("running", "building", "queued", "standby")
_KNOWN_AGENTS = frozenset(a[0] for a in agent_status.AGENTS)
_MAX_CALLS_LISTED = 12


def pick_group(raw, present) -> str:
    """The roster filter for a raw `?grp=` value; never raises. Membership in the groups
    actually present and nothing else: an unknown value is "all" and is never echoed."""
    try:
        key = str(raw or "").strip().lower()
    except Exception:  # noqa: BLE001 - an object whose __str__ raises is still just unknown
        return "all"
    return key if key in present else "all"


def _unit(d: int) -> str:
    return f"{d} day" + ("" if d == 1 else "s")


def _href(days: int, grp: str = "all") -> str:
    q = [("tab", "agents"), ("window", days)] + ([("grp", grp)] if grp != "all" else [])
    return "?" + urlencode(q)


# ----------------------------------------------------------------- window

def _window(ops, end, grp: str) -> dict:
    """Rolling last N x 24 h ending at loop.json's `generated_at` (the `ops_workflows` rule).
    N is the page's validated `app_days`; a picked day cannot apply to a rolling window, so it
    falls back to the default and the panel says so."""
    app = ops.get("app") if isinstance(ops, dict) else None
    picked = bool(isinstance(app, dict) and app.get("day"))
    want = ops.get("app_days") if isinstance(ops, dict) else None
    note = ""
    if picked:
        days = DEFAULT_APP_DAYS
        note = ("The picked day does not apply here: the scorecards are rolling windows ending "
                "at collection time.")
    elif _is_int(want) and want in APP_WINDOWS:
        days = want
    else:
        days = DEFAULT_APP_DAYS
    ends_text = (end.strftime("%Y-%m-%d %H:%M") + " IST") if end else ""
    iso = end.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if end else ""
    return {"days": days, "label": f"last {_unit(days)}", "ends_text": ends_text, "ends_iso": iso,
            "note": note,
            "links": [{"days": d, "label": _unit(d), "href": _href(d, grp), "current": d == days}
                      for d in APP_WINDOWS]}


# ---------------------------------------------------------------- metrics

def _metric(key: str, state: str, value_text: str, n_text: str, win_text: str) -> dict:
    return {"key": key, "label": LABELS[key], "state": state, "value_text": value_text,
            "n_text": n_text, "window_text": win_text, "definition": DEFINITIONS[key],
            "per_agent": PER_AGENT}


def _ratio(key: str, num: int, den: int, unit: str, win_text: str, extra: str = "") -> dict:
    """A rate. 0 rows is "not measurable", never 0%; under MIN_N rows it is a count."""
    if den == 0:
        return _metric(key, "nm", "not measurable", f"n = 0 {unit}{extra}", win_text)
    if den < MIN_N:
        return _metric(key, "few", f"{num} of {den}",
                       f"n = {den} {unit}; n < {MIN_N}: a count, not a rate{extra}", win_text)
    return _metric(key, "ok", f"{num * 100 / den:.1f}%", f"{num} of {den} {unit}{extra}", win_text)


def _na(key: str, why: str, win_text: str) -> dict:
    return _metric(key, "na", "does not apply", why, win_text)


def _nm(key: str, why: str, win_text: str) -> dict:
    return _metric(key, "nm", "not measurable", why, win_text)


def _unavail(key: str, why: str, win_text: str) -> dict:
    return _metric(key, "unavail", "unavailable", why, win_text)


def _is_failure(r: dict) -> bool:
    if r.get("conclusion") == "cancelled":
        return False
    return r.get("conclusion") == "failure" or r.get("outcome") == "failed"


def _pr(r: dict):
    return r["pr"] if _is_int(r.get("pr")) and r["pr"] > 0 else None


def _cost_of(r: dict):
    """The row's list-price cost when it is MEASURED (all four token fields int, cost a finite
    non-negative number), else None. An unmeasured run is excluded, never costed at $0."""
    if not all(_is_int(r.get(k)) for k in _TOKEN_FIELDS):
        return None
    c = _num(r.get("cost_list_usd"))
    return c if c is not None and c >= 0 else None


def _success(kind, rows, wt) -> dict:
    want = SUCCESS_OUTCOME.get(kind)
    if want is None:
        return _nm("success", "the collector files a successful fix run as nothing, so a "
                   "success cannot be told from a stand-down", wt)
    return _ratio("success", sum(1 for r in rows if r.get("outcome") == want), len(rows),
                  _SUCCESS_UNIT[kind], wt)


def _first_pass(kind, rows, first, why, wt) -> dict:
    if kind in ("qa-round", "fix-pr"):
        return _na("first_pass", "this loop produces verdicts rather than receiving them", wt)
    if first is None:
        return _unavail("first_pass", f"unavailable: {why}", wt)
    prs = {_pr(r) for r in rows if r.get("outcome") == "shipped"} - {None}
    judged = {p for p in prs if p in first}
    passed = sum(1 for p in judged if first[p] == "PASS")
    return _ratio("first_pass", passed, len(judged), "PRs", wt,
                  f"; {len(prs) - len(judged)} had no verdict")


def _failure(kind, rows, wt) -> dict:
    cancelled = sum(1 for r in rows if r.get("conclusion") == "cancelled")
    return _ratio("failure", sum(1 for r in rows if _is_failure(r)), len(rows),
                  _SUCCESS_UNIT[kind], wt, f"; {cancelled} cancelled, not in the rate")


def _retry(wt) -> dict:
    return _nm("retry", "not measurable per loop: loop.json has no run attempt", wt)


def _minutes(kind, rows, wt) -> dict:
    vals = [m for m in (_num(r.get("minutes")) for r in rows) if m is not None and m >= 0]
    if not vals:
        return _nm("minutes", "n = 0: no cycle has a readable run length", wt)
    med = f"{statistics.median(vals):.1f} min"
    state, extra = ("ok", "") if len(vals) >= MIN_N else ("few", f"; n < {MIN_N}: too few for a stable median")
    return _metric("minutes", state, med,
                   f"n = {len(vals)} of {len(rows)} {_SUCCESS_UNIT[kind]}{extra}", wt)


def _human(kind, rows, wt) -> dict:
    if kind not in ("ranked", "issue"):
        return _na("human", "owner_helped is recorded on shipped build cycles only", wt)
    shipped = [r for r in rows if r.get("outcome") == "shipped"]
    read = [r["owner_helped"] for r in shipped if r.get("owner_helped") is True
            or r.get("owner_helped") is False]
    return _ratio("human", sum(1 for v in read if v is True), len(read), "shipped cycles", wt,
                  f"; {len(shipped) - len(read)} not read")


def _regression(kind, rows, wt) -> dict:
    if kind not in ("ranked", "issue"):
        return _na("regression", "a merge commit is recorded on shipped build cycles only", wt)
    shipped = [r for r in rows if r.get("outcome") == "shipped"]
    judged = [r for r in shipped if r.get("verify_conclusion") in ("success", "failure")]
    return _ratio("regression", sum(1 for r in judged if r["verify_conclusion"] == "failure"),
                  len(judged), "shipped cycles", wt, f"; {len(shipped) - len(judged)} not judged")


def _cost(kind, rows, wt) -> dict:
    if kind not in SUCCESS_OUTCOME:
        return _nm("cost", "this loop has no readable success to divide by", wt)
    costs = [c for c in (_cost_of(r) for r in rows) if c is not None]
    if kind == "qa-round":
        den, unit = sum(1 for r in rows if r.get("outcome") == "judged"), "judged rounds"
    else:
        den = len({_pr(r) for r in rows if r.get("outcome") == "shipped"} - {None})
        unit = "PRs shipped"
    measured = f"; {len(costs)} of {len(rows)} runs measured" + ("; a floor" if len(costs) < len(rows) else "")
    if not costs:
        return _nm("cost", f"no run in this window has token data{measured}", wt)
    if den == 0:
        return _nm("cost", f"n = 0 {unit}{measured}", wt)
    total = sum(costs)
    state = "ok" if den >= MIN_N else "few"
    few = "" if den >= MIN_N else f"; n < {MIN_N}: a figure from {den} {unit}"
    return _metric("cost", state, f"${total / den:,.2f}",
                   f"${total:,.2f} list price over {den} {unit}{measured}{few}", wt)


def _calls_text(rows) -> str:
    """Agent calls summed over the card's rows. Calls, not outcomes. Only ids from the static
    agent list are printed; every other key from the file is folded into one count."""
    tot: dict[str, int] = {}
    other = 0
    for r in rows:
        calls = r.get("agents_called")
        if not isinstance(calls, dict):
            continue
        for k, v in calls.items():
            if not _is_int(v) or v < 0:
                continue
            if isinstance(k, str) and k in _KNOWN_AGENTS:
                tot[k] = tot.get(k, 0) + v
            else:
                other += v
    top = sorted(tot.items(), key=lambda kv: (-kv[1], kv[0]))[:_MAX_CALLS_LISTED]
    parts = [f"{k} {v}" for k, v in top if v]
    if other:
        parts.append(f"other agents {other}")
    return ("calls, not outcomes: " + ", ".join(parts)) if parts else "no agent calls recorded"


# ------------------------------------------------------------- scorecards

def _split(loop_doc, end, days: int):
    """({kind: rows}, n_unclassified, n_skipped, n_in_window) for the rows in the window."""
    cutoff = end - timedelta(days=days)
    raw = loop_doc.get("rows")
    by_kind = {k: [] for k in KINDS}
    unclassified = skipped = 0
    for r in raw:
        if not isinstance(r, dict):
            skipped += 1
            continue
        t = _ist(r.get("started")) if isinstance(r.get("started"), str) else None
        if t is None:
            skipped += 1
            continue
        if t < cutoff:                  # a row exactly `days` before the end is IN the window
            continue
        k = r.get("kind")
        if isinstance(k, str) and k in by_kind:
            by_kind[k].append(r)
        else:
            unclassified += 1
    return by_kind, unclassified, skipped


def _plural(n: int, one: str, many: str) -> str:
    return one if n == 1 else many


def _scorecards(ops, loop_doc, win: dict, end) -> dict:
    """{state, reason, loops, unclassified, skipped}"""
    by_kind, unclassified, skipped = _split(loop_doc, end, win["days"])
    first, why = None, "agents.json not read"
    try:
        first, why = _first_verdicts(ops if isinstance(ops, dict) else {})
    except Exception as exc:  # noqa: BLE001 - one metric unavailable, the rest still render
        log.warning("first-pass verdicts could not be read: %s", exc)
    base_wt = f"{win['label']} to {win['ends_text']}"
    loops = []
    for kind in KINDS:
        rows = by_kind[kind]
        wt = base_wt
        fp_wt = base_wt + "; the verdict list is 30 days and undated"
        by = {
            "success": _success(kind, rows, wt),
            "first_pass": _first_pass(kind, rows, first, why, fp_wt),
            "failure": _failure(kind, rows, wt),
            "retry": _retry(wt),
            "minutes": _minutes(kind, rows, wt),
            "human": _human(kind, rows, wt),
            "regression": _regression(kind, rows, wt),
            "cost": _cost(kind, rows, wt),
        }
        label, what = LOOPS[kind]
        loops.append({"key": kind, "label": label, "what": what, "n": len(rows),
                      "calls_text": _calls_text(rows), "metrics": [by[k] for k in _ORDER]})
    return {
        "loops": loops,
        "unclassified": {"n": unclassified, "text": (
            f"{unclassified} {_plural(unclassified, 'cycle carries', 'cycles carry')} no recorded "
            "kind and "
            f"{_plural(unclassified, 'is', 'are')} in none of the cards." if unclassified
            else "Every cycle in the window carries a kind.")},
        "skipped": {"n": skipped, "text": (
            f"{skipped} {_plural(skipped, 'row', 'rows')} in loop.json had no readable start "
            "time and could not be placed in the window." if skipped else "")},
    }


# --------------------------------------------------------- repo-wide line

def _count(errors, key: str):
    v = errors.get(key) if isinstance(errors, dict) else None
    return len(v) if isinstance(v, list) else None


def _regression_repo(lessons_doc) -> dict:
    """Repo-wide reverts and failed verify-production runs from lessons.json. These lists name
    no loop, kind or PR, so the line is labelled repo-wide and attributed to no card. An
    absent list is "unavailable", never 0."""
    errors = lessons_doc.get("errors") if isinstance(lessons_doc, dict) else None
    reverts, vp = _count(errors, "reverts"), _count(errors, "verify_production_failed")
    wd = lessons_doc.get("window_days") if isinstance(lessons_doc, dict) else None
    window = wd if _is_int(wd) and wd > 0 else None
    span = f"the last {window} days" if window else "the file's own window"
    r_text = (f"{reverts} {_plural(reverts, 'revert', 'reverts')}" if reverts is not None
              else "reverts: unavailable")
    v_text = (f"{vp} failed verify-production {_plural(vp, 'run', 'runs')}" if vp is not None
              else "failed verify-production runs: unavailable")
    return {
        "state": "ok" if reverts is not None or vp is not None else "unavailable",
        "reverts": reverts, "vp_failed": vp, "window": window,
        "reverts_text": r_text, "vp_text": v_text,
        "text": (f"Repo-wide, not attributable to a loop: {r_text}; {v_text}, over {span}. "
                 "The failed-run count covers every verify-production run, not only those after "
                 "an agent-work merge, so it differs from the per-loop regression rate."),
        "source": "measurements/lessons.json",
    }


def _billing_note(ops) -> str:
    cost = ops.get("cost") if isinstance(ops, dict) else None
    rows = _dict_rows(cost.get("rows")) if isinstance(cost, dict) else []
    for r in rows:
        basis, usd = r.get("basis"), _num(r.get("monthly_usd"))
        if isinstance(basis, str) and "flat" in basis and usd is not None:
            return (f"billed: flat ${usd:,.0f}/month, per-run cost not separable "
                    "(cost.json); the cost rows above are list price")
    return "billing basis unavailable (cost.json not read)"


# ----------------------------------------------------------------- roster

def _group_key(g) -> str:
    return g if isinstance(g, str) and _GROUP_KEY.fullmatch(g) else "other"


def _last(card: dict, by_agent) -> dict:
    """Last activity. A running card is "now". Otherwise the later of the card's own time (the
    status snapshot) and the agent's last `agent-work` cycle from loop.json."""
    state = card.get("state")
    if state in _ACTIVE:
        return {"text": "now", "iso": "", "source": "status snapshot"}
    cands = []
    at = _ist(card.get("at")) if isinstance(card.get("at"), str) else None
    if at:
        cands.append((at, "status snapshot", ""))
    entry = by_agent.get(card.get("id")) if isinstance(by_agent, dict) else None
    if isinstance(entry, dict):
        st = _ist(entry.get("last_started")) if isinstance(entry.get("last_started"), str) else None
        if st:
            iss = entry.get("last_issue")
            cands.append((st, "agent-work cycle",
                          f" for #{iss}" if _is_int(iss) and iss > 0 else ""))
    if not cands:
        return {"text": "no recorded activity", "iso": "", "source": ""}
    t, src, extra = max(cands, key=lambda c: c[0])
    return {"text": f"{t.strftime('%Y-%m-%d %H:%M')} IST{extra}",
            "iso": t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "source": src}


def _roster(agents_now, loop_doc, grp_raw, days: int) -> tuple[dict, str]:
    """(roster, picked group key)."""
    cards = _dict_rows(agents_now.get("agents") if isinstance(agents_now, dict) else None)
    by_agent = None
    if isinstance(loop_doc, dict) and isinstance(loop_doc.get("agents"), dict):
        by_agent = loop_doc["agents"].get("by_agent")
    rows = []
    for c in cards:
        cid, name = c.get("id"), c.get("name")
        if not isinstance(cid, str) or not isinstance(name, str):
            continue
        group = _group_key(c.get("group"))
        state = c.get("state") if c.get("state") in agent_status.STATES else "unavailable"
        url = c.get("url")
        rows.append({
            "id": cid[:40], "name": name[:40], "group": group,
            "state": state, "state_word": state,
            "last": _last(c, by_agent),
            "url": url if isinstance(url, str) and url.startswith(_REPO_URL) else "",
        })
    present = [g for g in agent_status.GROUPS if any(r["group"] == g for r in rows)]
    if any(r["group"] == "other" for r in rows):
        present.append("other")
    grp = pick_group(grp_raw, present)
    shown = rows if grp == "all" else [r for r in rows if r["group"] == grp]
    filters = [{"key": "all", "label": f"All: {len(rows)}", "count": len(rows),
                "href": _href(days), "current": grp == "all"}]
    for g in present:
        n = sum(1 for r in rows if r["group"] == g)
        filters.append({"key": g, "label": f"{g}: {n}", "count": n,
                        "href": _href(days, g), "current": grp == g})
    return {
        "state": "ok" if rows else "unavailable",
        "reason": "" if rows else "no agent cards could be read",
        "rows": shown, "n_all": len(rows), "filters": filters, "filter": grp,
        "empty_text": "" if shown else "No agent cards were read.",
    }, grp


# ------------------------------------------------------------------ build

def _blank(state: str, reason: str) -> dict:
    """Every key `build` returns, empty, so the template never meets a missing one."""
    return {
        "state": state, "reason": reason, "window": _window({}, None, "all"),
        "roster": {"state": "unavailable", "reason": reason, "rows": [], "n_all": 0,
                   "filters": [], "filter": "all", "empty_text": reason},
        "loops": [], "unclassified": {"n": 0, "text": ""}, "skipped": {"n": 0, "text": ""},
        "regression_repo": _regression_repo(None), "billing_note": _billing_note(None),
        "sources": list(SOURCES),
    }


def _scorecard_state(loop_doc, end) -> tuple[str, str]:
    if not isinstance(loop_doc, dict):
        return "unavailable", "loop.json could not be read"
    if not isinstance(loop_doc.get("rows"), list):
        return "invalid", "loop.json has no rows list"
    if end is None:
        return "unavailable", "loop.json has no readable collection time, so no window can be drawn"
    return "ok", ""


def build(ops, agents_now, loop_doc, lessons_doc, *, grp="all", now=None) -> dict:
    """The Agents tab's roster and scorecards. Never raises.

    `loop_doc` is the RAW parsed loop.json and `lessons_doc` the parsed lessons.json (either
    may be None); `grp` is the raw `?grp=` value."""
    try:
        if not isinstance(now, datetime):
            now = datetime.now(timezone.utc)
        gen = loop_doc.get("generated_at") if isinstance(loop_doc, dict) else None
        end = _ist(gen) if isinstance(gen, str) else None
        state, reason = _scorecard_state(loop_doc, end)
        out = _blank(state, reason)
        out["window"] = _window(ops, end, "all")
        try:
            roster, picked = _roster(agents_now, loop_doc, grp, out["window"]["days"])
            out["roster"] = roster
            out["window"] = _window(ops, end, picked)
        except Exception as exc:  # noqa: BLE001 - the scorecards must still render
            log.warning("Agent roster could not be computed: %s", exc)
            out["roster"]["reason"] = out["roster"]["empty_text"] = "could not be computed"
        if state == "ok":
            try:
                out.update(_scorecards(ops, loop_doc, out["window"], end))
            except Exception as exc:  # noqa: BLE001 - the roster must still render
                log.warning("Loop scorecards could not be computed: %s", exc)
                out["state"], out["reason"] = "unavailable", "the scorecards could not be computed"
        try:
            out["regression_repo"] = _regression_repo(lessons_doc)
            out["billing_note"] = _billing_note(ops)
        except Exception as exc:  # noqa: BLE001
            log.warning("Agents footer could not be computed: %s", exc)
        return out
    except Exception as exc:  # noqa: BLE001 - last resort: the page must render
        log.warning("Agents tab could not be computed: %s", exc)
        return _blank("unavailable", "unavailable: could not be computed")
