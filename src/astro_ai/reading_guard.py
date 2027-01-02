"""What a written reading may not say, enforced after the model has written it (owner, 2026-12-30).

A prompt line is a request. `daily.txt` and `monthly.txt` both told the model to name Sade Sati only "if flagged YES", and on
2026-12-30 both readings of a chart that is NOT in it sent the reader to the Sade Sati article. The chart had Saturn in the 4th
from its Moon, so the flags block also said "Kantaka Shani: YES", another and shorter Saturn period, and the model ran the two
together. The same night a match reading named Sade Sati, which a match never checks, and a dasha reading gave a "Shani Gayatri
Mantra" that no source of ours holds.

So the computed facts decide here, on the finished text:

  without_sade_sati        the chart is not in Sade Sati, or the page never checked it: no sentence may name it.
  without_mantras_or_gems  a dasha reading's remedies come from `dasha_remedies`, so the model's own prose names none.
  without_mantra_words     a daily, monthly or yearly reading, or an /ask answer, may speak of a mantra, not spell one out.
  without_borrowed_authority  a 5/9 Bhakoot is scored by the site's own rule: no sentence may give it to the tradition.
  with_guide               the "read more" line at the foot is chosen by code, never by the model.

It takes whole SENTENCES out and never rewrites one, so it cannot put words in the reading. It runs when a reading is SHOWN, so
readings already saved are corrected too, with no new call to the model. Every function returns its input unchanged when there is
nothing to take out. Standard library only.
"""
from __future__ import annotations

import logging
import re
from collections.abc import Callable
from typing import Final

_log = logging.getLogger(__name__)

# "साढ़े" is typed two ways: with the single letter U+095D, and with ढ and a separate dot below it.
_RHA: Final = "(?:\u095d|\u0922\u093c|\u0922)"

#: Sade Sati under any name a reading gives it: its spellings, its length, its two articles.
SADE_SATI: Final = re.compile(
    r"\bsad(?:e|he)[\s-]*sati\b|सा" + _RHA + r"े[\s-]*साती|शनि की साती"
    r"|\b7(?:\.5|½| 1/2)[\s-]*(?:year|yr)s?\b|\bseven[\s-]and[\s-]a[\s-]half[\s-]+years?\b"
    r"|सा" + _RHA + r"े[\s-]*सात[\s-]*(?:साल|वर्ष|बरस)|7\.5[\s-]*(?:साल|वर्ष)"
    r"|/learn/[a-z0-9-]*sade-sati[a-z0-9-]*", re.I)

#: The words of a mantra, a mantra by any name, or a stone to wear.
MANTRA_OR_GEM: Final = re.compile(
    r"\bmantras?\b|\bgayatri\b|\bshlokas?\b|\bchant(?:s|ed|ing)?\b|\bjapa?\b|मंत्र|मन्त्र|गायत्री|श्लोक|ॐ|नमः|\bnamah\b"
    r"|\bgem(?:s|stones?)?\b(?! of a\b)|\bsapphires?\b|\brub(?:y|ies)\b|\bemeralds?\b|\bpearls?\b(?! of wisdom\b)|\bred coral\b|\bhessonite\b|\bcat.s eye\b"
    r"|रत्न|नीलम|पुखराज|माणिक|पन्ना|मोती|मूंगा|गोमेद|लहसुनिया", re.I)

#: The words themselves: "ॐ ...", "Om Sham Shanaishcharaya Namah". "Om" alone is not enough: it is also a person's name.
MANTRA_WORDS: Final = re.compile(r"ॐ|नमः|\bnamah\b|\bnamaha\b|\bswaha\b|\bbhur\s+bhuva", re.I)

_AUTHORITY: Final = re.compile(
    r"\bclassical(?:ly)?\b|\btradition(?:s|al|ally)?\b|\bscriptur\w+|\bancient\b|शास्त्र|परंपरा|परम्परा|पारंपरिक|ग्रंथ|ग्रन्थ|प्राचीन", re.I)
_OUR_OWN: Final = re.compile(r"\bBhagya|\bown (?:rule|convention)|शुभ भाग्य|अपनी परिपाटी|अपना नियम|अपने नियम", re.I)
#: What a match reading may rightly call traditional: the other two checks, each of which has a source.
_SOURCED_CONCERN: Final = re.compile(r"\bNadi\b|\bMang(?:al|lik)\b|नाड़ी|नाड़ी|मंगल|मांगलिक", re.I)
_BHAKOOT: Final = re.compile(r"\bBhakoot\b|भकूट", re.I)

