"""#1359: festival copy stops presenting abujha as a day that needs no muhurat check.

Each row restores one pre-fix defect in src/astro_ai/festival_registry.py and names the test that must go red."""

_REG = "src/astro_ai/festival_registry.py"
_FORBID = "test_no_festival_copy_says_a_day_needs_no_muhurat"
_MARKERS = "test_abujha_copy_names_the_almanac_custom_and_panchak"
_PINS = "test_the_unsourced_astrology_stays_out_of_the_pinned_entries"

MUTATIONS = [
    ("#1359: Ugadi regains the unsourced 'three and a half abujha muhurats' count",
     _REG,
     "to have begun creation. Regional almanac custom also lists it as an abujha ",
     "to have begun creation, and it is one of the three and a half abujha muhurats ",
     _FORBID),
    ("#1359: Akshaya Tritiya regains the Moon-in-Taurus reason (true in 1 year of 3)",
     _REG,
     "A reason often given is the Sun's exaltation in Aries. The ",
     "The astrological reason usually given is that the Sun is exalted in Aries and the Moon in Taurus around this window. The ",
     _PINS),
    ("#1359: Dussehra significance regains 'auspicious throughout'",
     _REG,
     "a day taken as favourable; no book this site holds names it, so confirm the tithi, ",
     "auspicious throughout; no book this site holds names it, so confirm the tithi, ",
     _FORBID),
    ("#1359: Dussehra observance regains 'needs no further muhurat check' (no 'abujha' word in it)",
     _REG,
     "Many begin a journey, a business or something new on this day by custom; for a ",
     "Beginning a journey, a business or any new undertaking today needs no further muhurat check; for a ",
     _FORBID),
    ("#1359: Vasant Panchami names the almanac custom but drops Panchak",
     _REG,
     "for a wedding or griha pravesh confirm the tithi, star and Panchak with your priest or ",
     "for a wedding or griha pravesh confirm the tithi and star with your priest or ",
     _MARKERS),
    ("#1359: Akshaya Tritiya note_en says the day is its own muhurat again (QA FAIL finding)",
     _REG,
     "never to diminish. Regional almanac custom calls the day abujha; confirm the tithi, star and Panchak for any wedding or griha pravesh.",
     "never to diminish. A day that is its own muhurat.",
     _FORBID),
    ("#1359: Akshaya Tritiya note_hi says the day is its own muhurat again (QA FAIL finding)",
     _REG,
     "कभी क्षीण नहीं होता। क्षेत्रीय पंचांग-प्रथा इसे अबूझ कहती है; विवाह या गृहप्रवेश के लिए तिथि, नक्षत्र और पंचक जाँचें।",
     "कभी क्षीण नहीं होता। यह दिन स्वयं मुहूर्त है।",
     _FORBID),
    ("#1359: Akshaya Tritiya observance says begin without checking a muhurat again (QA FAIL finding)",
     _REG,
     "Many begin what has been waiting on this day by custom — a business, a build, ",
     "Begin what has been waiting without checking a muhurat, since the day is one — a business, a build, ",
     _FORBID),
    ("#1359: Ugadi says 'Classically' Brahma began creation again (Puranic, not in knowledge/)",
     _REG,
     "In Puranic tradition it is the day Brahma is held ",
     "Classically it is the day Brahma is held ",
     _FORBID),
]
