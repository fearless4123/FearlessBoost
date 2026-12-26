import string
import unittest

from fearlessboost import i18n
from fearlessboost.i18n_tr import TURKISH

from .strings import collect


class LanguageCase(unittest.TestCase):
    def test_every_text_is_translated(self):
        self.assertEqual(set(), collect() - set(TURKISH))

    def test_no_unused_translation(self):
        self.assertEqual(set(), set(TURKISH) - collect())

    def test_placeholders_match(self):
        def fields(text):
            return sorted(f for _, f, _, _ in string.Formatter().parse(text) if f)
        for english, turkish in TURKISH.items():
            self.assertEqual(fields(english), fields(turkish), english)

    def test_numbers_follow_the_language(self):
        self.addCleanup(i18n.set_language, "en")
        i18n.set_language("tr")
        self.assertEqual("1.234,5", i18n.number(1234.5, 1))
        i18n.set_language("en")
        self.assertEqual("1.5 GB", i18n.size(1.5 * 2**30))


if __name__ == "__main__":
    unittest.main()
