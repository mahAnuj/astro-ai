"""Persistent user store — signed-in Google users, keyed by Google `sub`.

Storage: a single JSON file in the same GCS bucket we use for other shared
state (gs://$BHAGYA_STORAGE_BUCKET/users.json). Same pattern as subscribers.py
— cheap, inspectable, and good enough for the MVP scale (low thousands of
users). When we outgrow flat-file JSON, migrate to Firestore; the API
surface here (upsert / find / count / list) stays the same, only the
storage backend swaps.

Reading history: per-user list of generated readings (natal, ask, etc.)
appended in reverse-chronological order, capped at MAX_READINGS_PER_USER.
See save_reading / list_readings at the bottom of this module.

WHY GOOGLE `sub` AS PRIMARY KEY (not email):

The Google-issued `sub` (subject) is a stable, opaque unique identifier
that never changes — even if the user changes their Gmail address, links
a new backup email, or migrates their account. Email is a display value,
not an identity value. Using `sub` as the primary key keeps our records
correct across any Google-side account changes.

FIELDS:

At sign-in time we persist the minimum needed for Premium to work later:
- sub, email, name — identity
- created_at — first-ever sign-in (never changes)
- last_seen_at — updated every sign-in

Premium-related fields (premium_status, premium_expires_at,
razorpay_customer_id) will be added by the Premium build without needing
to change this module's API — upsert_user preserves any extra fields it
finds on an existing record.
"""

from __future__ import annotations

import logging
import uuid
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Optional

from astro_ai import storage
from astro_ai.session import ChartCollection, MAX_CHARTS, SavedChart

log = logging.getLogger(__name__)

USERS_KEY = "users.json"

# Per-user reading history cap. Older entries drop off the tail.
# Set high enough that a regular user won't hit it in a year of use,
# low enough that users.json stays a reasonable size in GCS.
MAX_READINGS_PER_USER = 50

# Shared-reading snapshot ids kept per user, so account deletion can expire
# links the user made. A ceiling keeps the record bounded (#shared-reading).
MAX_SNAPSHOTS_PER_USER = 200


def _now_iso() -> str:
    return datetime.now(tz=timezone.utc).isoformat(timespec="seconds")


@dataclass(frozen=True)
class User:
    """One persisted user — the shape returned by find_by_sub / find_by_email."""

    sub: str            # Google's stable unique ID — primary key
    email: str          # display value; may change over time
    name: str           # display name from Google; may be empty
    created_at: str     # ISO timestamp of very first sign-in
    last_seen_at: str   # ISO timestamp of most recent sign-in

    @classmethod
    def from_dict(cls, d: dict) -> "User":
        """Best-effort parse — tolerate old records with missing fields."""
        return cls(
            sub=str(d.get("sub", "")),
            email=str(d.get("email", "")),
            name=str(d.get("name", "")),
            created_at=str(d.get("created_at", "")),
            last_seen_at=str(d.get("last_seen_at", "")),
        )


def upsert_user(sub: str, email: str, name: str) -> tuple[bool, bool]:
    """Create or refresh a user record. Returns (ok, is_new).

    Idempotent: called on every sign-in. If the user already exists,
    updates email + name (in case Google-side changed) + last_seen_at.
    If new, creates the record with created_at = last_seen_at = now.

    Preserves any extra fields on the existing record — this is what
    keeps Premium subscription state safe when we add it later. Do NOT
    replace records wholesale here.

    Silent failure: if storage isn't configured (no BHAGYA_STORAGE_BUCKET
    locally without a fallback), returns (False, False) and logs a
    warning. The auth flow itself still succeeds — persistence is best-
    effort, not a hard dependency.
    """
    email = email.strip().lower()
    if not sub or not email:
        return False, False

    state = {"was_new": True}
    now = _now_iso()

    def _add(current):
        data = current or {"users": []}
        for existing in data["users"]:
            if existing.get("sub") == sub:
                # Refresh mutable fields; preserve everything else (future
                # premium_* keys, referrals, etc.).
                existing["email"] = email
                if name:
                    existing["name"] = name
                existing["last_seen_at"] = now
                state["was_new"] = False
                return data
        # New user — full record.
        data["users"].append({
            "sub": sub,
            "email": email,
            "name": name,
            "created_at": now,
            "last_seen_at": now,
        })
        return data

    result = storage.update_json(USERS_KEY, _add, default={"users": []})
    if result is None:
        log.warning("users.upsert_user: storage unavailable — user not persisted")
        return False, False
    return True, state["was_new"]


