"""Which dated panchang pages the site points crawlers at: a year either side of today.

`/panchang/{date}` answers for every day from 1900 to 2100, about 73,000 pages, and each page linked to the day before, the
day after and its whole month, so a crawler following links never reached the end. In the 30 days to 2026-12-30 those dates
took 32,585 of 82,149 outside page loads and were 96% of what Claude's crawler read here.

One window, read in two places that must agree: the links in `panchang.html` stop at it, and `robots.txt` asks crawlers to
stay inside it. A person can still open any date the route accepts. Everything is worked out from today's date, so nothing
needs an edit when the year turns.

Stdlib only.
"""
from __future__ import annotations

from datetime import date, timedelta

DAYS_EACH_SIDE = 365

# A crawler may keep its copy of robots.txt for a day or more, and "today" in the reader's city can be a day from the
# server's. The months allowed there reach this much further than the links do, so a linked page is never a refused one.
_ROBOTS_MARGIN_DAYS = 7


def in_window(day: date, today: date) -> bool:
    """True when `day` is a page the site links to in a way a crawler can follow."""
    return abs((day - today).days) <= DAYS_EACH_SIDE


def robots_months(today: date) -> list[str]:
    """Every "YYYY-MM" that holds a linked day, oldest first: the prefixes robots.txt allows under /panchang/."""
    reach = timedelta(days=DAYS_EACH_SIDE + _ROBOTS_MARGIN_DAYS)
    first, last = today - reach, today + reach
    months = range(first.year * 12 + first.month - 1, last.year * 12 + last.month)
    return [f"{m // 12:04d}-{m % 12 + 1:02d}" for m in months]
