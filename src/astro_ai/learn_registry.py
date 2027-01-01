"""Registry of Vedic-astrology learning articles served at /learn/<slug>/ (or at `path`, where an entry sets one).

Each article is a hand-written Jinja template at templates/learn/<slug>.html,
extending learn_article_base.html. The registry below holds the metadata
the index page + sitemap + structured-data need (title, summary, category,
hero image, FAQs).

Adding a new article = drop a new dict here + create the matching template
file under templates/learn/. No route changes; routes/learn.py resolves slug → file
lookup automatically.

We intentionally do NOT generate this content at runtime via LLM:
  - Static content compounds for SEO; LLM output has the AI-content stigma now
  - Authoritative human-written articles outrank generic LLM walls of text
  - Zero runtime LLM cost, zero "first visitor waits" problem
  - Easy to edit / version-control / improve over time
"""

from __future__ import annotations

import functools
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

#: Line 1 of every templates/learn/<slug>.html: `{# lastmod: YYYY-MM-DD #}`.
#: Anchored, and the whole line: a header buried lower in the file is not one.
LASTMOD_RE = re.compile(r"^\{# lastmod: (\d{4}-\d{2}-\d{2}) #\}\s*$")

_LEARN_TEMPLATES = Path(__file__).resolve().parent / "templates" / "learn"


@functools.cache
def lastmod(slug: str) -> str | None:
    """The day an article's template was last edited, from its line-1 header.

    A day-granular date, kept in the template so the edit that changes the page
    carries the date with it (#1898: the registry's month-granular `last_updated`
    put 2026-06-01 in the sitemap for pages edited in November, so Google judged
    a stale copy). Read once per slug per process, never per request: the Docker
    image has no .git, so the date has to travel inside src/.

    None for a missing file, a missing or malformed header, or an impossible date
    (2026-02-30). Absent beats false: a page with no valid header gets no
    <lastmod> at all rather than one that was not checked (#124, routes/seo.py).
    """
    try:
        with open(_LEARN_TEMPLATES / f"{slug}.html", encoding="utf-8") as fh:
            first = fh.readline()
    except OSError:
        return None
    m = LASTMOD_RE.match(first)
    if not m:
        return None
    try:
        date.fromisoformat(m.group(1))
    except ValueError:
        return None
    return m.group(1)


@dataclass(frozen=True)
class Article:
    slug: str
    title: str            # Long descriptive title — shown in <h1> and card. Can exceed 60 chars.
    summary: str          # 1-2 sentences shown in cards + fallback meta description.
    category: str         # 'Doshas' | 'Grahas' | 'Yogas' | 'Concepts' | etc.
    hero_image: str       # absolute URL path to hero SVG/image
    read_time: str        # human-readable estimate, "6 min"
    related: tuple[str, ...] = ()        # related slugs
    faqs: tuple[dict, ...] = field(default_factory=tuple)
    last_updated: str = "2026-06"        # YYYY-MM for SEO freshness signal
    # ─── SEO overrides (optional) ────────────────────────────────────────
    # If set, these are used for the <title> and meta description tags.
    # Google truncates title around 60 chars and description around 160 chars.
    # These override the longer `title` and `summary` fields specifically for
    # SERP display without changing what the article page itself shows.
    seo_title: str = ""       # max 60 chars recommended; empty → falls back to `title`
    seo_description: str = "" # target 140-160 chars; empty → falls back to `summary`
    # ─── LLM enrichment summary (optional) ───────────────────────────────
    # Distilled classical takeaways from this article, ~50-100 tokens, for
    # use by the kundali/matching/ask LLM generators. When a chart matches
    # this article's topic (via topic_summaries_for_chart in chart.py) the
    # summary is injected into the prompt so the LLM can add specific depth
    # AND emit a "/learn/<slug>/" link in the relevant section. Empty ⇒ the
    # article is not exposed to the LLM path (still shown to users normally).
    # Keep summaries dense with classical rules; skip narrative fluff.
    llm_summary: str = ""
    # ─── QA status ────────────────────────────────────────────────────────
    # Tracks whether the article has passed the formal article-qa skill audit
    # (~/.claude/skills/article-qa/SKILL.md, all 6 checks: classical accuracy,
    # source coverage, AI-tell scan, information density, voice consistency,
    # link health). Prevents repeat auditing.
    #   "unaudited"      — never formally QA'd (default for new articles)
    #   "auto-scanned"   — passed automated batch scan (AI-tells, citation
    #                       footer, guardrails) but NOT the 6-check formal audit
    #   "qa-passed"      — passed the full formal article-qa skill
    #   "needs-revision" — audit found issues; fix pending
    # See Issue #117 for the deferred formal-audit cycle.
    qa_status: str = "unaudited"
    qa_date: str = ""            # YYYY-MM-DD of last audit (empty if unaudited)
    # ─── A page that lives outside /learn/ (optional) ────────────────────
    # Empty for every ordinary article. When set, it is the page's one address
    # (no trailing slash): another router serves it, /learn/<slug>/ 301s to it,
    # the Learn index leaves it out, and every link, the sitemap and the
    # structured data use `url`. First user: Rashifal 2027 (owner, 2026-12-26).
    path: str = ""

    @property
    def url(self) -> str:
        """The page's address, site-relative and in its canonical form."""
        return self.path or f"/learn/{self.slug}/"

    @property
    def modified(self) -> str | None:
        """YYYY-MM-DD of the last template edit (see `lastmod`), or None.

        A property, not a field: `last_updated` stays the month-granular figure
        the page prints and ten tests assert on.
        """
        return lastmod(self.slug)


ARTICLES: tuple[Article, ...] = (
    Article(
        slug="the-9-grahas-overview",
        title="The 9 Grahas: Meet the Planets of Your Kundli",
        summary="A quick tour of the nine planets Vedic astrology uses — what each one governs, which weekday and direction it rules, its exaltation and debilitation signs, and its gemstone. The starting point before any deeper study.",
        seo_description="A quick tour of the nine planets Vedic astrology uses — what each governs, its weekday and direction, exaltation and debilitation signs, and gemstone.",
        category="Grahas",
        hero_image="/static/learn/the-9-grahas-overview/hero.svg",
        read_time="9 min",
        related=("shani-saturn", "surya-sun-in-vedic-astrology", "chandra-moon-in-vedic-astrology"),
        faqs=(
            {
                "q": "Why does Vedic astrology use 9 planets when astronomy only counts 8?",
                "a": "The Vedic count is the seven classical grahas (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn — all visible with the naked eye) plus Rahu and Ketu, the two lunar nodes where the Moon's orbit crosses the Sun's path. Rahu and Ketu are mathematical points, not physical bodies, but Vedic astrology treats them as grahas because their positions correlate strongly with karmic and psychological patterns. Uranus, Neptune, and Pluto are used in Western astrology but not in classical Vedic — they weren't visible to ancient sages.",
            },
            {
                "q": "What's the difference between a benefic and a malefic planet?",
                "a": "Natural benefics (Jupiter, Venus, waxing Moon, Mercury when not conjunct malefics) tend to give pleasant results. Natural malefics (Saturn, Mars, Sun, Rahu, Ketu, waning Moon) tend to give difficult results — but 'difficult' means testing, structural, growth-inducing, not simply bad. Any planet can also become a functional benefic or malefic for a specific chart depending on which houses it rules — that's chart-specific and often reverses the natural classification.",
            },
            {
                "q": "Which planet is 'the strongest' in a chart?",
                "a": "There's no universal answer — it depends on placement. A planet is strong when it sits in its own sign, in exaltation, in a kendra (1st/4th/7th/10th) or trine (1st/5th/9th), aspected by Jupiter, or forming a named yoga. A weak planet is debilitated, combust (too close to the Sun), in an enemy sign, or in a dusthana (6th/8th/12th). Most charts have some strong and some weak — the mix is what makes the reading interesting.",
            },
            {
                "q": "What does exaltation and debilitation mean?",
                "a": "Each planet has one sign where it performs best (exaltation — highest expression of its qualities) and one directly opposite where it performs worst (debilitation — its qualities distort). Sun exalted in Aries, debilitated in Libra. Moon exalted in Taurus, debilitated in Scorpio. Jupiter exalted in Cancer, debilitated in Capricorn. Saturn exalted in Libra, debilitated in Aries. These matter enormously for how a planet behaves in the chart.",
            },
            {
                "q": "Do I really need to wear a gemstone for my ruling planet?",
                "a": "No. Gemstones only help when the planet is a functional benefic in your chart and needs strengthening. Wearing the wrong stone (for a functional malefic) can destabilise things quickly. Classical practice is to consult a knowledgeable astrologer BEFORE wearing any gem — especially Blue Sapphire (Saturn) and Red Coral (Mars), the two most likely to backfire. Devotional remedies (mantras, donations, deity worship) are safer and don't require a chart review.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 9 Grahas: 7 visible (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) + 2 shadow-planets (Rahu, Ketu = lunar nodes)\n'
            '• Natural benefics: Jupiter, Venus, waxing Moon, unafflicted Mercury\n'
            '• Natural malefics: Saturn, Mars, waning Moon, Sun, Rahu, Ketu, afflicted Mercury\n'
            '• Karakas (significators): Sun→father/self, Moon→mind/mother, Mars→energy/siblings, Mercury→intellect/communication, Jupiter→wisdom/husband, Venus→spouse/luxury, Saturn→career/discipline, Rahu→foreign/ambition, Ketu→spirituality\n'
            '• Each planet has: own sign, exaltation sign (deepest at specific degree), debilitation sign, friendly/enemy signs\n'
            '• Vimshottari Dasha durations sum to 120 years — see Vimshottari Dasha article'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="vimshottari-dasha-explained",
        title="Vimshottari Dasha: Your 120-Year Life Map",
        summary="The most-used timing system in Vedic astrology divides your life into nine chapters totalling 120 years — each ruled by one planet. Understanding your current mahadasha and antardasha is the single most useful timing skill in Jyotish.",
        seo_description="Vimshottari divides life into nine chapters totalling 120 years, each ruled by one planet. Your mahadasha and antardasha are the key timing skill.",
        category="Concepts",
        hero_image="/static/learn/vimshottari-dasha-explained/hero.svg",
        read_time="10 min",
        related=("rahu-mahadasha-ketu-antardasha", "sun-mahadasha", "shani-saturn", "chandra-moon-in-vedic-astrology"),
        faqs=(
            {
                "q": "How is Vimshottari Dasha calculated?",
                "a": "The starting point is your Moon's exact nakshatra at birth. Each of the 27 nakshatras is ruled by one of nine planets in a fixed cycle: Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury. The lord of your birth nakshatra begins your dasha sequence, and the balance of that period depends on how far through the nakshatra the Moon has travelled. The full 120-year cycle then plays out in that fixed order.",
            },
            {
                "q": "How long does each Mahadasha last?",
                "a": "Fixed durations: Sun 6 years, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17, Ketu 7, Venus 20. Total 120 years. The order in your life depends on which planet ruled your birth nakshatra.",
            },
            {
                "q": "What's the difference between Mahadasha and Antardasha?",
                "a": "Mahadasha is the major planetary period — the overall theme of a life chapter. Antardasha (sub-period) is a shorter window inside it, ruled by one of the 9 planets, that shapes specific events. The Mahadasha sets the backdrop; the Antardasha triggers what actually happens. Both matter for prediction.",
            },
            {
                "q": "Which Mahadasha is 'the best'?",
                "a": "Depends on how the planet is placed in your chart. A well-placed Jupiter Mahadasha (Jupiter in own sign / exalted / in a kendra) is often materially and spiritually rewarding. A well-placed Venus Mahadasha (20 years) frequently coincides with marriage and prosperity. But an afflicted Jupiter or Venus can be difficult. The Mahadasha's flavour comes from natal placement, not the planet itself.",
            },
            {
                "q": "Which Mahadasha is best for career?",
                "a": "None is best for everyone. A dasha helps your career according to how strong its lord is in your birth chart, which houses it rules and which house it sits in; a lord tied to the 10th house is the first to check. Practitioners commonly link the Sun with career and authority, Mercury with business and Saturn with sustained hard work, as reading habits rather than guarantees. The nine dashas are not ranked for career. Your own timeline is at /dasha.",
            },
            {
                "q": "Can Vimshottari Dasha predict specific events like marriage or job change?",
                "a": "It can indicate timing windows, not exact dates. A marriage typically fires during the Dasha or Antardasha of Venus (marriage karaka), Jupiter (dharma karaka), the 7th lord, or a planet sitting in / aspecting the 7th house. When multiple such signals cluster in the same window, marriage becomes probable. Transits (gochara) refine the timing further. Prediction is probabilistic — 'a window is more likely', not 'you will marry in March 2027'.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• 120-year life map, 9 planetary chapters, calculated from Moon's birth nakshatra\n"
            "• Durations: Ketu 7y · Venus 20y · Sun 6y · Moon 10y · Mars 7y · Rahu 18y · Jupiter 16y · Saturn 19y · Mercury 17y\n"
            "• Mahadasha lord sets the chapter's character; Antardasha (sub-period, months to years) sharpens the specific event window\n"
            "• Events cluster when multiple Dasha lords converge on the same karaka (e.g. Venus + 7th lord → marriage window)\n"
            "• Timing is probabilistic — narrows to years, not exact dates"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="surya-sun-in-vedic-astrology",
        title="Surya (Sun): The Soul of Your Chart",
        summary="Sun is the atma-karaka — the significator of your soul, self, vitality, and father. Where Sun sits shapes your identity, authority, and how you show up in the world. The most-quoted planet in classical Vedic literature, and the anchor of any reading.",
        seo_description="Sun is the atma-karaka — significator of soul, self, vitality, and father. Where Sun sits shapes your identity, authority, and how you show up.",
        category="Grahas",
        hero_image="/static/learn/surya-sun-in-vedic-astrology/hero.svg",
        read_time="10 min",
        related=("the-9-grahas-overview", "chandra-moon-in-vedic-astrology", "sun-mahadasha", "surya-sun-remedies"),
        faqs=(
            {
                "q": "What does Sun signify in Vedic astrology?",
                "a": "Sun signifies the soul (atma), the self, vitality, father, government and authority figures, career visibility, physical health (especially heart and eyes), and the will to act. It's the karaka (natural significator) for the 1st, 5th, 9th, and 10th houses. Where Sun sits and what aspects it colours how confidently you take up space in your own life.",
            },
            {
                "q": "What is 'strong Sun' in a chart?",
                "a": "Sun is strong when it sits in Aries (exalted), Leo (own sign), or in the 10th house (its natural home). Sun aspected by Jupiter is also strengthened. Strong Sun people are usually confident, health-solid, respected in their field, and have a clear sense of purpose. Very strong Sun can also lean into ego or authoritarian tendencies — Sun rewards discipline but punishes arrogance.",
            },
            {
                "q": "What does debilitated Sun mean?",
                "a": "Sun debilitated in Libra weakens the sense of self and authority. It can show up as self-doubt, difficulty holding boundaries, complicated father-relationship, uneven physical vitality. Libra is Venus's sign — Sun there gets 'pulled toward relationships and pleasing others' rather than being centred in itself. Cancellation (Neechabhanga) exists: the one condition we can state from the sources we hold is the navamsha test, where a planet debilitated in the D-1 chart but exalted in the D-9 has the debilitation cancelled, so check whether the Sun is exalted in the D-9. The fuller set of conditions is a matter for a chart reading.",
            },
            {
                "q": "What's Sun's relationship with the father?",
                "a": "Sun is the primary karaka for father in Vedic tradition (Jupiter is the secondary karaka). A strong, well-placed Sun typically indicates a stable relationship with an authoritative or respected father. A weak, afflicted, or badly-placed Sun often reflects a distant, absent, or complicated father figure. Reading the 9th house lord alongside Sun gives the fuller picture.",
            },
            {
                "q": "What's the best remedy for a weak Sun?",
                "a": "Sun-worship at sunrise — offer water to the rising Sun (Arghya) with the Aditya Hridayam or Gayatri Mantra. Fast or eat light on Sundays. Respect your father and paternal figures. Donate wheat, jaggery, or copper on Sundays. Ruby is the classical gem but should only be worn after a proper chart consultation — it can amplify ego or Sun-related health issues if Sun is a functional malefic in your chart.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: soul (atma), father, authority, government, name/fame, physical health (heart, eyes, bones)\n'
            '• Own sign: Leo (Simha). Exalted: Aries (deepest 10°). Debilitated: Libra (deepest 10°)\n'
            '• Mulatrikona: Leo 0-20°. Digbala (directional strength) in 10th house\n'
            '• Friends: Moon, Mars, Jupiter. Enemies: Venus, Saturn. Neutral: Mercury\n'
            '• Strong Sun: leadership, confidence, government service, strong father-relationship\n'
            '• Weak Sun: authority problems, low self-esteem, father-issues, ego traps\n'
            '• Safe remedies: Aditya Hridaya Stotram, wheat Sunday charity, temple visit'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="chandra-moon-in-vedic-astrology",
        title="Chandra (Moon): The Mind and Emotional Weather of Your Chart",
        summary="Where Sun is the soul, Moon is the mind. Your Janma Rashi (Moon sign), your emotional patterns, your relationship with your mother, and your inner well-being — Moon governs all of it. In Vedic astrology, Moon often matters more than Sun for day-to-day life.",
        seo_description="Where Sun is the soul, Moon is the mind. Your Janma Rashi, emotional patterns, relationship with your mother, and well-being — Moon governs all of it.",
        category="Grahas",
        hero_image="/static/learn/chandra-moon-in-vedic-astrology/hero.svg",
        read_time="10 min",
        related=("the-9-grahas-overview", "surya-sun-in-vedic-astrology", "sade-sati"),
        faqs=(
            {
                "q": "Why does Vedic astrology emphasise Moon over Sun?",
                "a": "Sun is your soul essence — stable, slow-changing, foundational. Moon is your moment-to-moment mind — the layer of experience you actually live in. Vedic prediction (Rashifal, Sade Sati, Vimshottari Dasha calculations) all key off your Moon sign because that's what shifts your daily reality. Western astrology emphasises Sun because Western psychology emphasises the individual will; Vedic astrology emphasises Moon because Vedic psychology emphasises the fluctuating mind.",
            },
            {
                "q": "What is my Janma Rashi?",
                "a": "Your Janma Rashi is the sidereal zodiac sign the Moon occupied at your birth. It's the single most-used reference point in Vedic astrology — daily Rashifal, Sade Sati timing, Kundli matching (Ashtakoot Guna Milan), and most transit readings are all keyed off Janma Rashi. It's different from your Western 'sun sign' by about 24 degrees on average and by an entire sign for many people.",
            },
            {
                "q": "What does 'waxing' vs 'waning' Moon mean in my chart?",
                "a": "Moon is waxing (bright / building) from the day after Amavasya (new moon) to Purnima (full moon). Moon is waning (dark / releasing) from the day after Purnima to Amavasya. A waxing Moon at birth is treated as a natural benefic; a waning Moon is treated more like a natural malefic — because a bright Moon is 'full of Sun's light' and a dark Moon is 'stripped of it'. The difference matters for interpreting Moon's strength.",
            },
            {
                "q": "What is Sade Sati and why does it depend on my Moon?",
                "a": "Sade Sati is Saturn's 7.5-year transit through the rashi before your Moon sign, your Moon sign itself, and the rashi after. It's counted from Moon (not Lagna or Sun) precisely because Moon is where daily life is lived — Saturn crossing your Moon is felt in mind, health, home, and mother's affairs. See the dedicated Sade Sati guide for the full picture.",
            },
            {
                "q": "What are classical remedies for a weak or afflicted Moon?",
                "a": "Serve and respect your mother — Moon is the primary karaka for mother. Drink water in silver, wear white on Mondays, worship one of the Moon's deities (Gauri, Lalita, Saraswati, Krishna). Fast on Mondays with a light single meal. Chant Chandra Beej Mantra or the mantra of your chosen Moon deity. Pearl is the classical gem for Moon but requires chart review — an afflicted natal Moon can be destabilised further by wearing pearl.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: mind (manas), mother, emotions, water, public-facing life\n'
            '• Own sign: Cancer (Karka). Exalted: Taurus (deepest 3°). Debilitated: Scorpio (deepest 3°)\n'
            '• Digbala in 4th house. Waxing (bright half) = benefic; waning (dark half) = malefic\n'
            '• Friends: Sun, Mercury. Enemies: none. Neutral: Mars, Jupiter, Venus, Saturn\n'
            "• Vimshottari Dasha starts from Moon's nakshatra at birth — Moon is the timekeeper\n"
            '• Strong Moon: emotional stability, popularity, good mother-relationship\n'
            '• Weak Moon (Kemadruma yoga): loneliness, mood cycles, mother-issues, mental agitation\n'
            '• Safe remedies: Monday fasting, Gauri/Krishna worship, silver/pearl (with consultation), moon-gazing'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="guru-jupiter-in-vedic-astrology",
        title="Guru (Jupiter): The Great Benefic and Teacher",
        summary="Jupiter — Guru, Brihaspati — is the planet of wisdom, wealth, children, and dharma. The single most benevolent graha in the Vedic system, and often the one that decides whether a life feels expansive or constrained. Understanding your Jupiter is understanding what protects you.",
        seo_description="Jupiter — Guru, Brihaspati — is the planet of wisdom, wealth, children, and dharma, the most benevolent graha in the Vedic system. Know what protects you.",
        category="Grahas",
        hero_image="/static/learn/guru-jupiter-in-vedic-astrology/hero.svg",
        read_time="11 min",
        related=("the-9-grahas-overview", "surya-sun-in-vedic-astrology", "shani-saturn", "gochar-2027-planetary-transits", "santan-prapti-children-in-kundli"),
        faqs=(
            {
                "q": "Why is Jupiter called the 'Great Benefic'?",
                "a": "Jupiter is the strongest natural benefic — its energy expands, blesses, and protects the significations of any house or planet it aspects or occupies. A well-placed Jupiter cushions the effects of every other difficult placement in the chart. Classical texts call it Devaguru (teacher of the gods) precisely because Jupiter's role is to give wisdom that saves you from your own mistakes. This is why matching charts for marriage weighs Jupiter's placement so heavily.",
            },
            {
                "q": "What does Jupiter signify in Vedic astrology?",
                "a": "Jupiter is the karaka (natural significator) for the 2nd house (wealth, family), 5th (children, intelligence), 9th (dharma, teachers, fortune), and 11th (gains, elder siblings). It rules wisdom, learning (especially religious/spiritual learning), law, ethics, prosperity, and children. In a woman's chart Jupiter is also the karaka for husband and marriage.",
            },
            {
                "q": "What does 'strong Jupiter' mean?",
                "a": "Jupiter is strong when placed in Cancer (exalted), Sagittarius or Pisces (own signs), in a kendra (1st/4th/7th/10th), or aspected by other benefics. Strong Jupiter people tend to be wise, respected, materially comfortable, and blessed with good children. They also often serve as teachers or mentors to others, whether formally or informally.",
            },
            {
                "q": "What does debilitated Jupiter mean?",
                "a": "Jupiter debilitated in Capricorn loses its natural expansiveness — the sign belongs to Saturn (limits, structure), and Jupiter's optimism gets compressed. Common manifestations: struggles with children or fertility, difficulty finding good teachers, tendency toward pessimism, and material scarcity despite hard work. Cancellation (Neechabhanga) exists: the one condition we can state from the sources we hold is the navamsha test, where a planet debilitated in the D-1 chart but exalted in the D-9 has the debilitation cancelled, so check whether Jupiter is exalted in the D-9. The fuller set of conditions is a matter for a chart reading.",
            },
            {
                "q": "What's the best remedy for a weak Jupiter?",
                "a": "Honour your teachers and elders — Jupiter is the guru principle. Chant the Guru mantra 'Om Gum Gurave Namah' or 'Om Brahaspataye Namah' on Thursdays. Fast on Thursdays with yellow foods (turmeric rice, chana daal). Wear yellow, donate yellow items (turmeric, gram, saffron, gold, yellow cloth) on Thursdays. Yellow Sapphire (Pukhraj) is the classical gem but only after chart consultation — a functional-malefic Jupiter with Yellow Sapphire can inflate ego or worsen the very issues it's meant to solve.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: wisdom, dharma, teachers, gurus, children (progeny), husband (female chart), wealth\n'
            '• Own signs: Sagittarius, Pisces. Exalted: Cancer (deepest 5°). Debilitated: Capricorn (deepest 5°)\n'
            '• Mulatrikona: Sagittarius 0-10°. Digbala in Lagna (1st house)\n'
            '• Friends: Sun, Moon, Mars. Enemies: Mercury, Venus. Neutral: Saturn\n'
            '• Great benefic — even a mediocre Jupiter helps; strong Jupiter is transformative\n'
            '• Hamsa Yoga (Jupiter in kendra in own/exalted sign) is one of the 5 Panch Mahapurush yogas\n'
            '• Jupiter Mahadasha (16 years) often triggers marriage, wisdom, wealth accumulation\n'
            '• Safe remedies: Thursday fasting, yellow-item charity, chanting Guru Beej mantra, honour teachers'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="mangal-mars-in-vedic-astrology",
        title="Mangal (Mars): The Warrior Planet — Energy, Courage, and Manglik",
        summary="Mars is the karaka of courage, physical strength, siblings, and property — and the planet behind the most-searched dosha in Indian astrology. Understanding Mars means understanding your fight, your drive, and your capacity to act decisively when it matters.",
        seo_title="Mangal (Mars) in Vedic Astrology: Meaning and Effects",
        seo_description="Mars (Mangal) is the karaka of courage, physical strength, siblings and property. What it governs, strong versus weak Mars, and its link to Manglik Dosh.",
        category="Grahas",
        hero_image="/static/learn/mangal-mars-in-vedic-astrology/hero.svg",
        read_time="11 min",
        related=("manglik-dosh", "the-9-grahas-overview", "shani-saturn"),
        faqs=(
            {
                "q": "What does Mars signify in Vedic astrology?",
                "a": "Mars is the karaka for the 3rd house (courage, younger siblings, communication skill), the 6th house (enemies, disputes, service), and — indirectly — for real estate and physical labour. It governs energy, willpower, competitive drive, surgical / martial skill, muscle strength, blood, and the capacity to protect what's yours. In terms of relationships, Mars matters heavily for Manglik status; see our full Manglik guide.",
            },
            {
                "q": "What's the connection between Mars and Manglik Dosh?",
                "a": "Manglik Dosh forms when Mars sits in the 1st, 2nd, 4th, 7th, 8th, or 12th house counted from Lagna, Moon, or Venus (the sources we work from list five and treat the 1st as an optional addition, which Shubh Bhagya counts). Because Mars is the karaka for aggression, its presence in the houses affecting marriage (7th) or its immediate neighbours is said to bring friction into marital life. Multiple cancellation rules apply — Mars in own sign, exalted Mars, Jupiter aspect, Cancer/Leo Yogakaraka exclusion — see the dedicated Manglik article.",
            },
            {
                "q": "What is 'strong Mars' in a chart?",
                "a": "Mars is strong when placed in Aries (own sign, mooltrikona), Scorpio (own sign), Capricorn (exalted), in the 10th house (its Digbala — natural home), or aspected by Jupiter. Strong Mars people are usually courageous, physically robust, direct in speech, quick to act, and effective in competitive fields (military, sports, surgery, engineering). Very strong Mars can also mean aggression if not channelled — Mars rewards discipline more than it does raw force.",
            },
            {
                "q": "What does debilitated Mars mean?",
                "a": "Mars debilitated in Cancer loses much of its drive — the fiery planet in the watery, emotional sign becomes indecisive, easily upset, and less able to hold ground under pressure. Interestingly, a debilitated Mars in a Manglik house actually cancels the Manglik dosha under a commonly repeated rule (not every source gives it) — the weakened Mars lacks the strength to disturb marriage. Cancellation of debilitation (Neechabhanga) exists: the one condition we can state from the sources we hold is the navamsha test, where a planet debilitated in the D-1 chart but exalted in the D-9 has the debilitation cancelled, so check whether Mars is exalted in the D-9. The fuller set of conditions is a matter for a chart reading.",
            },
            {
                "q": "What's the best remedy for a difficult Mars?",
                "a": "The universal Mars remedy is Hanuman Chalisa daily, especially on Tuesdays — Hanuman is considered the mediator between the seeker and Mars's fierce energy. Recite the Mangal mantra 'Om Ang Angarakaya Namah' 108 times Tuesday morning. Fast on Tuesdays with a single meal, avoiding salt. Donate toor daal (dark yellow lentil), copper, or jaggery on Tuesdays. Physical exercise is an underrated Mars remedy — controlled physical exertion channels the planet's energy productively. Red Coral (Moonga) requires chart consultation before wearing.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: courage, siblings (brothers), energy, real estate, blood, muscle, sports, military, surgery\n'
            '• Own signs: Aries, Scorpio. Exalted: Capricorn (deepest 28°). Debilitated: Cancer (deepest 28°)\n'
            '• Mulatrikona: Aries 0-12°. Digbala in 10th house (shared with Sun)\n'
            '• Friends: Sun, Moon, Jupiter. Enemies: Mercury. Neutral: Venus, Saturn\n'
            '• Manglik Dosha: Mars in houses 1/2/4/7/8/12 counted from Lagna, Moon AND Venus — any one frame qualifying is enough; the sources we work from list 2/4/7/8/12 and treat the 1st as an optional addition, which Shubh Bhagya counts (marriage caveat)\n'
            '• Strong Mars: courage, victory, real estate, athletic ability\n'
            '• Weak Mars: accidents, conflict, blood-related health, sibling stress\n'
            '• Safe remedies: Tuesday fasting, Hanuman Chalisa daily, red-item Tuesday charity, red-coral only with consultation'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="shukra-venus-in-vedic-astrology",
        title="Shukra (Venus): Love, Marriage, Comfort, and the Feminine Principle",
        summary="Venus is the karaka of marriage, romantic love, and material comfort — the planet that decides how much beauty, pleasure, and connection your life holds. Understanding Venus is understanding what you're drawn to and how you experience partnership.",
        seo_title="Shukra (Venus) in Vedic Astrology: Meaning and Effects",
        seo_description="Venus (Shukra) is the karaka of marriage, romantic love and material comfort. What it governs, strong versus weak Venus, Malavya Yoga and Venus Mahadasha.",
        category="Grahas",
        hero_image="/static/learn/shukra-venus-in-vedic-astrology/hero.svg",
        read_time="11 min",
        related=("the-9-grahas-overview", "manglik-dosh", "chandra-moon-in-vedic-astrology"),
        faqs=(
            {
                "q": "What does Venus signify in Vedic astrology?",
                "a": "Venus is the karaka for the 7th house (marriage, spouse) — and specifically the karaka for the wife in a male's chart (Jupiter serves this role for a female). It also governs love, romance, comfort, luxury, art, music, poetry, dance, vehicles, jewellery, beauty, cosmetics, and the feminine principle generally. Where Venus sits shapes what you find beautiful and how you experience partnership.",
            },
            {
                "q": "How does Venus determine marriage timing?",
                "a": "Marriage typically happens during the Mahadasha or Antardasha of Venus (in a male's chart), Jupiter (in a female's chart), the 7th house lord, or a planet occupying / aspecting the 7th house. When multiple such signals cluster in the same window, marriage becomes probable. Venus Mahadasha runs 20 years and often coincides with marriage; Venus Antardasha within other Mahadashas also frequently triggers it.",
            },
            {
                "q": "What is 'strong Venus' in a chart?",
                "a": "Venus is strong in Pisces (exalted), Taurus or Libra (own signs), in a kendra (especially the 7th, its natural home), or aspected by Jupiter. Strong Venus people are usually attractive, artistic, socially graceful, and enjoy comfortable material lives. They tend to have loving marriages and are drawn to beauty in all forms. When exalted in Pisces AND in a kendra, Venus forms Malavya Yoga — one of the five Pancha Mahapurush yogas — granting lifelong luxury and marital happiness.",
            },
            {
                "q": "What does debilitated Venus mean?",
                "a": "Venus debilitated in Virgo (Mercury's analytical, service-oriented sign) loses its natural warmth and grace. Common manifestations: difficulty in romantic relationships (over-analysis of partners), tendency toward criticism in love, delayed marriage, or discomfort with sensual pleasure and material luxury. Cancellation (Neechabhanga) exists: the one condition we can state from the sources we hold is the navamsha test, where a planet debilitated in the D-1 chart but exalted in the D-9 has the debilitation cancelled, so check whether Venus is exalted in the D-9. The fuller set of conditions is a matter for a chart reading.",
            },
            {
                "q": "What's the best remedy for a weak Venus?",
                "a": "Honour and support the women in your life — Venus is the feminine karaka. Fast on Fridays with white foods (rice, milk, yogurt). Wear white or light pink on Fridays. Chant 'Om Shum Shukraya Namah' 108 times Friday morning. Donate white items (rice, milk, sugar, silver, white cloth) or serve women in need. Diamond is the classical gem for Venus — the safest of the major gemstones to wear, though still worth a chart consultation. For unmarried people delaying marriage, worship Goddess Parvati or Lakshmi.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: spouse (male chart), love, luxury, arts, vehicles, cosmetics, refined pleasures, sexuality\n'
            '• Own signs: Taurus, Libra. Exalted: Pisces (deepest 27°). Debilitated: Virgo (deepest 27°)\n'
            '• Mulatrikona: Libra 0-15°. Digbala in 4th house (shared with Moon)\n'
            '• Friends: Mercury, Saturn. Enemies: Sun, Moon. Neutral: Mars, Jupiter\n'
            '• Malavya Yoga (Venus in kendra in own/exalted sign) is one of the 5 Panch Mahapurush yogas\n'
            '• Venus Mahadasha (20 years — longest) frequently coincides with marriage, comfort, artistic success\n'
            '• Strong Venus: harmonious relationships, prosperity, beauty appreciation\n'
            '• Safe remedies: Friday fasting, white-item Friday charity, Devi worship, diamond only with consultation'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="budha-mercury-in-vedic-astrology",
        title="Budha (Mercury): The Planet of Intellect and Communication",
        summary="Mercury governs your mind's analytical layer — how you speak, think, learn, calculate, and do business. Understanding Mercury tells you how you process information, why you communicate the way you do, and where your intellectual edge lies.",
        seo_description="Mercury governs your mind's analytical layer — how you speak, think, learn, calculate, and do business. What it says about how you process information.",
        category="Grahas",
        hero_image="/static/learn/budha-mercury-in-vedic-astrology/hero.svg",
        read_time="10 min",
        related=("the-9-grahas-overview", "surya-sun-in-vedic-astrology", "guru-jupiter-in-vedic-astrology", "mercury-remedies"),
        faqs=(
            {
                "q": "What does Mercury signify in Vedic astrology?",
                "a": "Mercury is the karaka for the 10th house (career, especially in communication or trade). Its themes are intellect, speech, writing, mathematics, education, commerce, short-distance travel, siblings' friends, and youthful mental agility. Mercury governs the nervous system and the throat/speech faculties. It's also the karaka for memory when studied via specific reference points in the chart.",
            },
            {
                "q": "What is 'strong Mercury' in a chart?",
                "a": "Mercury is strong in Virgo (both exalted and own sign — a rare combination), in Gemini (own sign), in the 1st house (its Digbala — natural home), or when forming Budha-Aditya Yoga (conjunct Sun). Strong Mercury people are quick-witted, articulate, mathematically inclined, and often successful in business, media, teaching, writing, or trade. They tend to be flexible, adaptable, and good at building networks.",
            },
            {
                "q": "What does Budha-Aditya Yoga mean?",
                "a": "Budha-Aditya Yoga forms when Sun and Mercury sit in the same sign. It's one of the most-cited beneficial combinations in classical Vedic astrology — grants intelligence, communication skill, career recognition, and respect. However, it's weakened when Mercury is combust (very close to the Sun, within ~14 degrees) — the Sun's fire burns Mercury's articulation. A Budha-Aditya without combustion is a much stronger gift than one with it.",
            },
            {
                "q": "What does debilitated Mercury mean?",
                "a": "Mercury debilitated in Pisces loses precision — the analytical planet in the mystical, boundless sign struggles with concrete thinking. Common manifestations: scattered focus, difficulty with numbers or details, tendency toward dreaminess over action. Interestingly, debilitated Mercury can be excellent for spiritual pursuits, poetry, and intuitive work — it's specifically the linear-analytical function that suffers. Cancellation (Neechabhanga) exists: the one condition we can state from the sources we hold is the navamsha test, where a planet debilitated in the D-1 chart but exalted in the D-9 has the debilitation cancelled, so check whether Mercury is exalted in the D-9. The fuller set of conditions is a matter for a chart reading.",
            },
            {
                "q": "What's the best remedy for a weak Mercury?",
                "a": "Honour scholars, teachers, and young students — Mercury is the karaka for the youthful learning mind. Chant 'Om Bum Budhaya Namah' or the Vishnu Sahasranama on Wednesdays. Wear green on Wednesdays. Fast on Wednesdays with a single meal. Donate green items (moong dal, green vegetables), books, or educational supplies to students. Feed and care for young girls (kanya). Emerald (Panna) is the classical gem for Mercury — one of the safer gems to wear, though a chart consultation is still recommended.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: intellect, communication, speech, business, education, writing, humour, skin, nerves\n'
            '• Own signs: Gemini (mulatrikona 15-20°), Virgo. Exalted: Virgo (deepest 15°). Debilitated: Pisces (deepest 15°)\n'
            '• Digbala in Lagna (1st house, shared with Jupiter)\n'
            '• Friends: Sun, Venus. Enemies: Moon. Neutral: Mars, Jupiter, Saturn\n'
            '• Takes on nature of associated planet — friendly with benefics, malefic with malefics\n'
            '• Bhadra Yoga (Mercury in kendra in own/exalted sign) is one of the 5 Panch Mahapurush yogas — strong business signature\n'
            '• Combustion is common (Mercury close to Sun): reduces natural intellect expression\n'
            '• Safe remedies: Wednesday fasting, Vishnu worship, green-item charity, emerald only with consultation'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="rahu-in-vedic-astrology",
        title="Rahu: The Dragon's Head — Hunger, Obsession, and Foreign Paths",
        summary="Rahu is a mathematical point, not a physical planet — but its influence on your chart is anything but subtle. Where Rahu sits shapes what you obsessively chase, where you'll travel, what unconventional path calls you, and what your soul came here to explore in this lifetime.",
        seo_title="Rahu in Vedic Astrology: Meaning, Effects and Remedies",
        seo_description="Rahu is a mathematical point, not a physical planet. What it governs, how it amplifies the house it occupies, Rahu Mahadasha and classical remedies.",
        category="Grahas",
        hero_image="/static/learn/rahu-in-vedic-astrology/hero.svg",
        read_time="11 min",
        related=("rahu-mahadasha-ketu-antardasha", "ketu-in-vedic-astrology", "the-9-grahas-overview", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "What is Rahu if it's not a physical planet?",
                "a": "Rahu is the north lunar node — the mathematical point where the Moon's orbit crosses the Sun's ecliptic going northward. It's not a physical body you can point to in the sky, but its position is precisely calculable and its astrological effects are treated as fully real. Classical mythology tells the story of Rahu as the head of a demon (Svarbhanu) who drank the amrita (nectar of immortality) before being decapitated by Vishnu; the head became Rahu, the body became Ketu. Because both retained immortality, they became grahas.",
            },
            {
                "q": "What does Rahu signify in Vedic astrology?",
                "a": "Rahu signifies obsession, sudden ambition, hunger for the new, foreign lands and cultures, unconventional paths, technology, mass appeal, illusion, addiction, and karmic patterns brought forward from past lives. It amplifies whatever house it sits in — for good or ill. Rahu is the planet of 'this is different, I need to try it' — the outward pull toward what you haven't yet experienced.",
            },
            {
                "q": "Is Rahu always malefic?",
                "a": "Rahu is classified as a natural malefic but is deeply context-dependent. In favourable houses (3rd, 6th, 10th, 11th) with benefic aspects, Rahu can grant tremendous worldly success — foreign wealth, technology fortune, unconventional achievements. In unfavourable positions (like the 7th, disturbing marriage) or without benefic support, Rahu tends toward obsession, deception, and unstable ambition. Modern successful entrepreneurs, actors, and technology founders often have strong Rahu.",
            },
            {
                "q": "What does Rahu Mahadasha bring?",
                "a": "Rahu Mahadasha runs 18 years — the third-longest of the nine, after Venus (20) and Saturn (19). It typically brings dramatic life transformation — foreign travel or settlement, obsessive pursuits, sudden career shifts, addiction risk, and boom-and-bust cycles. Where Rahu sits in your natal chart shapes which life area gets the transformation. See our detailed Rahu-Ketu antardasha guide for the classic mid-Mahadasha inflection point.",
            },
            {
                "q": "What's the best remedy for a difficult Rahu?",
                "a": "The classical Rahu remedy is Durga worship — chant 'Om Ram Rahave Namah' or the Durga Chalisa daily. Feed birds (especially crows), donate to a research organisation or go on a pilgrimage, and worship the goddess in her fierce forms (Kali, Durga, Chamunda). Blue or grey clothing on Saturdays. Meditation practice is unusually helpful for Rahu — the outward hunger settles when the mind learns to sit still. Hessonite (Gomedh) is the classical gemstone but requires careful chart consultation.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Shadow planet — northern lunar node. No physical body, no ownership of signs\n'
            '• Karaka: ambition, foreign, technology, unconventional paths, obsession, sudden gains/losses, alcohol/drugs, deception\n'
            '• Considered exalted in Taurus (some texts) or Gemini (other texts); debilitated in Scorpio or Sagittarius\n'
            '• Rahu Mahadasha (18 years) — the third-longest, and most disruptive\n'
            '• Strong Rahu: material success, foreign gains, entrepreneurial rise, technology mastery\n'
            '• Weak/afflicted Rahu: addictions, deception (self and others), scandal, confusion\n'
            '• Amplifies whichever house/planet it associates with — takes on that flavour\n'
            '• Safe remedies: Rahu Beej mantra, Durga worship, black gram Saturday charity, pilgrimage'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="ketu-in-vedic-astrology",
        title="Ketu: The Dragon's Tail — Detachment, Moksha, and Past-Life Karma",
        summary="Ketu is Rahu's cosmic counterpart — the released half of the same karmic story. Where Rahu chases outward, Ketu drops inward. Where Rahu wants more, Ketu wants less. Understanding your Ketu tells you what you've already mastered in past lives and what your soul is here to release.",
        seo_title="Ketu: Dragon's Tail — Detachment, Moksha, Past-Life Karma",
        seo_description="Ketu is Rahu's cosmic counterpart — the released half of the same karmic story. Where Rahu chases outward, Ketu drops inward and wants less.",
        category="Grahas",
        hero_image="/static/learn/ketu-in-vedic-astrology/hero.svg",
        read_time="11 min",
        related=("rahu-in-vedic-astrology", "rahu-mahadasha-ketu-antardasha", "the-9-grahas-overview"),
        faqs=(
            {
                "q": "What is Ketu if it's not a physical planet?",
                "a": "Ketu is the south lunar node — the mathematical point exactly 180 degrees from Rahu, where the Moon's orbit crosses the Sun's ecliptic going southward. Like Rahu, it's not a physical body but a precisely calculated point. Mythologically, Ketu is the decapitated body of the demon Svarbhanu — the immortal remainder after Rahu (the head) was severed. Because Ketu retained the amrita, it too became a graha, and always sits exactly opposite Rahu in every chart.",
            },
            {
                "q": "What does Ketu signify in Vedic astrology?",
                "a": "Ketu signifies detachment, spiritual liberation (moksha), past-life karma and mastery, sudden endings, occult knowledge, introspection, isolation, and the capacity to renounce. Ketu is the karaka for moksha (via the 12th house from AK/Karakamsa in Rao's methodology). It amplifies whatever house it occupies — but where Rahu amplifies craving, Ketu amplifies detachment. Both grahas together represent your karmic axis: what you're pulled toward (Rahu) and what you're releasing (Ketu).",
            },
            {
                "q": "Why is Ketu sometimes called 'the mokshakaraka'?",
                "a": "Because Ketu's core signature is release rather than accumulation, it's associated with the path of liberation. Rao's methodology specifically flags Ketu in the 12th house from Karakamsa (AK's navamsa position) as a strong indicator of moksha-inclined life. Historically, many great spiritual figures have had strong Ketu — the planet of 'I don't need this' is naturally the planet of the renunciate.",
            },
            {
                "q": "What does Ketu Mahadasha bring?",
                "a": "Ketu Mahadasha runs 7 years — short but psychologically deep. Common themes: sudden loss of interest in what you were pursuing, spiritual awakening, isolation (voluntary or forced), health matters that seem to appear from nowhere and disappear the same way, and profound inner clarity that comes through subtraction rather than addition. Not a period for launching new ventures — Ketu clarifies through release, and permanent decisions made in Ketu often get regretted once Venus (which follows) opens.",
            },
            {
                "q": "What's the best remedy for a difficult Ketu?",
                "a": "The classical Ketu remedy is Ganesha worship — chant 'Om Gam Ganapataye Namah' 108 times daily. Ganesha, as the remover of obstacles and lord of beginnings, is considered Ketu's presiding deity. Serve dogs and stray animals (Ketu's associated creatures). Meditate daily — Ketu responds to inner stillness more than any other planet. Donate blankets or grey/multi-coloured cloth on Tuesdays. Visit ancestral temples or perform Pitru Tarpan — Ketu rules ancestral karma. Cat's Eye (Lehsunia) is the classical gem but should never be worn without careful chart review.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Shadow planet — southern lunar node. No physical body, no ownership of signs\n'
            '• Karaka: detachment, moksha (spiritual liberation), past-life karma, hidden wisdom, spirituality, occult, chronic illness\n'
            '• Considered exalted in Scorpio; debilitated in Taurus\n'
            '• Ketu Mahadasha (7 years) — often the most spiritual period of life\n'
            '• Strong Ketu: intuition, spiritual insight, healing abilities, freedom from illusion\n'
            '• Weak/afflicted Ketu: mysterious ailments, isolation, loss, confusion about identity\n'
            '• Ketu in 12th house = classical moksha karaka; in 5th = past-life scholar returning\n'
            '• Safe remedies: Ganesha worship, Ketu Beej mantra, meditation, spiritual retreat'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="gochar-2026-planetary-transits",
        title="Gochar 2026: The Year's Major Planetary Transits and How They Affect Your Rashi",
        summary="2026 is a rare year — Jupiter's exaltation in Cancer, Saturn still testing Aquarius/Pisces/Aries Moons via Sade Sati, and the Rahu-Ketu axis shifting into Capricorn-Cancer. Here's what's happening in the sky and what it means for each Moon sign.",
        # #1600, written 2026-11-29: the old pair opened with a bare "2026". The new pair names
        # the year, the three planets and "Moon Sign", the differentiator against the generic
        # "2026 transits" results, and carries no dates. The summary carries no dates either
        # (#1605): it feeds the Article JSON-LD `description` and the visible lede.
        # Like the sade-sati pair (#685) these strings have a shelf life: they stay true while
        # Saturn is in Pisces and retire on 2027-06-03, when Saturn enters Aries (Lahiri; FAQ
        # "How long is Saturn in Pisces?" below). Revisit in January 2027, after reading the CTR
        # result: either keep a retrospective title, or point readers at gochar-2027 through
        # `related`. Phase names are never Arambha/Madhya/Uttara (SOURCES.md records them
        # UNSOURCED). Pinned by tests/test_learn_gochar_2026_seo.py.
        seo_title="Gochar 2026: Jupiter, Saturn, Rahu-Ketu by Your Moon Sign",
        seo_description="Gochar 2026 by Moon sign: Jupiter's exaltation in Cancer, Saturn's Sade Sati on Aquarius, Pisces and Aries Moons, and the Rahu-Ketu shift.",
        category="Concepts",
        hero_image="/static/learn/gochar-2026-planetary-transits/hero.svg",
        read_time="12 min",
        # Owner ruling 2026-12-21 (#1979 item 2): link the Rashifal 2027 hub now, in the
        # yearly-forecast season, before the #1600 CTR read on 2026-12-30. The read is
        # confounded by this on purpose; the owner chose the season over a clean read.
        related=("rashifal-2027", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),
        last_updated="2026-11",
        faqs=(
            {
                "q": "What is Gochar in Vedic astrology?",
                "a": "Gochar means 'movement' — it refers to the current transit of a planet through the zodiac, as opposed to its natal position in your birth chart. Transit interpretation asks 'where is Jupiter right now, and how does that interact with my natal Moon?' The two together — natal placement + current gochar — is how Vedic astrology predicts near-term events.",
            },
            {
                "q": "Which is the biggest transit of 2026?",
                "a": "Jupiter exalted in Cancer (Karka) — Jupiter entered Cancer on 2 June 2026, moves on to Leo on 31 October 2026, returns to Cancer on 25 January 2027 and leaves for Leo again on 26 June 2027 (Lahiri sidereal reckoning, Indian Standard Time). Jupiter reaches its exaltation sign only about once every 12 years. Exaltation makes Jupiter strong, but the classical Gochara table judges a transit by the house it falls in, counted from your Moon sign: it counts Jupiter as favourable in the 2nd, 5th, 7th, 9th and 11th houses and unfavourable in the other seven, so whether this transit helps you depends on your Moon sign.",
            },
            {
                "q": "How long is Saturn in Pisces?",
                "a": "Saturn entered Pisces on 29 March 2025 and moves into Aries on 3 June 2027 on the Lahiri (sidereal) reckoning. It then slips back into Pisces on 20 October 2027 on its retrograde path and re-enters Aries on 23 February 2028. While it is in Pisces, Sade Sati is active for Aquarius (Sade Sati setting phase, final 2.5 years), Pisces (peak phase), and Aries Moons (rising phase). All three groups feel Saturn's transit differently.",
            },
            {
                "q": "What happens to the Rahu-Ketu axis in late 2026?",
                "a": "The Rahu-Ketu axis shifts on 25 November 2026 — Rahu moves from Aquarius into Capricorn, and Ketu moves from Leo into Cancer. That is the true node, the convention this site's charts use; almanacs that use the mean node give 5 December 2026. This is a major karmic-axis reset. Anyone with Moon or Lagna in Capricorn (new Rahu placement), Cancer (new Ketu placement), Aquarius (departing Rahu), or Leo (departing Ketu) feels the shift most.",
            },
            {
                "q": "How do I know how these transits affect me specifically?",
                "a": "Two things matter: your Janma Rashi (Moon sign) and your Lagna (rising sign). Every article per-rashi guidance in this post uses Moon sign because that's the primary reference in Vedic astrology. Generate your free Kundli on Shubh Bhagya to know your exact Moon sign, then read that section for the year's outlook.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Gochar = current planetary transits over natal houses (as of the reading date)\n'
            '• 2026 major shifts: Saturn continues in Pisces (12th-related themes for many), Jupiter is in Cancer (exaltation) about 2 June–31 October 2026 and again 25 January–26 June 2027, in Leo in between\n'
            '• Rahu-Ketu axis: check current transit house from natal Moon for major karmic themes\n'
            '• Transit effects are amplified when a planet passes over natal position (return) or over natal 7th/10th/1st\n'
            "• Transits refine Dasha's broad timing — always read Dasha first, then transit\n"
            '• Jupiter transit over 7th house is a classical marriage-timing trigger; Saturn over 10th signals career restructuring'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="gochar-2027-planetary-transits",
        title="Gochar 2027: The Year's Major Planetary Transits and What They Mean for Your Moon Sign",
        summary="Jupiter enters Cancer on 25 January 2027, Saturn crosses from Pisces into Aries on 3 June, and Rahu and Ketu stay put all year. Every date is computed on the Lahiri sidereal reckoning, with a house-by-house reading for each Moon sign from the classical Gochara table.",
        seo_title="Gochar 2027: Jupiter, Saturn and Rahu Transits by Moon Sign",
        seo_description="Gochar 2027 dates on the Lahiri reckoning: Jupiter into Cancer 25 Jan, Saturn into Aries 3 Jun, Rahu-Ketu unchanged. Your Moon sign, house by house.",
        category="Concepts",
        hero_image="/static/learn/gochar-2027-planetary-transits/hero.svg",
        read_time="11 min",
        related=("gochar-2026-planetary-transits", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn", "rashifal-2027"),
        last_updated="2026-11",
        faqs=(
            {
                "q": "What are the major planetary transits in 2027?",
                "a": "Jupiter is in Leo until 25 January 2027, in Cancer from 25 January to 26 June, in Leo again from 26 June to 26 November and in Virgo from 26 November. Saturn moves from Pisces into Aries on 3 June 2027 and back into Pisces on 20 October. Rahu and Ketu stay in Capricorn and Cancer all year. All dates are on the Lahiri (sidereal) reckoning in Indian Standard Time, and a Panchang can differ by a day when an ingress falls near midnight.",
            },
            {
                "q": "When does Saturn enter Aries in 2027?",
                "a": "Saturn enters Aries on 3 June 2027, turns retrograde there on 9 August, slips back into Pisces on 20 October and turns direct in Pisces on 24 December. It re-enters Aries on 23 February 2028. Counted from the Moon, Sade Sati's rising phase begins for Taurus Moons on 3 June, Aries Moons are in the peak phase and Pisces Moons in the setting phase; Aquarius Moons leave Sade Sati on 3 June and return to it on 20 October.",
            },
            {
                "q": "Where is Jupiter in 2027?",
                "a": "Jupiter is in Leo until 25 January 2027 and in Cancer, its exaltation sign, from 25 January to 26 June. It turns direct in Cancer on 13 April, returns to Leo on 26 June and enters Virgo on 26 November. The classical Gochara table counts Jupiter as favourable in the 2nd, 5th, 7th, 9th and 11th houses from your Moon sign and unfavourable in the other seven, whatever Jupiter's own strength in that sign, so the same stretch can suit one Moon sign and not another.",
            },
            {
                "q": "Do Rahu and Ketu change sign in 2027?",
                "a": "No. Rahu entered Capricorn and Ketu entered Cancer on 25 November 2026 (true node, the convention this site's charts use; almanacs that use the mean node give 5 December 2026). The next change is Rahu into Sagittarius and Ketu into Gemini on 24 May 2028, so the axis stays where it is for the whole of 2027.",
            },
            {
                "q": "How do I know which transits affect my Moon sign?",
                "a": "Gochar is counted as a house from your Janma Rashi (Moon sign), not from your Lagna or Sun sign. Generate your free Kundli on Shubh Bhagya to find your Moon sign, then read that section for the house in which Saturn, Jupiter, Rahu and Ketu fall and the verdict the classical Gochara table gives for it. It is a first approximation, so weigh it with your dasha and natal chart.",
            },
        ),
    ),
    Article(
        # #1920: the sign-first, glanceable sibling of gochar-2027 for the "rashifal 2027" query. Static
        # HTML like its sibling; every cell is pinned to the ephemeris by tests/test_rashifal_2027_claims.py,
        # because no article-dates gate reads this file. The page is the twelve stories; the table and the
        # planet-by-planet readings (#1978) are on /rashifal/2027/planets since 2026-12-26. llm_summary stays empty: 0 tokens, out of the
        # natal prompt. Linked from sade-sati and gochar-2026 by the owner's 2026-12-21 ruling (#1979 item 2).
        # 2026-12-26 (owner): it is a Rashifal page, not a Learn article, so `path` puts it at /rashifal/2027.
        slug="rashifal-2027",
        path="/rashifal/2027",
        title="Rashifal 2027: the year ahead for each Moon sign",
        summary="What 2027 may bring for each of the twelve Moon signs: work, money, home and relationships, the dates when the year turns, and what to do. Read from where Saturn, Jupiter, Rahu and Ketu fall counted from your Moon, on the Lahiri sidereal reckoning.",
        seo_title="Rashifal 2027: Yearly Horoscope for All 12 Moon Signs",
        seo_description="Rashifal 2027 for all 12 rashis by Moon sign: work, money, home and relationships, the dates when your year turns, Sade Sati and what to do. Free to read.",
        category="Rashifal",
        hero_image="/static/learn/rashifal-2027/hero.svg",
        read_time="6 min",
        related=("gochar-2027-planetary-transits", "sade-sati", "guru-jupiter-in-vedic-astrology", "shani-saturn"),
        last_updated="2026-12",
        faqs=(
            {
                "q": "Which Moon signs are in Sade Sati in 2027?",
                "a": "Four Moon signs are in Sade Sati at some point in 2027: Aries, Pisces and Aquarius, and Taurus Moons from 3 June to 20 October. Aquarius Moons are outside it from 3 June to 20 October. It is counted from the Moon sign, not the Sun sign, and Saturn's moves on 3 June and 20 October are what change each sign's phase.",
            },
            {
                "q": "Which Moon sign am I?",
                "a": "Your Moon sign (Janma Rashi) is the sign the Moon occupied at your birth on the Lahiri sidereal reckoning. It is not your Sun sign: the Moon changes sign about every two and a quarter days, so it needs your birth date, time and place. Generate your free Kundli on Shubh Bhagya to see it, then pick that sign above.",
            },
            {
                "q": "Where are Rahu and Ketu in 2027?",
                "a": "Rahu is in Capricorn and Ketu in Cancer for all of 2027 (true node, the convention this site's charts use). Rahu entered Capricorn on 25 November 2026 and the next change is on 24 May 2028. Almanacs that use the mean node give 5 December 2026 for the entry.",
            },
        ),
    ),
    Article(
        slug="kundali-matching-ashtakoot-guna-milan",
        title="Kundali Matching: The 36-Guna Compatibility System Explained",
        summary="Before Indian marriages, families traditionally match Kundlis to check compatibility. The Ashtakoot Guna Milan system scores compatibility on 36 points across 8 factors. Here's what each of the 8 factors measures, what the total score really means, and why it's not the whole story.",
        seo_title="Kundali Matching Explained: The 36-Guna Ashtakoot System",
        seo_description="Vedic Kundli matching for marriage uses 36 Guna points across 8 factors. Here's what each factor measures, what the score means, and its real limits.",
        category="Concepts",
        hero_image="/static/learn/kundali-matching-ashtakoot-guna-milan/hero.svg",
        read_time="11 min",
        related=("manglik-dosh", "shukra-venus-in-vedic-astrology", "guru-jupiter-in-vedic-astrology", "chandra-moon-in-vedic-astrology"),
        faqs=(
            {
                "q": "What is Ashtakoot Guna Milan?",
                "a": "Ashtakoot (eight factors) Guna Milan (matching of gunas) is the classical Vedic system for checking marriage compatibility between two Kundlis. It scores compatibility on 8 factors totalling 36 points. A widely quoted rule of thumb is 18+ acceptable (Avara), 24+ good (Madhyam), 30+ excellent (Uttam). Those cut-offs are Bhagya's own reading of the 36-point total rather than something drawn from the classical texts we hold. Below 18 is commonly advised against — though modern practice weighs individual factors, especially Nadi, more than the raw total.",
            },
            {
                "q": "What are the 8 kootas that get matched?",
                "a": "The eight kootas each measure a different dimension of compatibility: Varna (1 pt — spiritual affinity), Vashya (2 — mutual influence), Tara (3 — health/destiny), Yoni (4 — sexual compatibility), Graha Maitri (5 — mental compatibility), Gana (6 — temperament), Bhakoot (7 — emotional / love / family), and Nadi (8 — genetic/health/progeny). Note: point weights aren't equal — Nadi carries the most weight for a reason.",
            },
            {
                "q": "Is a 36/36 score guaranteed happiness?",
                "a": "No. Guna Milan measures compatibility potential, not lived experience. Many high-scoring matches have complicated marriages because Guna Milan doesn't measure Manglik status, individual chart strength, Navamsa (D-9 marriage chart) compatibility, current dasha timing, or the two people's actual emotional intelligence. A 32/36 with individual chart problems is often harder than a 22/36 with clean individual charts.",
            },
            {
                "q": "What is Nadi Dosha and why does it matter?",
                "a": "Nadi is the 8-point factor and by classical rules the single most-weighted koota. If both partners have the same Nadi (Adi, Madhya, or Antya — derived from birth Nakshatra), Nadi Dosha is said to form, classically indicating risk to progeny (fertility issues, health of children). This is why many high-scoring matches get rejected — even a 30/36 overall score with Nadi Dosha is considered problematic. It is graded, not cancelled: when both partners share a Nakshatra and their Padas fall in different Nadis, the tradition calls it slight, and the score stays the same.",
            },
            {
                "q": "How can I get an accurate Kundli matching for my chart?",
                "a": "Use Shubh Bhagya's free Kundli matching tool at /matching. Enter both people's birth details and the tool computes all 8 kootas, the Manglik compatibility, and generates an AI-narrative interpretation of what the score actually means for the specific chart pair — not a generic 'compatible / not compatible' verdict.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 8 kootas (categories), 36 total gunas — measures compatibility between two birth Moons\n'
            '• Commonly quoted rule of thumb (our own bands): 18+ gunas = acceptable, 24+ = good, 30+ = excellent match\n'
            '• 8 kootas: Varna (spiritual), Vashya (attraction), Tara (health), Yoni (physical), Graha Maitri (mental), Gana (temperament), Bhakoot (family), Nadi (progeny)\n'
            '• Bhakoot Dosha has specific cancellations; Nadi Dosha (0/8 on Nadi) is graded, never cancelled — do NOT reject a match on these alone\n'
            '• Guna Milan is one factor — also check Manglik status, 7th house condition of both charts, D-9 Navamsha compatibility\n'
            '• A 32+ match with Manglik mismatch is a real concern; a 20 match with strong D-9 harmony often works'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="sun-mahadasha",
        title="Sun Mahadasha: 6 Years of Authority, Vitality, and Visibility",
        summary="Sun's Mahadasha is short (6 years) but intense. Career visibility rises, father / authority themes activate, and the mandate is to become someone. What each of the nine antardashas within Sun Maha tends to bring, and how to make the most of the period.",
        seo_description="Sun's Mahadasha is short (6 years) but intense. Career visibility rises, father and authority themes activate. What each of the nine antardashas brings.",
        category="Dasha",
        hero_image="/static/learn/sun-mahadasha/hero.svg",
        read_time="9 min",
        related=("vimshottari-dasha-explained", "surya-sun-in-vedic-astrology", "rahu-mahadasha-ketu-antardasha", "surya-sun-remedies"),
        faqs=(
            {
                "q": "How long is Sun Mahadasha and when does it typically arrive?",
                "a": "Sun Mahadasha is exactly 6 years — the shortest of the nine Mahadashas (Ketu and Mars are next at 7 years each; Venus is longest at 20). Its position in your life depends on which planet ruled your birth nakshatra. For many people it falls in their late 20s or early 30s — Vimshottari's order places Sun after Venus, so its arrival depends on where you started the cycle.",
            },
            {
                "q": "Is Sun Mahadasha a good time for marriage?",
                "a": "Sun isn't a marriage karaka — Venus (in male charts) and Jupiter (in female charts) are. Sun Mahadasha alone doesn't strongly indicate marriage. However, the Antardasha of Venus, Jupiter, or the 7th lord within Sun Maha can definitely trigger it. Marriage is most likely when the Antardasha lord has a marriage-relevant role in your chart, not from Sun itself.",
            },
            {
                "q": "What kind of career changes can Sun Mahadasha bring?",
                "a": "Sun rules career visibility, authority, and government. Sun Maha often coincides with promotions, leadership roles, professional recognition, or dealings with government / authority figures. If Sun is well-placed in your chart (own sign, exalted, in 10th), these tend to be positive career moves. If Sun is debilitated or afflicted, the same period can bring conflict with bosses, health issues around the heart, or father-related stress.",
            },
            {
                "q": "Which Antardasha within Sun Maha is usually the toughest?",
                "a": "Sun-Saturn Antardasha (typically 12-14 months, near the end of Sun Maha) is often the hardest — Sun and Saturn are classical enemies (father vs son archetype). It can bring authority conflicts, health issues (heart, eyes, bones), or a sense of being blocked by structural forces. Sun-Rahu can also be turbulent — Sun's steady light meeting Rahu's fog. That said, the actual experience depends entirely on how Sun and Saturn are placed in your specific chart.",
            },
            {
                "q": "What's the best way to use Sun Mahadasha well?",
                "a": "Sun rewards effort in visible, authoritative work. Take on leadership roles, build your professional reputation, mend the relationship with your father if it needs work, pay attention to heart and eye health, honour any government or civic duties. Avoid ego-driven overreach — Sun punishes arrogance more than any planet. Visit a temple or give to one (the Sun's classical good deed), offer water to the rising Sun on Sundays, and give the period the discipline it demands.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 6-year period ruled by Sun — shortest of the 9 Mahadashas\n'
            '• Themes: authority, visibility, father-figure influence, government dealings, career elevation, ego-tests\n'
            '• Well-placed Sun: recognition, promotion, government service opportunities, honour\n'
            '• Weak/afflicted Sun: conflict with authority, health of eyes/heart, father-related stress, ego problems\n'
            '• Peak-effect years: middle 2-3 years of the 6-year window\n'
            '• Antardashas within: Sun-Moon (public dealings), Sun-Mars (conflict/action), Sun-Rahu (sudden change)\n'
            '• Safe remedies: Aditya Hridaya Stotram, wheat/jaggery Sunday charity, temple visit'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="saturn-mahadasha",
        title="Saturn Mahadasha: 19 Years of Discipline, and How to Read Yours",
        summary="Saturn's Mahadasha lasts 19 years, after Jupiter and before Mercury. The three things in your chart that decide how it reads, the nine antardasha lengths, and what the Saturn-Rahu question turns on.",
        seo_description="Saturn Mahadasha lasts 19 years. How to read it by Saturn's strength, its houses and its placement, plus all nine antardasha lengths.",
        category="Dasha",
        hero_image="/static/learn/saturn-mahadasha/hero.svg",
        read_time="5 min",
        related=("vimshottari-dasha-explained", "shani-saturn", "saturn-remedies", "rahu-mahadasha-ketu-antardasha"),
        faqs=(
            {
                "q": "How long is Saturn Mahadasha and what comes after it?",
                "a": "Saturn Mahadasha lasts 19 years. In the Vimshottari order it follows Jupiter (16 years) and is followed by Mercury (17 years). The age at which it starts depends on your Moon's birth nakshatra, so the free Dasha calculator gives your own dates.",
            },
            {
                "q": "What does Saturn Mahadasha usually bring?",
                "a": "The classical reading is discipline, structure and hard work, with long-term gains, and sometimes loss or withdrawal. How it plays out depends on three things in your chart: Saturn's natal strength, the houses it rules, and the house it occupies.",
            },
            {
                "q": "Is Saturn Mahadasha with Rahu Antardasha the worst combination?",
                "a": "No classical rule used here ranks it as the worst. It depends on the same three factors, read for Saturn and for Rahu: natal strength, the houses ruled, and the house occupied. Your Kundli shows where each sits.",
            },
            {
                "q": "How long is each antardasha inside Saturn Mahadasha?",
                "a": "Each lasts (that planet's Mahadasha years x 19 x 12) / 120 months: Saturn 36.1, Mercury 32.3, Ketu 13.3, Venus 38.0, Sun 11.4, Moon 19.0, Mars 13.3, Rahu 34.2 and Jupiter 30.4. They add up to 228 months, which is 19 years.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 19-year period ruled by Saturn; follows Jupiter (16y), precedes Mercury (17y)\n'
            '• Classical reading: discipline, structure, hard work, long-term gains, sometimes loss or withdrawal\n'
            '• Read by three factors: Saturn natal strength, houses it rules, house it occupies\n'
            '• Antardasha is the trigger inside the Mahadasha backdrop; lengths sum to 228 months\n'
            '• Saturn-Rahu is not ranked worst; it depends on the three factors for each planet'
        ),
        qa_status="unaudited",
    ),
    Article(
        slug="sade-sati",
        title="Sade Sati: The 7.5-Year Saturn Lesson, Without the Fear",
        summary="Saturn's transit across your Janma Rashi over 7.5 years — the most-feared transit in Vedic astrology and the most misunderstood. The three phases, what each is read to teach, the remedies, and how this site reads the period.",
        # #685, written 2026-11-03: these two strings name the signs in Sade Sati AT THIS
        # MOMENT, so unlike the evergreen pair they replaced they have a shelf life. They
        # become FALSE when Saturn enters Aries on 2027-06-03 (sidereal/Lahiri, per FAQ #1
        # below and the template's "currently in Pisces" paragraph): from then Aries is the
        # peak, Pisces moves to setting and Aquarius drops out. Saturn then slips back into
        # Pisces ~2027-10-20 and re-enters Aries ~2028-02-23 (FAQ #1), so it flips again.
        # Whoever touches this page on or after 2027-06-03 must revisit both strings, FAQ #1
        # and the template's "currently in Pisces" paragraph together.
        # #2176: the template carries a "Sade Sati dates by Moon sign" table (12 signs x 4 dates,
        # static markup) computed with swisseph, Lahiri, IST AS OF 2026-12-24. Its oracle and the
        # AS_OF constant are in tests/test_learn_sade_sati_dates.py. Refresh together, on or
        # after 2027-06-03 (next to the note above) and at the latest after 2028-02-23, when the
        # Aquarius row ends: the table, the lead's "as of" date, AS_OF in the test, and the three
        # "under way" rows. Until then nothing in it is false; it only goes stale.
        # Phase names are position words (setting/peak/rising), never Arambha/Madhya/Uttara:
        # SOURCES.md:530 records those as UNSOURCED. Pinned by tests/test_learn_sade_sati_seo.py.
        seo_title="Sade Sati Now: Aquarius, Pisces and Aries Moon Signs",
        seo_description="Sade Sati now: Aquarius Moons are in the setting phase, Pisces the peak, Aries the rising phase. What each phase teaches, plus remedies.",
        category="Doshas",
        hero_image="/static/learn/sade-sati/hero.svg",
        read_time="8 min",
        # Owner ruling 2026-12-21 (#1979 item 2): the Rashifal 2027 hub's Sade Sati table
        # is linked from here now, in the yearly-forecast season.
        related=("rashifal-2027", "shani-saturn", "rahu-mahadasha-ketu-antardasha"),
        faqs=(
            {
                "q": "How do I know if I'm currently in Sade Sati?",
                "a": "Sade Sati is active when Saturn is in your Moon sign (Janma Rashi), or one rashi before, or one rashi after. Saturn is in Pisces (Meen) until around 3 June 2027 on the Lahiri (sidereal) reckoning, goes back into Pisces around 20 October 2027 on its retrograde path, and re-enters Aries around 23 February 2028 — so Aquarius, Pisces, and Aries Moons are currently in Sade Sati phases. Generate your free Kundli on Shubh Bhagya for the exact phase + dates.",
            },
            {
                "q": "What are the three phases of Sade Sati?",
                "a": "Arambha (Rising) — Saturn in 12th from Moon, ~2.5 years. Madhya (Peak) — Saturn in your Moon sign, ~2.5 years. Uttara (Setting) — Saturn in 2nd from Moon, ~2.5 years of integration. Each phase is read to teach different lessons.",
            },
            {
                "q": "Is Sade Sati always bad?",
                "a": "No. The classical tradition singles out one case: if Saturn is the lagna lord (Capricorn or Aquarius rising) or the yogakaraka (Taurus or Libra rising) in your chart, it is said to hardly trouble the person even during a Sade Sati. How willingly you accept Saturn's discipline matters too.",
            },
            {
                "q": "How many times does Sade Sati happen in a lifetime?",
                "a": "2 to 3 times. The first begins somewhere between birth and about age 23, depending on how far Saturn sits from your Moon sign when you are born — Saturn needs at most about 23 years to reach the sign before your Moon, so it cannot start later — and for some people it is already under way at birth. Saturn takes ~30 years to circle the zodiac, so each later one begins roughly 29-30 years after the previous.",
            },
            {
                "q": "What's the single best remedy for Sade Sati?",
                "a": "Daily Vishnu worship, especially on Saturdays — Vishnu (with Brahma) is Saturn's classical deity; a Vishnu mantra, or a hymn your own tradition keeps, is the daily practice. Combine with serving the elderly, donating to those who have less, and accepting the lessons Saturn is teaching — Saturn rewards willing students more than ritual compliance.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• 7.5-year Saturn transit through the 12th, 1st, and 2nd houses from natal Moon\n"
            "• Rising phase (~2.5y in 12th) → financial pressure, isolation, mental strain\n"
            "• Peak phase (~2.5y in 1st) → health, identity, self-doubt themes\n"
            "• Setting phase (~2.5y in 2nd) → family, speech, financial recovery themes\n"
            "• Not universally bad — forces maturity, discipline, long-term foundation\n"
            "• Safe remedies: Vishnu worship, serve elderly, donate sesame\n"
            "• Do NOT blame all life difficulty on Sade Sati — check Dasha + transit context first"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="kaal-sarp-dosh",
        title="Kaal Sarp Dosh: What It Really Is, What It Isn't, and Healthy Scepticism",
        summary="When all seven planets sit between Rahu and Ketu in your chart. What the books we hold say about it, the cancellation rules, and why this site checks it strictly and gives no removal-puja advice.",
        seo_description="All seven planets between Rahu and Ketu: what the books we hold say about Kaal Sarp Dosh, the cancellation rules, and scepticism about costly pujas.",
        category="Doshas",
        hero_image="/static/learn/kaal-sarp-dosh/hero.svg",
        read_time="8 min",
        related=("manglik-dosh", "rahu-mahadasha-ketu-antardasha"),
        faqs=(
            {
                "q": "Is Kaal Sarp Dosh in the classical Vedic texts?",
                "a": "We do not hold Brihat Parashara, Phaladeepika, Brihat Jataka, Saravali or Jataka Parijata, so we cannot say whether they name it. Rao's Lessons on Vedic Astrology, which we do hold, teaches Kala Sarpa as a yoga, calls it highly problematic, and says it usually works up to about age 40. We cite no source for any temple or ritual remedy sold around it, Trimbakeshwar included.",
            },
            {
                "q": "How is Kaal Sarp Dosh formed?",
                "a": "When all seven traditional planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) fall on one side of the Rahu-Ketu axis in your chart — none on the opposite side — Kaal Sarp Dosh is said to form. Full Kaal Sarp requires strict containment. Some modern astrologers also speak of 'partial' Kaal Sarp; no book we hold defines it and we do not diagnose it.",
            },
            {
                "q": "Are online Kaal Sarp checkers accurate?",
                "a": "It depends on the method. A checker that counts house numbers without Rahu's and Ketu's exact degrees can flag a chart that is not all on one side; ours uses the degree-precise rule. Shubh Bhagya's free Kundli uses degree-precise calculation.",
            },
            {
                "q": "What softening factors are repeated for Kaal Sarp?",
                "a": "No book we hold gives a Kaal Sarp cancellation list. Popular practice names a strong Lagna lord, Jupiter in a kendra or trine, and softening after age 40-45. Rao, whom we hold, says the pattern usually works to about age 40, and that other yogas may not function while it is present, so do not assume a Raja yoga cancels it.",
            },
            {
                "q": "Are expensive Kaal Sarp removal pujas necessary?",
                "a": "Our view is to be cautious: no book we hold prescribes an expensive removal rite. Get a degree-precise check first, then choose simple practice (Mahamrityunjaya mantra, worship of Durga and Ganesha, Saturday donations).",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Kaal Sarp = ALL 7 non-nodal planets between Rahu-Ketu axis (on one side)\n'
            '• 12 sub-types named by which house Rahu occupies (Ananta, Kulika, Vasuki, etc.)\n'
            '• Rao (Lessons, held) teaches Kala Sarpa as a yoga, calls it highly problematic, and says it usually works to about age 40; BPHS, Phaladeepika etc. are not held, so their silence is unverified\n'
            '• Modern astrologers report themes: obstacles despite effort, career struggles, ancestral karmic burden\n'
            '• Healthy scepticism recommended — do not accept an expensive puja on the strength of Kaal Sarp alone\n'
            '• Customs some people add (we cite no source that they affect it): Kaal Bhairava worship, Nag Panchami observance, ancestral tarpan'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="shani-saturn",
        title="Shani (Saturn): The Misunderstood Karmic Teacher",
        summary="The slowest-moving graha, the karmic taskmaster, the most-feared and most-essential planet in your chart. Why Saturn isn't the villain, what strong vs weak Saturn actually means, and the practical way of living that Saturn rewards.",
        seo_description="The slowest-moving graha — the most-feared and most-essential planet in your chart. Why Saturn isn't the villain, and what strong vs weak Saturn means.",
        category="Grahas",
        hero_image="/static/learn/shani-saturn/hero.svg",
        read_time="10 min",
        related=("sade-sati", "guru-jupiter-in-vedic-astrology", "the-9-grahas-overview"),
        faqs=(
            {
                "q": "Why is Saturn considered the most-feared planet?",
                "a": "Because Saturn delays gratification, demands discipline, and tests effort over decades. To a culture optimised for quick wins, Saturn feels punitive. This site reads Saturn as a teacher — the parent who says no when you want candy — and in our view the fear is out of proportion; that is our reading, not a classical claim.",
            },
            {
                "q": "What is Shasha Yoga?",
                "a": "One of the five Panch Mahapurush yogas. Shasha Yoga forms when Saturn is in its own sign (Capricorn or Aquarius) or exalted (Libra) AND in a kendra (1st/4th/7th/10th) from the Lagna or Moon. Result: significant career achievement, executive ability, public reputation, longevity. Many long-serving political and judicial figures have it.",
            },
            {
                "q": "What does &quot;strong Saturn&quot; mean?",
                "a": "Not &quot;lucky Saturn&quot; — it means Saturn behaves like Saturn well. Discipline, patience, structure, long-game wins. A strong Saturn person is usually a late bloomer whose bloom is durable. Strong placements: Saturn in own sign or exalted, in a kendra, aspected by Jupiter, or forming Shasha Yoga.",
            },
            {
                "q": "What's the best remedy for difficult Saturn?",
                "a": "Daily worship of Vishnu (Saturn's classical deity, with Brahma — a Vishnu mantra, or a hymn your own tradition keeps), plus serving elders, working harder rather than less, and accepting the lessons Saturn is teaching. Specifically NOT: blue sapphire without a proper chart reading, which can be destabilising if Saturn is poorly placed.",
            },
            {
                "q": "When does Saturn give its best results?",
                "a": "In your 40s and 50s. Saturn's gifts are slow-built and structural. Anything you try to force into your 20s and 30s, Saturn often dismantles. The right strategy with Saturn is to plan the long arc — pick fewer things, stay longer, build durability. The rewards arrive in midlife and last.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Karaka: discipline, longevity, service, career (esp. long-term), delays, sorrow, elderly, iron, poor/marginalized\n'
            '• Own signs: Capricorn, Aquarius. Exalted: Libra (deepest 20°). Debilitated: Aries (deepest 20°)\n'
            '• Mulatrikona: Aquarius 0-20°. Digbala in 7th house\n'
            '• Friends: Mercury, Venus. Enemies: Sun, Moon, Mars. Neutral: Jupiter\n'
            '• Slowest planet — ~29.5 years per orbit. Sade Sati = 7.5-year Saturn transit through 12th/1st/2nd from Moon\n'
            '• Sasha Yoga (Saturn in kendra in own/exalted sign) is one of the 5 Panch Mahapurush yogas — leadership of multitudes\n'
            '• Strong Saturn: longevity, discipline, methodical success, respect in old age\n'
            '• Safe remedies: Saturday service (physical labor, elderly help), Shani Beej mantra, sesame/iron Saturday charity, NEVER wear blue sapphire without full chart consultation'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="rahu-mahadasha-ketu-antardasha",
        title="Rahu Mahadasha + Ketu Antardasha: Surviving the Nodal Axis Flip",
        summary="The exact transition Reddit asks about: Rahu's 18-year outward hunger meeting Ketu's ~12-month inward release. What it feels like, why it hits so hard, how practitioners read it (the sources we hold do not describe this pairing), and how to make it through.",
        seo_description="Rahu's 18-year outward hunger meets Ketu's ~12-month inward release. How it feels and how to get through — our sources do not describe this pairing.",
        category="Dasha",
        hero_image="/static/learn/rahu-mahadasha-ketu-antardasha/hero.svg",
        read_time="9 min",
        related=("manglik-dosh",),
        faqs=(
            {
                "q": "How long does Ketu Antardasha inside Rahu Mahadasha last?",
                "a": "Precisely 1 year, 0 months, 18 days (~12.6 months). Rahu's Mahadasha is 18 years; Ketu's share inside it is calculated as (7 × 18) / 120 from the Vimshottari proportions.",
            },
            {
                "q": "What comes after Ketu Antardasha in Rahu Mahadasha?",
                "a": "Venus Antardasha — 3 years of significantly softer, more pleasure-oriented energy. Most people describe the Rahu–Ketu period as a dark tunnel and Rahu–Venus as the light at the end. If you're in the hard part, mark that date on your calendar.",
            },
            {
                "q": "Why is Rahu Mahadasha + Ketu Antardasha considered uniquely difficult?",
                "a": "Rahu and Ketu sit exactly 180 degrees apart in your chart — they oppose each other across the axis. When their energies overlap in time as well as space, internal contradiction maxes out. Part of you keeps chasing (Rahu); part of you is exhausted (Ketu). Both pull simultaneously and neither resolves.",
            },
            {
                "q": "If Ketu is in my 11th house with Saturn, what does this transition mean?",
                "a": "The 11th house rules gains, friendships, and ambition. Ketu in 11th means the very area you'd reach toward during Rahu Mahadasha is where you'll feel the dissolution — relationships go hollow, networks stop paying off, big ambitions deflate. Saturn alongside adds slow, grinding lessons. The combination teaches detachment from outcomes in social-economic life. Many with this placement end up doing meaningful work in service or quiet professions once the chasing stops.",
            },
            {
                "q": "What's the best remedy during Ketu Antardasha?",
                "a": "Beyond mantras and donations: practitioners often stress tyaga (willing renunciation) and say what you let go of during Ketu antardasha tends to be replaced by something steadier in the Venus antardasha that follows (a saying, not a promise or a sourced rule). Stop optimising for outcomes, reduce intake (news/social/ambition-feed), pick one anchor (one practice, one relationship, one piece of steady work), don't make permanent decisions in the worst weeks.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Nodal axis flip — Rahu Mahadasha's Ketu Antardasha is a ~1-year window (Ketu Antardasha in Rahu Mahadasha = 12 months and 18 days)\n"
            '• Difficulty (practice, not sourced for this pairing): Rahu wants to grasp, Ketu wants to release — internal tug-of-war\n'
            '• Common patterns: sudden loss of what Rahu had built, spiritual awakening, relationship endings, career detachment\n'
            '• Health themes (practice, not sourced): practitioners link Ketu periods with mysterious ailments, exhaustion and low immunity\n'
            '• Not universally bad — often initiates the deepest spiritual work of Rahu Mahadasha\n'
            '• Remedies: Ganesha is the deity the sources we hold pair with Ketu (Rahu is paired with Durga or Narasimha); Ketu Beej mantra and avoiding major life decisions are common practice, not sourced'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="manglik-dosh",
        title="Manglik Dosh: What It Really Means, How to Check, and Remedies",
        summary="A clear, honest guide to Manglik Dosh — what it actually is, the houses that cause it, the cancellation rules a plain house-count leaves out, and the remedies usually followed.",
        seo_title="Manglik Dosh: Is It Real? Cancellation Rules Most Skip",
        seo_description="Is Manglik Dosh real? Mars in five houses (the 1st optional), the cancellation rules online calculators ignore, and the remedies classical texts recommend.",
        category="Doshas",
        hero_image="/static/learn/manglik-dosh/hero.svg",
        read_time="7 min",
        related=(
            "mangal-mars-in-vedic-astrology",
            "kundali-matching-ashtakoot-guna-milan",
            "mars-remedies",
            "sade-sati",
        ),
        faqs=(
            {
                "q": "Is Manglik Dosh real, or is it just superstition?",
                "a": "It's a real concept in Vedic astrology — Mars in the 1st, 2nd, 4th, 7th, 8th, or 12th house, counted from Lagna, Moon, or Venus (the sources we work from list five and treat the 1st as an optional addition, which Shubh Bhagya counts), is how the rule is usually stated, though one of the sources we work from notes that it \"is not to be found in the standard astrological texts\". Whether its effects play out depends heavily on Mars's strength, conjunctions, and aspects in your specific chart. Whether a chart is flagged depends on which list of cancellation rules you follow, and the lists differ.",
            },
            {
                "q": "Does Cancer or Leo rising exclude me from Manglik?",
                "a": "Yes, on the commonly repeated rule. For Cancer Lagna Mars rules the 5th and 10th houses, and for Leo Lagna Mars rules the 4th and 9th — in both cases Mars becomes a Yogakaraka (owns both a trine and a kendra). The reasoning given is that a Yogakaraka cannot simultaneously be the source of a major dosha, so if you have Cancer or Leo rising, you are effectively excluded from Manglik diagnosis regardless of where Mars sits. Sources differ here: the modern textbook we checked does not state this exclusion in these terms.",
            },
            {
                "q": "Can a Manglik person marry a non-Manglik?",
                "a": "Yes — and the classical objection is narrower than it is usually made to sound. One held antidote list says the dosha is cancelled when both partners are Manglik, and it names no severity condition. Many retellings add that the two doshas should be of comparable strength, but we have not found that condition in a book we hold, so we set one and name it as ours: Shubh Bhagya grades Manglik low, moderate or high from the houses Mars occupies, counts equal or adjacent grades as comparable, and will not cancel a low against a high. That band is our convention, not scripture. Cancellation can also arrive by routes that need only your own chart — Mars in own sign or exalted, Jupiter aspecting or conjunct Mars, or the Cancer/Leo Lagna Yogakaraka exclusion. A proper Kundli matching analysis matters more than the simple Manglik label.",
            },
            {
                "q": "How can I check Manglik Dosh in my own chart?",
                "a": "Generate your free Janma Kundli on Shubh Bhagya — we flag Manglik Dosh along with the specific cancellation rules that apply, so you get the full picture, not just a yes/no. The panel colour shifts to green when the dosha is cancelled, so you know at a glance where you stand.",
            },
            {
                "q": "What are the most effective Manglik Dosh remedies?",
                "a": "Classical remedies focus on Mars pacification: fasting on Tuesdays, reciting the Mangal mantra or Hanuman Chalisa, donating toor daal or copper, wearing red coral (only after a chart consultation — never blindly). For marriage matching specifically, one held antidote list says the dosha is cancelled when both partners are Manglik; it names no severity condition. Comparable severity is Shubh Bhagya's own condition, not scripture: we treat equal or adjacent severity grades as comparable and do not cancel a low against a high.",
            },
            {
                "q": "Does Manglik Dosh weaken with age?",
                "a": "You will often see online that Manglik Dosh 'weakens after age 28' or 'dissolves after 36'. This is modern folk tradition, not classical scripture — we have found no classical source for it. It may resonate as folk wisdom (people do soften with age) but it should not be cited as classical authority.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Mars in the 1st, 2nd, 4th, 7th, 8th, or 12th house = Manglik — counted from ALL THREE of Lagna, Moon and Venus (any one frame qualifying is enough); the sources we work from list five and treat the 1st as an optional addition, which Shubh Bhagya counts\n"
            "• Classically linked to marriage delay or spouse conflict — NOT to marriage denial\n"
            "• Cancellations (any ONE cancels): Jupiter aspect on Mars, mutual-Manglik partnership where both partners are Manglik (one held antidote list; it names no severity condition), Mars in own/exalted sign, Cancer/Leo Ascendant exemption, Mars in same house from both charts\n"
            "• Comparable severity is Bhagya's own condition, not scripture — the one held antidote list names no severity condition; state it as ours: equal or adjacent grades on low/moderate/high are comparable and a low does NOT cancel a high\n"
            "• Popular Manglik readings routinely ignore cancellations — always check\n"
            "• 'Weakens after age 28' is folk tradition, NOT classical scripture (we found no classical source for it)\n"
            "• Effective status is per-chart: PRESENT / MITIGATED / CANCELLED"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    # ── Nakshatra series ─────────────────────────────────────────────────
    # 27 lunar mansions. Each page: archetype, deity, symbol, gana/nadi,
    # personality, career, relationships, and matching notes drawn from
    # vedic_reference.md §27. Ashwini is the template — the batch of the
    # remaining 26 follows.
    Article(
        slug="bharani-nakshatra",
        title="Bharani Nakshatra: The Bearer at the Threshold of Birth and Death",
        summary="Bharani is the second nakshatra — 13°20' to 26°40' of Aries. Ruled by Venus with Yama as its deity, its symbol is the yoni (womb). Bharani natives are the bearers — intense, sensual, unafraid of transformation.",
        seo_description="Bharani is the second nakshatra — 13°20' to 26°40' of Aries. Ruled by Venus with Yama as its deity, symbolised by the yoni (womb).",
        category="Nakshatras",
        hero_image="/static/learn/bharani-nakshatra/hero.svg",
        read_time="7 min",
        related=("ashwini-nakshatra", "shukra-venus-in-vedic-astrology", "kundali-matching-ashtakoot-guna-milan", "krittika-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Bharani nakshatra?",
                "a": "Your Moon needs to sit between 13°20' and 26°40' of Aries in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya — the planetary table shows your Janma Nakshatra under the Moon row, calculated with the Lahiri ayanamsa.",
            },
            {
                "q": "Why is Yama the deity of Bharani?",
                "a": "Yama is not the villain of Vedic myth — he is the first king of the dead and the first upholder of dharma. Bharani's yoni symbol represents the threshold where birth and death meet. Yama presides because the classical Vedic view is that to give birth is to accept eventual passing; the two are inseparable. Bharani natives carry this unflinching acceptance of hard truths.",
            },
            {
                "q": "What career suits Bharani nakshatra people?",
                "a": "Anything involving deep transformation: obstetrics and midwifery, gynecology, IVF, hospice and end-of-life care, psychology and therapy, funeral work, radical activism, law and criminal justice reform. Also arts that go deep — performance, sensual arts, fashion (Venus rulership). Bharani natives struggle with roles that require superficial engagement.",
            },
            {
                "q": "Is Bharani a good nakshatra for marriage?",
                "a": "Bharani is classified as Ugra (fierce) — not ideal for weddings by classical muhurta rules. For matching Bharani natives to partners: best matches are Manushya-gana partners with different Nadi (Uttara Phalguni is often cited as strong — same gana, different nadi). Same-nadi partners (Madhya-Madhya: Mrigashira, Pushya, Chitra, Anuradha, Dhanishta, Uttara Bhadrapada) lose 8 of 36 Ashtakoot points on Nadi Kuta.",
            },
            {
                "q": "What are Bharani's strengths and weaknesses?",
                "a": "Strengths: capacity to carry heavy responsibilities, strong moral compass, artistic and sensual depth, resilience through transformation, unshakeable when they know what's right. Weaknesses: rigidity when the moral compass tips into judgment, difficulty asking for help (the 'bearer' archetype makes it hard), intensity that can exhaust gentler partners.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 2nd of 27. Span: Aries 13°20'-26°40'. Lord: Venus\n"
            '• Symbol: yoni (womb). Deity: Yama (god of death and transition)\n'
            '• Nature: gatekeeper between birth and death, bearing burdens, moral intensity, creative fertility\n'
            '• Strong signature: hospice/palliative work, judiciary, creative arts requiring deep commitment, midwifery\n'
            '• Shadow: extremism, moral rigidity, self-imposed hardship, jealousy'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="krittika-nakshatra",
        title="Krittika Nakshatra: The Sacred Fire That Reveals",
        summary="Krittika is the third nakshatra — 26°40' Aries to 10°00' Taurus. Ruled by the Sun with Agni as its deity, symbolised by a razor or flame. Krittika natives are the truth-tellers — sharp, purifying, and unable to look away from what others avoid.",
        seo_description="Krittika is the third nakshatra — 26°40' Aries to 10°00' Taurus. Ruled by the Sun with Agni as its deity, symbolised by a razor or flame.",
        category="Nakshatras",
        hero_image="/static/learn/krittika-nakshatra/hero.svg",
        read_time="7 min",
        related=("ashwini-nakshatra", "bharani-nakshatra", "surya-sun-in-vedic-astrology", "pushya-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Krittika nakshatra?",
                "a": "Your Moon needs to sit between 26°40' Aries and 10°00' Taurus in the sidereal zodiac. Krittika straddles two signs, which is unusual. Generate your free Janma Kundli on Shubh Bhagya to see your exact Moon position and nakshatra.",
            },
            {
                "q": "Why is Krittika linked to the Pleiades?",
                "a": "Krittika is astronomically associated with the Pleiades cluster in Taurus — the seven visible stars. In classical myth, six Krittika mothers nursed the war-god Kartikeya, born of Agni's spark. Kartikeya's name literally means 'son of the Krittikas'. This is why Krittika natives carry the fierce-nurturer archetype: the mother who tells you the truth because she loves you.",
            },
            {
                "q": "What career suits Krittika nakshatra people?",
                "a": "Anything requiring sharp judgment: editing, quality control, critique, investigative journalism, teaching with high standards, military and law enforcement, surgery and precision medicine, priesthood (Agni's classical portfolio), cooking, metalwork. Krittika natives struggle in roles requiring flattery, superficial diplomacy, or looking the other way.",
            },
            {
                "q": "Are Krittika natives too blunt?",
                "a": "Often — yes, at least by conventional standards. The gift is that they're the person others trust to tell the truth. The shadow is that when the cutting edge turns inward it becomes perfectionism, and when it turns outward without care it becomes cruelty. Classical remedy: remember Agni's role is fire that reveals, not fire that destroys.",
            },
            {
                "q": "Which nakshatras match well with Krittika?",
                "a": "Best matches by Ashtakoot Guna Milan: Rakshasa-gana partners with different Nadi — Vishakha, Jyeshtha, Chitra work well on Gana Kuta. Manushya-gana partners are workable if the other kutas score high. Same-Antya-nadi pairs (Rohini, Ashlesha, Magha, Swati, Uttara Ashadha, Shravana, Revati) lose 8 Nadi Kuta points, which is a serious deduction.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 3rd of 27. Span: Aries 26°40' - Taurus 10°. Lord: Sun\n"
            '• Symbol: razor / flame. Deity: Agni (fire) and the Krittikas (Pleiades — six mothers of Kartikeya)\n'
            '• Nature: cutting through illusion, sharp discernment, purification through fire, exposure of truth\n'
            "• Strong signature: judge, critic, editor, surgeon, teacher who cuts through student's confusion\n"
            '• Shadow: harsh criticism, over-cutting, wounding with truth, jealousy'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="jupiter-remedies",
        title="Jupiter Remedies: Guru Blessings, Wisdom Practices, Yellow Sapphire Guide",
        summary="Jupiter (Guru / Brihaspati) is Vedic astrology's great blessing — karaka of wisdom, wealth, children, marriage, and dharma. His remedies are among the safest and most effective. This guide covers mantras, good deeds, deity worship, and guidance to consult a chart before any yellow sapphire.",
        seo_description="Jupiter (Guru / Brihaspati) remedies: mantras, good deeds, deity worship, and honest guidance on yellow sapphire without vendor manipulation.",
        category="Remedies",
        hero_image="/static/learn/jupiter-remedies/hero.svg",
        read_time="12 min",
        related=("saturn-remedies", "guru-jupiter-in-vedic-astrology", "gajakesari-yoga", "santan-prapti-children-in-kundli"),
        faqs=(
            {
                "q": "Is yellow sapphire safe to wear for anyone?",
                "a": "Not by default. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of Jupiter for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is which houses Jupiter rules from your Ascendant: he owns Sagittarius and Pisces, so he rules the 9th and 12th from Aries and the 1st and 4th from Sagittarius, for example. That is arithmetic, not a ruling on whether the stone suits you. Never wear a planet's gemstone during that planet's maraka dasha, and never buy an expensive Pukhraj without a chart consultation. Even after one, a 3-5 day test period is traditionally recommended before permanent wearing.",
            },
            {
                "q": "What is Jupiter's mantra?",
                "a": "The classical bija (seed) mantra is: Om Graam Greem Graum Sah Gurave Namah. Recite 108 times per session on a mala, aiming for daily practice on Thursdays especially. Tradition suggests 16,000 total recitations for a full remedial cycle. Best time: Thursday morning early. Best location: facing north-east (Jupiter's direction). For deeper practice, add the Guru Chalisa or Vishnu Sahasranama (Vishnu being Jupiter's ruling deity).",
            },
            {
                "q": "What are the safest Jupiter remedies for anyone?",
                "a": "Four practices anyone can do without chart consultation: (1) Daily Vishnu worship — a Vishnu mantra, or a hymn your own tradition keeps (Vishnu is Jupiter's ruling deity); (2) Weekly Thursday support of a child's education — sponsoring, tutoring, or reading to a child; (3) Weekly feeding of cows or donating to a gaushala; (4) Genuine respect for teachers you encounter. These four together, done consistently over a few months, produce measurable improvement in Jupiter-domain life themes.",
            },
            {
                "q": "How do Jupiter remedies help with marriage or children?",
                "a": "Jupiter is the karaka of husband for women and karaka of children for both parents. When these life events delay, Jupiter remedies specifically help. For women seeking marriage: Kanyadaan Vrata (participate in sponsoring the marriage of a girl in a poor family). For those seeking children: feeding children (own, siblings', charitable) generously on Thursdays. Donating school supplies. Special worship of Brihaspati during Guru Purnima (the annual festival of the guru).",
            },
            {
                "q": "How long before Jupiter remedies show results?",
                "a": "Jupiter's timeline is measured in months and years, not days. Consistent Thursday practice over a full lunar year (13 months) is a classical minimum. Faster results often mean the person was already close to alignment and just needed the trigger. Slower results usually indicate the karmic pattern is deeper — but genuine practice always creates change over time, just at Jupiter's pace not our impatient one.",
            },
            {
                "q": "Should I do expensive Guru puja packages?",
                "a": "Be cautious of a very large quote for a Jupiter puja package: we hold no source for what a fair price is, so ask what it covers. A simple havan with yellow flowers, ghee, and chick peas offered to Vishnu, mantras, the Chalisa, Vishnu worship and genuine wisdom-seeking are practice, not a held book, and none of them depends on buying a package. In our reading, remedies are devotional acts, not transactional payments.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Jupiter everyday practices: Thursday fasting (light meal only), Vishnu worship (a mantra, or a hymn your own tradition keeps), Guru Beej mantra 'Om Gram Greem Groum Sah Gurave Namah'\n"
            '• Charity: yellow lentils (chana dal), turmeric, yellow cloth, gold (to genuine teachers or dharmic causes) on Thursdays\n'
            '• Behavioural: honour teachers/elders, study a wisdom tradition, keep Bhagavad Gita or comparable text in home\n'
            '• Gemstone (Pukhraj / yellow sapphire): CLASSICAL Jupiter gem BUT never wear without full chart consultation — a debilitated/afflicted Jupiter reacts unpredictably\n'
            '• Safer alternatives: yellow topaz (Sunela) or citrine as substitute gems\n'
            '• Vishnu worship on Thursdays, especially in Vaishnava traditions'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="mercury-remedies",
        title="Mercury Remedies: Working with Budha's Intellect Through Vishnu Worship",
        summary="Mercury (Budha) is Vedic astrology's kumara — karaka of intellect, speech, commerce, and the youthful learning mind. Mercury remedies are among the gentlest in the tradition, grounded in respect for scholars, service to students, disciplined speech, and Vishnu worship. This guide covers mantras, good deeds, deity worship, and guidance to consult a chart before any emerald.",
        seo_title="Mercury Remedies: Vishnu Worship & Emerald Guide",
        seo_description="Classical Mercury (Budha) remedies — bija mantra, Vishnu worship, Wednesday practices, emerald safety per Ascendant. Honest, no vendor manipulation.",
        category="Remedies",
        hero_image="/static/learn/mercury-remedies/hero.svg",
        read_time="12 min",
        related=("saturn-remedies", "jupiter-remedies", "venus-remedies", "budha-mercury-in-vedic-astrology"),
        faqs=(
            {
                "q": "Is emerald safe to wear for anyone?",
                "a": "Not by default. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of Mercury for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is which houses Mercury rules from your Ascendant: he owns Gemini and Virgo, so he is the Ascendant lord for Gemini and Virgo Ascendants (the 1st and 4th from Gemini, the 10th and 1st from Virgo), and he rules, for example, the 3rd and 6th from Aries, the 2nd and 5th from Taurus and the 6th and 9th from Capricorn. That is arithmetic, not a ruling on whether emerald suits you, so have your chart read first. If genuine emerald of adequate carat weight is beyond budget, classical substitutes include green tourmaline, peridot, or aventurine.",
            },
            {
                "q": "What is Mercury's mantra?",
                "a": "The classical bija (seed) mantra is: Om Braam Breem Braum Sah Budhaya Namah. Recite 108 times per session on a mala, aiming for daily practice with Wednesdays as the anchor day. Classical tradition suggests 17,000 total recitations for a full remedial cycle. Best time: Wednesday morning at dawn. Best direction: east (Mercury's classical direction alongside Jupiter). Best location: in front of a Vishnu icon, or facing east. For deeper practice, add the Budha Chalisa or the Vishnu Sahasranama (Vishnu being Mercury's ruling deity).",
            },
            {
                "q": "Why is Vishnu worship considered a strong Mercury remedy?",
                "a": "Vishnu (Maha Vishnu) is Mercury's primary ruling deity in classical Vedic tradition. Classical teaching holds that the deity form is often more accessible than the abstract planet — so worshipping Vishnu directly is often more effective than reciting Mercury's own mantras. Practical practices: daily Vishnu worship with a Vishnu mantra, or a hymn your own tradition keeps (many recite the Vishnu Sahasranama, which is widely available in every major Indian language), offering tulsi leaves (Vishnu's beloved plant), worshipping Vishnu icons on Wednesdays, and observing Ekadashi (11th day of the lunar fortnight, Vishnu's day). This is also why Buddha worship helps — the Buddha is considered a Vishnu avatar in classical Vedic tradition.",
            },
            {
                "q": "What are the safest Mercury remedies for anyone?",
                "a": "Four practices anyone can do without chart consultation: (1) Weekly Vishnu worship — Vishnu is Mercury's ruling deity; a Vishnu mantra, or a hymn your own tradition keeps; (2) Weekly Wednesday support of a student's education — sponsoring books, tutoring, or funding a young girl's schooling; (3) Daily disciplined speech practice — reducing unnecessary talk, cultivating clarity and precision; (4) Daily writing or study practice — 10 minutes of journal writing or rigorous study of any subject. Mercury is honored by discipline of the tongue and precision of the mind, not by volume. These four together produce measurable improvement in Mercury-domain themes.",
            },
            {
                "q": "Why does modern life weaken Mercury so much?",
                "a": "Because Mercury governs the nervous system and the faculty of attention — both of which are being systematically overloaded by modern information environments. Every hour of scattered content-scrolling (social media, news, notifications) actively weakens the Mercury faculty by fragmenting attention and overloading the nervous system with low-quality stimulus. Classical Mercury remedies (mantra, study, disciplined speech) work more slowly than modern content-consumption undoes them. If you're doing Mercury remedies while also consuming 4+ hours of social media daily, the second is undoing the first faster than the first can build. Modern Mercury practice must include a deliberate information diet.",
            },
            {
                "q": "How do Mercury remedies help with communication difficulty or stammer?",
                "a": "Mercury is the karaka of speech and the physical organs of speech (throat, tongue). Chronic communication difficulty — stammer, verbal freeze under pressure, meandering speech — usually indicates weak or afflicted Mercury. Practices that specifically help: daily reading aloud practice (10-15 minutes of scripture, poetry, or serious prose, read slowly and clearly), daily writing practice by hand, weekly Saraswati or Vishnu worship, a Vishnu mantra, or a hymn your own tradition keeps, chanted slowly and aloud (combines speech-practice and mantra dimensions), and reduced consumption of low-quality speech (gossip media, argumentative content). Mercury absorbs what he is fed — feed him well and he strengthens.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Mercury everyday practices: Wednesday fasting or vegetarian diet, Vishnu worship (a mantra, or a hymn your own tradition keeps), Mercury Beej mantra 'Om Bram Breem Broum Sah Budhaya Namah'\n"
            '• Charity: green cloth, green lentils (moong dal), emerald-colored items, education-related donations on Wednesdays\n'
            '• Behavioural: teach a skill freely, help someone learn to read/write, honour communication tools (books, notebooks)\n'
            '• Gemstone (Emerald / Panna): NEVER without full chart consultation — combusted Mercury commonly problematic\n'
            '• Skin/nerve care important as Mercury governs these — meditation helps nervous system\n'
            "• Vishnu worship on Wednesdays; special connection to Vishnu's intellectual/wisdom aspect"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="venus-remedies",
        title="Venus Remedies: Working with Shukra's Grace Through Lakshmi Worship",
        summary="Venus (Shukra) is Vedic astrology's classical bhogakaraka — karaka of marriage, love, beauty, comfort, and the feminine principle. Venus remedies are among the gentlest in the tradition, grounded in respect for the feminine, aesthetic devotion, and Lakshmi worship. This guide covers mantras, good deeds, deity worship, and guidance to consult a chart before any diamond.",
        seo_title="Venus Remedies: Lakshmi Worship & Diamond Guide",
        seo_description="Classical Venus (Shukra) remedies — bija mantra, Lakshmi worship, Friday practices, diamond safety per Ascendant. Honest, no vendor manipulation.",
        category="Remedies",
        hero_image="/static/learn/venus-remedies/hero.svg",
        read_time="12 min",
        related=("saturn-remedies", "jupiter-remedies", "mars-remedies", "shukra-venus-in-vedic-astrology"),
        faqs=(
            {
                "q": "Is diamond safe to wear for anyone?",
                "a": "Not by default. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of Venus for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is which houses Venus rules from your Ascendant: he owns Taurus and Libra, so he is the Ascendant lord for Taurus and Libra Ascendants (the 1st and 6th from Taurus, the 8th and 1st from Libra), and he rules, for example, the 5th and 10th from Capricorn, the 4th and 9th from Aquarius and the 2nd and 7th from Aries. That is arithmetic, not a ruling on whether diamond suits you, so have your chart read first. If genuine diamond of adequate carat weight is beyond budget, classical alternatives include white sapphire, white zircon, or white topaz.",
            },
            {
                "q": "What is Venus's mantra?",
                "a": "The classical bija (seed) mantra is: Om Draam Dreem Draum Sah Shukraya Namah. Recite 108 times per session on a mala, aiming for daily practice with Fridays as the anchor day. Classical tradition suggests 20,000 total recitations for a full remedial cycle — the largest count among the seven planets, reflecting Venus's 20-year Mahadasha. Best time: Friday morning at dawn. Best direction: north (Venus's classical direction). For deeper practice, add the Shukra Chalisa, Lakshmi Ashtakam, or Sri Sukta.",
            },
            {
                "q": "Why is Lakshmi worship considered a strong Venus remedy?",
                "a": "Lakshmi is one of Venus's primary ruling deities in classical Vedic tradition. She represents Venus's ideal expression — abundance, grace, beauty, dharmic wealth, and the feminine principle in its most auspicious form. Classical tradition holds that Lakshmi worship pacifies Venus more effectively than direct Shukra worship because the deity form is more accessible than the abstract planet. Practical practices: daily Lakshmi Ashtakam recitation, weekly Sri Sukta on Fridays, offering white flowers and camphor to Lakshmi, extended Lakshmi puja during Diwali (her annual festival).",
            },
            {
                "q": "What are the safest Venus remedies for anyone?",
                "a": "Four practices anyone can do without chart consultation: (1) Weekly Sri Sukta recitation before a Sri Yantra — the universal safe Venus/Lakshmi practice, Friday mornings preferred; (2) Weekly Friday donation of white or silver items — rice, milk, sugar, camphor, jasmine, white cloth; (3) Deliberate cultivation of respect for the women in your life — actually listening, actually supporting, not performatively; (4) Daily aesthetic attention — genuinely noticing something beautiful each day. Venus is honored by the quality of attention, not the size of the offering. These four together produce measurable improvement in Venus-domain themes and none can backfire.",
            },
            {
                "q": "How do Venus remedies help with delayed marriage?",
                "a": "Venus is the karaka of the 7th house and specifically the karaka of the wife in a male's chart (Jupiter serves this role for a female — see our Jupiter remedies guide). When marriage delays despite the chart showing it is due, classical Venus remedies specifically help: Kanyadaan Vrata (participate in sponsoring the marriage of a girl in a poor family) is often the fastest marriage-timing remedy. Also: Friday worship of Parvati for women or Lakshmi for men, feeding young unmarried girls (kanya bhojan) on Fridays, and the Solah Somvar Vrat (16-Monday fast to Parvati) for unmarried women. The Katyayani mantra from Bhagavata Purana is the classical mantra of unmarried girls seeking a good husband.",
            },
            {
                "q": "Why does the classical tradition warn against Venus over-indulgence?",
                "a": "Because Venus is the karaka of enjoyment, and enjoyment can turn into grasping or excess if not held with discipline. Classical Vedic view: uncontrolled sensuality, over-consumption of luxury, and grasping for beautiful things actually weaken Venus's blessing rather than pleasing her. Genuine Venus wealth is what flows in and out with equanimity, enjoyed without clinging. This is the counter-intuitive teaching most modern content misses — the person Venus rewards is the one who has become worth loving, not the one who chants for love. Disciplined enjoyment within dharma is the classical rule.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Venus safe universal practices: Friday fasting (or vegetarian), Sri Lalita Sahasranama, Devi/Lakshmi worship, Venus Beej mantra 'Om Draam Dreem Draum Sah Shukraya Namah'\n"
            '• Charity: white cloth, white sweets, sugar/rice, cow ghee, cosmetics/perfume to needy women on Fridays\n'
            '• Behavioural: honour the feminine (mothers, sisters, daughters), avoid harming animals, cultivate beauty in surroundings\n'
            '• Gemstone (Diamond / Heera): NEVER without full chart consultation — very expensive and unpredictable if wrong\n'
            '• Safer alternatives: white sapphire (Safed Pukhraj) as substitute\n'
            "• Sri Yantra recitation is universally safe (Sri = Lakshmi = Venus's presiding energy)"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="mars-remedies",
        title="Mars Remedies: Working with Mangal's Energy Through Hanuman Worship",
        summary="Mars (Mangal / Kuja) is Vedic astrology's warrior — karaka of energy, courage, siblings, and the Manglik marriage pattern. Working with Mars requires channelling his energy, not suppressing it. This guide covers mantras (especially Hanuman practices), good deeds, deity worship, and red coral guidance without vendor manipulation.",
        seo_description="Mars (Mangal / Kuja) remedies: mantras (especially Hanuman practices), good deeds, deity worship, and red coral guidance without vendor manipulation.",
        category="Remedies",
        hero_image="/static/learn/mars-remedies/hero.svg",
        read_time="12 min",
        related=("saturn-remedies", "jupiter-remedies", "manglik-dosh", "mangal-mars-in-vedic-astrology"),
        faqs=(
            {
                "q": "Is red coral safe to wear for anyone?",
                "a": "Not by default. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of Mars for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is which houses Mars rules from your Ascendant: he owns Aries and Scorpio, so he rules the 1st and 8th from Aries and the 6th and 1st from Scorpio, and the sources we hold name him the Yogakaraka for Cancer and Leo Ascendants (the 10th and 5th from Cancer, the 4th and 9th from Leo). For every other Ascendant he rules two houses by counting signs, for example the 12th and 7th from Taurus. That is arithmetic or classification, not a ruling on whether red coral suits you. Never wear a planet's gemstone during that planet's maraka dasha, and if your Mars is already over-active (aggressive personality, chronic conflicts), you may need to calm Mars rather than strengthen it, in which case coral would be counterproductive. Have your chart read first.",
            },
            {
                "q": "Why is Hanuman worship considered the best Mars remedy?",
                "a": "Because Hanuman himself is the archetypal disciplined warrior — the embodiment of Mars energy channelled through devotion and service rather than ego. Classical tradition holds that Hanuman worship pacifies Mars more effectively than direct Mangal worship because Hanuman represents Mars in his ideal form. The most-used practices: daily Hanuman Chalisa (especially Tuesdays), visits to Hanuman temples with red flowers and ghee lamps, Sundarakanda recitation for deeper practice.",
            },
            {
                "q": "What is Mars's mantra?",
                "a": "The classical bija (seed) mantra is: Om Kraam Kreem Kraum Sah Bhaumaya Namah. Recite 108 times per session on a mala, aiming for daily practice on Tuesdays especially. Tradition suggests 7,000 total recitations for a full remedial cycle. Best time: Tuesday morning early. Best direction: south (Mars's direction). For deeper practice, add the Hanuman Chalisa or Mangal Chalisa.",
            },
            {
                "q": "What are the safest Mars remedies for anyone?",
                "a": "Four practices anyone can do without chart consultation: (1) Daily Hanuman Chalisa recitation — Hanuman is the first-listed of Mars's classical deities; (2) Regular vigorous exercise as spiritual discipline — Mars is honored by disciplined use of physical energy; (3) Blood donation every 3 months — direct Mars-domain service; (4) Practicing controlled anger in daily provocative situations — Mars's own teaching applied as practice. These four together produce measurable improvement in Mars-domain themes.",
            },
            {
                "q": "Do Mars remedies remove Manglik Dosh?",
                "a": "They mitigate the difficult expressions of Manglik, but don't literally remove the astrological pattern. First check whether your Manglik is genuine or cancelled — a chart flagged by a house-count may be cancelled under some lists (the lists differ; Cancer/Leo Ascendant, Mars in own sign or exalted and a Jupiter aspect are repeated online, not in the one antidote list we hold). See our Manglik Dosh article. If Manglik is genuinely present, the remedies usually followed are: weekly Hanuman Chalisa, matching with another Manglik partner (one held antidote list cancels the dosha when both carry it; the comparable-strength condition we apply on top is Shubh Bhagya's own, not scripture), Tuesday fasting, donating red items on Tuesdays. No book we hold prescribes expensive 'Mangal nivaran' packages.",
            },
            {
                "q": "Why does my Mars keep causing anger issues?",
                "a": "Mars is energy. When it's blocked (chart shows weak Mars) it produces frustration and outbursts. When it's over-active (chart shows very strong Mars) it produces aggression and control issues. The remedy differs by which pattern you have. Weak Mars → strengthen through exercise, discipline, service. Over-active Mars → calm through Hanuman devotion, controlled anger practice, avoiding provocation. Rather than trying to eliminate Mars (which is impossible), work with him — channel the energy into disciplined action rather than suppressing or exploding it.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Mars safe universal practices: Tuesday fasting, Hanuman Chalisa daily (esp. Tuesday), Mars Beej mantra 'Om Kraam Kreem Kroum Sah Bhaumaya Namah'\n"
            '• Charity: toor daal (the Mars grain), red cloth, jaggery, red-flowers to temples on Tuesdays\n'
            '• Behavioural: honour siblings (esp. brothers), donate blood, physical service to those in need\n'
            '• Gemstone (Red Coral / Moonga): CLASSICAL Mars gem BUT never without full chart consultation — Manglik or afflicted Mars can react badly\n'
            '• Mars deities: Hanuman, Rudra, Kartikeya (Muruga), Narasimha'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="saturn-remedies",
        title="Saturn Remedies: The Classical Vedic Approach to Working with Shani",
        summary="Saturn is Vedic astrology's most-feared planet and the most misunderstood. This guide walks through the genuine classical remedies from Rao's Ch. 34 — mantras, good deeds, deity worship, and the critical warnings about blue sapphire.",
        seo_description="Genuine classical Saturn remedies — mantras, good deeds, deity worship, and the critical warnings about blue sapphire — without the vendor manipulation.",
        category="Remedies",
        hero_image="/static/learn/saturn-remedies/hero.svg",
        read_time="13 min",
        related=("shani-saturn", "sade-sati", "career-not-progressing"),
        faqs=(
            {
                "q": "Should I wear blue sapphire for Saturn?",
                "a": "Only after a proper chart consultation. Blue sapphire is Saturn's classical gemstone AND the single most dangerous gemstone in Vedic astrology when worn incorrectly. Gemstones of functional malefics for your chart should be avoided, and telling which is which needs your Ascendant and the classification of Saturn for that Ascendant. The sources we hold give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is which houses Saturn rules from your Ascendant: he is the Yogakaraka for Taurus and Libra (a kendra and a trikona) and the Ascendant lord for Capricorn and Aquarius, and he rules the 10th and 11th from Aries, for example. That is arithmetic, not a ruling on whether blue sapphire suits you, so have your chart read first. Even after that, classical tradition recommends a 3-5 day test period first — remove immediately if dreams disturb, sleep breaks, or health dips.",
            },
            {
                "q": "What is the safest Saturn remedy that works for anyone?",
                "a": "Daily worship of Vishnu, Saturn's classical deity (with Brahma) — a Vishnu mantra, or a hymn your own tradition keeps, is the daily practice, at no cost. Other simple practices: (1) Weekly service to elderly relatives, (2) Sri Yantra worship, (3) Practicing patience deliberately in daily situations. None of these needs an expensive puja package.",
            },
            {
                "q": "What is Saturn's mantra?",
                "a": "The classical bija (seed) mantra is: Om Praam Preem Praum Sah Shanaishcharaya Namah. Recite 108 times per session, aiming for daily practice on Saturdays especially. Rao (§34.4) recommends 19,000 total recitations for a full remedial cycle (typically completed over 40+ days). Best time: Saturday morning or Saturday sunset. For full nama stotras like Shani Chalisa, devotion matters more than pronunciation precision.",
            },
            {
                "q": "Is Sade Sati really as bad as people say?",
                "a": "Sade Sati is Saturn's 7.5-year transit around your natal Moon sign. The reason the books we hold give for care is that the Moon signifies the mind, so Saturn in the signs around it can trouble the mind; Rao adds that Saturn as lagna lord or yogakaraka hardly troubles the person. This site reads the period as one of restructuring and testing, and suggests daily Vishnu worship, Saturday partial fasting (skip one meal), donations of mustard oil/black sesame/iron, service to elderly, avoiding major new commitments in the middle phase.",
            },
            {
                "q": "Are expensive Shani puja packages worth it?",
                "a": "Be cautious of a very large quote for a Shani nivaran puja package: we hold no source for what a fair price is, so ask what it covers. Mantras + Chalisa + Vishnu worship + service to elderly do not depend on buying a package. In our reading, remedies are devotional acts, not transactional payments, so they are not a way to 'pay to make the problem go away'.",
            },
            {
                "q": "Can Saturn remedies remove my career problems?",
                "a": "No — and this is the honest answer. Rao (§34.1) is emphatic: 'Remedial measures manipulate the exact details of a fated pattern, not the pattern itself.' If Saturn's placement in your chart indicates a difficult career phase during a Saturn period, remedies can soften how the difficulty expresses — but they cannot make the phase disappear entirely. What genuine remedies do: refine the expression, deepen your capacity, align you with what Saturn is teaching. People who work with Saturn's discipline (rather than trying to escape it) often find his lessons open doors that no shortcut could have opened.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Saturn safe universal practices: Saturday service (physical labor, help for elderly/poor), Shani Beej mantra 'Om Praam Preem Praum Sah Shanaishcharaya Namah', Dasharatha Krita Shani Stotram\n"
            '• Charity: sesame seeds, iron items, mustard oil, black cloth to needy laborers on Saturdays\n'
            '• Behavioural: honour elders, feed stray animals (esp. black dogs, crows), avoid harming ants\n'
            '• Gemstone (Blue Sapphire / Neelam): the MOST DANGEROUS gemstone when worn wrong — NEVER without full chart consultation. Wrong Neelam can cause dramatic negative effects within 24-48 hours\n'
            '• Safer alternatives: amethyst (Jamunia) or blue topaz as substitute\n'
            '• Saturn deities: Vishnu, Brahma\n'
            '• Peepal-tree Saturday oil lamp is a classical safe practice'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="marriage-delayed",
        title="Why Is My Marriage Delayed? 7 Chart Signals from Your Kundali",
        summary="Marriage delay is one of the most common Vedic astrology questions — and this guide tries to avoid fear-based framing. It walks the 7 chart signals (7th house, Venus/Jupiter, Manglik, current Dasha, Navamsha, Kundli matching, karmic dispositor).",
        seo_title="Why Is My Marriage Delayed? 7 Signals from Your Kundali",
        seo_description="Marriage delay, read classically: 7 chart signals — 7th house, Venus/Jupiter, Manglik, current Dasha, Navamsha, Kundli matching, dispositor.",
        category="Life Questions",
        hero_image="/static/learn/marriage-delayed/hero.svg",
        read_time="14 min",
        related=("manglik-dosh", "kundali-matching-ashtakoot-guna-milan", "shukra-venus-in-vedic-astrology"),
        faqs=(
            {
                "q": "How do I know if my chart shows marriage delay?",
                "a": "Check three primary signals: (1) Is your 7th house lord in a dusthana (6th, 8th, 12th house)? (2) Is Venus (for men) or Jupiter (for women) weak, combust, or aspected by Saturn/Rahu? (3) Is Mars in any of the 6 Manglik houses without a cancellation? If two or more signals apply, classical astrology suggests marriage typically comes later than culturally typical — often 30+. Generate your free Janma Kundli on Shubh Bhagya to check specific positions.",
            },
            {
                "q": "What is the most important house for marriage in Vedic astrology?",
                "a": "The 7th house (Kalatra Bhava) — spouse, marriage, partnerships. But marriage timing depends on the 7th lord's placement AND the current Dasha AND the strength of Venus (men) / Jupiter (women) AND the Navamsha (D-9) chart. No single signal decides marriage — the pattern of all signals together determines timing.",
            },
            {
                "q": "Does Manglik Dosh really block marriage?",
                "a": "Not automatically. Manglik Dosh is present when Mars is in the 1st, 2nd, 4th, 7th, 8th, or 12th house counted from Lagna, Moon, or Venus (the sources we work from list the 2nd, 4th, 7th, 8th and 12th and treat the 1st as an optional addition, which Shubh Bhagya counts) — but the lists differ. The antidote list we hold gives both partners Manglik, per-house sign exceptions, and Mars with Jupiter or the Moon. Repeated online, and not in it, are: Cancer or Leo Ascendant (Mars is Yogakaraka), Mars in own sign (Aries/Scorpio) or exalted (Capricorn), and Jupiter aspecting Mars. Mutual Manglik matching is in the held list (it cancels the dosha when both partners carry it and names no severity condition; comparable strength is Shubh Bhagya's own condition, not scripture). See our dedicated Manglik Dosh article for details. Manglik does not by itself mean unmarriageable; we have found no book we hold that says a person cannot marry.",
            },
            {
                "q": "How does the current Dasha affect marriage timing?",
                "a": "Marriage tends to happen during specific Vimshottari Dasha windows — usually when the Antardasha of your 2nd/7th/11th house lord runs, OR when Venus's or Jupiter's Antardasha comes up. Many 'delayed marriage' complaints turn out to be someone moving through a period ruled by a planet with no natural relationship to marriage themes. When that Dasha ends and a marriage-relevant planet takes over, the window opens. Check your Dasha panel on your Kundli to see your upcoming marriage windows.",
            },
            {
                "q": "Should I do expensive puja for marriage delay?",
                "a": "Be cautious of a very large quote for a 'marriage nivaran puja': we hold no source for what a fair price is, so ask what it covers. Simple practices people use (practice, not a held book) are Venus/Jupiter mantras, appropriate weekday fasting (Friday for Venus, Thursday for Jupiter), offering appropriate coloured flowers, worship of Shiva-Parvati as archetypal marriage. If Manglik-specific, matching with another Manglik partner is the remedy one held antidote list gives — not a puja; that list names no severity condition, and the comparable-strength condition we apply on top is Shubh Bhagya's own, not scripture. Gemstones should never be worn without proper chart consultation.",
            },
            {
                "q": "What is Navamsha (D-9) and why does it matter for marriage?",
                "a": "The Navamsha is a divisional chart derived from the birth chart — each 30° sign is divided into 9 parts of 3°20' each. Classical Vedic astrology considers the D-9 chart the primary reference for marriage — often more important than the D-1 (rasi chart) for marriage-specific questions. The D-9 Ascendant sign describes the spouse's fundamental character. Planets in the D-9 7th house describe marriage quality more accurately than planets in the D-1 7th. This is one of the most consistently emphasised classical rules for marriage assessment.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Marriage-delay indicators: Saturn or Rahu in 7th (or aspecting it), weak/afflicted 7th lord, retrograde 7th lord\n"
            "• Karaka afflictions: Venus (male chart) or Jupiter (female chart) combust or debilitated\n"
            "• D-9 Navamsha is the PRIMARY chart for marriage — often more decisive than D-1\n"
            "• Delay ≠ denial — Saturn-driven late marriages (mid-30s+) often prove more stable\n"
            "• Remedies focus on strengthening the marriage karaka (Venus for men, Jupiter for women), NOT 'removing' the yoga\n"
            "• Timing: activate in Venus / Jupiter / 7th-lord Dasha or Antardasha"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="financial-struggles",
        title="Why Do I Keep Losing Money? 7 Chart Signals for Financial Struggles",
        summary="If money keeps slipping through your hands, Vedic astrology has a specific framework for understanding why. Walks through 7 wealth-related chart signals — 2nd house, Jupiter, 11th house, classical Dhana Yogas, Daridra Yogas, current Dasha, Rahu-Ketu axis — with genuine remedies and honest patterns.",
        seo_title="Losing Money? 7 Chart Signals for Financial Struggles",
        seo_description="If money keeps slipping away: 7 wealth-related chart signals — 2nd house, Jupiter, 11th house, Dhana and Daridra Yogas, Dasha, Rahu-Ketu axis.",
        category="Life Questions",
        hero_image="/static/learn/financial-struggles/hero.svg",
        read_time="14 min",
        related=("guru-jupiter-in-vedic-astrology", "gajakesari-yoga", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Which house is most important for wealth in Vedic astrology?",
                "a": "Four houses together govern wealth: 2nd (liquid wealth, family resources), 5th (purva-punya and luck), 9th (fortune and blessing), 11th (gains and income beyond salary). These are the dhana sthanas. Wealth flows when their lords are strong and mutually connected. If your wealth-signature is weak in multiple of these houses, that's the classical pattern for financial struggle regardless of how hard you work.",
            },
            {
                "q": "What is Dhana Yoga and how do I know if I have it?",
                "a": "Dhana Yogas are classical combinations that produce wealth. Common ones: 2nd and 11th lords in mutual conjunction or exchange; 5th and 9th lords associated; Jupiter in the 2nd/5th/11th house; Jupiter aspecting your 2nd or 11th; Chandra-Mangala Yoga (Moon+Mars conjoined); Vipreet Raja Yoga (dusthana lords in dusthanas — the 'poverty to riches' arc). Generate your free Janma Kundli on Shubh Bhagya — the Yogas panel automatically flags common wealth yogas.",
            },
            {
                "q": "What is Daridra Yoga? Does it mean I will be poor?",
                "a": "No. Daridra Yoga does not mean poverty — it means wealth requires disproportionate effort and comes intermittently. Common Daridra patterns: 2nd or 11th lord in 6/8/12 house afflicted; Jupiter debilitated combined with weak 2nd lord; Kemadruma Yoga (isolated Moon); all dhana-sthana lords weak. Many people with Daridra Yoga build lives of adequacy through disciplined systematic work and mid-life success. Understanding the pattern helps you plan around it — prioritise steady income over speculation, build reserves during good periods.",
            },
            {
                "q": "How does my current Dasha affect my wealth?",
                "a": "Wealth accumulation is rarely uniform across a lifetime. Most people have specific 5-15 year windows when wealth accumulates unusually easily, and specific 5-15 year windows when it drains regardless of effort. Common wealth-favourable Dashas: Jupiter (16 years), Venus (20 years if well-placed), Mercury (17 years if Mercury is business-oriented). Common wealth-difficult Dashas: Saturn (19 years, though lessons often set up wealth in the following Mercury period), Rahu (18 years — unpredictable), Ketu (7 years).",
            },
            {
                "q": "Should I wear yellow sapphire for wealth?",
                "a": "Not without a proper chart consultation. Yellow sapphire is Jupiter's stone and CAN strengthen a well-placed Jupiter, but wearing it when Jupiter is a functional malefic in your chart (which depends on your Ascendant) can worsen the affliction. Yellow sapphire is generally safer than most other gems, but still requires classical analysis. Better free/safer alternatives: Sri Sukta recitation, worship of Lakshmi, Thursday fasting, feeding brahmins or the poor — no chart-consultation needed and no risk of worsening the pattern.",
            },
            {
                "q": "What are the genuine classical remedies for financial struggles?",
                "a": "The most reliable: (1) Sri Yantra worship — the classical universal wealth-generating practice, can be done by anyone. (2) For Jupiter strengthening: Sri Sukta, Guru mantra (Om Brihaspataye Namah), Thursday fasting, feeding brahmins. (3) For 2nd house strengthening: disciplined honest speech (2nd rules speech, honest speech produces wealth), generous feeding of family and guests. (4) For 11th house gains: serving elder siblings and mentors. (5) For Rahu-related unstable wealth: Rahu mantra, donating black gram (urad daal). Avoid: expensive 'Lakshmi puja packages', speculation without genuine analysis, treating astrological wealth Dashas as guaranteed outcomes.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7 chart signals for financial difficulty: weak 2nd house/lord, weak 11th house/lord, 2nd/11th lord in dusthana (6/8/12), afflicted Jupiter (wealth karaka), afflicted Venus (money-flow karaka), Sade Sati impact on 2nd, malefic transits to 11th\n'
            '• Dhana Yogas (wealth combinations) require multiple positive factors — check 2+5+9+11 house lords for connections\n'
            '• Daridra Yogas (poverty combinations): 2nd/11th lord in 6th/8th/12th\n'
            '• Not fate — signals difficulty, not permanent poverty. Chart interacts with effort + circumstance\n'
            '• Timing: financial pressure often coincides with Saturn/Rahu Mahadasha or Sade Sati\n'
            '• Remedy focus: strengthen Jupiter (Thursdays) + Venus (Fridays); charity to those with less; never gamble to solve'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="career-not-progressing",
        title="Why Your Career Is Not Progressing: 7 Chart Signals to Check in Your Kundali",
        summary="If you feel your career keeps stalling despite hard work, Vedic astrology has a specific framework for understanding why. This guide walks through the 7 chart signals — 10th house, Sun, Saturn, Dashas, 6th/8th houses, career yogas, Rahu-Ketu axis — with what each affliction means and what to do.",
        seo_title="Career Not Progressing? 7 Kundali Signals to Check",
        seo_description="Career stalling despite hard work? 7 Vedic chart signals — 10th house, Sun, Saturn, Dasha — decode what's blocking you and what to do about it.",
        category="Life Questions",
        hero_image="/static/learn/career-not-progressing/hero.svg",
        read_time="12 min",
        related=("shani-saturn", "sade-sati", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Can astrology really tell me why my career is stuck?",
                "a": "Vedic astrology describes patterns and tendencies, not fixed outcomes. What it can honestly do is identify specific chart signatures classically associated with career blockage — weak 10th house lord, afflicted Sun, current Saturn/malefic Dasha, dusthana placements — and help you understand which patterns apply to your specific chart. Two people with identical 'career stagnation' chart signals can end up in different places based on their choices. The chart tells you the terrain; you still have to walk it.",
            },
            {
                "q": "What is the most important house for career in Vedic astrology?",
                "a": "The 10th house (Karma Bhava) is the primary house of profession, status, and worldly achievement. When checking career, always start here. Check: which sign is on your 10th, which planet rules it (that's your 10th lord), where that planet sits, and whether it's afflicted. The 10th lord's placement is often the single most decisive career signal — a strong 10th lord in a good house typically produces smooth career growth; a 10th lord in a dusthana (6/8/12) often produces the classical 'grinding but not advancing' pattern.",
            },
            {
                "q": "Does Saturn always block career?",
                "a": "No — Saturn is the teacher of patience, not the villain online astrology makes him out to be. Saturn in the 10th house is commonly read as good for career in the long run — durable, structured, institutional careers that build over decades (a reading from practice; Saturn's directional strength, digbala, is in the 7th house, not the 10th). Saturn's 'blockages' usually correspond to the classical Vedic idea of karma phal: the work-fruit that comes when you've done enough foundation work. Saturn insists you do the unglamorous foundation before receiving the result. Those who skip steps find Saturn blocking them; those who do the work often find Saturn eventually opening doors.",
            },
            {
                "q": "How does the current Dasha affect my career?",
                "a": "This is where astrology becomes specific about timing. Career blockage that feels chronic is often tied to a specific Mahadasha or Antardasha that's due to end. Generate your free Janma Kundli on Shubh Bhagya and check the Dasha panel. If you're in a malefic-ruled period (Saturn, Mars, Rahu, Ketu, Sun) or a period ruled by a planet that governs your 6th, 8th, or 12th house, the career difficulty may lift when the period changes. Some Antardashas are simply hostile to career advancement; others are unusually generous.",
            },
            {
                "q": "Should I change careers if my chart shows blockage?",
                "a": "Not always — sometimes the answer is remedy (mantras, gemstones after consultation, patience through a dasha), sometimes it's waiting for a specific period to end, sometimes it's genuine redirection. If your Rahu is in the 10th house and you're in a very traditional career, or if your 10th lord is in the 12th (foreign) house and you've never left your home city, the chart may be pointing toward a genuine mismatch. But if your career-signature is strong and you're just in a rough Antardasha, staying the course through the period is often the right call.",
            },
            {
                "q": "What are the fastest classical remedies for career blockage?",
                "a": "Depends on which planet is afflicted. For weak Sun (career visibility): Aditya Hridayam mantra, Sunday fasting, arghya (water offering to Sun at dawn). For Saturn delays: Shani chalisa, Saturday oil-lamp, service to elderly/poor. For general 10th house strengthening: Vishnu Sahasranama, worship of your ishta devata, disciplined daily work as a spiritual practice. Never wear gemstones without a proper chart consultation — wrong stones can worsen the affliction. The most reliable remedy is often the simplest: doing genuinely good work in the classical Vedic spirit of nishkama karma (action without attachment to reward).",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7 chart signals for career stagnation: weak 10th lord, 10th lord in dusthana (6/8/12), afflicted Sun (visibility) or Saturn (structure), current Ketu/Saturn Mahadasha, malefic transits to 10th house, weak D-10 Dashamsa Ascendant\n'
            "• Timing: career growth often blocked during Saturn Mahadasha's early years, Sade Sati peak phase, Ketu Antardasha windows\n"
            '• The pattern often SHIFTS at Saturn return (~29-30) or during favorable Jupiter transit to 10th\n'
            '• 10th lord placement matters more than planets IN 10th — see 10th-lord-in-6th-house-career for specific dusthana pattern\n'
            '• Some blockages are alignment issues: chart shows technical/service career, person pursues creative/hype fields\n'
            '• Remedies: strengthen 10th lord, aligned service (donate skill to needy)'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="saturn-in-10th-house-career",
        title="Saturn in the 10th House: Career Effects, Timing, and Remedies",
        summary="Saturn in the 10th house is one of the most misread placements in Vedic astrology. It is not his digbala house (the sources we hold give Saturn that strength in the 7th), and practitioners commonly read the pattern as delay-then-elevation, not blockage. Here is what Saturn-in-10 actually does, when it manifests, and how to work with it.",
        seo_title="Saturn in 10th House: Career Effects & Remedies",
        seo_description="Saturn in the 10th house — the delay-then-elevation career pattern. Effects, sign variations, Dasha timing, and classical remedies, explained honestly.",
        category="Life Questions",
        hero_image="/static/learn/saturn-in-10th-house-career/hero.svg",
        read_time="11 min",
        last_updated="2026-07",
        related=("career-not-progressing", "saturn-remedies", "sade-sati", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "Is Saturn in the 10th house good or bad for career?",
                "a": "Practitioners commonly read Saturn in the 10th house as a strong long-run career placement. It is not Saturn's digbala house, though: the sources we hold give Saturn his directional strength in the 7th, and the 10th to the Sun and Mars. The commonly described pattern is delay-then-elevation, not smooth early success. The waiting years (roughly ages 22–35) often feel harder than peers'; the elevation phase (roughly ages 36–56) tends to be where Saturn-10 careers peak. Whether the pattern manifests as growth or as chronic frustration depends on Saturn's sign, aspects, the 10th lord's condition, and the current Dasha. Generate your free Janma Kundli on Shubh Bhagya to see the exact configuration.",
            },
            {
                "q": "Does Saturn in the 10th house always give a government job?",
                "a": "Government service is one of the classical career signatures for Saturn in the 10th, but it is not the only one. Saturn rules structure, longevity, service, and institutional endurance — that shows up as government, judiciary, law, engineering, infrastructure, agriculture, elderly care, manufacturing, and long-tenure roles in private companies (operations, compliance, risk, quality). The through-line is: institutions that reward tenure and thoroughness. Hype-driven or youth-oriented fields tend to fight the placement.",
            },
            {
                "q": "At what age does Saturn in the 10th house give career results?",
                "a": "The classical pattern peaks in the second half of life — typically ages 36–56, after the first Saturn return around age 29–30. The delay is genuine: recognition often lags contribution by several years. Timing is also shaped by when Saturn's own Mahadasha or Antardasha activates in your Vimshottari sequence, which depends on your birth nakshatra. Some Saturn-10 natives peak in their thirties because Saturn's Dasha lands there; others peak in their fifties for the same reason.",
            },
            {
                "q": "Can the effects of Saturn in the 10th house be cancelled?",
                "a": "Not cancelled, but significantly moderated. Jupiter's aspect on Saturn or on the 10th house is the classical rescuer — it softens the harshness and adds ethical authority. A strong Sun elsewhere in the chart complements Saturn-10 (Sun provides visibility, Saturn provides structure). A well-placed 10th lord amplifies the good side. Debilitated Saturn in Aries may have its debility cancelled (Neechabhanga): the one condition we can state from the sources we hold is the navamsha test, so check whether Saturn is exalted in the D-9 chart; the fuller set of conditions is a matter for a chart reading. Full cancellation is a marketing claim, not a classical concept.",
            },
            {
                "q": "What careers suit Saturn in the 10th house natives?",
                "a": "Government service and civil administration, judiciary and law, engineering and infrastructure (roads, bridges, dams, mining), agriculture and land-based work, elderly care and geriatric medicine, manufacturing and industrial trade, long-form scholarship and archival research, and load-bearing corporate functions like operations, compliance, quality, and risk. The unifying theme is: structured domains where seniority and thoroughness are the actual currency, and where tenure compounds into authority.",
            },
            {
                "q": "How do I strengthen Saturn for career growth?",
                "a": "Safe universal practices (no chart consultation needed): Saturday service (physical labor, help for elderly and poor), donating black sesame, iron, or mustard oil on Saturdays, chanting the Shani Beej mantra Om Praam Preem Praum Sah Shanaishcharaya Namah as a slow long-term practice, reciting Dasharatha Krita Shani Stotram on Saturdays, and lighting a mustard-oil lamp under a peepal tree on Saturday evening. Avoid: expensive Shani nivaran puja packages, and never wear blue sapphire without proper chart consultation — it is the single most dangerous gemstone when worn incorrectly. See our full Saturn remedies guide for details.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Saturn in 10th = NOT his digbala house (Saturn's directional strength is in the 7th); commonly read as delay-then-elevation, a reading from practice rather than a classical rule\n"
            "• Delay-then-elevation pattern:\n"
            "    - Slow early career (~ages 22-35): hard work, under-recognition\n"
            "    - Turning point at Saturn return (~29-30)\n"
            "    - Elevation phase (~36-56): institutional respect that often outlasts peers'\n"
            "• Best-fit careers: government, judiciary, law, engineering, agriculture, elderly care, long-tenure private roles\n"
            "• Fights hype-driven, youth-focused, or short-cycle careers\n"
            "• Safe remedies: Saturday service, sesame/iron/mustard-oil charity, Shani Beej mantra\n"
            "• NEVER wear blue sapphire (Neelam) without full chart consultation — most dangerous gemstone if worn wrong"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="career-during-sade-sati",
        title="Career During Sade Sati: The 7.5-Year Career Reckoning",
        summary="Sade Sati is often felt at work first. The Arambha, Madhya, and Uttara phases each have a specific career arc — quiet restructuring, forced pivots or breakthroughs, and slow rebuild. Here is what actually happens in each phase, when to change jobs, why some people get promoted, and what to do if you have just been laid off mid-transit.",
        seo_title="Career During Sade Sati: What to Expect & Do",
        seo_description="Sade Sati career effects across the 3 phases — job loss, promotions, when to change jobs, what to do if laid off. Honest practical guidance, no fear.",
        category="Life Questions",
        hero_image="/static/learn/career-during-sade-sati/hero.svg",
        read_time="11 min",
        last_updated="2026-07",
        related=("sade-sati", "saturn-remedies", "career-not-progressing", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "Does Sade Sati always cause job loss?",
                "a": "No. Job loss is a common Sade Sati outcome, especially in the Madhya (peak) phase, but it is far from universal. The classical source singles out one case: if Saturn is the lagna lord (Capricorn or Aquarius rising) or the yogakaraka (Taurus or Libra rising) for your ascendant, it is said to hardly trouble the person even during a Sade Sati, and many people in that position experience it as a period of career elevation rather than loss. Beyond that, practitioners commonly describe people already working in Saturn-associated fields (government, judiciary, engineering, infrastructure, elderly care, agriculture, long-form scholarship) as seeing their biggest promotion of the decade during Sade Sati — common practice, not a classical rule. The actual outcome depends on how Saturn sits in your chart, current Dasha, industry, and how willingly the person engages the transit. Generate your free Kundli on Shubh Bhagya to see your natal Saturn's condition.",
            },
            {
                "q": "Is it OK to change jobs during Sade Sati?",
                "a": "Yes, with timing. This site's practical guidance (not a classical rule — the classical source gives only the three 2.5-year signs, no sub-windows) is to avoid major voluntary moves in the first year of Madhya (peak), since decisions taken in that window often look wrong within twelve months. The safer sub-windows are late Madhya (the final 12–15 months of the peak phase, when Saturn has done most of its subtracting) and Uttara (the rebuild phase). If a change is forced on you by circumstances rather than chosen, treat it as data — take it thoughtfully, do not panic-search, and be willing to accept short contract work while a longer offer matures. Saturn punishes haste more than he punishes patience.",
            },
            {
                "q": "Can I get a promotion during Sade Sati?",
                "a": "Yes — and for certain chart configurations it is unusually likely. The one case the classical source names is Saturn as lagna lord (Capricorn or Aquarius rising) or yogakaraka (Taurus or Libra rising): it is said to hardly trouble the person even during a Sade Sati. Beyond that, practitioners commonly describe seniors and people in Saturn-associated careers receiving significant institutional recognition during the 7.5-year transit — common practice, not a classical rule. The site's own reading is that Saturn rewards patient, structural, long-tenure work, exactly what senior professionals are usually doing. In this site's reading, promotions tend to come in late Madhya or Uttara rather than Arambha, and they usually reward years of previous groundwork rather than sudden brilliance.",
            },
            {
                "q": "Should I start a business during Sade Sati?",
                "a": "Not usually optimal, but not forbidden. This site's practical caution (not a classical rule) against major long-cycle commitments — a new company, significant debt, a co-founder relationship binding you for a decade — applies particularly to the first year of Madhya. Businesses started in that window survive but disproportionately struggle in years three to five. If you must start a business during Sade Sati, the safer sub-windows are Arambha (planning and quiet incorporation) and late Madhya to Uttara (launch phase, when the ground is more stable). And avoid the founder-with-partner setup unless the partner has been tested through a full year of Madhya first.",
            },
            {
                "q": "Which phase of Sade Sati is worst for career?",
                "a": "Madhya (Peak), the middle 2.5 years when Saturn transits directly on the natal Moon, is described in practice as the most consequential window for career. This is when forced pivots, layoffs, business restructuring, and health-driven role changes cluster. Arambha (Rising) is quieter — more the sense of losing an internal sponsor, invisible support drying up, isolation from the inner circle at work. Uttara (Setting) is the rebuild — quieter career, family and career negotiating, savings discipline forced, but the acute pressure of Madhya has passed. That ordering is practice, not a rule from a book we hold.",
            },
            {
                "q": "What remedies help career during Sade Sati?",
                "a": "Universal Saturn practices apply, with a career emphasis. Worship Vishnu daily (especially on Saturdays) — Vishnu, with Brahma, is Saturn's classical deity. Serve elders in your professional environment (Saturn rules seniority; being genuinely useful to older colleagues is direct Saturn karma). Work harder, not less — Saturn rewards effort, not escapism. Donate on Saturdays (black sesame, mustard oil, dark cloth, iron, footwear for the elderly poor). Be cautious of a very large quote for a Shani nivaran puja package; we hold no source for what a fair price is. And never wear blue sapphire without a proper chart consultation — it is Saturn's most powerful gem and, when wrong for the chart, the fastest way to destabilise a difficult transit further.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• Sade Sati's 7.5 years typically forces career restructuring — job change, responsibility increase, or exit\n"
            '• Rising phase (12th from Moon): financial pressure, work-doubt, quiet exit planning\n'
            '• Peak phase (1st from Moon): major visible restructuring — promotion, demotion, or full career change\n'
            '• Setting phase (2nd from Moon): rebuilding on new foundation, family-financial adjustment\n'
            '• Sade Sati during Saturn Mahadasha (compound Saturn) = deepest restructuring\n'
            '• Sade Sati during Jupiter/Venus Mahadasha = softer, mentor/opportunity support arrives\n'
            '• Best-fit career strategies: choose depth over breadth, longer-tenure roles, service-oriented pivots\n'
            '• Worst-fit: high-hype speculative moves, gambling on quick wins — Saturn punishes shortcuts'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="debilitated-sun-career",
        title="Debilitated Sun in Your Kundli: Why Authority Feels Off and How to Fix It",
        summary="Sun debilitated in Libra is one of the most common 'why do I struggle with authority' chart signatures. It does not remove capability — it reshapes leadership into negotiation-forward, coalition-holding, advisory forms. Here is what the placement actually does, the Neecha Bhanga cancellations most explanations miss, which careers suit debilitated Sun natives, and the remedies split into what the classical sources we hold give and what is common practice.",
        seo_title="Debilitated Sun: Why Authority at Work Feels Borrowed",
        seo_description="Why authority feels borrowed, not owned, with Sun debilitated in Libra. The career pattern, Neecha Bhanga cancellation rules, fitting careers, honest remedies.",
        category="Life Questions",
        hero_image="/static/learn/debilitated-sun-career/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("surya-sun-in-vedic-astrology", "sun-mahadasha", "career-not-progressing"),
        faqs=(
            {
                "q": "In which sign is the Sun debilitated?",
                "a": "The Sun is debilitated in Libra (Tula), most deeply at 10° Libra, and exalted in Aries (Mesha) at 10°. Libra is ruled by Venus; the Sun's own sign is Leo.",
            },
            {
                "q": "Is a debilitated Sun always bad?",
                "a": "No. Debilitated Sun (Sun in Libra) reshapes how authority operates in your life — from commanded to negotiated — but it does not remove capability. Many highly successful leaders across history and industry carry this placement, especially in fields where diplomatic authority matters more than dominant authority: judiciary, mediation, senior advisory, coalition politics, academic leadership. When Neecha Bhanga (debilitation cancellation) applies, the debilitation is treated as removed. The actual outcome depends on whether cancellation conditions are present, which house Sun sits in, and how well the career direction is matched to the placement.",
            },
            {
                "q": "What is Neecha Bhanga for Sun?",
                "a": "Neecha Bhanga is classical Vedic cancellation of a planet's debilitation, and when it applies the debilitation is treated as removed. The one condition we can state from the sources we hold is the navamsha test: a planet debilitated in the D-1 chart but exalted in the D-9 has its debilitation cancelled, so for Sun in Libra, check whether the Sun is exalted in the navamsha (D-9) chart. The fuller set of cancellation conditions is a matter for a chart reading, not a checklist we can give here. Where the navamsha condition is present, the placement may read as strength rather than weakness. Generate your free Kundli on Shubh Bhagya to see your D-9 chart.",
            },
            {
                "q": "Which careers suit debilitated Sun natives?",
                "a": "Careers where authority is earned through respect rather than commanded through position. The strongest fits: mediation and arbitration, judiciary and law, senior advisory and consulting, diplomacy and international relations, academic leadership (dean and department head roles), partnership-based professional services, collaborative arts (especially music and directing), and coalition politics. Careers that fight the placement: hard-charging sales, aggressive founder roles requiring unwavering conviction, competitive solo politics, and any role that requires you to dominate a room by presence alone. Debilitated Sun natives can absolutely succeed in tough-authority fields, but the placement works with them in negotiation-forward fields and often against them in dominance-forward fields.",
            },
            {
                "q": "How to strengthen a debilitated Sun?",
                "a": "Sourced in one modern textbook's planet-by-planet remedy tables, as our remedies reference records them: donate wheat, particularly on the Sun's weekday; visit a temple, donate money to it, or help with its administration (the Sun's good deed); and chant the Sun beej mantra Om Hraam Hreem Hraum Sah Suryaya Namah, for which the tables give a count of 6,000 repetitions. The Aditya Hridayam is named there as a Sun stotra to learn from a competent teacher. Common practice, not in those sources: offer arghya (water offering) to the rising Sun at dawn; honour the father and elders in your life (Sun is the karaka of the father; our own suggestion, not in those tables); recite the Aditya Hridayam on Sundays, 12 or 108 times; donate jaggery, red cloth, or copper vessels; and fast on Sundays. The sources we hold give fasting on the weekday ruled by the rajyapada lord (the 10th house pattern) for career troubles, not a Sunday fast for a weak Sun. Never wear a ruby or Sun-related gemstone without a proper chart consultation — for a functional malefic Sun, ruby can amplify difficulty rather than help. Pattern-alignment remedies (matching career to placement) matter more than physical remedies.",
            },
            {
                "q": "Does Sun in Libra mean no government job?",
                "a": "No, this is a common misreading. Sun rules government and authority, so weak Sun sometimes reduces natural pull toward pure command-and-control government roles, but the placement can succeed excellently in government contexts that reward negotiation and judgement — judiciary, senior civil service in policy and diplomatic roles, arbitral bodies, election commissions, coalition ministerial roles. What often does not fit: hard-charging populist political roles requiring dominant personal branding. What often does fit: institutional government roles where longevity, fairness, and judgement compound into respected authority.",
            },
            {
                "q": "Can debilitated Sun give success?",
                "a": "Yes, and often significant success — but the arc is typically late-blooming rather than early-flashy. The common pattern: early career of over-performance without proportionate recognition, mid-career forced elevation into a leadership role the person did not overtly seek, and late-career unexpected authority earned through years of quiet respect. The people who suffer most with this placement are those who fight it — trying to force themselves into dominance-forward careers that punish the diplomatic instinct. Those who work with the placement often produce the most respected version of leadership in their field.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Debilitated Sun = Sun in Libra (deepest 10°). Reshapes authority expression, does NOT remove capability\n'
            '• Career pattern: over-perform without recognition early → forced-into-leadership mid → respected-authority late\n'
            '• Best-fit careers: negotiation-forward (judiciary, arbitration, advisory, diplomacy, consulting, academia)\n'
            '• Fights: dominance-forward (aggressive sales, competitive politics, alpha-founder roles)\n'
            '• Neechabhanga (cancellation): the one condition we can state is Sun exalted in D-9; the fuller set is for a chart reading\n'
            '• When cancelled, the placement can read as strength rather than weakness\n'
            '• Debilitation weakens the Sun, but the 10th is the Sun\'s digbala house; the sources do not say which prevails\n'
            '• Remedies, sourced: wheat, temple good deed, Sun bija mantra (6,000 count), honour father. Common practice, not in the sources: arghya, jaggery/red cloth/copper, Sunday fast'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="jupiter-in-10th-house-career",
        title="Jupiter in the 10th House: Career, Hamsa Yoga, and the Dharmic Path",
        summary="Jupiter in the 10th house is a natural karaka in the karma house — wisdom applied to profession. When Jupiter sits here in Cancer, Sagittarius, or Pisces, he forms Hamsa Yoga — one of the five Panch Mahapurush yogas — which the sources we hold list with wisdom, respect, dharma, and scholarly fame. Practitioners read a debilitated or afflicted Jupiter here as a slower road; that is a reading, not a rule the texts state. This guide covers the Hamsa Yoga configuration, the debilitated pattern, per-ascendant variations, the career fields Jupiter actually supports, and honestly what this placement does NOT automatically produce.",
        seo_title="Jupiter in 10th House: Hamsa Yoga or a Stalled Career?",
        seo_description="Does Jupiter in the 10th house mean wealth and fame? Not automatically. When it forms Hamsa Yoga, when it stalls, and what it does not guarantee.",
        category="Life Questions",
        hero_image="/static/learn/jupiter-in-10th-house-career/hero.svg",
        read_time="11 min",
        last_updated="2026-07",
        related=("guru-jupiter-in-vedic-astrology", "sun-in-10th-house-career", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Is Jupiter in the 10th house always good?",
                "a": "Not automatically. Practitioners read Jupiter in the 10th as one of the most favourable career placements when Jupiter is dignified — in Sagittarius, Pisces, or exalted in Cancer — where it forms Hamsa Yoga (a Panch Mahapurush yoga). When debilitated in Capricorn (Aries ascendant), combust by Sun, or conjoined with Rahu (Guru Chandala Yoga), practitioners read the placement's benefits as reduced; that is a reading, not a rule the texts state. Jupiter is a 10th house karaka but does NOT get digbala (directional strength) in the 10th — his digbala is in the Lagna. So Jupiter in the 10th needs additional dignity to produce the fullest results. Generate your free Janma Kundli on Shubh Bhagya to check Jupiter's exact configuration in your chart.",
            },
            {
                "q": "What is Hamsa Yoga and does Jupiter in the 10th create it?",
                "a": "Hamsa Yoga is one of the five Panch Mahapurush (great person) yogas — the Jupiter version. It forms when Jupiter is in his own sign (Sagittarius or Pisces) or exalted (Cancer) AND in a kendra (1st, 4th, 7th, or 10th house) from the Lagna. Jupiter in the 10th qualifies for Hamsa Yoga specifically for three ascendants: Libra (Jupiter exalted in Cancer 10th — the strongest configuration), Gemini (Jupiter in own sign Pisces 10th), and Pisces (Jupiter in own sign Sagittarius 10th). The sources we hold list Hamsa Yoga with wisdom, respect, dharma, and scholarly fame. Practitioners read the 10th house version as especially career-active, with teaching, judiciary, advisory, spiritual leadership, and publishing as the usual expression; that is a reading of the yoga's themes, not a rule the texts state.",
            },
            {
                "q": "Which professions are best for Jupiter in the 10th house?",
                "a": "Careers where wisdom, judgement, or ethical authority is the actual product. Strongest fits: teaching at any level (schoolteacher to professor to formal mentor); law and jurisprudence (especially advisory, family, constitutional, and appellate work); medicine (particularly long-term care and complex-condition management); finance and wealth advisory (fiduciary, long-view, wealth-preservation side); publishing and editorial (books, journals, curation); religious and spiritual counsel; non-profit and foundation leadership; diplomacy and international relations. Careers that fight this placement: hard-charging sales, transactional dealmaking, industries rewarding youth and speed over depth, and short-cycle competitive businesses. Jupiter in the 10th produces careers that compound slowly through respect rather than win quickly through pressure.",
            },
            {
                "q": "When does Jupiter in the 10th house give career results?",
                "a": "Three timing windows. First — Jupiter Mahadasha (16 years, the fifth-longest of the nine Vimshottari periods) is the peak career activation window; recognition, institutional elevation, and wealth accumulation through dharmic work cluster here. Second — Jupiter Antardasha within another Mahadasha (16/120 of the outer Mahadasha: just under 10 months inside Sun Mahadasha, up to 2 years 8 months inside Venus Mahadasha) produces smaller versions of the same signature. Third — Jupiter transits: Jupiter takes about 12 years to complete a zodiacal cycle, and when he transits over the natal 10th house or aspects it, career expansion opportunities cluster; Jupiter returns (approximately ages 12, 24, 36, 48, 60, 72) frequently mark career inflection points.",
            },
            {
                "q": "Does retrograde Jupiter in the 10th house give different results?",
                "a": "Yes. Vedic astrology reads retrograde planets as stronger, not weaker, and retrograde Jupiter as deep learning and an expansion of meaning. In our own practitioner-style reading, retrograde Jupiter in the 10th often produces a career where the person's real work is done privately, refined internally, and only later recognised publicly. Scholars whose books arrive after decades of quiet research, researchers whose theories are appreciated years after publication, creators whose reputation grows posthumously or after a long lag — all common retrograde-Jupiter-in-10 patterns. It asks for a different relationship to visibility. If you are early-career with retrograde Jupiter in the 10th and feeling the work is not being seen, the chart is often describing a delayed-recognition pattern rather than an unrecognised one.",
            },
            {
                "q": "Does Jupiter in the 10th house automatically bring wealth?",
                "a": "No — this is one of the most common misreadings. Wealth in Vedic astrology is read through the Dhana Yogas — connections between the 2nd house (accumulated wealth), 11th house (gains), 5th house (past-life merit), and their respective lords. Jupiter in the 10th elevates the career itself, but converting career elevation into accumulated wealth requires the wealth trinity (2nd + 11th + 5th) to also be strong. Many charts with Jupiter in the 10th produce distinguished careers with modest actual wealth. Others combine Jupiter in the 10th with strong Dhana Yogas and produce both career elevation and wealth. Reading Jupiter in the 10th as an automatic wealth marker sets false expectations. What the placement reliably produces is respect and dharmic career direction; wealth is a separate reading.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Jupiter in 10th = natural karaka in karma house (Jupiter is a 10th house karaka)\n'
            '• BUT: Jupiter does NOT have digbala in 10th — his digbala is in Lagna. Needs additional dignity to shine\n'
            '• Hamsa Yoga forms if Jupiter is in Cancer/Sagittarius/Pisces in 10th (Panch Mahapurush yoga)\n'
            '• Careers practitioners read as best-fit (not held text): teaching, judiciary, law, medicine, finance/wealth advisory, publishing, religion, non-profit\n'
            '• Debilitated in Capricorn (Aries ascendant): practitioners read slower recognition (a reading, not a held rule); check Neechabhanga\n'
            '• Guru Chandala Yoga (Jupiter+Rahu): a named classical yoga, real and worth explaining; do not call it difficult or predict scandal from it\n'
            '• Jupiter Mahadasha (16 years) is peak activation — recognition, wealth via dharma; some practitioners also read marriage here (not in the held sources)\n'
            '• Does NOT auto-produce wealth — check Dhana Yogas (2+11+5 house connections) separately'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="sun-in-10th-house-career",
        title="Sun in the 10th House: Career, Authority, and the Digbala Signature",
        summary="Sun in the 10th house is one of the strongest career placements in Vedic astrology — the natural karaka of the 10th, holding his digbala there. The pattern is natural authority rather than fought-for authority. But the placement's dignity, sign, and Dasha timing determine whether it produces the classical government/leadership outcomes or ego problems and father struggles. This guide walks the strong pattern, the shadow pattern, per-ascendant variations, timing windows, the father signature, and honest remedies scoped to your specific Sun.",
        seo_title="Sun in 10th House: Career Effects & Remedies",
        seo_description="Sun in the 10th house — digbala placement for career and authority. Per-ascendant effects, timing, father signature, and honest classical remedies.",
        category="Life Questions",
        hero_image="/static/learn/sun-in-10th-house-career/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("saturn-in-10th-house-career", "surya-sun-in-vedic-astrology", "sun-mahadasha"),
        faqs=(
            {
                "q": "Does Sun in the 10th house always give a government job?",
                "a": "No. Sun in the 10th is one of the classical signatures for government service, judicial roles, and public leadership, but it does not automatically produce a government job. What it produces is the capacity for visible, authority-carrying work — that capacity translates into government, medicine, family-business leadership, senior corporate roles, politics, or any career where the person is seen and recognised. Whether a specific career shows up depends on Sun's dignity (own sign, exalted, debilitated), the sign of the 10th house, aspects on Sun, and the current Dasha. A weak Sun in the 10th often produces the pattern of high visibility without stable formal position. Generate your free Janma Kundli on Shubh Bhagya to see your Sun's exact configuration.",
            },
            {
                "q": "What if Sun in the 10th house is combust or debilitated?",
                "a": "Both configurations flip the natural authority pattern. Debilitated Sun in the 10th means Sun in Libra (Capricorn ascendant) — the capable person who cannot get promoted, authority that feels borrowed. However, Neecha Bhanga can apply here (check whether the Sun is exalted in the D-9 navamsha chart), and where it does the debilitation is cancelled. A combust planet in the 10th (usually Mercury or Venus close to Sun) tends to burn the significations of that planet in career — Mercury combust here can indicate analytical skill that is never quite credited; Venus combust can dim creative or partnership recognition. Sun himself is not combust, but he can burn the 10th lord if that lord is close to him. In every case, the placement is workable — Neecha Bhanga, transit windows, and consciously choosing careers aligned to the actual configuration all shift the outcome.",
            },
            {
                "q": "Which ascendants benefit most from Sun in the 10th?",
                "a": "The three strongest configurations are: Cancer ascendant with Sun exalted in Aries in the 10th (Sun is also 2nd lord — an outstanding placement combining digbala, exaltation, and 2nd-lord elevation); Scorpio ascendant with Sun in his own sign Leo in the 10th (Sun in own sign with digbala — the classical kingly configuration for direct authority); and Aries ascendant with Sun in Capricorn in the 10th (Sun as 5th lord in the 10th — a classical Rajya Yoga configuration where career elevation comes through disciplined institutional work). Leo ascendant is also strong because Sun as lagnesh in the 10th produces the self-made public figure pattern, though Sun is not literally in Leo (Leo's 10th is Taurus).",
            },
            {
                "q": "How does Sun in the 10th house affect the father?",
                "a": "Sun is the karaka of the father (Pitru Karaka), so his placement in the 10th house always says something about the father's role. A strong Sun in the 10th usually indicates a father who was successful, respected, and a formative model of authority — often the person inherits the father's field or reacts against it. A weak or afflicted Sun in the 10th often indicates a father present but not fully authoritative, or an authority figure whose power was complicated in some way. Sun-Saturn conjunction in the 10th (Surya-Shani yoga) is classically difficult — father-child career competition or the father's shadow feels heavy across achievements. Sun-Rahu in the 10th often indicates a father who was foreign, unconventional, or unusually influential in unorthodox ways. None of these are fixed; consciously working through the father-Sun signature often shifts the pattern significantly.",
            },
            {
                "q": "What is the best career path with Sun in the 10th house?",
                "a": "Careers where visibility, authority, and personal recognition are structural to the work itself. Strongest fits: government service, judiciary, medicine (especially senior specialities), family business at the head, senior corporate leadership, politics, defense, and any career where the person is expected to be the public face. When Sun is dignified, careers requiring you to be seen suit the placement best — the Sun does not thrive in anonymous back-office work. When Sun is weak, the same field categories can still work but the person often does better in institutional roles where authority attaches to the position rather than the personality. The through-line: Sun in the 10th wants an audience. What varies with dignity is whether the audience arrives easily or has to be earned through slow institutional respect.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Sun in 10th = digbala (directional strength) — one of the STRONGEST career placements\n'
            '• Natural authority pattern: early recognition, visible positions, magnetic quality, respected reputation\n'
            '• Best-fit careers: government, judiciary, medicine (senior), family business at head, senior corporate, politics\n'
            '• Debilitated in Libra (Capricorn ascendant): borrowed-authority pattern; check Neechabhanga\n'
            '• Combust 10th lord (close to Sun): person does the work but credit goes elsewhere\n'
            '• Sun Mahadasha (6 years) peak-activates the placement — often career high-point\n'
            '• Father karaka: usually a strong father-figure OR complicated father-authority theme\n'
            '• Sun-Saturn conjunction: father-child career competition pattern'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="foreign-career-yoga-kundli",
        title="Foreign Career Yoga: When Your Kundali Points Abroad",
        summary="Vedic astrology has specific classical signatures for a foreign life — but \"foreign\" is not one thing. The 4th (home), 7th (foreign travel), 9th (long journeys), and 12th (foreign residence) houses each read differently. Rahu is the karaka of foreign matters; his placement in the 12th, 9th, or 7th, combined with 12th lord condition and Moon involvement, produces the strongest foreign-life yogas. This guide covers the classical distinctions, primary indicators, uprooting signatures, Dasha activation windows, migration types, and the honest limits on what any chart can say about a specific visa outcome.",
        seo_title="Foreign Career Yoga: Kundli Signs You Will Go Abroad",
        seo_description="Vedic foreign-life yogas — Rahu in 12th, 12th lord placements, Moon signatures. Migration types, Dasha timing, and honest limits on visa prediction.",
        category="Life Questions",
        hero_image="/static/learn/foreign-career-yoga-kundli/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("rahu-in-vedic-astrology", "rahu-mahadasha-career-problems", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Which house indicates foreign settlement in Vedic astrology?",
                "a": "Primarily the 12th house (Vyaya Bhava) — classical texts explicitly name it as governing \"foreign residence and long journeys abroad.\" But foreign life is not one thing: the 4th house governs the home you leave; the 9th house governs long-distance journeys and higher study abroad; the 7th house governs foreign travel and trade plus marriage-based migration; the 12th house governs long-term foreign residence. Reading foreign potential requires looking at how these four houses interact with Rahu (the karaka of foreign matters) and the person's career houses. A chart with a strong 9th but weak 12th often produces a person who studies or works abroad for a few years and returns; a strong 12th with weak 4th often produces long-term settlement.",
            },
            {
                "q": "What is the strongest yoga for going abroad?",
                "a": "Classical Vedic tradition considers several combinations especially strong. The single most cited: Rahu in the 12th house, which classical rule directly states \"= foreign residence, gains from unusual expenditure abroad.\" Second: a parivartana (mutual exchange) between the 12th lord and the 9th lord — the two foreign-related houses exchanging rulers is one of the strongest foreign-settlement signatures. Third: the 4th lord placed in the 12th house — the ruler of home literally sits in the house of foreign residence. Fourth: Moon in the 12th aspected by Rahu, which orients the mind toward \"elsewhere\" and amplifies through Rahu's ambition. When two or more of these appear together, the foreign signature is significantly strong.",
            },
            {
                "q": "Does Rahu in 12th house mean I will settle abroad?",
                "a": "Rahu in the 12th house is one of the strongest foreign-life indicators — but it does not automatically mean permanent settlement. It means the karmic terrain leans toward foreign involvement, which can express as permanent migration, a decade abroad followed by return, repeated long-duration travel, or a career built around foreign clients from within India. The specific expression depends on the rest of the chart — especially the 4th house (attachment to home), the 10th lord's placement (whether career itself is location-tied), Moon's involvement (emotional connection to place), and the current Dasha. Rahu-12 combined with 4th house affliction typically produces permanent settlement. Rahu-12 with a well-placed 4th often produces long-term travel with home-country attachment intact.",
            },
            {
                "q": "When will I go abroad as per Kundali?",
                "a": "The classical activation windows: Rahu Mahadasha (18 years) is the primary foreign-triggering period — most people with foreign yogas activate them during Rahu Mahadasha or its important Antardashas. The Mahadasha or Antardasha of the 12th lord (whichever planet rules your 12th house) frequently triggers foreign events. Saturn Mahadasha activates whichever house Saturn sits in — Saturn in the 12th often produces the long-tenure NRI-professional pattern. Ketu Mahadasha can produce foreign travel motivated by spiritual seeking or unexpected relocation. Transit triggers include Jupiter transiting the 12th/9th/7th and Rahu-Ketu transiting the 4th-10th axis. Migration is most likely when a favourable Dasha and a supportive transit land on your foreign signature together.",
            },
            {
                "q": "Can Kundali predict visa approval?",
                "a": "No — this is one of the most important honest limits. What the Kundali shows is whether your natal chart carries a foreign-life signature strong enough to matter, which type of foreign life the signature favours, and which Dasha windows classically activate the yoga. It cannot predict specific visa outcomes — the immigration system is governed by policy, timing, administrative variables, and case-specific factors that no astrological reading accesses. Astrologers who guarantee visa approval or promise a specific country result from a single chart reading are overreaching what classical Vedic tradition actually supports. Be careful with anyone selling certainty on visa outcomes specifically; no reading can promise one.",
            },
            {
                "q": "Which type of foreign work does my chart show?",
                "a": "Different yoga combinations point to different types of migration. Rahu + Mercury connection (10th or 3rd house) — technology-driven professional migration (the classical Indian-IT-abroad pattern). Rahu + Sun in 10th/9th/12th — government service abroad, diplomatic assignments, international institutions. Jupiter + 9th house strong (with 12th lord involvement) — academic migration for higher studies. Venus + Rahu in the 7th or 12th — marriage-based migration or foreign spouse. Saturn well-supported in the 12th — long-duration professional migration (25-year NRI pattern). Moon in water sign + Rahu-12 — maritime, hospitality, or travel-industry careers abroad. 4th lord in 12th + strong 11th house — the classic remittance-sending NRI professional pattern.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 'Foreign' reads differently per house: 4th (home you leave), 7th (foreign trade/marriage), 9th (long journeys/study abroad), 12th (foreign residence)\n"
            '• Primary indicator: Rahu placement — 12th (settlement), 9th (higher study), 7th (marriage/trade), 10th (foreign career)\n'
            '• 12th-lord + 9th-lord parivartana (mutual exchange) = strong foreign-life signature\n'
            '• 4th lord in 12th = uprooting from home country\n'
            '• Moon in water sign + Rahu = literal crossing-water migration\n'
            '• Timing: Rahu Mahadasha is the classical foreign-trigger; 12th-lord Dasha; Saturn in 12 activates long-tenure NRI pattern\n'
            '• Migration types: Rahu+Mercury (IT), Rahu+Sun (govt), Jupiter+9th (academic), Venus+Rahu (marriage)\n'
            '• Kundli CANNOT predict visa outcomes — that is administrative, not karmic'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="marriage-mahadasha-timing",
        title="Marriage Timing by Mahadasha — Which Vimshottari Dasha Windows Trigger Weddings",
        summary="Vimshottari Mahadashas do not fire marriage evenly across life. The classical marriage-trigger periods are Venus Mahadasha (20y, strongest for male charts), Jupiter Mahadasha (16y, especially for female charts), the 7th lord's own Mahadasha, and — with caveats — Rahu Mahadasha for unconventional marriage. Within any Mahadasha, Venus-Jupiter and Jupiter-Venus Antardashas are the classical wedding sub-periods. This guide walks each Mahadasha's marriage character, Antardasha refinements, and transit triggers that co-activate.",
        seo_title="Marriage Timing by Mahadasha: Venus, Jupiter, Rahu Windows",
        seo_description="Vimshottari Mahadasha marriage timing — Venus (20y), Jupiter (16y female), Rahu (unconventional), Saturn (delay). Antardasha and transit convergence rules.",
        category="Life Questions",
        hero_image="/static/learn/marriage-mahadasha-timing/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("marriage-timing-kundli", "vimshottari-dasha-explained", "shukra-venus-in-vedic-astrology"),
        faqs=(
            {
                "q": "Does Venus Mahadasha always bring marriage?",
                "a": "No — but it is the strongest classical marriage-trigger period for male charts (Venus is the karaka of marriage for men). Venus Mahadasha runs 20 years (longest of the nine Vimshottari periods). If it starts in your 20s and you are unmarried, marriage is astrologically strongly indicated within the first 5-7 years. But Venus Mahadasha does NOT guarantee marriage — the 7th house condition must also be workable, Venus itself must not be debilitated (Virgo) or combust (close to Sun), and the person must be in a life situation where marriage is possible. Venus Mahadasha starting later in life (30s+, already married) more commonly expresses as marital harmony, artistic success, or financial prosperity.",
            },
            {
                "q": "Can marriage happen in Saturn Mahadasha?",
                "a": "Yes, but usually with delay and in the second half of the 19-year Mahadasha. Saturn is the classical planet of delay, discipline, and long structural building. Marriage during Saturn Mahadasha most often happens in the Antardashas of benefic sub-lords — Saturn-Venus and Saturn-Jupiter especially — or after the Mahadasha has been running for several years. Saturn-Mahadasha marriages tend toward mature, longer-tenure partnerships; older partner, marriages that survive external hardship, delay-driven stability. These marriages often prove more durable long-term than sudden-Venus-Mahadasha romances. If you are in Saturn Mahadasha and unmarried, do not panic — the window has not necessarily closed; check upcoming Antardashas.",
            },
            {
                "q": "Which Antardasha is best for marriage?",
                "a": "The classical wedding-Antardasha combinations are Venus-Jupiter and Jupiter-Venus — these two combine both marriage karakas (Venus for love/marriage and Jupiter for dharmic partnership) and are considered the strongest sub-period marriage triggers regardless of the outer Mahadasha lord. Also strong: any Antardasha of the 7th lord (within any Mahadasha activates marriage themes directly), and Antardashas of planets sitting in the 7th house of your natal chart. Moon Antardashas often trigger the meeting-the-future-partner phase even if not the wedding itself. The strongest overall timing convergence: a marriage-karaka Mahadasha (Venus or Jupiter) running WHILE a marriage-karaka or 7th-lord Antardasha is active AND a favourable Jupiter transit lands on the natal 7th.",
            },
            {
                "q": "Why did marriage happen in Jupiter Mahadasha for many women?",
                "a": "Because Jupiter is the classical karaka of husband in a female chart. Jupiter's dashas (Mahadasha or Antardasha) in a woman's chart directly activate the marriage-partner theme. Many female charts show marriage arriving within the first 5-6 years of Jupiter Mahadasha's 16-year period. The mother-in-law generation used to say 'as soon as Guru dasha starts, look for a boy' — a folk read that matches the technical Vedic reading. Jupiter Mahadasha in a MALE chart triggers marriage less directly (Venus is the male chart karaka), but often coincides with meeting-the-future-wife, engagement formation, or first serious long-term partnership even if the wedding happens later.",
            },
            {
                "q": "What if 7th lord Dasha runs but no marriage?",
                "a": "Several classical explanations. First, if your 7th lord is natally placed in a dusthana (6th, 8th, or 12th house), the Dasha still activates 7th-house themes but often expresses as conflict, delay, or hidden partnership rather than a visible wedding. Second, if 7th lord is combust (close to the Sun) or debilitated, the Dasha's marriage-triggering power is significantly reduced. Third, malefic transits during the Antardasha — Saturn or Rahu transiting the 7th house — can suppress marriage even when the Dasha would otherwise fire it. Fourth and most important: astrology does not force marriage on someone who is not ready or in circumstances that make marriage impossible. The window opens; whether you walk through it is your choice.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Venus Mahadasha (20y): strongest marriage-trigger for male charts; marriage often in first 5-7y if starts in 20s-30s\n"
            "• Jupiter Mahadasha (16y): primary marriage trigger for female charts (Jupiter = husband karaka); also strong male chart secondary\n"
            "• Rahu Mahadasha (18y): unconventional/foreign/love marriages; first 2-3y (Rahu-Rahu) too confused for major decisions\n"
            "• Saturn Mahadasha (19y): delays marriage; when fires, usually in benefic Antardashas (Saturn-Venus, Saturn-Jupiter) or in the second half\n"
            "• Classical wedding-Antardashas: Venus-Jupiter and Jupiter-Venus (both marriage karakas combined) in ANY outer Mahadasha\n"
            "• Also strong: any Antardasha of the 7th lord, or Antardashas of planets sitting in the 7th natally\n"
            "• Convergence rule: marriage-karaka Mahadasha + marriage-karaka/7th-lord Antardasha + Jupiter transit over natal 7th = strongest window\n"
            "• 7th lord Dasha running WITHOUT marriage often means: 7th lord in dusthana, combust/debilitated, or malefic transit suppressing"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="love-vs-arranged-marriage-kundli",
        title="Love Marriage vs Arranged Marriage — What Your Kundli Actually Shows",
        summary="Your Kundali does not judge love marriage as better than arranged — it shows which pattern is more natural. Classical Vedic tradition names specific combinations for each: love-marriage yogas (Venus+Rahu, 5th-7th lord exchange, Rahu in 7th, Mars+Venus, Moon+Mars aspects) and arranged-marriage signatures (7th lord in kendra, Jupiter aspect on 7th, strong 4th house family involvement). Most modern Indian charts show a mix; the dominant leaning tells you which path feels effortless. This guide walks each signature set, the mixed case, and Dasha timing.",
        seo_title="Love Marriage or Arranged Marriage in Your Kundli?",
        seo_description="Vedic Kundli signatures for love vs arranged marriage — Venus+Rahu, 5th-7th lord exchange, Jupiter aspect, mixed case, Dasha timing, honest framing.",
        category="Life Questions",
        hero_image="/static/learn/love-vs-arranged-marriage-kundli/hero.svg",
        read_time="11 min",
        last_updated="2026-07",
        related=("marriage-timing-kundli", "kundali-matching-ashtakoot-guna-milan", "rahu-in-vedic-astrology"),
        faqs=(
            {
                "q": "Which yoga indicates love marriage in Kundli?",
                "a": "Several classical combinations. The most cited: Venus + Rahu conjunction or mutual aspect (breaks the marriage decision out of conventional channels); 5th lord and 7th lord exchange (parivartana) or conjunction (romance leads to marriage); 5th lord in 7th house or 7th lord in 5th house (mutual reinforcement of romance-to-marriage); Rahu in 7th house independently (unconventional partner choice); Mars + Venus conjunction (passionate connection that becomes marriage); Moon + Mars mutual aspect (emotional-physical connection formed before family involvement). When 2-3 of these fire together, love-marriage is astrologically leaning. When none fire, arranged is more natural.",
            },
            {
                "q": "Can Kundli predict inter-caste marriage?",
                "a": "It can indicate the LEANING toward cross-community marriage, not predict a specific outcome. The classical inter-caste indicators: Rahu in 7th house (primary signature — 'the outsider' partner), Venus with Rahu (unconventional partner choice), 7th lord in 12th house (foreign spouse or leaving community for marriage), 8th lord in 7th house (transformative or hidden marriage), Rahu-Ketu axis on 4th-10th (restructuring of home and public identity through partner). None of these mandate inter-caste marriage — they show the karmic terrain is open to it. Person still chooses within that terrain. Chart cannot predict the specific caste, religion, or community of the partner.",
            },
            {
                "q": "What if my chart shows both love and arranged marriage yoga?",
                "a": "This is the most common configuration in modern Indian charts — and it is not chart confusion; it is chart accuracy. Modern Indian marriages often blend the two: love-cum-arranged (parents introduce, but couple chooses), arranged-that-becomes-deeply-romantic, or love-marriage-with-family-blessing. When both sets are present at similar strength, look at your current Vimshottari Dasha to see which set is more likely to activate in the marriage window. Rahu Mahadasha typically activates the love-marriage side; Jupiter Mahadasha activates the arranged-marriage side. If neither is running, the CURRENT Antardasha within your Mahadasha usually tips the balance.",
            },
            {
                "q": "Is love marriage bad or good as per Vedic astrology?",
                "a": "Neither. This is one of the most important honest framings. Classical Vedic tradition does not moralize about love vs arranged marriage. Both patterns have been present in Indian family life for millennia, both are named as legitimate marriage yogas, and both produce equally happy — and equally difficult — marriages. What the chart genuinely reads is which mode feels more natural for THIS person's karmic terrain. A chart leaning love-marriage that goes into arranged marriage often reports never fully settling; a chart leaning arranged-marriage that goes into love-marriage without family involvement often lacks the community-support network the marriage needed. Honour the leaning where possible.",
            },
            {
                "q": "Does Rahu in 7th house mean love marriage?",
                "a": "Rahu in 7th house is one of the strongest love-marriage / unconventional-marriage signatures — but it does not guarantee love-marriage specifically. It indicates the marriage will not fit the fully conventional arranged-community pattern. That can express as: love-marriage (romance before family involvement), inter-caste marriage (partner from outside your community), foreign spouse (partner from another country), late marriage to an unusual person, or arranged marriage that turns out to be with a partner very different from what the family originally imagined. Multiple flavours; the specific expression depends on Rahu's sign, aspects, and the 7th lord's placement.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Chart shows LEANING (love vs arranged), not verdict — neither is 'better'\n"
            "• Love-marriage yogas: Venus+Rahu conjunction/aspect, 5th lord+7th lord exchange or conjunction, 5th lord in 7th (or reverse), Rahu in 7th, Mars+Venus conjunction, Moon+Mars mutual aspect\n"
            "• Arranged-marriage signatures: 7th lord in kendra with benefic influence, Jupiter aspect on 7th, strong 4th house (mother's role), 9th lord influence on 7th, 7th lord in 2nd (family arrangement)\n"
            "• Inter-caste marriage indicators: Rahu in 7th (primary), Venus+Rahu, 7th lord in 12th (foreign), 8th lord in 7th\n"
            "• Mixed case (most common in modern India): love-cum-arranged pattern; check current Dasha to see which set activates\n"
            "• Timing: Rahu Mahadasha activates love side; Jupiter Mahadasha activates arranged side; Venus is neutral"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="marriage-timing-kundli",
        title="When Will I Get Married? Reading Marriage Timing in Your Kundli",
        summary="Your Kundali shows a marriage timing WINDOW, not a specific date. Classical Vedic tradition reads timing through four primary signals: the 7th house condition, the 7th lord's placement, Venus (male chart) or Jupiter (female chart) as karakas, and the current Vimshottari Dasha. When multiple signals converge — a marriage-karaka Mahadasha runs, the 7th lord's Antardasha activates, Jupiter transits over natal 7th — the classical marriage window is at peak. This guide walks each signal, the Dasha triggers, transit refinements, and honest limits on what any chart can say about the specific month.",
        seo_title="When Will I Get Married? Kundli Marriage Timing Guide",
        seo_description="Marriage timing in your Kundli — 4 primary signals, Vimshottari Dasha triggers (Venus, Jupiter, 7th lord), Antardasha refinement, transit windows.",
        category="Life Questions",
        hero_image="/static/learn/marriage-timing-kundli/hero.svg",
        read_time="11 min",
        last_updated="2026-07",
        related=("marriage-delayed", "shukra-venus-in-vedic-astrology", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Which house shows marriage in Kundali?",
                "a": "Primarily the 7th house (Yuvati Bhava — the young companion), which classical Vedic tradition names as the house of spouse, marriage, and public partnerships. But the 7th house is not read in isolation — the 7th LORD's placement (wherever the ruler of your 7th sign sits) often matters more than what sits in the 7th. Supporting houses include the 2nd (family/wealth via marriage), 5th (romance leading to marriage), 8th (in-laws and hidden marriage themes), 11th (gains through marriage), and 12th (foreign spouse or married-away pattern). The D-9 Navamsha chart is the primary reference chart for marriage-specific questions, often more decisive than the D-1 rasi chart.",
            },
            {
                "q": "Which planet is responsible for marriage?",
                "a": "Classical Vedic tradition uses two primary karakas (significators). For a male chart, Venus is the karaka of marriage — Venus's condition, dignity, and Dasha timing heavily shape male marriage patterns. For a female chart, Jupiter is the karaka of husband — Jupiter's condition and Jupiter Mahadasha frequently trigger female marriage. Both charts also read the 7th lord as a secondary marriage significator regardless of gender. The Moon is a tertiary marriage-activator because marriage is a mental commitment. When Venus (male) or Jupiter (female) Mahadasha runs AND the 7th lord's Antardasha activates AND a favourable Jupiter transit lands on the natal 7th, the classical marriage window is at peak.",
            },
            {
                "q": "Can Kundali predict exact marriage date?",
                "a": "No — this is one of the most important honest limits in Vedic astrology. What the chart offers is a timing WINDOW that narrows to years, and sometimes to 12-18 month ranges when multiple signals converge. The chart cannot narrow to a specific month or day because marriage is a life event requiring two people, two families, external circumstance, individual readiness, and often career/visa/health timing that no astrological reading accesses. Astrologers who promise a specific month or year are usually reading a single indicator without checking convergence — a common shortcut that produces confident-sounding but frequently wrong predictions. A legitimate reading names the window, lists the converging factors, and stops there.",
            },
            {
                "q": "What is Venus Mahadasha and does it always bring marriage?",
                "a": "Venus Mahadasha is a 20-year Vimshottari period (the longest of the nine) ruled by Venus — the classical marriage karaka for male charts and the karaka of romance/luxury/relationships for all. Venus Mahadasha very often triggers marriage, particularly in the first 5-7 years of the period, IF the 7th house is not heavily afflicted and if Venus itself is not debilitated (Virgo) or combust. Venus Mahadasha does NOT always bring marriage — it can also express as artistic success, financial abundance, foreign travel, or partnership formation without wedding. What determines the specific expression is Venus's own placement in your chart plus the current Antardasha within the Mahadasha. Venus Mahadasha starting in your 20s often coincides with marriage; starting in your 40s+ more commonly expresses as second-half-of-life prosperity or partnership.",
            },
            {
                "q": "Why do some people marry early and others late?",
                "a": "Chart signature difference. Early-marriage charts (before 25) typically show: 7th lord in a kendra (1/4/7/10) with benefic influence, strong Venus/Jupiter as karakas, first marriage-favourable Vimshottari Mahadasha lord activating in the early 20s, no Saturn or Rahu affliction to the 7th house. Late-marriage charts (after 32) typically show: Saturn or Rahu in the 7th (delay pattern), 7th lord in a dusthana (6/8/12), Venus (male) or Jupiter (female) afflicted or debilitated, first marriage-favourable Mahadasha not arriving until mid-30s. Neither is 'better' — they are different karmic terrains. Late marriages often prove more stable when Saturn-driven; early marriages often benefit from Venus-driven ease. The chart shows the terrain; the walking through it is still yours.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Marriage timing = a WINDOW (year or 12-18 months when signals converge), NEVER a specific date\n"
            "• 4 primary indicators: 7th house condition, 7th lord placement, Venus (male) or Jupiter (female) karaka, current Vimshottari Mahadasha\n"
            "• Classical Dasha triggers: Venus Mahadasha (20y, strongest for male charts), Jupiter Mahadasha (16y, esp. female), 7th lord Mahadasha, Moon Mahadasha (secondary)\n"
            "• Wedding-Antardasha combinations: Venus-Jupiter and Jupiter-Venus\n"
            "• Transit triggers: Jupiter over natal 7th (12mo window), Saturn over 7th (delay-then-mature), Rahu-Ketu axis on 1st-7th (major restructuring)\n"
            "• Convergence rule: Dasha + Antardasha + transit lining up = astrologically strongest window\n"
            "• 'You'll marry at 27' predictions usually ignore Dasha convergence and actual circumstance — treat with scepticism"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="job-or-business-kundli-guide",
        title="Job or Business? What Your Kundali Actually Says (Vyapar Yoga Guide)",
        summary="Your Kundali does not give a yes-or-no answer on job vs business — it gives a leaning through a 5-signal checklist. Classical Vedic tradition names Vyapar Yogas (business combinations) and Naukri indicators (employment combinations); most charts show both with one dominant. This guide walks the checklist, the classical yogas on each side, the mixed case with tiebreakers, and the Dasha windows that classically support switching direction.",
        seo_title="Job or Business Kundli Guide: Vyapar Yoga Signals",
        seo_description="Should you do a job or business? A 5-signal Kundali checklist — Vyapar Yogas, Naukri indicators, mixed-case tiebreakers, and Dasha timing for a career switch.",
        category="Life Questions",
        hero_image="/static/learn/job-or-business-kundli-guide/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("career-not-progressing", "sun-in-10th-house-career", "vimshottari-dasha-explained"),
        faqs=(
            {
                "q": "Which house indicates business in Kundali?",
                "a": "No single house — business is read through a combination of the 10th house (career), 3rd house (own effort and initiative), 7th house (partnerships and public dealings), 11th house (gains), and 2nd house (accumulated wealth). Classical Vedic tradition specifically flags the 10th lord's placement in the 3rd or 11th house as a strong self-employment signature. Rahu's involvement in any of these houses — especially in the 10th or 11th — often marks the unconventional-business pattern (startups, technology, foreign trade, novel categories). A single signal in isolation is not decisive; what matters is the balance across the 5-signal checklist covered in the article.",
            },
            {
                "q": "Which planet is strongest for business?",
                "a": "Classically, Mercury is the primary karaka (significator) of business and trade. When Mercury is strong — in his own signs Gemini or Virgo, in a kendra (1st, 4th, 7th, or 10th house), or forming Bhadra Yoga (Mercury in Gemini or Virgo in a kendra) — the person often builds analytical, systematic, communication-driven businesses. Mars is the secondary business karaka for physical enterprise and independent initiative — real estate, construction, physical trades, competitive high-energy businesses. Rahu is the modern business karaka for unconventional paths — startups, technology, foreign trade, and novel categories that did not exist a generation ago. Well-placed Mercury, Mars, and Rahu together is one of the strongest possible business charts.",
            },
            {
                "q": "Can Kundali tell if I will succeed in business?",
                "a": "The Kundali shows whether your natal pattern leans toward business, which business fields fit your specific configuration, and which Dasha windows favour launching or expanding. It cannot predict specific commercial outcomes — no chart forecasts your exit valuation, your co-founders, or your customer acquisition cost. What classical Vedic tradition offers on the success question is: (1) is the chart's overall business signature strong or weak; (2) is the current Mahadasha supportive of business; (3) are the wealth yogas (Dhana Yogas — connections between the 2nd, 5th, 9th, and 11th houses) also strong. A strong business signature without strong Dhana Yogas often produces a busy business that does not compound wealth; a strong business signature WITH strong Dhana Yogas often produces sustained commercial success.",
            },
            {
                "q": "What if my Kundali shows both job and business yoga?",
                "a": "This is the most common configuration — most charts show signals on both sides with one leaning dominant. The classical tiebreakers: (1) which side has more dignified planets? (2) which side is the current Dasha activating? (3) which mode is more sustainable under your actual life circumstances — astrology cannot see your bank balance or family responsibilities. The common healthy pattern for mixed charts is employment first, business later — many charts with mixed signals reward a person who spends the first career phase learning inside an institution (employment karma), then transitions to independent work in the mid-30s or early 40s once skills, network, and capital are in place. Rahu in the 11th house and Mercury-in-10th signatures often play out exactly this way.",
            },
            {
                "q": "When is the right Dasha to start a business?",
                "a": "Mercury Mahadasha (17 years) is the classical business-favouring window — communication, trade, learning, and networks are all activated. Venus Mahadasha (20 years) favours businesses in beauty, art, luxury, hospitality, and any partnership-based venture. Jupiter Mahadasha (16 years) favours advisory-oriented businesses — consulting, teaching, publishing, dharmic institutions. Rahu Mahadasha (18 years) can produce spectacular business success OR spectacular failure — the first two years (Rahu-Rahu Antardasha) are peak-confusion and NOT the window to make major moves; wait for Rahu-Jupiter or Rahu-Mercury Antardashas within the Mahadasha. Sun Mahadasha and Saturn Mahadasha are traditionally less favourable for launching new businesses (though they can support scaling existing ones).",
            },
            {
                "q": "What is Bhadra Yoga and how does it help business?",
                "a": "Bhadra Yoga is one of the five Panch Mahapurush yogas — the Mercury version. It forms when Mercury sits in his own signs Gemini or Virgo AND is in a kendra (1st, 4th, 7th, or 10th house) from the Lagna. Classical texts describe the Bhadra Yoga native as characterised by \"learning, eloquence, systematic mind, business\" — often producing successful traders, analytical entrepreneurs, financial-services professionals, and business owners in communication-heavy fields (publishing, media, editorial, technology). Bhadra Yoga in the 10th specifically is one of the strongest possible chart signatures for career-through-business. Generate your free Janma Kundli on Shubh Bhagya to check whether your Mercury is placed to form Bhadra Yoga.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 5-signal checklist: 10th house strength, 10th lord placement, 3rd house/lord, Mercury vs Mars strength, Rahu's role\n"
            '• Business-favouring signatures: strong Mercury (Bhadra Yoga), 10th lord in 3rd/11th, Rahu in 10th, 3rd lord well-placed\n'
            '• Employment-favouring signatures: strong Sun/Saturn in 10th, 10th lord in 6th, 6th lord in 10th\n'
            '• Bhadra Yoga (Mercury in kendra in own sign) = strongest classical business signature\n'
            '• Timing: Mercury/Venus/Jupiter Mahadashas favour business; Sun/Saturn favour employment\n'
            '• Common healthy pattern: employment first (learn), business later (independent — early 30s to 40s)\n'
            '• Chart shows leaning, not verdict — bank balance, family obligations, risk tolerance matter equally'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="10th-lord-in-6th-house-career",
        title="10th Lord in the 6th House: When Your Career Feels Like Constant Struggle",
        summary="The 10th lord in the 6th house — the ruler of the career house sitting in the house of enemies and service — is the signature this guide reads as a career built through friction. It is not a doomed placement. It produces doctors, litigators, union leaders, HR heads, investigative journalists. This guide walks the core pattern, per-ascendant flavours, when it hurts and when it helps, its relationship to Vipareeta Raja Yoga, Dasha timing, and honest practical remedies.",
        seo_title="10th Lord in 6th House: Career Effects & Remedies",
        seo_description="10th lord in 6th house — the career-through-struggle placement. Per-ascendant flavours, when it hurts, best careers, dashas, honest remedies.",
        category="Life Questions",
        hero_image="/static/learn/10th-lord-in-6th-house-career/hero.svg",
        read_time="13 min",
        last_updated="2026-07",
        related=("career-not-progressing", "vimshottari-dasha-explained", "career-during-sade-sati"),
        faqs=(
            {
                "q": "Is 10th lord in the 6th house good or bad?",
                "a": "Neither by default — it is a specifically shaped placement. Classical Vedic tradition holds that the 6th is a dusthana (difficult house) but also an Upachaya (growing house), and placements here tend to be difficult in the early years and increasingly rewarding in the later years. 10th lord in the 6th produces careers built through friction — doctors, litigators, HR heads in contested industries, investigative journalists, senior civil service, debt-recovery specialists. In a career that suits the placement, it produces unusually durable success; in a career that fights the placement, it produces years of unnecessary struggle. Amplifying factors (10th lord exalted or in own sign, Jupiter's aspect) and cancelling factors (Neechabhanga if the 10th lord is debilitated) change the reading significantly. Generate your free Kundli on Shubh Bhagya to see your specific configuration.",
            },
            {
                "q": "Does 10th lord in the 6th house mean job change frequently?",
                "a": "Not exactly — the placement is more about ongoing conflict within a career than about frequent switching between careers. Frequent job change is more commonly linked to Rahu-related placements or unstable 10th lord aspects. What 10th lord in the 6th typically produces is prolonged workplace conflict inside one professional context, resource battles inside one organisation, and the sense that every promotion has been fought for rather than handed over. That said, the placement can produce a specific pattern of two-career lives — the first career built through friction, walked away from around age 35–40, and the second career (often in a related field but on the person's own terms) built more sustainably.",
            },
            {
                "q": "Which careers suit 10th lord in the 6th house?",
                "a": "Careers where opposition, service, or overcoming daily obstacles is the actual work. Strongest fits: medicine (especially demanding specialties — surgery, emergency, oncology, infectious disease), law and litigation (trial lawyers, prosecutors, defence counsel, arbitration), human resources and labour relations in industries with real conflict, public service under adversity (police, military, disaster response, tax collection, regulatory enforcement), debt recovery and insolvency practice, opposition politics and coalition-building in hostile terrain, investigative journalism and forensic accounting, and senior customer-service escalation. Careers that fight the placement: frictionless creative roles, easy-flow consulting, hospitality without operational pressure, and hype-driven fields where visible ease is part of the brand.",
            },
            {
                "q": "Can 10th lord in the 6th house give success?",
                "a": "Yes, and often significant success — but the timing is late-blooming and the arc is unusually durable. The pattern this guide describes: slow early career (before mid-thirties) that feels disproportionately hard versus peers', gradual accumulation of the specific skill the placement builds (persistence through friction), and recognition arriving in the mid-thirties into forties for something built through years of unglamorous work. When combined with a dignified 10th lord — Saturn exalted in Libra in the 6th for Taurus ascendant, Sun exalted in Aries in the 6th for Scorpio ascendant, or Mars in a friend's sign (Sagittarius) in the 6th for Cancer ascendant — this guide's reading tips toward significant career success achieved through struggle rather than effortless rise. This is the practical experience of Vipareeta Raja Yoga even when the strict technical yoga is not formed.",
            },
            {
                "q": "What remedies help 10th lord in the 6th house?",
                "a": "Safe universal practices (practical advice and devotional custom, not a house-by-house classical prescription): weekly worship of the deity associated with your specific 10th lord (Sun → Shiva or Rama; Moon → Devi; Mars → Hanuman or Kartikeya; Mercury → Vishnu; Jupiter → Vishnu or Sri Guru; Venus → Lakshmi or Devi; Saturn → Vishnu or Brahma); consciously serving people working under difficulty around you (office cleaning staff, delivery workers, security guards — direct 6th-house karma); confronting rather than avoiding professional conflicts (avoided 6th-house conflicts compound); managing debts carefully; maintaining health discipline (regular check-ups, sleep, refusal to overwork past physical limits — the 6th is the house of illness); donating to hospitals or medical charities. Avoid: gemstone remedies for your 10th lord without a proper chart consultation, and expensive dosha-removal packages (there is no such thing as a 10th-lord-in-6th nivaran puja).",
            },
            {
                "q": "Is 10th lord in the 6th house Vipreet Raja Yoga?",
                "a": "Not strictly. Classical Vedic tradition names three Vipareeta Raja Yogas — Harsha (6th lord in the 6th), Sarala (8th lord in the 8th), and Vimala (12th lord in the 12th). Your 10th lord in the 6th is a related but distinct pattern. It does not carry the strict Vipareeta Raja classical benefit by name. However, when combined with other favourable factors (10th lord exalted in the 6th, benefic aspects especially from Jupiter, strong navamsha placement, favourable Dasha windows), this guide's reading tips toward significant career success achieved through struggle rather than effortless rise — the practical experience of Vipareeta Raja without the strict technical yoga formation. Charts that combine 10th lord in the 6th with an actual Harsha Yoga (6th lord also in the 6th) tend to produce especially strong career-through-struggle results.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 10th lord in 6th (dusthana) — career-through-friction signature\n'
            '• Pattern: slow early career (before 35), gradual skill-through-conflict, late-blooming durable recognition\n'
            '• Best-fit careers: medicine (esp. surgery/oncology), law/litigation, HR/labour relations, police/military, tax/regulatory, debt recovery, opposition politics, investigative journalism\n'
            "• Not strict Vipareeta Raja Yoga but shares 'success-through-struggle' character\n"
            '• Amplifiers: 10th lord exalted/own-sign in 6th, benefic aspects (esp. Jupiter)\n'
            '• Fights: frictionless creative work, hospitality, hype-driven fields\n'
            '• Timing: recognition arrives mid-30s into 40s after the struggle years compound into expertise\n'
            '• Remedies: worship deity of 10th lord, service to those working under hardship, confront rather than avoid conflict'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="rahu-mahadasha-career-problems",
        title="Rahu Mahadasha and Career: The Confusion Years and How to Navigate Them",
        summary="Rahu Mahadasha is 18 years — for career, famously the ambition-without-discipline chapter. Sudden foreign or unconventional openings, fast prestige, and structural confusion. Here is what actually happens in each phase, why the confusion is Rahu's design, and what actually helps.",
        seo_title="Confused About Career in Rahu Mahadasha? Why It Happens",
        seo_description="Career confusion in Rahu Mahadasha is structural, not a personal failing. The 3 phases of the 18 years, which fields suit Rahu, and what honestly helps.",
        category="Life Questions",
        hero_image="/static/learn/rahu-mahadasha-career-problems/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=("rahu-in-vedic-astrology", "rahu-mahadasha-ketu-antardasha", "career-not-progressing"),
        faqs=(
            {
                "q": "Is Rahu Mahadasha good or bad for career?",
                "a": "Neither by default — it depends on Rahu's placement in your chart. A well-placed Rahu (in the 3rd, 6th, 10th or 11th house — the upachaya houses where a malefic becomes useful with time — in a friendly sign, aspected by benefics) in Mahadasha often produces spectacular career growth: foreign postings, sudden promotions, unconventional prestige, technology or media success. An afflicted Rahu (badly aspected by Mars or Saturn, in the 8th or 12th without support) often produces compulsive job-hopping, obsession without direction, and the started-three-careers-mastered-none pattern. Rahu is never called combust: the nodes have no physical body, so a conjunction with the Sun eclipses the Sun rather than burning Rahu. Generate your free Janma Kundli on Shubh Bhagya to see your Rahu placement.",
            },
            {
                "q": "Should I change jobs during Rahu Mahadasha?",
                "a": "Slow down big decisions in the first year of any difficult Antardasha within the Mahadasha. Rahu creates distortion the person cannot see in real-time — what looks like a life-defining opportunity often looks very different from year seven. Rahu-Rahu (the first sub-period, about 2 years 8 months) is peak-confusion and the classical window for big moves that later feel unclear. If you must change, keep exit doors open, avoid 5-year commitments in the first 6 months (a rule of practice rather than a classical rule), and journal the pattern so your later self has a record of what you were actually thinking.",
            },
            {
                "q": "Why do I feel confused about my career in Rahu Mahadasha?",
                "a": "The confusion is structural, not a personal weakness. Rahu is the karaka of ambition, foreign matters, unusual paths and technology, and popular teaching calls him the planet of maya (illusion) and vipreet buddhi (reversed intelligence) — a teaching idiom, not a classical line. He amplifies ambition faster than he amplifies clarity — the person often knows exactly what they want to be seen as but has no idea what they actually want to do. This is a feature of the Mahadasha, not evidence that something is wrong with you. Recognising the pattern is the first step out of it.",
            },
            {
                "q": "Which careers thrive in Rahu Mahadasha?",
                "a": "Technology and software (Rahu's home in the modern world), foreign trade and cross-border consulting, media, film, advertising, content and social platforms, aviation and shipping and telecommunications, research (especially in fringe or unconventional fields), diplomacy and immigration law, and entrepreneurship in emerging categories. Rahu tends to struggle with traditional government service inside old bureaucracies, ancestral family businesses, classical long-cycle arts and priesthood, and pure-relationship sales in conservative industries.",
            },
            {
                "q": "How long does Rahu Mahadasha last?",
                "a": "18 years — the third-longest of the nine Vimshottari Mahadashas (only Venus at 20 years and Saturn at 19 are longer). The 18 years break into 9 Antardashas: Rahu (2 years 8 months 12 days), Jupiter (2 years 4 months 24 days), Saturn (2 years 10 months 6 days), Mercury (2 years 6 months 18 days), Ketu (1 year 0 months 18 days), Venus (3 years 0 months 0 days), Sun (0 years 10 months 24 days), Moon (1 year 6 months 0 days), Mars (1 year 0 months 18 days). Each sub-period has a very different flavour, so knowing which one you are in matters more than the outer Mahadasha alone.",
            },
            {
                "q": "What are the best remedies for career during Rahu Mahadasha?",
                "a": "Safe universal practices: chant the Rahu Beej mantra Om Bhraam Bhreem Bhraum Sah Rahave Namah as a slow long-term practice (classical count 18,000 total), donate black gram daal, donate to a research organisation, undertake a pilgrimage to a shrine you have not visited, and worship Durga (Rahu's classical ruling deity). Avoid: expensive Rahu shanti puja packages, and never wear hessonite (gomedh) without proper chart consultation. The deepest remedy is often alignment — matching your work to what Rahu's placement actually wants.",
            },
        ),
        llm_summary=(
            "Keypoints:\n"
            "• Rahu Mahadasha = 18 years of ambition-outpacing-clarity in career\n"
            "• First 2-3 years (Rahu-Rahu Antardasha) = peak-confusion window — big moves here often feel unclear later\n"
            "• Rahu FAVOURS: technology, foreign work, media, novel categories, entrepreneurship in emerging fields\n"
            "• Rahu FIGHTS: traditional government service, ancestral businesses, classical priesthood, conservative sales\n"
            "• The three phases: Rahu-Jupiter about 5 years, Saturn-Mercury-Ketu-Venus about 9 years 5 months, Sun-Moon-Mars about 3 years 5 months (18 in all)\n"
            "• Safe remedies: Rahu Beej mantra (18,000 count target), Durga worship, pilgrimage, black-gram charity\n"
            "• NEVER wear hessonite (gomedh) without full chart consultation"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="santan-prapti-children-in-kundli",
        title="Santan Prapti: 7 Chart Signals for Children Delay in Your Kundli",
        summary="Children delayed or difficulty conceiving? Classical Vedic astrology reads the question through 7 specific chart signals — 5th house and its lord, Jupiter as karaka of progeny, Saptamsa (D-7) divisional chart, current Dasha, afflictions to the 5th, dispositor patterns, and remedy patterns. Honest framing on how to combine astrology with modern fertility care.",
        seo_title="Santan Prapti: 7 Kundli Signals for Children Delay",
        seo_description="Children delayed in your kundli? 7 Vedic chart signals — 5th house, Jupiter, Saptamsa (D-7), Dasha windows — read alongside modern fertility care.",
        category="Life Questions",
        hero_image="/static/learn/santan-prapti-children-in-kundli/hero.svg",
        read_time="13 min",
        last_updated="2026-07",
        related=("guru-jupiter-in-vedic-astrology", "jupiter-remedies", "pitru-dosh", "marriage-delayed"),
        faqs=(
            {
                "q": "How do I know if my chart shows Santan Prapti delay?",
                "a": "Check three primary signals: (1) Is your 5th house lord in a dusthana (6th, 8th, 12th house)? (2) Is Jupiter — the karaka of children — weak, combust, debilitated in Capricorn, or in the 6th/8th/12th without benefic support? (3) Is the 5th house occupied by Ketu, Rahu, or Saturn without Jupiter's aspect? If two or more signals apply, classical Vedic tradition reads this as a genuine delay pattern that argues for both classical remedy AND a consultation with a fertility specialist if you have been trying for over a year. Generate your free Janma Kundli on Shubh Bhagya to check specific positions.",
            },
            {
                "q": "Does Ketu in the 5th house mean I will have no children?",
                "a": "No — this is a common online over-reading, not classical astrology. Ketu in the 5th typically indicates one of several patterns: a first-child conception that requires effort while later children (if the couple chooses) come more easily; a soul who fulfils the 5th-house karma through adoption or step-parenting; or a specific karmic detachment from conventional family formation that the person themselves resonates with. Ketu in the 5th is a signal for classical remedy (Ganesha worship is the classical Ketu remedy) and for fertility consultation if you are trying. It is not a verdict.",
            },
            {
                "q": "What is Saptamsa (D-7) and why does it matter for children?",
                "a": "The Saptamsa is a divisional chart specifically for progeny — each 30° sign is divided into 7 parts of about 4°17' each. Classical Vedic tradition holds the D-7 as the primary reference for children questions, often more decisive than the D-1 5th house alone. The D-7 reveals number of children (though classical counts were written for pre-modern families and need softening), quality of the parent-child relationship, and fertility difficulty patterns. When the D-7 Ascendant lord is in a dusthana AND the D-1 5th house is afflicted, the classical two-signal difficulty pattern argues most strongly for combining astrological remedy with medical support.",
            },
            {
                "q": "When will I conceive according to my Dasha?",
                "a": "Children in classical Vedic tradition tend to arrive during specific Vimshottari Dasha windows — most often when the Antardasha of the 5th lord, the 9th lord (dharmic progeny), or Jupiter is running. Many 'why aren't we conceiving' questions turn out to involve a Dasha whose ruling planet has no relationship to progeny themes. When that Dasha ends and a children-relevant planet takes over, the window opens. Check your Dasha panel to see which Antardasha you are in and when your next Jupiter or 5th-lord Antardasha begins.",
            },
            {
                "q": "Should I do an expensive Santan Prapti puja to fix children delay?",
                "a": "Be cautious of a very large quote for a 'santan nivaran' ceremony: we hold no source for what a fair price is, so ask what it covers. Simple practices people use (practice, not a held book) include Santan Gopala mantra recitation, Jupiter propitiation (Thursday fasting, yellow flowers, feeding brahmins), Krishna Balgopala worship, and worship of the deity ruling your 5th lord. If a Pitru pattern is also present, honouring ancestors through Shraddha helps.",
            },
            {
                "q": "Can Vedic remedies replace IVF or fertility treatment?",
                "a": "No — be cautious of any practitioner who tells you otherwise. Astrology sits alongside (our view), not instead of, appropriate medicine. Modern fertility diagnostics identify treatable causes (hormonal, tubal, sperm quality, ovulation timing) that no chart reading can substitute for. The couples we see with the best outcomes usually do both: they work with a good doctor AND they engage classical practices for the 5th house and Jupiter. The two lenses together produce the best results — the doctor reads biology, the chart reads karmic weather, and both matter.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7 chart signals for children delay: weak 5th house/lord, Jupiter (progeny karaka) afflicted, Saptamsa (D-7) weak, current Dasha unfavorable, 5th lord in dusthana, Ketu in 5th (spiritual detachment), Rahu in 5th (adoption/unconventional)\n'
            '• 5th house = children in general; D-7 Saptamsa = the deep truth of progeny\n'
            '• Jupiter is the primary progeny karaka — his position + condition heavily determines the picture\n'
            '• Timing: children often arrive during Jupiter Dasha or 5th-lord Dasha or beneficial transit to 5th\n'
            '• Chart shows tendency — combine with modern fertility care; astrology does NOT replace medical evaluation\n'
            '• Safe remedies: Santan Gopal mantra, Krishna worship, help children in need, Thursday practices\n'
            '• NEVER promise a specific timeline — anxious couples need hope grounded in honest limits, not false certainty'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="chronic-health-issues-kundli",
        title="Chronic Health Issues in the Kundli: 7 Chart Signals to Check",
        summary="Recurring health issues that keep coming back? Classical Vedic astrology reads the karmic side of health through 7 chart signals — Ascendant lord (constitution), 6th house (Roga Bhava), 8th house (chronic conditions), planetary karakas and dhatu rulership, current Dasha, Sade Sati and Ashtama Shani transits, and the Kalapurusha body-region mapping. Honest framing throughout — always alongside a doctor, never instead of one.",
        seo_title="Chronic Health in the Kundli: 7 Vedic Chart Signals",
        seo_description="Recurring health issues? 7 Vedic chart signals — 6th house, 8th house, planetary karakas, Sade Sati — read alongside medical care, never instead of it.",
        category="Life Questions",
        hero_image="/static/learn/chronic-health-issues-kundli/hero.svg",
        read_time="14 min",
        last_updated="2026-07",
        related=("shani-saturn", "sade-sati", "saturn-remedies", "jupiter-remedies"),
        faqs=(
            {
                "q": "Can Vedic astrology diagnose my illness?",
                "a": "No. Vedic astrology does not diagnose disease — that is a doctor's job, and any practitioner claiming otherwise is not practicing classical tradition. What Vedic astrology can do is describe patterns: which body regions your chart flags as vulnerable, which Dasha windows historically correlate with health themes surfacing, and which classical practices support the specific afflicted karaka in your chart. Astrology reads karmic weather; medicine reads biology. Use them together, never one instead of the other. If a practitioner tells you to skip a doctor because a remedy will handle it, walk away.",
            },
            {
                "q": "Which house shows disease in Vedic astrology?",
                "a": "The 6th house (Roga Bhava) is the primary house of daily illness, infection, and immune-system function. The 8th house is the house of chronic conditions, hidden illness, and longevity. The Ascendant and its lord describe the underlying constitution. A complete health reading always considers all three together, plus the planetary karakas (Sun for vitality/bones, Moon for blood/mental, Mars for injury/inflammation, Mercury for skin/nervous system, Saturn for chronic conditions) and the current Dasha. No single house tells the whole story.",
            },
            {
                "q": "What is Ashtama Shani and how does it affect health?",
                "a": "Ashtama Shani is Saturn's roughly 2.5-year transit through the 8th sign from your natal Moon. Classical Vedic tradition holds this as one of the more health-active transit periods — the 8th being the house of chronic conditions and longevity, Saturn being the karaka of both. Ashtama Shani does not mean illness is certain. It means the period is one to invest in preventive care, sleep hygiene, and honest engagement with any nagging symptoms rather than pushing through. Combined with Sade Sati (Saturn transiting the sign before / of / after natal Moon), it forms one of the longest health-active transit windows of a life.",
            },
            {
                "q": "How does dhatu rulership work for health readings?",
                "a": "Each visible graha rules a specific body tissue in classical Vedic tradition: Sun rules bones, Moon rules blood and body fluids, Mars rules marrow (and muscles in some readings), Mercury rules skin and nervous system, Jupiter rules fat and liver, Venus rules the reproductive system, Saturn rules muscles and joints. When a planet is afflicted in your chart — combust, debilitated, in a dusthana, or heavily aspected by malefics — the tissue it rules is often the site of recurring health themes. Combine the dhatu map with the Kalapurusha body-region map (each rashi rules a body region) for the most decisive reading.",
            },
            {
                "q": "Can classical remedies really help with chronic illness?",
                "a": "Classical remedies work at the karmic-support layer, not the biological one. Practices like the Mahamrityunjaya Mantra (for general health and longevity), Dhanvantari worship (the deity of Ayurveda), Vishnu worship (Saturn's classical deity), planet-specific mantras and fasting all support the karmic weather around a condition. They do not replace medication, surgery, or specialist care. What we see with patients who engage both: the medical treatment holds its ground more reliably, the emotional side of the illness feels less isolating, and lifestyle discipline (which the remedies embed) supports the biological outcome. Both lenses matter — use them together.",
            },
            {
                "q": "Should I wear a gemstone to fix my health?",
                "a": "Only after a proper chart consultation — never on general advice. Health-related gemstone prescriptions are the highest-risk category in gemstone remedy: yellow sapphire (Jupiter) can worsen certain metabolic patterns if Jupiter is a functional malefic for your Ascendant; blue sapphire (Saturn) can destabilise a chart quickly if worn wrongly; red coral (Mars) can amplify inflammatory patterns. Safer classical alternatives that require no chart consultation: Mahamrityunjaya Mantra (universal health mantra), Dhanvantari worship, planet-appropriate weekday practices, and — always — competent medical care. Never treat a gemstone as a substitute for a doctor's visit.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7 chart signals: weak Lagna lord, afflicted 6th house/lord, afflicted 8th house/lord, malefics in 1st, weak Sun (vitality) or Moon (fluids), Sade Sati impact, current Rahu/Ketu Mahadasha\n'
            '• Specific illness types per planet: Sun (heart, eyes, bones), Moon (mind, fluids, chest), Mars (blood, muscle, inflammation), Mercury (nerves, skin), Jupiter (liver, obesity, diabetes), Venus (kidneys, reproductive), Saturn (chronic, joints, teeth), Rahu (mysterious/toxin-related), Ketu (undiagnosed/karmic)\n'
            '• Kundli suggests SUSCEPTIBILITY — does not diagnose disease; always consult a doctor\n'
            '• Timing: chronic conditions often flare in Sade Sati peak, Saturn/Rahu Mahadashas, or Antardasha of afflicted 6th/8th lord\n'
            '• Safe remedies: strengthen Lagna lord + Sun/Moon; genuine karmic-cleansing practices; NEVER replace medical care with astrology\n'
            "• Caution: be cautious of anyone promising a cure"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="gajakesari-yoga",
        title="Gajakesari Yoga: The Elephant-Lion Combination of Fame and Wisdom",
        summary="Gajakesari Yoga forms when Jupiter sits in a quadrant from the Moon with benefic support. Classical texts call it a key yoga for ever-lasting fame, wealth, intelligence, and character. Learn how to check for it in your chart and what it actually produces.",
        seo_description="Gajakesari Yoga forms when Jupiter is in a quadrant from the Moon with benefic support. Classical texts call it a key yoga for fame and wealth.",
        category="Yogas",
        hero_image="/static/learn/gajakesari-yoga/hero.svg",
        read_time="8 min",
        related=("panch-mahapurush-yoga", "guru-jupiter-in-vedic-astrology", "chandra-moon-in-vedic-astrology"),
        faqs=(
            {
                "q": "How do I know if I have Gajakesari Yoga in my chart?",
                "a": "Check three things: (1) Is Jupiter in a quadrant from your Moon (the 1st, 4th, 7th, or 10th sign counted from Moon's sign)? (2) Is Jupiter well-placed — not debilitated (Capricorn), not combust (within 11° of Sun), not in enemy signs like Gemini or Virgo? (3) Is another benefic (Mercury, Venus, or waxing Moon) aspecting or conjoining Jupiter? If all three yes, you have functional Gajakesari Yoga. Generate your free Janma Kundli on Shubh Bhagya to check specific positions.",
            },
            {
                "q": "What does 'Gajakesari' actually mean?",
                "a": "The name combines two Sanskrit words: gaja (elephant) and kesari (lion). Both are royal animals in Vedic imagery — the elephant for wisdom, strength, and dignity; the lion for courage, leadership, and command. The yoga carries the combined qualities of both: wise dignity paired with commanding presence.",
            },
            {
                "q": "Why doesn't everyone with Gajakesari Yoga become famous?",
                "a": "Three honest reasons: (1) Magnitude matters — a Gajakesari where Jupiter is debilitated or combust is a very different animal from one where Jupiter is exalted in Cancer in the 10th house. Both are technically Gajakesari; only one produces the classical results. (2) Dashas time the effect — the yoga tends to manifest strongly during Jupiter or Moon Mahadashas. (3) Choices matter — the yoga gives capacity for wisdom/teaching/counselling work; if the person doesn't engage those domains, potential goes unused.",
            },
            {
                "q": "What kind of fame does Gajakesari Yoga produce?",
                "a": "Not fleeting viral celebrity — that comes from other yogas. Gajakesari produces durable respect that outlasts a career, sometimes outlasts a lifetime. Teachers remembered by generations, writers whose books stay in print, community leaders whose names are invoked years after their death — these charts often show Gajakesari. The fame is character-based, not attention-based.",
            },
            {
                "q": "Can Gajakesari Yoga cancel bad yogas?",
                "a": "Strong Gajakesari with Jupiter well-placed can significantly mitigate difficult yogas like Manglik, Sade Sati's harsher phases, and even some doshas. But it doesn't fully cancel them — a person with Gajakesari + strong Manglik will still experience Manglik effects, just with more grace and better outcomes than they would without Jupiter's blessing. Vedic astrology doesn't work by simple addition/subtraction; it's a woven pattern where every yoga colours every other.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Formation: Jupiter in a kendra (1/4/7/10) from Moon (or from Lagna in some traditions)\n'
            "• 'Elephant-Lion' combination — the strength of the elephant (Jupiter/wisdom) meets the courage of the lion (Moon/mind)\n"
            '• Classical effects: fame, wealth, intelligence, favour from authorities, respected reputation\n'
            '• Requires additional conditions: Jupiter not debilitated/combust, benefic association helps\n'
            '• Search-intent note: heavily searched — real classical yoga but often oversold as guaranteed success\n'
            '• Timing: activates in Jupiter or Moon Mahadasha/Antardasha'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="panch-mahapurush-yoga",
        title="Panch Mahapurush Yoga: The Five Great Person Combinations",
        summary="Panch Mahapurush Yoga is a group of five classical yogas — Ruchaka (Mars), Bhadra (Mercury), Hamsa (Jupiter), Malavya (Venus), Sasa (Saturn). Each forms when its planet sits in a quadrant from Lagna in own or exaltation sign. Each produces a distinctive type of greatness.",
        seo_description="Panch Mahapurush: Ruchaka (Mars), Bhadra (Mercury), Hamsa (Jupiter), Malavya (Venus), Sasa (Saturn). Each forms in a Lagna quadrant, in own or exalted sign.",
        category="Yogas",
        hero_image="/static/learn/panch-mahapurush-yoga/hero.svg",
        read_time="9 min",
        related=("gajakesari-yoga", "the-9-grahas-overview", "guru-jupiter-in-vedic-astrology"),
        faqs=(
            {
                "q": "What are the five Panch Mahapurush Yogas?",
                "a": "The five are: (1) Ruchaka Yoga — Mars in kendra in Ar/Sc/Cp; (2) Bhadra Yoga — Mercury in kendra in Ge/Vi; (3) Hamsa Yoga — Jupiter in kendra in Sg/Pi/Cn; (4) Malavya Yoga — Venus in kendra in Ta/Li/Pi; (5) Sasa Yoga — Saturn in kendra in Cp/Aq/Li. 'Kendra' = 1st, 4th, 7th, or 10th house from your Ascendant (Lagna). Each yoga produces a great person dominated by that planet's tattva (fire/earth/ether/water/air).",
            },
            {
                "q": "Why only these five planets? Where are Sun and Moon?",
                "a": "The rule requires the planet in own OR exaltation sign. Sun owns only Leo; Moon owns only Cancer. The 'tarah grahas' (star planets: Mars, Mercury, Jupiter, Venus, Saturn) each own two signs plus an exaltation sign, giving them three options for forming the yoga. Sun and Moon each have only two options (own + exaltation), and are classified as luminaries not tarah grahas. Rahu and Ketu are shadow planets that don't traditionally own signs.",
            },
            {
                "q": "How do I check for Panch Mahapurush Yogas in my chart?",
                "a": "Generate your free Janma Kundli on Shubh Bhagya. Look at your Ascendant sign — the signs sitting in your 1st, 4th, 7th, and 10th houses are your kendras. Then check each of the 5 tarah grahas — is any of them sitting in one of your kendras AND in its own or exalted sign? Every 'yes' is a Mahapurush Yoga present. It's possible to have multiple — the emperor Akbar had both Malavya and Sasa in his 1st house (Libra Ascendant).",
            },
            {
                "q": "What kind of 'greatness' does each yoga produce?",
                "a": "Ruchaka (Mars) — martial leaders, entrepreneurs, athletes, surgeons; fiery courage. Bhadra (Mercury) — scholars, writers, systematic craftsmen; earthy intellect. Hamsa (Jupiter) — sages, teachers, judges, counsellors; ethereal wisdom. Malavya (Venus) — artists, musicians, luxury-industry leaders; watery beauty. Sasa (Saturn) — long-serving executives, monks, explorers; airy endurance. Each produces distinctly different lives.",
            },
            {
                "q": "Does having a Panch Mahapurush Yoga guarantee wealth or fame?",
                "a": "No. These yogas describe a specific quality of personality — not a guaranteed outcome. Whether the quality translates into worldly recognition depends on other factors: the strength of the yoga-forming planet, the dashas, the aspects, and the person's own choices. Also, the yoga's effects concentrate during the Mahadasha and Antardasha of the yoga-forming planet, not throughout life. A Ruchaka native experiences Mars-greatness most vividly during Mars Mahadasha (7 years).",
            },
            {
                "q": "Can I have more than one Panch Mahapurush Yoga?",
                "a": "Yes — and it happens more often than people think. Because the rule requires each planet in own/exaltation in a kendra, someone with multiple planets well-placed in kendras can carry two, three, or (very rarely) more of these yogas simultaneously. Akbar had Malavya and Sasa both in his first house. When multiple mahapurush yogas combine, read them as complementary aspects of a many-sided greatness, not as competing forces.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• The 5 'Great Person' yogas — each formed by one of the 5 non-luminary planets in own/exalted sign in a kendra (1/4/7/10)\n"
            '• Ruchaka (Mars): Aries/Scorpio/Capricorn in kendra — courage, leadership, victory\n'
            '• Bhadra (Mercury): Gemini/Virgo in kendra — learning, eloquence, business acumen\n'
            '• Hamsa (Jupiter): Sagittarius/Pisces/Cancer in kendra — wisdom, dharma, scholarly fame\n'
            '• Malavya (Venus): Taurus/Libra/Pisces in kendra — beauty, luxury, artistic success, marital happiness\n'
            '• Sasa (Saturn): Capricorn/Aquarius/Libra in kendra — discipline, leadership of multitudes, longevity\n'
            '• Each grants LIFELONG signature qualities of that planet — not period-bound'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="pitru-dosh",
        title="Pitru Dosh: What It Really Means, How to Check, and Classical Remedies",
        summary="A clear, honest guide to Pitru Dosh — the classical Vedic idea that unresolved ancestral karma can show up as recurring blockages. Covers the real classical basis, the online exaggerations, and the traditional remedies including their honest limits.",
        seo_title="Pitru Dosh: What It Means, How to Check, Classical Remedies",
        seo_description="A clear, honest guide to Pitru Dosh — the classical idea that unresolved ancestral karma can show up as recurring blockages, and its remedies.",
        category="Doshas",
        hero_image="/static/learn/pitru-dosh/hero.svg",
        read_time="9 min",
        related=("kaal-sarp-dosh", "manglik-dosh", "surya-sun-in-vedic-astrology", "santan-prapti-children-in-kundli"),
        faqs=(
            {
                "q": "How do I know if I have Pitru Dosh in my chart?",
                "a": "The strongest classical signal is Sun conjunct or aspected by Rahu/Ketu, especially in the 9th house (the father's house). Also check whether your 9th house lord sits in the 6th, 8th, or 12th house, or whether malefics occupy the 9th without any benefic aspect. Generate your free Janma Kundli on Shubh Bhagya to see your planetary positions. Important: having one of these combinations does NOT automatically mean catastrophic Pitru Dosh — classical assessment includes checking benefic protection (Jupiter's aspect often shields the 9th house even when malefics are present).",
            },
            {
                "q": "Is Pitru Dosh in the classical Vedic texts, or is it a modern idea?",
                "a": "Both, partially. Pitru Dosh appears in some classical compilations and is heavily emphasised in later folk Hindu practice, but it is less systematic in the core classical Vedic canon (Brihat Parashara Hora Shastra, Phaladeepika, Jataka Parijata) than Mangal Dosh or Sade Sati. What's definitely classical: Sun conjunct or aspected by Rahu/Ketu weakens the Sun's karakas (father, authority, health, ego). What's more folk than classical: the specific label 'Pitru Dosh' with elaborate remedy schedules. We treat this as respected tradition rather than pure scripture.",
            },
            {
                "q": "What are the classical remedies for Pitru Dosh?",
                "a": "The core classical remedies focus on acknowledgment and offering rather than payment: (1) Pitru Paksha shraaddha during the annual 16-day fortnight (typically September-October); (2) Tarpana (water offerings) on Amavasya days, especially Mahalaya Amavasya; (3) Feeding the poor, cows, or crows in ancestors' names; (4) Visits to Gaya, Prayag, or Haridwar for pinda-daan; (5) Family memorials or dedicating charitable work to ancestors. Be cautious of a very large quote for a 'Pitru Dosh nivaran puja': we hold no source for what a fair price is, so ask what it covers.",
            },
            {
                "q": "Does Pitru Dosh mean I cannot have children or succeed?",
                "a": "No. Pitru Dosh represents difficulty, not impossibility. Many highly successful people have chart patterns that classical texts would label Pitru Dosh — they've simply worked with the pattern rather than being defeated by it. Common manifestations include difficulty having children, recurring career blockages despite genuine effort, unexplained family disputes across generations, and financial patterns of 'almost prospering' that keep collapsing. These are signals to work with, not sentences.",
            },
            {
                "q": "Does Pitru Dosh mean my ancestors are angry at me?",
                "a": "No — this is a common misreading. The classical model is karmic-mechanical, not vengeful. Ancestors don't punish; unresolved karmic patterns simply carry forward until worked through. The Pitri Paksha rituals aren't about appeasing angry spirits — they're about consciously acknowledging what was inherited, so the pattern can be understood and transformed. The genuine work is usually psychological too: understanding family patterns, having difficult conversations with living relatives, and choosing to break inherited cycles by conscious action.",
            },
            {
                "q": "When is Pitru Paksha 2026?",
                "a": "Pitru Paksha 2026 runs from Bhadrapada Purnima to Ashwina Amavasya — approximately mid-September to early October 2026 (exact dates vary by lunar calendar; check a Panchang for your specific timings). The Mahalaya Amavasya (the final day, considered the most powerful Pitri offering day of the year) is the peak. This is the traditional time for shraaddha ceremonies, tarpana, and feeding the poor in ancestors' names.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Ancestral-karma dosha — indicated by Sun-Rahu, Sun-Saturn, or 9th house afflictions\n'
            '• Effects: unresolved father-line issues, delayed progeny, career obstruction, financial instability, family peace disruption\n'
            '• Classical identification: 9th lord in dusthana (6/8/12), Sun conjunct/aspected by malefics in 9th\n'
            '• Genuine remedy = actual ancestor honoring, not fear-based puja packages\n'
            "• Safe practices: Amavasya (new moon) tarpan, feeding brahmins/needy in ancestors' names, Gaya Shraddha (once in lifetime)\n"
            '• Every chart with 9th-house affliction is NOT Pitru Dosh — check family history + Dasha context\n'
            '• Caution: we hold no source for what a fair price is; be cautious of a very large puja quote'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="hasta-nakshatra",
        title="Hasta Nakshatra: Savitar's Skilled Hand — The Healer, The Craftsman",
        summary="Hasta is the thirteenth nakshatra — Virgo 10°00'–23°20'. Ruled by the Moon with Savitar (the Sun as inspirer) as its deity, symbolised by an open palm. Hasta natives are the skilled hands of the zodiac — dexterous, healing, quietly capable.",
        seo_title="Hasta Nakshatra: Savitar's Skilled Hand, Healer, Craftsman",
        seo_description="Hasta is the thirteenth nakshatra — Virgo 10°00'–23°20'. Ruled by the Moon with Savitar (the Sun as inspirer) as its deity, symbolised by an open palm.",
        category="Nakshatras",
        hero_image="/static/learn/hasta-nakshatra/hero.svg",
        read_time="8 min",
        related=("uttara-phalguni-nakshatra", "chandra-moon-in-vedic-astrology", "chitra-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Hasta nakshatra?",
                "a": "Your Moon needs to sit between 10°00' and 23°20' of Virgo in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya to see your Moon position. Hasta natives always have the Moon as their first Mahadasha (10 years), producing a distinctive mother-shaped early childhood.",
            },
            {
                "q": "Who is Savitar, the deity of Hasta?",
                "a": "Savitar is one of the oldest and most sacred deities in the Vedas — the aspect of the Sun that inspires and awakens human awareness. The Gayatri Mantra, one of the most powerful classical prayers, is addressed to Savitar. What Savitar inspires, the human being executes with their hands. This is the Hasta connection — divine inspiration delivered through the physical hand.",
            },
            {
                "q": "What careers suit Hasta natives?",
                "a": "Medicine (especially surgery, physiotherapy, dentistry, obstetrics), massage and bodywork, craft trades (carpentry, jewellery-making, tailoring, watchmaking, luthiery), culinary arts, fine arts (painting, calligraphy, sculpture, ceramics), teaching young children, astrology and palmistry (Hasta is the classical nakshatra of hand-reading), magic and illusion (sleight-of-hand is literal Hasta work). Hasta natives struggle in purely abstract intellectual roles with no physical outlet.",
            },
            {
                "q": "What is the shadow side of Hasta?",
                "a": "Perfectionism. The skill-orientation can tip into never-being-satisfied-with-the-work. Combined with Virgo's already-critical mind, Hasta natives can drive themselves and collaborators hard trying to reach a standard that keeps moving. The Moon rulership softens this — the mature Hasta learns that 'good enough, delivered with warmth' often serves people better than 'perfect, delivered late'.",
            },
            {
                "q": "Which nakshatras match well with Hasta?",
                "a": "By Ashtakoot Guna Milan: best matches are Deva-gana partners with Adi or Madhya nadi — Ashwini (Adi), Punarvasu (Adi), Pushya (Madhya — often cited as classical strong Hasta partner), Anuradha (Madhya). Same-Antya-nadi partners (Krittika, Rohini, Ashlesha, Magha, Swati, Uttara Ashadha, Shravana, Revati) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 13th of 27. Span: Virgo 10°-23°20'. Lord: Moon\n"
            '• Symbol: hand. Deity: Savitar (sun as inspirer, giver of skill)\n'
            '• Nature: skilled hand, craftsmanship, healing touch, precise work, cleverness, dexterity\n'
            '• Strong signature: craftsman, surgeon, artisan, chef, magician, healer, IT/coding\n'
            '• Shadow: manipulative cleverness, restlessness, thievery (in shadow expression), nervousness'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="chitra-nakshatra",
        title="Chitra Nakshatra: Vishvakarma's Dazzling Jewel",
        summary="Chitra is the fourteenth nakshatra — Virgo 23°20' to Libra 6°40'. Ruled by Mars with Vishvakarma (the divine architect) as its deity, symbolised by a bright pearl or gem. Chitra natives are the striking designers — beautiful, constructive, magnetic.",
        seo_description="Chitra is the fourteenth nakshatra — Virgo 23°20' to Libra 6°40'. Ruled by Mars with Vishvakarma as its deity, symbolised by a bright pearl or gem.",
        category="Nakshatras",
        hero_image="/static/learn/chitra-nakshatra/hero.svg",
        read_time="8 min",
        related=("hasta-nakshatra", "mangal-mars-in-vedic-astrology", "swati-nakshatra", "pushya-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Chitra nakshatra?",
                "a": "Your Moon needs to sit between 23°20' Virgo and 6°40' Libra. Chitra straddles two signs — the first two padas are in Virgo (precise, service-oriented), the last two in Libra (aesthetic, relational). Generate your free Janma Kundli on Shubh Bhagya to see your Moon position. Chitra natives always have Mars as their first Mahadasha (7 years).",
            },
            {
                "q": "Who is Vishvakarma, the deity of Chitra?",
                "a": "Vishvakarma is the classical divine craftsman — the one who designed and built everything from the palaces of the gods to Indra's weapons to the golden city of Lanka. His name literally means 'the maker of all', and he holds patronage over every trade that shapes raw material into something beautiful and functional. As Chitra's deity, he gives the nakshatra its quality of seeing design possibility in whatever is present.",
            },
            {
                "q": "Why does 'chitra' mean 'picture'?",
                "a": "The Sanskrit word chitra is still used in modern Indian languages (Hindi, Marathi, Tamil, etc.) to mean 'picture', 'image', or 'painting'. This isn't accidental — the nakshatra name specifically evokes visual composition, the arrangement of elements into something the eye finds beautiful. Chitra natives usually have a strong instinct for visual arrangement, whether or not they work professionally in visual arts.",
            },
            {
                "q": "What careers suit Chitra natives?",
                "a": "Architecture and interior design (Vishvakarma's direct portfolio), fashion and jewellery design, visual arts (painting, photography, graphic design), film (especially cinematography and production design), engineering and construction, fine crafts (metalwork, ceramics, glassblowing), landscape design, cosmetics and aesthetics. Chitra natives struggle in purely administrative roles with no design element.",
            },
            {
                "q": "Which nakshatras match well with Chitra?",
                "a": "By Ashtakoot Guna Milan: best matches are Rakshasa-gana partners with Adi or Antya nadi — Vishakha (Antya — often specifically cited as classical Chitra partner, both Rakshasa with different nadi), Jyeshtha (Adi), Mula (Adi), Ashlesha (Antya). Same-Madhya-nadi partners (Bharani, Mrigashira, Pushya, Purva Phalguni, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 14th of 27. Span: Virgo 23°20' - Libra 6°40'. Lord: Mars\n"
            '• Symbol: dazzling jewel / pearl. Deity: Vishvakarma (celestial architect)\n'
            '• Nature: dazzling beauty, artistic brilliance, structural/architectural design, striking presence\n'
            '• Strong signature: architect, designer, fashion, jewellery, engineering, film-industry visual work\n'
            '• Shadow: vanity, superficial focus on appearance, unstable emotions, drama-seeking'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="swati-nakshatra",
        title="Swati Nakshatra: The Self-Going Wind — Independence and Diplomatic Grace",
        summary="Swati is the fifteenth nakshatra — Libra 6°40'–20°00'. Ruled by Rahu with Vayu (wind) as its deity, symbolised by a young shoot swaying in the breeze. Swati natives are the independents — self-directed, diplomatic, refusing to be tied down.",
        seo_description="Swati is the fifteenth nakshatra — Libra 6°40'–20°00'. Ruled by Rahu with Vayu (wind) as its deity, symbolised by a young shoot swaying in the breeze.",
        category="Nakshatras",
        hero_image="/static/learn/swati-nakshatra/hero.svg",
        read_time="8 min",
        related=("chitra-nakshatra", "rahu-in-vedic-astrology", "vishakha-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Swati nakshatra?",
                "a": "Your Moon needs to sit between 6°40' and 20°00' of Libra in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya to see your Moon position. Swati natives always have Rahu as their first Mahadasha (18 years, the third-longest Mahadasha after Venus and Saturn), producing a distinctive Rahu-shaped early life — unusual family circumstances, international influences, or early independence.",
            },
            {
                "q": "Who is Vayu, the deity of Swati?",
                "a": "Vayu is one of the five great Vedic elemental deities (with Agni/fire, Varuna/water, Prithvi/earth, Akasha/space). But Vayu is distinctive: the wind cannot be held, cannot be tied down, cannot be permanently owned. It moves where it wishes, fills what needs filling, withdraws when the moment passes. This is Swati's essential quality — attachment causes suffering, and the moment something starts to own the Swati native rather than the other way around, an internal Vayu-quality rises and starts looking for the exit.",
            },
            {
                "q": "What does the 'coral' symbolism mean for Swati?",
                "a": "Some classical texts give Swati a secondary symbol: coral. Coral self-forms in the sea — it doesn't need a template, an architect, or an external framework. It builds itself into beautiful shapes according to its own inner rules. This is the deeper Swati message: independent doesn't mean rootless; it means self-directed. The Swati native, like coral, has an internal ordering principle that doesn't need external validation.",
            },
            {
                "q": "What careers suit Swati natives?",
                "a": "Diplomacy and international relations, business (especially trade, import/export, brokerage — Swati is classically strong for commerce), law (especially mediation and arbitration), consulting and advisory work, aviation and shipping (literal Vayu portfolio), freelancing, music (especially wind instruments and voice work — Vayu rules breath), journalism and translation. Swati natives struggle in rigid corporate hierarchies with no autonomy.",
            },
            {
                "q": "What is the shadow side of Swati?",
                "a": "Rootlessness. The independence quality can tip into chronic inability to commit — to relationships, careers, places, or communities. Swati natives sometimes discover in mid-life that they haven't built deep roots anywhere, and the wind that seemed liberating starts to feel lonely. Classical remedy: distinguish between healthy self-direction and reflexive avoidance of anything that might bind.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 15th of 27. Span: Libra 6°40'-20°. Lord: Rahu\n"
            '• Symbol: young shoot bending in wind / coral. Deity: Vayu (god of wind)\n'
            '• Nature: independent, self-going, diplomatic, adaptable, learning through movement, restlessness\n'
            '• Strong signature: diplomat, trader, business, mediator, independent consultant, foreign trade\n'
            '• Shadow: isolation, over-independence, indecisive, restlessness that never settles'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="magha-nakshatra",
        title="Magha Nakshatra: The Royal Throne of the Ancestors",
        summary="Magha is the tenth nakshatra — Leo 0°00'–13°20'. Ruled by Ketu with the Pitris (ancestors) as its deities, symbolised by the royal throne. Magha natives carry the classical weight and grace of inherited authority — dignified, ancestrally-carried, quietly royal.",
        seo_description="Magha is the tenth nakshatra — Leo 0°00'–13°20'. Ruled by Ketu with the Pitris (ancestors) as its deities, symbolised by the royal throne.",
        category="Nakshatras",
        hero_image="/static/learn/magha-nakshatra/hero.svg",
        read_time="8 min",
        related=("ashlesha-nakshatra", "ketu-in-vedic-astrology", "purva-phalguni-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Magha nakshatra?",
                "a": "Your Moon needs to sit between 0°00' and 13°20' of Leo in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya — the planetary table shows your Janma Nakshatra. Magha natives always have Ketu as their first Mahadasha (7 years), typically producing an unusually reflective/philosophical early childhood.",
            },
            {
                "q": "Who are the Pitris, the deities of Magha?",
                "a": "The Pitris are the collective ancestors of the family lineage — especially the paternal line back three generations (father, grandfather, great-grandfather). Vedic tradition places enormous weight on the Pitri connection. The annual Pitru Paksha (ancestor fortnight) is dedicated to offerings for the ancestors. Magha natives, more than any other nakshatra, carry ancestral weight directly — their successes and struggles often trace back to the family line more clearly than for others.",
            },
            {
                "q": "Why is Ketu the ruler of a throne-symbolised nakshatra?",
                "a": "The classical paradox: Magha's symbol is the throne (worldly authority) but its ruler is Ketu (dissolving the ego, moksha). Held together this is the Vedic recognition that true authority is inherited, not earned — the throne isn't yours in any personal sense. You sit on it because those before you sat on it. Your role is to hold it well and pass it on. Many Magha lives include a mid-life humbling that opens the door to spiritual maturity.",
            },
            {
                "q": "What careers suit Magha natives?",
                "a": "Leadership and executive roles (CEO, senior government, military command), family business succession, politics and public service, traditional profession with lineage (priesthood, classical arts), historical research and genealogy, antique dealing and heritage conservation, foundation and endowment stewardship. Magha natives struggle in startup-like environments requiring rapid pivots without institutional weight.",
            },
            {
                "q": "Which nakshatras match well with Magha?",
                "a": "By Ashtakoot Guna Milan: best matches are Rakshasa-gana partners with Adi or Madhya nadi — Jyeshtha (Adi), Chitra (Madhya), Mula (Adi). Same-Antya-nadi partners (Krittika, Rohini, Ashlesha, Swati, Uttara Ashadha, Shravana, Revati) lose 8 Nadi Kuta points. Deva-gana partners create Gana-Kuta friction as Magha's intensity can overwhelm the more refined Deva types.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 10th of 27. Span: Leo 0°-13°20'. Lord: Ketu\n"
            '• Symbol: royal throne. Deity: Pitrs (the ancestors)\n'
            '• Nature: royal lineage, ancestral pride, ceremonial authority, past-life inherited status\n'
            '• Strong signature: government service, ancestor-honouring roles, royal-family adjacent, ceremonial/religious authority\n'
            '• Shadow: entitlement, ancestral karma weight, arrogance, disconnection from present-life effort'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="purva-phalguni-nakshatra",
        title="Purva Phalguni Nakshatra: Bhaga's Bed of Delight",
        summary="Purva Phalguni is the eleventh nakshatra — Leo 13°20'–26°40'. Ruled by Venus with Bhaga (delight, luxury, patron of good fortune) as its deity, symbolised by the front legs of a bed. Purva Phalguni natives are the joyful creators — magnetic, artistic, deeply present to pleasure.",
        seo_description="Purva Phalguni is the eleventh nakshatra — Leo 13°20'–26°40'. Ruled by Venus with Bhaga as its deity, symbolised by the front legs of a bed.",
        category="Nakshatras",
        hero_image="/static/learn/purva-phalguni-nakshatra/hero.svg",
        read_time="8 min",
        related=("magha-nakshatra", "shukra-venus-in-vedic-astrology", "uttara-phalguni-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Purva Phalguni nakshatra?",
                "a": "Your Moon needs to sit between 13°20' and 26°40' of Leo. Generate your free Janma Kundli on Shubh Bhagya to see your Moon position and nakshatra. Purva Phalguni natives always have Venus as their first Mahadasha (20 years, the longest of all) — two decades of taste-and-art development shaping their early identity.",
            },
            {
                "q": "Who is Bhaga, the deity of Purva Phalguni?",
                "a": "Bhaga is one of the twelve Adityas (solar deities), the god of delight, luxury, marital happiness, and good fortune. His name is the root of the Sanskrit word 'bhagya' (fortune, destiny) — which is where Shubh Bhagya's own name comes from. Importantly: Bhaga rules the enjoyment of fortune, not the accumulation of it. A modest meal shared with joy honours Bhaga more than a lavish feast eaten grudgingly.",
            },
            {
                "q": "What does the 'front legs of a bed' symbol mean?",
                "a": "Classical texts break the bed symbol across the Phalguni pair: Purva Phalguni is the bed as a place of pleasure (where lovers meet, where creative dreams arise), while Uttara Phalguni is the same bed as a place of commitment (where marriage vows are consummated). Together they represent the classical Vedic vision of romantic love: pleasure and commitment held in a single frame.",
            },
            {
                "q": "What careers suit Purva Phalguni natives?",
                "a": "Performing arts (music, dance, theatre, cinema — Purva Phalguni is classically the strongest performance nakshatra), visual arts (painting, photography, fashion, jewellery design), hospitality (luxury hotels, fine dining, event planning), media and entertainment, wedding industry (bridal wear, wedding planning), romantic writing and poetry, sensory arts (perfumery, sommelierie, pastry). Purva Phalguni natives struggle in joyless corporate environments.",
            },
            {
                "q": "Which nakshatras match well with Purva Phalguni?",
                "a": "By Ashtakoot Guna Milan: Uttara Phalguni is often the classical strongest match — the two halves of the bed complete each other. Also good: Rohini (Antya nadi), Ardra (Adi nadi), Purva/Uttara Ashadha, Purva/Uttara Bhadrapada. Same-Madhya-nadi partners (Bharani, Mrigashira, Pushya, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 11th of 27. Span: Leo 13°20'-26°40'. Lord: Venus\n"
            '• Symbol: front legs of bed / hammock. Deity: Bhaga (god of delight, marriage, luck)\n'
            '• Nature: pleasure, comfort, romance, luxury, generous hospitality, creative expression\n'
            '• Strong signature: entertainment, arts, hospitality, romance/wedding industry, luxury goods, sales\n'
            '• Shadow: laziness, indulgence, superficial charm, pleasure-addicted'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="uttara-phalguni-nakshatra",
        title="Uttara Phalguni Nakshatra: Aryaman's Contract of Lasting Friendship",
        summary="Uttara Phalguni is the twelfth nakshatra — Leo 26°40' to Virgo 10°00'. Ruled by the Sun with Aryaman (patron of contracts, friendship, hospitality) as its deity, symbolised by the back legs of a bed. Uttara Phalguni natives are the reliable patrons — steadfast, generous, keepers of long promises.",
        seo_title="Uttara Phalguni Nakshatra: Aryaman's Contract of Friendship",
        seo_description="Uttara Phalguni is the twelfth nakshatra — Leo 26°40' to Virgo 10°00'. Ruled by the Sun with Aryaman as its deity, symbolised by the back legs of a bed.",
        category="Nakshatras",
        hero_image="/static/learn/uttara-phalguni-nakshatra/hero.svg",
        read_time="8 min",
        related=("purva-phalguni-nakshatra", "surya-sun-in-vedic-astrology", "hasta-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Uttara Phalguni nakshatra?",
                "a": "Your Moon needs to sit between 26°40' Leo and 10°00' Virgo. Uttara Phalguni straddles two signs — the first pada is in Leo (warm, generous), the last three padas are in Virgo (precise, service-oriented). Generate your free Janma Kundli on Shubh Bhagya to see your exact position. Uttara Phalguni natives always have the Sun as their first Mahadasha (6 years).",
            },
            {
                "q": "Who is Aryaman, the deity of Uttara Phalguni?",
                "a": "Aryaman is one of the twelve Adityas (solar deities), specifically the god of lasting bonds — sacred contracts of marriage, pledges of friendship, vows of patronage, covenants of hospitality between host and guest. Where Purva Phalguni's Bhaga governs the enjoyment of what is present, Aryaman governs the keeping of what has been promised. Classical Vedic society placed enormous weight on Aryaman's contracts.",
            },
            {
                "q": "Why is the Purva–Uttara Phalguni pairing classical?",
                "a": "The two Phalguni nakshatras complete each other's symbolism. Purva is the front legs of a bed (pleasure, where lovers meet); Uttara is the back legs (commitment, where they stay). Together they represent the Vedic vision of romantic love in a single frame. Consequently, Purva Phalguni + Uttara Phalguni pairing consistently ranks among the strongest Ashtakoot Guna Milan matches in classical literature.",
            },
            {
                "q": "What careers suit Uttara Phalguni natives?",
                "a": "Contract law (Aryaman's classical portfolio), HR and executive coaching, diplomatic and ambassadorial work, long-term project management, marriage/family therapy, nonprofit leadership, long-term-care medicine (geriatrics, family practice), family business steward roles. Uttara Phalguni natives struggle in fly-by-night startup work where reliability is treated as naive.",
            },
            {
                "q": "What is the shadow side of Uttara Phalguni?",
                "a": "Over-obligation. Because Uttara Phalguni natives take commitments so seriously, they can accumulate more than they can carry. The Aryaman quality can tip into codependence — carrying friends and family who should be carrying themselves. Classical remedy: the mature Uttara Phalguni learns to distinguish between commitments they've chosen and obligations others have assumed.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 12th of 27. Span: Leo 26°40' - Virgo 10°. Lord: Sun\n"
            '• Symbol: back legs of bed / hammock. Deity: Aryaman (god of contracts, friendship, patronage)\n'
            '• Nature: dependable partnership, contract-honouring, lasting friendship, humanitarian, patronage\n'
            '• Strong signature: law, marriage, non-profit leadership, HR/talent management, philanthropy\n'
            "• Shadow: over-committing, dependency on approval, boring reliability, judgement of others' unreliability"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="punarvasu-nakshatra",
        title="Punarvasu Nakshatra: The Return Home — Aditi's Boundless Renewal",
        summary="Punarvasu is the seventh nakshatra — Gemini 20°00' to Cancer 3°20'. Ruled by Jupiter with Aditi (mother of the gods) as its deity, symbolised by a quiver of arrows or a house. Punarvasu natives are the renewers — resilient, warm, wisdom-carrying, and always finding their way back.",
        seo_title="Punarvasu Nakshatra: The Return Home — Aditi's Renewal",
        seo_description="Punarvasu is the seventh nakshatra — Gemini 20°00' to Cancer 3°20'. Ruled by Jupiter with Aditi as its deity, symbolised by a quiver of arrows or a house.",
        category="Nakshatras",
        hero_image="/static/learn/punarvasu-nakshatra/hero.svg",
        read_time="8 min",
        related=("ardra-nakshatra", "guru-jupiter-in-vedic-astrology", "pushya-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Punarvasu nakshatra?",
                "a": "Your Moon needs to sit between 20°00' Gemini and 3°20' Cancer. Punarvasu spans two signs — the first three padas are in Gemini (airy communicative quality), the last pada is in Cancer (watery emotional-home). Generate your free Janma Kundli on Shubh Bhagya to see your exact Moon position. Punarvasu natives always have Jupiter as their first Mahadasha.",
            },
            {
                "q": "What does 'Punarvasu' actually mean?",
                "a": "Classical texts break it into two Sanskrit roots: punar (again) and vasu (wealth, goods, resources). Together: 'the return of the wealth'. This is unusual — most nakshatras are named after their symbol or character, but Punarvasu is named after its promise. What was lost will return. The Aditi-mothering quality carries through: whatever leaves Aditi's household eventually comes back.",
            },
            {
                "q": "What careers suit Punarvasu natives?",
                "a": "Teaching, writing, publishing (Jupiter's classical portfolio), counselling and mentoring, law (especially advisory), real estate and hospitality (the 'house' symbol taken literally), publishing and editing, travel writing and cultural bridging, restoration work (art, historical buildings, cultural revival). Punarvasu natives struggle in aggressive competitive environments where their Sattvic temperament is a liability.",
            },
            {
                "q": "What is the shadow side of Punarvasu?",
                "a": "'Over-return.' Sometimes Punarvasu natives go back to relationships, jobs, or patterns that shouldn't be revisited — attaching the recovery archetype to something that has genuinely completed its arc. The classical remedy is to honour the return-instinct but check with a trusted friend whether this particular return serves growth. Distinguishing 'coming home' from 'going back to what harmed me' is the key skill.",
            },
            {
                "q": "Which nakshatras match well with Punarvasu?",
                "a": "By Ashtakoot Guna Milan: best matches are Deva-gana partners with Madhya or Antya nadi — Pushya is often specifically cited (same gana, different nadi, complementary Jupiter–Saturn temperaments), Hasta (Antya), Anuradha (Madhya), Shravana (Antya), Revati (Antya). Same-Adi-nadi (Ashwini, Ardra, Hasta's Adi pada, Jyeshtha, Mula, Shatabhisha, Purva Bhadrapada) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 7th of 27. Span: Gemini 20° - Cancer 3°20'. Lord: Jupiter\n"
            '• Symbol: quiver of arrows / house. Deity: Aditi (boundless mother, mother of the gods)\n'
            '• Nature: return home, renewal, unconditional love, teaching, moral compass, philosophical\n'
            '• Strong signature: teacher, philosopher, ethical business, mother-figure roles, hospitality/lodging\n'
            "• Shadow: over-idealism, escapism to 'home', naive trust, philosophical arrogance"
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="pushya-nakshatra",
        title="Pushya Nakshatra: The Nourisher — Most Auspicious of the 27 (Except for Weddings)",
        summary="Pushya is the eighth nakshatra — Cancer 3°20' to 16°40'. Classical Vedic tradition ranks it the most auspicious nakshatra of the zodiac. Ruled by Saturn with Brihaspati (guru of the gods) as deity. Pushya natives are the quiet teachers and nourishers.",
        seo_description="Pushya is the eighth nakshatra — Cancer 3°20' to 16°40'. Classical tradition ranks it the most auspicious. Ruled by Saturn with Brihaspati as deity.",
        category="Nakshatras",
        hero_image="/static/learn/pushya-nakshatra/hero.svg",
        read_time="8 min",
        related=("punarvasu-nakshatra", "shani-saturn", "guru-jupiter-in-vedic-astrology"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Pushya nakshatra?",
                "a": "Your Moon needs to sit between 3°20' and 16°40' of Cancer in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya to see your Moon position and nakshatra. Pushya natives always have Saturn as their first Mahadasha — the second-longest of all Mahadashas at 19 years — which shapes their whole approach to life from childhood.",
            },
            {
                "q": "Why is Pushya called the most auspicious nakshatra?",
                "a": "The combination is unique: Saturn's discipline + Brihaspati's dharma + Deva gana refinement + Cancer's emotional depth. This collection of factors is more universally favourable than any other single nakshatra. Ancient muhurta rules use 'when the Moon is in Pushya' as the default good time for almost any auspicious activity — with one striking exception.",
            },
            {
                "q": "Why should you not marry during Pushya nakshatra?",
                "a": "This is Pushya's one classical exception. Muhurta texts explicitly exclude Pushya from wedding date suggestions. Reasons vary: some say because Pushya is Brihaspati's nakshatra and his grace prefers scholarly over romantic beginnings; others say Cancer's emotional intensity + Saturn's slowness makes for a heavy start to a marriage. Either way, muhurta calendars honour this exclusion. Every other kind of auspicious start is welcomed on Pushya days.",
            },
            {
                "q": "What careers suit Pushya nakshatra people?",
                "a": "Teaching (Brihaspati's portfolio), medicine and healthcare (nourishing/healing archetype), food and hospitality (chefs, nutritionists, dieticians), financial advising and wealth management (Saturn's discipline applied to protecting others' resources), priesthood and ritual work, agriculture and dairy (literal cow-udder symbolism), real estate, long-term project management. Pushya natives struggle in fast-moving glamour-industry work.",
            },
            {
                "q": "Which nakshatras match well with Pushya?",
                "a": "By Ashtakoot Guna Milan: Punarvasu-Pushya is a classical strong pairing (same Deva gana, different nadi, complementary Jupiter–Saturn temperaments). Also good: Ashwini (Adi nadi), Hasta (Antya), Shravana (Antya), Revati (Antya). Same-Madhya-nadi partners (Bharani, Mrigashira, Purva Phalguni, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada) lose 8 Nadi Kuta points.",
            },
            {
                "q": "What is 'Pushya Nakshatra shopping'?",
                "a": "A well-known Indian folk tradition: buying gold, silver, or long-term assets on the day the Moon transits Pushya nakshatra brings prosperity. Jewellers actively market 'Pushya Nakshatra shopping days'. Classical support: Pushya is Kshipra (swift/light) + auspicious + Saturn-ruled — all favouring the accumulation of durable wealth. Even skeptical shoppers often check the Pushya calendar for large purchases.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 8th of 27. Span: Cancer 3°20'-16°40'. Lord: Saturn\n"
            '• Symbol: udder / lotus / arrow. Deity: Brihaspati (Jupiter, guru of the gods)\n'
            '• Nature: MOST auspicious nakshatra classically — nourishment, blessings, dharmic support\n'
            '• EXCEPT: classical rule forbids weddings on Pushya days (screenshot-worthy fact)\n'
            '• Strong signature: teacher, priest, physician, counsellor, government service, family-business patriarch\n'
            '• Shadow: over-protectiveness, self-sacrifice to burnout, rigid tradition'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="ashlesha-nakshatra",
        title="Ashlesha Nakshatra: The Entwiner — Serpent Wisdom and Occult Power",
        summary="Ashlesha is the ninth nakshatra — Cancer 16°40' to 30°00'. Ruled by Mercury with the Nagas (serpent beings) as its deities, symbolised by a coiled serpent. Ashlesha natives are the mystical readers of hidden patterns — hypnotic, penetrating, capable of both healing and harm.",
        seo_description="Ashlesha is the ninth nakshatra — Cancer 16°40' to 30°00'. Ruled by Mercury with the Nagas (serpent beings) as its deities, symbolised by a coiled serpent.",
        category="Nakshatras",
        hero_image="/static/learn/ashlesha-nakshatra/hero.svg",
        read_time="9 min",
        related=("pushya-nakshatra", "budha-mercury-in-vedic-astrology", "magha-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Ashlesha nakshatra?",
                "a": "Your Moon needs to sit between 16°40' and 30°00' of Cancer. Ashlesha natives always have Mercury as their first Mahadasha (17 years). Generate your free Janma Kundli on Shubh Bhagya to see your Moon position. Note: the very last portion of Ashlesha (Cancer 26°40'–30°00') is the gandanta zone — a classical 'spiritual knot' before Leo begins, considered turbulent for children born there but potent for spiritual work later.",
            },
            {
                "q": "Are Nagas evil in Vedic astrology?",
                "a": "No — this is a common Western misreading. In Vedic tradition the Nagas (serpent beings) are wisdom-carriers. Vasuki was the churning-rope in the classical churning of the ocean of milk that produced Amrita, the nectar of immortality. Shesha is the coiled bed on which Vishnu rests. Snakes in Vedic imagination are not adversaries — they are the beings who hold what is too dangerous or profound for the surface world.",
            },
            {
                "q": "What careers suit Ashlesha natives?",
                "a": "Medicine (especially toxicology, pharmacology, snake-bite research), depth psychology and psychiatry (trauma work, personality disorders), occult and tantra at professional depth, investigative work (journalism, intelligence, criminal investigation), Ayurvedic medicine and herbalism (Nagas are classical teachers of pharmacology), politics behind the scenes (Ashlesha is more effective as strategist/advisor than as public leader), research and analysis roles.",
            },
            {
                "q": "What is the shadow side of Ashlesha?",
                "a": "'Manipulation'. Because Ashlesha natives read others so well and can be so hypnotically persuasive, the shadow expression is using this capacity for personal gain rather than healing. Classical texts warn about the 'coiled serpent' quality turning inward as self-poisoning (chronic resentment, brooding, holding grudges) or outward as manipulation. The mature Ashlesha uses the serpent's gift to heal; the immature one uses it to bind.",
            },
            {
                "q": "What is the gandanta zone?",
                "a": "Gandanta means 'spiritual knot' — the classical name for the last portion of a watery sign that borders a fiery sign. Ashlesha (end of Cancer, before Leo) is one of three gandanta zones. Classical texts consider births in the very final degrees of Ashlesha (~26°40'–30°00' Cancer) turbulent — the transition-energy is intense. But the same texts also emphasise that gandanta natives who survive early difficulty develop unusual spiritual power. The serpent that swallows poison and transforms it is the exact archetype.",
            },
            {
                "q": "Which nakshatras match well with Ashlesha?",
                "a": "By Ashtakoot Guna Milan: best matches are Rakshasa-gana partners with Adi or Madhya nadi — Jyeshtha (Adi), Chitra (Madhya), Mula (Adi). Manushya-gana partners work if other kutas score high. Same-Antya-nadi partners (Krittika, Rohini, Magha, Swati, Uttara Ashadha, Shravana, Revati) lose 8 Nadi Kuta points. Deva-gana partners create Gana-Kuta friction.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 9th of 27. Span: Cancer 16°40'-30°. Lord: Mercury\n"
            '• Symbol: coiled serpent. Deity: the Nagas (serpent beings)\n'
            '• Nature: hypnotic charm, occult knowledge, kundalini/serpent wisdom, entwining, penetrating insight\n'
            '• Strong signature: mystic, occultist, psychologist, poison-antidote medicine, hypnotherapist, mystery writer\n'
            '• Shadow: manipulation, hidden motives, addiction, entangled relationships'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="rohini-nakshatra",
        title="Rohini Nakshatra: The Moon's Favourite, Nakshatra of Growth and Abundance",
        summary="Rohini is the fourth nakshatra — Taurus 10°00'–23°20'. Ruled by the Moon with Brahma the Creator as its deity, symbolised by a chariot or the banyan tree. Rohini natives are the makers — sensual, magnetic, patient builders of beauty and abundance.",
        seo_description="Rohini is the fourth nakshatra — Taurus 10°00'–23°20'. Ruled by the Moon with Brahma the Creator as its deity, symbolised by a chariot or the banyan tree.",
        category="Nakshatras",
        hero_image="/static/learn/rohini-nakshatra/hero.svg",
        read_time="8 min",
        related=("ashwini-nakshatra", "chandra-moon-in-vedic-astrology", "shukra-venus-in-vedic-astrology"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Rohini nakshatra?",
                "a": "Your Moon needs to sit between 10°00' and 23°20' of Taurus in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya — the planetary table shows your Janma Nakshatra under the Moon row. Rohini natives get a double blessing: Moon rules the nakshatra AND Moon is exalted in Taurus (exaltation degree is 3° Taurus).",
            },
            {
                "q": "Why is Rohini called 'the Moon's favourite'?",
                "a": "In classical Vedic myth, Chandra (the Moon-god) was married to all 27 nakshatra sisters but openly favoured Rohini. His preference was so obvious that the other 26 wives complained to their father Daksha, who cursed Chandra to wax and wane monthly. Astrologically, this myth is why Rohini is where the Moon expresses its most beautiful, abundant, sensually-alive form.",
            },
            {
                "q": "What careers suit Rohini natives?",
                "a": "Agriculture and horticulture (literal Rohini portfolio), fashion, textiles, cosmetics, jewellery, hospitality and food-service, music and dance (Moon+Venus is the strongest artistic combo in Vedic astrology), real estate and land, caregiving professions (Brahma-the-creator theme), and steady-accumulation finance work. Rohini natives struggle with high-volatility work requiring frequent pivots.",
            },
            {
                "q": "What are the strengths and weaknesses of Rohini natives?",
                "a": "Strengths: visible beauty or magnetism, capacity to attract abundance, patient growth of things (gardens, families, businesses, art), sensual/aesthetic sense, emotional steadiness. Weaknesses: attachment (the Moon holds what it loves — hard to let go), Sthira stubbornness, weight-gain tendency, resistance to necessary change.",
            },
            {
                "q": "Which nakshatras match well with Rohini?",
                "a": "By classical Ashtakoot Guna Milan: best matches are Manushya-gana partners with different nadi — Ardra (Adi nadi), Bharani (Madhya), Purva/Uttara Phalguni, Purva/Uttara Ashadha, Purva/Uttara Bhadrapada. Same-Antya-nadi partners (Krittika, Ashlesha, Magha, Swati, Vishakha, Uttara Ashadha, Shravana, Revati) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 4th of 27. Span: Taurus 10°-23°20'. Lord: Moon (Moon's own nakshatra — Moon's exaltation degree falls here)\n"
            '• Symbol: chariot / banyan. Deity: Brahma (creator)\n'
            "• Nature: growth, abundance, beauty, sensuality, wealth-accumulation, the Moon's favourite\n"
            '• Strong signature: agriculture, luxury goods, arts, hospitality, banking, real estate\n'
            '• Shadow: materialism, jealousy, indulgence, possessiveness'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="mrigashira-nakshatra",
        title="Mrigashira Nakshatra: The Seeker Who Searches for the Nectar",
        summary="Mrigashira is the fifth nakshatra — Taurus 23°20' to Gemini 6°40'. Ruled by Mars with Soma as its deity, symbolised by a deer's head. Mrigashira natives are the curious wanderers of the zodiac — always searching for the essence beneath the surface.",
        seo_description="Mrigashira is the fifth nakshatra — Taurus 23°20' to Gemini 6°40'. Ruled by Mars with Soma as its deity, symbolised by a deer's head.",
        category="Nakshatras",
        hero_image="/static/learn/mrigashira-nakshatra/hero.svg",
        read_time="8 min",
        related=("rohini-nakshatra", "mangal-mars-in-vedic-astrology", "ardra-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Mrigashira nakshatra?",
                "a": "Your Moon needs to sit between 23°20' Taurus and 6°40' Gemini. Mrigashira spans two signs — the first two padas are in Taurus (earthy grounding), the last two in Gemini (airy quick-mind). Generate your free Janma Kundli on Shubh Bhagya to see your exact Moon position.",
            },
            {
                "q": "What is Soma, the deity of Mrigashira?",
                "a": "Soma in Vedic tradition is both a sacred plant (whose exact botanical identity is still debated) and the essence extracted from it — the nectar of immortality that the gods drink. Ritually, Soma is the nectar of the moon, the cool luminous essence of insight. As Mrigashira's deity, Soma gives the nakshatra its distinctive quality of always seeking the essence beneath the surface. Mrigashira natives don't stop at the appearance of things.",
            },
            {
                "q": "What careers suit Mrigashira nakshatra people?",
                "a": "Research and investigation (journalism, academic research, private investigation, market research), travel writing/photography/tourism, astrology and occult work, music (especially exploratory or multi-instrumental), consulting (assess-and-move-on style), teaching, perfumery and taste-based crafts (winemaking, tea, fragrance). Mrigashira natives struggle with repetitive assembly-line work.",
            },
            {
                "q": "What is the shadow side of Mrigashira?",
                "a": "'Never settling.' The searching quality can become an avoidance of arrival. Mrigashira natives sometimes discover in mid-life that they have half-completed skills in twenty domains rather than mastery in one. In relationships, the restless 'is this really the one?' question can undermine partnerships that would deepen if given time. The classical advice: distinguish between search-as-discovery (healthy) and search-as-avoidance (a Vata-nervous pattern needing grounding).",
            },
            {
                "q": "Which nakshatras match well with Mrigashira?",
                "a": "By Ashtakoot Guna Milan: best matches are Deva-gana partners with Adi or Antya nadi — Ashwini (Adi), Hasta (Antya), Shravana (Antya), Revati (Antya). Ashwini and Hasta are often cited as strong Mrigashira partners. Same-Madhya-nadi partners (Bharani, Pushya, Purva Phalguni, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 5th of 27. Span: Taurus 23°20' - Gemini 6°40'. Lord: Mars\n"
            "• Symbol: deer's head. Deity: Soma (moon nectar) / Chandra\n"
            '• Nature: gentle seeker, restless search for essence, curiosity, poetry, timid explorer\n'
            '• Strong signature: writer, poet, researcher, traveller, journalist, hunter of ideas\n'
            '• Shadow: never satisfied, indecisive, wanders without settling, suspicion'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="ardra-nakshatra",
        title="Ardra Nakshatra: The Storm That Breaks Through — Rudra's Teardrop",
        summary="Ardra is the sixth nakshatra — Gemini 6°40' to 20°00'. Ruled by Rahu with Rudra (the storm form of Shiva) as its deity, symbolised by a teardrop. Ardra natives carry the classical energy of transformation through crisis — sharp, questioning, capable of breakthrough after storm.",
        seo_description="Ardra is the sixth nakshatra — Gemini 6°40' to 20°00'. Ruled by Rahu with Rudra (the storm form of Shiva) as its deity, symbolised by a teardrop.",
        category="Nakshatras",
        hero_image="/static/learn/ardra-nakshatra/hero.svg",
        read_time="9 min",
        related=("mrigashira-nakshatra", "rahu-in-vedic-astrology", "punarvasu-nakshatra"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Ardra nakshatra?",
                "a": "Your Moon needs to sit between 6°40' and 20°00' of Gemini in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya to see your Moon position and nakshatra. Ardra natives will also see their first Mahadasha listed as Rahu — often with many years already elapsed by adulthood.",
            },
            {
                "q": "Why is Rudra the deity of Ardra?",
                "a": "Rudra is one of the oldest deities in the Rig Veda — older than the classical Shiva. He is the fierce storm-god whose approach terrifies but whose passing leaves the land washed and fertile. Rudra doesn't destroy for destruction's sake; he destroys what has become stagnant so new life can grow. This is the Ardra pattern — the most difficult periods of life often turn out to have been the necessary clearing before what came next.",
            },
            {
                "q": "What careers suit Ardra nakshatra people?",
                "a": "Research (forensic, epidemiological, historical, investigative journalism), emergency response and trauma medicine, trauma-focused psychology, technology and engineering (Rahu-in-Gemini rulership makes Ardra one of the most tech-oriented nakshatras), cybersecurity/cryptography, comedy and satire (dark humour instinct), meteorology, occult and tantric practice.",
            },
            {
                "q": "Is Ardra an unlucky nakshatra?",
                "a": "No — but it's an intense one. The classical texts describe Ardra as a Tikshna (sharp) nakshatra suited for confrontational and transformative work, not for gentle beginnings. Ardra natives often live through unusually intense life events, but the pattern is turbulence-then-clearing, not misfortune. The classical Vedic view is that Rudra's storms are always followed by growth — the difficulty is real but so is the transformation.",
            },
            {
                "q": "Which nakshatras match well with Ardra?",
                "a": "By Ashtakoot Guna Milan: best matches are Manushya-gana partners with Madhya or Antya nadi — Rohini (Antya — often cited as one of the strongest Ardra partners, grounding earth-water for Ardra's storm-air), Bharani (Madhya), Purva/Uttara Phalguni, Purva/Uttara Ashadha, Uttara Bhadrapada. Same-Adi-nadi partners (Ashwini, Punarvasu, Hasta, Jyeshtha, Mula, Shatabhisha, Purva Bhadrapada) lose 8 Nadi Kuta points.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 6th of 27. Span: Gemini 6°40'-20°. Lord: Rahu\n"
            '• Symbol: teardrop / diamond. Deity: Rudra (fierce Shiva — the storm)\n'
            '• Nature: destruction-that-clears, transformation through storm, emotional intensity, breakthrough after breakdown\n'
            '• Strong signature: research (esp. destruction/rebuilding), storm-chasers, mental-health work, IT (Rahu-Mercury)\n'
            '• Shadow: emotional volatility, addictive patterns, difficulty with grief, deception'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="ashwini-nakshatra",
        title="Ashwini Nakshatra: The Celestial Healer, First of the 27 Lunar Mansions",
        summary="Ashwini is the first nakshatra of the zodiac — the archetype of speed, initiation, and healing. Ruled by Ketu with the Ashwini Kumaras as deities, it defines the personality of anyone born with the Moon in Aries 0°00'–13°20'.",
        seo_title="Ashwini Nakshatra: Celestial Healer, First Lunar Mansion",
        seo_description="Ashwini is the first nakshatra of the zodiac — the archetype of speed, initiation, and healing. Ruled by Ketu with the Ashwini Kumaras as deities.",
        category="Nakshatras",
        hero_image="/static/learn/ashwini-nakshatra/hero.svg",
        read_time="8 min",
        related=("mangal-mars-in-vedic-astrology", "ketu-in-vedic-astrology", "kundali-matching-ashtakoot-guna-milan"),
        faqs=(
            {
                "q": "How do I know if I have Moon in Ashwini nakshatra?",
                "a": "Your Moon needs to be between 0°00' and 13°20' of Aries in the sidereal zodiac. Generate your free Janma Kundli on Shubh Bhagya — the chart engine calculates your Janma Nakshatra automatically using the Lahiri ayanamsa and displays it under the Moon row in the planetary table.",
            },
            {
                "q": "What is the ruling planet of Ashwini and why does it matter?",
                "a": "Ashwini is ruled by Ketu — the south lunar node, significator of moksha, past-life karma, and detachment. If you're born with Moon in Ashwini, your Vimshottari Mahadasha sequence starts with Ketu (7 years). This is why Ashwini natives often live front-loaded lives — early spiritual questioning, then breakthrough, then a long Venus period at ~7 that shapes their taste and relationships.",
            },
            {
                "q": "Who are the Ashwini Kumaras?",
                "a": "The Ashwini Kumaras are the twin celestial healers of the Rig Veda — physicians to the gods. They are famous for arriving at dawn just before the Sun, on a golden chariot, to heal the sick and restore the dying. This is why Ashwini nakshatra is associated with speed, medicine, dawn (new beginnings), and healing that comes 'just in time'.",
            },
            {
                "q": "What kind of career suits Ashwini nakshatra people?",
                "a": "Anything involving speed, healing, or being first: medicine and surgery (especially emergency), veterinary practice, sports and athletics, motorsports, first-responder work, entrepreneurship, and any pioneer role. Ashwini natives often thrive as the person who starts something new but hand it off to someone else to sustain — the archetype is 'the one who arrives first, heals, and moves on'.",
            },
            {
                "q": "Which nakshatras are compatible with Ashwini for marriage?",
                "a": "By classical Ashtakoot Guna Milan, Ashwini pairs strongly with other Deva-gana, Adi-nadi female nakshatras — Punarvasu, Pushya (Deva gana), or Hasta / Swati / Anuradha (also Deva) with a compatible nadi. Same-nadi matches (Adi-Adi) score zero on Nadi Kuta (8 points), which is a serious deduction, so an Ashwini native looking at another Ashwini or Ardra or Punarvasu partner should check the rest of the chart carefully. A proper Ashtakoot analysis matters more than any single-attribute rule.",
            },
            {
                "q": "What are the strengths and weaknesses of Ashwini natives?",
                "a": "Strengths: speed of thought, initiative, healing capacity (medical or emotional), youthful energy, physical grace, willingness to try. Weaknesses: impatience, difficulty finishing what they start, restlessness in relationships (the 'move on to next thing' pattern), and a tendency to burn out from taking on too many pioneer projects at once.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            "• 1st of 27 nakshatras. Span: Aries 0°-13°20'. Lord: Ketu\n"
            '• Symbol: horse-head. Deity: Ashwini Kumaras (twin celestial healers)\n'
            '• Nature: rapid healing, first-mover energy, medicine, sports, initiation, speed\n'
            '• Strong signature: doctor/healer, athlete, EMT, first-responder, entrepreneur\n'
            '• Shadow: impulsive action without follow-through, restlessness, accident-proneness'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="planets-in-7th-house-marriage",
        title="Planets in the 7th House and What They Mean for Your Marriage",
        summary="The 7th house is the mirror of your Ascendant — the partner it attracts. This guide walks each of the nine grahas placed in the 7th house (Sun through Ketu), the marriage pattern practitioners commonly read for each one, and the per-Ascendant shifts that turn the same placement into a very different reading depending on your Lagna. It says plainly which parts the sources we hold support and which are interpretive practice.",
        seo_title="Planets in 7th House: Marriage Meaning of Each Graha",
        seo_description="What Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, or Ketu in the 7th house means for your marriage — common reading with per-Ascendant shifts.",
        category="Life Questions",
        hero_image="/static/learn/planets-in-7th-house-marriage/hero.svg",
        read_time="13 min",
        last_updated="2026-07",
        related=(
            "7th-lord-placement-marriage-guide",
            "manglik-dosh",
            "marriage-timing-kundli",
            "shukra-venus-in-vedic-astrology",
        ),
        faqs=(
            {
                "q": "Which planet in the 7th house is best for marriage?",
                "a": "The sources we work from do not rank planets for the 7th house; in practice, Venus in the 7th house (in her own signs Taurus or Libra, or exalted in Pisces) is read as the most benefic placement — it produces Malavya Yoga, one of the five Panch Mahapurush yogas (the sources we work from list marital happiness among its effects), indicating a beautiful and refined spouse, marital happiness, and lifelong prosperity. Jupiter in the 7th is the second-most benefic (wise, dharmic partner and blessings through marriage), with a commonly cited caveat that in a female chart it can indicate late marriage. Waxing Moon in the 7th is also highly favourable — a nurturing, emotionally responsive spouse. The most challenging single-planet placements are commonly read as Rahu (unconventional/foreign, sometimes unstable), Ketu (detachment or separation), and Mars (Manglik friction) — though none of these dooms a marriage; they name specific karmic patterns that need to be worked with. Saturn is not on that list: the sources we work from describe Saturn in the 7th as making the person patient and often stable long-term, and delay or an older spouse is how the placement is read in the sources we work from.",
            },
            {
                "q": "What does Venus in 7th house mean for marriage?",
                "a": "Venus in the 7th is one of the strongest marriage placements. The partner tends to be physically attractive, aesthetically inclined, often in beauty, art, luxury, or hospitality fields. Multiple partnership offers are common — the challenge is choosing well, not finding at all. When Venus sits in her own signs Taurus or Libra in the 7th, Malavya Yoga forms — one of the five Panch Mahapurush yogas, which the sources we work from list with beauty, luxury, art and marital happiness among its effects; practitioners add exceptional prosperity and refined tastes. The one caveat: Venus debilitated (Virgo) or combust (too close to the Sun) reverses the reading — partnership friction over money, spouse's spending, or comfort-seeking beyond means.",
            },
            {
                "q": "Is Saturn in 7th house bad for marriage?",
                "a": "No — Saturn in the 7th is one of the most misread placements. The sources we work from describe it as making the person patient and often stable long-term, which is more balanced than modern readings usually are. The usual reading is delayed marriage (late 20s or 30s for first marriage), an older or more mature spouse (three to ten years older is common), and a long-tenure partnership that lasts because of the accepted commitment Saturn brings. Practitioners say divorce rates for Saturn-in-7th marriages are lower than average; we have not measured that. The caution is emotional distance — the Saturnine coolness can leave the marriage feeling steady but not warm; consciously cultivating warmth benefits both partners. Saturn in his own signs (Capricorn or Aquarius) in the 7th produces one of the most stable, dignified marriage signatures.",
            },
            {
                "q": "What does Rahu in 7th house mean?",
                "a": "Rahu in the 7th is one of the most transformation-heavy 7th-house placements. Commonly read: foreign or unconventional spouse (inter-caste, foreign country, different cultural background), sudden marriage (often with short courtship, sometimes a fated-meeting narrative), fascination-based attraction (magnetic initial pull, reality catches up later), and elevated instability risk when untreated. Untreated Rahu in 7th combined with Saturn or with 7th lord in a dusthana is commonly read by practitioners as a second-marriage signature (the sources we work from do not discuss second marriage). Well-modified (Jupiter aspect, own-sign placement, Ashtakoot Guna Milan compatibility with spouse), Rahu in 7th can produce genuinely transformative and enduring inter-cultural marriages.",
            },
            {
                "q": "Does Mars in 7th house always cause Manglik dosha?",
                "a": "Mars in the 7th is one of the six Manglik-triggering houses (1, 2, 4, 7, 8, 12; the sources we work from list five and treat the 1st as an optional addition, which Shubh Bhagya counts), but 'Manglik' does not equal 'bad marriage'. Cancellation rules apply and the lists differ. Repeated online, and not in the one antidote list we hold: Cancer or Leo Ascendant excludes Mars from Manglik reading regardless of placement (Mars becomes Yogakaraka), Mars in own sign (Aries, Scorpio) or exalted (Capricorn) softens the dosha significantly, and Jupiter aspecting Mars cancels much of it. In the held list, Mars with Jupiter, and Manglik-with-Manglik matching cancels the dosha between partners (one held antidote list gives this, with no severity condition). Many retellings add that the two doshas should be of comparable strength, but we have not found that condition in a book we hold, so Shubh Bhagya sets one and names it as ours rather than as scripture: equal or adjacent grades on low, moderate and high count as comparable, and a low does not cancel a high. Read our full Manglik Dosh guide for the cancellation logic — check cancellation before reading the label.",
            },
            {
                "q": "What if I have two or more planets in the 7th house?",
                "a": "Real charts often have conjunctions in the 7th. Read them as a blend, not additively: Sun + Venus in 7th produces the beautiful-and-dominant partner (Sun's authority + Venus's aesthetics); Saturn + Rahu in 7th compounds delay AND unconventional partner AND separation risk (commonly counted the most difficult 7th-house combination); Mercury + Venus in 7th produces a witty, artistically-inclined, often younger-looking spouse with a strong communication-driven partnership. When reading a conjunction, prioritise: (1) the lord of the sign the conjunction sits in, (2) the dominant planet by dignity (own sign or exalted planet dominates the reading), (3) the modifier planets that colour the primary reading.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7th house planet = the FLAVOUR of the spouse/partnership (self-mirror principle)\n'
            '• Sun in 7th: dominant/authority spouse, ego friction; Moon in 7th: nurturing, mood-dependent, best when waxing\n'
            '• Mars in 7th: Manglik trigger + energetic/short-tempered spouse; check cancellations\n'
            '• Mercury in 7th: communicative, younger-looking spouse, business-partnership orientation\n'
            '• Jupiter in 7th: wise/dharmic spouse, blessings; commonly cited late-marriage flag for women (practice, not sourced)\n'
            '• Venus in 7th: Malavya Yoga only when Venus is in her own sign or exalted there (the 7th is a kendra); the yoga lists beauty, luxury, art and marital happiness\n'
            '• Saturn in 7th: delay + older spouse + long-tenure marriage; NOT verdict of bad marriage\n'
            '• Rahu in 7th: foreign/unconventional spouse, sudden marriage, fascination-based attraction, second-marriage risk if untreated\n'
            '• Ketu in 7th: detached/spiritual spouse, past-life karma theme, most sombre single placement\n'
            '• Per-Ascendant: functional nature differs by Lagna, but the held sources give no table by Ascendant; the page does not call any planet a functional benefic or malefic there\n'
            '• Per-planet 7th-house readings are common practice; the held sources do not set them out'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="7th-lord-placement-marriage-guide",
        title="7th Lord Placement Guide: How Your Marriage Life Reads From the Ruler of Partnership",
        summary="The 7th lord is different from planets IN the 7th — it is the planet ruling the sign that falls in your 7th house, and where it sits shows WHERE your marriage energy is directed. This guide walks all twelve house placements of the 7th lord as they are commonly read: 1st (extension of self), 6th (conflict/service), 10th (power-couple), 12th (foreign/spiritual), and every position between. It says plainly which parts the sources we hold support and which are interpretive practice.",
        seo_title="7th Lord Placement Guide: Marriage Reading Across 12 Houses",
        seo_description="Where your 7th lord sits — 1st through 12th — shapes your marriage. Common Vedic reading of 7th lord in every house, with softener rules and Dasha timing.",
        category="Life Questions",
        hero_image="/static/learn/7th-lord-placement-marriage-guide/hero.svg",
        read_time="14 min",
        last_updated="2026-07",
        related=(
            "planets-in-7th-house-marriage",
            "marriage-timing-kundli",
            "10th-lord-in-6th-house-career",
            "vimshottari-dasha-explained",
        ),
        faqs=(
            {
                "q": "What does 7th lord in 6th house mean for marriage?",
                "a": "The 6th is a dusthana — the house of conflict, service, illness, and enemies. The 7th lord placed in the 6th is commonly read as a recurring friction pattern in the partnership, sometimes a service-profession spouse (medicine, nursing, social work), and elevated separation risk if the placement is unmodified by benefics. This is interpretive practice; the sources we hold do not set out the 7th lord house by house. Softeners matter: if the 7th lord in the 6th is exalted, in own sign, or aspected by Jupiter, the friction is commonly read as much softer and can express as a marriage where both partners work through significant challenges together, ultimately strengthening the bond. Never a verdict — many marriages with this placement endure through conscious relational work.",
            },
            {
                "q": "Is 7th lord in 8th house always bad?",
                "a": "No — but it is one of the most complex marriage placements and is commonly named by practitioners as raising second-marriage likelihood (we cannot source that to the texts we hold). The 8th house governs hidden things, transformation, in-laws, and sudden change; the 7th lord here indicates a marriage carrying dimensions that are not visible from outside, potentially significant in-law involvement, and a transformation of the native's identity that either the marriage survives or does not. Not a verdict — many 7th-lord-in-8th marriages endure fully. When the 7th lord in the 8th is exalted, aspected by Jupiter, or in own sign, the difficult readings soften substantially. Always check the D-9 Navamsha before drawing conclusions.",
            },
            {
                "q": "What if 7th lord is in own house (7th)?",
                "a": "The 7th lord in its own house (swakshetra) is a strong placement, because own sign and a kendra (the 7th is one) both read as strength; exaltation, elsewhere in the chart, ranks above own sign. It is one of the most commonly praised marriage signatures in practice, though that praise is practitioners' habit, not a rule the sources we hold state. Marriage becomes central to life as an organising structure; timing is read as on-schedule (the Dasha or Antardasha of the 7th lord is one of the periods in which the sources we hold say marriage typically happens, and here it is the planet in its own house); the partnership is usually read as stable and long-tenure, though we have no divorce statistics for this placement. The one caveat: if the 7th lord in the 7th is combust, retrograde, or heavily afflicted, the strength converts to intensity — the marriage is still central, but central as all-consuming or dramatically difficult rather than serenely stable.",
            },
            {
                "q": "Does 7th lord in 12th house mean foreign spouse?",
                "a": "This is interpretive practice, not a rule the sources we hold state: they do not set out the 7th lord house by house. What they do give is the two pieces the reading is built from — the 7th house governs the spouse and marriage, and the 12th (Vyaya Bhava — expenditure/foreign/moksha) governs foreign residence and long journeys abroad. Putting them together, practitioners commonly read 7th lord in the 12th as a partner from a foreign country, a marriage that results in the native settling abroad, or long periods of the marriage lived in a foreign land; that is an interpretive step, not a sourced rule, so treat it as a possibility rather than a yes. The 12th also carries other readings: spiritual partnership possibility (marriage takes on an ashram-like quality), physical-separation pattern (work-related travel, foreign postings), and the 'bedroom pleasures' theme, since the 12th is associated with pleasures in bed (the sources list this among its significations; reading it as strong physical-intimacy compatibility is an interpretive step, not a sourced rule). The 'foreign spouse' reading is the most common modern expression, but not the only one.",
            },
            {
                "q": "Which placement of 7th lord is best for happy marriage?",
                "a": "The commonly cited shortlist of most-benefic 7th lord placements (interpretive practice, not a list the sources we hold give): (1) 7th lord in own house (7th) — swakshetra dignity, marriage as central life anchor; (2) 7th lord in the 9th (dharmic spouse, marriage brings good fortune, often educated or highly-learned partner); (3) 7th lord in the 1st (spouse feels like extension of self, on-time marriage, high compatibility); (4) 7th lord in the 5th (love-marriage signature, children early, playful lifelong dynamic); (5) 7th lord in the 4th (home-oriented spouse, domestic stability, emotional shelter). The most challenging placements are 6th (conflict), 8th (hidden challenges), and 12th (separation) — but all three can be significantly softened by dignity, Jupiter aspect, or Dasha timing.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• 7th lord = planet ruling the sign in the 7th house; different from planets IN the 7th\n'
            "• 7th lord placement = WHERE the marriage energy is directed (which life-domain)\n"
            '• Benefic placements: 1st (extension of self), 5th (love marriage), 7th (own house — strongest), 9th (dharmic + lucky), 10th (power couple), 11th (gains through marriage)\n'
            '• Challenging placements: 6th (conflict, separation risk), 8th (hidden challenges, second-marriage flag), 12th (foreign/separation)\n'
            '• Neutral-with-flavour: 2nd (family wealth), 3rd (courageous spouse), 4th (home-oriented)\n'
            '• Softeners: dignity (own sign/exalted), Jupiter aspect, Dasha timing, D-9 confirmation\n'
            '• Always confirm with D-9 Navamsha 7th lord before drawing conclusions\n'
            '• Per-house 7th lord readings are practice, not a rule the held sources state; there is no sourced rule for love versus arranged marriage, the spouse\'s profession or second marriage'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="second-marriage-yoga-kundli",
        title="Second Marriage Indicators in Kundli — Classical Rules and Honest Reading",
        summary="Second marriage is a life event, not a moral judgement. The chart shows tendency, never verdict. Practitioners commonly name specific signatures — 7th lord in 8th or 12th, malefics in 7th, Venus in 8th, 8th lord in 7th — that shift second-marriage probability; the sources we hold say nothing about second marriage, so these are interpretive practice, not a classical list. This guide walks that framework, the Dasha windows practitioners watch for, and the editorial guardrails we hold ourselves to on a topic that is often misused for prediction.",
        seo_title="Second Marriage Yoga in Kundli: Classical Rules, Honest Reading",
        seo_description="Second-marriage indicators in Kundli as practitioners read them: 7th lord in dusthana, malefics in 7th, Venus in 8th, D-9. Tendency, never verdict.",
        category="Life Questions",
        hero_image="/static/learn/second-marriage-yoga-kundli/hero.svg",
        read_time="12 min",
        last_updated="2026-07",
        related=(
            "planets-in-7th-house-marriage",
            "7th-lord-placement-marriage-guide",
            "marriage-timing-kundli",
            "kundali-matching-ashtakoot-guna-milan",
        ),
        faqs=(
            {
                "q": "Which yoga indicates second marriage in Kundli?",
                "a": "No single yoga is verdict-level, but a specific set of signatures that practitioners commonly use (interpretive practice; the sources we hold say nothing about second marriage) shifts probability when they converge: (1) 7th lord in a dusthana (6th, 8th, or 12th house) — practitioners most often single out the 8th, though we cannot source that ranking to the texts we hold; (2) malefics (Mars, Saturn, Rahu, Ketu) in the 7th house, especially two or more conjunct; (3) Venus in the 8th house in a male chart, or Jupiter in the 8th in a female chart (marriage karaka in transformation house); (4) 8th lord placed in the 7th house; (5) multiple planets in a dual (dvi-swabhava) sign in the 7th; (6) 7th house heavily aspected by malefics. Convergence of three or more of these, confirmed in the D-9 Navamsha, produces a meaningful tendency reading. Isolated single signatures should never be taken as prediction.",
            },
            {
                "q": "Does Venus in 8th house always mean second marriage?",
                "a": "No — a placement alone does not decide it. Venus in the 8th in a male chart is a tendency signature (Venus is the karaka of marriage; 8th is the transformation house — the karaka in a transformative house increases probability of marriage transitions). But 'tendency' is not 'certainty'. Practitioners commonly read it as softer when Venus is well-aspected (Jupiter's aspect), in own sign (Taurus or Libra), or when the 7th house itself is otherwise clean; that is interpretive practice, and the sources we hold say nothing about second marriage. The signature matters when it converges with other signatures (7th lord in 8th, malefics in 7th, weak Jupiter). Alone, it is a probability shift, not a prediction.",
            },
            {
                "q": "Can Kundli predict divorce?",
                "a": "No chart predicts divorce as a specific event. What the chart can indicate is whether your karmic terrain contains patterns that make first-marriage transition more probable, and which Dasha windows most heavily activate those patterns. That information is genuinely useful — worth understanding, worth taking into account — but it is never verdict. Chart-based statements about divorce should always be framed as 'your chart carries the signature for elevated separation risk during X Dasha window' rather than 'you will divorce'. If an astrologer confidently predicts divorce as a fact, they are overreaching what a chart can honestly show. Divorce, when it happens, is a function of the whole chart plus the specific person you married plus the specific choices both partners made — most of which no chart can see.",
            },
            {
                "q": "Is second marriage yoga always bad?",
                "a": "Not at all. Second marriage is a life event, not a moral judgement. Many second marriages are the healthiest, most emotionally mature partnerships in a person's life — arriving with self-knowledge, clarity about what matters, and the practical relational skills the first marriage taught. We do not attach moral valence to second marriage; we simply read the chart terrain honestly. Where the practice is worth listening to: the same karmic patterns that made the first marriage difficult can carry into the second unless consciously addressed. Signatures need not be avoided — they need to be understood.",
            },
            {
                "q": "Which Dasha activates second marriage?",
                "a": "If a chart carries second-marriage signatures, practitioners commonly watch several Dasha windows for the pattern firing (the sources we hold give dasha-based marriage-timing indicators, but not these second-marriage windows, which are practice): (1) Mahadasha of a malefic afflicting the 7th (Saturn, Rahu, Ketu Mahadashas are commonly treated as peak-risk periods — Rahu Mahadasha especially, sudden and unexpected transitions); (2) Mahadasha or Antardasha of the 8th lord (activates the transformation/hidden themes); (3) Antardasha of a planet placed in the 7th during a difficult Mahadasha (e.g., Rahu Antardasha in Saturn Mahadasha when Rahu sits in the 7th); (4) Sade Sati (7.5-year Saturn transit, described in the sources we hold as a maturity-forcing, sometimes restructuring phase) landing on charts with second-marriage signatures; (5) Rahu-Ketu axis transit across natal 1st-7th (~18-month window every ~9 years). A natal signature can sit dormant for decades until Dasha activates it — if the activating Dasha passes without transition, the signature often stays dormant for the rest of life.",
            },
            {
                "q": "What should I do if my chart shows second-marriage signatures?",
                "a": "The practical response is not fatalism, it is informed attention. First: understand the signature specifically — which houses, which planets, which Dasha window activates it? Vague reassurances are less useful than specific understanding. Second: notice the current Dasha — if the activating Dasha is decades away, this is low priority for immediate attention. Third: address the underlying karmic themes — the signatures point at real patterns (communication styles, conflict tolerance, ability to accommodate a partner) — work on these directly through therapy, counselling, or remedies for the relevant planets. Fourth: do NOT read the signature to your spouse as evidence — 'the chart shows we're not meant to last' is not a legitimate conversation opener. Fifth: get a second astrological opinion for major decisions. The chart informs; the life decisions belong to you.",
            },
        ),
        llm_summary=(
            'Keypoints:\n'
            '• Second marriage = life event, not moral judgement; chart shows tendency, not verdict\n'
            '• Signatures practitioners use (practice; no second-marriage text in the sources we hold; often 3+ converge): 7th lord in dusthana (6/8/12; any ranking among them is unsourced), malefics in 7th (Mars/Saturn/Rahu/Ketu), Venus in 8 (male) or Jupiter in 8 (female), 8th lord in 7th, multiple planets in dvi-swabhava sign in 7th, 7th aspected by malefics\n'
            '• D-9 Navamsha 7th house: practitioners confirm there first (marriage is read in D-9; no confirm rule is stated)\n'
            '• Timing windows (practice, unsourced): Rahu/Saturn Mahadashas, 8th lord Dasha, Sade Sati window, Rahu-Ketu 1st-7th transit\n'
            '• Supportive signatures (practice): 7th lord in kendra with Jupiter aspect, benefics in 7th, strong Venus/Jupiter karaka, clean D-9\n'
            '• Guardrails: never predict divorce as fact, never predict spouse-death, always frame as tendency + context'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    # ─── Cycle 8 remedy cluster (#97-102, #107) ───────────────────────
    Article(
        slug="rahu-remedies", title="Rahu Remedies: 7 Classical Practices to Soften a Difficult Rahu",
        summary="Rahu is Vedic astrology's karaka of ambition, foreignness, and sudden change. When afflicted, produces confusion, foreign complications, and reputation shocks. Classical remedies focus on Beej mantra, Durga worship, Ganesha protection, a research donation or pilgrimage, Saturday charity, and Trimbakeshwar Nagbali (we cite no source for any rule on when it is needed). This guide walks the 7 most classically-cited Rahu remedies with honest expectations for what each does. NO risky gemstones required.",
        seo_title="Rahu Remedies: 7 Classical Practices That Actually Work",
        seo_description="7 classical Rahu remedies — Beej mantra, Durga worship, a research donation or pilgrimage, Saturday charity. Honest, safe, no expensive rituals.",
        category="Grahas", hero_image="/static/learn/rahu-remedies/hero.svg", read_time="10 min", last_updated="2026-07",
        related=("rahu-in-vedic-astrology", "rahu-mahadasha-ketu-antardasha", "kaal-sarp-dosh", "ketu-in-vedic-astrology"),
        faqs=(
            {"q": "Which is the strongest remedy for Rahu?", "a": "Consistency across multiple practices > intensity of any single one. The classical primary pairing: daily Rahu Beej mantra (108x) + weekly Durga Chalisa on Saturdays + a research donation or pilgrimage when you can. We cite no source for Trimbakeshwar Nagbali or for any rule on when to do it."},
            {"q": "Can I do Rahu remedies without a gemstone?", "a": "Yes — and it's actually recommended. Rahu's classical gemstone (hessonite) can backfire when Rahu is a functional malefic for your Ascendant. All the practices in this guide (mantra, supporting research or a pilgrimage, charity, Durga worship, Ganesha, Trimbakeshwar) are safe universal remedies that don't require chart analysis."},
            {"q": "How long do Rahu remedies take to show effect?", "a": "Weeks 1-4: mostly building the habit; internal shifts (quieter mind). Months 2-6: perceptible shifts — situations that used to trigger panic feel manageable. Months 6-12: structural shifts — old patterns dissolve. Year 2+: Rahu's underlying karma unfolds; remedies compound. Faster than medication, slower than instant relief."},
            {"q": "Do I need to visit Trimbakeshwar for Kaal Sarp remedy?", "a": "We cite no source for any rule on when a Trimbakeshwar visit is needed, so we do not say that you need one. The other practices on this page do not depend on one. Be wary of touts, and be cautious of anyone quoting a very large sum; we hold no source for what a fair price is."},
            {"q": "Can Rahu remedies fix my addiction?", "a": "Remedies are a support layer, not a substitute for professional care. Rahu-driven addictions (substances, phone/gaming, compulsive behaviours) need therapy + medical support if severe. Remedies help by reducing the underlying restless craving over time."},
        ),
        llm_summary=(
            'Keypoints:\n• Rahu = shadow planet, karaka of ambition, foreignness, obsession, sudden change\n• 7 classical remedies: (1) Rahu Beej mantra "Om Bhraam Bhreem Bhraum Sah Rahave Namah" 108x daily, (2) pilgrimage or research donation, (3) Durga worship (Chalisa, Argala Stotram), (4) Saturday charity (black gram/urad daal, blue clothes, coconut), (5) Ganesha pre-invocation, (6) fasting Saturdays (partial), (7) Trimbakeshwar Nagbali (no cited rule for when it is needed)\n• Presiding deity: Durga\n• Day: Saturday\n• SAFE — no gemstone needed; hessonite requires chart analysis first\n• Timeline: weeks (habit), 2-6 mo (shifts), 6-12 mo (structural), year 2+ (deep)\n• Cost: no held source prices a remedy; be cautious of a very large quote'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="ketu-remedies", title="Ketu Remedies: Classical Practices for Ketu's Detachment Effects",
        summary="Ketu is Rahu's shadow twin — karaka of detachment, past-life karma, spiritual insight, and mysterious losses. Classical remedies center on Ganesha worship (Ketu's presiding deity), Ketu Beej mantra, service to ascetics/elderly/orphans, Tuesday charity, fasting, and Pitru Paksha shraddha. Ketu is a spiritual planet — remedies help you cooperate with detachment consciously rather than being blindsided by it.",
        seo_title="Ketu Remedies: Ganesha, Mantra, Service — What Works",
        seo_description="Classical Ketu remedies — Ganesha worship, Ketu Beej mantra, service to elderly/ascetics, Tuesday charity, ancestral shraddha. No expensive rituals.",
        category="Grahas", hero_image="/static/learn/ketu-remedies/hero.svg", read_time="9 min", last_updated="2026-07",
        related=("ketu-in-vedic-astrology", "rahu-mahadasha-ketu-antardasha", "kaal-sarp-dosh", "pitru-dosh"),
        faqs=(
            {"q": "Which deity is worshipped for Ketu?", "a": "Ganesha. Classical Vedic tradition assigns Ganesha as Ketu's presiding deity. Ganesha is the remover of obstacles and bridges material/spiritual realms — perfectly matched to Ketu's liminal nature. Sankashti Chaturthi observance is Ketu's peak devotional day."},
            {"q": "Can I wear Cat's Eye for Ketu remedy?", "a": "Only after chart consultation. Cat's Eye (Lehsunia) is Ketu's classical gemstone but can backfire when Ketu is functional malefic for your Ascendant. All the practices in this guide (mantra, Ganesha, service, fasting, shraddha) are safe universal remedies that don't require chart analysis."},
            {"q": "What is the connection between Ketu and Pitru Dosh?", "a": "Ketu carries ancestral lineage karma — the unfinished business from previous generations. When Ketu is heavily afflicted, Pitru Paksha shraddha directly addresses the ancestral-debt aspect. See our separate Pitru Dosh Remedies guide for the full ancestral karma framework."},
            {"q": "Why does Ketu cause 'mysterious' losses?", "a": "Ketu operates through what's karmically due to end. When something is meant to conclude — a relationship, career phase, health condition — Ketu accelerates its ending. Sometimes this looks 'mysterious' because there's no visible outer cause. Remedies help you cooperate with the ending consciously rather than resisting."},
        ),
        llm_summary=(
            'Keypoints:\n• Ketu = shadow planet, karaka of detachment, past-life karma, mysterious losses, spiritual insight\n• 6 classical remedies: (1) Ganesha worship (presiding deity — Om Gam Ganapataye Namah 108x, Sankashti vrat), (2) Ketu Beej mantra "Om Sraam Sreem Sraum Sah Ketave Namah" 108x, (3) service to elderly/ascetics/orphans/animals, (4) Tuesday charity (grey clothes, blankets), (5) fasting (Tuesday partial, Amavasya full, Ekadashi), (6) Pitru Paksha shraddha\n• Day: Tuesday (shared with Mars)\n• SAFE — no gemstone; cat\'s eye requires chart analysis\n• Timeline: weeks (habit), 2-6 mo (attachments loosen), year 2+ (subtle awareness emerges)'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="surya-sun-remedies", title="Sun Remedies: Strengthening Surya for Confidence, Authority, and Vitality",
        summary="The Sun (Surya) is Vedic astrology's karaka of self, authority, father, vitality, and confidence. Weak Sun manifests as low self-worth, difficulty asserting oneself, father-relationship issues, and physical vitality drops. Classical Sun remedies are safe and immediate — temple visits and temple giving, Aditya Hridaya Stotra, copper vessel water offering at sunrise, Sunday charity of wheat and jaggery, Sun Beej mantra, Sunday partial fast, and serving father/authority.",
        seo_title="Sun (Surya) Remedies: Temple Giving + Aditya Hridaya",
        seo_description="Classical Sun remedies — temple giving, Aditya Hridaya Stotra, sunrise water offering (arghya), Sunday charity, mantra. Safe, immediate, no expensive rituals.",
        category="Grahas", hero_image="/static/learn/surya-sun-remedies/hero.svg", read_time="8 min", last_updated="2026-07",
        related=("surya-sun-in-vedic-astrology", "sun-mahadasha", "debilitated-sun-career", "sun-in-10th-house-career"),
        faqs=(
            {"q": "What is the classical good deed for the Sun?", "a": "Visit a temple, donate money to a temple, or help with the running of one. Shiva and Rama are the Sun's deities, so a Shiva or Rama temple is a natural choice. It is done as a devotional act for the Sun's sake, not as a bargain for an outcome."},
            {"q": "Can I wear Ruby (Manik) without astrologer consultation?", "a": "No. Ruby is safer than hessonite or blue sapphire but STILL requires chart analysis. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of the Sun for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. Never wear ruby when the Sun is a functional malefic for your chart, or when he is in a dusthana. The practices above are safe universal remedies that don't need chart analysis."},
            {"q": "What is the Aditya Hridaya Stotra?", "a": "A Sanskrit hymn in praise of the Sun, and a long-standing Sun devotion; devotional tradition links it to Rama's final battle with Ravana. Ideally learn the pronunciation from someone who knows it. Recite once daily at sunrise (~8 minutes), three times on Sundays."},
            {"q": "How do Sun remedies help with father-relationship?", "a": "Sun is father-karaka. Classical practice: if father is living, serve consciously (touch feet, seek blessings, listen); if deceased, perform annual shraddha. Sun rewards those who honor the father archetype — this often produces healing in the actual relationship over months."},
        ),
        llm_summary=(
            'Keypoints:\n• Sun = atmakaraka (self), karaka of authority, father, vitality, confidence\n• 7 classical remedies: (1) temple visit/donation, (2) Aditya Hridaya Stotra recitation, (3) copper vessel water offering at sunrise (arghya), (4) Sunday charity (wheat, jaggery, red flowers, copper), (5) Sunday partial fast, (6) Sun Beej mantra "Om Hraam Hreem Hraum Sah Suryaya Namah" 108x, (7) serving father and honoring authority\n• Day: Sunday\n• Ruby (Manik) — SAFER than hessonite/blue sapphire but still needs chart check\n• Timeline: 4-6 weeks morning-energy shift; 6-12 mo confidence shift; year 2+ structural'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="chandra-moon-remedies", title="Moon Remedies: Chandra Practices for Emotional Peace and Mental Health",
        summary="The Moon (Chandra) is Vedic astrology's karaka of mind, emotion, mother, memory, and mental peace. Since psychological wellbeing depends more on Moon than any other planet, Moon remedies are among the most consequential. Classical remedies focus on Monday practices, devotion to Chandra's deities (Gauri, Lalita, Saraswati, Krishna), Chandra Beej mantra, silver items, pearl gemstone, mother-service, and modern extensions (Nadi Shodhana, sleep hygiene). Complement — never replace — professional mental healthcare.",
        seo_title="Moon (Chandra) Remedies: Deities, Silver, Somvar Vrat",
        seo_description="Classical Moon remedies — Monday worship of Chandra's deities, silver items, Chandra Beej mantra, mother-service. Combine with professional mental healthcare.",
        category="Grahas", hero_image="/static/learn/chandra-moon-remedies/hero.svg", read_time="8 min", last_updated="2026-07",
        related=("chandra-moon-in-vedic-astrology", "the-9-grahas-overview"),
        faqs=(
            {"q": "Are Moon remedies enough for depression or anxiety?", "a": "No. Moon remedies support mental peace but are NOT a substitute for professional mental healthcare. If you have symptoms of depression, anxiety disorder, bipolar, PTSD, or any other diagnosed condition, please consult a mental health professional. Remedies work best as adjunct to treatment."},
            {"q": "Which deity should I worship for a Moon remedy?", "a": "The deities classically linked with the Moon are Gauri, Lalita, Saraswati and Krishna; Shiva is the Sun's deity. A Monday temple visit + 108 recitations of the Chandra Beej mantra (or your deity's mantra) + 10 minutes of quiet sitting is a simple, safe Moon practice."},
            {"q": "What is Solah Somvar vrat?", "a": "16 consecutive Monday fasts (partial: one meal only, no rice, no lentils). Traditionally observed by unmarried women seeking a good spouse, or by anyone with severe emotional difficulty. Peak during Shravana month (July-August). Not for those with medical conditions or pregnancy."},
            {"q": "Can I wear Pearl (Moti) as Moon remedy?", "a": "Only after a chart review. The sources we hold say gemstones of functional malefics for your chart should be avoided and gemstones of favourable planets speed up good results, and that telling which is which needs your Ascendant and the classification of the Moon for that Ascendant. They give no table of functional benefics and malefics by Ascendant, so we issue no verdict by Ascendant here. What can be worked out is that the Moon owns only Cancer, so he is the Ascendant lord for a Cancer Ascendant and otherwise rules one house by counting signs, for example the 2nd from Gemini and the 12th from Leo. That is arithmetic, not a ruling on whether pearl suits you. Chart placement matters too: the Moon is debilitated in Scorpio and exalted in Taurus. Consult a qualified astrologer before wearing. The Monday practices + silver items are safe universal remedies."},
        ),
        llm_summary=(
            'Keypoints:\n• Moon = karaka of mind (manas), emotion, mother, mental peace\n• Moon remedies matter MORE than other planet remedies for mental wellbeing\n• Classical: (1) Monday Gauri/Krishna worship, (2) Somvar vrat / Solah Somvar, (3) Chandra Beej mantra "Om Shraam Shreem Shraum Sah Chandramase Namah" 108x, (4) silver items (glass, ring), (5) Monday charity (rice, milk, white clothes), (6) serving mother, (7) Nadi Shodhana + Brahmi + sleep hygiene as modern complements\n• Day: Monday\n• Pearl (Moti) — safer than most but verify Ascendant\n• CRITICAL: complement — do not replace — professional mental healthcare'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="pitru-dosh-remedies", title="Pitru Dosh Remedies: Classical Rituals to Clear Ancestral Karma",
        summary="Pitru Dosh — ancestral karmic debt — is a popular astrology idea; no book we hold defines it. The traditional remedies are simple: Pitru Paksha shraddha, tarpan (water offering), feeding a Brahmin+cow+crow on death anniversaries, monthly Amavasya practice, and Gaya tri-pindi shraddha (we cite no source for any rule on when it is needed). This guide walks the traditional remedies and says where to be cautious.",
        seo_title="Pitru Dosh Remedies: Shraddha, Tarpan, Gaya Pilgrimage",
        seo_description="Classical Pitru Dosh remedies — Pitru Paksha shraddha, tarpan, Ganesha worship, Gaya pilgrimage. Every remedy under ₹500 (except optional Gaya trip).",
        category="Doshas", hero_image="/static/learn/pitru-dosh-remedies/hero.svg", read_time="9 min", last_updated="2026-07",
        related=("pitru-dosh", "kaal-sarp-dosh", "sade-sati", "chandra-moon-remedies"),
        faqs=(
            {"q": "How much does Pitru Dosh puja actually cost?", "a": "We hold no source for what a Pitru Dosh puja should cost, so we give no figure. Be cautious of anyone quoting a very large sum for a 'Pitru Shanti Yagna' or a Kaal Sarp puja, and remember the Gaya pilgrimage adds travel."},
            {"q": "What is Pitru Paksha and when is it?", "a": "The 15-day period preceding Sharad Navratri (typically September). Dedicated to ancestor offerings. Peak remedial window for Pitru Dosh. Minimum practice: daily tarpan facing south with sesame water, feed a Brahmin+cow+crow at least once, avoid celebrations."},
            {"q": "Do I need to go to Gaya?", "a": "We cite no source for any rule on when a Gaya visit is needed, so we do not say that you need one. Alternatives if Gaya is not accessible: Trimbakeshwar (Nagbali + Narayan Bali), Kurukshetra during eclipses, Rameshwaram for South Indian traditions. We cite no source for whether annual Pitru Paksha observance is enough on its own."},
            {"q": "How do I know if I really have Pitru Dosh?", "a": "Classical signatures: Sun heavily afflicted by Rahu/Saturn, 9th/12th house lords afflicted, Rahu-Ketu on 9th-3rd or 12th-6th axis. Life patterns: repeated obstacles despite competence, children delayed, money slips through fingers, frequent ancestor-related dreams. Verify with proper chart reading before investing in remedies."},
        ),
        llm_summary=(
            'Keypoints:\n• Pitru Dosh = ancestral karmic debt (Sun+Rahu/Saturn affliction, 9th/12th house issues)\n• 6 classical remedies: (1) Pitru Paksha 15-day observance (tarpan, feed Brahmin/cow/crow), (2) annual death anniversary tarpan (Barsi), (3) monthly Amavasya practice, (4) Gaya tri-pindi shraddha (no cited rule for when it is needed), (5) Ganesha + Vishnu worship (Ekadashi vrat), (6) serving living elders\n• Cost: no held source prices a remedy; be cautious of a very large quote; Gaya adds travel'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="kaal-sarp-dosh-remedies", title="Kaal Sarp Dosh Remedies: Classical Practices That Actually Work",
        summary="Kaal Sarp Dosh — all 7 non-shadow planets on one side of the Rahu-Ketu axis. Remedies: worship of Rahu's and Ketu's own deities (Durga or Narasimha, Ganesha), the combined Rahu+Ketu Beej mantras, and traditional practices such as Nag Panchami observance, Shiva worship on Mondays and the silver serpent offering, with Trimbakeshwar Nagbali (we cite no source for any rule on when it is needed). This guide walks seven remedies, says which are classical and which are tradition, and keeps strong guardrails against exploitation.",
        seo_title="Kaal Sarp Dosh Remedies: Shiva Puja, Nag Panchami, Trimbakeshwar",
        seo_description="Kaal Sarp Dosh remedies — Rahu and Ketu's deities, Nag Panchami, silver serpent offering, Trimbakeshwar Nagbali. Anti-exploitation guide with cost checks.",
        category="Doshas", hero_image="/static/learn/kaal-sarp-dosh-remedies/hero.svg", read_time="9 min", last_updated="2026-07",
        related=("kaal-sarp-dosh", "rahu-remedies", "ketu-remedies", "pitru-dosh-remedies"),
        faqs=(
            {"q": "How much does Trimbakeshwar Kaal Sarp Puja cost?", "a": "We hold no source for what a Trimbakeshwar puja should cost, so we give no figure. In our view an urgent demand for a large sum is a reason for caution. Go through the temple trust, not touts approaching at the town."},
            {"q": "Is Kaal Sarp Dosh really that serious?", "a": "It's real when all 7 planets are truly between Rahu and Ketu on one semicircle. Check your chart with our free /kaal-sarp-check tool first. Rao, whom we hold, calls the pattern highly problematic and says it usually works to about age 40; it is a specific pattern with named 12 types (Anant, Kulik, Padma, etc.) each with distinct life themes."},
            {"q": "When is Nag Panchami?", "a": "5th day of the bright half of Shravana month (typically August). Traditional annual serpent-worship day. Some add it to Kaal Sarp remedies as a custom; we cite no source for that tie. Fast during the day, offer milk to serpent images at temple, perform Nag Devata puja."},
            {"q": "Can I do KSD remedy at home instead of Trimbakeshwar?", "a": "Yes. Regular worship of Rahu's and Ketu's deities (Durga or Narasimha, Ganesha), Nag Panchami observance, silver serpent offering, and Rahu+Ketu Beej mantras done consistently at home are the accessible starting point; Monday Shiva visits are a devotional tradition you may add. We cite no source for any rule on when a Trimbakeshwar pilgrimage is needed; if you choose to go, give it the time to do it well."},
        ),
        llm_summary=(
            'Keypoints:\n• Kaal Sarp Dosh = all 7 non-shadow planets on one semicircle of Rahu-Ketu axis\n• 7 remedies; only (1) the deities of Rahu and Ketu and (4) the Beej mantras are classical, the rest is tradition: (1) Rahu: Durga or Narasimha, Ketu: Ganesha (Monday Shiva worship + Om Namah Shivaya 108x is a devotional tradition, not the deity of either node), (2) Nag Panchami annual observance (fast + serpent milk offering), (3) silver serpent offering at Shiva temple or river (once), (4) Rahu+Ketu Beej mantras combined 108x each, (5) Trimbakeshwar Nagbali Puja (no cited rule for when it is needed), (6) symbolic serpent-serving (donate to reptile rescues), (7) year-long weekly practice\n• Cost: no held source prices a remedy; be cautious of a very large quote'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="manglik-remedies", title="Manglik Remedies: Practices to Soften Mars in Marriage Charts",
        summary="Manglik Dosh (Mangal Dosh) remedies focus on softening Mars's placement in the six qualifying houses (1, 2, 4, 7, 8, 12; the sources we work from list five and treat the 1st as an optional addition, which Shubh Bhagya counts) that the modern books we work from link to marriage friction, though they disagree on how much weight the dosha deserves. Of the seven practices here, only matching another Manglik is a Manglik antidote in a book we hold; Hanuman and Mars's other deities, toor daal and Red Coral follow a modern textbook's general Mars table, and the rest, Kumbh Vivah included, is devotional or folk tradition. Check cancellation first: the sources disagree on the cancellations and on how much weight the dosha deserves.",
        seo_title="Manglik Remedies: Hanuman Worship, Kumbh Vivah, Matching",
        seo_description="Manglik Dosh remedies compared: Hanuman worship, Tuesday practices, Kumbh Vivah, matching another Manglik. What the sources hold, and what is tradition.",
        category="Doshas", hero_image="/static/learn/manglik-remedies/hero.svg", read_time="9 min", last_updated="2026-07",
        related=("manglik-dosh", "mangal-mars-in-vedic-astrology", "mars-remedies", "kundali-matching-ashtakoot-guna-milan"),
        faqs=(
            {"q": "Is Kumbh Vivah remedy legitimate?", "a": "It is a folk-remedial practice, not a classical one (we have found no classical source for it), offered for severe uncancelled Manglik before marriage — marriage to a clay pot (kumbh) or peepal tree that 'consumes' the first Manglik-marriage karma. We hold no source for what it should cost, so we give no figure. Not universally accepted by modern astrologers; some question efficacy."},
            {"q": "Do I need to check Manglik cancellation before doing remedies?", "a": "YES — this is the most important first step. Use our /manglik-check tool, which checks the commonly listed cancellations it implements (Cancer/Leo Lagna Yogakaraka, Jupiter aspect, own-sign Mars, etc.) and shows which applied. Some charts are cancelled by the commonly listed rules, and one author says much importance need not be given to the dosha."},
            {"q": "Can red coral (Moonga) cancel Manglik?", "a": "Red Coral is Mars's gemstone in Rao's table but can backfire when Mars is a functional malefic for your Ascendant. NEVER wear coral without proper chart analysis. Hanuman worship + Tuesday practices are safe universal remedies that don't need chart verification."},
            {"q": "What if I'm Manglik and my partner is not?", "a": "One held antidote list says that when both partners are Manglik the dosha is cancelled; it names no severity condition. Many retellings add that the two doshas should be of comparable strength, but we have not found that condition in a book we hold, so we treat it as ours: Shubh Bhagya grades Manglik low, moderate or high, counts equal or adjacent grades as comparable, and will not cancel a low against a high. That band is our convention, not scripture. If mismatch: soften with Hanuman practices (or Narasimha, Kartikeya or Rudra, Mars's other deities) + Kumbh Vivah before marriage. Also: many 'mismatch' cases are actually cancelled Manglik in one or both charts — verify with our /manglik-check tool first."},
        ),
        llm_summary=(
            'Keypoints:\n• Manglik = Mars in 1/2/4/7/8/12 counted from ALL THREE of Lagna, Moon and Venus (any one frame qualifying is enough); the sources we work from list 2/4/7/8/12 and treat the 1st as an optional addition, which Shubh Bhagya counts\n• CHECK CANCELLATION FIRST — some Manglik is cancelled by commonly listed rules, sources disagree (Cancer/Leo Lagna, Jupiter aspect, own-sign Mars, matching a Manglik partner)\n• 7 remedies: (1) Hanuman worship (Chalisa daily, Ashtak Tuesdays), (2) the other Mars deities (Narasimha, Kartikeya, Rudra; Vishnu devotions are devotion, not a Mars remedy), (3) Mars Beej mantra "Om Kraam Kreem Kraum Sah Bhaumaya Namah" 108x, (4) Tuesday charity (toor daal/arhar — Mars grain per Rao, jaggery, red items), (5) Kumbh Vivah before marriage for severe cases (folk-remedial practice; no classical source found), (6) Ashtakoot Guna Milan matching (Manglik-Manglik: one held antidote list cancels the dosha when both partners are Manglik and names no severity condition; comparable severity is a condition Bhagya adds itself, stated as ours not scripture: equal or adjacent grades on low/moderate/high are comparable, a low does not cancel a high), (7) behavioural (exercise, avoid red meat/alcohol during intensive remedy)\n• Day: Tuesday\n• Red Coral needs chart check; unsafe as blanket remedy\n• ONLY SOURCED MANGLIK ANTIDOTE: matching a Manglik partner (Raman); everything else is Mars propitiation or tradition'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="dhana-yoga-wealth-combinations", title="Dhana Yogas: 9 Classical Wealth Combinations to Check in Your Kundli",
        summary="Dhana Yogas — wealth combinations in your Kundli — form when the lords of the 2nd, 5th, 9th, and 11th houses interact favourably with each other or with strong benefics. Classical texts (BPHS, Phaladeepika, Saravali) list dozens; this guide covers the 9 most consequential: Lakshmi Yoga, Chandra-Mangala, Guru-Mangala, Kubera Yoga, Vasumati, Adhi Yoga, Neelkantha, Panch Mahapurush wealth angles, and Vipreeta Raja Yoga.",
        seo_title="Dhana Yogas: 9 Wealth Combinations in Your Kundli",
        seo_description="9 classical Dhana Yogas (wealth combinations) — Lakshmi Yoga, Kubera Yoga, Vasumati, Vipreeta Raja Yoga. When Dasha activates them, wealth arrives.",
        category="Yogas", hero_image="/static/learn/dhana-yoga-wealth-combinations/hero.svg", read_time="10 min", last_updated="2026-07",
        related=("panch-mahapurush-yoga", "gajakesari-yoga", "financial-struggles", "shukra-venus-in-vedic-astrology", "2nd-lord-placement-wealth-guide", "11th-lord-placement-gains-guide"),
        faqs=(
            {"q": "Which is the strongest Dhana Yoga?", "a": "No single one dominates — the strength comes from multiple yogas combined. Lakshmi Yoga (9th lord well-placed + Venus in kendra) is the classical wealth-blessing archetype. Vipreeta Raja Yoga (dusthana lord exchange) often marks self-made wealth. Both together in one chart is exceptional."},
            {"q": "Do I need multiple Dhana Yogas or is one enough?", "a": "A single strong Dhana Yoga can produce comfortable wealth. Major wealth typically requires 2-3+ combined Dhana Yogas activating in overlapping Dasha periods. Also need supporting infrastructure: strong Jupiter, well-placed 2nd house lord, no severe Saturn afflictions."},
            {"q": "What if I have Dhana Yogas but still struggle financially?", "a": "The yogas need the right Dasha window to activate. If you're in an unsupportive Mahadasha (Rahu, Saturn, or 6th/8th/12th lord's Dasha), even strong yogas underperform. Also: yogas produce POTENTIAL — actual wealth needs effort + right decisions. Some charts also have Vipreeta Raja Yoga which produces wealth AFTER adversity, not before."},
            {"q": "How do I check Dhana Yogas in my chart?", "a": "Generate your free Janma Kundli on Shubh Bhagya — the Yogas panel automatically detects most Dhana Yogas including Panch Mahapurush, Gajakesari, and others. For deeper wealth analysis, combine with the 2nd Lord and 11th Lord placement guides."},
            {"q": "What is Vipreeta Raja Yoga?", "a": "The counterintuitive wealth yoga — formed when the lords of the 6th, 8th, and 12th houses (all dusthanas) exchange positions among themselves. Effect: wealth arises from overcoming adversity. Often present in rags-to-riches biographies and self-made wealthy people. The obstacles themselves become the ladder."},
        ),
        llm_summary=(
            'Keypoints:\n• Dhana Yoga = wealth combination from interaction of 2nd + 5th + 9th + 11th house lords with benefics\n• 9 most consequential: Lakshmi Yoga (9L in own/exalted + Venus in kendra), Chandra-Mangala (Moon+Mars), Guru-Mangala (Jupiter+Mars), Kubera Yoga (2L+11L+Jupiter in kendras), Vasumati (benefics in 3/6/10/11), Adhi Yoga (benefics 6/7/8 from Moon), Neelkantha (Jupiter+Mercury), Panch Mahapurush wealth (Ruchaka/Bhadra/Hamsa/Malavya/Shasha), Vipreeta Raja Yoga (6/8/12 lords exchange)\n• Activation: Mahadasha of yoga-planet, Antardasha of 2/5/9/11 lord, Jupiter transit over yoga planet\n• Single yoga = comfortable wealth; 2-3+ combined = major potential; still needs effort'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="2nd-lord-placement-wealth-guide", title="2nd Lord Placement Guide: Where the Ruler of Wealth Sits Shapes Your Money Life",
        summary="The 2nd lord — the planet ruling the sign in your 2nd house — directs your wealth, family, speech, and accumulated resources. Where it sits across the 12 houses shapes HOW money enters your life and what kind of resources you accumulate. Companion to the 7th Lord (marriage) and 10th Lord (career) placement guides.",
        seo_title="2nd Lord in Different Houses: How Your Wealth Pattern Reads",
        seo_description="Where your 2nd lord (ruler of wealth) sits across 12 houses shapes your money life. Complete classical reading of all 12 placements with modifier rules.",
        category="Life Questions", hero_image="/static/learn/2nd-lord-placement-wealth-guide/hero.svg", read_time="9 min", last_updated="2026-07",
        related=("dhana-yoga-wealth-combinations", "7th-lord-placement-marriage-guide", "10th-lord-in-6th-house-career", "financial-struggles"),
        faqs=(
            {"q": "What does 2nd lord in 11th house mean?", "a": "Second-strongest placement after own house. Networks, elder siblings, group ventures drive wealth. Multiple income streams. Classical marker for successful traders and network-based entrepreneurs. Amplified further if 2nd + 11th lords are conjunct."},
            {"q": "Is 2nd lord in 6th house always bad for wealth?", "a": "No. 6th is a dusthana but wealth here often accumulates through service industries, litigation, medicine, or debt-financing (banking). Recurring inflows AND outflows; requires financial discipline. Softeners like Jupiter aspect can transform this into a strong service-industry wealth signature."},
            {"q": "What if 2nd lord is in own house (2nd)?", "a": "Strongest placement (Swakshetra). Family wealth is stable, savings accumulate naturally, native speaks with authority. Classical marker for family businesses running across generations."},
            {"q": "Does 2nd lord in 12th house mean no wealth?", "a": "Not 'no wealth' — wealth flows outward. Spending on travel, luxury, charity, foreign lands, spiritual pursuits. Best when consciously channelled. Combined with Vipreeta Raja Yoga, this can flip to unusual wealth patterns. Alone, native tends toward experience-wealth rather than material-wealth."},
            {"q": "How do I find my 2nd lord?", "a": "Look at which sign is in your 2nd house — that sign's ruling planet is your 2nd lord. Aries/Scorpio = Mars, Taurus/Libra = Venus, Gemini/Virgo = Mercury, Cancer = Moon, Leo = Sun, Sagittarius/Pisces = Jupiter, Capricorn/Aquarius = Saturn. Generate your free Kundli on Shubh Bhagya to see it computed."},
        ),
        llm_summary=(
            'Keypoints:\n• 2nd lord = ruler of sign in 2nd house = director of wealth, family, speech, accumulated resources\n• Best placements: 2nd (own), 11th (gains), 9th (fortune), 5th (creative)\n• Weakest (require softeners): 6th (service+debt), 8th (hidden/sudden), 12th (outflow)\n• Kendra placements (1/4/7/10): wealth becomes central life theme\n• Modifiers: Jupiter aspect blesses; Saturn delays; Rahu adds sudden/foreign patterns\n• 2nd+11th lord conjunction = classic Dhana Yoga\n• Companion to 7th Lord (marriage) + 10th Lord (career) + 11th Lord (gains) placement guides'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    # ─── Muhurat cluster (#94, #95, #103, #104) ───────────────────────
    Article(
        slug="vivah-muhurat-2027", title="Vivah Muhurat 2027 — Rules for Auspicious Wedding Dates",
        summary="A Vivah Muhurat is not just a 'good day' — it's a specific window where eight criteria align: Guru + Shukra visibility, no Malamas (Adhik Maas), no Kharmas, no Chaturmas, favourable nakshatra, favourable tithi with no Dagdha yoga, no Panchak, no eclipse. Panchak and the tithi rule are checked against B.V. Raman's Muhurtha; the others are widely followed conventions our finder applies, labelled as such. This guide walks the 2027 rules, seasonal patterns, personal chart intersections, and honest guidance beyond the calendar.",
        seo_title="Vivah Muhurat 2027 — Rules for Wedding Dates",
        seo_description="Vivah Muhurat 2027 — 8 criteria for wedding dates, sourced rules marked apart from convention. Windows: Jan-Feb, mid-Apr to Jun, mid-Nov onwards.",
        category="Life Questions", hero_image="/static/learn/vivah-muhurat-2027/hero.svg", read_time="8 min", last_updated="2026-11",
        related=("marriage-timing-kundli", "kundali-matching-ashtakoot-guna-milan", "manglik-dosh", "griha-pravesh-muhurat-2026-2027"),
        faqs=(
            {"q": "Which months in 2027 are best for marriage?", "a": "Jan-Feb 2027 (winter window), mid-Apr to Jun 2027 (spring/summer, most popular — Kharmas/Meenmas runs mid-March to mid-April, so the spring window opens mid-April), and mid-Nov 2027 onwards (post-Chaturmas resumption). Chaturmas (mid-Jul to mid-Nov) is traditionally weddings-restricted. There is no Adhik Maas in 2027, so no intercalary-month blackout applies."},
            {"q": "What is Deva Uthani Ekadashi and why does it matter?", "a": "Deva Uthani Ekadashi marks the end of Chaturmas — Vishnu 'awakens' from his four-month sleep. This day resumes auspicious ceremonies including weddings. Typically falls in mid-November. Post-Deva-Uthani through spring is the year's densest wedding season."},
            {"q": "Can I get married during Chaturmas?", "a": "Custom says no; modern practice varies by region and family. If you must marry during Chaturmas, consult a priest for compensating rituals. The tradition's rationale: Vishnu (protector of dharmic bonds) is sleeping, so ceremonies lack full blessing."},
            {"q": "What is Panchak and why avoid it?", "a": "5-day period when Moon transits the last 5 nakshatras (Dhanishta latter half through Revati). Panchak is widely considered inauspicious for many ceremonies including weddings, and B.V. Raman's Muhurtha treats the Moon's passage through it as one to avoid. Almanacs also name sub-types (Mrityu Panchak on Saturday, Roga Panchak on Tuesday) that carry extra caution in popular practice; we have not checked those against the books this site holds."},
            {"q": "How do I match a wedding date to my kundli specifically?", "a": "Use our free /manglik-check + /sade-sati-check tools for both partners. Then generate full kundlis via /kundli. Check nakshatra harmony with the intended date's nakshatra, avoid Rahu-Rahu or Ketu-Ketu antardashas, and confirm no severe Sade Sati Peak. We're building a personalised Muhurat Finder tool."},
        ),
        llm_summary=(
            'Keypoints:\n• Vivah Muhurat = wedding date meeting 8 criteria (Panchak and tithi checked against Raman Muhurtha; Kharmas, Chaturmas, Dagdha and the eclipse margin are widely followed conventions, not rules from the books this site holds)\n• (1) Guru + Shukra visible above horizon uncombust, (2) not Malamas/Adhik Maas, (3) not Kharmas (Sun in Sagittarius or Pisces), (4) not Chaturmas (mid-Jul to mid-Nov), (5) favourable nakshatra, (6) favourable tithi with no Dagdha yoga, (7) no Panchak, (8) no eclipse\n• 2027 windows: Jan-Feb (winter), mid-Apr to Jun (spring/summer), mid-Nov onwards (post-Chaturmas peak); no Adhik Maas in 2027\n• Nakshatras the finder credits: Rohini, Mrigashira, Magha, Uttara Phalguni, Hasta, Swati, Anuradha, Mula, Uttara Ashadha, Uttara Bhadrapada, Revati\n• Personal factors matter: Sade Sati Peak caution, Rahu antardasha caution, Manglik-Manglik matching preferred\n• Personalised date computation deferred to Muhurat Finder tool (#108)'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="griha-pravesh-muhurat-2026-2027", title="Griha Pravesh Muhurat 2026-27 — Auspicious House-Warming Dates",
        summary="Griha Pravesh (house-warming) marks entry into a new home. Three kinds of entry are commonly distinguished (Apoorva, Sapoorva, Dwandwa), and this guide uses nine criteria for auspicious dates, labelling which are widely followed conventions rather than rules from the books this site holds. Dates cluster around Nov 2026 (post-Diwali) through May 2027 (pre-Chaturmas). Personal chart matters — this guide walks the criteria, personal factors, and honest guidance on modern practical constraints like builder handover dates.",
        seo_title="Griha Pravesh Muhurat 2026-27 — House-Warming Dates",
        seo_description="Griha Pravesh Muhurat 2026-27 — 9 criteria, three types (Apoorva/Sapoorva/Dwandwa), personal factors, guidance on developer handover conflicts.",
        category="Life Questions", hero_image="/static/learn/griha-pravesh-muhurat-2026-2027/hero.svg", read_time="7 min", last_updated="2026-11",
        related=("vivah-muhurat-2027", "gochar-2026-planetary-transits", "kaal-sarp-dosh", "sade-sati"),
        faqs=(
            {"q": "What is the best month for Griha Pravesh in 2027?", "a": "Given the 9 criteria, prime windows are late Nov 2026 (Dev Uthani onwards, peak season), Dec 2026-Feb 2027 (winter window, minus the Kharmas break from mid-December to mid-January), and mid-Apr to Jun 2027 (spring/summer — Kharmas/Meenmas runs mid-March to mid-April, so the spring window opens mid-April). Chaturmas (mid-Jul to mid-Nov) is traditionally avoided. There is no Adhik Maas in 2027, so no intercalary-month blackout applies."},
            {"q": "Can I do Griha Pravesh during Chaturmas?", "a": "Traditional practice: no. Modern flexibility varies. If forced (developer handover): do a symbolic entry (bring water, diya, small idol) on an auspicious muhurat, delay full ceremony to next window, or perform compensating ritual via a priest."},
            {"q": "Does my personal chart matter for Griha Pravesh?", "a": "Yes. A universally-good date can be personally difficult if your moon nakshatra clashes with the date's nakshatra, you're in a Rahu-Rahu antardasha, or currently in Sade Sati Peak. Use our free /sade-sati-check + /kundli tools for personal factors."},
            {"q": "What if the builder's possession date isn't auspicious?", "a": "Common modern conflict. Options: (1) perform symbolic entry on auspicious muhurat before moving, (2) do provisional entry on handover date and full ceremony later, (3) consult priest for compensating ritual. Never let a bad date force a bad ceremony — always check with an astrologer."},
            {"q": "Do I need a priest?", "a": "For full traditional Griha Pravesh, yes — the ceremony involves specific mantras + fire ritual + specific offerings a householder cannot easily do alone. For simpler observance: bring water, milk, honey, diya into the new home while chanting Gayatri or Vishnu Sahasranama, distribute prasad, and follow up with full ceremony later."},
        ),
        llm_summary=(
            'Keypoints:\n• Griha Pravesh = house-warming ceremony, 3 types (Apoorva new, Sapoorva returning, Dwandwa inherited)\n• 9 criteria (Chaturmas, Kharmas, Dagdha and eclipse are widely followed conventions, not rules from the books this site holds): Guru visible + favourable nakshatra + favourable tithi + no Chaturmas + no Kharmas (Sun in Sagittarius or Pisces) + no Dagdha yoga + no eclipse + no Panchak + auspicious weekday (Mon/Wed/Thu/Fri best)\n• 2026-27 windows: late Nov 2026 (Dev Uthani onwards, peak), Dec-Feb (winter, minus mid-Dec to mid-Jan Kharmas), mid-Apr to Jun 2027 (spring)\n• Personal factors: moon nakshatra harmony, Sade Sati Peak caution, Rahu antardasha caution\n• Builder handover conflict: symbolic entry on auspicious muhurat + full ceremony later'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="diwali-muhurat-2026", title="Diwali Muhurat 2026 — Complete 5-Day Ritual Windows",
        summary="Diwali 2026 spans five days of specific muhurats — Dhanteras (buying), Naraka Chaturdashi (cleansing), Lakshmi Puja (main), Govardhan (food offering), Bhai Dooj (sibling bond). Each has its own auspicious window. This guide walks the classical muhurat rules for all five days.",
        seo_title="Diwali Muhurat 2026 — Dhanteras, Lakshmi Puja, Bhai Dooj",
        seo_description="Diwali Muhurat 2026 — all 5 days: Dhanteras buying window, Lakshmi Puja pradosh kaal, Govardhan Puja, Bhai Dooj afternoon muhurat. Classical rules.",
        category="Life Questions", hero_image="/static/learn/diwali-muhurat-2026/hero.svg", read_time="6 min", last_updated="2026-07",
        related=("griha-pravesh-muhurat-2026-2027", "vivah-muhurat-2027", "shani-saturn", "sade-sati", "karva-chauth-2026"),
        faqs=(
            {"q": "When is Lakshmi Puja on Diwali 2026?", "a": "Falls on the Amavasya of Kartik month (typically late Oct or early Nov 2026 — verify exact date with Panchang). Puja can be performed in Pradosh Kaal (~6-8 PM, most common), Nishita Kaal (midnight, traditional tantric), or Mahanishita Kaal (deep night, specialised)."},
            {"q": "What time is the Dhanteras buying muhurat?", "a": "Traditional Dhanteras buying window is Pradosh Kaal — roughly 6-8 PM local time on Dhanteras evening. Gold, silver, brass, utensils, and vehicle purchases are considered especially auspicious in this window. Verify exact times for your city via Panchang."},
            {"q": "Should businesses do Chopda Pujan on Diwali?", "a": "Yes — Chopda Pujan (worshipping new account books) is traditional for businesses on Diwali night, ideally during Pradosh Kaal Lakshmi Puja. Symbolises starting the new financial year with Lakshmi's blessing. Choose the muhurat that fits your local Panchang."},
            {"q": "What is Govardhan Puja?", "a": "Falls on Pratipada of Kartik Shukla paksha (day after Diwali). Commemorates Krishna lifting Govardhan hill. Traditional practice: prepare Annakut (mountain of foods), offer to Krishna, distribute as prasad. Morning muhurat preferred."},
        ),
        llm_summary=(
            'Keypoints:\n• Diwali 2026 = 5-day sequence: Dhanteras, Naraka Chaturdashi (Chhoti Diwali), Lakshmi Puja, Govardhan Puja, Bhai Dooj\n• Dhanteras: Pradosh Kaal (~6-8 PM) buying window\n• Lakshmi Puja: Pradosh Kaal most common, also Nishita (midnight), Mahanishita (deep night)\n• Business Chopda Pujan on Diwali night\n• Govardhan: Annakut morning muhurat\n• Bhai Dooj: afternoon Aparahnakaal, sisters apply tilak to brothers\n• Location-dependent: exact windows via Panchang for your city'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="karva-chauth-2026", title="Karva Chauth 2026 — Complete Vrat Timing, Moon Sighting, and Muhurat",
        summary="Karva Chauth 2026 is the classical fast observed by married women for husband's wellbeing. Falls on 4th tithi of Kartik Krishna paksha (October 2026). This guide walks the 2026 timing, hour-by-hour vrat sequence (sargi, nirjala fast, puja, moon sighting, breaking fast), classical significance, and honest modern guidance on observance including health cautions.",
        seo_title="Karva Chauth 2026 — Vrat Timing, Moon Rise, Puja Muhurat",
        seo_description="Karva Chauth 2026 timing — sargi pre-dawn, nirjala vrat, evening puja, moonrise (~8:15-8:45 PM Delhi). Classical rules + honest modern guidance.",
        category="Life Questions", hero_image="/static/learn/karva-chauth-2026/hero.svg", read_time="6 min", last_updated="2026-07",
        related=("vivah-muhurat-2027", "chandra-moon-in-vedic-astrology", "kundali-matching-ashtakoot-guna-milan"),
        faqs=(
            {"q": "When is Karva Chauth 2026?", "a": "Falls on 4th tithi (Chaturthi) of Krishna paksha in Kartik month — typically late October or early November 2026. Verify exact date via Panchang."},
            {"q": "What time is moonrise on Karva Chauth 2026?", "a": "Location-dependent. For Delhi: approximately 8:15-8:45 PM local time. For other cities: check Panchang moonrise times for the specific Karva Chauth date. The moon must be sighted to break the fast."},
            {"q": "Can I do Karva Chauth if I'm pregnant or on medication?", "a": "Never do nirjala vrat (without water) if pregnant, nursing, diabetic, or on medication that requires food/water. Observe modified vrat (with water) instead, or skip entirely — your health matters more than any ritual."},
            {"q": "Is Karva Chauth only for Hindu women?", "a": "Traditionally observed within Hindu married women's practice, but modern observance varies. Some observe as personal choice from any background; some observe for same-sex partners; some men observe for their wives. The vrat's core is intention + care + community — how you frame it is personal."},
        ),
        llm_summary=(
            'Keypoints:\n• Karva Chauth = 4th tithi Kartik Krishna paksha, Oct 2026\n• Sequence: Sargi pre-dawn (mother-in-law offers meal), nirjala vrat from sunrise, Pradosh Kaal puja (community), moonrise (~8:15-8:45 PM Delhi), husband feeds first sip\n• Classical significance: sindoor-strengthening, community observance, discipline, devotional bhakti\n• Health-first: no nirjala vrat if pregnant/diabetic/medication; consent matters\n• Modern flexibility: same-sex partners, non-traditional families, some men observe'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    Article(
        slug="11th-lord-placement-gains-guide", title="11th Lord Placement Guide: How Your Gains and Ambitions Take Shape",
        summary="The 11th lord — planet ruling the sign in your 11th house (Labha Bhava) — directs your gains, income, ambitions, and network. Where it sits across the 12 houses shapes HOW gains arrive. 11th lord in own house or 2nd brings direct accumulation; in 10th brings career-driven gains; in 12th brings foreign/spiritual gains that don't accumulate materially.",
        seo_title="11th Lord in Different Houses: How Your Gains Pattern Reads",
        seo_description="Where your 11th lord (ruler of gains) sits shapes how income arrives — 12 house placements with classical readings.",
        category="Life Questions", hero_image="/static/learn/11th-lord-placement-gains-guide/hero.svg", read_time="8 min", last_updated="2026-07",
        related=("dhana-yoga-wealth-combinations", "2nd-lord-placement-wealth-guide", "7th-lord-placement-marriage-guide"),
        faqs=(
            {"q": "What does 11th lord in 12th house mean?", "a": "Gains flow outward — foreign lands, luxury, spiritual pursuits, charity. Wealth doesn't accumulate materially; goes to experiences. Combined with 2nd lord in accumulating house, this can produce a natural spend-what-you-earn pattern. Best when consciously channelled to meaningful causes."},
            {"q": "Is 11th lord in 6th house good for career?", "a": "For employment yes, for business less. Service industries, competition-based earnings, medicine, law. Recurring income patterns. Enemies-become-clients paradox: obstacles become opportunities."},
            {"q": "What if 11th lord is in own house (11th)?", "a": "Strongest placement. Multiple simultaneous income streams. Networks are prosperous. Group ventures succeed. Elder siblings supportive. Combined with strong 2nd lord = classic multi-source wealth signature."},
            {"q": "How is 11th lord different from 2nd lord?", "a": "2nd lord = wealth accumulated and held (savings, family wealth). 11th lord = wealth as it arrives (income, gains, network profits). Ideally both are strong; if only one is strong, that domain dominates the wealth story (high earner but poor saver = strong 11th + weak 2nd)."},
        ),
        llm_summary=(
            'Keypoints:\n• 11th lord = ruler of Labha Bhava = director of gains, income, ambitions, network, elder siblings\n• Strongest placements: 11th (own), 10th (career-driven), 2nd (accumulating gains), 9th (fortune-blessed)\n• Weakest placements: 8th (hidden/sudden), 12th (outward flow)\n• 6th house placement: employment > business, service-industry wealth\n• Modifiers: Jupiter aspect blesses; Saturn disciplines; Rahu adds sudden/foreign patterns\n• 2L+11L conjunction/exchange = classic Dhana Yoga\n• DIFFERENCE from 2nd lord: 11th = gains ARRIVING, 2nd = wealth ACCUMULATED'
        ),
        qa_status="qa-passed", qa_date="2026-07-30",
    ),
    # ─── Numerology ──────────────────────────────────────────────────────
    # The first non-Vedic article in /learn (#203). It carries its own
    # category rather than joining "Concepts" precisely so that the split is
    # visible: everything else here is Jyotish from the Sanskrit sources, and
    # this is a modern Western system. The article opens by saying so.
    Article(
        slug="name-numerology-explained",
        title="Name Numerology: Which Name Actually Counts",
        summary="In name numerology the name that counts is the one people actually call you \u2014 not the one on your documents. How the birth number and name number divide the work, why spelling changes the answer, and the confidence check for when the two agree.",
        seo_title="Name Numerology: Which Name Actually Counts",
        seo_description="The name that counts is the one people call you, not the one on your documents. Chaldean name numerology explained honestly \u2014 including what it cannot do.",
        category="Numerology",
        hero_image="/static/learn/name-numerology-explained/hero.svg",
        read_time="7 min",
        last_updated="2026-08",
        related=(),
        faqs=(
            {"q": "Which name should I use for numerology \u2014 my full legal name or my nickname?", "a": "The name you are most known by. In this tradition it is the most-used given name and surname together that produce the key number, and where the surname is more in evidence than the given name, the surname is taken. Your passport is not the test; what people say when they talk about you is."},
            {"q": "Can I have two name numbers?", "a": "Yes, and legitimately. Someone always addressed formally at work should compute that name and read it against their professional life, while using the name they are called at home for private matters. The two govern different rooms of the same life and are not in competition."},
            {"q": "Does spelling change my name number?", "a": "Yes. Every letter carries a value, so a different spelling gives a different number. This matters especially for Indian names written in English, where transliteration is unsettled: Sanjay and Sanjai, Shubh and Subh, Lakshmi and Laxmi are different numbers. Score the spelling you actually write."},
            {"q": "What does it mean if my name number and birth number are the same?", "a": "It is a confidence check on your input, not a promise about your life. The birth number is fixed and reliable while the name is the part a reading can get wrong, so agreement between them indicates you have picked the right name to read. Names that do not agree are entirely ordinary."},
            {"q": "Is numerology part of Vedic astrology?", "a": "No. Numerology as practised with English letters is a modern Western tradition. The foundational Sanskrit Jyotish texts \u2014 Brihat Parashara Hora Shastra, Brihat Jataka, Saravali, Phaladeepika \u2014 do not describe birth-date reduction or English-alphabet name numerology. It can be read alongside a Kundli, but it is not a second opinion on one."},
        ),
        qa_status="unaudited",
    ),
    Article(
        slug="makar-sankranti-2027",
        title="Makar Sankranti & Pongal 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Makar Sankranti 2027 is Friday, 15 January 2027 (Drik Panchang, New Delhi), and Pongal falls on the same solar day. The Sun's ingress into Makara is computed here for the evening before; this page states the date, the reckoning and the customs, and no time window.",
        seo_title="Makar Sankranti & Pongal 2027: Date, 15 January",
        seo_description="Makar Sankranti 2027 is Friday, 15 January (Drik Panchang, New Delhi). Pongal falls the same solar day. How the date is reckoned and how it is kept.",
        category="Life Questions",
        hero_image="/static/learn/makar-sankranti-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("vivah-muhurat-2027", "gochar-2027-planetary-transits", "diwali-muhurat-2026"),
        faqs=(
            {
                "q": "When is Makar Sankranti in 2027?",
                "a": "Makar Sankranti 2027 is on Friday, 15 January 2027, as listed by Drik Panchang for New Delhi. It is a solar festival, kept on the day of the Sun's entry into Makara (Capricorn) on the sidereal zodiac, so the lunar month conventions do not apply.",
            },
            {
                "q": "Is Makar Sankranti the same day as Pongal?",
                "a": "This site lists Pongal on the same day as Makar Sankranti, Friday, 15 January 2027 (Drik Panchang, New Delhi).",
            },
            {
                "q": "Why is the date 15 January in 2027 and not 14 January?",
                "a": "This site's ephemeris puts the Sun's entry into Makara at about 21:10 IST on the evening before, after sunset in New Delhi, while Drik Panchang lists the festival on the 15th. This page states both facts and does not give a rule joining them.",
            },
            {
                "q": "Does this page give a best time for the bath or the giving?",
                "a": "No. This site has no sourced time window for the day's rites, so none is given. A regional panchang for your city is the place to read one.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="vasant-panchami-2027",
        title="Vasant Panchami 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Vasant Panchami 2027 is Thursday, 11 February 2027 (Drik Panchang, New Delhi), Magha Shukla Panchami. This page states the date, how it is reckoned, when Panchami runs by this site's ephemeris and how the day is kept, with no time window for the puja.",
        seo_title="Vasant Panchami 2027: Date, 11 February",
        seo_description="Vasant Panchami 2027 is Thursday, 11 February (Drik Panchang, New Delhi), Magha Shukla Panchami. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/vasant-panchami-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("vivah-muhurat-2027", "makar-sankranti-2027", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "When is Vasant Panchami in 2027?",
                "a": "Vasant Panchami 2027 is on Thursday, 11 February 2027, as listed by Drik Panchang for New Delhi. It falls on the fifth tithi of Magha's waxing fortnight, Magha Shukla Panchami, and the date is the same whether a region counts months purnimanta or amanta.",
            },
            {
                "q": "Is Basant Panchami the same festival?",
                "a": "Yes. Basant Panchami is another spelling of the same day, and it is also kept as Saraswati Puja. In 2027 both fall on Thursday, 11 February 2027.",
            },
            {
                "q": "Can I hold a wedding or griha pravesh on Vasant Panchami 2027?",
                "a": "Not on the strength of this page. For New Delhi, this site's muhurat finder reads the Moon in Revati, a Panchak nakshatra, on 11 February 2027 and marks the day avoid for weddings. Confirm the tithi, the star and Panchak with your family priest or your panchang before planning either.",
            },
            {
                "q": "Does this page give a puja time?",
                "a": "No. This site has no sourced time window for the day's puja, so none is given. A regional panchang for your city is the place to read one.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="maha-shivratri-2027",
        title="Maha Shivratri 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Maha Shivratri 2027 is Saturday, 6 March 2027 (Drik Panchang, New Delhi), Phalguna Krishna Chaturdashi. This page states the date, how it is reckoned, which night it is, when Chaturdashi runs by this site's ephemeris and how the night is kept, with no time window for the puja.",
        seo_title="Maha Shivratri 2027: Date, 6 March",
        seo_description="Maha Shivratri 2027 is Saturday, 6 March (Drik Panchang, New Delhi), Phalguna Krishna Chaturdashi. How the date is reckoned and how the night is kept.",
        category="Life Questions",
        hero_image="/static/learn/maha-shivratri-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("vasant-panchami-2027", "makar-sankranti-2027", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "When is Maha Shivratri in 2027?",
                "a": "Maha Shivratri 2027 is on Saturday, 6 March 2027, as listed by Drik Panchang for New Delhi. It falls on Krishna Chaturdashi, the fourteenth tithi of the waning fortnight, and the observance is the night that begins on that Saturday evening and runs into Sunday.",
            },
            {
                "q": "Which night is Maha Shivratri in 2027?",
                "a": "The Saturday night. By this site's ephemeris, Chaturdashi runs from about 12:04 IST on Saturday to about 13:47 IST the following day (computed here, not Drik Panchang's), so it is the tithi running at the middle of that night. The Friday night falls on Trayodashi and the Sunday night on Amavasya.",
            },
            {
                "q": "Is Maha Shivratri in Phalguna or Magha?",
                "a": "Both names are used for the same night. It is Phalguna Krishna Chaturdashi when months are counted purnimanta, which is how Drik Panchang prints it, and Magha Krishna Chaturdashi when they are counted amanta.",
            },
            {
                "q": "Does this page give a puja time?",
                "a": "No. This site has no sourced time window for the night's puja, so none is given. The only clock times here are computed on this site; a regional panchang for your city is the place to read a puja time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="holi-2027",
        title="Holi 2027: Date, Holika Dahan, How It Is Reckoned, How It Is Kept",
        summary="Holi 2027 is Monday, 22 March 2027 and Holika Dahan is the evening before, Sunday, 21 March 2027 (Drik Panchang, New Delhi). This page states both dates, how they are reckoned, which Purnima day is which, when the Purnima runs by this site's ephemeris and how the days are kept, with no time window for the fire.",
        seo_title="Holi 2027: Date, 22 March and Holika Dahan",
        seo_description="Holi 2027 is Monday, 22 March, with Holika Dahan on Sunday, 21 March (Drik Panchang, New Delhi). How the dates are reckoned and how they are kept.",
        category="Life Questions",
        hero_image="/static/learn/holi-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("maha-shivratri-2027", "vasant-panchami-2027", "makar-sankranti-2027"),
        faqs=(
            {
                "q": "When is Holi in 2027?",
                "a": "Holi 2027 is on Monday, 22 March 2027, as listed by Drik Panchang for New Delhi. It is the day of colours, the morning after the bonfire of Holika Dahan.",
            },
            {
                "q": "When is Holika Dahan in 2027?",
                "a": "Holika Dahan 2027 is on the evening of Sunday, 21 March 2027, as listed by Drik Panchang for New Delhi, the evening before Holi. Drik prints it against Phalguna Shukla Purnima.",
            },
            {
                "q": "Is the Purnima on 21 or 22 March 2027?",
                "a": "It touches both days. By this site's ephemeris the Purnima begins at about 18:22 IST on the Sunday and ends at about 16:14 IST on the Monday (computed here, not Drik Panchang's). By the sunrise rule the Purnima day is the Monday, and Drik Panchang lists the fire on the Sunday evening.",
            },
            {
                "q": "Does this page give a Holika Dahan muhurat?",
                "a": "No. This site has no sourced time window for the fire, so none is given. The only clock times here are the Purnima start and end and the sunset, computed on this site; a regional panchang for your city is the place to read a muhurat.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="ugadi-gudi-padwa-2027",
        title="Ugadi and Gudi Padwa 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Ugadi and Gudi Padwa 2027 are on Wednesday, 7 April 2027 (Drik Panchang, New Delhi), Chaitra Shukla Pratipada. This page states the date, how it is reckoned, which day the Pratipada belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Ugadi and Gudi Padwa 2027: Date, 7 April",
        seo_description="Ugadi and Gudi Padwa 2027 are on Wednesday, 7 April (Drik Panchang, New Delhi), Chaitra Shukla Pratipada. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/ugadi-gudi-padwa-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("holi-2027", "maha-shivratri-2027", "makar-sankranti-2027"),
        faqs=(
            {
                "q": "When are Ugadi and Gudi Padwa in 2027?",
                "a": "Ugadi and Gudi Padwa 2027 are on Wednesday, 7 April 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Chaitra, Shukla Pratipada, the first tithi of the waxing fortnight.",
            },
            {
                "q": "Which day is the Pratipada day in 2027?",
                "a": "Wednesday. By this site's ephemeris the Pratipada begins at about 05:21 IST on Wednesday and ends at about 04:29 IST the following day, a Thursday (computed here, not Drik Panchang's). It is running at Wednesday's sunrise, at about 06:05 IST, and at neither Tuesday's nor Thursday's.",
            },
            {
                "q": "Is the month Chaitra in both the amanta and purnimanta counts?",
                "a": "Yes for this day. Drik Panchang prints it as Chaitra, Shukla Pratipada under both counts, and this site's calendar follows the amanta month.",
            },
            {
                "q": "Does this page give a time window for the gudi or the pachadi?",
                "a": "No. This site has no sourced time window for raising the gudi, for the pachadi or for any rite, so none is given. The only clock times here are computed on this site; a regional panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="ram-navami-2027",
        title="Ram Navami 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Ram Navami 2027 is on Thursday, 15 April 2027 (Drik Panchang, New Delhi), Chaitra Shukla Navami. This page states the date, how it is reckoned, which day the Navami belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Ram Navami 2027: Date, 15 April",
        seo_description="Ram Navami 2027 is on Thursday, 15 April (Drik Panchang, New Delhi), Chaitra Shukla Navami. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/ram-navami-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("ugadi-gudi-padwa-2027", "holi-2027", "maha-shivratri-2027"),
        faqs=(
            {
                "q": "When is Ram Navami in 2027?",
                "a": "Ram Navami 2027 is on Thursday, 15 April 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Chaitra, Shukla Navami, the ninth tithi of the waxing fortnight.",
            },
            {
                "q": "Which day is the Navami day in 2027?",
                "a": "Thursday. By this site's ephemeris the Navami begins at about 15:24 IST on Wednesday and ends at about 13:21 IST on Thursday (computed here, not Drik Panchang's). It is running at Thursday's sunrise, at about 05:56 IST, and at neither Wednesday's nor Friday's.",
            },
            {
                "q": "Does Drik Panchang print more than one date for Ram Navami in 2027?",
                "a": "For New Delhi, no. Drik Panchang prints one date for Ram Navami in 2027, with no tradition named beside it; a local panchang for your city is the reference for yours.",
            },
            {
                "q": "Does this page give a time window for any rite?",
                "a": "No. This site has no sourced time window for any rite, so none is given. The only clock times here are computed on this site; a local panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="hanuman-jayanti-2027",
        title="Hanuman Jayanti 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Hanuman Jayanti 2027 is on Tuesday, 20 April 2027 (Drik Panchang, New Delhi), Chaitra Shukla Purnima. This page states the date, how it is reckoned, which day the Purnima belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Hanuman Jayanti 2027: Date, 20 April",
        seo_description="Hanuman Jayanti 2027 is on Tuesday, 20 April (Drik Panchang, New Delhi), Chaitra Shukla Purnima. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/hanuman-jayanti-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("ram-navami-2027", "ugadi-gudi-padwa-2027", "holi-2027"),
        faqs=(
            {
                "q": "When is Hanuman Jayanti in 2027?",
                "a": "Hanuman Jayanti 2027 is on Tuesday, 20 April 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Chaitra, Shukla Purnima, the fifteenth tithi of the waxing fortnight.",
            },
            {
                "q": "Which day is the Purnima day in 2027?",
                "a": "Tuesday. By this site's ephemeris the Purnima begins at about 04:52 IST on Tuesday and ends at about 03:57 IST on Wednesday (computed here, not Drik Panchang's). It is running at Tuesday's sunrise, at about 05:51 IST, and at neither Monday's nor Wednesday's.",
            },
            {
                "q": "Does Drik Panchang print more than one date for Hanuman Jayanti in 2027?",
                "a": "For New Delhi, no. Drik Panchang prints one date for Hanuman Jayanti in 2027, with no tradition named beside it; a local panchang for your city is the reference for yours.",
            },
            {
                "q": "Does this page give a time window for any rite?",
                "a": "No. This site has no sourced time window for any rite, so none is given. The only clock times here are computed on this site; a local panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="akshaya-tritiya-2027",
        title="Akshaya Tritiya 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Akshaya Tritiya 2027 is on Sunday, 9 May 2027 (Drik Panchang, New Delhi), Vaishakha Shukla Tritiya. This page states the date, how it is reckoned, which day the Tritiya belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Akshaya Tritiya 2027: Date, 9 May",
        seo_description="Akshaya Tritiya 2027 is on Sunday, 9 May (Drik Panchang, New Delhi), Vaishakha Shukla Tritiya. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/akshaya-tritiya-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("hanuman-jayanti-2027", "ram-navami-2027", "ugadi-gudi-padwa-2027"),
        faqs=(
            {
                "q": "When is Akshaya Tritiya in 2027?",
                "a": "Akshaya Tritiya 2027 is on Sunday, 9 May 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Vaishakha, Shukla Tritiya, the third tithi of the waxing fortnight.",
            },
            {
                "q": "Which day is the Tritiya day in 2027?",
                "a": "Sunday. By this site's ephemeris the Tritiya begins at about 11:43 IST on Saturday and ends at about 09:04 IST on Sunday (computed here, not Drik Panchang's). It is running at Sunday's sunrise, and at neither Saturday's nor Monday's.",
            },
            {
                "q": "Can one Tritiya touch two days?",
                "a": "Yes, a tithi can span two civil days. This Tritiya begins on Saturday after sunrise and ends on Sunday, so it touches both; this site gives the day on which it is running at sunrise, which is Sunday; a local panchang for your city is the reference for yours.",
            },
            {
                "q": "Does this page give a time window for any rite?",
                "a": "No. This site has no sourced time window for any rite, so none is given. The only clock times here are computed on this site; a local panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="vat-savitri-2027",
        title="Vat Savitri Vrat 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Vat Savitri Vrat 2027 is on Friday, 4 June 2027 (Drik Panchang, New Delhi), Jyeshtha Krishna Amavasya under the purnimanta count. This page states the date, how it is reckoned, which day the Amavasya belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Vat Savitri Vrat 2027: Date, 4 June",
        seo_description="Vat Savitri Vrat 2027 is on Friday, 4 June (Drik Panchang, New Delhi), Jyeshtha Amavasya. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/vat-savitri-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("akshaya-tritiya-2027", "hanuman-jayanti-2027", "ram-navami-2027"),
        faqs=(
            {
                "q": "When is Vat Savitri Vrat in 2027?",
                "a": "Vat Savitri Vrat 2027 is on Friday, 4 June 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Jyeshtha, Krishna Amavasya, the purnimanta name; under the amanta count the same Amavasya is Vaishakha, and the day is the same under both.",
            },
            {
                "q": "Which day is the Amavasya day in 2027?",
                "a": "Friday. By this site's ephemeris the Amavasya begins at about 04:06 IST on Friday and ends at about 01:10 IST on Saturday (computed here, not Drik Panchang's). It is running at Friday's sunrise, and at neither Thursday's nor Saturday's.",
            },
            {
                "q": "Can one Amavasya touch two days?",
                "a": "Yes, a tithi can span two civil days. This Amavasya begins on Friday before sunrise and ends on Saturday, so it touches both; this site gives the day on which it is running at sunrise, which is Friday; a local panchang for your city is the reference for yours.",
            },
            {
                "q": "Does this page give a time window for any rite?",
                "a": "No. This site has no sourced time window for any rite, so none is given. The only clock times here are computed on this site; a local panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="ganga-dussehra-2027",
        title="Ganga Dussehra 2027: Date, How It Is Reckoned, How It Is Kept",
        summary="Ganga Dussehra 2027 is on Sunday, 13 June 2027 (Drik Panchang, New Delhi), Jyeshtha Shukla Dashami. This page states the date, how it is reckoned, which day the Dashami belongs to, when it runs by this site's ephemeris and how the day is kept, with no time window for any rite.",
        seo_title="Ganga Dussehra 2027: Date, 13 June",
        seo_description="Ganga Dussehra 2027 is on Sunday, 13 June (Drik Panchang, New Delhi), Jyeshtha Shukla Dashami. How the date is reckoned and how the day is kept.",
        category="Life Questions",
        hero_image="/static/learn/ganga-dussehra-2027/hero.svg",
        read_time="4 min",
        last_updated="2026-12",
        related=("vat-savitri-2027", "akshaya-tritiya-2027", "hanuman-jayanti-2027"),
        faqs=(
            {
                "q": "When is Ganga Dussehra in 2027?",
                "a": "Ganga Dussehra 2027 is on Sunday, 13 June 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Jyeshtha, Shukla Dashami; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the amanta and purnimanta counts, so the day is the same under both.",
            },
            {
                "q": "Which day is the Dashami day in 2027?",
                "a": "Sunday. By this site's ephemeris the Dashami begins in the early hours of Sunday and ends just after 2 am on Monday (computed here, not Drik Panchang's). It is running at Sunday's sunrise, and at neither Saturday's nor Monday's.",
            },
            {
                "q": "Can one Dashami touch two days?",
                "a": "Yes, a tithi can span two civil days. This Dashami begins on Sunday before sunrise and ends on Monday, so it touches both; this site gives the day on which it is running at sunrise, which is Sunday; a local panchang for your city is the reference for yours.",
            },
            {
                "q": "Does this page give a time window for any rite?",
                "a": "No. This site has no sourced time window for any rite, so none is given. The only clock times here are computed on this site; a local panchang for your city is the place to read a time.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="devshayani-ekadashi-2027",
        title="Devshayani Ekadashi 2027: Date, How It Is Reckoned, Chaturmas",
        summary="Devshayani Ekadashi 2027 is on Wednesday, 14 July 2027 (Drik Panchang, New Delhi), Ashadha Shukla Ekadashi. This page states the date, how it is reckoned, which day the Ekadashi belongs to when it spans two, and what this site does and does not say about Chaturmas, with no clock time and no window for any rite.",
        seo_title="Devshayani Ekadashi 2027: Date, 14 July",
        seo_description="Devshayani Ekadashi 2027 is on Wednesday, 14 July (Drik Panchang, New Delhi), Ashadha Shukla Ekadashi. How the date is reckoned, and Chaturmas.",
        category="Life Questions",
        hero_image="/static/learn/devshayani-ekadashi-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("ganga-dussehra-2027", "vivah-muhurat-2027", "griha-pravesh-muhurat-2026-2027", "devuthani-ekadashi-2027"),
        faqs=(
            {
                "q": "When is Devshayani Ekadashi in 2027?",
                "a": "Devshayani Ekadashi 2027 is on Wednesday, 14 July 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Ashadha, Shukla Ekadashi; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the amanta and purnimanta counts, so the day is the same under both.",
            },
            {
                "q": "Which day is the Ekadashi day in 2027, Tuesday or Wednesday?",
                "a": "Wednesday. By this site's ephemeris the Ekadashi begins just after noon on Tuesday and ends in the early afternoon on Wednesday (computed here, not taken from Drik Panchang). It is running at Wednesday's sunrise, and at neither Tuesday's nor Thursday's.",
            },
            {
                "q": "Does the Dwadashi touch Thursday?",
                "a": "Dwadashi, the twelfth tithi, is the one running at Thursday's sunrise. The Ekadashi has ended before then, so by the sunrise rule Thursday does not carry it; this site names no clock time, and a local panchang for your city is the reference for yours.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite, no claim about what the day achieves and no story of it, because this site has none of these from a source. On Chaturmas it says only that this site has not found a rule in the books it holds, and follows the custom that the pause is lifted at Devuthani Ekadashi.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="devuthani-ekadashi-2027",
        title="Devuthani Ekadashi 2027: Date and How the Day Is Reckoned",
        summary="Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027 (Drik Panchang, New Delhi), Kartika Shukla Ekadashi. This page states the date, how it is reckoned, which day the Ekadashi belongs to when it spans two, and what this site does and does not say about Chaturmas, with no clock time and no window for any rite.",
        seo_title="Devuthani Ekadashi 2027: Date, 10 November",
        seo_description="Devuthani Ekadashi 2027 is on Wednesday, 10 November (Drik Panchang, New Delhi), Kartika Shukla Ekadashi. How the date is reckoned, and Chaturmas.",
        category="Life Questions",
        hero_image="/static/learn/devuthani-ekadashi-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("devshayani-ekadashi-2027", "chhath-puja-2027", "vivah-muhurat-2027", "tulsi-vivah-2027"),
        faqs=(
            {
                "q": "When is Devuthani Ekadashi in 2027?",
                "a": "Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Kartika, Shukla Ekadashi, and this site's own sunrise rule gives the same Wednesday.",
            },
            {
                "q": "Which day is the Ekadashi day in 2027, Tuesday or Wednesday?",
                "a": "Wednesday. By this site's ephemeris the Ekadashi begins on Tuesday morning and ends on Wednesday morning (computed here, not taken from Drik Panchang). It is running at Wednesday's sunrise, and at neither Tuesday's nor Thursday's.",
            },
            {
                "q": "What does this page not give?",
                "a": "No clock time and no time window for any rite appear here, and nothing on what the day is good for or on any story of it, since this site holds no source for these. On Chaturmas it says only that this site has not found a rule in the books it holds, and follows the custom that the pause is lifted at Devuthani Ekadashi.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="tulsi-vivah-2027",
        title="Tulsi Vivah 2027: Date and How the Day Is Reckoned",
        summary="Tulsi Vivah 2027 is on Thursday, 11 November 2027 (Drik Panchang, New Delhi), Kartika Shukla Dwadashi. This page states the date, how it is reckoned, and which day the Dwadashi belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Tulsi Vivah 2027: Date, 11 November",
        seo_description="Tulsi Vivah 2027 is on Thursday, 11 November (Drik Panchang, New Delhi), Kartika Shukla Dwadashi. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/tulsi-vivah-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("devuthani-ekadashi-2027", "vivah-muhurat-2027", "devshayani-ekadashi-2027", "kartika-purnima-2027"),
        faqs=(
            {
                "q": "When is Tulsi Vivah in 2027?",
                "a": "Tulsi Vivah 2027 is on Thursday, 11 November 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Kartika, Shukla Dwadashi, and this site's own sunrise rule gives the same Thursday.",
            },
            {
                "q": "Which day is the Dwadashi day in 2027, Wednesday or Thursday?",
                "a": "Thursday. By this site's ephemeris the Dwadashi begins on Wednesday morning and ends on Thursday morning (computed here, not taken from Drik Panchang). It is running at Thursday's sunrise, and at neither Wednesday's nor Friday's.",
            },
            {
                "q": "What does this page not give?",
                "a": "No clock time and no time window for any rite appear here, and nothing on what the day is good for, on how it is observed or on any story of it, since this site holds no source for these.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="kartika-purnima-2027",
        title="Kartika Purnima 2027: Date and How the Day Is Reckoned",
        summary="Kartika Purnima 2027 is on Sunday, 14 November 2027 (Drik Panchang, New Delhi), Kartika Shukla Purnima. This page states the date, how it is reckoned, and which day the Purnima belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Kartika Purnima 2027: Date, 14 November",
        seo_description="Kartika Purnima 2027 is on Sunday, 14 November (Drik Panchang, New Delhi), Kartika Shukla Purnima. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/kartika-purnima-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("tulsi-vivah-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "kalabhairav-jayanti-2027"),
        faqs=(
            {
                "q": "When is Kartika Purnima in 2027?",
                "a": "Kartika Purnima 2027 is on Sunday, 14 November 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Kartika, Shukla Purnima, and this site's own sunrise rule gives the same Sunday.",
            },
            {
                "q": "Which day is the Purnima day in 2027, Saturday or Sunday?",
                "a": "Sunday. By this site's ephemeris the Purnima begins on Saturday morning and ends on Sunday morning (computed here, not taken from Drik Panchang). It is running at Sunday's sunrise, and at neither Saturday's (Chaturdashi) nor Monday's (Pratipada).",
            },
            {
                "q": "What does this page not give?",
                "a": "No clock time and no time window for any rite appear here, and nothing on what the day is good for, on how it is observed, on its customs or on any story of it, since this site holds no source for these.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="kalabhairav-jayanti-2027",
        title="Kalabhairav Jayanti 2027: Date and Which Day It Is",
        summary="Kalabhairav Jayanti 2027 is on Saturday, 20 November 2027 (Drik Panchang, New Delhi), Margashirsha Krishna Ashtami. This page states the date, how it is reckoned and which day the Ashtami belongs to, with no clock time, no window for any rite and no custom.",
        seo_title="Kalabhairav Jayanti 2027: Date, 20 November",
        seo_description="Kalabhairav Jayanti 2027 is on Saturday, 20 November (Drik Panchang, New Delhi), Krishna Ashtami. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/kalabhairav-jayanti-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("kartika-purnima-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "vivah-panchami-2027"),
        faqs=(
            {
                "q": "When is Kalabhairav Jayanti in 2027?",
                "a": "Kalabhairav Jayanti 2027 is on Saturday, 20 November 2027, as listed by Drik Panchang for New Delhi (recorded 2026-11-21). It is the Krishna Ashtami, called Margashirsha Krishna Ashtami by purnimanta almanacs and Kartika Krishna Ashtami by amanta ones: the same night under two month names.",
            },
            {
                "q": "Is the day Saturday or Sunday?",
                "a": "Saturday, on the reckoning used here: the day on which the Ashtami is running after sunset. By this site's ephemeris the Ashtami begins on Saturday evening and ends on Sunday, just before sunset (computed here with the Swiss Ephemeris, not taken from Drik Panchang). It is running at Sunday's sunrise too, so an almanac that reckons by the sunrise tithi may list Sunday; this page does not say which reckoning a given almanac follows.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite and no custom of the day, because this site holds no source for how Kalabhairav Jayanti is kept. The date is Drik Panchang's for New Delhi, and the Ashtami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="vivah-panchami-2027",
        title="Vivah Panchami 2027: Date and Which Day It Is",
        summary="Vivah Panchami 2027 is on Friday, 3 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Panchami. This page states the date, how it is reckoned and why it is Friday and not Thursday, with no clock time, no window for any rite and no custom.",
        seo_title="Vivah Panchami 2027: Date, 3 December",
        seo_description="Vivah Panchami 2027 is on Friday, 3 December (Drik Panchang, New Delhi), Shukla Panchami. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/vivah-panchami-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("kalabhairav-jayanti-2027", "tulsi-vivah-2027", "vivah-muhurat-2027", "gita-jayanti-2027"),
        faqs=(
            {
                "q": "When is Vivah Panchami in 2027?",
                "a": "Vivah Panchami 2027 is on Friday, 3 December 2027, as listed by Drik Panchang for New Delhi (recorded 2026-11-21). It is the Shukla Panchami, the fifth tithi of the bright fortnight of Margashirsha, the day on which Panchami is running at midday.",
            },
            {
                "q": "Is the day Thursday or Friday?",
                "a": "Friday, on the reckoning used here: the day on which the Panchami is running at midday. By this site's ephemeris the Panchami begins on Thursday afternoon and ends on Friday afternoon (computed here with the Swiss Ephemeris, not taken from Drik Panchang). It is running at Friday's sunrise and at midday, while on Thursday it begins only after midday; this page does not say which reckoning a given almanac follows.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite and no custom of the day, because this site holds no source for how Vivah Panchami is kept. The date is Drik Panchang's for New Delhi, and the Panchami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="gita-jayanti-2027",
        title="Gita Jayanti 2027 (Mokshada Ekadashi): Date and Which Day It Is",
        summary="Gita Jayanti 2027 is on Thursday, 9 December 2027 (Drik Panchang, New Delhi), Margashirsha Shukla Ekadashi. This page states the date, how it is reckoned and which day the Ekadashi belongs to, with no clock time, no window for any rite and no custom.",
        seo_title="Gita Jayanti 2027: Date, 9 December",
        seo_description="Gita Jayanti 2027 (Mokshada Ekadashi) is on Thursday, 9 December (Drik Panchang, New Delhi), Shukla Ekadashi. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/gita-jayanti-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "dattatreya-jayanti-2027"),
        faqs=(
            {
                "q": "When is Gita Jayanti in 2027?",
                "a": "Gita Jayanti 2027 is on Thursday, 9 December 2027, as listed by Drik Panchang for New Delhi (recorded 2026-11-21). Drik Panchang prints the day against Margashirsha, Shukla Ekadashi, under the two names Gita Jayanti and Mokshada Ekadashi.",
            },
            {
                "q": "Is the day Wednesday or Thursday?",
                "a": "Thursday. Wednesday's sunrise falls in Dashami, the tithi before the Ekadashi. By this site's ephemeris the Ekadashi begins in the early hours of Thursday, before sunrise, and ends in the early hours of Friday, before Friday's sunrise (computed here with the Swiss Ephemeris, not taken from Drik Panchang). It is running at Thursday's sunrise; this page does not say which reckoning a given almanac follows.",
            },
            {
                "q": "What is the tithi at Friday's sunrise?",
                "a": "Dwadashi. By this site's ephemeris the Ekadashi is over before that sunrise; this page states the tithi and passes no judgement on it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite and no custom of the day, because this site holds no source for how Gita Jayanti is kept. The date is Drik Panchang's for New Delhi, and the Ekadashi start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="dattatreya-jayanti-2027",
        title="Dattatreya Jayanti 2027: Date and Which Day It Is",
        summary="Dattatreya Jayanti 2027 is on Monday, 13 December 2027 (Drik Panchang, New Delhi), Margashirsha Purnima. This page states the date, how it is reckoned and which day the Purnima belongs to, with no clock time, no window for any rite and no custom.",
        seo_title="Dattatreya Jayanti 2027: Date, 13 December",
        seo_description="Dattatreya Jayanti 2027 is on Monday, 13 December (Drik Panchang, New Delhi), Margashirsha Purnima. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/dattatreya-jayanti-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("gita-jayanti-2027", "kartika-purnima-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Dattatreya Jayanti in 2027?",
                "a": "Dattatreya Jayanti 2027 is on Monday, 13 December 2027, as listed by Drik Panchang for New Delhi (recorded 2026-11-21). Drik Panchang prints the day against Margashirsha Purnima, the full moon.",
            },
            {
                "q": "Is the day Sunday or Monday?",
                "a": "Monday. Sunday's sunrise falls in Chaturdashi, the tithi before the Purnima. By this site's ephemeris the Purnima begins late on Sunday night, before Monday's sunrise, and ends on Monday evening, after sunset (computed here with the Swiss Ephemeris, not taken from Drik Panchang). It is running at Monday's sunrise; this page does not say which reckoning a given almanac follows.",
            },
            {
                "q": "What is the tithi at Tuesday's sunrise?",
                "a": "Pratipada of the waning fortnight. By this site's ephemeris the Purnima is over before that sunrise; this page states the tithi and passes no judgement on it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite and no custom of the day, because this site holds no source for how Dattatreya Jayanti is kept, so for its customs ask your family or your priest. The date is Drik Panchang's for New Delhi, and the Purnima start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="raksha-bandhan-2027",
        title="Raksha Bandhan 2027: Date, How It Is Reckoned, Which Day",
        summary="Raksha Bandhan 2027 is on Tuesday, 17 August 2027 (Drik Panchang, New Delhi), Shravana Shukla Purnima. This page states the date, how it is reckoned, and which day the Purnima belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Raksha Bandhan 2027: Date, 17 August",
        seo_description="Raksha Bandhan 2027 is on Tuesday, 17 August (Drik Panchang, New Delhi), Shravana Shukla Purnima. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/raksha-bandhan-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("devshayani-ekadashi-2027", "ganga-dussehra-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Raksha Bandhan in 2027?",
                "a": "Raksha Bandhan 2027 is on Tuesday, 17 August 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Shravana, Shukla Purnima; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the amanta and purnimanta counts, so the day is the same under both.",
            },
            {
                "q": "Which day is the Purnima day in 2027, Monday or Tuesday?",
                "a": "Tuesday. By this site's ephemeris the Purnima begins in the late morning on Monday and ends in the early afternoon on Tuesday (computed here, not taken from Drik Panchang). It is running at Tuesday's sunrise, and at neither Monday's nor Wednesday's.",
            },
            {
                "q": "What is the tithi at Wednesday's sunrise?",
                "a": "The first tithi of the waning fortnight. The Purnima has ended before then, so by the sunrise rule Wednesday does not carry it; this site names no clock time, and a local panchang for your city is the reference for yours.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite, no claim about what the day achieves and no story of it, because this site has none of these from a source. The date is Drik Panchang's for New Delhi, and the Purnima start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="ganesh-chaturthi-2027",
        title="Ganesh Chaturthi 2027: Date, How It Is Reckoned, Which Day",
        summary="Ganesh Chaturthi 2027 is on Saturday, 4 September 2027 (Drik Panchang, New Delhi), Bhadrapada Shukla Chaturthi. This page states the date, how it is reckoned, and which day the Chaturthi belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Ganesh Chaturthi 2027: Date, 4 September",
        seo_description="Ganesh Chaturthi 2027 is on Saturday, 4 September (Drik Panchang, New Delhi), Bhadrapada Shukla Chaturthi. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/ganesh-chaturthi-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("raksha-bandhan-2027", "devshayani-ekadashi-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Ganesh Chaturthi in 2027?",
                "a": "Ganesh Chaturthi 2027 is on Saturday, 4 September 2027, as listed by Drik Panchang for New Delhi. Drik Panchang prints the day against Bhadrapada, Shukla Chaturthi; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the amanta and purnimanta counts, so the day is the same under both.",
            },
            {
                "q": "Which day is the Chaturthi day in 2027, Friday or Saturday?",
                "a": "Saturday. By this site's ephemeris the Chaturthi begins in the afternoon on Friday and ends a little after noon on Saturday (computed here, not taken from Drik Panchang). It is running at Saturday's sunrise, and at neither Friday's nor Sunday's.",
            },
            {
                "q": "What is the tithi at Sunday's sunrise?",
                "a": "Panchami. The Chaturthi has ended before then, so by the sunrise rule Sunday does not carry it; this site names no clock time, and a local panchang for your city is the reference for yours.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite, no claim about what the day achieves and no story of it, because this site has none of these from a source. The date is Drik Panchang's for New Delhi, and the Chaturthi start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="diwali-2027",
        title="Diwali 2027: Date, How It Is Reckoned, Which Day",
        summary="Diwali 2027 is on Friday, 29 October 2027 (Drik Panchang, New Delhi), the Amavasya of Ashwina by this site's amanta count. This page states the date, how it is reckoned, and which day the Amavasya belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Diwali 2027: Date, 29 October",
        seo_description="Diwali 2027 is on Friday, 29 October (Drik Panchang, New Delhi), the Amavasya of Ashwina. How the date is reckoned, and which day it is.",
        category="Life Questions",
        hero_image="/static/learn/diwali-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "sharad-purnima-2027", "karva-chauth-2027", "chhath-puja-2027"),
        faqs=(
            {
                "q": "When is Diwali in 2027?",
                "a": "Diwali 2027 is on Friday, 29 October 2027, as listed by Drik Panchang for New Delhi. This site's calendar follows the amanta count and names the day Ashwina Amavasya; the purnimanta count calls the same day Kartika Amavasya.",
            },
            {
                "q": "Which day is the Amavasya day in 2027, Thursday or Friday?",
                "a": "Friday. By this site's ephemeris the Amavasya begins in the late evening on Thursday and ends in the early evening on Friday, after sunset (computed here, not taken from Drik Panchang). It is running at Friday's sunrise, and at neither Thursday's nor Saturday's.",
            },
            {
                "q": "What is the tithi at Saturday's sunrise?",
                "a": "Pratipada. The Amavasya has ended before then, so by the sunrise rule Saturday does not carry it; this site names no clock time, and a local panchang for your city is the reference for yours.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite, no claim about what the day achieves and no story of it, because this site has none of these from a source. The date is Drik Panchang's for New Delhi, and the Amavasya start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="gita-jayanti-2026",
        title="Gita Jayanti 2026 (Mokshada Ekadashi): Date, How It Is Reckoned, Which Day",
        summary="Gita Jayanti 2026 is on Sunday, 20 December 2026 (Drik Panchang, New Delhi), the Ekadashi of Margashirsha's bright fortnight. This page states the date, how it is reckoned, and which day the Ekadashi belongs to when it spans two, with no clock time and no window for any rite.",
        seo_title="Gita Jayanti 2026: Date, 20 December",
        seo_description="Gita Jayanti 2026 (Mokshada Ekadashi) is on Sunday, 20 December (Drik Panchang, New Delhi), the Ekadashi of Margashirsha. How the date is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/gita-jayanti-2026/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("diwali-muhurat-2026", "devshayani-ekadashi-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Gita Jayanti in 2026?",
                "a": "Gita Jayanti 2026 is on Sunday, 20 December 2026, as listed by Drik Panchang for New Delhi. Drik Panchang also prints Mokshada Ekadashi against that day, under Margashirsha, Shukla Ekadashi.",
            },
            {
                "q": "Which day is the Ekadashi day in 2026, Saturday or Sunday?",
                "a": "Sunday. By this site's ephemeris the Ekadashi begins late in the evening on Saturday and ends in the evening on Sunday, after sunset (computed here, not taken from Drik Panchang). It is running at Sunday's sunrise, and at neither Saturday's nor Monday's.",
            },
            {
                "q": "What is the tithi at Monday's sunrise?",
                "a": "Dwadashi. The Ekadashi has ended before then, so by the sunrise rule Monday does not carry it; this site names no clock time, and a local panchang for your city is the reference for yours.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time, no time window for any rite, no claim about what the day achieves and no story of it, because this site has none of these from a source. The date is Drik Panchang's for New Delhi, and the Ekadashi start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="dattatreya-jayanti-2026",
        title="Dattatreya Jayanti 2026: Date, How It Is Reckoned, Which Day",
        summary="Dattatreya Jayanti 2026 is on Wednesday, 23 December 2026 (Drik Panchang, New Delhi), against a Purnima. This page states the date, how it is reckoned, and why this site's sunrise rule does not place the day, with no clock time and no time window.",
        seo_title="Dattatreya Jayanti 2026: Date, 23 December",
        seo_description="Dattatreya Jayanti 2026 is on Wednesday, 23 December (Drik Panchang, New Delhi), against a Purnima. How the date is reckoned and which day it belongs to.",
        category="Life Questions",
        hero_image="/static/learn/dattatreya-jayanti-2026/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("gita-jayanti-2026", "diwali-muhurat-2026", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Dattatreya Jayanti in 2026?",
                "a": "Drik Panchang (New Delhi) prints Dattatreya Jayanti on Wednesday, 23 December 2026, against a Purnima.",
            },
            {
                "q": "Which day is the Purnima day in 2026, Wednesday or Thursday?",
                "a": "For New Delhi, this Purnima begins late on Wednesday morning, after sunrise, and ends early on Thursday morning, before sunrise. This window is computed on this site, not taken from Drik Panchang, and another almanac may differ by a few minutes. No sunrise in New Delhi falls inside this Purnima, because it begins after Wednesday's sunrise and ends before Thursday's, so this site's sunrise rule does not place the day, and 23 December is Drik Panchang's date, not one this site derives.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not give a clock time, a time window or a way of keeping the day, and it tells no story of it. This site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Purnima start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="guru-purnima-2027",
        title="Guru Purnima 2027: Date, How It Is Reckoned, Which Day",
        summary="Guru Purnima 2027 is on Sunday, 18 July 2027 (Drik Panchang, New Delhi), against a Purnima. This page states the date, how it is reckoned, and which day the Purnima belongs to, with no clock time and no time window.",
        seo_title="Guru Purnima 2027: Date, 18 July",
        seo_description="Guru Purnima 2027 is on Sunday, 18 July (Drik Panchang, New Delhi), against a Purnima. How the date is reckoned and which day it belongs to.",
        category="Life Questions",
        hero_image="/static/learn/guru-purnima-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("devshayani-ekadashi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Guru Purnima in 2027?",
                "a": "Guru Purnima 2027 is on Sunday, 18 July 2027 (Drik Panchang, New Delhi), the Purnima of Ashadha's bright fortnight. Drik Panchang prints the day against Ashadha, Shukla Purnima.",
            },
            {
                "q": "Which day is the Purnima day in 2027, Saturday or Sunday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule the tithi at Saturday's sunrise is Chaturdashi, at Sunday's sunrise it is Purnima, and at Monday's sunrise it is the first tithi of the waning fortnight. This site's ephemeris reads the Purnima as beginning in the evening on Saturday and ending in the evening on Sunday, after sunset. These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes. So the Purnima began after Saturday's sunrise, was running at Sunday's, and had ended before Monday's; Sunday is the only day on which it is running at sunrise.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not give a clock time or a time window for any rite, and it does not say what the day is good for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. The date is Drik Panchang's for New Delhi. The Purnima start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="nag-panchami-2027",
        title="Nag Panchami 2027: Date, How It Is Reckoned, Which Day",
        summary="Nag Panchami 2027 is on Friday, 6 August 2027 (Drik Panchang, New Delhi), against a Panchami. This page states the date, how it is reckoned, and which day the Panchami belongs to, with no clock time and no time window.",
        seo_title="Nag Panchami 2027: Date, 6 August",
        seo_description="Nag Panchami 2027 is on Friday, 6 August (Drik Panchang, New Delhi), against a Panchami. How the date is reckoned and which day it belongs to.",
        category="Life Questions",
        hero_image="/static/learn/nag-panchami-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("raksha-bandhan-2027", "guru-purnima-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Nag Panchami in 2027?",
                "a": "Nag Panchami 2027 is on Friday, 6 August 2027 (Drik Panchang, New Delhi), the Panchami of Shravana's bright fortnight. Drik Panchang prints the day against Shravana, Shukla Panchami.",
            },
            {
                "q": "Which day is the Panchami day in 2027, Thursday, Friday or Saturday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule the tithi at Thursday's sunrise is Chaturthi, at Friday's sunrise it is Panchami, and at Saturday's sunrise it is Shashti. This site's ephemeris reads the Panchami as beginning in the early hours of Friday, before sunrise, and ending in the early hours of Saturday, before sunrise; it is running through all of Friday's daylight. These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes. The Panchami began after Thursday's sunrise, was running at Friday's, and had ended before Saturday's; Friday is the only day on which it is running at sunrise.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not give a clock time or a time window for any rite, and it does not say what the day is good for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. The date is Drik Panchang's for New Delhi. The Panchami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="krishna-janmashtami-2027",
        title="Krishna Janmashtami 2027: Date, How It Is Reckoned, Which Day",
        summary="Krishna Janmashtami 2027 is on Wednesday, 25 August 2027 (Drik Panchang, New Delhi), against an Ashtami. This page states the date, how it is reckoned, and which day the Ashtami belongs to, with no clock time and no time window.",
        seo_title="Krishna Janmashtami 2027: Date, 25 August",
        seo_description="Krishna Janmashtami 2027 is on Wednesday, 25 August (Drik Panchang, New Delhi), the Ashtami of the waning fortnight. How the date is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/krishna-janmashtami-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("raksha-bandhan-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027"),
        faqs=(
            {
                "q": "When is Krishna Janmashtami in 2027?",
                "a": "Krishna Janmashtami 2027 is on Wednesday, 25 August 2027 (Drik Panchang, New Delhi), the Ashtami of the waning fortnight. Drik Panchang prints the day against Bhadrapada, the eighth tithi of the waning fortnight.",
            },
            {
                "q": "Which day is the Ashtami day in 2027, Tuesday, Wednesday or Thursday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule the tithi at Tuesday's sunrise is Saptami, at Wednesday's sunrise it is Ashtami, and at Thursday's sunrise it is Navami. This site's ephemeris reads the Ashtami as beginning on Tuesday evening, after Tuesday's sunset, and ending on Wednesday evening, after Wednesday's sunset; it is running through all of Wednesday's daylight. These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes. The Ashtami began after Tuesday's sunrise, was running at Wednesday's, and had ended before Thursday's; Wednesday is the only day on which it is running at sunrise. On the night that begins on Tuesday evening the Ashtami is running through midnight; on the night that begins on Wednesday evening it has ended before midnight; this page uses the sunrise rule and no other.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not give a clock time or a time window for any rite, and it does not say what the day is good for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. The date is Drik Panchang's for New Delhi. The Ashtami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="pongal-2027",
        title="Pongal 2027: Date, the Four Tamil Days and the Tamil Sunset Reckoning",
        summary="Thai Pongal 2027 is on Friday, 15 January 2027 (Drik Panchang, New Delhi). This page states the date, the Sun's entry into Makara against Chennai's sunset and sunrise, and the four days by name, with no clock time for any rite.",
        seo_title="Pongal 2027: Thai Pongal Date, 15 January",
        seo_description="Thai Pongal 2027 is on Friday, 15 January (Drik Panchang, New Delhi). The Sun's entry, the Tamil sunset reckoning and the four days.",
        category="Life Questions",
        hero_image="/static/learn/pongal-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("makar-sankranti-2027", "vivah-muhurat-2027", "gochar-2027-planetary-transits"),
        faqs=(
            {
                "q": "When is Thai Pongal in 2027?",
                "a": "Thai Pongal 2027 is on Friday, 15 January 2027 (Drik Panchang, New Delhi).",
            },
            {
                "q": "When does the Sun enter Makara in 2027, and is that before or after sunset?",
                "a": "This site's ephemeris puts the Sun's entry into Makara at about 21:10 IST on Thursday evening. Thursday's sunset in Chennai is about 18:01 IST, so the entry is about three hours after it; Friday's sunrise in Chennai is about 06:35 IST. This site's reference defines a day as running from sunrise to sunset and a night as running from sunset to the next sunrise; the entry is therefore in the night that ends at Friday's sunrise. Tamil almanacs are reported to count a Sun entry into Makara after sunset as starting the new month the next day; this site's corpus has no statement of that rule, so it is given here as an almanac convention and not as a sourced rule, and it is applied to 2027 only.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not give a clock time for any rite, and it does not say what any day of the festival means, what is done on it or what the day is good for. It tells no story of the day. This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. The date is Drik Panchang's for New Delhi. The Sun's entry, the sunset and the sunrise are this site's own computation, and the page carries 2027 only.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="navratri-2027",
        title="Navratri 2027: Date, and Why the Sunrise Rule Cannot Give It",
        summary="Navratri 2027 begins on Thursday, 30 September 2027 (Drik Panchang, New Delhi), the Pratipada of Ashwina's bright fortnight. This page states the date, how it is reckoned, and why the sunrise rule does not give it, with no clock time and no window for any rite.",
        seo_title="Navratri 2027: Date, 30 September",
        seo_description="Navratri 2027 begins on Thursday, 30 September (Drik Panchang, New Delhi), the Pratipada of Ashwina. How the date is reckoned, and why sunrise cannot give it.",
        category="Life Questions",
        hero_image="/static/learn/navratri-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("diwali-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027", "dussehra-2027"),
        faqs=(
            {
                "q": "When is Navratri in 2027?",
                "a": "Navratri 2027 begins on Thursday, 30 September 2027, as listed by Drik Panchang for New Delhi, which prints the Pratipada as running into early Friday morning. As this page defines it, Navratri begins on the Pratipada of the waxing fortnight of Ashwina. This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the purnimanta count, so the day is the same under both.",
            },
            {
                "q": "Which day is the Pratipada day in 2027, given that no sunrise falls in it?",
                "a": "Thursday is the date Drik Panchang gives. By this site's ephemeris the Pratipada begins on Thursday morning, after sunrise, and ends early on Friday morning, before sunrise (computed here, not taken from Drik Panchang), so no sunrise falls within it: the tithi at Thursday's sunrise is Amavasya and at Friday's it is Dwitiya. Counting the tithi that is running at sunrise gives the Pratipada to no day, and this page does not choose a day by a rule of its own. This site's reference defines a day as running from sunrise to sunset, and Thursday is the only day whose daytime the Pratipada touches. It does not say what rule Drik Panchang applies.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, and tells no story of it, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Pratipada start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="dussehra-2027",
        title="Dussehra 2027: Date, and Why the Sunrise Rule Points to the Next Day",
        summary="Dussehra 2027 is on Saturday, 9 October 2027 (Drik Panchang, New Delhi), the Dashami of Ashwina's bright fortnight. This page states the date, how it is reckoned, and why the sunrise rule points to the day after it, with no clock time and no window for any rite.",
        seo_title="Dussehra 2027: Date, 9 October",
        seo_description="Dussehra 2027 is on Saturday, 9 October (Drik Panchang, New Delhi), the Dashami of Ashwina. How the date is reckoned, and why sunrise points to Sunday.",
        category="Life Questions",
        hero_image="/static/learn/dussehra-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027", "sharad-purnima-2027", "karva-chauth-2027"),
        faqs=(
            {
                "q": "When is Dussehra in 2027?",
                "a": "Dussehra 2027 is on Saturday, 9 October 2027, as listed by Drik Panchang for New Delhi, which prints the Dashami as running into Sunday morning. As this page defines it, Dussehra is on the Dashami of the waxing fortnight of Ashwina. This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the purnimanta count, so the day is the same under both.",
            },
            {
                "q": "Which day is Dussehra in 2027, Saturday or Sunday?",
                "a": "Saturday is the date Drik Panchang gives. By this site's ephemeris the Dashami begins on Saturday morning, after sunrise, and ends late on Sunday morning (computed here, not taken from Drik Panchang), so exactly one sunrise falls within it, Sunday's: the tithi at Saturday's sunrise is Navami, at Sunday's it is Dashami, and at Monday's it is Ekadashi. Counting the tithi that is running at sunrise gives the Dashami to Sunday, and this page does not choose between the two days by a rule of its own. It does not say what rule Drik Panchang applies.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Dashami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="onam-2027",
        title="Onam 2027: Date, and the Nakshatra That Fixes It",
        summary="Onam 2027 is on Sunday, 12 September 2027 (Drik Panchang, New Delhi), the day of Shravana nakshatra with the Sun in Simha. This page states the date and how it is reckoned, with no clock time and no window for any rite.",
        seo_title="Onam 2027: Date, 12 September",
        seo_description="Onam 2027 is on Sunday, 12 September (Drik Panchang, New Delhi), the day of Shravana nakshatra with the Sun in Simha. How the date is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/onam-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("dussehra-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027", "hartalika-teej-2027"),
        faqs=(
            {
                "q": "When is Onam in 2027?",
                "a": "Onam 2027 is on Sunday, 12 September 2027, as listed by Drik Panchang for New Delhi, which prints the rule as \u201cSun in Simha & Shravana Nakshatra\u201d. This page follows that rule: Onam is the day the Moon is in the nakshatra Shravana while the Sun is in the sign Simha.",
            },
            {
                "q": "How is the date of Onam reckoned?",
                "a": "Onam is not kept by a tithi. It falls on the day the Moon is in the nakshatra Shravana, the 22nd of the 27 nakshatras, while the Sun is in the sign Simha, in the sidereal (Lahiri) zodiac. This site's ephemeris reads Shravana as beginning in the small hours of Sunday morning and ending early on Monday morning (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes). This page names no hour of the day at which the nakshatra must be running, and chooses the day by no rule of its own.",
            },
            {
                "q": "What is left off this page?",
                "a": "No clock time, no window for any rite, and no word on what the day is good for; no story and no custom of the day either, because this site holds no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Shravana times are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="hartalika-teej-2027",
        title="Hartalika Teej 2027: Date, and the Tithi That Fixes It",
        summary="Hartalika Teej 2027 is on Friday, 3 September 2027 (Drik Panchang, New Delhi), against Bhadrapada Shukla Tritiya. This page states the date and how it is reckoned, with no clock time and no window for any rite.",
        seo_title="Hartalika Teej 2027: Date, 3 September",
        seo_description="Hartalika Teej 2027 is on Friday, 3 September (Drik Panchang, New Delhi), against Bhadrapada Shukla Tritiya. How the day is chosen.",
        category="Life Questions",
        hero_image="/static/learn/hartalika-teej-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("ganesh-chaturthi-2027", "onam-2027", "krishna-janmashtami-2027", "rishi-panchami-2027"),
        faqs=(
            {
                "q": "When is Hartalika Teej in 2027?",
                "a": "Hartalika Teej 2027 is on Friday, 3 September 2027, as listed by Drik Panchang for New Delhi, against Bhadrapada Shukla Tritiya.",
            },
            {
                "q": "How is the date of Hartalika Teej reckoned?",
                "a": "A tithi is one 12 degree step in the angle between the Moon and the Sun, and Tritiya is the 3rd of the tithis 1 to 15 that make the Shukla half of the month. A tithi can span two civil days, so the day is chosen by a sunrise rule: the tithi at sunrise decides. By this site's own calculation Tritiya begins on Thursday afternoon and ends on Friday afternoon, after about 21 and a half hours, and at New Delhi Friday's sunrise is the only sunrise inside it, so the sunrise rule gives Friday, the same day Drik Panchang lists (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes).",
            },
            {
                "q": "What does this page leave out?",
                "a": "No clock time, no window for any rite, and nothing on what the day is good for; no story and no custom of the day either, because this site holds no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the times in words are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="rishi-panchami-2027",
        title="Rishi Panchami 2027: Date, and Why Two Days Are Named",
        summary="Rishi Panchami 2027 is on Saturday, 4 September 2027 (Drik Panchang, New Delhi), against Bhadrapada Shukla Panchami. This page states the date, how it is reckoned, and why the sunrise rule points to the day after it, with no clock time and no window for any rite.",
        seo_title="Rishi Panchami 2027: Date, 4 September",
        seo_description="Rishi Panchami 2027 is on Saturday, 4 September (Drik Panchang, New Delhi), against Bhadrapada Shukla Panchami. Why sunrise points to Sunday.",
        category="Life Questions",
        hero_image="/static/learn/rishi-panchami-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("ganesh-chaturthi-2027", "hartalika-teej-2027", "krishna-janmashtami-2027", "anant-chaturdashi-2027"),
        faqs=(
            {
                "q": "When is Rishi Panchami in 2027?",
                "a": "Rishi Panchami 2027 is on Saturday, 4 September 2027, as listed by Drik Panchang for New Delhi, against Bhadrapada Shukla Panchami. Drik Panchang lists it on this day and does not list it on the Sunday. This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the purnimanta count, so the day is the same under both.",
            },
            {
                "q": "Which day is Rishi Panchami in 2027, Saturday or Sunday?",
                "a": "Saturday is the date Drik Panchang gives. By this site's ephemeris the Panchami begins a little after noon on Saturday and ends late on Sunday morning, after nearly 23 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes), so exactly one sunrise falls within it, Sunday's: the tithi at Saturday's sunrise is Chaturthi, at Sunday's it is Panchami, and at Monday's it is Shashti. Counting the tithi that is running at sunrise gives the Panchami to Sunday, and this page does not choose between the two days by a rule of its own. It does not say what rule Drik Panchang applies.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Panchami start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="anant-chaturdashi-2027",
        title="Anant Chaturdashi 2027: Date and How It Is Reckoned",
        summary="Anant Chaturdashi 2027 is on Tuesday, 14 September 2027 (Drik Panchang, New Delhi), against Bhadrapada Shukla Chaturdashi. This page states the date, how it is reckoned, and which day the Chaturdashi belongs to, with no clock time and no window for any rite.",
        seo_title="Anant Chaturdashi 2027: Date, 14 September",
        seo_description="Anant Chaturdashi 2027 is on Tuesday, 14 September (Drik Panchang, New Delhi), against Bhadrapada Shukla Chaturdashi. Why sunrise points to the same day.",
        category="Life Questions",
        hero_image="/static/learn/anant-chaturdashi-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("ganesh-chaturthi-2027", "onam-2027", "rishi-panchami-2027", "pitru-paksha-2027"),
        faqs=(
            {
                "q": "When is Anant Chaturdashi in 2027?",
                "a": "Anant Chaturdashi 2027 is on Tuesday, 14 September 2027, as listed by Drik Panchang for New Delhi, against Bhadrapada Shukla Chaturdashi. Drik Panchang also lists Ganesh Visarjan on this day. This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the purnimanta count, so the day is the same under both.",
            },
            {
                "q": "Why does the sunrise rule give the same day for Anant Chaturdashi 2027?",
                "a": "A tithi belongs to the day on which it is running at sunrise. By this site's ephemeris the Chaturdashi begins a little after midnight at the start of Tuesday and ends in the small hours of Wednesday, after more than 26 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes), so exactly one sunrise falls within it, Tuesday's: the tithi at Monday's sunrise is Trayodashi, at Tuesday's it is Chaturdashi, and at Wednesday's it is Purnima. That gives the same Tuesday that Drik Panchang lists.",
            },
            {
                "q": "What does this page not give?",
                "a": "It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not describe Ganesh Visarjan beyond the date Drik Panchang lists for it, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Chaturdashi start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="pitru-paksha-2027",
        title="Pitru Paksha 2027: Date and How It Is Reckoned",
        summary="Pitru Paksha 2027 begins on Thursday, 16 September 2027 (Drik Panchang, New Delhi), on Krishna Pratipada. This page states the date, how it is reckoned, and which day the Pratipada belongs to by the sunrise rule in New Delhi, with no clock time and no window for any rite.",
        seo_title="Pitru Paksha 2027: Date, 16 September",
        seo_description="Pitru Paksha 2027 begins on Thursday, 16 September (Drik Panchang, New Delhi), on Krishna Pratipada. Why sunrise in New Delhi gives the same day.",
        category="Life Questions",
        hero_image="/static/learn/pitru-paksha-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("anant-chaturdashi-2027", "rishi-panchami-2027", "navratri-2027", "mahalaya-amavasya-2027"),
        faqs=(
            {
                "q": "When is Pitru Paksha in 2027?",
                "a": "Pitru Paksha 2027 begins on Thursday, 16 September 2027, as listed by Drik Panchang for New Delhi, on Krishna Pratipada. Drik Panchang prints the day as Ashwina, Krishna Pratipada, the purnimanta naming, in which a month ends with the waxing fortnight; the amanta count calls the same day Bhadrapada, Krishna Pratipada, so the day is the same under both.",
            },
            {
                "q": "Why does the sunrise rule give Thursday for Pitru Paksha 2027 in New Delhi?",
                "a": "A tithi belongs to the day on which it is running at sunrise. By this site's ephemeris the Pratipada begins in the early hours of Thursday, before sunrise, and ends early on Friday morning, about a quarter of an hour before Friday's sunrise in New Delhi, after a little over 25 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes), so exactly one New Delhi sunrise falls within it, Thursday's: the tithi at Wednesday's sunrise is Purnima, at Thursday's it is Pratipada, and at Friday's it is Dwitiya. That gives the same Thursday that Drik Panchang lists. The margin at Friday's sunrise is narrow, and sunrise comes earlier in cities further east, so the answer for another city can differ; use the Panchang for your city.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not describe the fortnight, the rites kept in it, who they are for, how long it lasts, how its days are assigned, or its closing day, and it gives no clock time and no time window for any rite, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Pratipada start and end are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="mahalaya-amavasya-2027",
        title="Sarva Pitru Amavasya 2027: Two Dates and How They Are Reckoned",
        summary="Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Wednesday, 29 September 2027; this site's sunrise reckoning places the Amavasya tithi on Thursday, 30 September 2027, in New Delhi. This page states both dates and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Sarva Pitru Amavasya 2027: 29 or 30 September",
        seo_description="Sarva Pitru Amavasya 2027: Drik Panchang lists Wednesday, 29 September; the sunrise rule in New Delhi gives Thursday, 30 September. Why they differ.",
        category="Life Questions",
        hero_image="/static/learn/mahalaya-amavasya-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027", "sharad-purnima-2027"),
        faqs=(
            {
                "q": "When is Sarva Pitru Amavasya in 2027?",
                "a": "Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Wednesday, 29 September 2027, in Ashwina, Krishna Amavasya. This site's sunrise reckoning places the Amavasya tithi on Thursday, 30 September 2027, in New Delhi. The two dates differ by one day, and this page shows which day the sunrise rule gives and does not choose between them.",
            },
            {
                "q": "Why do the two dates differ for Sarva Pitru Amavasya 2027?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By this site's ephemeris the Amavasya begins in the late morning of Wednesday and ends early on Thursday morning, a little under two hours after Thursday's sunrise in New Delhi, after about 21 hours (computed here, not taken from Drik Panchang). The tithi at Wednesday's sunrise is Krishna Chaturdashi and at Thursday's sunrise it is Amavasya, so the sunrise rule gives Thursday and Drik Panchang prints Wednesday. This page does not say why Drik Panchang prints Wednesday and does not choose between the two.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not describe what is kept on this day, who keeps it, or how it relates to any other day, and it gives no clock time and no time window for any rite, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The Wednesday date is Drik Panchang's for New Delhi; the Thursday date and the start and end of the Amavasya are this site's own computation, given in words.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="sharad-purnima-2027",
        title="Sharad Purnima 2027: Two Dates and How They Are Reckoned",
        summary="Drik Panchang (New Delhi) lists Sharad Purnima on Thursday, 14 October 2027; this site's sunrise reckoning places the Purnima tithi on Friday, 15 October 2027, in New Delhi. This page states both dates and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Sharad Purnima 2027: 14 or 15 October",
        seo_description="Sharad Purnima 2027: Drik Panchang lists Thursday, 14 October; the sunrise rule in New Delhi gives Friday, 15 October. Why the two days differ.",
        category="Life Questions",
        hero_image="/static/learn/sharad-purnima-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027"),
        faqs=(
            {
                "q": "When is Sharad Purnima in 2027?",
                "a": "Drik Panchang (New Delhi) lists Sharad Purnima on Thursday, 14 October 2027, in Ashwina, Shukla Purnima. This site's sunrise reckoning places the Purnima tithi on Friday, 15 October 2027, in New Delhi. Drik Panchang lists a Purnima on each of these two days, and the sunrise rule gives Friday; this page does not choose between them.",
            },
            {
                "q": "Why does Sharad Purnima 2027 fall on two days?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Thursday's sunrise is Shukla Chaturdashi, the 14th tithi, and at Friday's sunrise it is Purnima. This site's ephemeris reads the Purnima as beginning on Thursday evening, after Thursday's sunset in New Delhi, and ending on Friday evening, after Friday's sunset, so it lasts a little over 24 hours (computed here, not taken from Drik Panchang). Drik Panchang lists Sharad Purnima on the Thursday and Ashwina Purnima on the Friday, and the sunrise rule gives Friday. This page does not say why Drik Panchang lists these on two days and does not choose between the two days.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not describe what is kept on this day, who keeps it, or how it relates to any other day. It does not say which hours of any day suit any rite, and it does not say which of the two days to keep. This site has no sourced statement of any of these. The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Friday, and the start and end of the Purnima, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="karva-chauth-2027",
        title="Karva Chauth 2027: Two Dates and How They Are Reckoned",
        summary="Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027; this site's sunrise reckoning places the Chaturthi tithi on Tuesday, 19 October 2027, in New Delhi. This page states both dates and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Karva Chauth 2027: 18 or 19 October",
        seo_description="Karva Chauth 2027: Drik Panchang lists Monday, 18 October; the sunrise rule in New Delhi gives Tuesday, 19 October. Why the two days differ.",
        category="Life Questions",
        hero_image="/static/learn/karva-chauth-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),
        faqs=(
            {
                "q": "When is Karva Chauth in 2027?",
                "a": "Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027, in Kartika, Krishna Chaturthi. This site's sunrise reckoning places the Chaturthi tithi on Tuesday, 19 October 2027, in New Delhi. The two sources name different days, and the sunrise rule gives Tuesday; this page does not choose between them.",
            },
            {
                "q": "Why does Karva Chauth 2027 fall on two days?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Monday's sunrise is Krishna Tritiya, the third tithi of the waning fortnight, and at Tuesday's sunrise it is Krishna Chaturthi, the fourth. This site's ephemeris reads the Chaturthi as beginning on Monday evening, just after Monday's sunset in New Delhi, and ending on Tuesday afternoon, about an hour before Tuesday's sunset, so it lasts a little under 23 hours (computed here, not taken from Drik Panchang). This page does not say why Drik Panchang lists Monday and does not choose between the two days.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not describe what is kept on this day, who keeps it, or how it relates to any other day. It does not say which hours of any day suit any rite, and it does not say which of the two days to keep. This site has no sourced statement of any of these. The Monday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Tuesday, and the start and end of the Chaturthi, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="dhanteras-2027",
        title="Dhanteras 2027: Date and How the Day Is Reckoned",
        summary="Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027; this site's own sunrise rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Dhanteras 2027: Wednesday, 27 October",
        seo_description="Dhanteras 2027: Drik Panchang lists Wednesday, 27 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/dhanteras-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),
        faqs=(
            {
                "q": "When is Dhanteras in 2027?",
                "a": "Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027, in Kartika, Krishna Trayodashi. This site's own sunrise rule, applied for New Delhi, gives the same day.",
            },
            {
                "q": "Why is Dhanteras 2027 on a Wednesday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Tuesday's sunrise is Krishna Dwadashi, the twelfth tithi of the waning fortnight, and at Wednesday's sunrise it is Krishna Trayodashi, the thirteenth. This site's ephemeris reads the Trayodashi as beginning in the small hours of Wednesday, a little after midnight and well before Wednesday's sunrise in New Delhi, and ending late on Wednesday evening, after Wednesday's sunset, so it lasts a little under 22 hours (computed here, not taken from Drik Panchang). The Trayodashi begins and ends on Wednesday, so Wednesday's is the only sunrise inside it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which hours of any day suit any rite. This site has no sourced statement of any of these. The Wednesday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Wednesday, and the start and end of the Trayodashi, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="narak-chaturdashi-2027",
        title="Narak Chaturdashi 2027: Date and How the Day Is Reckoned",
        summary="Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027; this site's own sunrise rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Narak Chaturdashi 2027: Thursday, 28 October",
        seo_description="Narak Chaturdashi 2027: Drik Panchang lists Thursday, 28 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/narak-chaturdashi-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),
        faqs=(
            {
                "q": "When is Narak Chaturdashi in 2027?",
                "a": "Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027, in Kartika, Krishna Chaturdashi. This site's own sunrise rule, applied for New Delhi, gives the same day.",
            },
            {
                "q": "Why is Narak Chaturdashi 2027 on a Thursday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Wednesday's sunrise is Krishna Trayodashi, the thirteenth tithi of the waning fortnight, and at Thursday's sunrise it is Krishna Chaturdashi, the fourteenth. This site's ephemeris reads the Chaturdashi as beginning late on Wednesday evening, after Wednesday's sunset, and ending late in the evening on Thursday, after Thursday's sunset, so it lasts a little under 22 hours (computed here, not taken from Drik Panchang). The Chaturdashi begins on Wednesday and ends on Thursday, so Thursday's is the only sunrise inside it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which hours of any day suit any rite. This site has no sourced statement of any of these. The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="govardhan-puja-2027",
        title="Govardhan Puja 2027: Date and How the Day Is Reckoned",
        summary="Drik Panchang (New Delhi) lists Govardhan Puja on Saturday, 30 October 2027; this site's own sunrise rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Govardhan Puja 2027: Saturday, 30 October",
        seo_description="Govardhan Puja 2027: Drik Panchang lists Saturday, 30 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/govardhan-puja-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("diwali-2027", "narak-chaturdashi-2027", "navratri-2027", "bhai-dooj-2027"),
        faqs=(
            {
                "q": "When is Govardhan Puja in 2027?",
                "a": "Drik Panchang (New Delhi) lists Govardhan Puja on Saturday, 30 October 2027, in Kartika, Shukla Pratipada. This site's own sunrise rule, applied for New Delhi, gives the same day.",
            },
            {
                "q": "Why is Govardhan Puja 2027 on a Saturday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Friday's sunrise is Krishna Amavasya, the 30th and last tithi of the classical table, and at Saturday's sunrise it is Shukla Pratipada, the 1st. This site's ephemeris reads the Pratipada as beginning in the evening on Friday, after Friday's sunset, and ending on Saturday evening, just after Saturday's sunset, so it lasts more than 22 hours (computed here, not taken from Drik Panchang). The Pratipada begins on Friday and ends on Saturday, so Saturday's is the only sunrise inside it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which hours of any day suit any rite. This site has no sourced statement of any of these. The Saturday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Saturday, and the start and end of the Pratipada, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="bhai-dooj-2027",
        title="Bhai Dooj 2027: Date and How the Day Is Reckoned",
        summary="Drik Panchang (New Delhi) lists Bhai Dooj on Sunday, 31 October 2027; this site's own sunrise rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Bhai Dooj 2027: Sunday, 31 October",
        seo_description="Bhai Dooj 2027: Drik Panchang lists Sunday, 31 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/bhai-dooj-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("govardhan-puja-2027", "diwali-2027", "narak-chaturdashi-2027", "chhath-puja-2027"),
        faqs=(
            {
                "q": "When is Bhai Dooj in 2027?",
                "a": "Drik Panchang (New Delhi) lists Bhai Dooj on Sunday, 31 October 2027, in Kartika, Shukla Dwitiya, the 2nd tithi of the waxing fortnight. This site's own sunrise rule, applied for New Delhi, gives the same day.",
            },
            {
                "q": "Why is Bhai Dooj 2027 on a Sunday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Saturday's sunrise is Shukla Pratipada, the 1st, and at Sunday's sunrise it is Shukla Dwitiya, the 2nd. So by the sunrise rule, Sunday is the day assigned to the Dwitiya in New Delhi. This site's ephemeris reads the Dwitiya as beginning on Saturday evening, just after Saturday's sunset, and ending on Sunday, before Sunday's sunset, so it lasts more than 23 hours (computed here, not taken from Drik Panchang). The Dwitiya begins on Saturday and ends on Sunday, so Sunday's is the only sunrise inside it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which hours of any day suit any rite. This site has no sourced statement of any of these. The Sunday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Sunday, and the start and end of the Dwitiya, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
    Article(
        slug="chhath-puja-2027",
        title="Chhath Puja 2027: Date and How the Day Is Reckoned",
        summary="Drik Panchang (New Delhi) lists Chhath Puja on Thursday, 4 November 2027; this site's own sunrise rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with no clock time and no window for any rite.",
        seo_title="Chhath Puja 2027: Thursday, 4 November",
        seo_description="Chhath Puja 2027: Drik Panchang lists Thursday, 4 November, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
        category="Life Questions",
        hero_image="/static/learn/chhath-puja-2027/hero.svg",
        read_time="3 min",
        last_updated="2026-12",
        related=("bhai-dooj-2027", "diwali-2027", "narak-chaturdashi-2027"),
        faqs=(
            {
                "q": "When is Chhath Puja in 2027?",
                "a": "Drik Panchang (New Delhi) lists Chhath Puja on Thursday, 4 November 2027, in Kartika, Shukla Shashthi, the 6th tithi of the waxing fortnight. This site's own sunrise rule, applied for New Delhi, gives the same day.",
            },
            {
                "q": "Why is Chhath Puja 2027 on a Thursday?",
                "a": "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Wednesday's sunrise is Shukla Panchami, the 5th, and at Thursday's sunrise it is Shukla Shashthi, the 6th. So by the sunrise rule, Thursday is the day assigned to the Shashthi in New Delhi. This site's ephemeris reads the Shashthi as beginning on Wednesday, after Wednesday's sunset, and ending on Thursday, after Thursday's sunset, so it lasts more than 24 hours. These times are computed here, not taken from Drik Panchang. The Shashthi begins on Wednesday and ends on Thursday, so Thursday's is the only sunrise inside it.",
            },
            {
                "q": "What does this page not give?",
                "a": "It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which hours of any day suit any rite. This site has no sourced statement of any of these. The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Thursday, and the start and end of the Shashthi, are this site's own computation.",
            },
        ),
        llm_summary="",
        qa_status="unaudited",
    ),
)


#: An address that opens an article under its other name, and that article's slug. `matching.txt` has always given readers this
#: short one, and until 2026-12-30 it was a 404: saved, shared and e-mailed match readings carry it, so it is served, not only fixed.
ALSO_KNOWN_AS: dict[str, str] = {
    "kundali-matching-ashtakoot": "kundali-matching-ashtakoot-guna-milan",
}


def all_articles() -> tuple[Article, ...]:
    """Every published article, in display order (most recent / important first)."""
    return ARTICLES


def learn_articles() -> tuple[Article, ...]:
    """The articles that live under /learn/: what the Learn index lists."""
    return tuple(a for a in ARTICLES if not a.path)


def get_article(slug: str) -> Article | None:
    """Look up an article by URL slug. Returns None for unknown slugs."""
    for a in ARTICLES:
        if a.slug == slug:
            return a
    return None


def related_articles(slug: str) -> tuple[Article, ...]:
    """The cross-link targets for an article. Missing slugs are silently skipped."""
    article = get_article(slug)
    if not article:
        return ()
    out = []
    for s in article.related:
        a = get_article(s)
        if a is not None:
            out.append(a)
    return tuple(out)
