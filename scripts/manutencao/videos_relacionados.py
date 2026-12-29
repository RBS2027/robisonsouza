#!/usr/bin/env python3
"""Quadro "Vídeos curtos relacionados" com os vídeos do padrão novo, no lugar das capas antigas (ordem do Robison, 28/12/2026). Idempotente.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/videos_relacionados.py"""
import re,os,sys,glob,zlib,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from videos2027 import V,H,LISTA,HIST,DOM
from videos_site import bloco
from videos_todos import NAO
G=[['depoimento-especial-assistente-tecnico','como-a-crianca-e-ouvida','o-caminho-do-relato-2','o-que-protege-a-crianca','escuta-e-depoimento-especial','a-crianca-ouvida-de-novo','depoimento-especial-antecipado'],
['estudo-psicossocial-assistente-tecnico','disputa-de-guarda','laudo-na-alienacao-parental','o-seu-quesito-ajuda','pericia-sem-aviso','saiu-o-laudo-e-agora','segunda-pericia'],
['laudo-o-que-o-cpc-exige','ate-onde-o-perito-vai','perito-nomeado-e-agora','da-para-trocar-o-perito','perito-pode-recusar','assistente-acompanha-a-pericia','segunda-pericia','saiu-o-laudo-e-agora','o-seu-quesito-ajuda'],
['revisao-criminal-assistente-tecnico','quando-cabe-revisao-criminal','questionar-a-pericia-criminal','quem-faz-a-pericia-criminal','acusado-pode-ter-assistente','o-caminho-do-relato-2'],
['parecer-as-cinco-partes','assistente-precisa-ser-neutro','quem-paga-o-assistente-2','assistente-acompanha-a-pericia','laudo-o-que-o-cpc-exige','saiu-o-laudo-e-agora']]
ART={k:'https://'+DOM[s]+u for s in HIST for k,u in HIST[s].items()}
def ancoras(r):
    f=r+'/videos/index.html'; h=o=open(f,encoding='utf-8').read(); tem=set()
    for k in V:
        i=h.find(H+k+'-capa.webp" aria-label'); 
        if i<0: continue
        j=h.rfind('<figure',0,i); q=h[j:h.find('>',j)]
        if 'id="' not in q: h=h[:j]+f'<figure id="video-{k}"'+h[j+7:]
        tem.add(k)
    if h!=o: open(f,'w',encoding='utf-8').write(h)
    return tem
def quadro(r,f,h,tem):
    m=re.search(r'<!-- video-site -->.*?2027/([a-z0-9-]+)-capa\.webp',h,re.S); a=m[1] if m else None
    g=next((x for x in G if a in x),G[4 if r=='assistente' else 1 if r=='estudopsicossocial' else 0 if r=='depoimentoespecial' else 2])
    c=[k for k in g if k!=a and k in tem and k not in NAO]; c+=[k for k in tem if k not in c and k!=a and k not in NAO][:3] if len(c)<3 else []
    z=zlib.crc32(f.encode())%len(c); c=(c+c)[z:z+3]
    x=''
    for k in c:
        t,b,d=V[k]; u=ART.get(k,'/videos/#video-'+k); u=u.replace('https://'+DOM[r],'')
        x+=(f'<div style="flex:0 0 150px;max-width:150px;text-align:center"><a href="/videos/#video-{k}"><img src="{H}{k}-capa.webp" alt="Capa do vídeo: {html.escape(t)}" width="150" height="267" loading="lazy" style="border-radius:12px;display:block;margin:0 auto .4rem"></a>'
        f'<a href="{u}" style="font-size:.88rem;line-height:1.25;display:block">{html.escape(t)}</a><span style="font-size:.78rem;opacity:.75">{html.escape(b)}</span></div>')
    return ('<aside class="videos-tema" style="margin:1.8rem 0;padding:1.1rem 1.2rem;border:1px solid rgba(176,141,87,.45);border-radius:14px"><p style="margin:0 0 .8rem"><strong>Vídeos curtos relacionados</strong></p><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center">'
     +x+'</div><p style="margin:.8rem 0 0;font-size:.9rem"><a href="/videos/">Ver todos os vídeos</a>.</p></aside>')
if __name__=='__main__':
    for r in DOM:
        tem=ancoras(r); n=ld=0
        for f in sorted(glob.glob(r+'/**/index.html',recursive=True)):
            if '/videos/' in f or '/web-stories/' in f: continue
            h=o=open(f,encoding='utf-8').read()
            for tag in ('videos-tema-rel','videos-amarra'):
                h,q=re.subn(r'(<!--'+tag+r'-->)<aside class="videos-tema".*?</aside>',lambda m:m[1]+quadro(r,f,h,tem),h,flags=re.S); n+=q
            corpo=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S); fr=set(re.findall(r'<iframe[^>]*embed/([\w-]{11})',corpo))
            def s(m):
                global X
                ids=set(re.findall(r'embed/([\w-]{11})',m[1])); return m[0] if 'VideoObject' not in m[1] or 'Article' in m[1] or not ids or ids&fr else ''
            h2=re.sub(r'(?:<!--video-ld-->)?<script type="application/ld\+json">(.*?)</script>\n?',s,h,flags=re.S); ld+=h2!=h
            if h2!=o: open(f,'w',encoding='utf-8').write(h2)
        print(r,'vídeos na página',len(tem),'quadros',n,'dados antigos tirados',ld)
