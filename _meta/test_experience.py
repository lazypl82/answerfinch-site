"""Contract for the experience patterns. Browser interaction is checked separately."""
import re
import subprocess
import unittest
from pathlib import Path

from test_visual_rhythm import HOMES
from delivery_copy_corrections import corrected, corrected_pages
from new_pages import NEW_PAGES, sitemap_url
from rewritten import MOVED
from style_approvals import styled
from site_footer import approved as footer_approved
from legal_footer import without_english_address
from legal_jsonld import described


BASE = "9cbd721fd225dd69f11c6d44f9b02a732851397f"


def before(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], text=True)


class Experience(unittest.TestCase):
    def test_billing_keeps_existing_pricing_without_an_unconfirmed_change(self):
        for path in HOMES:  # Prices, limits and legal notes on the homes: _meta/test_home.py.
            with self.subTest(path=path):
                self.assertNotIn('change-notice', path.read_text())  # No customer's effective date is known to the public site.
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
                for old in MOVED:  # Merged guides leave the sitemap.
                    expected, gone = re.subn(r'[ \t]*<url><loc>https://answerfinch\.com' + re.escape(old) + r'</loc>.*?</url>\n', '', expected)
                    self.assertEqual(gone, 1, old)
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
            self.assertEqual(without_english_address(Path(name).read_text()), described(name, footer_approved(name, styled(name, corrected(name, expected)))), name)

    def test_changelog_has_one_link_per_record_and_existing_detail(self):
        current = Path('changelog/index.html').read_text()
        rows = re.findall(r'<a class="dated-record" href="#([\w-]+)"><time datetime="([\d-]+)">([^<]+)</time>', current)
        self.assertEqual(rows, [('v10-22', '2026-12-22', '22 Dec 2026'), ('v10-21', '2026-12-22', '22 Dec 2026'), ('v10-20', '2026-12-21', '21 Dec 2026'),
                                ('v10-19', '2026-12-18', '18 Dec 2026'),
                                ('v10-18', '2026-12-17', '17 Dec 2026'),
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
                self.assertIn(target, ('v10-22', 'v10-21', 'v10-20', 'v10-19', 'v10-18', 'v10-17-1', 'v10-17', 'v10-16', 'v10-15', 'v10-14', 'v10-13', 'v10-12', 'v10-11'))  # added 2026-12-05/06/07/14/17/18/21/22; no earlier text to pin
                continue
            detail = lambda text: re.search(rf'<section[^>]+id="{target}".*?(<ul>.*?</ul>)', text, re.S)[1]
            self.assertEqual(detail(current), detail(old))

    def test_guide_list_shows_every_guide_once_and_folds_nothing(self):
        main = re.search(r'<main class="gd gl">.*?</main>', Path('help/index.html').read_text(), re.S)[0]
        self.assertNotIn('<details', main)
        self.assertEqual(re.findall(r'<h2 id="g\d">([^<]+)</h2>', main),
                         ['Get started', 'Email yourself or your team', 'Email people who fill in your form', 'Compare', 'Fix your own script'])
        listed = re.findall(r'<li><a href="([^"]+)">', main)
        guides = [p.relative_to('help').as_posix() for folder in ('help', 'help/fix') for p in Path(folder).glob('*.html')]
        guides = [g for g in guides if g != 'index.html' and '/help/' + g not in MOVED]
        self.assertEqual(sorted(listed), sorted(guides))


if __name__ == '__main__':
    unittest.main()
