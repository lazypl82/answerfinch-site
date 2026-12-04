import re
import unittest
from pathlib import Path

JA = "/ja/tokushoho.html"
TITLE = "特定商取引法に基づく表記"

class LocalPurchaseNotices(unittest.TestCase):
    def test_ja_landing_and_localized_guide_link_to_disclosure(self):
        home = Path("ja/index.html").read_text()
        top, pricing = home.split('id="pricing"', 1)
        pricing = pricing.split('</section>', 1)[0]
        footer = home.split('<footer>', 1)[1]
        guide = Path('help/ja/email-notifications-with-responses.html').read_text().split('<footer>', 1)[1]
        for segment in (top, pricing, footer, guide):
            self.assertRegex(segment, rf'<a href="{JA}"(?: hreflang="ja")?>{TITLE}</a>')

    def test_ja_disclosure_keeps_seller_price_activation_cancellation_and_environment_separate(self):
        page = Path('ja/tokushoho.html').read_text()
        self.assertIn(f'<h1>{TITLE}</h1>',page)
        for anchor in ('provider','price','cancellation','requirements','business-info'):
            self.assertEqual(page.count(f'id="{anchor}"'), 1)
        for text in ('Dodo Payments','月額 US$4','年額 US$29','税込','初回','更新日','ライセンスキー','有効になった時点','48時間','カスタマーポータル','Google Apps Script'):
            self.assertIn(text,page)
        self.assertIn('https://answerfinch.com/ja/tokushoho.html',Path('sitemap.xml').read_text())

    def test_brazil_statutory_right_is_not_limited_by_license_activation(self):
        page = Path('pt/index.html').read_text()
        notice = page.split('id="withdrawal-notice"', 1)[1].split('</div>', 1)[0]
        for text in ('Direito de arrependimento no Brasil','7 dias','assinatura do contrato ou do recebimento do serviço','Conectar a licença não impede','atualização monetária'):
            self.assertIn(text,notice)
        self.assertNotIn('Coreia do Sul',notice)
        instructions = re.search(r'<p class="fine" id="request-withdrawal">.*?</p>',page,re.S)[0]
        for text in ('mesmo canal da compra','support@answerfinch.com','não substitui','l8078compilado.htm','d7962.htm'):
            self.assertIn(text,instructions)
        self.assertNotIn('R$',notice+instructions)

if __name__ == "__main__":
    unittest.main()
