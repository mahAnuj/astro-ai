"""The Cycle Detail page's data, /admin/ops/cycle/<run_id> (#1133 slice 3a).

PURE, and it READS NOTHING of its own: `build(run, doc, lessons, now)` takes the parsed
`loop.json` and `lessons.json` the route fetched through `ops_data._fetch` (300 s in-process
cache, never the GitHub API), so the page adds 0 GitHub reads, 0 LLM tokens and 0 storage.
It returns a FULLY PRE-COMPUTED dict, every key present in every state, and the template
does no arithmetic (the `ops_activity` / `ops_loop_health` rule).

ONE CYCLE IS ONE `agent-work` ROW of `loop.json`; its `run` is the cycle id. A workflow run
that is not an agent-work row (a failed `agent-measure`, say) has no cycle, so it is
`notfound` here and never linked from anywhere.

THREE STATES, `state`: `ok`; `notfound` (loop.json read, rows is a list, no agent-work row
has this run: the route answers 404); `unavailable` (loop.json unreadable: the route answers
200 with a short page, never a 5xx, which `http_errors` would book against the route).

MISSING IS NEVER INFERRED. Each EVIDENCE field reads in one of FIVE kinds, each its own word:
  value       the file holds a well-formed value
  absent      the key is not in the row: "not collected for this cycle" (the collector has
              not written it yet: a PR that is still open, or not collected so far)
  na          the cycle has no PR (3b, #1652): evidence belongs to a PR, so there is nothing to
              collect; "not applicable", never "not collected"
  null        the key is there and null: "none on record" (read, none found)
  unreadable  the key holds something that fails its check (a SHA that is not 40 lowercase
              hex, a login outside GitHub's alphabet, a non-bool flag): never shown, never
              a link, so a hostile value in the file cannot reach an href
A stage is never drawn green on absence. Deployment is its own row, "not recorded" (slice 4),
kept apart from Verification and Outcome.

THE HUMAN LINE IS ITS OWN LINE. `owner_helped` True is "a person merged or committed", and
nothing here calls such a cycle autonomous (PDF section 10).

NO ROW STRING REACHES AN HREF. Links are built from `GH_REPO` plus a positive int, a
40-hex SHA, or a lessons URL matching `_COMMENT_URL`; in-app links are `/admin/ops/cycle/`
plus a positive int. Logins are text only.

BOUNDED BY CONSTANTS, NOT BY DATA: `RELATED` sibling cycles, `QA_EVENTS` QA-round events,
`_text` caps on every string.

NEVER RAISES. `build` ends in a last-resort try/except returning the `unavailable` dict.
"""
from __future__ import annotations

import logging
import math
import re
from datetime import datetime, timedelta, timezone

from astro_ai.ops_activity import (
    RUN_ID_DIGITS, _KIND_LABELS, _OUTCOMES, _actions_run_url, _cycle_id, _issue_url, _pos_int,
    _pull_url, _stamp, _text,
)
from astro_ai.ops_data import GH_REPO, _dict_rows, _ist
from astro_ai.ops_loop_health import _word

log = logging.getLogger(__name__)

RELATED = 10
QA_EVENTS = 5

_RUN_ID = re.compile(rf"[1-9][0-9]{{0,{RUN_ID_DIGITS - 1}}}")
_SHA = re.compile(r"[0-9a-f]{40}")
_LOGIN = re.compile(r"[A-Za-z0-9-]{1,39}(\[bot\])?")
_CONCL = re.compile(r"[a-z_]{1,24}")
# The prefix comes from `_issue_url` so no host literal sits in a regex (verify_egress reads
# an escaped `github\.com` as an unlisted host) and the page cannot disagree with its own links.
_COMMENT_URL = re.compile(re.escape(_issue_url(1)[:-1]) + r"(\d+)#issuecomment-\d+")

