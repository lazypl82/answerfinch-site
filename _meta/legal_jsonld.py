"""Approved structured data on the byte-pinned legal pages: one WebPage block each, inside the generated meta block.
2026-12-17 · lazylabs-ops#52 · Acrux PASS (issuecomment 7795794885). Nothing visible changes. Kept apart from
delivery_copy_corrections.DATED, which drives sitemap lastmod: the pages keep their dates (HQ 2026-12-18).
The text below is written out, not taken from build.py, so a generator change cannot alter a legal page unnoticed."""
import json

APPROVAL = "2026-12-17 · lazylabs-ops#52 · Acrux PASS (issuecomment 7795794885)"
END = "<!-- meta:end -->"
PAGES = {  # page -> (the page's own <h1>, <html lang>)
    "terms.html": ("Terms of Service", "en"),
    "privacy.html": ("Privacy Policy", "en"),
    "ko/terms.html": ("Answerfinch 이용약관", "ko"),
    "ko/privacy.html": ("Answerfinch 개인정보처리방침", "ko"),
    "ja/tokushoho.html": ("特定商取引法に基づく表記", "ja"),
}


def block(name):
    title, lang = PAGES[name]
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "inLanguage": lang,
            "url": f"https://answerfinch.com/{name}",
            "publisher": {"@type": "Organization", "@id": "https://lazylabshq.com/#org", "name": "Lazy Labs", "url": "https://lazylabshq.com/"},
            "about": {"@id": "https://answerfinch.com/#app"}}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"


def described(name, text):
    """The pinned text with the approved block inserted (identity for other pages)."""
    if name not in PAGES:
        return text
    if text.count(END) != 1 or "application/ld+json" in text:
        raise AssertionError(f"{name}: expected one meta block and no earlier structured data")
    return text.replace(END, block(name) + END)
