#!/usr/bin/env python3
"""Збирає статичний сайт Keymeleon у dist/: сторінка на кожну з 16 мов, англійська в корені."""
import json, os, shutil, html
SITE = 'https://keymeleon.pages.dev'
REL = 'https://github.com/Leonif/keymeleon-site/releases/download/v0.2.1/'
ROOT = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(ROOT, 'src'); OUT = os.path.join(ROOT, 'dist')
S = json.load(open(os.path.join(SRC, 'strings.json')))
ORDER = ['uk', 'en', 'az', 'be', 'et', 'hy', 'ka', 'kk', 'ky', 'lt', 'lv', 'ro', 'ru', 'tg', 'tk', 'uz']
TPL = open(os.path.join(SRC, 'page.html')).read()
CLIPS = [c for c in ('clip1', 'clip2', 'clip3') if os.path.exists(os.path.join(SRC, 'img', c + '.mp4'))]
path = lambda l: '/' if l == 'en' else f'/{l}/'
PRIV = {'uk': '/uk/privacy/', 'en': '/privacy/'}
AUTODETECT = """<script>(function(){try{var s=localStorage.getItem('lang');if(s)return;var L=%s;var n=(navigator.languages||[navigator.language||'']);for(var i=0;i<n.length;i++){var c=(n[i]||'').slice(0,2).toLowerCase();if(c==='en')return;if(L.indexOf(c)>=0){sessionStorage.setItem('from',JSON.stringify({r:document.referrer,q:location.search}));location.replace('/'+c+'/');return;}}}catch(e){}})();</script>""" % json.dumps([l for l in ORDER if l != 'en'])

def page(l):
    t = {k: html.escape(v, quote=True) for k, v in S[l].items()}
    t['h1a'] = t['h1a'].replace(' -', '\u00a0-')
    t['lang'] = l; t['site'] = SITE; t['path'] = path(l)
    t['hreflang'] = '\n'.join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{path(x)}">' for x in ORDER) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    t['autodetect'] = AUTODETECT if l == 'en' else ''
    t['langlist'] = ''.join(f'<li><a href="{path(x)}" data-lang="{x}" lang="{x}"{" aria-current=\"page\"" if x == l else ""}>{S[x]["name"]}<small>{x}</small></a></li>' for x in ORDER)
    t['langnames'] = ', '.join(S[x]['name'] for x in ORDER)
    t['dmg'] = REL + ('Keymeleon-0.2.1-uk.dmg' if l == 'uk' else 'Keymeleon-0.2.1-en.dmg')
    t['wrong'], t['right'] = ('ghbdtn', 'привет') if l == 'ru' else ('ghbdsn', 'привіт')
    t['privacy'] = PRIV.get(l, '/privacy/')
    if CLIPS:
        figs = ''.join(f'<figure><video data-lazy data-src="/img/{c}.mp4" poster="/img/{c}.webp" muted loop playsinline preload="none" width="1200" height="312"></video><figcaption>{t[c]}</figcaption></figure>' for c in CLIPS)
        t['demo'] = f'<section class="wrap demo"><h2>{t["demo_h"]}</h2><div class="clips">{figs}</div></section>'
    else:
        t['demo'] = ''
    return TPL.format(**t)

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
for l in ORDER:
    d = os.path.join(OUT, path(l).strip('/')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(l))
for l, p in PRIV.items():
    src = os.path.join(SRC, f'privacy-{l}.html'); d = os.path.join(OUT, p.strip('/')); os.makedirs(d, exist_ok=True)
    shutil.copy(src, os.path.join(d, 'index.html'))
for f in os.listdir(SRC):
    if f in ('strings.json', 'page.html') or f.startswith('privacy-'): continue
    s = os.path.join(SRC, f)
    (shutil.copytree if os.path.isdir(s) else shutil.copy)(s, os.path.join(OUT, f))
urls = [path(l) for l in ORDER] + list(PRIV.values())
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('ok', len(ORDER), 'pages, clips:', CLIPS)