#: The three missing words. Distinct on purpose: "not collected" is the collector's gap,
#: "none on record" is a read that found nothing, "unreadable" is a value the file holds
#: and this page refuses to show. `NA` is not a missing word: nothing is owed (no PR).
ABSENT = "missing: not collected for this cycle"
NA = "not applicable: this cycle has no PR"
NULL = "missing: none on record"
UNREADABLE = "missing: unreadable value in the file"
NO_TIME = "no readable time"

#: Evidence, grouped as the page shows it: (title, [(key, label, check)]).
SECTIONS: tuple[tuple[str, tuple[tuple[str, str, str], ...]], ...] = (
    ("QA binding", (
        ("qa_verdict_sha", "QA verdict bound to commit", "sha"),
        ("qa_verdict_id", "QA verdict comment", "comment"),
        ("qa_verdict_at", "QA verdict time", "time"),
        ("qa_verdict_by", "QA verdict author", "login"),
    )),
    ("Merge", (
        ("pr_head_sha", "PR head commit", "sha"),
        ("merge_sha", "Merge commit", "sha"),
        ("merged_at", "Merged at", "time"),
        ("merged_by", "Merged by", "login"),
        ("merge_via", "Merged via", "via"),
        ("chief_cleared", "Chief clearance", "bool"),
    )),
    ("Verification", (
        ("verify_run", "verify-production run", "run"),
        ("verify_conclusion", "Run conclusion", "concl"),
        ("verify_at", "Run completed", "time"),
    )),
)

#: loop.json `owner_helped` -> (state, word, text). Never the word "autonomous".
_HUMAN = {
    True: ("watch", "a person helped", "a person merged or committed"),
    False: ("info", "loop identities only", "only loop identities"),
    None: ("unavailable", "not recorded", "not recorded"),
}

#: lessons.json verdict -> state. The word is the verdict itself, lower-cased: this page
#: does not interpret the analyst's vocabulary.
#: MET_QUALIFIED is "MET ... NOT met" (#528): not a plain pass, so it is watch, never ok.
_VERDICTS = {"HIT": "ok", "PASS": "ok", "MET": "ok", "MET_QUALIFIED": "watch",
             "MISS": "bad", "PENDING": "watch", "UNSCOREABLE": "info", "OTHER": "info"}

#: Tie-break for two events at the same second: the order things happen in.
_STAGE_ORDER = {"started": 0, "ended": 1, "qa-round": 2, "qa-verdict": 3, "merged": 4, "verified": 5}


def parse_run_id(raw) -> int | None:
    """The run id in `raw`, else None. Digits 1-9 then up to 17 more, nothing else: letters,
    0, a sign, a decimal point, 40 digits and unicode digits are all None. Never echoes."""
    if not isinstance(raw, str) or not _RUN_ID.fullmatch(raw):
        return None
    return int(raw)


def _cycle_path(n: int) -> str:
    return f"/admin/ops/cycle/{n}"


def _minutes(v) -> float | None:
    return float(v) if (isinstance(v, (int, float)) and not isinstance(v, bool)
                        and math.isfinite(v) and v >= 0) else None


def _outcome_of(r: dict) -> tuple[str, str]:
    """(state, word); `.get` on a list or dict value would raise (unhashable), so only a str
    is looked up. Anything not in the table is unavailable, never a green."""
    o = r.get("outcome")
    return _OUTCOMES.get(o, ("unavailable", "outcome not recognised")) if isinstance(o, str) \
        else ("unavailable", "outcome not recognised")


def _kind_of(r: dict) -> str | None:
    k = r.get("kind")
    return _KIND_LABELS.get(k) if isinstance(k, str) else None


def _is_cycle(r) -> bool:
    return isinstance(r, dict) and r.get("workflow") == "agent-work" and _cycle_id(r.get("run")) is not None