def find_by_sub(sub: str) -> Optional[User]:
    """Look up a user by Google sub. Returns None if not found."""
    if not sub:
        return None
    data = storage.get_json(USERS_KEY)
    if not data:
        return None
    for row in data.get("users", []):
        if row.get("sub") == sub:
            return User.from_dict(row)
    return None


def find_by_email(email: str) -> Optional[User]:
    """Look up a user by email (case-insensitive). Returns None if not found.

    Prefer find_by_sub for identity lookups — email is a display value that
    can change; sub is the stable primary key. Use email lookups only for
    admin / support / migration flows.
    """
    if not email:
        return None
    email = email.strip().lower()
    data = storage.get_json(USERS_KEY)
    if not data:
        return None
    for row in data.get("users", []):
        if row.get("email", "").strip().lower() == email:
            return User.from_dict(row)
    return None


def list_users() -> list[dict]:
    """All persisted users as raw dicts. Empty list if storage empty."""
    data = storage.get_json(USERS_KEY)
    if not data:
        return []
    return data.get("users", [])


def count() -> int:
    """Total signed-up user count for the /admin/usage dashboard."""
    return len(list_users())


# ─── Cross-device chart sync ────────────────────────────────────────────────
# Signed-in users get their SavedChart list synced to users.json — the cookie
# remains the fast local cache but users.json is the cross-device source of
# truth. On sign-in we merge (device charts) ∪ (cross-device charts) and
# write the union back to both places, so charts follow the user.


def _chart_dedup_key(chart: SavedChart) -> tuple[str, str, str]:
    """Charts are considered "the same" when birth details match.

    Case-insensitive place matching so "Delhi" and "delhi" don't dedupe as
    different charts. Time and date are compared as-is (both are stored
    from user input, so they're already in a consistent format).
    """
    return (chart.birth_date, chart.birth_time, chart.birth_place.strip().lower())


def load_charts(sub: str) -> ChartCollection:
    """Load a signed-in user's persisted ChartCollection. Empty if not found."""
    if not sub:
        return ChartCollection(charts=(), active_id=None)
    for row in list_users():
        if row.get("sub") == sub:
            raw = row.get("charts", [])
            try:
                charts = tuple(SavedChart(**c) for c in raw)
            except (TypeError, KeyError):
                charts = ()
            return ChartCollection(charts=charts, active_id=row.get("active_id"))
    return ChartCollection(charts=(), active_id=None)


def save_charts(sub: str, collection: ChartCollection) -> bool:
    """Persist a signed-in user's ChartCollection to users.json.

    Silent failure (returns False + logs) when storage isn't configured or
    when the user doesn't exist in users.json — this is best-effort sync,
    the cookie remains the source of truth for THIS session. The user
    record is expected to already exist (upsert_user runs before this on
    sign-in); if it doesn't, we skip rather than create a phantom record.
    """
    if not sub:
        return False

    found = {"user": False}

    def _add(current):
        found["user"] = False  # the mutator re-runs on a CAS conflict
        data = current or {"users": []}
        for existing in data["users"]:
            if existing.get("sub") == sub:
                existing["charts"] = [asdict(c) for c in collection.charts]
                existing["active_id"] = collection.active_id
                found["user"] = True
                return data
        # User not in users.json — skip. upsert_user creates the record;
        # sync should only happen after that. If we hit this, it's a race,
        # an anonymous user, or a second device still signed in after the
        # account was deleted (#1105); either way, change nothing. Return
        # the data UNCHANGED: update_json writes whatever the mutator
        # returns, and None is written as the JSON text `null`, which the
        # next writer rebuilds as an empty user list -- every user lost.
        return data

    result = storage.update_json(USERS_KEY, _add, default={"users": []})
    if result is None:
        log.warning("users.save_charts: storage unavailable")
        return False
    if not found["user"]:
        log.warning("users.save_charts: user %s not found", sub)
        return False
    return True


