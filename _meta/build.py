"""Site metadata: one source of truth in _meta/pages.json.
Run from the repo root: python3 _meta/build.py
It rewrites the block between <!-- meta:start --> and <!-- meta:end --> in each page,
sets <title> and the description, and writes robots.txt and sitemap.xml.
sitemap lastmod is written only when a page sets "lastmod" in pages.json (update it when the content changes)."""
import json, re, html, datetime, subprocess, sys
from legal_footer import update_legal_footer
cfg = json.load(open('_meta/pages.json'))
SITE = cfg['site']; IMG = SITE + cfg['default_image']; MP = cfg['marketplace']

def esc(s): return html.escape(s, quote=True)

translations = {}
x_defaults = {}
for page in cfg['pages']:
    if group := page.get('translation_group'):
        translations.setdefault(group, {})[page['lang']] = page['path']
        if page.get('x_default'):
            x_defaults[group] = page['path']

ORG = {"@id": "https://lazylabshq.com/#org"}
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">\n'
         '<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">\n'
         '<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">\n'
         '<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">\n'
         '<link rel="icon" type="image/svg+xml" href="/assets/answerfinch-mark.svg">\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
         '<link rel="manifest" href="/site.webmanifest">\n'
         '<meta name="theme-color" content="#FFFFFF">\n'
         '<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{"token": "c19460813e6543029489f478b595bb10"}\'></script>\n')

def jsonld(kind, page):
    if kind == 'software':
        graph = [
            {"@type": "WebSite", "@id": SITE + "/#website", "name": "Answerfinch",
             "alternateName": ["Answerfinch for Google Forms", "answerfinch.com"], "url": SITE + "/",
             "publisher": dict(ORG)},
            dict(ORG),
            {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Answerfinch",
             "applicationCategory": "BusinessApplication", "applicationSubCategory": "Google Forms add-on",
             "operatingSystem": "Web (Google Forms add-on)",
             "url": SITE + page['path'], "installUrl": MP, "sameAs": [MP], "description": page['description'],
             "image": IMG,
             "offers": [{"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "USD"},
                        {"@type": "Offer", "name": "Pro, monthly", "price": "4", "priceCurrency": "USD"},
                        {"@type": "Offer", "name": "Pro, yearly", "price": "29", "priceCurrency": "USD"}],
             "publisher": dict(ORG)}]
        # 2026-12-14 lazylabs-ops#52: language homes carry the same graph (same @id) with their language.
        if page.get('lang') and page['lang'] != 'en':
            for node in graph:
                if node.get("@type") in ("WebSite", "SoftwareApplication"): node["inLanguage"] = {"pt": "pt-BR"}.get(page['lang'], page['lang'])  # match <html lang>
        d = {"@context": "https://schema.org", "@graph": graph}
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'
    if kind == 'faq':
        body = open(page['file'], encoding='utf-8').read()
        qa = []
        for sec in re.findall(r'<section class="section"[^>]*>(.*?)</section>', body, re.S):
            q = re.search(r'<h2>(.*?)</h2>', sec, re.S)
            if not q: continue
            a = re.sub(r'<h2>.*?</h2>', '', sec, flags=re.S)
            a = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a))).strip()
            a = re.sub(r' ([,.])', r'\1', a)
            qa.append({"@type": "Question", "name": html.unescape(q.group(1).strip()), "acceptedAnswer": {"@type": "Answer", "text": a}})
        d = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qa, "publisher": dict(ORG)}  # publisher: lazylabs-ops#52
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'
    if kind in ('article', 'webpage'):
        TZ = 'T09:00:00+09:00'  # ISO 8601 with offset (Rich Results: dates need a time zone); pages carry dates only
        # 2026-12-14 lazylabs-ops#52: help, repair-log, changelog and support pages name Lazy Labs as publisher/author and
        # say which product they are about. Headline = the page's own <h1>; language = its <html lang>.
        body = open(page['file'], encoding='utf-8').read()
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
        lang = re.search(r'<html[^>]*\blang="([^"]+)"', body)
        org = {"@type": "Organization", "@id": ORG["@id"], "name": "Lazy Labs", "url": "https://lazylabshq.com/"}
        d = {"@context": "https://schema.org", "@type": "Article" if kind == 'article' else "WebPage",
             "headline" if kind == 'article' else "name": html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h1.group(1)))).strip() if h1 else page['title'],
             "inLanguage": lang.group(1) if lang else "en", "url": SITE + page['path'],
             "publisher": org, "about": {"@id": SITE + "/#app"}}
        if kind == 'article':
            first = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%cs', '--', page['file']], capture_output=True, text=True).stdout.split()
            first = [page['published']] if page.get('published') else first  # set when a page goes live after its first commit
            d.update({"author": org, "image": IMG, **({"datePublished": first[-1] + TZ} if first else {}), **({"dateModified": page['lastmod'] + TZ} if page.get('lastmod') else {})})
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'
    if kind == 'organization':
        d = {"@context": "https://schema.org", **ORG}
    else:
        return ''
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'

