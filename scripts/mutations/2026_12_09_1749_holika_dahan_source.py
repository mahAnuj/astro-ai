"""#1749: the date gate's "Holika Dahan" source = registry Holi row minus one day.

One row on the gate edit itself. The off-by-one flip (minus one day to plus one) would make a
page that prints the Dahan date on the wrong evening pass Gate 1 against the wrong day, so the
test that pins the derivation (and 2027 = 21 March) must go red. Written with the source so the
new check is proven able to fail, not assumed."""

MUTATIONS = [
    ("#1749 holika dahan: the gate derives the Dahan as the day AFTER Holi instead of the day before",
     "scripts/verify_learn_article_dates.py",
     "return date.fromisoformat(iso) - timedelta(days=1) if iso else None",
     "return date.fromisoformat(iso) + timedelta(days=1) if iso else None",
     "test_the_date_gate_resolves_holika_dahan_as_the_day_before_holi"),
]
