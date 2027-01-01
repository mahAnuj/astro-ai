"""The five limbs of one day as five lines with their end times, for /panchang (redesign, step 4).

A page that prints "Krishna Shashthi" and no time leaves out what a reader opens a panchang for: until when. This module finds the
instants at which the tithi, the nakshatra, the yoga and the karana change between one sunrise and the next.

It holds no astrology of its own. Which tithi, yoga or karana holds at an instant is asked of `chart._tithi_at`, `_nitya_yoga_at` and
`_karana_at`, the functions the rest of the site uses, and the change is found between two instants that answer differently.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from astro_ai import chart as c

_STEP = timedelta(hours=2)     # shorter than any limb: the shortest, a karana, runs about nine hours
_LONGEST = timedelta(hours=30)  # longer than any limb, so the end of the last part of a day is always found


@dataclass(frozen=True)
class Part:
    name: str              # as chart.py names it: "Shashthi", "Purva Phalguni"
    paksha: str            # "Krishna" for a tithi, "" for the rest
    note: str              # chart.py's own note on it, "" when it has none
    start: datetime | None  # None: it had begun before this sunrise
    end: datetime          # when it gives way to the next, which for the last part is after the next sunrise
    left: float            # where the part begins and how wide it is, in per cent of sunrise to sunrise
    width: float


@dataclass(frozen=True)
class DayLines:
    begin: datetime        # this sunrise
    finish: datetime       # the next one
    lines: dict[str, tuple[Part, ...]]   # tithi, nakshatra, yoga, karana
    angle: float           # Moon minus Sun at `begin`, 0 to 360: the Moon's true phase

    def at(self, limb: str, when: datetime) -> Part:
        """The part that holds at `when`; the first one before the day begins and the last one after it ends."""
        return next((p for p in self.lines[limb] if when < p.end), self.lines[limb][-1])

    def percent(self, when: datetime) -> float | None:
        """Where `when` stands on the lines, or None when it is outside this day."""
        share = (when - self.begin) / (self.finish - self.begin) * 100
        return round(share, 2) if 0 <= share <= 100 else None


def _nakshatra_at(jd: float) -> tuple[int, str]:
    moon, _ = c._sid_calc_ut(jd, c.swe.MOON)
    index = int(float(moon[0]) % 360 / (360 / 27)) % 27
    return index, c.NAKSHATRAS[index]


def _tithi(jd: float) -> tuple[int, str, str, str]:
    index, name, paksha, note = c._tithi_at(jd)
    return index, name, paksha, note


def _yoga(jd: float) -> tuple[int, str, str, str]:
    index, name, note = c._nitya_yoga_at(jd)
    return index, name, "", note


def _karana(jd: float) -> tuple[int, str, str, str]:
    index, name, note = c._karana_at(jd)
    return index, name, "", note


def _nakshatra(jd: float) -> tuple[int, str, str, str]:
    return (*_nakshatra_at(jd), "", "")


LIMBS = {"tithi": _tithi, "nakshatra": _nakshatra, "yoga": _yoga, "karana": _karana}


def _changes(limb, begin: datetime, finish: datetime) -> list[datetime]:
    """Every instant in (begin, finish) at which `limb` answers with another index, to the second."""
    out, lo, at_lo = [], begin, limb(c.julian_day_utc(begin))[0]
    while lo < finish:
        hi = min(lo + _STEP, finish)
        at_hi = limb(c.julian_day_utc(hi))[0]
        if at_hi != at_lo:
            a, b = lo, hi
            while b - a > timedelta(seconds=1):
                mid = a + (b - a) / 2
                if limb(c.julian_day_utc(mid))[0] == at_lo:
                    a = mid
                else:
                    b = mid
            out.append(b)
        lo, at_lo = hi, at_hi
    return out


def next_change(limb: str, after: datetime) -> datetime:
    """The first instant after `after` at which the tithi, nakshatra, yoga or karana gives way to the next one."""
    begin = after.astimezone(ZoneInfo("UTC"))
    return _changes(LIMBS[limb], begin, begin + _LONGEST)[0]


def _parts(limb, begin: datetime, finish: datetime) -> tuple[Part, ...]:
    marks = [begin, *_changes(limb, begin, finish), finish]
    after = _changes(limb, finish, finish + _LONGEST)[0]
    total = (finish - begin).total_seconds()
    parts = []
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        _, name, paksha, note = limb(c.julian_day_utc(a + (b - a) / 2))
        parts.append(Part(name, paksha, note, a if i else None, after if b == finish else b,
                          round((a - begin).total_seconds() / total * 100, 2), round((b - a).total_seconds() / total * 100, 2)))
    return tuple(parts)


_CACHE: dict[tuple, DayLines] = {}
_CACHE_MAX = 5000


def day_lines(day: date, lat: float, lon: float, tz_name: str, sunrise: datetime) -> DayLines:
    """The lines from `sunrise` on `day` to the next sunrise.

    Near the poles the next day may have no sunrise of its own; the lines then run 24 hours. The limbs come from the Sun's and Moon's
    longitudes and are as true there as anywhere.
    """
    key = (day, round(lat, 4), round(lon, 4), tz_name)
    if key in _CACHE:
        return _CACHE[key]
    finish = sunrise + timedelta(days=1)
    try:
        after, _ = c._sunrise_sunset(day + timedelta(days=1), lat, lon, ZoneInfo(tz_name))
        if timedelta(hours=22) < after - sunrise < timedelta(hours=26):
            finish = after
    except Exception:
        pass
    # Real time, not clock time: a day on which the clocks change is an hour longer or shorter.
    begin, finish = sunrise.astimezone(ZoneInfo("UTC")), finish.astimezone(ZoneInfo("UTC"))
    zone = ZoneInfo(tz_name)

    def local(p: Part) -> Part:
        return Part(p.name, p.paksha, p.note, p.start and p.start.astimezone(zone), p.end.astimezone(zone), p.left, p.width)

    result = DayLines(begin.astimezone(zone), finish.astimezone(zone),
                      {name: tuple(map(local, _parts(limb, begin, finish))) for name, limb in LIMBS.items()}, phase_angle(begin))
    if len(_CACHE) >= _CACHE_MAX:
        _CACHE.clear()
    _CACHE[key] = result
    return result


def phase_angle(when: datetime) -> float:
    """Moon minus Sun in degrees, 0 to 360: 0 is new, 180 is full."""
    jd = c.julian_day_utc(when)
    sun, moon = (float(c._sid_calc_ut(jd, body)[0][0]) for body in (c.swe.SUN, c.swe.MOON))
    return (moon - sun) % 360


def moon_dark(angle: float, x: float, y: float, r: float) -> str:
    """The unlit part of a Moon of radius r at (x, y), as an SVG path. Drawn as seen from India: a growing Moon is lit on the right."""
    side = math.cos(math.radians(angle))
    growing = angle % 360 < 180
    return (f"M{x} {y - r}A{r} {r} 0 0 {0 if growing else 1} {x} {y + r}"
            f"A{abs(side * r):.2f} {r} 0 0 {0 if growing == (side > 0) else 1} {x} {y - r}z")
