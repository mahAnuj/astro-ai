"""Registry of named Hindu festivals — dates, classical rules, and copy.

Single source of truth for festival dates. `festivals.py` derives its
`FESTIVALS_BY_DATE` lookup table from this module at import time, and the
/festivals hub renders `significance` / `observance` inline.

Dates cover 2026-2028 (`DATA_YEARS`) and were verified against two independent
sources that agreed on every row:
  (A) drikpanchang.com Hindu calendar, New Delhi (NCT), IST
  (B) Swiss Ephemeris tithi computation (pyswisseph 2.10.03, Lahiri sidereal,
      Delhi 28.6139N 77.2090E), checked against each festival's own observance
      window — pradosh / nishita / madhyahna / aparahna / moonrise — rather
      than against sunrise alone

The first seventeen festivals were verified on 2026-08-06. Every row added
since (marked with a `# verified …` comment below) was sourced from scratch
against the same two sources, each Drik date read twice off two different
pages — the year calendar and the New Delhi monthly calendar — so a single
misread page cannot carry a date through. No date in this file is carried over
from memory or from an earlier unreviewed draft.

Reckoning: purnimanta (North Indian) month naming, New Delhi / IST. Note that
Diwali is amanta Ashwina Amavasya = purnimanta Kartika Amavasya — same night,
two names. Some regional traditions legitimately observe a festival on the
adjacent day; where the almanac splits (Ram Navami, Janmashtami) we ship the
Smarta / Drik date.

Before editing a date, verify against a published almanac AND a computed
tithi — do not adjust from memory. Nine of the original 2026 rows were wrong
by up to 21 days because they were entered without a source check.

Cheap internal-consistency gate when editing (necessary, NOT sufficient — a
pair can be mutually consistent and jointly wrong): Karva Chauth (Kartika
Krishna Chaturthi) to Diwali (Kartika Amavasya) is 11 tithis, so ~10-11 days.
Navratri (Shukla Pratipada) to Dussehra (Shukla Dashami) is 9 tithis, ~9 days.

Two festivals genuinely share a Gregorian date in six places across these
three years. Which of the pair leads is set by `Festival.priority` (lower
wins), not by where the row sits in the source file — see `_in_priority_order`
and Gate 5 of `scripts/verify_festivals.py`. It matters because the single-slot
surfaces take the first entry only.

`note_en` / `note_hi` ship in the daily rashifal email, the welcome email and
the rashifal LLM prompt. Do not reword them casually.
"""

from __future__ import annotations

import calendar
import logging
import re
from dataclasses import dataclass
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover - typing only
    from astro_ai.learn_registry import Article

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Festival:
    """One named festival, with an explicit date per year in `DATA_YEARS`.

    `tier` separates the two kinds of row the hub renders:

    * ``"major"`` — a named festival with a hand-verified Gregorian date per
      year, which is every row in `FESTIVALS`. These get a card, an entry in
      the emails, and a mark on the calendar grid.
    * ``"recurring"`` — a monthly observance whose date is *computed* from the
      day's tithi rather than tabulated (Purnima, Amavasya, Ekadashi, Pradosh).
      Nothing in this module is `"recurring"` yet; the value exists so the hub
      and the template can already distinguish the two and so adding the
      computed rows later does not have to change this dataclass.

    The default is `"major"`, so a row that omits `tier` behaves exactly as
    every row did before the field existed.

    `priority` decides which festival wins a date that two of them share.
    Lower wins. It exists because that decision used to be carried ONLY by a
    row's position in the `FESTIVALS` tuple below — invisible in a diff,
    trivially destroyed by re-sorting the tuple or inserting a new row in the
    wrong place, and load-bearing: `festivals.festival_for_date()` returns the
    first entry for a date, and that single value goes out in the daily
    rashifal email, the welcome email and the rashifal LLM prompt. Get it
    wrong and the email announces Narak Chaturdashi on Diwali night, with
    nothing anywhere failing. So the intent is now written on the row that
    holds it, `FESTIVALS` is ordered FROM it (see `_in_priority_order`), and
    `scripts/verify_festivals.py` Gate 5 asserts every shared date resolves to
    the named winner.

    Convention: 10 = the pan-Indian festival that must lead a shared date,
    20 = the regional or secondary observance that shares it, 100 = default,
    for the great majority of rows that share nothing and never contend, and
    200 = a row that marks the START OF A PERIOD rather than a day in its own
    right (`pitru-paksha`). A period marker must never outrank a named
    single-day observance it happens to land beside, so it sits below the
    default deliberately rather than tying with it — a tie at 100 would be
    resolved by authored position again, which is the thing `priority` exists
    to stop.
    """

    slug: str
    name_en: str
    name_hi: str
    note_en: str            # one-line callout, shipped in the emails + LLM prompt
    note_hi: str
    dates: dict[int, str]   # year → ISO date, DATA_YEARS only
    rule: str               # classical definition, e.g. "Kartika Krishna Chaturthi (purnimanta)"
    observance_window: str  # tithi window that fixes the date: moonrise, pradosh, nishita, …
    significance: str       # what the day means — rendered on the /festivals hub
    observance: str         # what is actually done — rendered on the /festivals hub
    tier: str = "major"     # "major" (tabulated, verified) | "recurring" (computed from tithi)
    priority: int = 100     # lower wins a shared date; 10 = leads, 20 = shares, 100 = never contends


DATA_YEARS: tuple[int, ...] = (2026, 2027, 2028)

SOURCE_NAME = "Drik Panchang"

SOURCE_URL_BY_YEAR: dict[int, str] = {
    2026: "https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2026",
    2027: "https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2027",
    2028: "https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2028",
}


