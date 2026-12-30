"""Static boundaries for a presentation-only change (baseline pinned to the legal release)."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import re
import subprocess
import unittest

from delivery_copy_corrections import corrected
from internal_links import LINK_CHANGES
from new_pages import is_new
from rewritten import MOVED, REWRITTEN, main_sha, outside
from style_approvals import styled
from legal_footer import without_english_address
from site_footer import approved as footer_approved
from legal_jsonld import described


def approved(path, text):
    """Baseline plus the approved 2026-12-05 copy corrections and internal-link changes."""
    text = corrected(path, text)
    for name, old, new in LINK_CHANGES:
        if name == path:
            text = text.replace(old, new)
    return footer_approved(path, text)

BASE = "94562f5aae22bc5880df397358df84c24379475d"
HOMES = [Path("index.html"), *(Path(loc) / "index.html" for loc in ("es", "ja", "ko", "pt"))]
GUIDES = sorted(Path("help").rglob("*.html"))


def baseline(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path.as_posix()}"], text=True)


class Surface(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.copy, self.links, self.ids = [], [], []
        self.feed(html)

    def handle_data(self, data):
        data = " ".join(data.split())
        if data:
            self.copy.append(data)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("a", "img", "source", "video", "script"):
            self.links.append((tag, *(a.get(k) for k in ("href", "src", "alt", "hreflang", "aria-label", "poster", "rel", "target"))))
        if "id" in a or (tag in ("section", "figure", "nav", "th") and a.get("aria-labelledby")):
            self.ids.append((tag, a.get("id"), a.get("aria-labelledby")))


class VisualRhythm(unittest.TestCase):
    def test_copy_links_assets_and_anchors_do_not_change(self):
        for path in GUIDES:  # The homes were rebuilt on 2026-12-18: _meta/test_home.py.
            with self.subTest(path=path):
                if is_new(path.as_posix()):
                    continue  # Registered in _meta/new_pages.py: no baseline text exists to pin.
                # The 2026-12-05 delivery-copy corrections and internal-link changes are the only approved changes since the baseline.
                source = approved(path.as_posix(), baseline(path))
                current = without_english_address(path.read_text())
                if '/' + path.as_posix() in MOVED:
                    continue  # Only a redirect: test_moved_guides_only_redirect.
                if path.as_posix() in REWRITTEN:  # <main> pinned by hash, everything around it by the baseline.
                    day, sha = REWRITTEN[path.as_posix()]
                    self.assertEqual(main_sha(current), sha)
                    if day and '"dateModified"' in current:
                        self.assertIn(f'"dateModified": "{day}T', current)
                    source, current = outside(source), outside(current)
                before, after = Surface(source), Surface(current)
                self.assertEqual(after.copy, before.copy)
                self.assertEqual(after.links, before.links)
                self.assertEqual(after.ids, before.ids)

    def test_moved_guides_only_redirect(self):
        for old, target in MOVED.items():
            with self.subTest(path=old):
                page, (new, _, anchor) = Path(old.lstrip('/')).read_text(), target.partition('#')
                surviving = Path(new.lstrip('/')).read_text()
                self.assertIn(f'content="0; url=https://answerfinch.com{target}"', page)
                self.assertIn(f'<link rel="canonical" href="https://answerfinch.com{new}">', page)
                self.assertNotIn('<main', page)
                if anchor:
                    self.assertIn(f'id="{anchor}"', surviving)
                for path in [*HOMES, *GUIDES, Path('llms.txt')]:  # Nothing on the site still points to the old address.
                    self.assertNotIn(old.lstrip('/').removeprefix('help/'), path.read_text() if path.as_posix() != old.lstrip('/') else '', path)

    def test_pricing_disclosures_and_shared_legal_pages_do_not_change(self):
        for path in HOMES:
            with self.subTest(path=path):
                for expression in (r'<div class="withdrawal-notice".*?</div>', r'<!-- business-info:start -->.*?<!-- business-info:end -->', r'<p class="fine">After installing.*?</p>'):
                    self.assertEqual(re.findall(expression, without_english_address(path.read_text()), re.S), re.findall(expression, corrected(path.as_posix(), baseline(path)), re.S))
        for name in ("terms.html", "ko/terms.html", "privacy.html", "ko/privacy.html", "ja/tokushoho.html", "install/index.html", "assets/site.css"):
            path = Path(name)
            # Legal pages may differ from the pin only by the approved style links (_meta/style_approvals.py, #40), the
            # shared footer (_meta/site_footer.py, #55) and one structured-data block (_meta/legal_jsonld.py, #52).
            self.assertEqual(without_english_address(path.read_text()), described(name, styled(name, approved(name, baseline(path)))), name)

    def test_checkout_return_only_changes_style_and_its_hash(self):
        path = Path("thank-you.html")
        strip_style = lambda s: re.sub(r"<style>.*?</style>|style-src 'sha256-[^']+'", "", s, flags=re.S)
        self.assertEqual(strip_style(path.read_text()), strip_style(baseline(path)))
        self.assertNotIn("url(", re.search(r"<style>(.*?)</style>", path.read_text(), re.S)[1])

    def test_four_local_figtree_files_match_pinned_hub(self):
        hashes = {
            "Bold": "2ba60b8f8a81ae591461105d5cc1201d6ac570c9c56d2dc5fb350bc407efeb5e",
            "Medium": "da1916212ef66e1ed93cd9fa00a1954874daf92f7ae5a99309e77c35d986a588",
            "Regular": "72de3fc98fde5a540d729ddca05c035e0b0e444c4ee5f4e0a8c30220e4406c93",
            "SemiBold": "b1e611e9d3d8ce9e9695a9af5edb7085087f959fe1dd107846ad9d454dbe7c5e",
        }
        for weight, expected in hashes.items():
            self.assertEqual(hashlib.sha256(Path(f"assets/fonts/Figtree-{weight}.woff2").read_bytes()).hexdigest(), expected)
        self.assertIn("SIL Open Font License", Path("assets/fonts/OFL-Figtree.txt").read_text())


if __name__ == "__main__":
    unittest.main()
