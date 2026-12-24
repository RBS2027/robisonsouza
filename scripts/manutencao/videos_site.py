#!/usr/bin/env python3
"""Põe nas páginas os vídeos do próprio site feitos para advogados (24/12/2026). Idempotente.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/videos_site.py
Os arquivos ficam em <site>/assets/videos/<nome>.mp4 e <nome>-capa.webp."""
import os,re,glob,json,html,unicodedata
N=lambda s:unicodedata.normalize('NFD',html.unescape(re.sub('<[^>]+>','',s)).lower()).encode('ascii','ignore').decode()
DOM={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
V={
'quem-paga-o-assistente-tecnico':('Quem paga o assistente técnico?','A regra do art. 95 do CPC: cada parte paga o assistente que indicou.',r'quem paga|honorari|gratuidade|custa um|quanto custa'),
'quesito-que-ajuda-o-processo':('Seu quesito ajuda ou atrapalha?','Dois exemplos de quesito e o prazo de 15 dias do art. 465, § 1º, do CPC.',r'quesito'),
'perguntas-no-depoimento-especial':('A pergunta sugeriu a resposta?','O que observar nas perguntas feitas à criança no vídeo do depoimento especial.',r'(depoimento especial|entrevist|protocolo|relato).*(pergunt|relato|suges|sinais|memori|conta|falar|ouvid|vicio|analise|credib)|perguntas? fechada|repeticao de pergunta|falsas memorias'),
'parecer-psicologico-cinco-partes':('O parecer psicológico está completo?','As cinco partes que a Resolução CFP 06/2019 pede no parecer.',r'parecer'),
'laudo-quatro-exigencias-do-cpc':('O laudo cumpre o CPC?','Quatro exigências do art. 473 do CPC para conferir no laudo.',r'\blaudo'),
'assistente-tecnico-em-todo-o-brasil':('Seu processo é em outro estado?','Como o assistente técnico trabalha com processos de todo o território nacional.',r'assistente tecnico')}
FIXAS={'robisonsouza':{'modelo-de-parecer-psicologico':'parecer-psicologico-cinco-partes','exemplo-de-parecer-psicologico':'parecer-psicologico-cinco-partes','quem-paga-honorarios-periciais-cpc':'quem-paga-o-assistente-tecnico','honorarios-do-assistente-tecnico-como-sao-fixados-e-cobrados':'quem-paga-o-assistente-tecnico','laudo-psicologico-para-processo-judicial':'laudo-quatro-exigencias-do-cpc','para-advogados':'assistente-tecnico-em-todo-o-brasil','preciso-de-assistente-tecnico-urgente':'assistente-tecnico-em-todo-o-brasil','preciso-de-assistente-tecnico':'assistente-tecnico-em-todo-o-brasil'}}
def bloco(r,k):
    tit,desc,_=V[k]; b=f'https://{DOM[r]}/assets/videos/{k}'
    ld={'@context':'https://schema.org','@type':'VideoObject','name':tit,'description':desc,'thumbnailUrl':b+'-capa.webp','uploadDate':'2026-12-24T16:00:00-03:00','contentUrl':b+'.mp4','inLanguage':'pt-BR','duration':DUR[k]}
    return ('<!-- video-site --><figure class="video-site" style="margin:1.8rem auto;max-width:320px">'
     f'<video controls preload="none" playsinline width="720" height="1280" poster="/assets/videos/{k}-capa.webp" aria-label="{html.escape(tit)}" style="display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:14px;background:#0c192d"><source src="/assets/videos/{k}.mp4" type="video/mp4"></video>'
     f'<figcaption style="font-size:.9rem;text-align:center;margin-top:.5rem"><strong>{html.escape(tit)}</strong><br>{html.escape(desc)}</figcaption></figure>'
     f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><!-- /video-site -->')
DUR=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'videos_site_duracao.json')))
def poe(r,f,k):
    h=open(f,encoding='utf-8').read(); o=h; h=re.sub(r'<!-- video-site -->.*?<!-- /video-site -->','',h,flags=re.S)
    i=max(h.find('<article'),0) or h.find('<main'); fim=re.search(r'<h2[^>]*id="perguntas-frequentes"|<section class="rede27"|<footer',h[i:]); fim=i+fim.start() if fim else len(h)
    # só títulos que ficam direto no texto do artigo
    H=[m.start() for m in re.finditer(r'(?<=</p>|</ul>)\s*<h2|(?<=</p>)<h2|(?<=</ul>)<h2|(?<=</table>)<h2|(?<=</div>)<h2',h) if i<m.start()<fim] if False else [m.start() for m in re.finditer(r'<h2',h) if i<m.start()<fim]
    H=[p for p in H if re.search(r'(</p>|</ul>|</ol>|</table>|</div>|</figure>|</aside>|-->)\s*$',h[max(0,p-40):p])]
    if len(H)<2: return None
    p=H[min(3,len(H)-1)] if len(H)>3 else H[-1]
    h=h[:p]+bloco(r,k)+h[p:]
    if h!=o: open(f,'w',encoding='utf-8').write(h)
    return True
if __name__=='__main__':
    for r in DOM:
        c={}; ruim=[]
        for f in sorted(glob.glob(f'{r}/_fila/*/index.html')):
            t=N(re.search(r'<h1[^>]*>(.*?)</h1>',open(f,encoding='utf-8').read(),re.S).group(1))
            k=next((k for k,v in V.items() if re.search(v[2],t)),None)
            if r=='estudopsicossocial' and k=='perguntas-no-depoimento-especial': k=None
            if not k and 'video-site' in open(f,encoding='utf-8').read():
                x=open(f,encoding='utf-8').read(); open(f,'w',encoding='utf-8').write(re.sub(r'<!-- video-site -->.*?<!-- /video-site -->','',x,flags=re.S))
            if k:
                if poe(r,f,k): c[k]=c.get(k,0)+1
                else: ruim.append(f)
        P=dict(FIXAS.get(r,{}))
        if r=='robisonsouza': P.update({os.path.basename(d):'assistente-tecnico-em-todo-o-brasil' for d in glob.glob(r+'/assistente-tecnico-em-psicologia-forense-*')})
        n=0
        for s,k in P.items():
            f=f'{r}/{s}/index.html'
            if os.path.exists(f) and poe(r,f,k): n+=1
            else: ruim.append(f)
        print(r,c,'publicadas',n,'sem lugar',ruim[:8])
