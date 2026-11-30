"""T0043: поиск и ИИ-ассистенты. Ключевые фразы на 5 языках и коды проверки Google, Яндекс, Bing.

Коды проверки владелец получает сам в Google Search Console, Яндекс Вебмастере и Bing Webmaster
и вписывает в tools/verification.json. Это публичные метатеги, не пароли. Пустой код не выводится.
"""
import html
import json
import os

KEYWORDS = {
    'en': ['phone shop Deira Dubai', 'buy iPhone in Dubai', 'Samsung Galaxy Dubai', 'electronics store Nasser Square',
           'phone Trade-In Dubai', 'phone repair Deira', 'phones at wholesale prices Dubai', 'international delivery of phones from Dubai',
           'MacBook and iPad Dubai', 'phone accessories Deira'],
    'ru': ['магазин телефонов в Дубае', 'купить iPhone в Дубае', 'Samsung Galaxy в Дубае', 'магазин электроники Дейра',
           'Trade-In телефона в Дубае', 'ремонт телефонов в Дубае', 'телефоны по оптовым ценам Дубай', 'доставка телефонов из Дубая',
           'MacBook и iPad в Дубае', 'аксессуары для телефонов Дейра'],
    'ar': ['متجر هواتف في ديرة دبي', 'شراء آيفون في دبي', 'سامسونج جالاكسي دبي', 'متجر إلكترونيات ساحة ناصر',
           'استبدال الهاتف في دبي', 'تصليح الهواتف في ديرة', 'هواتف بأسعار الجملة في دبي', 'توصيل الهواتف من دبي إلى العالم',
           'ماك بوك وآيباد في دبي', 'إكسسوارات الهواتف في ديرة'],
    'uz': ['Dubaydagi telefon doʻkoni', 'Dubayda iPhone sotib olish', 'Samsung Galaxy Dubay', 'Deyradagi elektronika doʻkoni',
           'Dubayda telefon Trade-In', 'Dubayda telefon taʼmirlash', 'Dubayda ulgurji narxda telefonlar', 'Dubaydan telefon yetkazib berish',
           'Dubayda MacBook va iPad', 'Deyrada telefon aksessuarlari'],
    'tg': ['мағозаи телефон дар Дубай', 'хариди iPhone дар Дубай', 'Samsung Galaxy дар Дубай', 'мағозаи электроника дар Дейра',
           'Trade-In-и телефон дар Дубай', 'таъмири телефон дар Дубай', 'телефонҳо бо нархи яклухт дар Дубай', 'расондани телефон аз Дубай',
           'MacBook ва iPad дар Дубай', 'лавозимоти телефон дар Дейра'],
}

LANG_NAMES = {'en': 'English', 'ru': 'Russian', 'ar': 'Arabic', 'uz': 'Uzbek', 'tg': 'Tajik'}

_VERIFY_TAGS = (('google', 'google-site-verification'), ('yandex', 'yandex-verification'), ('bing', 'msvalidate.01'))


def verification() -> dict:
    p = os.path.join(os.path.dirname(__file__), 'verification.json')
    try:
        with open(p, encoding='utf-8') as f:
            raw = json.load(f)
    except FileNotFoundError:
        return {}
    return {k: str(raw.get(k) or '').strip() for k, _ in _VERIFY_TAGS}


def verification_meta() -> str:
    v = verification()
    return ''.join(f'<meta name="{name}" content="{html.escape(v[k])}">' for k, name in _VERIFY_TAGS if v.get(k))


def keywords_meta(lang: str) -> str:
    return f'<meta name="keywords" content="{html.escape(", ".join(KEYWORDS[lang]))}">'
