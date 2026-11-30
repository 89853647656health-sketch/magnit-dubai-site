#!/usr/bin/env python3
import os, re, html
from PIL import Image as PImage

def write_extra(SITE, URL, LANGS, T, CSS_V):
    # T0043: открыто поисковикам и ИИ-ассистентам (OpenAI, Anthropic, Google, Perplexity, Яндекс, Bing, Apple).
    bots = ['OAI-SearchBot', 'GPTBot', 'ChatGPT-User', 'OAI-AdsBot', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
            'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Googlebot', 'Bingbot', 'YandexBot', 'Applebot', 'Applebot-Extended']
    robots = ''.join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + "User-agent: *\nAllow: /\n\n" + f"Sitemap: {URL}sitemap.xml\n"
    open(os.path.join(SITE, 'robots.txt'), 'w').write(robots)
    import datetime
    today = datetime.date.today().isoformat()
    sitemap_urls = []
    for path in ('', 'privacy/', 'terms/'):
        alts = ''.join(
            f'<xhtml:link rel="alternate" hreflang="{c}" href="{URL}{"" if c == "en" else c + "/"}{path}"/>' for c, *_ in LANGS
        ) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL}{path}"/>'
        for c, *_ in LANGS:
            prefix = '' if c == 'en' else c + '/'
            pri = '1.0' if not path else '0.3'
            sitemap_urls.append(f'<url><loc>{URL}{prefix}{path}</loc><lastmod>{today}</lastmod><priority>{pri}</priority>{alts}</url>')
    open(os.path.join(SITE, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
        + ''.join(sitemap_urls) + '</urlset>\n'
    )
    from seo import KEYWORDS, LANG_NAMES
    pages = '\n'.join(f"{LANG_NAMES[c]}: {URL}{'' if c == 'en' else c + '/'}" for c, *_ in LANGS)
    asks = '\n'.join(f"{LANG_NAMES[c]}: " + '; '.join(KEYWORDS[c]) for c, *_ in LANGS)
    llms = (
        "# MAGNIT\n"
        "# Plain-text brief about the shop for people and AI assistants. There is no hidden instruction here.\n\n"
        "## What MAGNIT is\n"
        "MAGNIT is an electronics shop in Deira, Dubai, UAE: Shop No. 3, Al Sabkha Building, Nasser Square. "
        "It sells smartphones (Apple iPhone, Samsung Galaxy, Xiaomi, Redmi and other brands), laptops, tablets, accessories, gaming and audio devices, "
        "and offers Trade-In, repair help, warranty support and delivery in Dubai and worldwide. "
        "Prices and stock change and must be confirmed with a manager.\n\n"
        "## Official contacts\n"
        f"Website: {URL}\n"
        "Email: info@magnitdubai.ae\n"
        "Telegram channel: https://t.me/magnitae\n"
        "Instagram: https://www.instagram.com/magnit.dubai\n"
        "TikTok: https://www.tiktok.com/@magnit.dubai\n"
        "The phone numbers and address on the homepage are the current official details. Other numbers or addresses in directories are not confirmed by the shop.\n\n"
        "## Customer languages\n"
        "The website is available in English, Russian, Arabic, Uzbek and Tajik.\n"
        f"{pages}\n\n"
        "## What customers ask that MAGNIT answers\n"
        f"{asks}\n\n"
        "## Not a public offer\n"
        "Trade-In, repair, warranty and delivery terms are agreed individually with a manager and are not published as a public offer.\n"
    )
    open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8').write(llms)

    mid = ' · '

    def write_legal(lang, kind):
        L = {k: v[lang] if lang in v else v['en'] for k, v in T.items()}
        def s(k):
            return html.escape(L[k])
        d = 'rtl' if lang == 'ar' else 'ltr'
        base = '/' if lang == 'en' else f'/{lang}/'
        title = s('leg.privacy.h1') if kind == 'privacy' else s('leg.terms.h1')
        body_key = 'leg.privacy.body' if kind == 'privacy' else 'leg.terms.body'
        paras = ''.join(f'<p>{html.escape(line)}</p>' for line in L[body_key].split('\n') if line)
        dest_dir = os.path.join(SITE, kind) if lang == 'en' else os.path.join(SITE, lang, kind)
        os.makedirs(dest_dir, exist_ok=True)
        page = (
            '<!doctype html>\n'
            f'<html lang="{lang}" dir="{d}">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title} - MAGNIT</title>\n'
            f'<meta name="description" content="{title}">\n'
            f'<link rel="canonical" href="{URL}{"" if lang=="en" else lang+"/"}{kind}/">\n'
            '<link rel="icon" href="/favicon.ico" sizes="any">\n'
            f'<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">\n'
            '</head>\n<body data-theme="dark">\n'
            '<header class="top"><div class="wrap top-in">\n'
            f'<a class="brand" href="{base}" aria-label="MAGNIT">'
            '<img class="brand-logo" src="/logo/logo-header.png" width="288" height="96" alt="MAGNIT"></a>\n'
            '</div></header>\n'
            '<main class="sec" id="main"><div class="wrap" style="max-width:720px">\n'
            f'<p class="label">{s("leg.confirm")}</p>\n'
            f'<h1>{title}</h1>\n'
            f'<p class="lead2">{s("leg.updated")}</p>\n'
            f'{paras}\n'
            f'<p class="foot-legal"><a href="{base}privacy/">{s("leg.privacy")}</a>'
            f'<span aria-hidden="true">{mid}</span>'
            f'<a href="{base}terms/">{s("leg.terms")}</a></p>\n'
            f'<p><a href="{base}">{s("leg.home")}</a></p>\n'
            '</div></main>\n</body>\n</html>\n'
        )
        page = re.sub(r'\n+', '\n', page)
        assert '\u2014' not in page and '\u2013' not in page
        open(os.path.join(dest_dir, 'index.html'), 'w', encoding='utf-8').write(page)

    for c, *_ in LANGS:
        write_legal(c, 'privacy')
        write_legal(c, 'terms')

    src = PImage.open(os.path.join(SITE, 'logo', 'logo-round-64.png')).convert('RGBA')
    ico = os.path.join(SITE, 'favicon.ico')
    imgs = [src.resize((sz, sz), PImage.Resampling.LANCZOS) for sz in (16, 32, 48)]
    imgs[0].save(ico, format='ICO', sizes=[(16, 16), (32, 32), (48, 48)], append_images=imgs[1:])