def lastmod(f):
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()

urls = []
for p in cfg['pages']:
    f = p['file']; s = open(f, encoding='utf-8').read()
    if 'title' in p:
        s = re.sub(r'<title>.*?</title>', '<title>' + esc(p['title']) + '</title>', s, count=1, flags=re.S)
    title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    if 'description' in p:
        desc = p['description']
    else:
        m = re.search(r'<meta name="description" content="([^"]*)">', s)
        if not m: sys.exit('no description for ' + f)
        desc = html.unescape(m.group(1))
    s = re.sub(r'\s*<meta name="description" content="[^"]*">', '', s)
    s = re.sub(r'\s*<!-- meta:start -->.*?<!-- meta:end -->', '', s, flags=re.S)
    s = re.sub(r'\s*<link rel="icon" type="image/svg\+xml" href="[^"]*answerfinch-mark\.svg">', '', s)
    url = SITE + p['path']
    alternates = ''.join(
        f'<link rel="alternate" hreflang="{esc(lang)}" href="{esc(SITE + path)}">\n'
        for lang, path in translations.get(p.get('translation_group'), {}).items()
    )
    if xd := x_defaults.get(p.get('translation_group')):
        alternates += f'<link rel="alternate" hreflang="x-default" href="{esc(SITE + xd)}">\n'
    block = ('<!-- meta:start -->\n'
             f'<meta name="description" content="{esc(desc)}">\n'
             f'<link rel="canonical" href="{url}">\n'
             f'{alternates}'
             f'<meta property="og:type" content="{p.get("type","website")}">\n'
             f'<meta property="og:site_name" content="{esc(p.get("site_name","Answerfinch by Lazy Labs"))}">\n'
             f'<meta property="og:title" content="{esc(title)}">\n'
             f'<meta property="og:description" content="{esc(desc)}">\n'
             f'<meta property="og:url" content="{url}">\n'
             f'<meta property="og:image" content="{IMG}">\n'
             '<meta name="twitter:card" content="summary_large_image">\n'
             + ICONS
             + (jsonld(p.get('jsonld'), {**p, 'description': desc}) if p.get('jsonld') else '') +
             '<!-- meta:end -->')
    s = re.sub(r'(</title>)', r'\1\n' + block.replace('\\', '\\\\'), s, count=1)
    open(f, 'w', encoding='utf-8').write(update_legal_footer(s, p.get('lang', 'en')))
    urls.append((url, p.get('lastmod'), p.get('priority', '0.5')))

# Guides merged into another guide: GitHub Pages has no server redirects, so the old address keeps an instant refresh
# (search engines treat it as a permanent move) with the surviving guide as canonical. Not in the sitemap.
def moved_page(target):
    url = SITE + target
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>This guide has moved | Answerfinch</title>\n'
            f'<meta http-equiv="refresh" content="0; url={url}">\n<link rel="canonical" href="{url.split("#")[0]}">\n</head>\n'
            f'<body>\n<p>This guide has moved. <a href="{url}">Go to the current guide</a>.</p>\n</body>\n</html>\n')
for old, target in cfg.get('moved', {}).items():
    with open(old.lstrip('/'), 'w', encoding='utf-8') as page:
        page.write(moved_page(target))

# Apply the same static disclosure to the standalone noindex error page.
with open('404.html', encoding='utf-8') as page:
    error_page = update_legal_footer(page.read(), 'en')
with open('404.html', 'w', encoding='utf-8') as page:
    page.write(error_page)

with open('robots.txt', 'w') as r:
    body = ''.join(f'Disallow: /{n}\n' for n in cfg['noindex']) or 'Allow: /\n'
    bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'PerplexityBot', 'Google-Extended', 'Bingbot']
    r.write('User-agent: *\n' + body + ''.join(f'\nUser-agent: {b}\n' + body for b in bots) + f'\nSitemap: {SITE}/sitemap.xml\n')
with open('sitemap.xml', 'w') as m:
    m.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u, d, pr in urls:
        m.write(f'  <url><loc>{u}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + f'<priority>{pr}</priority></url>\n')
    m.write('</urlset>\n')
print('pages', len(urls))
