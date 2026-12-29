"""What the matching result needs to draw its 36 points as 36 beads (redesign, step 6).

Nothing is scored here. The points come from matching.py; this file turns each point into a bead, says in a few words what each of
the eight checks looks at, and places the beads on a string. What a check looks at is taken from knowledge/matching.md (vv.21-34) and
from the list on our own /matching page.
"""

from __future__ import annotations

import math

from astro_ai.chart import RASHIS, Chart
from astro_ai.matching import GunaMilan

# What each check looks at. knowledge/matching.md: Varna v.22, Vashya v.23, Tara v.24, Yoni vv.25-26, Graha Maitri vv.27-28,
# Gana vv.29-30, Bhakoot v.31, Nadi v.34. The weights are v.21's.
CHECKS: dict[str, dict[str, str]] = {
    "Varna": {"en": "The class each Moon sign belongs to, read as spiritual temperament. The smallest check.",
              "hi": "हर चंद्र राशि का वर्ग, जिसे आध्यात्मिक स्वभाव माना जाता है। सबसे छोटी जाँच।"},
    "Vashya": {"en": "The pull between the two, from the kind of sign each Moon is in.",
               "hi": "आपसी खिंचाव, इससे कि दोनों चंद्र किस प्रकार की राशि में हैं।"},
    "Tara": {"en": "The count from one birth star to the other, made both ways.",
             "hi": "एक जन्म नक्षत्र से दूसरे तक की गिनती, दोनों ओर से।"},
    "Yoni": {"en": "Every birth star has an animal. Some pairs get on and some do not.",
             "hi": "हर जन्म नक्षत्र का एक पशु है। कुछ जोड़ियाँ मेल खाती हैं, कुछ नहीं।"},
    "Graha Maitri": {"en": "Friendship between the planets that rule the two Moon signs.",
                     "hi": "दोनों चंद्र राशियों के स्वामी ग्रहों की मित्रता।"},
    "Gana": {"en": "Temperament. Each birth star is Deva, Manushya or Rakshasa.",
             "hi": "स्वभाव। हर जन्म नक्षत्र देव, मनुष्य या राक्षस गण का है।"},
    "Bhakoot": {"en": "How many signs apart the two Moons are.",
                "hi": "दोनों चंद्र राशियाँ एक-दूसरे से कितनी दूर हैं।"},
    "Nadi": {"en": "The heaviest check. Birth stars fall in three groups, and two people from the same group get no points.",
             "hi": "सबसे भारी जाँच। नक्षत्र तीन नाड़ियों में बँटे हैं, और एक ही नाड़ी के दो लोगों को अंक नहीं मिलते।"},
}

_CENTRE, _RADIUS = 200.0, 168.0
_KNOT = 14.0   # degrees left empty at the top of the string, on each side of the knot
_GAP = 0.62    # the extra space between two checks, in beads


def beads(awarded: float, most: int) -> list[str]:
    """One bead per point: "full", "half" or "empty"."""
    return ["full" if n + 1 <= awarded else "half" if n < awarded else "empty" for n in range(most)]


def string(guna: GunaMilan) -> list[dict]:
    """The 36 beads in order around a circle, check by check, with a small space between two checks."""
    total = sum(k.max_points for k in guna.kootas)
    step = (360 - 2 * _KNOT) / (total - 1 + _GAP * (len(guna.kootas) - 1))
    out, at = [], 0.0
    for k in guna.kootas:
        for state in beads(k.awarded, k.max_points):
            angle = math.radians(-90 + _KNOT + at * step)
            out.append({"x": round(_CENTRE + _RADIUS * math.cos(angle), 1), "y": round(_CENTRE + _RADIUS * math.sin(angle), 1),
                        "state": state, "check": k.name})
            at += 1
        at += _GAP
    return out


def moon(chart: Chart) -> dict:
    """The Moon's sign and star, and the coin that shows the sign."""
    m = next(p for p in chart.planets if p.name == "Moon")
    english = m.rashi.split(" ")[0]
    assert any(r.split(" ")[0] == english for r in RASHIS), m.rashi
    return {"rashi": m.rashi, "nakshatra": m.nakshatra, "coin": english.lower()}


def page(guna: GunaMilan, groom_chart: Chart, bride_chart: Chart) -> dict:
    return {
        "string": string(guna),
        "beads": {k.name: beads(k.awarded, k.max_points) for k in guna.kootas},
        "checks": CHECKS,
        "full": [k for k in guna.kootas if k.awarded >= k.max_points],
        "none": [k for k in guna.kootas if k.awarded == 0],
        "moons": (moon(groom_chart), moon(bride_chart)),
    }
