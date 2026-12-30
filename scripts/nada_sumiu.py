# -*- coding: utf-8 -*-
"""Trava "nada some" (30/12/2026): nenhuma página publicada pode perder vídeo, foto, WhatsApp, título, formulário, links ou texto.
Uso:
  nada_sumiu.py BASE HEAD   compara dois envios e reprova se algo sumiu
  nada_sumiu.py --restaura  na publicação diária: compara a pasta com o último envio e devolve a versão anterior da página que perdeu algo
Troca de propósito: escrever o endereço da página em scripts/pode_mudar.txt."""
import os, re, subprocess as s, sys
def g(*a): return s.run(['git', '-c', 'core.quotepath=off', *a], capture_output=True, text=True, errors='replace')
def mede(t):
    corpo = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    return {'vídeo': len(re.findall(r'<video\b|youtube(?:-nocookie)?\.com/embed', corpo)),
            'foto': len(re.findall(r'<img\b', corpo)),
            'WhatsApp': len(re.findall(r'(?:wa\.me/|phone=)5511920882893', corpo)),
            'título': len(re.findall(r'<h1\b', corpo)),
            'formulário': len(re.findall(r'<form\b', corpo)),
            'links': len(re.findall(r'<a\b[^>]*href=', corpo)),
            'texto': len(re.sub(r'<[^>]+>', ' ', corpo).split())}
def perdas(o, n):
    a, b = mede(o), mede(n); r = []
    for k in ('vídeo', 'título', 'formulário'):
        if b[k] < a[k]: r.append(f'{k}: {a[k]} para {b[k]}')
    if a['WhatsApp'] and not b['WhatsApp']: r.append('WhatsApp sumiu')
    if a['foto'] and b['foto'] < a['foto'] * .7: r.append(f"foto: {a['foto']} para {b['foto']}")
    for k in ('links', 'texto'):
        if b[k] < a[k] * .7: r.append(f'{k}: {a[k]} para {b[k]}')
    return r
def ler(f):
    try: return open(f, encoding='utf-8', errors='replace').read()
    except OSError: return ''
def main(av):
    rest = av[:1] == ['--restaura']
    if rest: base, faixa, novo = 'HEAD', ['HEAD'], ler
    else:
        base = av[0]; h = av[1] if len(av) > 1 else 'HEAD'
        if set(base) == {'0'} or g('cat-file', '-e', base).returncode: print('sem base para comparar'); return 0
        faixa, novo = [base, h], lambda f: g('show', f'{h}:{f}').stdout
    pode = {l.strip().strip('/') for l in ler('scripts/pode_mudar.txt').splitlines() if l.strip()}
    red = {l.split()[0].strip('/') for l in ler('_redirects').splitlines() if l.startswith('/')}
    r = []; n = 0
    for f in g('diff', '--no-renames', '--name-only', '--diff-filter=MD', *faixa, '--', '*index.html').stdout.split('\n'):
        d = os.path.dirname(f)
        if not f or f.startswith('_') or d in pode or d in red: continue
        o = g('show', f'{base}:{f}').stdout; t = novo(f); n += 1
        if 'http-equiv="refresh"' in t: continue
        p = perdas(o, t) if t else ['página apagada']
        if p:
            r.append(f'{f}: ' + ' ; '.join(p))
            if rest: g('checkout', 'HEAD', '--', f)
    print(f'NADA SUMIU: {n} páginas comparadas, {len(r)} perderam algo' + (' e voltaram à versão anterior' if rest and r else ''))
    for x in r[:30]: print(('::warning title=PAGINA RESTAURADA::' if rest else '') + x)
    if r and not rest: print('::error title=ALGO SUMIU DA PAGINA::' + r[0]); return 1
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
