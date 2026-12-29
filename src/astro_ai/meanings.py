"""What our own words mean, and where to put the meaning: beside the line that uses the word (the "tika" of the redesign).

Old Indian manuscripts set the main text large and its explanation in the margin. Here a reader who meets "karaka" for the
first time finds what it means next to the paragraph on a computer and right under it on a phone, with nothing to press.

MEANINGS is a dictionary, not a source of astrology. Every entry says what a word MEANS, in one short sentence with no
prediction, no advice and no claim that a rule is true; `source` names the knowledge file that uses the word that way.

`beside(html)` puts the notes into an article. It never edits the article's own words: it only adds an <aside> between two
blocks, so a sentence that a test or a reader copies is still there letter for letter.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from html import escape
from html.parser import HTMLParser

from markupsafe import Markup


@dataclass(frozen=True)
class Meaning:
    word: str          # as the note prints it
    hi: str            # the same word in Devanagari
    en: str            # the meaning
    meaning_hi: str
    source: str        # the knowledge file that uses the word this way
    also: tuple[str, ...] = ()   # other spellings that find it


_M = [
    Meaning("Lagna", "लग्न", "the sign that was rising in the east when you were born. Houses are counted from it.",
            "वह राशि जो जन्म के समय पूर्व में उग रही थी। भाव इसी से गिने जाते हैं।", "houses.md", ("ascendant", "rising sign")),
    Meaning("Rashi", "राशि", "a sign: one of twelve equal parts of the Moon’s and planets’ path.",
            "ग्रहों के मार्ग के बारह बराबर भागों में से एक।", "rashis.md", ("rashis",)),
    Meaning("Nakshatra", "नक्षत्र", "one of the 27 star groups the Moon passes through, about one a day.",
            "27 तारा समूहों में से एक। चंद्रमा लगभग एक दिन में एक पार करता है।", "vedic_reference.md", ("nakshatras",)),
    Meaning("Pada", "पद", "a quarter of a nakshatra.", "नक्षत्र का चौथाई भाग।", "vedic_reference.md", ("padas",)),
    Meaning("Bhava", "भाव", "a house: one of twelve parts of the chart, each for a side of life.",
            "कुंडली के बारह घरों में से एक, हर घर जीवन के एक पक्ष का।", "houses.md", ("bhavas",)),
    Meaning("Graha", "ग्रह", "one of the nine the chart follows: Sun, Moon, five planets, Rahu and Ketu.",
            "कुंडली के नौ: सूर्य, चंद्र, पाँच ग्रह, राहु और केतु।", "grahas.md", ("grahas",)),
    Meaning("Karaka", "कारक", "the planet that stands for a subject, as Venus does for marriage.",
            "वह ग्रह जो किसी विषय का प्रतिनिधि है, जैसे विवाह का शुक्र।", "grahas.md", ("karakas",)),
    Meaning("Mahadasha", "महादशा", "a long period of life under one planet. Nine of them make 120 years.",
            "एक ग्रह के नाम जीवन का लंबा काल। नौ मिलकर 120 वर्ष बनाते हैं।", "vedic_reference.md", ("mahadashas",)),
    Meaning("Antardasha", "अंतर्दशा", "a shorter period inside a mahadasha, under a second planet.",
            "महादशा के भीतर दूसरे ग्रह का छोटा काल।", "vedic_reference.md", ("antardashas", "bhukti")),
    Meaning("Gochar", "गोचर", "transit: where a planet is now, read against your birth chart.",
            "ग्रह अभी कहाँ है, जन्म कुंडली से मिलाकर।", "vedic_reference.md", ("transit", "transits", "gochara")),
    Meaning("Exalted", "उच्च", "in the sign where a planet is counted at full strength.", "उस राशि में जहाँ ग्रह सबसे बलवान गिना जाता है।",
            "grahas.md", ("exaltation", "uchcha")),
    Meaning("Debilitated", "नीच", "in the sign where a planet is counted weakest.", "उस राशि में जहाँ ग्रह सबसे निर्बल गिना जाता है।",
            "grahas.md", ("debilitation", "neecha")),
    Meaning("Own sign", "स्वराशि", "a sign that the planet itself rules.", "वह राशि जिसका स्वामी वही ग्रह है।", "grahas.md", ("own signs", "swakshetra")),
    Meaning("Combust", "अस्त", "so close to the Sun that the planet’s light is lost in it.", "सूर्य के इतने पास कि ग्रह का प्रकाश खो जाए।",
            "vedic_reference.md", ("combustion",)),
    Meaning("Retrograde", "वक्री", "seeming to move backwards in the sky for a while.", "कुछ समय आकाश में उल्टा चलता दिखना।", "grahas.md", ("vakri",)),
    Meaning("Benefic", "शुभ ग्रह", "a planet counted as helpful by nature.", "स्वभाव से सहायक गिना गया ग्रह।", "grahas.md", ("benefics",)),
    Meaning("Malefic", "पाप ग्रह", "a planet counted as harsh by nature. It is a class name, not a verdict on you.",
            "स्वभाव से कठोर गिना गया ग्रह। यह एक वर्ग का नाम है, आप पर फ़ैसला नहीं।", "grahas.md", ("malefics",)),
    Meaning("Aspect", "दृष्टि", "a planet’s “look” at another house: it is read as touching that house too.",
            "ग्रह की दूसरे भाव पर नज़र, यानी उस भाव से भी संबंध।", "aspects.md", ("aspects", "aspected", "drishti")),
    Meaning("Conjunct", "युति", "in the same sign as another planet.", "दूसरे ग्रह के साथ एक ही राशि में।", "aspects.md", ("conjunction", "conjunctions")),
    Meaning("Dispositor", "राशि स्वामी", "the ruler of the sign a planet sits in.", "जिस राशि में ग्रह बैठा है, उसका स्वामी।", "yogas.md", ("dispositors",)),
    Meaning("Kendra", "केंद्र", "houses 1, 4, 7 and 10, the four corners of the chart.", "भाव 1, 4, 7 और 10, कुंडली के चार कोने।", "houses.md", ("kendras",)),
    Meaning("Trikona", "त्रिकोण", "houses 1, 5 and 9.", "भाव 1, 5 और 9।", "houses.md", ("trikonas", "trine")),
    Meaning("Dusthana", "दुःस्थान", "houses 6, 8 and 12, read as the houses of difficulty.", "भाव 6, 8 और 12, कठिनाई के भाव।", "houses.md", ("dusthanas",)),
    Meaning("Navamsa", "नवांश", "the D-9: a second chart, made by dividing each sign into nine. Read for marriage.",
            "D-9: हर राशि के नौ भाग से बनी दूसरी कुंडली, विवाह के लिए देखी जाती है।", "divisional_charts.md", ("d-9", "d9", "navamsha")),
    Meaning("Yoga", "योग", "here, a pattern of planets in a chart, not the exercise.", "यहाँ कुंडली में ग्रहों का एक मेल, व्यायाम नहीं।", "yogas.md", ("yogas",)),
    Meaning("Dosha", "दोष", "a pattern that asks for care. The word means “fault”, not “curse”.", "ध्यान माँगने वाला मेल। शब्द का अर्थ दोष है, श्राप नहीं।",
            "vedic_reference.md", ("dosh", "doshas")),
    Meaning("Manglik", "मांगलिक", "said of a chart with Mars in certain houses, counted for marriage.", "जिस कुंडली में मंगल कुछ ख़ास भावों में हो, विवाह के लिए देखा जाता है।",
            "vedic_reference.md", ("mangal dosha", "mangal dosh")),
    Meaning("Sade Sati", "साढ़ेसाती", "Saturn’s seven and a half years through the sign before your Moon sign, the sign itself and the next.",
            "चंद्र राशि से पहले, उसी में और अगली राशि में शनि के साढ़े सात वर्ष।", "vedic_reference.md", ()),
    Meaning("Guna Milan", "गुण मिलान", "matching two charts by eight tests worth 36 points in all.", "दो कुंडलियों का मिलान, आठ जाँचें, कुल 36 अंक।", "matching.md", ("ashtakoota", "ashtakoot")),
    Meaning("Nadi", "नाड़ी", "one of three groups the 27 nakshatras are put in for matching.", "मिलान के लिए 27 नक्षत्रों के तीन समूहों में से एक।", "matching.md", ()),
    Meaning("Gana", "गण", "one of three temperaments given to the birth nakshatra: deva, manushya, rakshasa.", "जन्म नक्षत्र के तीन स्वभावों में से एक: देव, मनुष्य, राक्षस।", "matching.md", ()),
    Meaning("Yoni", "योनि", "the animal given to a birth nakshatra, used in matching.", "जन्म नक्षत्र को दिया गया पशु, मिलान में देखा जाता है।", "matching.md", ()),
    Meaning("Tithi", "तिथि", "a day counted by the Moon. There are 30 in a lunar month.", "चंद्रमा से गिना गया दिन। चंद्र मास में 30 होते हैं।", "vedic_reference.md", ("tithis",)),
    Meaning("Paksha", "पक्ष", "half of a lunar month: Shukla while the Moon grows, Krishna while it shrinks.", "चंद्र मास का आधा भाग: बढ़ते चंद्र का शुक्ल, घटते का कृष्ण।",
            "vedic_reference.md", ("shukla paksha", "krishna paksha")),
    Meaning("Amavasya", "अमावस्या", "the new-moon day.", "नए चंद्र का दिन।", "vedic_reference.md", ()),
    Meaning("Purnima", "पूर्णिमा", "the full-moon day.", "पूरे चंद्र का दिन।", "vedic_reference.md", ()),
    Meaning("Amanta", "अमांत", "counting each month from one new moon to the next.",
            "अमावस्या से अमावस्या तक मास गिनना।", "vedic_reference.md", ()),
    Meaning("Purnimanta", "पूर्णिमांत", "counting each month from one full moon to the next.",
            "पूर्णिमा से पूर्णिमा तक मास गिनना।", "vedic_reference.md", ()),
    Meaning("Muhurat", "मुहूर्त", "a time chosen for beginning something.", "कोई काम शुरू करने के लिए चुना गया समय।", "vedic_reference.md", ("muhurta",)),
    Meaning("Rahu Kaal", "राहु काल", "one of the eight equal parts of the daylight, a different one each weekday.", "दिन के उजाले के आठ बराबर भागों में से एक, जो हर वार को अलग होता है।",
            "vedic_reference.md", ("rahu kala", "rahukaal")),
    Meaning("Sidereal", "निरयण", "measured against the stars, not against the seasons as in Western astrology.", "तारों से नापा गया, पश्चिमी ज्योतिष की तरह ऋतुओं से नहीं।",
            "rashis.md", ("ayanamsa",)),
]

MEANINGS: dict[str, Meaning] = {m.word.lower(): m for m in _M}
_FIND = {spelling: m for m in _M for spelling in (m.word.lower(), *m.also)}
_WORDS = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, _FIND), key=len, reverse=True)) + r")(?![\w-])", re.I)

MOST = 7          # notes in one article: past this the margin is a second article
APART = 3         # blocks from one note to the next, so a tall note never pushes the text apart
_BLOCKS = {"p", "ul", "ol", "table"}
_VOID = {"br", "img", "hr", "input", "source", "wbr", "col", "link", "meta"}


class _Blocks(HTMLParser):
    """Where each top-level block of an article ends, with its tag, class and plain text."""

    def __init__(self, html: str):
        super().__init__(convert_charrefs=True)
        self.lines = [0]
        for line in html.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))
        self.html, self.depth, self.blocks, self.text, self.open = html, 0, [], [], ("", "")
        self.feed(html)

    def _at(self) -> int:
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in _VOID:
            return
        if self.depth == 0:
            self.open, self.text = (tag, dict(attrs).get("class") or ""), []
        self.depth += 1

    def handle_endtag(self, tag):
        if tag in _VOID or not self.depth:
            return
        self.depth -= 1
        if self.depth == 0:
            end = self.html.index(">", self._at()) + 1
            self.blocks.append((end, *self.open, "".join(self.text)))

    def handle_data(self, data):
        if self.depth:
            self.text.append(data)


def _note(m: Meaning, lang: str) -> str:
    said = f'<p lang="hi">{m.meaning_hi}</p>' if lang == "hi" else f"<p>{escape(m.en, quote=False)}</p>"
    return f'<aside class="tika"><p><b>{escape(m.word)}</b> <span lang="hi">{m.hi}</span></p>{said}</aside>'


@lru_cache(maxsize=256)
def _placed(html: str, skip: tuple[str, ...], lang: str) -> str:
    out, last, said, since, notes = [], 0, set(skip), APART, 0
    blocks = _Blocks(html).blocks
    for (end, tag, cls, text), (_, _, after, _) in zip(blocks, [*blocks[1:], (0, "", "", "")]):
        since += 1
        if notes == MOST:
            break
        # A callout may hold the first use of a word (the "In short" box usually does). A verse, a heading or a table of
        # contents never gets a note of its own.
        if not (tag in _BLOCKS or "callout" in cls):
            continue
        # Nothing comes between the "In short" box and the link that follows it (#2069): the next use gets the note.
        if "callout" in cls and "callout" in after:
            continue
        fresh = None
        for hit in _WORDS.finditer(text):
            m = _FIND[hit[1].lower()]
            if m.word in said:
                continue
            said.add(m.word)
            # The article says it itself: "karaka (significator)", "Lagna, the rising sign".
            if re.match(r"\s*(\(|—|–|,? (?:is|are|means|the)\b)", text[hit.end():]):
                continue
            # "Every aspect of marriage" is plain English, not a planet's look.
            if m.word == "Aspect" and re.match(r"\s+(of|to)\b", text[hit.end():]):
                said.discard(m.word)
                continue
            if fresh is None and since >= APART:
                fresh = m
            else:
                said.discard(m.word)   # no room beside this block: the next use can have it
        if fresh:
            out += [html[last:end], _note(fresh, lang)]
            last, since, notes = end, 0, notes + 1
    return "".join([*out, html[last:]])


def _subjects(about: str) -> tuple[str, ...]:
    return tuple(sorted({_FIND[h.lower()].word for h in _WORDS.findall(about.replace("-", " "))}))


def words_in(html: str, about: str = "", most: int = 6) -> list[Meaning]:
    """The words an article uses, in the order it uses them, for a short list after the text.

    For the dated festival pages: each of those states its sentences once and nothing else (their tests hold them to it), so
    their meanings stand after the article and not inside it.
    """
    found: dict[str, Meaning] = {}
    skip = _subjects(about)
    for _, _, _, text in _Blocks(html).blocks:
        for hit in _WORDS.finditer(text):
            m = _FIND[hit[1].lower()]
            if m.word not in skip:
                found.setdefault(m.word, m)
    return list(found.values())[:most]


def beside(html: str, about: str = "", lang: str = "en") -> Markup:
    """The article body with the meanings of its words set beside the blocks that first use them.

    `about` is the article's slug and title. A word that names the article's own subject gets no note: the article is the note.
    A reader who chose Hindi gets the meaning in Hindi, though the article itself is in English.
    """
    return Markup(_placed(str(html), _subjects(about), lang))
