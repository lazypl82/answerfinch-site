import json
import re
import unittest
from pathlib import Path
from legal_footer import ADDRESS, ADDRESS_EN, BUSINESS, EMAIL, HOST, LABELS, PHONE, REGISTRATION, REPRESENTATIVE, update_legal_footer

PAGES = json.loads(Path("_meta/pages.json").read_text())["pages"]


class LegalDisclosure(unittest.TestCase):
    def test_each_standard_footer_is_static_complete_and_locale_aware(self):
        files = [page["file"] for page in PAGES] + ["404.html"]
        for file in files:
            page = Path(file).read_text()
            if "</footer>" not in page:
                continue
            with self.subTest(file=file):
                body, footer = page.split("<footer", 1)
                footer = footer.split("</footer>", 1)[0]
                block = re.search(r'<!-- business-info:start -->(.*?)<!-- business-info:end -->', footer, re.S)[1]
                locale = re.search(r'<html[^>]*lang="([^"]+)"', page)[1].split("-")[0]
                self.assertIn(LABELS[locale][0], block)
                for value in (BUSINESS, REPRESENTATIVE, ADDRESS, PHONE, EMAIL, HOST, REGISTRATION, LABELS[locale][9]):
                    self.assertIn(value, block)
                self.assertNotIn(ADDRESS, body)
                self.assertEqual(block.count(ADDRESS_EN), 0 if locale == "ko" else 1)
                self.assertNotRegex(block, r"(?i)<(?:details|script)\b|\bhidden\b|생년월일|date of birth")
                self.assertIn('href="tel:+8250219452027"', block)
                self.assertIn('href="/ko/terms.html"' if locale == "ko" else 'href="/terms.html"', block)
                self.assertEqual(page.count('id="business-info"'), 1)
                self.assertEqual(update_legal_footer(page, locale), page)

    def test_all_landing_pages_discover_footer_and_show_notice_with_pricing(self):
        homes = [p for p in PAGES if p.get("translation_group") == "home"]
        self.assertEqual({p["lang"] for p in homes}, set(LABELS))
        for p in homes:
            with self.subTest(file=p["file"]):
                source = Path(p["file"]).read_text()
                self.assertIn('href="/ja/tokushoho.html"' if p["lang"] == "ja" else 'href="#business-info"', source.split('id="pricing"')[0])
                price = source.split('id="pricing"', 1)[1].split("</section>", 1)[0]
                self.assertIn('id="withdrawal-notice"', price)
                target = {'ko': '/ko/terms.html#withdrawal', 'ja': '/ja/tokushoho.html'}.get(p["lang"], '/terms.html#withdrawal')
                self.assertIn(f'href="{target}"', price)

    def test_both_terms_keep_activation_boundary_and_existing_subscribers(self):
        for filename, required in (
            ("terms.html", ("already active", "before connecting your license", "divisible parts not yet supplied", "EU, EEA and UK", "14 days after entering")),
            ("ko/terms.html", ("기존 약관과 종전 환불 검토", "라이선스 연결 전", "아직 제공되지 않은 가분 부분", "EU·EEA·영국", "계약 체결 후 14일")),
        ):
            with self.subTest(file=filename):
                source = Path(filename).read_text()
                for value in (*required, 'id="withdrawal"', 'id="service-continuity"', 'datetime="2026-12-04"', "dodopayments.com/legal/buyer-terms"):
                    self.assertIn(value, source)


    def test_eu_uk_proportionate_cost_is_not_a_waiver_or_automatic_deduction(self):
        for filename, required in (
            ("terms.html", ("contract date, not from license connection", "does not by itself end", "expressly request", "until you notify the seller", "no such cost is deducted")),
            ("ko/terms.html", ("계약을 체결한 날부터", "철회권이 사라지지 않습니다", "명시적으로 요청", "판매자에게 철회를 통지할 때까지", "차감하지 않습니다")),
        ):
            with self.subTest(file=filename):
                source = Path(filename).read_text()
                for value in (*required, 'id="early-start-withdrawal"', 'legislation.gov.uk/uksi/2013/3134/regulation/36', '02011L0083-20260927'):
                    self.assertIn(value, source)


if __name__ == "__main__":
    unittest.main()
