"""lazylabs-ops#55: one footer. Every guide, legal page, changelog and 404 carries its language home's link block."""
from pathlib import Path
import re
import unittest

from site_footer import HOMES, START, apply, lang_of, pages


class Footer(unittest.TestCase):
    def test_every_page_matches_its_language_home(self):
        names = list(pages())
        self.assertGreaterEqual(len(names), 46)
        for name in names:
            with self.subTest(page=name):
                text = Path(name).read_text(encoding="utf-8")
                self.assertEqual(text, apply(name, text), "run python3 _meta/site_footer.py")
                self.assertIn(lang_of(text), HOMES)

    def test_business_information_and_legal_links_stay(self):
        for name in pages():
            with self.subTest(page=name):
                footer = re.search(r"<footer[^>]*>.*?</footer>", Path(name).read_text(encoding="utf-8"), re.S)[0]
                self.assertIn(START, footer)
                self.assertIn("289-24-02816", footer)
                self.assertIn('href="mailto:support@answerfinch.com"', footer)
                self.assertRegex(footer, r'href="/(ko/)?terms\.html"')
                self.assertRegex(footer, r'href="/(ko/)?privacy\.html"')
                self.assertEqual(footer.count('class="cols"'), 1)
                if lang_of(Path(name).read_text(encoding="utf-8")) == "ja" and name != "ja/tokushoho.html":
                    self.assertIn('href="/ja/tokushoho.html"', footer)

    def test_reply_target_stays_on_support_and_faq(self):
        for name in ("support.html", "help/faq.html"):
            self.assertIn("within 1 business day", Path(name).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
