"""Date-only Moon sign finder (#2436). Pure compute, no I/O, no LLM.

The Moon moves about 12-15 degrees a day and never retrogrades, so within one
24-hour day it changes sign at most once. That is why a date alone gives one
sign on roughly 56% of days and two signs (with the IST instant of the change)
on the rest.

Times are India Standard Time: we hold no birth place in this tool (a geocoder
is a network call and a PII field for a date-only promise; see
docs/decisions/2027-01-01-2436-moon-sign-finder.md). Sidereal, Lahiri, through
chart._sid_calc_ut -- never swe.calc_ut directly, Lahiri is per-thread.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

import swisseph as swe

from astro_ai.chart import _sid_calc_ut, julian_day_utc

IST = ZoneInfo("Asia/Kolkata")
MIN_DATE = date(1900, 1, 1)
MAX_DATE = date(2100, 12, 31)
# A typed time this close to the change is not trustworthy to the minute.
NEAR_CHANGE_MINUTES = 5


@dataclass(frozen=True)
class MoonSignResult:
    signs: tuple[int, ...]            # 1 or 2 sign indexes (0 = Aries)
    change_time_ist: str | None       # "HH:MM" when two signs
    sign_at_time: int | None          # set only when a time was given
    near_change: bool = False


def parse_day(text: str) -> date | None:
    """Strict ISO date within 1900-2100, else None."""
    try:
        d = date.fromisoformat((text or "").strip())
    except ValueError:
        return None
    return d if MIN_DATE <= d <= MAX_DATE else None


def parse_time(text: str) -> time | None | bool:
    """`%H:%M` -> time; empty -> None; anything else -> False."""
    text = (text or "").strip()
    if not text:
        return None
    try:
        return datetime.strptime(text, "%H:%M").time()
    except ValueError:
        return False


def _sign_at(when: datetime) -> int:
    lon = float(_sid_calc_ut(julian_day_utc(when), swe.MOON)[0][0])
    return int(lon // 30) % 12


def moon_sign_for_day(d: date, at_time: time | None = None) -> MoonSignResult:
    start = datetime.combine(d, time(0, 0), tzinfo=IST)
    end = start + timedelta(days=1) - timedelta(seconds=1)
    first, last = _sign_at(start), _sign_at(end)
    change: datetime | None = None
    if first != last:
        # One change at most per day (see module docstring), so bisection on
        # "is the sign still `first`" is well defined.
        lo, hi = start, end
        for _ in range(40):
            mid = lo + (hi - lo) / 2
            if _sign_at(mid) == first:
                lo = mid
            else:
                hi = mid
        change = hi
    signs = (first,) if change is None else (first, last)
    change_str = None
    if change is not None:
        # Round UP to the minute: flooring would show a time up to 59 s before
        # the Moon is actually in the new sign.
        ist = change.astimezone(IST)
        if ist.second or ist.microsecond:
            ist += timedelta(minutes=1)
        change_str = ist.strftime("%H:%M")
    at_idx: int | None = None
    near = False
    if at_time is not None:
        when = datetime.combine(d, at_time, tzinfo=IST)
        at_idx = _sign_at(when)
        if change is not None:
            near = abs((when - change).total_seconds()) <= NEAR_CHANGE_MINUTES * 60
    return MoonSignResult(signs, change_str, at_idx, near)


def sade_sati_running(moon_idx: int, now: datetime | None = None) -> bool:
    """Saturn in the 12th, 1st or 2nd sign from the Moon sign today.

    Same positional rule as chart.compute_vedic_flags (houses 12/1/2).
    """
    now = now or datetime.now(tz=ZoneInfo("UTC"))
    saturn = float(_sid_calc_ut(julian_day_utc(now), swe.SATURN)[0][0])
    house = ((int(saturn // 30) - moon_idx) % 12) + 1
    return house in (12, 1, 2)
