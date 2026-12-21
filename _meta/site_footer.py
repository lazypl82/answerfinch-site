"""lazylabs-ops#55: every guide, legal page, changelog and 404 uses its language home's footer (logo and tagline,
Guides, Company, language links, legal line), so the site has one footer instead of two. The home footers are the
single source: this module copies their link block, makes the links absolute and marks the current page.
The business-information block below it is unchanged and still comes from legal_footer.py.

Run `python3 _meta/site_footer.py` from the site root after changing a home footer; test_footer.py checks every page.
Not changed: the homes themselves, install/ and thank-you.html (checkout and install flow pages, own scope)."""
import re
from pathlib import Path

HOMES = {"en": "index.html", "es": "es/index.html", "pt": "pt/index.html", "ja": "ja/index.html", "ko": "ko/index.html"}
START = "<!-- business-info:start -->"
# Page-specific notices that stay in the legal line (the comparison guide names other products).
EXTRA_LEGAL = {
    "en": ["Other product names belong to their owners."],
}


def pages(root=Path(".")):
    """Every page that carries the short footer: guides, legal pages, changelog and the 404 page."""
    skip = set(HOMES.values()) | {"install/index.html", "thank-you.html"}
    for path in sorted(root.glob("**/*.html")):
        name = path.relative_to(root).as_posix()
        if name.startswith((".", "_")) or name in skip:
            continue
        if "<footer" in path.read_text(encoding="utf-8"):
            yield name


def lang_of(source):
    match = re.search(r'<html\s[^>]*\blang=["\']([a-zA-Z-]+)["\']', source)
    return match[1].split("-")[0].lower() if match else "en"


def _absolute(href):
    if re.match(r"(?:[a-z]+:|/|#)", href):
        return href
    return "/" + href.removeprefix("./")


def page_url(name):
    url = "/" + name
    return url.removesuffix("index.html")


def home_block(lang, root=Path(".")):
    """The home footer's link block (everything above the business information), without the home's wrap."""
    text = (root / HOMES[lang]).read_text(encoding="utf-8")
    inner = re.search(r"<footer>\n(.*?)  " + re.escape(START), text, re.S)[1]
    inner = inner.replace('  <div class="wrap">\n', "", 1)
    lines = [line[2:] if line.startswith("    ") else line for line in inner.splitlines()]
    block = "\n".join(lines)
    block = re.sub(r'(href|src)="([^"]*)"', lambda m: f'{m[1]}="{_absolute(m[2])}"', block)
    return block.replace(' aria-current="page"', "")


def render(name, source, root=Path(".")):
    lang = lang_of(source)
    block = home_block(lang, root)
    url = page_url(name)
    # Mark the link to this very page (changelog, support, privacy, a translated guide, the guide index).
    block = re.sub(r'(<a href="' + re.escape(url) + r'")', r'\1 aria-current="page"', block)
    old = re.search(r"<footer[^>]*>(.*?)" + re.escape(START), source, re.S)
    old_text = old[1] if old else ""
    for extra in EXTRA_LEGAL.get(lang, []):
        if extra in old_text:
            block = re.sub(r'(<p class="legal">.*?)(</p>)', lambda m: f"{m[1]} {extra}{m[2]}", block, count=1, flags=re.S)
    return block


APPROVAL = "2026-12-17 · lazylabs-ops#55 · Acrux legal-position conditional PASS (issuecomment 7792370589)"


def approved(name, text, root=Path(".")):
    """Baseline text with the #55 footer applied, for the guards that pin copy and links (identity for other pages)."""
    if name in set(pages(root)) and START in text:
        return apply(name, text, root)
    return text


def apply(name, source, root=Path(".")):
    if START not in source:
        raise ValueError(f"{name}: no business information block")
    block = render(name, source, root)
    return re.sub(r"(<footer[^>]*>\n).*?(  " + re.escape(START) + ")", lambda m: m[1] + block + "\n" + m[2], source,
                  count=1, flags=re.S)


if __name__ == "__main__":
    for name in pages():
        path = Path(name)
        text = path.read_text(encoding="utf-8")
        new = apply(name, text)
        if new != text:
            path.write_text(new, encoding="utf-8")
            print("updated", name)
