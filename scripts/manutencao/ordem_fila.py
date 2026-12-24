#!/usr/bin/env python3
"""Reordena a _fila: primeiro o que advogados e famílias mais procuram (perguntas práticas), por último os temas de nicho.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/ordem_fila.py  (24/12/2026)"""
import os,re,json,unicodedata,sys
N=lambda s:unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()
MAIS=[('quem paga|gratuidade|quanto tempo|quantas entrevistas|quantos assistentes|quanto custa',9),('contestar|15 dias|refeito|nova pericia|segundo estudo|inconclusivo|nao respondeu|quesito',8),
 (r'\bposso\b|\bpode\b|obrigado|precisa de assistente|faltei|devo\b|vale como prova|valido|online por videochamada',7),('falsa|falsas|falsas memorias|retratacao|revelacao tardia|credibilidade|perguntas fechadas|repeticao de perguntas|prova unica|sinais de preparacao',7),
 ('meu filho|crianca vai|como explicar|quem tem acesso|quem pode assistir|quanto dura|ouvida duas vezes|nao quis falar',6),('prazo|audiencia|sentenca|apelacao|revisao criminal|transitada',5),('alienacao|guarda compartilhada|modificacao de guarda|testemunha|escola|cras|creas|parecer',4),('assistente tecnico|laudo|estudo psicossocial|depoimento especial',1)]
MENOS=[('autocitacao|terminologia|citacao incorreta|data retroativa|jargao|excesso de linguagem|legado|parente jovem|suprimento|emancipacao|tutela|instrumento nao validado|registro de recusa|previdenciaria|integracao do laudo|comparacao indevida|confusao de identidade|luto|litigancia',-9)]
for r in ['robisonsouza','perito','depoimentoespecial','estudopsicossocial','assistente']:
    fd=f'{r}/_fila'; L=[]
    for d in sorted(os.listdir(fd)):
        m=f'{fd}/{d}/meta.json'
        if not os.path.exists(m): continue
        j=json.load(open(m,encoding='utf-8')); t=N(j['h1']); s=sum(p for k,p in MAIS+MENOS if re.search(k,t)); L.append([-s,d,j['slug'],j['h1']])
    L.sort(key=lambda x:(x[0],x[1]))
    # não deixa o mesmo assunto sair em dias seguidos
    chave=lambda x:next((k for k in ('quesito','alienacao','irmao','testemunha','prazo','laudo','assistente tecnico','perito','crianca') if k in N(x[3])),x[2])
    out=[]
    while L:
        i=next((i for i,x in enumerate(L[:12]) if not out or chave(x)!=chave(out[-1])),0); out.append(L.pop(i))
    for i,x in enumerate(out): os.rename(f'{fd}/{x[1]}',f'{fd}/tmp{i}')
    for i,x in enumerate(out): os.rename(f'{fd}/tmp{i}',f'{fd}/{i+1:03d}-{x[2][:70].rstrip("-")}')
    print('##',r,len(out)); print('\n'.join(f'{-x[0]:>3} {x[3]}' for x in out[:9]+out[-4:]))
