#!/usr/bin/env python3
"""Barra texto cortado nos sites: reticencias no meio de palavra e artigo iniciando em minuscula.
Uso: pre-commit (compara arquivos staged com HEAD; bloqueia se o numero de defeitos AUMENTAR)
     ou: check_texto_cortado.py --all <pasta_do_site>  (lista tudo)"""
import re,sys,subprocess,glob,os
MID=re.compile(r'[A-Za-zÀ-ú]…[A-Za-zÀ-ú]{2,}')
def vis(h):
    h=re.sub(r'<(script|style)[^>]*>.*?</\1>','',h,flags=re.S)
    h=re.sub(r'<head.*?</head>','',h,flags=re.S)
    return re.sub(r'<[^>]+>',' ',h)
def defects(html):
    out=[]
    t=vis(html)
    for m in MID.finditer(t): out.append('reticencias no meio da palavra: …'+t[max(0,m.start()-30):m.end()+20].replace('\n',' '))
    i=html.find('<article')
    if i>=0:
        m=re.search(r'<p[^>]*>\s*(?:<strong>)?\s*([^<\s])',html[i:])
        if m and m.group(1).islower(): out.append('primeiro paragrafo comeca em minuscula (inicio cortado)')
    return out
def main():
    if len(sys.argv)>2 and sys.argv[1]=='--all':
        n=0
        for p in glob.glob(sys.argv[2]+'/**/index.html',recursive=True):
            d=defects(open(p,encoding='utf8').read())
            for x in d: print(p,'|',x);n+=1
        print('defeitos',n);sys.exit(1 if n else 0)
    files=subprocess.run(['git','diff','--cached','--name-only','--diff-filter=AM'],capture_output=True,text=True).stdout.split()
    bad=0
    for f in files:
        if not f.endswith('.html'): continue
        new=subprocess.run(['git','show',':'+f],capture_output=True,text=True).stdout
        old=subprocess.run(['git','show','HEAD:'+f],capture_output=True,text=True).stdout
        dn=defects(new); do=defects(old) if old else []
        if len(dn)>len(do):
            bad+=1
            print('BLOQUEADO (texto cortado):',f)
            for x in dn: print('   ',x)
    if bad: print('\nCorrija o texto (nao invente conteudo) e tente de novo.');sys.exit(1)
main()