def cycle_for_pr(rows) -> dict[int, int]:
    """{pr: run} where `run` is the earliest-STARTED cycle that names the PR and is not a
    QA round (the cycle that opened it; later fix and QA rows are its siblings). A row with
    no readable `started` is never picked: it cannot be ordered, and the page does not guess."""
    best: dict[int, tuple] = {}
    for r in rows if isinstance(rows, list) else []:
        if not _is_cycle(r) or r.get("kind") == "qa-round":
            continue
        pr = _pos_int(r.get("pr"))
        dt = _ist(r.get("started"))
        if pr is None or dt is None:
            continue
        if pr not in best or dt < best[pr][0]:
            best[pr] = (dt, r["run"])
    return {pr: v[1] for pr, v in best.items()}


def annotate(rows, loop_rows, kind: str) -> list[dict]:
    """COPIES of the live `rows` that are dicts, each with `cycle` set when it has a cycle
    page. The live lists come from a shared in-process cache, so mutating one would leak
    one request's annotation into the next: every row is `{**r, ...}`, never edited in place.

    kind="shipped": `cycle` is the cycle that opened the row's `pr` (`cycle_for_pr`).
    kind="failed":  `cycle` is the row's own `run`, only if that run is an agent-work row in
                    `loop_rows`; a failed `agent-measure` run has no cycle and gets none."""
    by_pr = cycle_for_pr(loop_rows) if kind == "shipped" else {}
    known = {r["run"] for r in loop_rows if _is_cycle(r)} if kind == "failed" and isinstance(loop_rows, list) else set()
    out = []
    for r in rows if isinstance(rows, list) else []:
        if not isinstance(r, dict):
            continue
        c = dict(r)
        if kind == "shipped":
            n = by_pr.get(_pos_int(r.get("pr")))
        else:
            n = _pos_int(r.get("run")) if _pos_int(r.get("run")) in known else None
        if n is not None:
            c["cycle"] = n
        out.append(c)
    return out


# ----------------------------------------------------------------- evidence

def _field(key, label, kind, state, word, text, href="", iso="") -> dict:
    return {"key": key, "label": label, "kind": kind, "state": state, "word": word,
            "text": text, "href": href, "iso": iso}


def _missing(key, label, kind, text) -> dict:
    return _field(key, label, kind, "unavailable", "missing", text)


def _one_field(r: dict, key: str, label: str, check: str, now) -> dict:
    """One evidence field in exactly one of its five kinds; never raises."""
    if _pos_int(r.get("pr")) is None:
        # Evidence belongs to a PR. A cycle with none has nothing to collect, so "not
        # collected" would be a claim that the collector still owes it one (#1652). A value
        # found on such a row is not shown either; the collector's validator forbids one.
        return _field(key, label, "na", "info", "not applicable", NA)
    if key not in r:
        return _missing(key, label, "absent", ABSENT)
    v = r[key]
    if v is None:
        return _missing(key, label, "null", NULL)
    bad = _missing(key, label, "unreadable", UNREADABLE)
    ok = lambda text, href="", iso="": _field(key, label, "value", "ok", "recorded", text, href, iso)  # noqa: E731
    if check == "sha":
        if not isinstance(v, str) or not _SHA.fullmatch(v):
            return bad
        return ok(v[:12], f"https://github.com/{GH_REPO}/commit/{v}")
    if check == "login":
        return ok(v) if isinstance(v, str) and _LOGIN.fullmatch(v) else bad
    if check == "time":
        st = _stamp(v, now)
        return ok(f"{st[2]} IST", iso=st[3]) if st else bad
    if check == "comment":
        pr = _pos_int(r.get("pr"))
        n = _pos_int(v)
        if n is None:
            return bad
        return ok(f"comment {n}", f"{_pull_url(pr)}#issuecomment-{n}" if pr else "")
    if check == "run":
        n = _pos_int(v)
        return ok(f"run {n}", _actions_run_url(n)) if n else bad
    if check == "concl":
        return ok(v.replace("_", " ")) if isinstance(v, str) and _CONCL.fullmatch(v) else bad
    if check == "via":
        return ok(v) if v == "agent-merge" else bad
    if check == "bool":
        if not isinstance(v, bool):
            return bad
        return ok("cleared, bound to the head commit" if v else "no clearance evidence found")
    return bad


