"""#1905: the homepage "Coming up" strip links the next three dated festival pages."""

MUTATIONS = [
    ("#1905: the strip takes today from the server's UTC date again (a day behind the IST day 00:00-05:30)",
     "src/astro_ai/routes/home.py",
     "festival_registry.next_with_articles(reading_today())",
     "festival_registry.next_with_articles(date.today())",
     "test_home_strip_starts_on_the_ist_day_not_the_utc_date"),

    ("#1905: the strip's cap grows from three to four",
     "src/astro_ai/festival_registry.py",
     "    today: date, n: int = 3\n",
     "    today: date, n: int = 4\n",
     "test_home_strip_is_capped_at_three"),

    ("#1905: a registry failure is no longer swallowed, so it takes the homepage down",
     "src/astro_ai/routes/home.py",
     "    except Exception as err:\n        log.warning(\"home: coming-up strip skipped: %s\", err)",
     "    except ZeroDivisionError as err:\n        log.warning(\"home: coming-up strip skipped: %s\", err)",
     "test_home_is_200_without_a_strip_when_the_registry_raises"),

    ("#1905: a festival with no /learn article is kept, so the strip shows an unlinkable row",
     "src/astro_ai/festival_registry.py",
     "        if article is not None:\n            out.append((fest_date, fest, article))",
     "        if True:\n            out.append((fest_date, fest, article))",
     "test_home_skips_a_festival_with_no_article"),
]
