"""Static boundaries for a presentation-only change (baseline pinned to the legal release)."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import re
import subprocess
import unittest

BASE = "94562f5aae22bc5880df397358df84c24379475d"
HOMES = [Path("index.html"), *(Path(loc) / "index.html" for loc in ("es", "ja", "ko", "pt"))]
GUIDES = sorted(Path("help").rglob("*.html"))


def baseline(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path.as_posix()}"], text=True)


def restore_billing_paragraph(html, separator=" "):
    """Undo the layout only, using the actual rendered copy, not fixture text."""
    def join(match):
        fields = re.findall(r'<dd>(.*?)</dd>', match[0], re.S)
        help_text = re.search(r'<p class="change-notice-help">(.*?)</p>', match[0], re.S)[1]
        assert len(fields) == 3, fields
        return '<p class="fine">' + separator.join((fields[0], fields[1], help_text, fields[2])) + '</p>'

    return re.sub(r'<div class="fine change-notice">.*?</p>\s*</div>', join, html, flags=re.S)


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
        for path in HOMES + GUIDES:
            with self.subTest(path=path):
                source = baseline(path)
                if path in HOMES:
                    # Approved visual order: the same platform label follows the same H1.
                    source, moved = re.subn(r'(<p class="kicker">[^\n]+</p>)\s+(<h1 id="hero-title">[^\n]+</h1>)', r'\2\n\1', source, count=1)
                    self.assertEqual(moved, 1, path)
                current = path.read_text()
                if path in HOMES:
                    current = re.sub(r'<figure class="hx-card experience-sample" aria-labelledby="sample-preview-caption">\s*'
                                     r'<figcaption class="experience-sample-caption" id="sample-preview-caption">[^<]+</figcaption>\s*'
                                     r'<div role="img" (aria-label="[^"]+")>', r'<figure class="hx-card" role="img" \1>', current)
                    current = restore_billing_paragraph(current, "" if path.parent.name == "ja" else " ")
                before, after = Surface(source), Surface(current)
                self.assertEqual(after.copy, before.copy)
                self.assertEqual(after.links, before.links)
                self.assertEqual(after.ids, before.ids)

    def test_pricing_disclosures_and_shared_legal_pages_do_not_change(self):
        for path in HOMES:
            with self.subTest(path=path):
                for expression in (r'<div class="withdrawal-notice".*?</div>', r'<!-- business-info:start -->.*?<!-- business-info:end -->', r'<section id="pricing".*?<p class="fine">.*?</p>'):
                    source = re.findall(expression, baseline(path), re.S)
                    current = re.findall(expression, restore_billing_paragraph(path.read_text(), "" if path.parent.name == "ja" else " "), re.S)
                    # PR #31 made the existing Free install link the only filled CTA.
                    if 'id="pricing"' in expression:
                        self.assertEqual(current[0].split('<p class="fine">')[-1], source[0].split('<p class="fine">')[-1])
                    else:
                        self.assertEqual(current, source)
        for name in ("terms.html", "ko/terms.html", "privacy.html", "ko/privacy.html", "ja/tokushoho.html", "install/index.html", "assets/site.css"):
            path = Path(name)
            self.assertEqual(path.read_text(), baseline(path), name)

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
