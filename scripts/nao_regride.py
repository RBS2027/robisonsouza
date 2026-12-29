# -*- coding: utf-8 -*-
"""Trava "não regrida jamais" (ordem do Robison, 29/12/2026, 7h52: "só aceito dessa forma ou melhor, não regrida jamais").
Uso: python3 scripts/nao_regride.py BASE [HEAD]. Compara cada artigo publicado que mudou: reprova se ficou com mais defeitos do padrão alto do que tinha. Artigo novo precisa estar no padrão alto."""
import subprocess as s, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qualidade_texto as q
g = lambda *a: s.run(['git', *a], capture_output=True, text=True, errors='replace').stdout
b = sys.argv[1]; h = sys.argv[2] if len(sys.argv) > 2 else 'HEAD'
if set(b) == {'0'} or s.run(['git', 'cat-file', '-e', b], capture_output=True).returncode: print('sem base para comparar'); sys.exit(0)
art = lambda t: '<article' in t and ('"Article"' in t or '"BlogPosting"' in t)
r = []; n = 0
for f in g('diff', '--name-only', '--diff-filter=AMR', b, h, '--', '*index.html', ':(exclude)_fila').split('\n'):
    if not f: continue
    t = g('show', f'{h}:{f}'); o = g('show', f'{b}:{f}')
    if not art(t): continue
    n += 1; pt = q.alto(t); po = q.alto(o) if o else []
    if len(pt) > len(po): r.append(f'{f}: antes {len(po)}, agora {len(pt)}: ' + ' ; '.join(pt))
print(f'NAO REGRIDE: {n} artigos comparados, {len(r)} pioraram')
if r: print('\n'.join(r[:30])); print('::error title=QUALIDADE CAIU::' + r[0]); sys.exit(1)
