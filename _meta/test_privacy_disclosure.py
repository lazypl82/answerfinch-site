import re
from pathlib import Path
import unittest

FILES = ("privacy.html", "ko/privacy.html")
SCOPES = {"forms.currentonly", "script.send_mail", "script.scriptapp",
          "script.external_request", "script.container.ui", "userinfo.email"}
VENDORS = ("Cloudflare, Inc.", "Google LLC", "GitHub, Inc.", "Dodo Payments")


class PrivacyDisclosure(unittest.TestCase):
    def test_policy_parity_and_scope_boundary(self):
        for file in FILES:
            html = Path(file).read_text()
            with self.subTest(file=file):
                for key in ("data-permissions", "data-retention", "privacy-contact", "lawful-bases", "international-transfers"):
                    self.assertEqual(html.count(f'id="{key}"'), 1)
                for content in ("support@answerfinch.com", "0502-1945-2027", "pipc.go.kr",
                                "edpb.europa.eu", "ico.org.uk", 'hreflang="x-default"', 'hreflang="ko"', 'hreflang="en"'):
                    self.assertIn(content, html)
                scope = re.search(r'<table class="scope-table".*?</table>', html, re.S)[0]
                self.assertEqual(set(re.findall(r'<code>([^<]+)</code>', scope)), SCOPES)
                self.assertEqual(scope.count('scope="row"'), 6)
                self.assertNotIn("userinfo.profile", scope)

    def test_transfer_table_has_four_recipients_and_full_row_headers(self):
        for file in FILES:
            html = Path(file).read_text().split('<div class="privacy-transfer"', 1)[1]
            trs = re.findall(r'<tr>(.*?)</tr>', html.split('</table>', 1)[0], re.S)[1:]
            with self.subTest(file=file):
                self.assertEqual(len(trs), len(VENDORS))
                for row, vendor in zip(trs, VENDORS):
                    self.assertIn(vendor, row)
                    self.assertEqual(row.count('<td>'), 2)
                    self.assertIn('scope="row"', row)
                    self.assertRegex(row, r'href="https://')
                self.assertIn("does not send" if file == "privacy.html" else "추가 요청으로 전송하지 않습니다", trs[2])

    def test_verified_vendor_data_does_not_claim_a_korean_transfer_ground(self):
        phrases = {
            "privacy.html": ("raw analytics data for seven days", "query window", "400 days", "Mumbai, India", "30-business-day", "logs IP addresses", "directly from buyers", "do not establish a Korean transfer ground"),
            "ko/privacy.html": ("웹 분석 원시 데이터를 7일", "6개월은 조회 가능 기간", "400일", "인도 뭄바이", "30영업일", "IP 주소를 기록", "구매자에게서 주문·결제 정보를 직접 수집", "한국법상 국외 이전 근거를 대신하지 않습니다"),
        }
        for file, expected in phrases.items():
            section = Path(file).read_text().split('id="international-transfers"', 1)[1].split('</main>', 1)[0]
            with self.subTest(file=file):
                for phrase in expected:
                    self.assertIn(phrase.lower(), section.lower())
                self.assertIn("1029334743", section)

    def test_korean_policy_is_discoverable_and_linked(self):
        for file in ('ko/index.html','ko/terms.html','privacy.html','sitemap.xml','_meta/indexnow-urls.txt'):
            with self.subTest(file=file):
                self.assertIn('/ko/privacy.html', Path(file).read_text())
        self.assertIn('/ko/privacy.html#data-permissions', Path('ko/index.html').read_text())


if __name__ == "__main__":
    unittest.main()
