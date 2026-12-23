"""Approved style-only changes to byte-pinned legal pages. Kept apart from delivery_copy_corrections.DATED, which drives
sitemap lastmod: a style link is not a content change, so these pages keep their content dates.
2026-12-14 · lazylabs-ops#40 · Acrux policy/legal PASS: add /assets/figtree.css, /assets/guides.css and /assets/experience.css,
in this order, right after the page's site.css link (same pattern as answerfinch-site#60). Nothing else in the file may change."""
DATE = "2026-12-14"
ISSUE = "lazylabs-ops#40"
NAMES = ("figtree.css", "guides.css", "experience.css")
PAGES = {  # page -> asset prefix used by its existing site.css link
    "terms.html": "assets/",
    "privacy.html": "assets/",
    "ko/terms.html": "/assets/",
    "ko/privacy.html": "/assets/",
    "ja/tokushoho.html": "/assets/",
}


# 2026-12-23 · lazylabs-ops#110: ko/terms.html used a header class no stylesheet defines, so its logo filled the first screen.
# Same class as the other legal pages; no text changes.
HEADER_CLASS = {"ko/terms.html": ('<header class="site-header">', '<header class="top">')}


def _block(name):
    prefix = PAGES[name]
    anchor = f'<link rel="stylesheet" href="{prefix}site.css">\n'
    return anchor, "".join(f'<link rel="stylesheet" href="{prefix}{css}">\n' for css in NAMES)


def styled(name, text):
    """The pinned text with the approved style links inserted (identity for other pages)."""
    if name not in PAGES:
        return text
    anchor, block = _block(name)
    if text.count(anchor) != 1:
        raise AssertionError(f"{name}: site.css anchor must appear exactly once")
    text = text.replace(anchor, anchor + block)
    return text.replace(*HEADER_CLASS[name]) if name in HEADER_CLASS else text