def merge_collections(cookie: ChartCollection, user: ChartCollection) -> ChartCollection:
    """Merge (device charts) ∪ (cross-device charts), dedup by birth details.

    Merge policy:
    - User (cross-device) charts come first — treated as authoritative for
      any dedup collisions (they carry the historical id, may have been
      renamed on another device).
    - Cookie charts NOT already in the user set get appended.
    - Cap at MAX_CHARTS: if total exceeds, drop the tail (least-recently-
      added cookie charts are lost; user's cross-device set is preserved).
    - active_id: prefer cookie's (that's what this device was just looking
      at). If cookie's active didn't survive dedup, fall back to user's
      active. If neither survives, first merged chart.
    """
    seen: set[tuple[str, str, str]] = set()
    merged: list[SavedChart] = []

    for chart in user.charts:
        key = _chart_dedup_key(chart)
        if key not in seen:
            seen.add(key)
            merged.append(chart)

    for chart in cookie.charts:
        key = _chart_dedup_key(chart)
        if key not in seen and len(merged) < MAX_CHARTS:
            seen.add(key)
            merged.append(chart)

    # Cap at MAX_CHARTS — trim from the tail (user's earliest cross-device
    # charts get priority over cookie additions).
    merged = merged[:MAX_CHARTS]

    # Resolve active_id — prefer cookie, then user, then first.
    merged_ids = {c.id for c in merged}
    active_id: Optional[str] = None
    if cookie.active_id and cookie.active_id in merged_ids:
        active_id = cookie.active_id
    elif user.active_id and user.active_id in merged_ids:
        active_id = user.active_id
    elif merged:
        active_id = merged[0].id
    # Also handle: cookie's active chart might have deduped away — find its
    # replacement in the user set by matching birth details.
    if active_id is None and cookie.active_id:
        for c in cookie.charts:
            if c.id == cookie.active_id:
                target_key = _chart_dedup_key(c)
                for m in merged:
                    if _chart_dedup_key(m) == target_key:
                        active_id = m.id
                        break
                break
        if active_id is None and merged:
            active_id = merged[0].id

    return ChartCollection(charts=tuple(merged), active_id=active_id)


# ─── Reading history ────────────────────────────────────────────────────────
# Signed-in users' generated readings (natal readings, Ask answers, etc.)
# persist to users.json so they can revisit anything they've generated,
# from any device. Non-signed-in users don't get history — cookie-only.


@dataclass(frozen=True)
class Reading:
    """One saved reading in a user's history."""

    id: str            # uuid — stable ID for detail links
    kind: str          # 'natal' | 'ask' — extend as more types are wired
    chart_id: str      # which SavedChart this is about (may be "" for Ask)
    title: str         # short display title, e.g. "Aastha's Kundli reading"
    body: str          # full text content (LLM output)
    created_at: str    # ISO timestamp
    meta: dict         # kind-specific extras (question text for ask, etc.)


def save_reading(sub: str, kind: str, chart_id: str, title: str,
                 body: str, meta: dict | None = None) -> bool:
    """Append a reading to a signed-in user's history. Idempotent-ish.

    Prepends to the list (newest first). Caps at MAX_READINGS_PER_USER —
    older entries are dropped from the tail.

    Silent no-op when sub is empty (anonymous user) or storage isn't
    configured. Best-effort — the calling route never fails because of
    a history-save miss.
    """
    if not sub or not kind or not body:
        return False

    entry = {
        "id": uuid.uuid4().hex,
        "kind": kind,
        "chart_id": chart_id or "",
        "title": title or kind.title(),
        "body": body,
        "created_at": _now_iso(),
        "meta": meta or {},
    }

    found = {"user": False}

    def _add(current):
        found["user"] = False  # the mutator re-runs on a CAS conflict
        data = current or {"users": []}
        for existing in data["users"]:
            if existing.get("sub") == sub:
                readings = existing.get("readings", [])
                readings.insert(0, entry)
                # Cap oldest first — trim the tail.
                if len(readings) > MAX_READINGS_PER_USER:
                    readings = readings[:MAX_READINGS_PER_USER]
                existing["readings"] = readings
                found["user"] = True
                return data
        # User not found — change nothing. Return the data UNCHANGED, never
        # None: update_json would write `null` over users.json (#1105).
        return data

    result = storage.update_json(USERS_KEY, _add, default={"users": []})
    if result is None:
        log.warning("users.save_reading: storage unavailable")
        return False
    if not found["user"]:
        log.warning("users.save_reading: user %s not found", sub)
        return False
    return True


