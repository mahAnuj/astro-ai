"""#1794 (remainder): no festival note opens with its own festival's name.

Each row restores the echo the note carried before the fix (the festival's name, or its parenthetical qualifier,
as the first words of note_en / note_hi) and names the generic test in tests/test_festival_note_name_echo_1794.py
that must go red. The anchor is `note_xx="` plus the new text, so it occurs once and cannot match the row's
significance or observance."""

_REG = "src/astro_ai/festival_registry.py"
_ECHO = "test_no_festival_note_opens_with_its_own_name"

MUTATIONS = [
    ("#1794: maha-shivratri note_en opens with the festival's own name again",
     _REG,
     'note_en="Kept as the night of Shiva. Many keep a fast, some an all-night vigil, and Om Namah Shivaya is chanted."',
     'note_en="Maha Shivratri — kept as the night of Shiva. Many keep a fast, some an all-night vigil, and Om Namah Shivaya is chanted."',
     _ECHO),
    ("#1794: maha-shivratri note_hi opens with the festival's own name again",
     _REG,
     'note_hi="शिव की रात्रि के रूप में मनाई जाती है। कई लोग व्रत रखते हैं, कुछ रात भर जागरण करते हैं, और ॐ नमः शिवाय का जाप किया जाता है।"',
     'note_hi="महा शिवरात्रि — शिव की रात्रि के रूप में मनाई जाती है। कई लोग व्रत रखते हैं, कुछ रात भर जागरण करते हैं, और ॐ नमः शिवाय का जाप किया जाता है।"',
     _ECHO),
    ("#1794: gita-jayanti note_en opens with the festival's own name again",
     _REG,
     'note_en="The 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day."',
     'note_en="Gita Jayanti, listed on Mokshada Ekadashi — the 11th tithi of the waxing fortnight, as Drik Panchang (New Delhi) prints the day."',
     _ECHO),
    ("#1794: gita-jayanti note_hi opens with the festival's own name again",
     _REG,
     'note_hi="शुक्ल पक्ष की 11वीं तिथि, जैसा दृक पंचांग (नई दिल्ली) छापता है।"',
     'note_hi="गीता जयन्ती, मोक्षदा एकादशी के दिन — शुक्ल पक्ष की 11वीं तिथि, जैसा दृक पंचांग (नई दिल्ली) छापता है।"',
     _ECHO),
    ("#1794: dattatreya-jayanti note_en opens with the festival's own name again",
     _REG,
     'note_en="The full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day."',
     'note_en="Dattatreya Jayanti, listed on Margashirsha Purnima — the full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day."',
     _ECHO),
    ("#1794: dattatreya-jayanti note_hi opens with the festival's own name again",
     _REG,
     'note_hi="शुक्ल पक्ष की 15वीं तिथि, पूर्ण चन्द्र; जैसा दृक पंचांग (नई दिल्ली) छापता है।"',
     'note_hi="दत्तात्रेय जयन्ती, मार्गशीर्ष पूर्णिमा पर — पूर्णिमा शुक्ल पक्ष की 15वीं तिथि (पूर्ण चन्द्र) है, जैसा दृक पंचांग (नई दिल्ली) छापता है।"',
     _ECHO),
    ("#1794: narak-chaturdashi note_en opens with the festival's own name again",
     _REG,
     'note_en="Listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before Amavasya."',
     'note_en="Choti Diwali — listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before Amavasya."',
     _ECHO),
    ("#1794: narak-chaturdashi note_hi opens with the festival's own name again",
     _REG,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले।"',
     'note_hi="छोटी दीवाली — दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले।"',
     _ECHO),
]
