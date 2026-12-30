"""The five homes: everything outside <main> is the pinned page; inside it, only pinned sentences and the ones registered in home_copy.NEW."""
import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

from delivery_copy_corrections import DATED
from home_copy import NEW, PIN, VIDEO
from legal_footer import without_english_address
from rewritten import MOVED

# Links to a merged guide point to the surviving one (rewritten.MOVED), in the page's own language where it exists.
MERGED_FROM = {link for old in MOVED for link in (old, old.lstrip('/'))}
MERGED = {target.lstrip('/') for target in MOVED.values()} | {
    f'/help/{lang}/personalized-confirmation-email.html' for lang in ('es', 'pt', 'ja', 'ko')}

FIXED = {"billing", "sales", "help", "@example.test", "1", "2", "3"}  # The example addresses and the step numbers.


def pinned(path):
    text = subprocess.check_output(["git", "show", f"{PIN}:{path}"], text=True)
    for day, name, old, new in DATED:  # Approved corrections made after the pin.
        if name == path and day > "2026-12-18":
            text = text.replace(old, new)
    return text


def main_of(text):
    return text[text.index("<main"):text.index("</main>")]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.text, self.links, self.alts = [], [], []
        self.feed(re.sub(r"</?sup>", "", html))

    def handle_data(self, data):
        data = " ".join(data.split()).removesuffix("→").strip()
        if data:
            self.text.append(data)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a":
            self.links.append((a["href"], a.get("hreflang")))
        self.alts += [a[k] for k in ("alt", "aria-label") if a.get(k)]


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


class Home(unittest.TestCase):
    def each(self):
        return [(path, new, without_english_address(Path(path).read_text()), pinned(path)) for path, new in NEW.items()]

    def test_head_header_and_footer_are_the_pinned_page(self):
        for _, _, now, old in self.each():
            self.assertEqual(now.replace(main_of(now), ""), old.replace(main_of(old), ""))

    def test_every_sentence_is_pinned_or_registered(self):
        for path, new, now, old in self.each():
            current, before = Page(main_of(now)), Page(main_of(old))
            registered = {t for k, v in new.items() if k != "mail_alt" for s in strings(v) for t in Page(s).text}
            self.assertEqual([t for t in current.text if t not in before.text and t not in registered | FIXED], [], path)
            self.assertEqual([t for t in registered if t != "." and t not in current.text], [], path)
            title = ("" if path.startswith("ja/") else " ").join(new["h1"]) + new["stop"]
            self.assertEqual([a for a in current.alts if a not in before.alts and a not in (title, new["mail_alt"])], [])

    def test_translated_headlines_are_the_approved_ones(self):
        for path, new, _, old in self.each():
            if path != "index.html":
                headline = re.search(r"<h1[^>]*>(.*?)</h1>", old, re.S)[1].replace("&nbsp;", " ")
                self.assertEqual(("" if path.startswith("ja/") else " ").join(new["h1"]), headline)

    def test_links_and_anchors_stay(self):
        for _, _, now, old in self.each():
            current, before = Page(main_of(now)).links, Page(main_of(old)).links
            self.assertEqual({href for href, _ in set(current) - set(before)} - MERGED, {VIDEO})
            lost = {href for href, _ in set(before) - set(current)}
            self.assertLessEqual(lost, {"#how", *MERGED_FROM})  # The old hero's "See how it works".
            for anchor in ("how", "pricing", "withdrawal-notice"):
                self.assertEqual(now.count(f'id="{anchor}"'), 1)

    def test_legal_notes_are_unchanged_and_open(self):
        zone = re.compile(r'<p class="fine".*?</p>|<div class="withdrawal-notice".*?</div>', re.S)
        for _, _, now, old in self.each():
            notes = zone.findall(re.search(r'<section id="pricing".*?</section>', old, re.S)[0])
            self.assertIn('<div class="legal2">' + "".join(notes) + "</div>", now)
            self.assertNotIn("<details", main_of(now))

    def test_the_example_states_the_plan_limit_and_loads_nothing(self):
        for _, new, now, _ in self.each():
            example = re.search(r'<div class="try".*?<p class="note">(.*?)</p></div>', now, re.S)
            self.assertEqual(example[1], new["plans"])
            self.assertEqual(example[0].count('type="radio"'), 3)
            self.assertNotRegex(main_of(now), r"<(?:script|iframe|video|form)\b")


if __name__ == "__main__":
    unittest.main()
