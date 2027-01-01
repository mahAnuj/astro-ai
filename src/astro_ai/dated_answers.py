"""The day in one sentence, for the first lines of the home page, the rashifal pages and the 2027 transits article.

An assistant that opens a page for somebody reads its first lines, and a person does the same. In the 30 days to 2026-12-30
ChatGPT opened the home page about 1,120 times and the 2027 transits article 327 times; none of those first lines said which
day they were about. These functions hand the templates the values: what holds, and until when.

NO RULE OF ITS OWN. The tithi, the nakshatra and their ends come from `day_lines`, the signs from `chart._sid_calc_ut`, the
Moon's strength from the table the rashifal panel already reads. Nothing here is written by a model, and nothing is stored.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from astro_ai import chart as c
from astro_ai import day_lines

INDIA = ZoneInfo(c.RASHIFAL_REFERENCE_TZ)

# The four planets the Gochara table treats as most powerful, slowest movers of the nine. TRUE_NODE: see chart.PLANETS.
_SLOW = (("Jupiter", c.swe.JUPITER, 0), ("Saturn", c.swe.SATURN, 0), ("Rahu", c.swe.TRUE_NODE, 0), ("Ketu", c.swe.TRUE_NODE, 180))
_LOOK_AHEAD_DAYS = 1000   # longer than any of the four stays in a sign


@dataclass(frozen=True)
class Until:
    """What holds, until when, and what comes after it."""
    name: str
    paksha: str
    end: datetime
    next_name: str
    next_paksha: str


def _until(limb: str, when: datetime, zone) -> Until:
    ask = day_lines.LIMBS[limb]
    end = day_lines.next_change(limb, when)
    _, name, paksha, _ = ask(c.julian_day_utc(when))
    _, after, after_paksha, _ = ask(c.julian_day_utc(end + timedelta(minutes=1)))
    return Until(name, paksha, end.astimezone(zone), after, after_paksha)


def day_in_city(panchang, now: datetime | None = None) -> dict | None:
    """The tithi at sunrise (the site's convention for the day's tithi) and the Moon's nakshatra now, each with its end.

    None where the date has no ordinary sunrise to sunset span: the page shows no times there either (#227).
    """
    if not panchang or not panchang.daylight_ordinary:
        return None
    zone = panchang.sunrise.tzinfo
    now = (now or datetime.now(timezone.utc)).astimezone(zone)
    return {"date": panchang.sunrise.date(), "tithi": _until("tithi", panchang.sunrise, zone), "nakshatra": _until("nakshatra", now, zone)}


def _longitude(jd: float, body: int, turn: int) -> tuple[float, float]:
    at = c._sid_calc_ut(jd, body, c.swe.FLG_SPEED)[0]
    return (float(at[0]) + turn) % 360, float(at[3])


def _noon(day: date) -> float:
    return c.julian_day_utc(c.rashifal_day_moment(day))


_SKY: dict[date, dict] = {}


def slow_planets(today: date | None = None) -> dict:
    """The signs of Jupiter, Saturn, Rahu and Ketu at noon in India on `today`, and the next of them to change sign.

    {"date", "planets": [{"name", "sign" (0 is Aries), "retrograde"}], "next": {"name", "sign", "date"}}. The date of a change
    is the Indian one, as the article's own dates are. Worked out once a day and process, a few thousand ephemeris calls at most.
    """
    today = today or c.reading_today()
    if today in _SKY:
        return _SKY[today]
    start = _noon(today)
    planets, signs = [], {}
    for name, body, turn in _SLOW:
        lon, speed = _longitude(start, body, turn)
        signs[name] = int(lon // 30)
        # The nodes always go backwards: saying so each day would read as news.
        planets.append({"name": name, "sign": signs[name], "retrograde": speed < 0 and name in ("Jupiter", "Saturn")})
    coming = None
    for n in range(1, _LOOK_AHEAD_DAYS):
        for name, body, turn in _SLOW:
            if int(_longitude(start + n, body, turn)[0] // 30) == signs[name]:
                continue
            lo, hi = start + n - 1, start + n
            while hi - lo > 1 / 1440:
                mid = (lo + hi) / 2
                if int(_longitude(mid, body, turn)[0] // 30) == signs[name]:
                    lo = mid
                else:
                    hi = mid
            if coming is None or hi < coming[0]:
                coming = (hi, name, int(_longitude(hi, body, turn)[0] // 30))
        if coming:
            break
    result = {"date": today, "planets": planets, "next": None}
    if coming:
        jd, name, sign = coming
        moment = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(days=jd - 2440587.5)
        result["next"] = {"name": name, "sign": sign, "date": moment.astimezone(INDIA).date()}
    _SKY.clear()
    _SKY[today] = result
    return result
