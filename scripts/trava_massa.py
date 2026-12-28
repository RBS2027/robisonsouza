# -*- coding: utf-8 -*-
"""Trava de mudanca em massa (28/12/2026). Reprova envio que troca titulo, descricao ou data de mais de 20 paginas ja publicadas.
Uso: python3 scripts/trava_massa.py BASE [HEAD]. So passa com [massa-ok] na mensagem do commit, com o motivo."""
import subprocess as s, sys, re
g = lambda *a: s.run(['git', *a], capture_output=True, text=True, errors='replace', check=True).stdout
b = sys.argv[1]; h = sys.argv[2] if len(sys.argv) > 2 else 'HEAD'
if set(b) == {'0'} or s.run(['git', 'cat-file', '-e', b]).returncode: print('sem base para comparar'); sys.exit(0)
if '[massa-ok]' in g('log', '--format=%B', f'{b}..{h}'): print('mudanca em massa autorizada na mensagem'); sys.exit(0)
d = g('diff', '-U0', '--diff-filter=M', b, h, '--', '*.html', ':(exclude)_fila'); n = {'titulo': set(), 'descricao': set(), 'data': set()}
R = {'titulo': r'<title>(.*?)</title>', 'descricao': r'<meta name="description" content="(.*?)"', 'data': r'"dateModified": ?"(.*?)"'}
for bloco in d.split('diff --git ')[1:]:
    f = bloco.split(' ', 1)[0]
    for k, r in R.items():
        a = re.findall('^-(?!--).*?' + r, bloco, re.M); c = re.findall('^\\+(?!\\+\\+).*?' + r, bloco, re.M)
        if a and c and a != c: n[k].add(f)
print({k: len(v) for k, v in n.items()})
r = [f'{k}: {len(v)} paginas' for k, v in n.items() if len(v) > 20]
if r: print('::error title=MUDANCA EM MASSA::' + '; '.join(r) + '. O Google pode derrubar o site. Desfazer ou dividir em partes de ate 20 paginas.'); sys.exit(1)
