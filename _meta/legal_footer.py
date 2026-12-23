"""Render the approved public business details as visible, static footer markup."""
from html import escape
import re

BUSINESS = "레이지 랩스(Lazy Labs)"
REPRESENTATIVE = "임승혁"
ADDRESS = "경기도 부천시 소사구 소삼로10번길 6"
# 2026-12-23 lazylabs-ops#110 (HQ decision): the same address in English, shown before the Korean one on non-Korean pages.
ADDRESS_EN = "6, Sosam-ro 10beon-gil, Sosa-gu, Bucheon-si, Gyeonggi-do, Republic of Korea"
ADDRESS_EN_HTML = f'<span lang="en">{ADDRESS_EN}</span><br>'
PHONE = "0502-1945-2027"
EMAIL = "support@answerfinch.com"
REGISTRATION = "289-24-02816"
HOST = "GitHub, Inc. (GitHub Pages)"
LABELS = {
    "en": ("Business information", "Business name", "Representative", "Business and complaints address", "Phone", "Email", "Business registration no.", "Web hosting", "Korean mail-order business registration", "Currently exempt", "Terms of Service"),
    "ko": ("사업자 정보", "상호", "대표", "사업장·소비자 불만 처리 주소", "전화", "이메일", "사업자등록번호", "호스팅 서비스 제공자", "통신판매업 신고", "현재 면제", "이용약관"),
    "ja": ("事業者情報", "商号", "代表者", "事業所・苦情受付の住所", "電話", "メール", "韓国の事業者登録番号", "ホスティング事業者", "韓国の通信販売業届出", "現在は届出免除", "利用規約（英語）"),
    "es": ("Información del negocio", "Nombre comercial", "Representante", "Domicilio comercial y para reclamaciones", "Teléfono", "Correo electrónico", "Número de registro comercial", "Proveedor de alojamiento web", "Registro de venta a distancia en Corea", "Actualmente exento", "Condiciones de servicio (en inglés)"),
    "pt": ("Informações da empresa", "Nome comercial", "Representante", "Endereço comercial e para reclamações", "Telefone", "E-mail", "Número de registro empresarial", "Provedor de hospedagem", "Registro de vendas a distância na Coreia", "Atualmente dispensado", "Termos de Serviço (em inglês)"),
}
START = "<!-- business-info:start -->"
END = "<!-- business-info:end -->"


def without_english_address(text):
    """The page as it was before the English address line, for comparison with pinned text."""
    return text.replace(ADDRESS_EN_HTML, "")


def update_legal_footer(source, locale):
    match = re.search(r'<html\s[^>]*\blang=["\']([a-zA-Z-]+)["\']', source)
    lang = (match[1].split("-")[0].lower() if match else locale) or "en"
    title, business, rep, address, phone, email, number, hosting, registration, exempt, terms = LABELS.get(lang, LABELS["en"])
    if "</footer>" not in source:
        return source
    rows = (
        (business, f'<span lang="ko">{escape(BUSINESS)}</span>'),
        (rep, f'<span lang="ko">{escape(REPRESENTATIVE)}</span>'),
        (address, ('' if lang == "ko" else ADDRESS_EN_HTML) + f'<span lang="ko">{escape(ADDRESS)}</span>'),
        (phone, f'<a href="tel:+8250219452027">{PHONE}</a>'),
        (email, f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),
        (number, REGISTRATION),
        (hosting, HOST),
        (registration, escape(exempt)),
    )
    terms_path = '/ko/terms.html' if lang == 'ko' else '/terms.html'
    terms_lang = 'ko' if lang == 'ko' else 'en'
    ja_disclosure = ['  <p><a href="/ja/tokushoho.html" hreflang="ja">特定商取引法に基づく表記</a></p>'] if lang == "ja" and '<h1>特定商取引法に基づく表記</h1>' not in source else []
    lines = [
        START,
        f'<section class="business-info" id="business-info" aria-labelledby="business-info-title">',
        f'  <h2 id="business-info-title">{escape(title)}</h2>',
        '  <dl>',
        *(f'    <div><dt>{escape(label)}</dt><dd>{value}</dd></div>' for label, value in rows),
        '  </dl>',
        f'  <p><a href="{terms_path}" hreflang="{terms_lang}">{escape(terms)}</a></p>',
        *ja_disclosure,
        '</section>',
        END,
    ]
    block = "\n".join("  " + line for line in lines)
    if START in source:
        return re.sub(r"  " + re.escape(START) + r".*?" + re.escape(END), lambda _: block, source, count=1, flags=re.S)
    before_footer = '  </div>\n</footer>' if '    <div class="cols">' in source else '</footer>'
    if before_footer not in source:
        raise ValueError("Missing footer insertion point")
    return source.replace(before_footer, block + '\n' + before_footer, 1)
