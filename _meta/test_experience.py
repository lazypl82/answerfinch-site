"""Contract for the experience patterns. Browser interaction is checked separately."""
import re
import subprocess
import unittest
from pathlib import Path

from test_visual_rhythm import HOMES
from delivery_copy_corrections import corrected, corrected_pages
from new_pages import NEW_PAGES, sitemap_url
from style_approvals import styled
from site_footer import approved as footer_approved
from legal_jsonld import described


BASE = "9cbd721fd225dd69f11c6d44f9b02a732851397f"


def before(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], text=True)


class Experience(unittest.TestCase):
    def test_sample_distinct_from_live_preview_in_all_languages(self):
        expected = {
            "index.html": "Sample · no email is sent",
            "es/index.html": "Ejemplo · no se envía ningún correo",
            "ja/index.html": "サンプル · メールは送信されません",
            "ko/index.html": "예시 · 메일을 보내지 않아요",
            "pt/index.html": "Exemplo · nenhum e-mail é enviado",
        }
        for path in HOMES:
            with self.subTest(path=path):
                text = path.read_text()
                sample = re.search(r'<figure class="hx-card experience-sample".*?</figure>', text, re.S)[0]
                self.assertIn(f'id="sample-preview-caption">{expected[str(path)]}</figcaption>', sample)
                self.assertIn('aria-labelledby="sample-preview-caption"', sample)
                self.assertNotRegex(sample, r'<(?:a|button|form|input)\b')
                self.assertRegex(sample, r'<div role="img" aria-label="[^"]+">')
                old_label = re.search(r'<figure class="hx-card" role="img" (aria-label="[^"]+")>', before(path))[1]
                self.assertIn(old_label, sample)

    def test_billing_keeps_existing_pricing_without_an_unconfirmed_change(self):
        for path in HOMES:
            with self.subTest(path=path):
                zone = r'<section id="pricing".*?</section>'
                current = re.search(zone, path.read_text(), re.S)[0]
                # Approved, dated corrections (delivery_copy_corrections.DATED) are the only allowed changes.
                old = re.search(zone, corrected(str(path), before(path)), re.S)[0]
                self.assertEqual(current, old)
                self.assertNotIn('change-notice', current)  # No customer's effective date is known to the public site.
        for name in ('install/index.html', 'thank-you.html', 'terms.html', 'ko/terms.html',
                     'privacy.html', 'ko/privacy.html', 'ja/tokushoho.html', 'sitemap.xml', 'robots.txt'):
            expected = before(name)
            if name == 'sitemap.xml':
                # Pages corrected on 2026-12-05 carry that lastmod; nothing else in the sitemap may change.
                for page, day in sorted(corrected_pages().items()):
                    if not page.endswith('.html'):
                        continue
                    url = 'https://answerfinch.com/' + page.removesuffix('index.html')
                    expected = re.sub(r'(<loc>' + re.escape(url) + r'</loc><lastmod>)[^<]+', r'\g<1>' + day, expected)
                current = Path(name).read_text()
                # Pages added after the baseline (_meta/new_pages.py) appear once with their lastmod; drop them,
                # then everything else must still equal the pinned sitemap.
                for page, day in NEW_PAGES.items():
                    line = re.compile(r'[ \t]*<url><loc>' + re.escape(sitemap_url(page)) + r'</loc><lastmod>([^<]+)</lastmod>.*?</url>\n')
                    found = line.findall(current)
                    self.assertEqual(found, [day], page)
                    current = line.sub('', current)
                self.assertEqual(current, expected, name)
                continue
            self.assertEqual(Path(name).read_text(), described(name, footer_approved(name, styled(name, corrected(name, expected)))), name)

    def test_changelog_has_one_link_per_record_and_existing_detail(self):
        current = Path('changelog/index.html').read_text()
        rows = re.findall(r'<a class="dated-record" href="#([\w-]+)"><time datetime="([\d-]+)">([^<]+)</time>', current)
        self.assertEqual(rows, [('v10-18', '2026-12-17', '17 Dec 2026'),
                                ('v10-17-1', '2026-12-17', '17 Dec 2026'),
                                ('v10-17', '2026-12-15', '15 Dec 2026'),
                                ('v10-16', '2026-12-14', '14 Dec 2026'),
                                ('v10-15', '2026-12-07', '7 Dec 2026'),
                                ('v10-14', '2026-12-07', '7 Dec 2026'),
                                ('v10-13', '2026-12-05', '5 Dec 2026'),
                                ('v10-12', '2026-12-05', '5 Dec 2026'),
                                ('v10-11', '2026-12-04', '4 Dec 2026'),
                                ('v10-10', '2026-12-04', '4 Dec 2026'),
                                ('v10-9', '2026-12-03', '3 Dec 2026'),
                                ('v10-8', '2026-12-01', '1 Dec 2026')])
        old = before('changelog/index.html')
        for target, _, _ in rows:
            self.assertEqual(current.count(f'id="{target}"'), 1)
            if f'id="{target}"' not in old:
                self.assertIn(target, ('v10-18', 'v10-17-1', 'v10-17', 'v10-16', 'v10-15', 'v10-14', 'v10-13', 'v10-12', 'v10-11'))  # added 2026-12-05/06/07/14/17; no earlier text to pin
                continue
            detail = lambda text: re.search(rf'<section[^>]+id="{target}".*?(<ul>.*?</ul>)', text, re.S)[1]
            self.assertEqual(detail(current), detail(old))

    def test_guides_use_native_summary_and_open_first_group(self):
        current = Path('help/index.html').read_text()
        self.assertEqual(re.findall(r'<details class="section experience-fold"( open)?>\s*<summary><h2>([^<]+)</h2></summary>', current),
                         [(' open', 'Get started'), ('', 'Use cases'), ('', 'Compare')])
        self.assertEqual(current.count('</details>'), 3)


if __name__ == '__main__':
    unittest.main()
