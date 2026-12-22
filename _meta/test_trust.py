#!/usr/bin/env python3
"""Read-only assertions for the trust pages and generated indexing metadata."""
import html
import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from delivery_copy_corrections import corrected_pages

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / '_meta'
CONFIG = json.loads((META / 'pages.json').read_text())
PAGES = {page['path']: page for page in CONFIG['pages']}
SITE = CONFIG['site']
SCOPE_IDS = {
    'forms.currentonly', 'script.send_mail', 'script.scriptapp',
    'script.external_request', 'script.container.ui', 'userinfo.email',
}
HOMES = {'/', '/es/', '/pt/', '/ja/', '/ko/'}
TRUST_LINKS = ('/changelog/', '/privacy.html#data-permissions')
VERSION_ROWS = (
    ('2026-12-22', 'v10.22', 'f7e259507665'),
    ('2026-12-22', 'v10.21', 'c169f972af45'),
    ('2026-12-21', 'v10.20', '3e4a9b6129f0'),
    ('2026-12-18', 'v10.19', 'd8021d1672da'),
    ('2026-12-17', 'v10.18', '53d95125e4f2'),
    ('2026-12-17', 'v10.17.1', '4751a546a916'),
    ('2026-12-15', 'v10.17', '2c33af966983'),
    ('2026-12-14', 'v10.16', 'ec8962620b60'),
    ('2026-12-07', 'v10.15', 'f5716bbaa5c9'),
    ('2026-12-07', 'v10.14', '426ea450e114'),
    ('2026-12-05', 'v10.13', '178ecb942911'),
    ('2026-12-05', 'v10.12', '356e651bb1ec'),
    ('2026-12-04', 'v10.11', 'eb3d76e39619'),
    ('2026-12-04', 'v10.10', '997b95055e67'),
    ('2026-12-03', 'v10.9', '3fa04b61f5fe'),
    ('2026-12-01', 'v10.8', '6c2bda9c3f74'),
)


def page(path):
    return (ROOT / PAGES[path]['file']).read_text()


class SiteTrust(unittest.TestCase):
    def test_sitemap_and_pending_indexnow_are_canonical(self):
        self.assertEqual(len(PAGES), len(CONFIG['pages']))
        self.assertIn('/changelog/', PAGES)
        routes = ET.parse(ROOT / 'sitemap.xml').findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        self.assertEqual({route.text for route in routes}, {SITE + path for path in PAGES})
        self.assertEqual(len(routes), len(PAGES))
        batch = (META / 'indexnow-urls.txt').read_text().splitlines()
        updated = HOMES | {'/changelog/', '/privacy.html', '/ko/privacy.html', '/terms.html', '/ko/terms.html', '/ja/tokushoho.html'}
        self.assertEqual(len(batch), len(updated))
        self.assertEqual(set(batch), {SITE + path for path in updated})
        self.assertIn(f'({SITE}/changelog/)', (ROOT / 'llms.txt').read_text())
        self.assertIn(f'({SITE}/privacy.html#data-permissions)', (ROOT / 'llms.txt').read_text())

    def test_sitemap_preserves_both_legal_updates(self):
        ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        routes = {item.findtext('s:loc', namespaces=ns): item
                  for item in ET.parse(ROOT / 'sitemap.xml').findall('s:url', ns)}
        for path in ('/privacy.html', '/terms.html'):
            with self.subTest(path=path):
                # The legal update date, or a later approved dated correction (delivery_copy_corrections.DATED).
                self.assertEqual(PAGES[path]['lastmod'], max('2026-12-04', corrected_pages().get(path.lstrip('/'), '')))
                self.assertEqual(routes[SITE + path].findtext('s:lastmod', namespaces=ns), PAGES[path]['lastmod'])

    def test_home_links_and_pr23_metadata(self):
        for path in HOMES:
            with self.subTest(path=path):
                body = page(path)
                description = html.unescape(re.search(r'<meta name="description" content="([^"]+)">', body)[1])
                self.assertEqual(description, PAGES[path]['description'])
                self.assertLessEqual(len(description), 160)
                for href in TRUST_LINKS:
                    suffix = '' if path == '/' else ' hreflang="en"'
                    if path == '/ko/' and href == TRUST_LINKS[1]:
                        href, suffix = '/ko' + href, ' hreflang="ko"'
                    self.assertIn(f'href="{href}"{suffix}', body.split('<main', 1)[1].split('</main>', 1)[0])
                self.assertIn('alt="Answerfinch logo" aria-hidden="true"', body)

    def test_standard_footers_point_to_the_two_trust_resources(self):
        for path in PAGES:
            with self.subTest(path=path):
                body = page(path)
                footer = body.split('<footer>', 1)[1].split('</footer>', 1)[0]
                self.assertIn('href="/changelog/"', footer)
                self.assertTrue(any(f'href="{href}"' in footer for href in (TRUST_LINKS[1], '/ko' + TRUST_LINKS[1])))

    def test_privacy_table_lists_only_the_actual_addon_scopes(self):
        policy = page('/privacy.html')
        table = re.search(r'<table class="scope-table".*?</table>', policy, re.S)[0]
        rows = re.findall(r'<th scope="row">[^<]+<code>([^<]+)</code></th><td>(.*?)</td>', table, re.S)
        self.assertEqual(len(rows), 6)
        self.assertEqual({scope for scope, _ in rows}, SCOPE_IDS)
        self.assertTrue(all(reason.strip() for _, reason in rows))
        self.assertIn('id="data-permissions"', policy)
        self.assertIn('does not send them to Lazy Labs servers', policy)
        self.assertIn('including recipients outside your account', policy)
        self.assertIn('userinfo.profile', policy.split('</table>', 1)[1])

    def test_release_dates_and_installed_builds(self):
        releases = page('/changelog/')
        dates = re.findall(r'<time datetime="([^"]+)">', releases)
        self.assertEqual(dates, [row[0] for row in VERSION_ROWS])
        for _, version, build in VERSION_ROWS:
            self.assertIn(version, releases)
            self.assertIn(f'<code>{build}</code>', releases)
        self.assertIn('Plan → Details and data → Support diagnostics', releases)


if __name__ == '__main__':
    unittest.main()
