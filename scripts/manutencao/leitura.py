#!/usr/bin/env python3
"""Leitura por inteiro de todas as páginas dos 5 sites (ordem do Robison, 28/12/2026). Rodar em /home/claude, com os 5 repositórios lado a lado.
  leitura.py proximos A 20      -> próximos 20 da turma A, B ou C
  leitura.py texto ARQUIVO      -> texto limpo para ler (título, descrição e corpo)
  leitura.py feito A ARQUIVO... -> marca como lido, com a data (só depois de ler por inteiro e corrigir)
  leitura.py situacao           -> quantos lidos e quantos faltam
Cada turma grava só no seu arquivo (leitura_A.txt, B, C), para uma não atropelar a outra. A chave é o endereço (canonical): serve na fila e depois de publicado."""
import re,glob,html,sys,json,os,datetime
AQ=os.path.dirname(os.path.abspath(__file__)); S='robisonsouza perito depoimentoespecial estudopsicossocial assistente'.split()
def chave(h,p):
    m=re.search(r'rel="canonical" href="([^"]+)"',h); return m.group(1) if m else p
def mapa():
    M={}
    for s in S:
        for p in glob.glob(s+'/**/index.html',recursive=True):
            if '/_gerador' in p: continue
            h=open(p,encoding='utf-8').read()
            if 'http-equiv="refresh"' in h.lower(): continue
            M[chave(h,p)]=p
    return M
def lidos(t):
    f=f'{AQ}/leitura_{t}.txt'; return {l.split(' ')[1].strip() for l in open(f)} if os.path.exists(f) else set()
def reservados():
    # páginas entregues aos agentes da conversa principal; a reserva vale até 2 dias
    f=AQ+'/leitura_reserva.txt'
    if not os.path.exists(f): return set()
    lim=str(datetime.date.today()-datetime.timedelta(days=1))
    return {l.split(' ')[1].strip() for l in open(f) if l.split(' ')[0]>=lim}
def main():
    a=sys.argv[1:]; O=json.load(open(AQ+'/leitura_ordem.json'))
    if a[0]=='texto':
        h=open(a[1],encoding='utf-8').read()
        g=lambda r:html.unescape((re.search(r,h,re.S) or [0,''])[1])
        print('TITULO:',g('<title>(.*?)</title>')); print('DESCRICAO:',g(r'name="description" content="(.*?)"')); i=max(h.find('<h1'),0); j=h.find('<!-- rede-2027 -->')
        b=re.sub(r'(?s)<(script|style|nav|footer|header|noscript)\b.*?</\1>','',h[i:j if j>i else len(h)]); b=re.sub(r'<(h[1-6]|p|li|tr|dt|dd|figcaption)\b[^>]*>',r'\n',b); print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>',' ',b))))); return
    M=mapa()
    if a[0]=='proximos':
        L=[k for k in O[a[1]] if k in M and k not in lidos(a[1])]; R=reservados(); print(len([k for k in L if k in R]),'com os agentes'); L=[k for k in L if k not in R]
        for k in L[:int(a[2])]: print(M[k])
        print('faltam na turma',a[1],':',len(L))
    if a[0]=='feito':
        inv={p:k for k,p in M.items()}
        with open(f'{AQ}/leitura_{a[1]}.txt','a') as f:
            for p in a[2:]: f.write(f'{datetime.date.today()} {inv[p]}\n')
    if a[0]=='situacao':
        t=sum(len([k for k in O[x] if k in M]) for x in 'ABC'); l=sum(len(lidos(x)&set(M)) for x in 'ABC'); fora=[M[k] for k in M if not any(k in O[x] for x in 'ABC')]
        print('total',t,'lidos',l,'faltam',t-l,'novos fora da lista',len(fora))
main()
