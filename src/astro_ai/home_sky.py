"""The sky on the home page: where the nine planets stand now, and on each of the next 90 evenings.

One small table per Indian date, worked out once per process and shared by every visitor. The page's canvas
(`static/js/sky.js`) draws it, and its slider walks through it, so moving the slider asks the server for nothing.

Longitudes are sidereal (Lahiri) and come from the same call the kundli uses, so the sky and the chart can never
disagree about a sign. Ketu is left out of the table: it is always exactly opposite Rahu, and the page adds it.

No storage, no network and no language model. 91 evenings take a few milliseconds.
"""

from __future__ import annotations

import math
from datetime import date, datetime, timedelta, timezone

import swisseph as swe

from astro_ai.chart import NAKSHATRAS, RASHIS, _sid_calc_ut

DAYS = 91  # now and the next 90 evenings
EVENING_UT = 14.5  # 8 in the evening in India

# Sun to Rahu, in the order the page names them. TRUE_NODE because the kundli uses it (chart.PLANETS).
_BODIES = (swe.SUN, swe.MOON, swe.MARS, swe.MERCURY, swe.JUPITER, swe.VENUS, swe.SATURN, swe.TRUE_NODE)
PLANETS = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu")

_cache: dict[date, list[list[float]]] = {}


def _longitudes(jd: float) -> list[float]:
    # Rounded DOWN, never to the nearest: 29.96 written as 30.0 would put a planet in the next sign.
    return [math.floor(float(_sid_calc_ut(jd, body)[0][0]) * 10) / 10 for body in _BODIES]


def evening(day: date) -> list[float]:
    """Sidereal longitudes, Sun to Rahu, at 8 in the evening in India on `day`."""
    return _longitudes(swe.julday(day.year, day.month, day.day, EVENING_UT))


def now(at: datetime | None = None) -> list[float]:
    """The same longitudes at this moment (`at` is UTC). The first day of the page's slider."""
    at = at or datetime.now(timezone.utc)
    return _longitudes(swe.julday(at.year, at.month, at.day, at.hour + at.minute / 60))


def evenings(today: date) -> list[list[float]]:
    """The `DAYS` - 1 evenings after `today`. Only the newest date is kept."""
    table = _cache.get(today)
    if table is None:
        table = [evening(today + timedelta(days=n)) for n in range(1, DAYS)]
        _cache.clear()
        _cache[today] = table
    return table


def signs(longitudes: list[float]) -> dict[str, int]:
    """Planet name to sign (0 is Aries), Ketu included."""
    full = [*longitudes, (longitudes[7] + 180) % 360]
    return {name: int(lon // 30) for name, lon in zip(PLANETS, full)}


def moon(longitudes: list[float]) -> dict[str, str]:
    """The Moon's sign and nakshatra, in the shape the panchang band takes.

    The band's own copy is solved once a day per city, and the Moon changes sign every two or three days and nakshatra
    about once a day. Beside a sky drawn for this moment it could name yesterday's, so the home page uses this one.
    """
    lon = longitudes[1]
    return {"rashi": RASHIS[int(lon // 30)], "nakshatra": NAKSHATRAS[int(lon * 27 // 360)]}
