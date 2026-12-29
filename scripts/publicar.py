# -*- coding: utf-8 -*-
"""Publica 1 artigo/dia da _fila para a raiz do site (robisonsouza)."""
import atexit as _ae27, subprocess as _sp27, sys as _sy27
_ae27.register(lambda: _sp27.run([_sy27.executable, 'scripts/redes27.py'], check=False))  # amarração com as redes (21/12/2026)
import os, json, re, shutil, datetime, html, sys
# liga entre si os artigos da série já publicados (nunca cria link quebrado)
import subprocess as _sp, sys as _sy
_sp.run([_sy.executable, 'scripts/serie_jw.py'], check=False)
import atexit as _ae
_ae.register(lambda: _sp.run([_sy.executable, 'scripts/titulos_ordem.py'], check=False))
HOJE = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date()
MESES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
# TRAVA DE IDEMPOTENCIA: se o artigo mais recente ja tem a data de hoje, nao publica de novo
# (protege contra disparo manual/watchdog no mesmo dia em que o cron ja rodou)
_posts_check = json.load(open('blog/posts.json', encoding='utf-8'))
if _posts_check and _posts_check[0].get('date') == HOJE.isoformat():
    print(f'ja publicado hoje ({HOJE.isoformat()}) — nada a fazer.'); sys.exit(0)
fila = sorted(d for d in os.listdir('_fila') if os.path.isdir(os.path.join('_fila', d)))
if not fila:
    print('fila vazia'); sys.exit(0)
sys.path.insert(0, 'scripts')
import qualidade_texto as _qt  # trava de qualidade (28/12/2026)
def _bom(pasta):
    _p = _qt.liberado(os.path.basename(pasta.rstrip('/')), open(os.path.join(pasta, 'index.html'), encoding='utf-8').read())
    if _p: print('::warning title=ARTIGO SEGURADO::' + pasta + ': ' + ' ; '.join(_p))
    return not _p
item = next((d for d in fila if _bom(os.path.join('_fila', d))), None)
if item is None:
    print('::error title=NENHUM ARTIGO PASSOU NA QUALIDADE::a fila precisa ser corrigida'); sys.exit(1)
pasta = os.path.join('_fila', item)
meta = json.load(open(os.path.join(pasta, 'meta.json'), encoding='utf-8'))
slug, h1, desc = meta['slug'], meta['h1'], meta['desc']
t = open(os.path.join(pasta, 'index.html'), encoding='utf-8').read()
t = t.replace('{{DATA}}', HOJE.strftime('%d/%m/%Y')).replace('{{DATA_ISO}}', HOJE.isoformat())
if '<!-- siga-ig -->' not in t and '<!-- rede-2027 -->' in t: t = t.replace('<!-- rede-2027 -->', '<p class="siga-ig"><!-- siga-ig -->Este tema também está em vídeo no Instagram <a href="https://www.instagram.com/robison.psicologo/" rel="noopener">@robison.psicologo</a>, com uma explicação nova por dia.</p>\n\n' + '<!-- rede-2027 -->', 1)
os.makedirs(slug, exist_ok=True)
open(os.path.join(slug, 'index.html'), 'w', encoding='utf-8').write(t)
shutil.rmtree(pasta)
# posts.json (novo primeiro)
posts = json.load(open('blog/posts.json', encoding='utf-8'))
posts.insert(0, {'slug': slug, 'titulo': h1, 'desc': desc, 'date': HOJE.isoformat()})
json.dump(posts, open('blog/posts.json', 'w', encoding='utf-8'), ensure_ascii=False)
# card no índice do blog
idx = open('blog/index.html', encoding='utf-8').read()
card = f'<div class="cartao"><p class="migalha">{HOJE.strftime("%d/%m/%Y")}</p><h3><a href="/{slug}/" style="text-decoration:none">{html.escape(h1)}</a></h3><p>{html.escape(desc)}</p></div>'
idx = re.sub(r'(<div class="grade-servicos"[^>]*>)', r'\1' + card, idx, count=1)
idx = idx  # contagem de artigos retirada a pedido (21/11/2026)
open('blog/index.html', 'w', encoding='utf-8').write(idx)
# sitemap
sm = open('sitemap.xml', encoding='utf-8').read()
url = f'https://robisonsouza.com.br/{slug}/'
if url not in sm:
    sm = sm.replace('</urlset>', f'<url><loc>{url}</loc><lastmod>{HOJE.isoformat()}</lastmod></url></urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)
# feed
feed = open('blog/feed.xml', encoding='utf-8').read()
import email.utils
_capa = os.path.join('assets','capas', slug + '.webp')
_enc = f'<enclosure url="https://robisonsouza.com.br/assets/capas/{slug}.webp" type="image/webp" length="{os.path.getsize(_capa)}"/>' if os.path.exists(_capa) else ''
item_xml = f'<item><title>{html.escape(h1)}</title><link>{url}</link><guid>{url}</guid><pubDate>{email.utils.format_datetime(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))))}</pubDate><description>{html.escape(desc)}</description>{_enc}</item>'
feed = feed.replace('</description>', '</description>' + item_xml, 1)
# só os 10 mais novos: o Pinterest cria pins a partir deste feed (24/12/2026)
import re as _re
_its = _re.findall(r'<item>.*?</item>', feed, _re.S)
if len(_its) > 10:
    feed = feed[:feed.index('<item>')] + ''.join(_its[:10]) + feed[feed.rindex('</item>') + 7:]
open('blog/feed.xml', 'w', encoding='utf-8').write(feed)
print('publicado:', slug, '| restam na fila:', len(fila) - 1)
print('INDEXNOW_URL=' + url)

# atualiza os blocos de artigos por tema nas páginas de serviço
import subprocess, sys as _sys
subprocess.run([_sys.executable, 'scripts/clusters.py'], check=False)
# atualiza as páginas-guia por tema e o link de tema nos artigos
subprocess.run([_sys.executable, 'scripts/temas.py'], check=False)