_LEARN: Final = re.compile(r"/learn/[a-z0-9]")
# A sentence ends at . ! ? or the Hindi full stop, with any closing quote or bold mark, before a space. "7.5" is not an end.
# An address ends one too when a new English sentence follows it.
# A title before a name ("Dr. Rao") is not an end; every lookbehind is fixed-width, as `re` needs.
_SENTENCE_END: Final = re.compile(r"(?<!\bDr\.)(?<!\bMr\.)(?<!\bMrs\.)(?<!\bMs\.)(?<!\bProf\.)(?<!\bSt\.)(?<!\bShri\.)(?<!\bSmt\.)(?<!डॉ\.)(?<=[.!?।])([\"'”’)*]*)[ \t]+(?=\S)|(?<=।)(?=[^\s\"'”’)*।])|(?<=[a-z0-9]/)[ \t]+(?=[A-Z])")
_HEADING: Final = re.compile(r"^#{1,6}\s+\S")


def _sentences(line: str) -> list[str]:
    return [s for s in _SENTENCE_END.sub(lambda m: (m.group(1) or "") + "\0", line).split("\0") if s]


def sentences(text: str) -> list[str]:
    """Every sentence of a text of several lines."""
    return [s for line in text.split("\n") for s in _sentences(line)]


def drop_sentences(text: str, bad: Callable[[str], object]) -> tuple[str, int]:
    """`text` without the sentences `bad` is true of, and how many went. Headings are never judged; one left with nothing
    under it goes too, because the page would show a title over an empty space."""
    if not text or not bad(text):
        return text, 0
    out: list[str] = []
    dropped = 0
    for line in text.split("\n"):
        if _HEADING.match(line) or not bad(line):
            out.append(line)
            continue
        kept = [s for s in _sentences(line) if not bad(s)]
        dropped += len(_sentences(line)) - len(kept)
        # A list mark with no words after it is not a sentence.
        rest = " ".join(kept)
        if re.sub(r"[\s*•–—-]", "", rest):
            out.append(rest)
    if not dropped:
        return text, 0
    whole: list[str] = []
    for i, line in enumerate(out):
        if _HEADING.match(line):
            under = next((x for x in out[i + 1:] if x.strip()), "")
            if not under or _HEADING.match(under):
                continue
        whole.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(whole)).strip(), dropped


def _logged(result: tuple[str, int], rule: str, route: str) -> str:
    text, dropped = result
    if dropped:
        # The count and the route, never the words: a reading is about a person.
        _log.warning("reading guard: %d sentence(s) taken out, rule=%s route=%s", dropped, rule, route)
    return text


def without_sade_sati(text: str, route: str) -> str:
    """For a chart that is not in Sade Sati now, or a page that never checked it."""
    return _logged(drop_sentences(text, SADE_SATI.search), "sade_sati", route)


def without_mantras_or_gems(text: str, route: str) -> str:
    """For a reading whose remedies are written by code from the sources."""
    return _logged(drop_sentences(text, MANTRA_OR_GEM.search), "mantra_or_gem", route)


def without_mantra_words(text: str, route: str) -> str:
    """For a text that may speak of a mantra but was given no source for the words of one."""
    return _logged(drop_sentences(text, MANTRA_WORDS.search), "mantra_words", route)


def _borrows(sentence: str) -> bool:
    """True of a sentence that leans on the tradition without saying it means the Nadi or the Mangal check, unless it says that
    the rule is our own. Naming Bhakoot beside the tradition is the plain case of it."""
    if not _AUTHORITY.search(sentence) or _OUR_OWN.search(sentence):
        return False
    return bool(_BHAKOOT.search(sentence)) or not _SOURCED_CONCERN.search(sentence)


def without_borrowed_authority(text: str, route: str) -> str:
    """For a match whose Bhakoot zero rests on Bhagya's own 5/9 convention, which the text we hold does not name."""
    # `drop_sentences` asks about the whole text and each line first. A line may hold one good and one bad sentence.
    return _logged(drop_sentences(text, lambda s: any(_borrows(x) for x in sentences(s))),
                   "borrowed_authority", route)


def with_guide(text: str, line: str, route: str) -> str:
    """The reading with `line` as its one closing link. Any /learn/ link the model wrote itself is taken out first."""
    body = _logged(drop_sentences(text, _LEARN.search), "own_link", route)
    return f"{body.rstrip()}\n\n{line}" if body.strip() else text


SADE_SATI_GUIDE: Final = "More on this 7.5-year period → /learn/sade-sati/"
DASHA_GUIDE: Final = "Understand the timing lens → /learn/vimshottari-dasha-explained/"


def outlook_guide(sade_sati: bool, transit_year: int | None = None, known: frozenset[str] = frozenset()) -> str:
    """The closing line of a daily, monthly or yearly reading. `transit_year` is the year the reading is mostly about, given for
    the yearly one; its transit guide is linked only when `known` holds that article."""
    if sade_sati:
        return SADE_SATI_GUIDE
    slug = f"gochar-{transit_year}-planetary-transits"
    if transit_year and slug in known:
        return f"Read our {transit_year} planetary transits guide → /learn/{slug}/"
    return DASHA_GUIDE