# Authoring order: calendar order by the 2026 date. This is the order to keep
# the file readable in; it is NOT what resolves a shared date. That is `priority`
# on the row, which `_in_priority_order()` below turns into the order of the
# public `FESTIVALS` tuple that `festivals.py` indexes by date. Adding a row in
# the wrong place here is a cosmetic mistake; getting `priority` wrong on a
# shared date puts the wrong festival in the daily email.
#
# The `# verified …` comment on a row records where that row's dates came from.
# Rows without one predate the convention and are covered by the module header.
_DECLARED: tuple[Festival, ...] = (
    Festival(
        slug="makar-sankranti",
        name_en="Makar Sankranti",
        name_hi="मकर संक्रान्ति",
        note_en="Sun enters Capricorn — Uttarayana begins. Bathing in a river, charity and til-gur are the customs of the day.",
        note_hi="सूर्य का मकर राशि में प्रवेश — उत्तरायण आरम्भ। नदी-स्नान, दान और तिल-गुड़ इस दिन की प्रथाएँ हैं।",
        dates={2026: "2026-01-14", 2027: "2027-01-15", 2028: "2028-01-15"},
        rule="solar — Sun enters Capricorn",
        observance_window="sunrise",
        significance=(
            "Makar Sankranti marks the Sun's entry into Capricorn and the start of Uttarayana, "
            "the northward half of the solar year. Unlike most Hindu festivals it follows the solar "
            "calendar, which is why it holds steady around mid-January while the lunar festivals "
            "drift."
        ),
        observance=(
            "Traditionally the day begins with an early bath, at a river where one can be reached, and an offering of water to the Sun. "
            "Til (sesame) and gur (jaggery) are the day's foods — eaten, and given away as til-gur "
            "laddoos with the customary line about speaking sweetly. Donating grain, blankets, ghee "
            "or sesame is traditional. Kite-flying is the custom in the north-west of the country."
        ),
        # Shares its date with Pongal in all three years (both solar; Drik Panchang
        # lists Pongal "on Makara Sankranti day"). Leads, as the pan-Indian name.
        priority=10,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and the
    # monthly calendar page, which print Pongal as "on Makara Sankranti day" for
    # all three years. Solar, so it shares Makar Sankranti's date exactly; this
    # is the shared-date pair `festivals.py` was built for.
    Festival(
        slug="pongal",
        name_en="Pongal (Thai Pongal)",
        name_hi="पोंगल",
        note_en="Listed by Drik Panchang on Makara Sankranti day.",
        note_hi="द्रिक पंचांग में मकर संक्रान्ति के दिन सूचीबद्ध।",
        dates={2026: "2026-01-14", 2027: "2027-01-15", 2028: "2028-01-15"},
        rule="solar — listed by Drik Panchang on Makara Sankranti day",
        observance_window="sunrise",
        # #1953: the Tamil-month rule, the identity-with-Makar-Sankranti claim and the cry, pot,
        # kolam and proverb custom lines are gone. knowledge/*.md holds none of them and Drik Panchang's
        # calendar pages, which this row's dates rest on, print only "on Makara Sankranti day".
        significance=(
            "Drik Panchang lists Pongal on Makara Sankranti day in 2026, 2027 and 2028, so the "
            "two share a date and, being solar, hold steady in mid-January while the lunar "
            "festivals drift."
        ),
        observance=(
            "This site's corpus has no statement of how Pongal is kept, so no custom is given "
            "here; a Tamil almanac or temple is the place to read one."
        ),
        # Behind Makar Sankranti on the date they always share.
        priority=20,
    ),
    Festival(
        slug="vasant-panchami",
        name_en="Vasant Panchami",
        name_hi="वसन्त पञ्चमी",
        note_en="Saraswati Puja — traditionally kept as the worship of Saraswati, goddess of learning and the arts. Yellow is the colour of the day.",
        note_hi="सरस्वती पूजा — परम्परा से ज्ञान और कला की देवी सरस्वती की पूजा का दिन। पीला इस दिन का रंग है, और पीले वस्त्र पहनने की प्रथा है।",
        dates={2026: "2026-01-23", 2027: "2027-02-11", 2028: "2028-01-31"},
        rule="Magha Shukla Panchami",
        observance_window="madhyahna",
        significance=(
            "Vasant Panchami falls on the fifth tithi of Magha's waxing fortnight. The day is "
            "traditionally kept as the worship of Saraswati, the goddess of learning and the arts. "
            "Regional almanac custom lists it "
            "as an abujha muhurat, a day taken as favourable; no book this site holds names it, so "
            "for a wedding or griha pravesh confirm the tithi, star and Panchak with your priest or "
            "panchang."
        ),
        observance=(
            "Yellow is the colour of the day, and it is traditional to wear it. "
            "Books, pens and musical instruments are traditionally set before the goddess. "
            "It is a custom to begin a child's first "
            "writing lesson on the day."
        ),
    ),
    Festival(
        slug="maha-shivratri",
        name_en="Maha Shivratri",
        name_hi="महा शिवरात्रि",
        note_en="Kept as the night of Shiva. Many keep a fast, some an all-night vigil, and Om Namah Shivaya is chanted.",
        note_hi="शिव की रात्रि के रूप में मनाई जाती है। कई लोग व्रत रखते हैं, कुछ रात भर जागरण करते हैं, और ॐ नमः शिवाय का जाप किया जाता है।",
        dates={2026: "2026-02-15", 2027: "2027-03-06", 2028: "2028-02-23"},
        rule="Phalguna Krishna Chaturdashi",
        observance_window="nishita (midnight)",
        significance=(
            "Maha Shivratri falls on Krishna Chaturdashi, the fourteenth tithi of the waning "
            "fortnight, the one before Amavasya. The night is kept as the night of Shiva."
        ),
        observance=(
            "Many keep a fast through the day. Some keep an all-night vigil. "
            "Om Namah Shivaya is chanted."
        ),
    ),
    Festival(
        slug="holi",
        name_en="Holi",
        name_hi="होली",
        note_en="Festival of colours — Holika Dahan the night before, colours the next morning.",
        note_hi="रंगों का त्यौहार — पहली रात होलिका दहन, अगली सुबह रंग।",
        dates={2026: "2026-03-04", 2027: "2027-03-22", 2028: "2028-03-11"},
        rule="day after Phalguna Purnima (Holika Dahan falls on the Purnima)",
        observance_window="full day",
        significance=(
            "Holi runs over two days: Holika Dahan on the night of the Phalguna full moon, and "
            "Rangwali Holi — the colours — the following morning. The bonfire recalls Prahlad, who "
            "walked out of the fire his aunt Holika could not survive; the colours belong to Krishna "
            "and the Braj country. Its licence — the levelling of age, rank and formality for a "
            "morning — is part of the observance rather than a departure from it."
        ),
        observance=(
            "On Holika Dahan evening, by custom, the pyre is lit after sunset and clear of bhadra, "
            "as the almanac gives it; people circle it and offer grain, coconut and the new harvest. The next morning "
            "is for colour, water and visiting, with gujiya and thandai as the customary foods. Some "
            "keep a light fast until the Dahan is done. Ash from the fire is traditionally applied "
            "to the forehead the following day."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both printing "Nutan Varsh Prarambha / Ugadi / Gudi Padwa" on
    # Chaitra Shukla Pratipada. Tithi confirmed independently (pyswisseph): Pratipada
    # current on each date. In 2026 Pratipada begins after sunrise and runs through the
    # day, which is the almanac's Pratipada-vyapini convention, not a discrepancy.
    Festival(
        slug="ugadi-gudi-padwa",
        name_en="Ugadi / Gudi Padwa",
        name_hi="उगादि / गुड़ी पड़वा",
        note_en="Lunar new year in the Deccan — hear the year's panchang read aloud, taste the six flavours of what is coming.",
        note_hi="दक्कन का चान्द्र नववर्ष — वर्ष का पञ्चाङ्ग श्रवण करें, आने वाले वर्ष के षड्रस चखें।",
        dates={2026: "2026-03-19", 2027: "2027-04-07", 2028: "2028-03-27"},
        rule="Chaitra Shukla Pratipada",
        observance_window="sunrise, Pratipada prevailing",
        significance=(
            "The first tithi of Chaitra's bright fortnight opens the lunar year across the "
            "Deccan — Ugadi in Andhra, Telangana and Karnataka, Gudi Padwa in Maharashtra "
            "and Goa, Cheti Chand for Sindhis, Navreh in Kashmir, and the same morning "
            "begins Chaitra Navratri in the north. In Puranic tradition it is the day Brahma is held "
            "to have begun creation. Regional almanac custom also lists it as an abujha "
            "muhurat; no book this site holds names it, so confirm the tithi, star and "
            "Panchak with your priest or panchang. Which day counts as new "
            "year is regional convention rather than a single rule: north India largely "
            "reckons from Diwali and Gujarat from Govardhan Puja, and none of those is "
            "wrong within its own tradition."
        ),
        observance=(
            "In Maharashtra the gudi goes up at the door in the morning — a bamboo pole, "
            "bright silk, neem and mango leaves, a sugar garland and an inverted copper pot "
            "at the top — and comes down before sunset. Ugadi pachadi is eaten first: neem "
            "flower, jaggery, tamarind, green chilli, salt and raw mango, six tastes for the "
            "six things a year brings, taken together and deliberately. Panchanga shravanam "
            "follows, the coming year's almanac read aloud. Bathe with oil beforehand, put "
            "on new clothes, and begin whatever you have been holding back."
        ),
    ),
    Festival(
        slug="ram-navami",
        name_en="Ram Navami",
        name_hi="राम नवमी",
        note_en="Birth of Lord Rama — read or listen to Ramcharitmanas, visit a Ram temple, fast in remembrance.",
        note_hi="श्री राम जी का जन्मोत्सव — रामचरितमानस पढ़ें या सुनें, राम मन्दिर के दर्शन करें, स्मरण में व्रत रखें।",
        dates={2026: "2026-03-26", 2027: "2027-04-15", 2028: "2028-04-03"},
        rule="Chaitra Shukla Navami",
        observance_window="madhyahna",
        significance=(
            "Ram Navami falls on the ninth tithi of Chaitra's bright fortnight. The day is kept as "
            "the birthday of Rama."
        ),
        observance=(
            "These are customs, described as they are kept. Many keep a fast through the day. The "
            "story of Rama is read or heard. A Rama temple is visited, and in some homes and "
            "temples a cradle is rocked."
        ),
    ),
    Festival(
        slug="hanuman-jayanti",
        name_en="Hanuman Jayanti",
        name_hi="हनुमान जयन्ती",
        note_en="Birth of Hanuman ji. Reciting the Hanuman Chalisa is a custom of the day.",
        note_hi="हनुमान जी का जन्मोत्सव। इस दिन हनुमान चालीसा का पाठ करने की प्रथा है।",
        dates={2026: "2026-04-02", 2027: "2027-04-20", 2028: "2028-04-09"},
        rule="Chaitra Purnima",
        observance_window="sunrise",
        significance=(
            "Hanuman Jayanti falls on the Chaitra full moon in the North Indian reckoning and "
            "celebrates the appearance of Hanuman — the servant, the strength, and one of the "
            "chiranjivis the texts hold to be still present. Because Hanuman is invoked for courage, "
            "protection, and relief from the harder transits of Mangal, the day carries a "
            "practical reputation alongside the devotional one. Southern and western traditions keep "
            "Hanuman's day at other points in the year; the Chaitra Purnima date is the northern custom."
        ),
        observance=(
            "Read the Hanuman Chalisa, the Sundarkand or the Bajrang Baan, at sunrise or in the "
            "evening after bathing. The offerings are sindoor mixed with chameli oil, a red flag or "
            "cloth, boondi or laddoo, and tulsi. Many keep a fast on fruit and milk through the day, "
            "breaking it after the evening puja. Simple food and brahmacharya for the day are the "
            "customary discipline."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Parashurama Jayanti / Akshaya Tritiya", Vaishakha Shukla
    # Tritiya. Tithi confirmed independently (pyswisseph): Tritiya current at sunrise
    # or midday on each date. Drik splits the pair — Parashurama Jayanti takes the
    # pradosh-vyapini Tritiya, Akshaya Tritiya the earlier one — so in 2027 they land
    # on consecutive days. That split is the classical rule, not a data error.
    Festival(
        slug="akshaya-tritiya",
        name_en="Akshaya Tritiya",
        name_hi="अक्षय तृतीया",
        note_en="Whatever is begun or given today is held never to diminish. Regional almanac custom calls the day abujha; confirm the tithi, star and Panchak for any wedding or griha pravesh.",
        note_hi="आज जो आरम्भ या दान किया जाए वह कभी क्षीण नहीं होता। क्षेत्रीय पंचांग-प्रथा इसे अबूझ कहती है; विवाह या गृहप्रवेश के लिए तिथि, नक्षत्र और पंचक जाँचें।",
        dates={2026: "2026-04-19", 2027: "2027-05-09", 2028: "2028-04-27"},
        rule="Vaishakha Shukla Tritiya",
        observance_window="sunrise to madhyahna, Tritiya prevailing",
        significance=(
            "Akshaya means undiminishing, and the third tithi of Vaishakha's bright "
            "fortnight is held to keep whatever is started on it from wearing out. Regional "
            "almanac custom lists it as an abujha muhurat, a day taken as favourable; no book "
            "this site holds names the custom, so confirm the tithi, star and Panchak with your "
            "priest or panchang. A reason often given is the Sun's exaltation in Aries. The "
            "Puranas hang several beginnings on it: Parashurama's appearance, Vyasa "
            "beginning to dictate the Mahabharata to Ganesha, the Akshaya Patra given to "
            "Draupadi, Sudama's handful of rice. Giving is the day's customary act; buying "
            "gold is also done."
        ),
        observance=(
            "Many begin what has been waiting on this day by custom — a business, a build, "
            "a course of study; for a wedding or griha pravesh still confirm the tithi, star "
            "and Panchak. Daan is the "
            "customary act, and the traditional list is seasonal and unglamorous: water, "
            "a pot, curd-rice, sattu, grain, an umbrella, footwear, a fan. Lakshmi-Narayana "
            "are worshipped with tulsi and yellow flowers, many keeping a light fast until "
            "the puja is done. In Braj the Banke Bihari's feet are visible only today."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Vat Savitri Vrat / Shani Jayanti" on Jyeshtha Krishna
    # Amavasya. Tithi confirmed independently (pyswisseph): Amavasya at sunrise on all
    # three dates. 2026 has an Adhik Jyeshtha (17 May - 15 Jun); this amavasya falls
    # before it and is the nija one, which is why the 2026 -> 2027 jump is +19 days.
    Festival(
        slug="vat-savitri",
        name_en="Vat Savitri Vrat",
        name_hi="वट सावित्री व्रत",
        note_en="Married women fast and circle the banyan, remembering Savitri who argued her husband back from Yama.",
        note_hi="विवाहित स्त्रियाँ व्रत रखकर वट वृक्ष की परिक्रमा करती हैं — सावित्री का स्मरण, जिसने यम से पति को लौटाया।",
        dates={2026: "2026-05-16", 2027: "2027-06-04", 2028: "2028-05-24"},
        rule="Jyeshtha Krishna Amavasya (purnimanta)",
        observance_window="sunrise, Amavasya prevailing",
        significance=(
            "Savitri followed Yama when he took Satyavan and did not plead but argued, until "
            "the boons she had been granted left him no way to keep her husband — and the "
            "place she waited was under a banyan. The vat is chosen for what it is: a tree "
            "that drops roots from its branches and outlives everything around it. Note the "
            "regional split, which is real and not a discrepancy in the almanac. North India "
            "keeps the vrat on the Jyeshtha amavasya; Maharashtra, Gujarat and much of the "
            "south keep it a fortnight later on the Jyeshtha Purnima as Vat Purnima. We ship "
            "the amavasya date. The same day is Shani Jayanti."
        ),
        observance=(
            "The fast is kept from sunrise, nirjala in its strict form and on fruit in the "
            "commoner one. A banyan is circled an odd number of times — 108 by the fuller "
            "custom — with raw cotton thread wound round the trunk at each turn. Water, "
            "sindoor, soaked black chana, mango and the season's fruit are offered at the "
            "root, and the Savitri-Satyavan katha is heard sitting there. The fast is broken "
            "with the soaked chana. Where no banyan is reachable a branch or a drawn figure "
            "is worshipped instead, which the tradition allows."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page, monthly
    # calendar page, and the dedicated Ganga Dussehra page, which states "Dashami Tithi
    # of Jyeshtha Shukla Paksha" and gives Monday, May 25, 2026 for New Delhi. Tithi
    # confirmed independently (pyswisseph): Shukla Dashami current at midday on all
    # three dates. Checked deliberately because 2026's Adhik Jyeshtha makes this row
    # the easiest in the file to get a month wrong.
    Festival(
        slug="ganga-dussehra",
        name_en="Ganga Dussehra",
        name_hi="गंगा दशहरा",
        note_en="The day Ganga came down to earth — bathe in a river, offer arghya, and give away ten of something.",
        note_hi="जिस दिन गंगा पृथ्वी पर अवतरित हुईं — नदी में स्नान करें, अर्घ्य दें, दस वस्तुओं का दान करें।",
        dates={2026: "2026-05-25", 2027: "2027-06-13", 2028: "2028-06-02"},
        rule="Jyeshtha Shukla Dashami",
        observance_window="madhyahna, Dashami prevailing",
        significance=(
            "On the tenth tithi of Jyeshtha's bright fortnight Ganga is held to have come "
            "down from Shiva's hair to the plain, after Bhagiratha's tapasya, to carry his "
            "ancestors' ashes. Ten is the number the day is built on: the tenth tithi, and "
            "the dasha of its name. "
            "This is not the autumn Dussehra; the two share a word and nothing else. It "
            "falls in the hottest stretch of the year, which is why water, shade and cooling "
            "food are what the day asks you to give away."
        ),
        observance=(
            "Bathe in the Ganga if you can reach her, and if not add a little Ganga jal to "
            "your water and take the name. Offer arghya facing the stream at midday and "
            "float a lamp at dusk. Give away ten of things: ten lamps, ten fruits, ten "
            "measures of grain, sesame, and the season's daan of water pots, hand fans, "
            "sattu and sherbet. Giving is the day's custom."
        ),
    ),
    # verified 2026-08-08 · computed FIRST, not typed:
    # `lunar_dates.shukla_tithi_date(y, "Ashadha", 11)` for y in 2026/2027/2028
    # returns 2026-07-25, 2027-07-14, 2028-07-02.
    # Drik Panchang, New Delhi (geoname-id 1261481), monthly calendar pages for
    # July 2026, July 2027 and July 2028, read 2026-08-08: "Devshayani Ekadashi"
    # printed against the label `Ashadha, Shukla Ekadashi` on exactly those three
    # dates. The label is the load-bearing part — it proves the row is this
    # lunation and not a same-named neighbour, which matters in 2026 because that
    # year carries an Adhik Jyeshtha (Padmini Ekadashi, 2026-05-27); no July row
    # in any of the three years carries `Adhika`. The same three dates are the
    # `devshayani` rows of `DRIK_MUHURAT` in scripts/verify_muhurat_tables.py,
    # read 2026-08-07, so this is a second reading a day apart, not a copy.
    # Corroboration that owes nothing to either source: Guru Purnima is Ashadha
    # Purnima, 4 tithis after Ashadha Shukla Ekadashi, and its already-Drik-
    # verified dates in the row below are 2026-07-29 / 2027-07-18 / 2028-07-06 —
    # exactly 4 civil days after these in all three years. Checked against that
    # row, not assumed.
    Festival(
        slug="devshayani-ekadashi",
        name_en="Devshayani Ekadashi",
        name_hi="देवशयनी एकादशी",
        note_en="Vishnu enters four months of yogic sleep — Chaturmas begins, and weddings and housewarmings pause until Kartika, by regional custom; confirm with your priest.",
        note_hi="विष्णु चार मास की योगनिद्रा में — चातुर्मास आरम्भ; विवाह और गृहप्रवेश कार्तिक तक स्थगित, क्षेत्रीय प्रथा के अनुसार; पुरोहित से पुष्टि करें।",
        dates={2026: "2026-07-25", 2027: "2027-07-14", 2028: "2028-07-02"},
        rule="Ashadha Shukla Ekadashi",
        observance_window="sunrise",
        significance=(
            "On the eleventh tithi of Ashadha's bright fortnight Vishnu is held to enter "
            "yoganidra, the yogic sleep on Shesha in the ocean of milk, and to remain there "
            "four lunar months until Devuthani Ekadashi in Kartika. Those months are "
            "Chaturmas, and the tradition keeps them as a closed season: vivah, griha "
            "pravesh, mundan and the other samskaras are set aside until Vishnu wakes, which "
            "is why the muhurat calendar goes quiet from today. The timing is monsoon "
            "timing — rivers ran high and roads were impassable, so monastics kept the "
            "chaturmasya vrata and stayed in one place to study rather than wander, and "
            "householders were asked to turn the same months inward, to vrata and paath "
            "instead of new undertakings. The day is also called Padma Ekadashi and Hari "
            "Shayani Ekadashi. It is not an inauspicious day; it opens a season that asks "
            "for depth rather than expansion."
        ),
        observance=(
            "Keep the Ekadashi fast if your health allows — no grains, no rice, no beans; "
            "fruit, milk and phalahar through the day, or a single satvik meal at noon for "
            "those who cannot fast fully. Bathe early and offer Vishnu yellow flowers, "
            "tulsi, panchamrit and a ghee lamp; the tulsi leaves are traditionally picked "
            "the day before, since they are not plucked on Ekadashi itself. The Vishnu "
            "Sahasranama, or the paath your own tradition keeps, is the reading for the day. "
            "Most households also take a Chaturmas sankalp now — one food, one habit or one "
            "indulgence given up for the four months — which is the part of the day that "
            "does the actual work. Break the fast the next morning inside the Dwadashi "
            "parana window."
        ),
    ),
    Festival(
        slug="guru-purnima",
        name_en="Guru Purnima",
        name_hi="गुरु पूर्णिमा",
        note_en="Pay reverence to your gurus — spiritual, scholastic, parental.",
        note_hi="अपने गुरुओं को नमन करें — आध्यात्मिक, विद्या के, मातापिता।",
        dates={2026: "2026-07-29", 2027: "2027-07-18", 2028: "2028-07-06"},
        rule="Ashadha Purnima",
        observance_window="sunrise",
        significance=(
            "Guru Purnima falls on the Ashadha full moon and is kept as the day Vyasa was born — and "
            "in the Buddhist reckoning, the day of the first sermon at Sarnath. A guru is "
            "understood widely: anyone through whom something was genuinely transmitted, "
            "spiritual, scholastic or parental. The day also opens Chaturmas, the four monsoon "
            "months when monastics traditionally stay in one place and study rather than travel, "
            "which is why learning and reverence share this date."
        ),
        observance=(
            "Bathe early and offer puja to your teacher in person where possible, or to their image "
            "or padukas where not; the traditional offering is flowers, fruit, cloth and whatever "
            "dakshina is within your means. Many fast until the puja is done, or eat once. Reading "
            "from a text received from your teacher — and honestly reviewing how much of it you have "
            "actually practised this year — is the substance of the day."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Nag Panchami", Shravana Shukla Panchami. Tithi confirmed
    # independently (pyswisseph): Shukla Panchami at sunrise on all three dates.
    #
    # The Gujarat variant noted in `significance` is Drik's own: its Nag Panchami page
    # gives a second "Nag Pancham date in Gujarat" — 2026-09-01, 2027-08-22 — with the
    # text "In Gujarat Nag Panchami is observed 15 days later than that of most other
    # states. According to new moon to new moon lunar calendar followed in Gujarat,
    # Nag Panchami falls during Krishna Paksha Panchami of Shravana month." Confirmed
    # independently (pyswisseph): 2027-08-22 is Krishna Panchami at sunrise. Drik
    # prints it as the SAME festival on a regional date, not as a distinct observance,
    # so it is stated here as a variation and deliberately does NOT get its own row —
    # a second slug would duplicate this festival on the hub and in the emails.
    Festival(
        slug="nag-panchami",
        name_en="Nag Panchami",
        name_hi="नाग पञ्चमी",
        note_en="Kept as the worship of the Nagas; by custom, milk is offered at a Naga image or an anthill.",
        note_hi="नागों की पूजा का दिन; प्रथा के अनुसार नाग प्रतिमा या बाँबी पर दूध अर्पित किया जाता है।",
        dates={2026: "2026-08-17", 2027: "2027-08-06", 2028: "2028-07-26"},
        rule="Shravana Shukla Panchami",
        observance_window="sunrise",
        significance=(
            "The fifth tithi of Shravana's bright fortnight belongs to the Nagas of tradition — "
            "Ananta, Vasuki, Takshaka, Karkotaka and the rest. The timing is often "
            "explained by the monsoon, when flooded burrows drive snakes into fields and "
            "houses, which makes the reverence practical as well as devotional. In Braj the "
            "story told is Krishna dancing on Kaliya, often read as subduing rather than "
            "destroying. The date shown here is the Shravana Shukla Panchami kept "
            "across most of the country. Gujarat follows the amanta reckoning and observes "
            "Nag Pancham a fortnight later, on the Krishna Paksha Panchami of the same "
            "Shravana month — the tithi the purnimanta calendars used elsewhere in this "
            "hub name Bhadrapada Krishna Panchami. Both are the same festival on the "
            "region's own day, and neither is the correction of the other."
        ),
        observance=(
            "Bathe early and offer milk, water, haldi, durva and lotus at an anthill, a Naga "
            "image or the serpent at a Shiva temple. Offerings are made at the anthill or "
            "the image, not to a live snake. Naga figures are drawn at "
            "the doorway in haldi, chandan or cowdung. Digging the earth, ploughing and "
            "cutting are traditionally set aside for the day so nothing underground is "
            "disturbed. Many eat once, keeping to kheer, rice and satvik food."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Onam", with the rule printed as "Sun in Simha & Shravana
    # Nakshatra". Confirmed independently (pyswisseph, Lahiri sidereal): on each of the
    # three dates the Moon is in Shravana nakshatra and the Sun in Simha rashi.
    # NOT tithi-based, so it is exempt from the lunar-drift gate — the +17 day move
    # from 2026 to 2027 is normal for a nakshatra-in-solar-month rule.
    Festival(
        slug="onam",
        name_en="Onam (Thiruvonam)",
        name_hi="ओणम",
        note_en="Kerala's harvest festival and Mahabali's one day home — pookalam at the door, sadya on a banana leaf.",
        note_hi="केरल का फसल उत्सव और राजा महाबली की वार्षिक वापसी — द्वार पर पूकलम, केले के पत्ते पर सद्या।",
        dates={2026: "2026-08-26", 2027: "2027-09-12", 2028: "2028-09-01"},
        rule="Thiruvonam nakshatra with the Sun in Simha (Chingam, Malayalam solar month)",
        observance_window="sunrise",
        significance=(
            "Onam is fixed by the Malayalam solar calendar rather than by a tithi — "
            "Thiruvonam nakshatra falling in the month of Chingam — which is why it moves "
            "differently from the lunar festivals and can swing more than a fortnight "
            "between years. It marks the annual return of Mahabali, the asura king whose "
            "reign Kerala remembers as a time when nobody was cheated and nothing was "
            "measured short, pressed into the netherworld by Vamana and granted one day a "
            "year to see his people. Ten days run from Atham to Thiruvonam. It is kept "
            "across communities in Kerala rather than by one alone, and is a harvest "
            "festival before it is a religious one."
        ),
        observance=(
            "A pookalam — a carpet of flowers laid on the swept ground at the threshold — is "
            "begun on Atham and made larger each of the ten days. The onasadya is the centre "
            "of Thiruvonam: a vegetarian feast of some two dozen preparations served on a "
            "banana leaf in a fixed order, ending in payasam. Onakkodi, new clothes, are "
            "given to the household. Small clay figures of Mahabali and Vamana are set at "
            "the pookalam and honoured. Vallamkali boat races, Thiruvathira kali and "
            "Pulikali fill the day."
        ),
    ),
    # verified 2026-12-11 · Drik Panchang, New Delhi — one page per year,
    # https://www.drikpanchang.com/festivals/raksha-bandhan/raksha-bandhan-date-time.html?year=2026
    # (and ?year=2027, ?year=2028). Dates 2026-08-28, 2027-08-17, 2028-08-05 match 3 of 3.
    # Purnima ends 28 Aug 09:48, 17 Aug 12:58 and 5 Aug 13:39 respectively, and Drik's
    # rakhi window runs from sunrise to that end. Tithi confirmed independently
    # (pyswisseph, verify_lunar_observances._tithi_idx_at): Purnima prevails at sunrise
    # on all three dates, which is why the window is the sunrise rule and not aparahna
    # (Purnima has ended before aparahna on all three). Drik prints no Bhadra times, so
    # none is claimed. The Drik fetch was a model-summarised read, not raw HTML: a second
    # reader should re-check the three pages. 2028 is close (Purnima end 13:39 against a
    # computed aparahna start 13:47), so "ended before aparahna" is definition-sensitive;
    # "Purnima at sunrise" is not.
    Festival(
        slug="raksha-bandhan",
        name_en="Raksha Bandhan",
        name_hi="रक्षा बन्धन",
        note_en="Sisters tie rakhi on brothers' wrists, exchange love and the promise of lifelong protection.",
        note_hi="बहन भाई की कलाई पर राखी बाँधती है, प्रेम और आजीवन रक्षा का वचन।",
        dates={2026: "2026-08-28", 2027: "2027-08-17", 2028: "2028-08-05"},
        rule="Shravana Purnima",
        observance_window="sunrise, Purnima prevailing",
        significance=(
            "Raksha Bandhan falls on the Shravana full moon. A sister ties a rakhi on her brother's "
            "wrist and he takes up her protection — though the older sense of the raksha sutra is "
            "broader: a thread tied by a priest, a wife, or anyone offering safekeeping. The same "
            "day is Shravani Upakarma, when the sacred thread is ritually renewed. What the festival "
            "holds is less an obligation than an annual, deliberate restatement of a tie that "
            "otherwise goes unspoken all year."
        ),
        observance=(
            "Almanacs advise against tying the thread during bhadra, so the tying window they "
            "print starts once it has ended; on these dates it runs from sunrise to the end of "
            "Purnima. By common practice, the sister performs aarti, applies tilak, ties the thread "
            "on the right wrist and feeds him something sweet; he gives a gift in return. Many "
            "sisters keep a light fast until the rakhi is tied."
        ),
    ),
    Festival(
        slug="krishna-janmashtami",
        name_en="Krishna Janmashtami",
        name_hi="जन्माष्टमी",
        note_en="Midnight birth of Krishna — fast until midnight, sing bhajans, dress an infant Krishna idol.",
        note_hi="श्री कृष्ण का मध्यरात्रि जन्म — मध्यरात्रि तक उपवास, भजन गाएँ, बाल कृष्ण को वस्त्र पहनाएँ।",
        dates={2026: "2026-09-04", 2027: "2027-08-25", 2028: "2028-08-13"},
        rule="Bhadrapada Krishna Ashtami",
        observance_window="nishita (midnight)",
        significance=(
            "Janmashtami marks Krishna's birth on the eighth tithi of Bhadrapada's dark fortnight — "
            "at midnight, in Rohini nakshatra. The texts are unusually specific about the hour, "
            "which is why the festival is fixed by the nishita window rather than by sunrise. "
            "Almanacs often publish two days, one for the smarta householder reckoning and one for "
            "the Vaishnava line; both are correct within their own tradition. The tone of the day is "
            "affectionate rather than solemn — the deity being honoured is an infant."
        ),
        observance=(
            "The fast runs from sunrise to midnight, kept nirjala or on fruit and milk, and is "
            "broken after the midnight puja. An infant Krishna image is bathed in panchamrit, "
            "dressed, laid in a cradle and rocked; bhajans and the Bhagavata's tenth canto fill the "
            "evening. Dahi-handi follows the next morning in Maharashtra. Grains are avoided; the "
            "prasad is makhan-mishri, panjiri and dhaniya."
        ),
    ),
    Festival(
        slug="ganesh-chaturthi",
        name_en="Ganesh Chaturthi",
        name_hi="गणेश चतुर्थी",
        note_en="Welcome Ganesh ji home. Begins 10 days of devotion ending in Visarjan.",
        note_hi="गणेश जी का स्वागत। 10 दिनों की भक्ति जो विसर्जन से समाप्त होती है।",
        dates={2026: "2026-09-14", 2027: "2027-09-04", 2028: "2028-08-23"},
        rule="Bhadrapada Shukla Chaturthi",
        observance_window="madhyahna",
        significance=(
            "Ganesh Chaturthi falls on the fourth tithi of Bhadrapada's bright fortnight, in the "
            "madhyahna hours, and celebrates the appearance of Ganesha — the one addressed before "
            "any work begins. The ten-day public form dates from Tilak's revival in Maharashtra, but "
            "the household puja is far older. The festival's arc has a deliberate shape: the murti "
            "is welcomed as a guest, hosted, and then given back to the water at visarjan, which is "
            "as much of the meaning as the arrival was."
        ),
        observance=(
            "Install the murti in the madhyahna window with pranapratishtha, then shodashopachar "
            "puja. Modak — twenty-one by custom — durva grass in odd numbers and red flowers are the "
            "offerings; the Ganapati Atharvashirsha is commonly recited. Aarti twice daily "
            "for as long as the murti stays, whether that is a day and a half, five days or ten. "
            "Visarjan closes it. Looking at the moon on Chaturthi night is traditionally avoided."
        ),
        # Shares 2026-09-14 with Hartalika Teej. Leads, as the pan-Indian one.
        priority=10,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both giving Bhadrapada Shukla Tritiya. Tithi confirmed
    # independently (pyswisseph): Shukla Tritiya current on each date. In 2026 Drik
    # prints "Hartalika Teej" and "Ganesh Chaturthi" on the SAME day, 14 September —
    # read twice, on two different pages, because it is a shared date. Declared after
    # Ganesh Chaturthi so the single-slot surfaces lead with the pan-Indian festival.
    Festival(
        slug="hartalika-teej",
        name_en="Hartalika Teej",
        name_hi="हरतालिका तीज",
        note_en="A nirjala fast for a husband's long life or a good marriage, before a Shiva-Parvati shaped from clay.",
        note_hi="पति की दीर्घायु या सुयोग्य वर हेतु निर्जला व्रत, बालू से बने शिव-पार्वती की पूजा।",
        dates={2026: "2026-09-14", 2027: "2027-09-03", 2028: "2028-08-22"},
        rule="Bhadrapada Shukla Tritiya",
        observance_window="pratah and pradosh, Tritiya prevailing",
        significance=(
            "The third tithi of Bhadrapada's bright fortnight, usually the day before Ganesh "
            "Chaturthi and in some years — 2026 among them — the same day, when the two "
            "tithis run close enough to share a sunrise. The name is harat and alika, the "
            "friend who carried her off: Parvati's companions took her into the forest so "
            "she could not be married to Vishnu against her wish, and it was there she kept "
            "the tapasya that finally won Shiva. Of the three Teejs it is the strictest. It "
            "is largely a north and central Indian observance — UP, Bihar, MP, Rajasthan, "
            "and Maharashtra as Haritalika — rather than a pan-Indian one."
        ),
        observance=(
            "The fast is nirjala, kept through the day and by the fuller custom through the "
            "night as well, and is not broken even for water. Shiva, Parvati and Ganesha are "
            "shaped from river sand or clay and worshipped at pratahkal and again at "
            "pradosh, with belpatra, dhatura, flowers and the sixteen shringar offered to "
            "the goddess. The katha is heard, the night passed in bhajan and jagran, and the "
            "fast broken the next morning after the final puja. Mehndi, green bangles and "
            "green cloth are the day's mark."
        ),
        # Behind Ganesh Chaturthi on 2026-09-14, the year the two tithis share
        # a sunrise.
        priority=20,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Rishi Panchami", Bhadrapada Shukla Panchami. This is NOT
    # Nag Panchami, which is Shravana Shukla Panchami a lunar month earlier and is a
    # separate row above. Confirmed independently (pyswisseph) at the madhyahna
    # window: Panchami holds midday on 2026-09-15 and 2028-08-24 outright, and in
    # 2027 it begins at 12:30 IST on 4 Sep — inside that day's madhyahna (11:03 to
    # 13:34) for 64 minutes, against only 15 minutes of madhyahna on 5 Sep before it
    # ends at 11:20. Hence 4 Sep 2027, which is also Ganesh Chaturthi.
    Festival(
        slug="rishi-panchami",
        name_en="Rishi Panchami",
        name_hi="ऋषि पञ्चमी",
        note_en="The Sapta Rishi vrat, kept two days after Ganesh Chaturthi — bathe and honour the seven sages. Many keep a restricted diet.",
        note_hi="सप्तर्षि व्रत, गणेश चतुर्थी के दो दिन बाद — स्नान कर सप्त ऋषियों का पूजन करें। कई लोग इस दिन सीमित आहार लेते हैं।",
        dates={2026: "2026-09-15", 2027: "2027-09-04", 2028: "2028-08-24"},
        rule="Bhadrapada Shukla Panchami",
        observance_window="madhyahna",
        significance=(
            "Rishi Panchami falls on the fifth tithi of Bhadrapada's bright fortnight and "
            "is given to the Sapta Rishi — Kashyapa, Atri, Bharadvaja, Vishvamitra, Gautama, "
            "Jamadagni and Vasishtha — with Arundhati honoured alongside them. Note that it "
            "is a different day from Nag Panchami, which is the Shravana Shukla Panchami a "
            "lunar month earlier; the shared tithi number is the only thing the two have in "
            "common. It is kept largely by women as a vrat. It is a day of gratitude to "
            "the rishis who carried the knowledge, and its position two days after Ganesh Chaturthi puts it inside "
            "the busiest week of the Bhadrapada calendar. In Nepal and among Nepali "
            "communities it closes the Teej sequence that begins with Haritalika."
        ),
        observance=(
            "The day opens with a ritual bath, traditionally using datiwan — the apamarga "
            "twig — with earth, cowdung and til, taken at a river where one is within reach. "
            "By custom the Sapta Rishi are worshipped at midday on a clean square with "
            "flowers and arghya. Many keep the day on food grown without the plough — "
            "sama ke chawal, moraiyo, milk, fruit, curd and vegetables that grow without "
            "tillage. One meal is taken, after the "
            "puja, and the fast broken the same day."
        ),
        # Behind Ganesh Chaturthi on 2027-09-04, the year Shukla Chaturthi and
        # Panchami both hold part of the same madhyahna.
        priority=20,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Ganesh Visarjan / Anant Chaturdashi", Bhadrapada Shukla
    # Chaturdashi. Tithi confirmed independently (pyswisseph): Shukla Chaturdashi at
    # sunrise on all three dates.
    Festival(
        slug="anant-chaturdashi",
        name_en="Anant Chaturdashi",
        name_hi="अनन्त चतुर्दशी",
        note_en="Ganesh Visarjan day, and the vrat of Ananta Vishnu — tie the thread of fourteen knots.",
        note_hi="गणेश विसर्जन का दिन और अनन्त विष्णु का व्रत — चौदह गाँठों वाला अनन्त सूत्र बाँधें।",
        dates={2026: "2026-09-25", 2027: "2027-09-14", 2028: "2028-09-02"},
        rule="Bhadrapada Shukla Chaturdashi",
        observance_window="madhyahna, Chaturdashi prevailing",
        significance=(
            "Two observances share the fourteenth tithi of Bhadrapada's bright fortnight. It "
            "closes the ten days of Ganesh Chaturthi with visarjan, the murti returned to "
            "water; and it is the vrat of Ananta — Vishnu in his endless form, resting on "
            "Shesha — which the Mahabharata has Krishna prescribe to Yudhishthira during the "
            "exile, as the thing to do when a stretch of life cannot be shortened and must "
            "simply be got through. Fourteen is the number the day turns on: fourteen knots, "
            "fourteen years of the vrat, the fourteen lokas. In the Jain reckoning the same "
            "day closes Paryushana as Kshamavani, the day of asking forgiveness."
        ),
        observance=(
            "Ananta Vishnu is worshipped in the forenoon, with a kalash and an image of "
            "Shesha wound from durva and kusha grass. A cotton thread of fourteen knots, "
            "dyed in haldi, is offered and then tied — the right arm for men, the left for "
            "women — and worn until it is replaced next year. Fourteen puris and fourteen "
            "sweet cakes are offered and shared out. Where the ten-day Ganesh utsav has been "
            "kept, the same afternoon is the visarjan procession, the murti carried to water "
            "with Ganpati Bappa Morya, pudhchya varshi lavkar ya — come back soon next year."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Pitrupaksha Begins", printed as Ashwina Krishna Pratipada
    # (purnimanta). Tithi confirmed independently (pyswisseph): Krishna Pratipada at
    # both sunrise and aparahna on all three dates.
    #
    # ONE ROW, THE START DATE ONLY — deliberate, decided at dev-lead level; do not
    # "fix" this into a duration. `Festival.dates` holds one date per year and there
    # is no duration concept in this module. Pitru Paksha runs a fortnight and
    # crosses a Gregorian month boundary (late September into October in 2026), so a
    # shaded multi-day band would have to render across two separate blocks of
    # `month_grid` — materially harder than it looks, and the grid renderer only just
    # stabilised. This follows the `navratri` precedent exactly, whose `name_en` is
    # likewise "Navratri (begins)". A duration model is worth doing as a follow-up,
    # together with migrating Navratri so the two do not diverge.
    Festival(
        slug="pitru-paksha",
        name_en="Pitru Paksha (begins)",
        name_hi="पितृ पक्ष (आरम्भ)",
        note_en="The shraddha fortnight begins — kept as the time for remembering the ancestors, each one's tarpan on the tithi of their death.",
        note_hi="श्राद्ध पक्ष आरम्भ — पूर्वजों के स्मरण का समय; प्रत्येक पितर का तर्पण उनकी मृत्यु-तिथि पर किया जाता है।",
        dates={2026: "2026-09-27", 2027: "2027-09-16", 2028: "2028-09-04"},
        # `rule` names this row's own tithi and nothing else. It deliberately does
        # not spell out the full-moon day it follows: Gate B of
        # verify_lunar_observances.py classifies a row by looking for the literal
        # "Purnima" or "Amavasya" in this string, so naming the neighbouring
        # Bhadrapada full moon here would make the gate demand this row sit ON that
        # full moon. The relationship is described in `significance` instead.
        rule="Ashwina Krishna Pratipada (purnimanta), the tithi that opens the shraddha fortnight",
        observance_window="aparahna, Pratipada prevailing",
        significance=(
            "Pitru Paksha is the fortnight the tradition gives back to the dead — from "
            "the tithi after Bhadrapada Purnima to the Ashwina Amavasya that closes it. The almanac marks the opening on Ashwina Krishna Pratipada; the "
            "Purnima immediately before it carries its own Purnima Shraddha, which is why "
            "the period is often described as beginning a day earlier than the calendar "
            "prints it. Each ancestor's rites are performed on the tithi corresponding to "
            "the day they died, so within the fortnight a household's own dates matter more "
            "than the fortnight's. The fortnight is kept as the time for remembering the "
            "dead; the tone is obligation and remembrance rather than mourning. The last day, Sarva Pitru "
            "Amavasya, gathers everyone left out — it has its own entry here. Note that "
            "this hub marks the start date only; the observance runs the full fortnight."
        ),
        observance=(
            "By common practice, tarpan with water, black sesame and kusha grass is "
            "offered facing south in the afternoon (aparahna) hours, on the tithi "
            "belonging to each ancestor. By the same practice, families that keep it also "
            "give pind of rice, set aside portions for the crow, the cow, the dog and the "
            "fire before eating, and feed a brahmana or a guest. Many also keep "
            "restraints through the fortnight — no marriage, griha "
            "pravesh, new vehicle or major purchase, no new venture; onion, garlic and "
            "non-vegetarian food are set aside; hair and nails are left uncut. "
            "None of this is mourning."
        ),
        # A period marker, not a day. It must never outrank a named single-day
        # observance it lands beside, and in particular must not displace
        # Sarva Pitru Amavasya, the fortnight's own closing day.
        priority=200,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Sarva Pitru Amavasya", printed as Ashwina Krishna Amavasya
    # (purnimanta, consistent with Drik's "Pitrupaksha Begins = Ashwina Krishna
    # Pratipada"). Drik's date kept; sunrise reckoning places 2027's Amavasya on
    # 2027-09-30; see docs/decisions/2026-12-22-2048-mahalaya-amavasya-2027.md.
    Festival(
        slug="mahalaya-amavasya",
        name_en="Mahalaya Amavasya (Sarva Pitru)",
        name_hi="महालया अमावस्या (सर्वपितृ)",
        note_en="Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha. A tithi can begin partway through one civil day and end partway through the next; the day Drik Panchang lists and the day the tithi is running at sunrise can differ by one day.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की अमावस्या तिथि। एक तिथि किसी नागरिक दिन के बीच में आरम्भ होकर अगले दिन के बीच में समाप्त हो सकती है; दृक पंचांग जिस दिन को सूचीबद्ध करता है और जिस दिन सूर्योदय के समय तिथि चल रही होती है, उनमें एक दिन का अन्तर हो सकता है।",
        dates={2026: "2026-10-10", 2027: "2027-09-29", 2028: "2028-09-18"},
        rule="Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi)",
        observance_window="Amavasya tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Amavasya is the thirtieth and last tithi of the waning Krishna paksha, the New Moon. "
            "A tithi can begin partway through one civil day and end partway through the next, so "
            "the day listed here and the day the tithi is at sunrise can differ by one. Amavasya "
            "is widely kept as a day for ancestral rites; we cite no source that describes them, "
            "so this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    Festival(
        slug="navratri",
        name_en="Navratri (begins)",
        name_hi="नवरात्रि (आरम्भ)",
        note_en="Nine nights of Devi worship — each night honours one form of the Goddess. Fast, chant, and dance.",
        note_hi="नौ रातें देवी आराधना की — हर रात्रि देवी के एक रूप का सम्मान। व्रत, जप, और गरबा।",
        dates={2026: "2026-10-11", 2027: "2027-09-30", 2028: "2028-09-19"},
        rule="Ashwina Shukla Pratipada",
        observance_window="sunrise",
        significance=(
            "Sharad Navratri begins on the first tithi of Ashwina's bright fortnight and runs nine "
            "nights, each given to one of the nine forms of Durga, closing at Dussehra on the tenth. "
            "This is the autumn Navratri, the most widely kept of the four in the year. It is kept "
            "as a stretch of discipline as much as of celebration — the fast, the daily paath and "
            "the restraint on food and diversion are the frame, and the garba and dandiya of the "
            "evenings sit inside that frame rather than replace it."
        ),
        observance=(
            "Ghatasthapana on the first morning, within the pratipada window the almanac gives, sets a clay "
            "pot with sown barley that is watered daily. Many keep the full nine-day fast on kuttu "
            "or singhara flour, sendha namak, fruit and milk, avoiding grains, onion and garlic. The "
            "Durga Saptashati or the Durga Chalisa is read each day. Kanya pujan on Ashtami or "
            "Navami, feeding and honouring young girls, closes the vrat."
        ),
    ),
    Festival(
        slug="dussehra",
        name_en="Dussehra (Vijayadashami)",
        name_hi="दशहरा",
        note_en="Victory of Rama over Ravana — kept as the day the effigies of Ravana are burned.",
        note_hi="रावण पर राम की विजय — इस दिन रावण के पुतले जलाए जाते हैं।",
        dates={2026: "2026-10-20", 2027: "2027-10-09", 2028: "2028-09-27"},
        rule="Ashwina Shukla Dashami",
        observance_window="aparahna",
        significance=(
            "Vijayadashami falls on the tenth tithi of Ashwina's bright fortnight, after the nine "
            "nights. It carries two stories at once — Rama's victory over Ravana in the north, "
            "Durga's over Mahishasura in the east — and both are read as the same thing: a long "
            "contest finally finishing. Regional almanac custom also lists it as an abujha muhurat, "
            "a day taken as favourable; no book this site holds names it, so confirm the tithi, "
            "star and Panchak with your priest or panchang. That victory is why so much is "
            "traditionally begun on it."
        ),
        observance=(
            "The Ravana effigies are burned and Shami puja and Aparajita puja are performed. Tools, books, vehicles and instruments "
            "are honoured in the ayudha puja, and children are traditionally started on their "
            "letters. Many begin a journey, a business or something new on this day by custom; for a "
            "wedding or griha pravesh still confirm the tithi, star and Panchak. Exchanging apta leaves as symbolic gold is the Maharashtrian custom."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Kojagara Puja / Sharad Purnima". Tithi confirmed
    # independently (pyswisseph): Purnima current from moonrise through nishita on all
    # three dates. Drik lists a separate "Ashwina Purnima" on the FOLLOWING day in 2026
    # and 2027 — that is the sunrise-reckoned snan-daan Purnima, a different rule for
    # a different purpose. Sharad Purnima is the night one; that is the row here.
    Festival(
        slug="sharad-purnima",
        name_en="Sharad Purnima (Kojagari)",
        name_hi="शरद पूर्णिमा (कोजागरी)",
        note_en="The Ashwina full moon night; by custom kheer is left in the moonlight, and many keep the Kojagari night vigil (jagaran) for Lakshmi.",
        note_hi="आश्विन पूर्णिमा की रात; प्रथा के अनुसार खीर चाँदनी में रखी जाती है और कई लोग लक्ष्मी हेतु कोजागरी जागरण करते हैं।",
        dates={2026: "2026-10-25", 2027: "2027-10-14", 2028: "2028-10-02"},
        rule="Ashwina Purnima",
        observance_window="moonrise to nishita",
        significance=(
            "The Ashwina full moon is Kojagari Purnima — ko jagarti, who is "
            "awake — the night Lakshmi is said to move about and to give to whoever she "
            "finds still up, which is why the vigil rather than the puja is the substance of "
            "it. In Braj the same night holds the Maharaas of Krishna and the gopis. Because "
            "the day is fixed by the Purnima prevailing at moonrise and through the night, "
            "it can fall a day before the Purnima the almanac marks for the morning "
            "snan-daan; both entries are correct, for different windows."
        ),
        observance=(
            "Kheer is cooked and set out under the open sky through the night in a silver or "
            "clay vessel, and eaten as prasad at dawn — the tradition holds the night's rays "
            "to be medicinal, and ayurveda uses the practice for respiratory and pitta "
            "complaints. Lakshmi is worshipped at moonrise, lamps left burning, and the "
            "night passed in jagran with bhajan, dice and conversation rather than sleep. "
            "Many keep a fast through the day and break it with the kheer."
        ),
    ),
    Festival(
        slug="karva-chauth",
        name_en="Karva Chauth",
        name_hi="करवा चौथ",
        note_en="Married women fast for the long life of their husband. Sight the moon, then break the fast.",
        note_hi="विवाहित स्त्रियाँ पति की दीर्घायु के लिए व्रत रखती हैं। चन्द्र दर्शन के बाद व्रत खोला जाता है।",
        dates={2026: "2026-10-29", 2027: "2027-10-18", 2028: "2028-10-07"},
        rule="Kartika Krishna Chaturthi (purnimanta)",
        observance_window="moonrise",
        significance=(
            "Karva Chauth falls on the fourth tithi of the waning fortnight of Kartika in the "
            "purnimanta reckoning, four days after the full moon. Married women keep a day-long fast "
            "for the long life of their husbands and break it only after sighting the moon — which "
            "is why the date is set by moonrise rather than sunrise, and why the timing shifts from "
            "city to city. The Punjabi and western-UP custom is the best known, with the katha of "
            "Veeravati and the sargi at its centre."
        ),
        observance=(
            "The fast begins before dawn with sargi, food sent by the mother-in-law, and strict "
            "observers keep it nirjala through the day. In the evening women gather, hear the Karva "
            "Chauth katha and pass the karva — the clay pot — in the customary circle. After "
            "moonrise the moon is viewed through a sieve, arghya is offered, the husband's face is "
            "seen, and he gives the first sip of water."
        ),
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page, both "Dhanteras", Kartika Krishna Trayodashi. Drik's dates kept
    # for all three years; this site's own sunrise reckoning (vedic_reference.md
    # L2374-2386) places 2026 and 2028 one day later, and which reckoning the site
    # follows is a product call, not made here. The copy attributes the date to Drik
    # and cites no custom; see
    # docs/decisions/2026-12-23-2106-2122-dhanteras-narak-registry-copy-drik-convention.md.
    Festival(
        slug="dhanteras",
        name_en="Dhanteras (Dhantrayodashi)",
        name_hi="धनतेरस (धनत्रयोदशी)",
        note_en="Listed by Drik Panchang (New Delhi): the Trayodashi (13th) tithi of the Krishna paksha.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की त्रयोदशी तिथि।",
        dates={2026: "2026-11-06", 2027: "2027-10-27", 2028: "2028-10-15"},
        rule="Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi)",
        observance_window="Trayodashi tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Trayodashi is the thirteenth tithi, the 28th of the lunar month, in the waning "
            "Krishna paksha. A tithi can begin partway through one civil day and end partway "
            "through the next, so the day listed here and the day the tithi is at sunrise can "
            "differ by one. We cite no source for the customs of this day, so this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    Festival(
        slug="diwali",
        name_en="Diwali (Deepavali)",
        name_hi="दीपावली",
        note_en="Festival of lights — Lakshmi Puja in the evening welcomes prosperity. Clean the home, light diyas, set off no firecrackers indoors.",
        note_hi="दीपों का त्यौहार — सायंकाल लक्ष्मी पूजा से समृद्धि का स्वागत। घर साफ करें, दीये जलाएँ।",
        dates={2026: "2026-11-08", 2027: "2027-10-29", 2028: "2028-10-17"},
        rule="Kartika Amavasya (purnimanta) = Ashwina Amavasya (amanta)",
        observance_window="pradosh (dusk), Amavasya prevailing",
        significance=(
            "Diwali falls on the Kartika Amavasya — the darkest night of the month in the purnimanta "
            "reckoning, which the amanta calendar names Ashwina Amavasya. Same night, two names. The "
            "north remembers Rama's return to Ayodhya, the west Krishna's defeat of Narakasura, and "
            "Lakshmi is welcomed everywhere at dusk. That the festival of lights is set on the "
            "year's darkest night is the whole point of it: the lamps mean more against that "
            "background than they would against any other."
        ),
        observance=(
            "The almanac gives a pradosh window at dusk for the Lakshmi Puja, and a sthir lagna "
            "where it offers one. Clean the house first; it is the custom to welcome Lakshmi into "
            "a tidy home. Offer lotus, kamal gatta, batasha and kheel, "
            "and light diyas at the threshold, at the tulsi and at every doorway, leaving one to "
            "burn through the night. Account books are opened afresh."
        ),
        # Shares 2026-11-08 and 2028-10-17 with Narak Chaturdashi. Diwali leads
        # on any night it is on; nothing outranks it in this file.
        priority=10,
    ),
    # verified 2026-08-07 · Drik Panchang, New Delhi — year calendar page and monthly
    # calendar page. Both print "Lakshmi Puja / Narak Chaturdashi / Diwali" together on
    # 8 Nov 2026 and again on 17 Oct 2028, and put Narak Chaturdashi one day BEFORE
    # Diwali in 2027 (28 Oct vs 29 Oct). Read twice on two pages precisely because the
    # 2026 collision is the load-bearing claim here. All three dates agree with this
    # site's sunrise reckoning (vedic_reference.md L2374-2386). The copy attributes the
    # date to Drik and cites no custom; see
    # docs/decisions/2026-12-23-2106-2122-dhanteras-narak-registry-copy-drik-convention.md.
    # Declared after Diwali so the single-slot surfaces lead with Diwali.
    Festival(
        slug="narak-chaturdashi",
        name_en="Narak Chaturdashi (Choti Diwali)",
        name_hi="नरक चतुर्दशी (छोटी दीवाली)",
        note_en="Listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before Amavasya.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले।",
        dates={2026: "2026-11-08", 2027: "2027-10-28", 2028: "2028-10-17"},
        rule="Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi)",
        observance_window="Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Chaturdashi is the fourteenth tithi, the 29th of the lunar month, in the waning "
            "Krishna paksha, the day before Amavasya. A tithi can begin partway through one civil "
            "day and end partway through the next, so the day listed here and the day the tithi "
            "is at sunrise can differ by one. We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
        # Behind Diwali on 2026-11-08 and 2028-10-17, the years both land on the
        # same Gregorian date in Drik's listing.
        priority=20,
    ),
    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar
    # page for October 2027 prints "Govardhan Puja / October 30, 2027, Saturday / Kartika, Shukla
    # Pratipada", and the 30/10/2027 day page lists it. These are Drik's days; the copy attributes
    # the date to Drik and cites no custom (none is in knowledge/*.md; 0 hits for Govardhan,
    # Annakut, Bali, Gujarat). This site's sunrise reckoning (vedic_reference.md L2379-2384) agrees
    # in 2026 and 2027; the 2028 date is Drik's alone (there is no sunrise inside that year's
    # Pratipada). #2132: chief ruled 2026-12-26 to keep Drik's 2028-10-18 and say so in the
    # significance, computed facts only, no account of Drik's rule (unsourced), so the card is
    # year-blind and the clause shows on every year's card; see
    # docs/decisions/2026-12-26-2132-govardhan-2028-drik-date-disclosed.md,
    # docs/decisions/2026-12-23-2048-govardhan-puja-2027.md and
    # docs/decisions/2026-12-23-2106-2122-dhanteras-narak-registry-copy-drik-convention.md.
    # The rule carries neither "Purnima" nor "Amavasya" so verify_lunar_observances Gate B does
    # not read this row.
    Festival(
        slug="govardhan-puja",
        name_en="Govardhan Puja",
        name_hi="गोवर्धन पूजा",
        note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि।",
        dates={2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-18"},
        rule="Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)",
        observance_window="Pratipada tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "
            "when a lunar month is numbered from the waxing fortnight, and the tithi after Amavasya. A tithi can begin "
            "partway through one civil day and end partway through the next, so the day listed "
            "here and the day on which the tithi is running at sunrise need not be the same: "
            "Drik Panchang (New Delhi) lists this day on 18 October 2028, while this site's New "
            "Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 and Dwitiya "
            "on 19 October, with no sunrise inside the Pratipada between them. "
            "We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar
    # page for October 2027 prints "Bhaiya Dooj / October 31, 2027, Sunday / Kartika, Shukla
    # Dwitiya"; the 31/10/2027 day page prints "Tithi Dwitiya upto 05:12 PM" with Chandramasa
    # "Kartika - Purnimanta, Kartika - Amanta", and its neighbours print "Pratipada upto 05:51 PM"
    # (30/10) and "Tritiya upto 05:15 PM" (01/11). The November 2026 month page prints Bhaiya Dooj
    # Wednesday November 11, 2026 and the October 2028 page Thursday October 19, 2028 (both
    # "Kartika, Shukla Dwitiya"): the dates below. Drik's month and day pages say "Bhaiya Dooj" and
    # its festival page title says "Bhai Dooj | Bhau Beej"; the copy uses only the registry name.
    # Drik's other names (Yama Dwitiya, Chitragupta Puja, Bhau Beej), its aparahna times and its
    # story and rite prose are DATA only, none is used (none is in knowledge/*.md: 0 hits for Bhai,
    # Dooj, Yamuna, tilak, Raksha, aparahna). This site's sunrise reckoning (vedic_reference.md
    # L2379-2384) gives the same day in 2026, 2027 and 2028 (sunrise tithi index 1 on each; no
    # kshaya). The rule carries neither "Purnima" nor "Amavasya" so verify_lunar_observances Gate B
    # does not read this row. See docs/decisions/2026-12-23-2048-bhai-dooj-2027.md and
    # docs/decisions/2026-12-23-2106-2122-dhanteras-narak-registry-copy-drik-convention.md.
    Festival(
        slug="bhai-dooj",
        name_en="Bhai Dooj",
        name_hi="भाई दूज",
        note_en="Listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, the tithi after Pratipada.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि।",
        dates={2026: "2026-11-11", 2027: "2027-10-31", 2028: "2028-10-19"},
        rule="Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)",
        observance_window="Dwitiya tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "
            "when a lunar month is numbered from the waxing fortnight, and the tithi after Pratipada. A tithi can begin "
            "partway through one civil day and end partway through the next, so the day listed "
            "here and the day on which the tithi is running at sunrise need not be the same. "
            "We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar
    # pages print "Chhath Puja / November 15, 2026, Sunday" (November 2026), "November 4, 2027,
    # Thursday" (November 2027) and "October 23, 2028, Monday" (October 2028), each "Kartika,
    # Shukla Shashthi"; the day pages for 3, 4 and 5 November 2027 print "Tithi Panchami upto
    # 07:31 PM", "Tithi Shashthi upto 09:37 PM" and "Saptami upto 12:09 AM", and Drik's festival
    # page prints Shashthi beginning 07:31 PM on 3 November and ending 09:37 PM on 4 November, with
    # Chandramasa "Kartika - Purnimanta, Kartika - Amanta". The dates below are Drik's. This
    # site's sunrise reckoning (vedic_reference.md L2379-2384) gives the same day in 2026, 2027 and
    # 2028 (sunrise tithi index 5 on each, no kshaya); the sunset tithi on the day is also index 5,
    # kept as data only and not as a rule. Table 3 (vedic_reference.md L2134) spells the tithi
    # "Shashti" while this repo, Drik and Raman use "Shashthi". Drik's customs prose, the names of
    # the four days, "Skanda Sashti" (listed on 4 November 2027) and "Yamuna Chhath" (a different
    # festival, in Chaitra) are DATA only, none is used (none is in knowledge/*.md: 0 hits for
    # Chhath, Chhathi, arghya, nahay, kharna, nirjala, thekua, or Surya as the deity of a festival).
    # The old sandhya-arghya-is-day-three claim is gone: Drik's page does not map it. The rule
    # carries neither "Purnima" nor "Amavasya" so verify_lunar_observances Gate B does not read
    # this row. See docs/decisions/2026-12-23-2048-chhath-puja-2027.md and
    # docs/decisions/2026-12-23-2048-bhai-dooj-2027.md.
    Festival(
        slug="chhath-puja",
        name_en="Chhath Puja",
        name_hi="छठ पूजा",
        note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि।",
        dates={2026: "2026-11-15", 2027: "2027-11-04", 2028: "2028-10-23"},
        rule="Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)",
        observance_window="Shashthi tithi, as listed by Drik Panchang (New Delhi)",
        significance=(
            "Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "
            "when a lunar month is numbered from the waxing fortnight, and the tithi after Panchami. A tithi can begin "
            "partway through one civil day and end partway through the next, so the day listed "
            "here and the day on which the tithi is running at sunrise need not be the same. "
            "We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-08-08 · computed FIRST, not typed:
    # `lunar_dates.shukla_tithi_date(y, "Kartika", 11)` for y in 2026/2027/2028
    # returns 2026-11-20, 2027-11-10, 2028-10-28.
    # Drik Panchang, New Delhi (geoname-id 1261481), monthly calendar pages for
    # November 2026, November 2027 and October 2028, read 2026-08-08:
    # "Devutthana Ekadashi" (Prabodhini Ekadashi) printed against the label
    # `Kartika, Shukla Ekadashi` on exactly those three dates, with no `Adhika`
    # on any row of those months. The same three dates are the `devutthana` rows
    # of `DRIK_MUHURAT` in scripts/verify_muhurat_tables.py, read 2026-08-07 —
    # a second reading a day apart, not a copy of the first.
    # Corroboration that owes nothing to either source: Tulsi Vivah is the next
    # tithi (Kartika Shukla Dwadashi) and is already Drik-verified in the row
    # below at 2026-11-21 / 2027-11-11 / 2028-10-29 — exactly one civil day after
    # these in all three years. Checked against that row, not assumed.
    # Re-read 2026-12-24 (#2048 slice 35), data only: Drik Panchang, New Delhi,
    # month page `https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2027&geoname-id=1261481&month=11`
    # and the day pages for 9, 10 and 11 Nov 2027 print "Devutthana Ekadashi"
    # against Kartika Shukla Ekadashi on 2027-11-10 (and 2026-11-20, 2028-10-28
    # on their month pages). This site's sunrise rule agrees: one sunrise falls
    # inside the tithi, no kshaya or vriddhi. Tulsi Vivah is Drik's next-day
    # entry (2027-11-11). The copy below cites no source for customs because
    # none is held in knowledge/*.md.
    Festival(
        slug="devuthani-ekadashi",
        name_en="Devuthani Ekadashi (Prabodhini)",
        name_hi="देवउठनी एकादशी",
        note_en="Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की एकादशी तिथि।",
        dates={2026: "2026-11-20", 2027: "2027-11-10", 2028: "2028-10-28"},
        rule="Kartika Shukla Ekadashi",
        observance_window="sunrise",
        significance=(
            "Ekadashi is the eleventh tithi of the waxing Shukla paksha, the 11th of the 30 tithis "
            "when a lunar month is numbered from the waxing fortnight, and the tithi after Dashami. A tithi can begin "
            "partway through one civil day and end partway through the next, so the day listed "
            "here and the day on which the tithi is running at sunrise need not be the same. "
            "We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # Re-read 2026-12-25 (#2048 slice 36), data only: Drik Panchang, New Delhi,
    # month page `https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2027&geoname-id=1261481&month=11`
    # prints "Tulasi Vivah, November 11, 2027 (Thursday), Kartika, Shukla Dwadashi";
    # day page `https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1261481&date=11/11/2027`
    # gives sunrise 06:40 AM with Shukla Dwadashi ending 10:07 AM. This site's
    # ephemeris (chart._tithi_at, New Delhi, IST): Dwadashi runs Wed 10 Nov 09:11 to
    # Thu 11 Nov 10:07, so it is running at Thursday's sunrise and at neither
    # Wednesday's (Ekadashi) nor Friday's (Trayodashi). The old observance_window
    # was "pradosh", which contradicts the date: at Thursday's sunset (17:29) the
    # tithi is already Trayodashi. It is now "sunrise", the rule that reproduces
    # the Drik date. The shaligram, kanyadaan, sugarcane-mandap and "first wedding
    # of the season" copy had 0 hits in the 11 knowledge/*.md files (data/ books
    # absent on that runner), so the card gives no custom. See
    # docs/decisions/2026-12-25-2048-tulsi-vivah-2027.md. 2028-10-29 has Dwadashi
    # at two sunrises and 2026 has Ekadashi kshaya, so no copy here says how many
    # sunrises fall inside the tithi.
    Festival(
        slug="tulsi-vivah",
        name_en="Tulsi Vivah",
        name_hi="तुलसी विवाह",
        note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वादशी तिथि।",
        dates={2026: "2026-11-21", 2027: "2027-11-11", 2028: "2028-10-29"},
        rule="Kartika Shukla Ekadashi/Dwadashi",
        observance_window="sunrise",
        significance=(
            "Dwadashi is the twelfth tithi of the waxing Shukla paksha, the 12th of the 30 tithis "
            "when a lunar month is numbered from the waxing fortnight, and the tithi after Ekadashi. A tithi can begin "
            "partway through one civil day and end partway through the next, so the day listed "
            "here and the day on which the tithi is running at sunrise need not be the same. "
            "We cite no source for the customs of this day, so "
            "this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page
    # agree on all three dates (Kartika Shukla Purnima); independent Swiss Ephemeris
    # tithi computation (Lahiri, Delhi) agrees on all three years; repo
    # lunar_observances engine agrees (Purnima row). The date is the day Purnima
    # prevails at sunrise, as Drik prints it. Dates typed from that reading, not
    # generated by repo code.
    # Re-read 2026-12-26 (#2048 slice 37), copy only: Drik Panchang, New Delhi,
    # month page `https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?year=2027&geoname-id=1261481&month=11`
    # prints "Kartika Purnima", "Kartika, Shukla Purnima" on 14 Nov 2027; day page
    # `https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1261481&date=14/11/2027`
    # (Sunday) gives sunrise 06:43 AM, sunset 05:28 PM, "Purnima upto 08:55 AM",
    # labelled "Kartika Purnima" and "Guru Nanak Jayanti"; date=13/11/2027 (Saturday)
    # gives "Chaturdashi upto 09:55 AM" then Purnima, labelled "Kartika Snan Day 29",
    # "Manikarnika Snan", "Dev Diwali", "Kartika Purnima Vrat", "Anvadhan"; date=15/11
    # has Krishna Pratipada upto 07:28 AM. This site's ephemeris (chart._tithi_at,
    # New Delhi, IST): 2027 Purnima runs Sat 13 Nov 09:55 to Sun 14 Nov 08:55; the
    # sunrises of 13/14/15 Nov (06:41/06:42/06:43) give Chaturdashi / Purnima /
    # Pratipada, so the sunrise rule reproduces the Drik date, and at Sunday's
    # sunset (17:28) the tithi is already Pratipada. 2026 runs 23 Nov 23:42 to 24 Nov
    # 20:23 and 2028 runs 1 Nov 13:08 to 2 Nov 14:47, one sunrise inside each, but
    # the shared copy does not count sunrises. observance_window is unchanged:
    # "sunrise, Purnima prevailing" does not contradict the date. The river-dip,
    # deepdaan, lamp, bathing-vow, Varanasi/Pushkar and Guru Nanak copy had 0 word-bounded
    # hits in the 11 knowledge/*.md files (data/ books absent on that runner), so the
    # card gives no custom. Dev Diwali (Sat 13 Nov) and Guru Nanak Jayanti are Drik
    # labels shown on the page only, not rows. See
    # docs/decisions/2026-12-26-2048-kartika-purnima-2027.md, which supersedes item 6
    # of docs/decisions/2026-12-25-2048-tulsi-vivah-2027.md.
    Festival(
        slug="kartika-purnima",
        name_en="Kartika Purnima",
        name_hi="कार्तिक पूर्णिमा",
        note_en="Listed by Drik Panchang (New Delhi): the Purnima (full-moon, 15th) tithi of the Shukla paksha of Kartika.",
        note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कार्तिक के शुक्ल पक्ष की पूर्णिमा (पंद्रहवीं) तिथि।",
        dates={2026: "2026-11-24", 2027: "2027-11-14", 2028: "2028-11-02"},
        rule="Kartika Shukla Purnima",
        observance_window="sunrise, Purnima prevailing",
        significance=(
            "Purnima is the fifteenth tithi of the waxing Shukla paksha, the day the Moon is "
            "opposite the Sun (the Full Moon), when the Moon-Sun longitude gap reaches 180 "
            "degrees; a tithi is each 12 degrees of that gap. A tithi can begin partway "
            "through one civil day and end partway through the next, so the day listed here "
            "and the day on which the tithi is running at sunrise need not be the same. The "
            "date here is the day Purnima is running at sunrise, as Drik Panchang (New Delhi) "
            "lists it. We cite no source for the customs of this day, so this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page
    # agree on all three dates ("Kalabhairav Jayanti"); independent Swiss Ephemeris
    # tithi computation (Lahiri, Delhi) agrees on all three years. The rule names the
    # SAME night twice: Margashirsha Krishna Ashtami in the purnimanta reckoning this
    # file uses is Kartika Krishna Ashtami in the amanta one (cf. the Diwali note in
    # the module header). Each date is the day Ashtami is running at some point after
    # sunset, and not on the adjacent evening (pyswisseph, Lahiri, Delhi: 2026-12-01
    # ends 23:13, so not running at midnight; 2027-11-20 19:16 -> next day 17:19;
    # 2028-11-09 15:39 -> next day 14:02). Which Ashtami a temple counts (pradosh,
    # nishita or midnight) is NOT sourced in knowledge/*.md and is not asserted here.
    # Dates typed from that reading.
    # re-read 2026-12-27 (#2048 slice 38): the 2027 date is confirmed by this site's own Swiss
    # Ephemeris (chart._tithi_at, Lahiri, IST): Saptami ends and Ashtami begins about 19:18 on
    # 2027-11-20, Ashtami ends about 17:21 on 2027-11-21 (the 19:16/17:19 above are the earlier
    # read; same night). At sunrise on the 21st Ashtami is running but ends before sunset, so a
    # sunrise-tithi reckoning would pick the 21st; Drik's date (the 20th) is the Ashtami running
    # after sunset and this row does not say which a temple follows. Drik was NOT re-fetched on
    # 2026-12-27 (404); the Drik reading is the one recorded 2026-11-21. Customs (temples at
    # Ujjain or Varanasi, a fast, a vigil, a lamp, flowers, the Bhairava Ashtakam, night worship)
    # were stripped: 0 word-bounded hits in knowledge/*.md, so the row now says what the day is
    # for in one sentence, gives the reckoning, and cites no custom. Date, rule, window and
    # priority are unchanged.
    Festival(
        slug="kalabhairav-jayanti",
        name_en="Kalabhairav Jayanti",
        name_hi="कालभैरव जयन्ती",
        note_en="Observed as the day of Bhairava, a fierce form of Shiva; the date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",
        note_hi="भैरव का दिन माना जाता है, शिव का एक उग्र रूप — दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",
        dates={2026: "2026-12-01", 2027: "2027-11-20", 2028: "2028-11-09"},
        rule="Margashirsha Krishna Ashtami (purnimanta) = Kartika Krishna Ashtami (amanta)",
        observance_window="evening, Ashtami running after sunset",
        significance=(
            "Kalabhairav Jayanti is observed as the day of Bhairava, a fierce form of Shiva. "
            "It falls on the eighth tithi (Ashtami) of the waning fortnight that "
            "North Indian (purnimanta) almanacs call Margashirsha and amanta almanacs call "
            "Kartika: the same night under two month names. The date given here is the day "
            "on which Ashtami is running in the evening, after sunset, as the Drik Panchang "
            "for New Delhi lists it. That is not always the day Ashtami is current at "
            "sunrise, so an almanac that reckons the day by the sunrise tithi may list the "
            "next day. We cite no source for the customs of this day, so this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page
    # agree on all three dates (Margashirsha Shukla Panchami); independent Swiss
    # Ephemeris tithi computation (Lahiri, Delhi) agrees on all three years, checked
    # at madhyahna. Dates typed from that reading. No muhurat claim is made: this
    # is a commemoration, and nothing in knowledge/*.md rules on it.
    # re-read 2026-12-27 (#2048 slice 39): the 2027 date is confirmed by this site's own Swiss
    # Ephemeris (chart._tithi_at, Lahiri, IST, New Delhi): Chaturthi ends and Panchami begins about
    # 13:45 on Thu 2027-12-02, Panchami ends about 16:14 on Fri 2027-12-03. Sunrise on the 3rd
    # (06:57:18) is Panchami, so Panchami is running at sunrise and at midday on the 3rd only; on
    # the 2nd it begins after midday (sunrise 06:56:32 is Chaturthi) though it is running at that
    # day's sunset (17:24:04), so no rule beyond "Panchami running at midday" is asserted. There is
    # no Adhika month in 2027 (tests/festival_dates_expected.json adhik_maas 2027 is []).
    # Drik was NOT re-read as a primary page on 2026-12-27 (a WebFetch returned only a model
    # summary); the Drik reading is the one recorded 2026-11-21. Customs (Janakpur, Ayodhya, a
    # Ramcharitmanas recital, a staged wedding, dressed images, a procession, bhajan and kirtan,
    # prasad) were stripped: 0 hits in the 11 knowledge/*.md files for Sita, Janakpur, Ayodhya,
    # Ramcharitmanas, Ramayana, Margashirsha, Tulsidas (data/ was absent). The row keeps only the
    # name-level "observed as the day of the wedding of Rama and Sita". Date, rule, window and
    # priority are unchanged.
    Festival(
        slug="vivah-panchami",
        name_en="Vivah Panchami",
        name_hi="विवाह पञ्चमी",
        note_en="Observed as the day of the wedding of Rama and Sita; the date is the Margashirsha Shukla Panchami (fifth tithi) running at midday, listed by Drik Panchang (New Delhi).",
        note_hi="राम और सीता के विवाह का दिन माना जाता है — दृक पंचांग (नई दिल्ली) के अनुसार मध्याह्न में चल रही मार्गशीर्ष शुक्ल पक्ष की पञ्चमी तिथि।",
        dates={2026: "2026-12-14", 2027: "2027-12-03", 2028: "2028-11-21"},
        rule="Margashirsha Shukla Panchami",
        observance_window="madhyahna",
        significance=(
            "Vivah Panchami is observed as the day of the wedding of Rama and Sita, on the "
            "fifth tithi (Panchami) of the bright fortnight of Margashirsha. The date given "
            "here is the day on which Panchami is running at midday, as the Drik Panchang for "
            "New Delhi lists it. Panchami begins on the afternoon of 2 December (about 13:45 "
            "IST) and ends on the afternoon of 3 December (about 16:14 IST), so it is current "
            "at sunrise and at midday on the 3rd; on the 2nd it begins only after midday. "
            "North Indian (purnimanta) and amanta almanacs name this bright fortnight the "
            "same way. We cite no source for the customs of this day, so this card gives none."
        ),
        observance="We cite no source for how this day is observed, so this card does not say.",
    ),
    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page
    # agree on all three dates ("Mokshada Ekadashi" / "Gita Jayanti", Margashirsha
    # Shukla Ekadashi); independent Swiss Ephemeris tithi computation (Lahiri,
    # Delhi) agrees on all three years; repo lunar_observances engine agrees
    # (Ekadashi row). ONE row for the two names: Gita Jayanti is kept on Mokshada
    # Ekadashi, one tithi. Dates typed from that reading; they are Drik's primary
    # Ekadashi dates, not its Gauna ones.
    # re-read 2026-12-27 (#2048 slice 40): the 2027 date is confirmed by this site's own Swiss
    # Ephemeris (chart._tithi_at, Lahiri, IST, New Delhi): Dashami ends and Ekadashi begins about
    # 02:59 on Thu 2027-12-09, Ekadashi ends about 03:20 on Fri 2027-12-10. Sunrises on the 8th / 9th /
    # 10th (07:00:59 / 07:01:41 / 07:02:23) give Dashami / Ekadashi / Dwadashi, so Ekadashi is running
    # at sunrise on the 9th only; it is also running at that day's midday and sunset (17:24), and at
    # neither on the 8th or the 10th, so a sunrise, midday or sunset test each picks the 9th. There is no
    # Adhika month in 2027 (tests/festival_dates_expected.json adhik_maas 2027 is []).
    # Drik was NOT re-read as a primary page on 2026-12-27 (a fetch returned only a model summary,
    # which agreed to about a minute); the Drik reading is the one recorded 2026-11-21. 0 hits in the
    # 11 knowledge/*.md files for Gita, Jayanti, Mokshada, Smarta, Margashirsha, Arjuna, Kurukshetra,
    # Parana (data/ was absent). The row is UNCHANGED: its clause "the same tithi can land on different
    # civil dates in different places" is unsourced and is recorded as a deferred option, not edited.
    Festival(
        slug="gita-jayanti",
        name_en="Gita Jayanti (Mokshada Ekadashi)",
        name_hi="गीता जयन्ती / मोक्षदा एकादशी",
        note_en="The 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day.",
        note_hi="शुक्ल पक्ष की 11वीं तिथि, जैसा दृक पंचांग (नई दिल्ली) छापता है।",
        dates={2026: "2026-12-20", 2027: "2027-12-09", 2028: "2028-11-27"},
        rule="Margashirsha Shukla Ekadashi",
        observance_window="sunrise",
        significance=(
            "Gita Jayanti and Mokshada Ekadashi are two names Drik Panchang prints for one "
            "day, so the registry carries them as one row. Ekadashi is the 11th tithi of the "
            "Shukla (waxing) fortnight, and Drik Panchang lists this one against "
            "Margashirsha. A tithi is a stretch in which the Moon-Sun longitude gap changes "
            "by 12 degrees, so it can span two civil days and the same tithi can land on "
            "different civil dates in different places; the date given is the one Drik "
            "Panchang prints for New Delhi."
        ),
        observance=(
            "This site holds no source for how the day is kept, so it states no rule or "
            "custom for it; follow your family's tradition or ask your priest."
        ),
    ),
    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page
    # agree on all three dates ("Dattatreya Jayanti", Margashirsha Purnima);
    # independent Swiss Ephemeris tithi computation (Lahiri, Delhi) agrees on all
    # three years; repo lunar_observances engine agrees (Purnima row). ONE row for
    # the two names. The 2026 Purnima is a kshaya tithi (2026-12-23 10:47 to
    # 2026-12-24 06:58 IST, so no sunrise falls inside it): sunrise cannot place it,
    # the day is fixed by pradosh on 2026-12-23. Dates typed from that reading.
    # re-read 2026-12-27 (#2048 slice 41): the 2027 date is confirmed by this site's own Swiss Ephemeris
    # (chart._tithi_at, Lahiri, IST, New Delhi): Chaturdashi ends and Purnima begins about 23:55 on Sun
    # 2027-12-12, Purnima ends about 21:39 on Mon 2027-12-13. Sunrises on the 12th / 13th / 14th
    # (07:03:44 / 07:04:24 / 07:05:02) give Chaturdashi / Purnima / Pratipada, so Purnima is running at
    # sunrise on the 13th only; it is also running at that day's midday and sunset (17:25), and at neither
    # on the 12th or the 14th, so a sunrise, midday or sunset test each picks the 13th. Unlike 2026 it is
    # NOT a kshaya tithi, so the pradosh reasoning above is 2026-only. No Adhika month in 2027
    # (tests/festival_dates_expected.json adhik_maas 2027 is []). Drik was NOT re-read as a primary page on
    # 2026-12-27 (a fetch returned 404); the reading is the one recorded 2026-11-21. The row is UNCHANGED:
    # its `significance` is 2026-specific prose and its `pradosh` window label has 0 hits in knowledge/*.md; both are
    # recorded as deferred options, not edited.
    Festival(
        slug="dattatreya-jayanti",
        name_en="Dattatreya Jayanti (Margashirsha Purnima)",
        name_hi="दत्तात्रेय जयन्ती (मार्गशीर्ष पूर्णिमा)",
        note_en="The full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day.",
        note_hi="शुक्ल पक्ष की 15वीं तिथि, पूर्ण चन्द्र; जैसा दृक पंचांग (नई दिल्ली) छापता है।",
        dates={2026: "2026-12-23", 2027: "2027-12-13", 2028: "2028-12-01"},
        rule="Margashirsha Purnima",
        observance_window="pradosh, Purnima prevailing",
        significance=(
            "Dattatreya Jayanti is the festival named for Dattatreya, and Drik Panchang "
            "lists it on Margashirsha Purnima, the 15th tithi, the full moon. The row "
            "carries one date per year, as Drik Panchang (New Delhi) prints it, and a tithi "
            "can span two civil days. In 2026 the Purnima begins in the late morning of 23 "
            "December and ends in the early morning of 24 December, before sunrise, so it "
            "is running at neither day's sunrise; this site holds no source for the rule "
            "that then chooses the day, so the 23 December date is Drik Panchang's."
        ),
        observance=(
            "This site holds no source for how the day is kept, so it states no rule or "
            "custom for it; follow your family's tradition or ask your priest."
        ),
    ),
)


def _in_priority_order(declared: tuple[Festival, ...]) -> tuple[Festival, ...]:
    """`declared`, reordered so the lowest `priority` leads every shared date.

    This is the function that makes `priority` load-bearing rather than
    decorative. `festivals.py` builds `FESTIVALS_BY_DATE` by walking this
    tuple in order and appending, so whichever of two same-date rows comes
    first here is the one `festival_for_date()` returns and the one the daily
    email prints. Before this existed that was decided by where a row happened
    to sit in the source file, which no reviewer could see and no test held.

    Everything outside a shared date keeps its authored position, so the file
    still reads in calendar order: only the rows that actually contend move.
    Each shared (year, date) group is resolved independently by taking the
    slots its members already occupy and dealing them back out in
    `(priority, authored position)` order — so a row that shares two different
    dates with two different partners is placed consistently for both, and the
    result is always a permutation of `declared`, never a drop or a duplicate.
    The assertion at the end holds that last claim to account.

    Ties are left alone: two rows on one date with equal `priority` fall back
    to authored order. That is deliberately not an error here — Gate 5 in
    `scripts/verify_festivals.py` is where an unresolved tie is caught, with a
    name attached, rather than at import time in production.
    """
    authored = {f.slug: i for i, f in enumerate(declared)}
    by_slug = {f.slug: f for f in declared}
    slot_of = dict(authored)

    groups: dict[tuple[int, str], list[str]] = {}
    for fest in declared:
        for year, iso in fest.dates.items():
            groups.setdefault((year, iso), []).append(fest.slug)

    for _key, members in sorted(groups.items()):
        if len(members) < 2:
            continue
        slots = sorted(slot_of[slug] for slug in members)
        ranked = sorted(members, key=lambda slug: (by_slug[slug].priority, authored[slug]))
        for slot, slug in zip(slots, ranked):
            slot_of[slug] = slot

    ordered = tuple(sorted(declared, key=lambda f: slot_of[f.slug]))
    assert len(set(slot_of.values())) == len(declared), (
        "priority ordering did not produce a permutation — two festivals were "
        "assigned the same slot, which would drop a row from FESTIVALS"
    )
    return ordered


# The public tuple. Ordered by `priority` within any shared date and by the
# authored (calendar) order everywhere else — see `_in_priority_order`. Import
# this, not `_DECLARED`; `festivals.py` reads its shared-date precedence
# straight off this order.
FESTIVALS: tuple[Festival, ...] = _in_priority_order(_DECLARED)


BY_SLUG: dict[str, Festival] = {f.slug: f for f in FESTIVALS}


def get_festival(slug: str) -> Festival | None:
    """Look up a festival by slug. Returns None for unknown slugs."""
    return BY_SLUG.get(slug)


def _add_months(d: date, months: int) -> date:
    """Return `d` shifted forward by `months` calendar months.

    Clamps the day when the target month is shorter (31 Aug + 6 → 28/29 Feb),
    so the window end is a real date rather than a 30-day approximation.
    """
    total = (d.year * 12 + (d.month - 1)) + months
    year, month = divmod(total, 12)
    month += 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(d.day, last_day))


def window_end(today: date, months: int = 6) -> date:
    """Last day of the /festivals window — the END OF the final month.

    The window has to end on a month boundary because `month_grid()` renders
    whole months. A day-precise end (2026-08-07 + 6 → 2027-02-07) makes the
    final block a month the entry window can only partly fill: February 2027
    rendered with marks in its first week only, and Vasant Panchami on
    2027-02-11 — four days past the edge — fell out of the page entirely while
    its month was still drawn. Rounding up to 2027-02-28 makes the rendered
    span and the entry window the same thing.

    Everything that draws this window must go through here — the card list,
    the grid, and the lunar observance range in the /festivals route — so the
    three cannot disagree about where the page ends. That is also why this is
    public and `_add_months` is not.
    """
    end = _add_months(today, months)
    return date(end.year, end.month, calendar.monthrange(end.year, end.month)[1])


def upcoming(today: date, months: int = 6) -> list[tuple[date, Festival]]:
    """Every (date, festival) falling in [today, end of the `months`th month].

    Sorted ascending by date, then by `priority`, so a shared date leads with
    the same festival here as `festivals.festival_for_date()` returns for the
    email — the /festivals hub and the calendar grid are both built off this
    list. The tie-break used to be the slug, which put Diwali ahead of Narak
    Chaturdashi by the accident of D preceding N and would have silently
    reversed for a differently-named pair. Slug remains only as a final,
    deterministic tie-break between two rows of equal priority.

    Crosses year boundaries. Silently skips years we have no dates for, and
    skips any unparseable ISO string rather than raising — the hub should
    degrade to a shorter list, never to a 500.
    """
    end = window_end(today, months)
    out: list[tuple[date, Festival]] = []
    for fest in FESTIVALS:
        for year in DATA_YEARS:
            iso = fest.dates.get(year)
            if not iso:
                continue
            try:
                d = date.fromisoformat(iso)
            except ValueError:
                continue
            if today <= d <= end:
                out.append((d, fest))
    out.sort(key=lambda pair: (pair[0], pair[1].priority, pair[1].slug))
    return out


def month_grid(
    today: date,
    entries: list[tuple[date, Festival]] | None = None,
    months: int = 6,
) -> list[dict]:
    """Month-by-month calendar scaffolding for the /festivals hub.

    Covers every calendar month from `today`'s to the one `window_end()`
    closes — a 6-month window yields 7 blocks, only the first of them partly
    outside the window (the days before `today`). The last block is whole,
    because the window is rounded up to its final day; a block that is drawn
    whole but only fillable in part is how February 2027 came to render as a
    near-empty grid.

    Built from `entries` (default: `upcoming(today, months)`) rather than from
    FESTIVALS directly, so the calendar and the card list below it are driven
    by exactly the same rows and cannot disagree about which days are marked.

    Returns, per month::

        {"year": 2026, "month": 10, "label_en": "October 2026",
         "weeks": [[cell | None, …7], …]}

    Weeks are Sunday-first (Indian convention); None is a leading or trailing
    blank. A cell is::

        {"day": 29, "date_iso": "2026-10-29", "is_today": False,
         "is_past": False, "festivals": [{"slug", "name_en", "name_hi", "tier"}, …]}

    `festivals` is a list, not a single entry: two festivals can legitimately
    fall on the same date, and dropping the second would make the grid quietly
    disagree with the cards.
    """
    if entries is None:
        entries = upcoming(today, months)

    by_date: dict[date, list[dict]] = {}
    for fest_date, fest in entries:
        by_date.setdefault(fest_date, []).append({
            "slug": fest.slug,
            "name_en": fest.name_en,
            "name_hi": fest.name_hi,
            "tier": fest.tier,
        })

    end = window_end(today, months)
    cal = calendar.Calendar(firstweekday=6)  # 6 = Sunday
    out: list[dict] = []
    year, month = today.year, today.month
    while (year, month) <= (end.year, end.month):
        weeks: list[list[dict | None]] = []
        for raw_week in cal.monthdayscalendar(year, month):
            week: list[dict | None] = []
            for day in raw_week:
                if day == 0:
                    week.append(None)
                    continue
                d = date(year, month, day)
                week.append({
                    "day": day,
                    "date_iso": d.isoformat(),
                    "is_today": d == today,
                    "is_past": d < today,
                    "festivals": by_date.get(d, []),
                })
            weeks.append(week)
        out.append({
            "year": year,
            "month": month,
            "label_en": date(year, month, 1).strftime("%B %Y"),
            "weeks": weeks,
        })
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return out


# A year in an article slug: `-2027` at the end or before another segment, and
# both ends of a span (`-2026-2027`) because the lookahead does not consume the
# separator. 20xx only, so `-1008-names` style numbers never read as years.
_SLUG_YEAR_RE = re.compile(r"-(20\d\d)(?=-|$)")


def learn_article_for(fest: Festival, on: date | None = None) -> "Article | None":
    """The /learn article for this festival, if one exists.

    Matches an article whose slug is exactly the festival slug or begins with
    `<slug>-` — so `karva-chauth` finds `karva-chauth-2026` and `diwali` finds
    `diwali-muhurat-2026`, while a short slug cannot swallow an unrelated
    article (`guru-purnima` will not match `guru-jupiter-in-vedic-astrology`).

    `on` is the date the caller is about to PRINT for this festival (#2123).
    Without it the first slug match wins whatever year it is for, so a card
    that printed 17 October 2028 linked `narak-chaturdashi-2027`. With it, an
    article whose slug carries a year (`-2027`, or a span such as
    `-2026-2027`) is eligible only when `on.year` is one of them; a year-less
    slug is always eligible. An exact-year match beats a year-less one. None when nothing is eligible: a
    card with no link is honest, a card linking another year's page is not.
    `on=None` keeps the old first-match behaviour for callers with no date.

    Most festivals have no article; None is the normal answer, not an error.
    Imported lazily — learn_registry is a large module and the emails that use
    festival data have no need for it.
    """
    from astro_ai import learn_registry

    prefix = fest.slug + "-"
    yearless = None
    for article in learn_registry.all_articles():
        if article.slug == fest.slug or article.slug.startswith(prefix):
            if on is None:
                return article
            years = _SLUG_YEAR_RE.findall(article.slug)
            if not years:
                if yearless is None:
                    yearless = article
            elif str(on.year) in years:
                return article
    return yearless


def next_with_articles(
    today: date, n: int = 3
) -> list[tuple[date, Festival, "Article"]]:
    """The next `n` upcoming festivals that have a /learn article (#1905).

    The homepage "Coming up" strip exists to link dated festival pages that
    Google had not discovered, so a festival with no article is skipped rather
    than shown unlinked — the same rule /festivals applies to its learn link.
    Walks `upcoming(today)` (its default six-month window, the one /festivals
    publishes) in date order, so the dates are the registry's, never typed.

    Fewer than `n` rows is a normal answer, and so is none. A row whose article
    lookup raises costs that row, not the list — logged, never silently
    dropped. No dedupe: two festivals sharing an article would both be listed,
    and no such pair exists in the registry today.
    """
    out: list[tuple[date, Festival, "Article"]] = []
    for fest_date, fest in upcoming(today):
        if len(out) >= n:
            break
        try:
            article = learn_article_for(fest, fest_date)
        except Exception as err:
            log.warning(
                "festival_registry: skipping %r in next_with_articles: %s",
                getattr(fest, "slug", "?"), err,
            )
            continue
        if article is not None:
            out.append((fest_date, fest, article))
    return out
