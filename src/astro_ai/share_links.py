"""The mark our WhatsApp links carry, so a visit that came from a share can be counted.

WhatsApp passes no referrer, so a visit from a shared link reached GA4 as "Direct", mixed with
bots and typed addresses. The three fixed words below put it in GA4's "Organic Social" channel,
source "whatsapp". They are the same on every link: never add a name, an id, a sign or a date
here, because the address is readable by everyone the link is passed on to.

Only a link that LEAVES the site is marked. A link between our own pages must not be, or GA4
starts a new visit in the middle of the reader's own.

docs/decisions/2026-12-30-shared-links-are-counted.md
"""
from __future__ import annotations

SHARE_MARK = "utm_source=whatsapp&utm_medium=social&utm_campaign=share"


def counted_share(url: str) -> str:
    """`url` with the mark in its query, before any #part (a mark after the # is never read)."""
    page, hash_, part = str(url).partition("#")
    return f"{page}{'&' if '?' in page else '?'}{SHARE_MARK}{hash_}{part}"
