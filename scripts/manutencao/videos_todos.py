#!/usr/bin/env python3
"""Vídeo novo do tema em todo artigo dos 5 sites e saída do vídeo antigo do YouTube (ordem do Robison, 28/12/2026, 21h38 e 21h56).
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/videos_todos.py [lista.txt] ; a lista limita as páginas (uma por linha: site/caminho/index.html).
Só artigos (blog/posts.json e _fila). Conta: cada artigo com vídeo novo = 1 publicação de vídeo."""
import re,os,sys,json,glob,collections,zlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from videos_site import R,FORA,FIXAS,DOM,N,poe
G='depoimento-especial-assistente-tecnico'; C='como-a-crianca-e-ouvida'; E='estudo-psicossocial-assistente-tecnico'; L='laudo-o-que-o-cpc-exige'; P='ate-onde-o-perito-vai'
# ordem importa; valem quando nenhuma regra de videos_site.py casa com o título
R2=[(G,r'procedimento(s)? da oitiva|capacitacao do entrevistador|oitiva unica|oitivas? '),
('o-que-protege-a-crianca',r'palavra da crianca|silencio da crianca|crianca testemunha|conselho tutelar|escola|professora|advogado da crianca|violencia (psicologica )?(contra a crianca|infantil)|tempo do processo'),
('o-caminho-do-relato-2',r'crianca|infantil|infantis|relato|memoria|testemunha|retrata|revela|bonecos|minutagem|perguntas sugestivas|entrevista forense|coaching|credibilidade|reconhecimento de pessoas'),
('acusado-pode-ter-assistente',r'falsa(s)? acusac|acusac|acusad|potifar|absolv|absolvicao|inocen|delegacia|corpo de delito|stalking|medida protetiva|crimin|penal|imputab'),
('disputa-de-guarda',r'conviv|visita|filho|genitor|poder familiar|multiparental|paternidade|socioafetiva|avo(s|enga)|coparental|lar de referencia|pernoite|ferias|mae |pai |familia|adocao|acolhimento|abandono afetivo|haia|adolescente'),
('segunda-pericia',r'agravo|carta precatoria|saneamento'),
(P,r'perito|pericia|pericial|laudo|curatela|interdicao|invalidez|dano|sanidade|avaliacao psicol|capacidade'),
('o-caminho-do-relato-2',r'protocolo de entrevista|entrevistador'),
(G,r'psicolog|avaliacao|juridic|forense|assistente|vitimolog')]
VAR={G:[G,'parecer-as-cinco-partes'],C:[C,G,'o-que-protege-a-crianca'],E:[E,L],P:[P,L]}
NAO={'quando-chamar-o-assistente':G}
def tema(r,f,h):
    s=os.path.basename(os.path.dirname(f)); k=FIXAS.get(r,{}).get(s)
    if k: return k
    m=re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S)
    if not m: return None
    t=N(m[1]); fora=FORA.get(r,())
    for k,x in R+R2:
        if k=='da-para-trocar-o-perito' and 'testemunha' in t: continue
        if re.search(x,t) and k not in fora:
            v=[x for x in VAR.get(k,[k]) if x not in fora]; k=v[zlib.crc32(s.encode())%len(v)]
            return NAO.get(k,k)
    return E if r=='estudopsicossocial' else None
def fim(f,k):
    # artigo curto, com menos de dois títulos: o vídeo entra no fim do texto, antes do bloco dos outros artigos
    from videos_site import bloco
    h=open(f,encoding='utf-8').read(); m=re.search(r'<h2[^>]*id="perguntas-frequentes"|<!-- rede-2027 -->|<section class="rede27"',h)
    if not m: return None
    open(f,'w',encoding='utf-8').write(h[:m.start()]+bloco('',k)+h[m.start():]); return True
SEM=('cvv-188','sofrimento-grave','suicidio')  # tema de crise: sem vídeo de serviço
def paginas(r):
    a=[f'{r}/_fila/{os.path.basename(os.path.dirname(f))}/index.html' for f in glob.glob(f'{r}/_fila/*/index.html')]
    for p in json.load(open(f'{r}/blog/posts.json',encoding='utf-8')):
        for f in (f"{r}/{p['slug']}/index.html",f"{r}/blog/{p['slug']}/index.html"):
            if os.path.exists(f): a.append(f); break
    return sorted(set(a))
def servico(r):
    # páginas de serviço, cidade e institucionais que ainda mostram o vídeo antigo do YouTube
    return sorted(f for f in glob.glob(f'{r}/**/index.html',recursive=True) if '/_' not in f and tira(open(f,encoding='utf-8').read())[1])
def tira(h):
    return re.subn(r'<div style="max-width:\d+px;margin:0 auto 1\.4rem"><iframe src="https://www\.youtube-nocookie\.com/embed/[^>]*></iframe>.*?</div>','',h,flags=re.S)
if __name__=='__main__':
    so=set(open(sys.argv[1]).read().split()) if len(sys.argv)>1 else None; mud=[]
    for r in DOM:
        c=collections.Counter(); sem=[]; ruim=[]; saiu=0
        art=paginas(r); srv=[f for f in servico(r) if f not in set(art)]
        for f in art+srv:
            if so is not None and f not in so: continue
            h=o=open(f,encoding='utf-8').read()
            if '<!-- video-site -->' not in h:
                k=None if any(x in f for x in SEM) else (tema(r,f,h) or (G if f in srv else None))
                if '/videos/' in f: k=None
                if not k: sem.append(f)
                elif poe(r,f,k) or fim(f,k): c[k]+=1
                else: ruim.append(f)
            h=open(f,encoding='utf-8').read(); h2,n=tira(h); saiu+=n
            if n: open(f,'w',encoding='utf-8').write(h2)
            if h2!=o: mud.append(f)
        print(r,'postos',sum(c.values()),dict(c),'\n  antigos tirados',saiu,'sem tema',len(sem),sem[:12],'sem lugar',len(ruim),ruim[:12])
    open('/tmp/videos_todos.txt','w').write('\n'.join(mud)); print('mudaram',len(mud))
