# -*- coding: utf-8 -*-
"""Índice "Neste artigo" sempre igual às seções (29/12/2026: páginas reescritas ficaram com índice apontando para seção que não existe mais).
python3 scripts/indice.py            -> lista link de índice quebrado (sai com erro se houver)
python3 scripts/indice.py --corrige  -> refaz o índice a partir dos h2 do artigo"""
import re, sys, glob, os, html, unicodedata
def quebrados(t):
    ids = set(re.findall(r'\bid=["\']([^"\']+)', t))
    c = re.sub(r'<script[\s\S]*?</script>|<!--[\s\S]*?-->', '', t)
    from urllib.parse import unquote
    return [h for h in re.findall(r'<a\b[^>]*href="#([^"]+)"', c) if unquote(h) not in ids and h not in ('top',)]
def slug(x):
    x = unicodedata.normalize('NFKD', html.unescape(x)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', x).strip('-')[:60].strip('-')
def refaz(t):
    m = re.search(r'<aside class="sumario">([\s\S]*?)</aside>', t); n = re.search(r'<nav class="indice"[^>]*>([\s\S]*?)</nav>', t)
    x = m or n
    if not x: return t
    a0 = t.find('<article'); a1 = t.find('</article>', a0); corpo = t[a0:a1]
    fim = min([p for p in (corpo.find('rede27-h'), corpo.find('<!-- rede-2027'), corpo.find('class="faixa-cta"'), corpo.find('class="caixa-autor"')) if p > 0] or [len(corpo)])
    ini = corpo[:fim]; ini = ini[:ini.rfind('<h2')] if ini.endswith('<h2 class="') else ini
    it = []; usados = set(re.findall(r'\bid="([^"]+)', t)); novo = ini
    for h in re.finditer(r'<h2\b([^>]*)>([\s\S]*?)</h2>', ini):
        tx = re.sub(r'<[^>]+>', '', h[2]).strip(); i = re.search(r'\bid="([^"]+)"', h[1])
        if not tx: continue
        if i: k = i[1]
        else:
            k = slug(tx); 
            while k in usados: k += '-2'
            usados.add(k); novo = novo.replace(h[0], f'<h2{h[1]} id="{k}">{h[2]}</h2>', 1)
        it.append((k, tx))
    if len(it) < 2: return t
    if m: nx = '<aside class="sumario"><strong>Neste artigo</strong>' + ''.join(f'<a href="#{k}">{tx}</a>' for k, tx in it) + '</aside>'
    else: nx = re.match(r'<nav[^>]*>', n[0])[0] + '<strong>Neste artigo</strong><ol>' + ''.join(f'<li><a href="#{k}">{tx}</a></li>' for k, tx in it) + '</ol></nav>'
    return t.replace(ini, novo, 1).replace(x[0], nx, 1)
if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); n = 0
    for f in sorted(glob.glob('**/index.html', recursive=True)):
        t = open(f, encoding='utf-8').read(); q = quebrados(t)
        if q and '--corrige' in sys.argv:
            y = refaz(t)
            if y != t: open(f, 'w', encoding='utf-8').write(y); t = y
            q = quebrados(t)
        if q: n += 1; print(f, '|', q[:4])
    print('INDICE_QUEBRADO=%d' % n); sys.exit(1 if n else 0)
