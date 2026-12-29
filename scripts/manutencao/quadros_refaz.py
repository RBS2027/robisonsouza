#!/usr/bin/env python3
"""Refaz os quadros-resumo em imagem cuja tabela mudou no artigo (28/12/2026). Mesmo visual. Idempotente.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/quadros_refaz.py"""
import re,os,sys,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from enriquece import quadro,dados,cl,SITES
from PIL import Image,ImageChops
SO=set(open(sys.argv[1]).read().split()) if len(sys.argv)>1 else None  # opcional: arquivo com a lista de páginas
for r in SITES:
    n=t=0; nomes=[]
    for f in sorted(glob.glob(r+'/**/index.html',recursive=True)):
        if SO and f not in SO: continue
        h=open(f,encoding='utf-8').read(); m=re.search(r'<!-- quadro -->.*?<!-- /quadro -->',h,re.S)
        if not m: continue
        t+=1; s=re.search(r'/assets/quadros/([\w-]+)\.webp',m[0])[1]; i=h.find('<article'); i=i if i>=0 else h.find('<main')
        fim=h.find('<!-- rede-2027 -->',i); D=dados(h[i:fim if fim>0 else None])
        if not D: print('sem tabela',f); continue
        D=(D[0],[[re.sub(r'^\d+[.)] ','',L[0])]+list(L[1:]) for L in D[1]])  # o quadro já numera as linhas
        p=f'{r}/assets/quadros/{s}.webp'; w,a=quadro(cl(re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S)[1]),D[0],D[1],SITES[r],'/tmp/q.webp')
        A=Image.open('/tmp/q.webp').convert('L'); B=Image.open(p).convert('L') if os.path.exists(p) else None
        if B is not None and A.size==B.size and ImageChops.difference(A,B).getbbox() is None: continue
        os.replace('/tmp/q.webp',p); n+=1; nomes.append(s)
        v=(int((re.search(r'\.webp\?v=(\d+)',m[0]) or [0,1])[1])+1)
        q=re.sub(r'(/assets/quadros/[\w-]+\.webp)(\?v=\d+)?',rf'\1?v={v}',m[0]); q=re.sub(r'width="\d+" height="\d+"',f'width="{w}" height="{a}"',q)
        open(f,'w',encoding='utf-8').write(h.replace(m[0],q))
    print(r,'quadros',t,'refeitos',n,nomes[:60])