def list_readings(sub: str, limit: int = MAX_READINGS_PER_USER) -> list[Reading]:
    """Return a signed-in user's reading history, newest first. Empty if none."""
    if not sub:
        return []
    for row in list_users():
        if row.get("sub") == sub:
            raw = row.get("readings", [])[:limit]
            return [
                Reading(
                    id=str(r.get("id", "")),
                    kind=str(r.get("kind", "")),
                    chart_id=str(r.get("chart_id", "")),
                    title=str(r.get("title", "")),
                    body=str(r.get("body", "")),
                    created_at=str(r.get("created_at", "")),
                    meta=dict(r.get("meta", {}) or {}),
                )
                for r in raw
            ]
    return []


def find_reading(sub: str, reading_id: str) -> Optional[Reading]:
    """Fetch one reading by id from a user's history. None if not found."""
    if not sub or not reading_id:
        return None
    for r in list_readings(sub):
        if r.id == reading_id:
            return r
    return None


# ─── Deletion (#1105) ───────────────────────────────────────────────────────
# One record per user holds identity, charts and readings, so removing the
# record removes all three. Both helpers return False ONLY when storage could
# not be updated: a user that is already absent is a success, so a retry after
# a partial failure is safe.


def add_snapshot(sub: str, snapshot_id: str) -> bool:
    """Record a shared-reading snapshot id on the user's record, so account
    deletion can expire it (#shared-reading deletion). Capped so a prolific
    sharer cannot grow the record without bound; the cap only limits how many
    the delete step can reach, and old entries age out of the bucket on their
    own 30-day TTL. Best-effort, like the rest of this module.
    """
    if not sub or not snapshot_id:
        return False

    def _add(current):
        data = current or {"users": []}
        for existing in data["users"]:
            if existing.get("sub") == sub:
                ids = [i for i in existing.get("snapshots", []) if i != snapshot_id]
                ids.append(snapshot_id)
                existing["snapshots"] = ids[-MAX_SNAPSHOTS_PER_USER:]
                return data
        return data

    result = storage.update_json(USERS_KEY, _add, default={"users": []})
    return result is not None


def snapshot_ids(sub: str) -> list[str]:
    """The shared-reading snapshot ids recorded for a user. Empty if none or
    storage is down -- the caller (account deletion) treats an empty list as
    "nothing recorded to expire", never as an error."""
    if not sub:
        return []
    for row in list_users():
        if row.get("sub") == sub:
            return [str(i) for i in row.get("snapshots", []) if i]
    return []


def delete_user(sub: str) -> bool:
    """Remove a user's whole record (identity, charts, readings). Idempotent."""
    if not sub:
        return False

    def _drop(current):
        data = current or {"users": []}
        data["users"] = [u for u in data.get("users", []) if u.get("sub") != sub]
        return data

    result = storage.update_json(USERS_KEY, _drop, default={"users": []})
    if result is None:
        log.warning("users.delete_user: storage unavailable — record not removed")
        return False
    return True


def delete_readings_for_chart(sub: str, chart_id: str) -> bool:
    """Drop one user's readings about `chart_id`; keep the rest and the record."""
    if not sub or not chart_id:
        return False

    def _drop(current):
        data = current or {"users": []}
        for existing in data.get("users", []):
            if existing.get("sub") == sub:
                existing["readings"] = [
                    r for r in existing.get("readings", [])
                    if r.get("chart_id") != chart_id
                ]
                return data
        return data  # user absent: nothing to drop

    result = storage.update_json(USERS_KEY, _drop, default={"users": []})
    if result is None:
        log.warning("users.delete_readings_for_chart: storage unavailable")
        return False
    return True