def _evidence(r: dict, now) -> dict:
    return {"sections": [{"title": title,
                          "rows": [_one_field(r, k, label, check, now) for k, label, check in fields]}
                         for title, fields in SECTIONS]}


def _deployment() -> dict:
    """Never inferred from the merge or from a verification: no per-deploy record exists."""
    return {"label": "Deployment", "state": "unavailable", "word": "missing",
            "text": "Deployment: not recorded per cycle (slice 4)"}


def _outcome(issue, lessons) -> dict:
    """The analyst verdict for the cycle's ISSUE (lessons.json holds one per issue, not per
    cycle, and the text says so). "not read" and "no verdict yet" are different words."""
    base = {"state": "unavailable", "word": "not read", "text": "outcome measurement: not read",
            "headline": "", "href": "", "iso": "", "at_ist": "",
            "scope": "an analyst verdict is per issue, not per cycle"}
    outs = lessons.get("outcomes") if isinstance(lessons, dict) else None
    if not isinstance(outs, list):
        return base
    if issue is None:
        return {**base, "state": "info", "word": "no issue",
                "text": "no issue on this cycle, so no analyst verdict applies"}
    row = next((o for o in _dict_rows(outs) if _pos_int(o.get("number")) == issue), None)
    if row is None:
        return {**base, "state": "info", "word": "no verdict yet",
                "text": f"no analyst verdict on record for #{issue} yet"}
    v = row.get("verdict")
    state = _VERDICTS.get(v) if isinstance(v, str) else None
    m = _COMMENT_URL.fullmatch(row.get("url")) if isinstance(row.get("url"), str) else None
    st = _stamp(row.get("at"), datetime.now(timezone.utc))
    return {**base, "state": state or "unavailable",
            "word": v.lower() if state else "not recognised",
            "text": (f"analyst verdict for #{issue}: {v.lower()}" if state
                     else f"analyst verdict for #{issue}: not recognised"),
            "headline": _text(row.get("headline"), 160),
            "href": row["url"] if m and int(m.group(1)) == issue else "",
            "iso": st[3] if st else "", "at_ist": f"{st[2]} IST" if st else ""}


# ------------------------------------------------------------------- build

