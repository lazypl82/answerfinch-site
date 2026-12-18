"""lazylabs-ops#52: the five legal pages carry one WebPage block that matches the page itself."""
import html
import json
import re
import unittest
from pathlib import Path

from legal_jsonld import PAGES, block


class LegalJsonLd(unittest.TestCase):
    def test_each_page_has_exactly_the_approved_block_in_its_head(self):
        for name in PAGES:
            with self.subTest(page=name):
                text = Path(name).read_text(encoding="utf-8")
                self.assertEqual(re.findall(r'<script type="application/ld\+json">.*?</script>\n', text, re.S), [block(name)])
                self.assertIn(block(name) + "<!-- meta:end -->", text.split("</head>")[0])

    def test_the_block_describes_the_visible_page(self):
        for name in PAGES:
            with self.subTest(page=name):
                text = Path(name).read_text(encoding="utf-8")
                data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])
                h1 = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)[1])).strip()
                self.assertEqual(data["name"], h1)
                self.assertEqual(data["inLanguage"], re.search(r'<html[^>]*\blang="([^"]+)"', text)[1])
                self.assertEqual(data["url"], re.search(r'<link rel="canonical" href="([^"]+)"', text)[1])
                self.assertFalse({"datePublished", "dateModified"} & set(data), "effective dates stay in the page text only")


if __name__ == "__main__":
    unittest.main()