def _times(r: dict, now):
    """(stamp for `started` or None, stamp for the end or None)."""
    st = _stamp(r.get("started"), now)
    m = _minutes(r.get("minutes"))
    if st is None or m is None:
        return st, None
    end = (st[0].astimezone(timezone.utc) + timedelta(minutes=m)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return st, _stamp(end, now)


def _event(stage, label, actor, state, word, st, href="") -> dict:
    dt, when, at_ist, iso = st if st else (None, "", "", "")
    return {"stage": stage, "label": label, "actor": actor, "state": state, "word": word,
            "when": when, "at_ist": at_ist, "iso": iso, "href": href, "_dt": dt}


def _concl_state(word: str) -> str:
    return "ok" if word == "success" else "bad" if word in ("failure", "timed out", "startup failure") else "watch"


def _events(r: dict, evidence: dict, siblings: list[dict], now) -> tuple[list, list]:
    start, end = _times(r, now)
    word = _word(r.get("conclusion"))
    trig = _text(r.get("trigger"), 40) or "trigger not recorded"
    ev = [_event("started", "Run started", trig, "info", "started", start)]
    if end is not None:
        ev.append(_event("ended", "Run ended", _text(r.get("workflow"), 40) or "workflow not recorded",
                         _concl_state(word), word, end))
    for s in siblings[:QA_EVENTS]:
        state, w = _outcome_of(s)
        ev.append(_event("qa-round", f"QA round, run {s['run']}", "agent-work", state, w,
                         _stamp(s.get("started"), now), _cycle_path(s["run"])))
    got = {f["key"]: f for sec in evidence["sections"] for f in sec["rows"]}

    def actor(key, default):
        return got[key]["text"] if got[key]["kind"] == "value" else default

    for stage, tkey, label, who, state, w in (
        ("qa-verdict", "qa_verdict_at", "QA verdict bound to a commit",
         actor("qa_verdict_by", "author not recorded"), "info", "verdict"),
        ("merged", "merged_at", "PR merged", actor("merged_by", "merger not recorded"),
         "info", "merged"),
        ("verified", "verify_at", "verify-production finished", "verify-production",
         _concl_state(got["verify_conclusion"]["text"]) if got["verify_conclusion"]["kind"] == "value" else "watch",
         got["verify_conclusion"]["text"] if got["verify_conclusion"]["kind"] == "value" else "conclusion not recorded"),
    ):
        if got[tkey]["kind"] == "value":
            ev.append(_event(stage, label, who, state, w, _stamp(r[tkey], now)))
    dated = sorted((e for e in ev if e["_dt"] is not None), key=lambda e: (e["_dt"], _STAGE_ORDER[e["stage"]]))
    undated = [e for e in ev if e["_dt"] is None]
    for e in dated + undated:
        del e["_dt"]
    return dated, undated


def _handoffs(r: dict, run: int, siblings: list[dict]) -> list[dict]:
    issue, pr = _pos_int(r.get("issue")), _pos_int(r.get("pr"))

    def h(producer, consumer, artefact, href, state, word):
        return {"producer": producer, "consumer": consumer, "artefact": artefact,
                "href": href, "state": state, "word": word}

    out = [h(f"issue #{issue}", f"run {run}", f"issue #{issue}", _issue_url(issue), "info", "handed over")
           if issue else
           h("issue", f"run {run}", "none", "", "unavailable", "missing: no issue recorded")]
    if pr:
        merged = r.get("pr_merged")
        out.append(h(f"run {run}", f"PR #{pr}", f"PR #{pr}", _pull_url(pr),
                     "ok" if merged is True else "watch" if merged is False else "unavailable",
                     "merged" if merged is True else "not merged" if merged is False
                     else "merge state not recorded"))
    else:
        out.append(h(f"run {run}", "PR", "none", "", "unavailable", "missing: no PR recorded"))
    for s in siblings[:QA_EVENTS]:
        state, w = _outcome_of(s)
        out.append(h(f"PR #{pr}", f"QA round, run {s['run']}", f"run {s['run']}", _cycle_path(s["run"]), state, w))
    return out


def _sort_key(r):
    dt = _ist(r.get("started"))
    return (0, -dt.timestamp()) if dt else (1, 0)      # newest first, undated last


def _oldest_first(r):
    dt = _ist(r.get("started"))
    return (0, dt.timestamp()) if dt else (1, 0)       # undated last, never guessed into place


def _related(rows: list[dict], run: int, issue, pr, now) -> tuple[list[dict], int]:
    """Other cycles on the same PR or issue, newest first, at most RELATED, plus how many
    more were left out."""
    mine = []
    for s in rows:
        if s["run"] == run:
            continue
        same_pr, same_issue = pr is not None and _pos_int(s.get("pr")) == pr, issue is not None and _pos_int(s.get("issue")) == issue
        if same_pr or same_issue:
            mine.append((s, "same PR" if same_pr else "same issue"))
    mine.sort(key=lambda p: _sort_key(p[0]))
    out = []
    for s, why in mine[:RELATED]:
        state, w = _outcome_of(s)
        st = _stamp(s.get("started"), now)
        out.append({"run": s["run"], "href": _cycle_path(s["run"]), "why": why,
                    "title": _kind_of(s) or "kind not recognised",
                    "state": state, "word": w,
                    "when": st[1] if st else NO_TIME, "at_ist": st[2] if st else "", "iso": st[3] if st else ""})
    return out, max(0, len(mine) - RELATED)


def _summary(r: dict, now) -> dict:
    ostate, oword = _outcome_of(r)
    label = _kind_of(r)
    issue, pr = _pos_int(r.get("issue")), _pos_int(r.get("pr"))
    targets = ([f"issue #{issue}"] if issue else []) + ([f"PR #{pr}"] if pr else [])
    st = _stamp(r.get("started"), now)
    m = _minutes(r.get("minutes"))
    return {
        "title": (label or "Agent cycle") + (" on " + " and ".join(targets) if targets else ""),
        "state": ostate if label else "unavailable",
        "outcome": {"state": ostate, "word": oword},
        "kind": {"state": "info" if label else "unavailable", "word": label or "kind not recognised"},
        "workflow": _text(r.get("workflow"), 40),
        "trigger": _text(r.get("trigger"), 40) or "not recorded",
        "conclusion": _word(r.get("conclusion")),
        "minutes_text": f"{m:.0f} min" if m is not None else "not recorded",
        "started_text": f"{st[2]} IST" if st else NO_TIME,
        "when": st[1] if st else "", "iso": st[3] if st else "",
        "attribution": _text(r.get("attribution"), 30) or "not recorded",
    }


def _blank(state: str, reason: str) -> dict:
    """Every key `build` returns, empty, so the template never meets a missing one."""
    return {"state": state, "reason": reason, "run": None, "run_url": "",
            "summary": {"title": "", "state": "unavailable", "outcome": {"state": "unavailable", "word": ""},
                        "kind": {"state": "unavailable", "word": ""}, "workflow": "", "trigger": "",
                        "conclusion": "", "minutes_text": "", "started_text": "", "when": "",
                        "iso": "", "attribution": ""},
            "human": {"state": "unavailable", "word": "", "text": ""},
            "events": [], "undated": [], "undated_text": "", "handoffs": [],
            "evidence": {"sections": []}, "deployment": _deployment(),
            "outcome": _outcome(None, None), "related": [], "related_more": 0, "notes": []}


def build(run, doc, lessons, now=None) -> dict:
    """The Cycle Detail page for agent-work run `run` (an int from `parse_run_id`). Never raises.

    `doc` is the parsed loop.json, `lessons` the parsed lessons.json (either may be None)."""
    try:
        now = now if isinstance(now, datetime) else datetime.now(timezone.utc)
        rows = doc.get("rows") if isinstance(doc, dict) else None
        if not isinstance(rows, list):
            return _blank("unavailable", "unavailable: loop.json could not be read")
        run = _pos_int(run)
        cycles = [r for r in rows if _is_cycle(r)]
        hits = [r for r in cycles if r["run"] == run]
        if run is None or not hits:
            return _blank("notfound", "")
        r = hits[0]
        issue, pr = _pos_int(r.get("issue")), _pos_int(r.get("pr"))
        # QA rounds on the same PR, oldest first: events and handoffs read as a sequence.
        siblings = sorted((s for s in cycles if s["run"] != run and pr is not None
                           and _pos_int(s.get("pr")) == pr and s.get("kind") == "qa-round"),
                          key=_oldest_first)
        evidence = _evidence(r, now)
        events, undated = _events(r, evidence, siblings, now)
        related, more = _related(cycles, run, issue, pr, now)
        notes = []
        if len(hits) > 1:
            notes.append(f"{len(hits)} rows share this run id; the first is shown.")
        if pr is None:
            notes.append("This cycle has no PR, so merge and QA evidence do not apply to it.")
        oh = r.get("owner_helped")
        state, word, text = _HUMAN[oh if isinstance(oh, bool) else None]
        return {
            "state": "ok", "reason": "", "run": run, "run_url": _actions_run_url(run),
            "summary": _summary(r, now),
            "human": {"state": state, "word": word, "text": text},
            "events": events, "undated": undated,
            "undated_text": f"{len(undated)} event{'' if len(undated) == 1 else 's'}: {NO_TIME}" if undated else "",
            "handoffs": _handoffs(r, run, siblings),
            "evidence": evidence, "deployment": _deployment(),
            "outcome": _outcome(issue, lessons),
            "related": related, "related_more": more, "notes": notes,
        }
    except Exception as exc:  # noqa: BLE001 - last resort: the page must render
        log.warning("Cycle detail could not be computed: %s", exc)
        return _blank("unavailable", "unavailable: could not be computed")
