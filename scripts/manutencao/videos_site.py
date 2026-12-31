#!/usr/bin/env python3
"""Põe nas páginas os vídeos do próprio site feitos para advogados (24/12/2026; formato novo em 27/12/2026). Idempotente.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/videos_site.py
Os arquivos ficam em robisonsouza/assets/videos/2027/ (ver videos2027.py)."""
import os,re,glob,json,html,unicodedata,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
N=lambda s:unicodedata.normalize('NFD',html.unescape(re.sub('<[^>]+>','',s)).lower()).encode('ascii','ignore').decode()
DOM={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
from videos2027 import V as V27,H as H27,F as F27,ld as ld27
# ordem importa: o primeiro que casar com o título fica (27/12/2026: só vídeos do formato novo)
R=[('da-para-trocar-o-perito',r'impedimento|suspeicao|(trocar|substitui).*perito'),
('perito-pode-recusar',r'nomea.*perito|perito.*nomea|escusa'),
('questionar-a-pericia-criminal',r'(contest|contra.?laudo|questiona|quesito).*(pericia|processo|laudo|pericial) criminal|laudo pericial criminal'),
('quem-faz-a-pericia-criminal',r'pericia (criminal|forense)|perito (oficial|criminal)'),
('perito-nomeado-e-agora',r'indica.*assistente tecnico'),
('segunda-pericia',r'segunda pericia|nova pericia'),
('assistente-acompanha-a-pericia',r'acompanha.*pericia'),
('a-crianca-ouvida-de-novo',r'nova oitiva|ouvida de novo|revitimiza|(repeti|segundo).*(oitiva|depoimento especial)'),
('depoimento-especial-antecipado',r'antecipa(da|cao|do).*(prova|depoimento)|(prova|depoimento).*antecipa(da|cao|do)'),
('escuta-e-depoimento-especial',r'escuta especializada'),
('perito-nomeado-e-agora',r'(quando|prazo).*assistente tecnico'),
('revisao-criminal-assistente-tecnico',r'revisao criminal|condenad|trans[iu]t'),
('laudo-na-alienacao-parental',r'alienacao parental|alienad'),
('disputa-de-guarda',r'\bguarda\b'),
('saiu-o-laudo-e-agora',r'(contest|impugn|prazo).*laudo|laudo.*(contest|impugn|desfavoravel)'),
('quem-paga-o-assistente-2',r'quem paga|honorari|gratuidade|custa um|quanto custa'),
('o-seu-quesito-ajuda',r'quesito'),
('parecer-as-cinco-partes',r'parecer'),
('laudo-o-que-o-cpc-exige',r'laudo.*(cpc|exig|completo|prazo|atras|inconclus|nova pericia)'),
('ate-onde-o-perito-vai',r'\blaudo|limites do perito'),
('o-caminho-do-relato-2',r'(depoimento especial|entrevist|protocolo|relato).*(pergunt|relato|suges|sinais|memori|conta|falar|vicio|analise|credib)|repeticao de pergunta|falsas memorias'),
('como-a-crianca-e-ouvida',r'depoimento especial|escuta especializada'),
('estudo-psicossocial-assistente-tecnico',r'estudo (psicossocial|social)'),
('acusado-pode-ter-assistente',r'acusad|criminal|inquerito|tribunal do juri'),
('depoimento-especial-assistente-tecnico',r'assistente tecnico')]
FORA={'estudopsicossocial':{'questionar-a-pericia-criminal','quem-faz-a-pericia-criminal','o-caminho-do-relato-2','como-a-crianca-e-ouvida','acusado-pode-ter-assistente','revisao-criminal-assistente-tecnico','depoimento-especial-assistente-tecnico'}}
FIXAS={'robisonsouza':{'estudo-psicossocial-em-disputa-de-guarda-como-se-preparar':'pericia-marcada-a-historia-da-doutora-helena','modelo-de-parecer-psicologico':'parecer-as-cinco-partes','exemplo-de-parecer-psicologico':'parecer-as-cinco-partes','quem-paga-honorarios-periciais-cpc':'quem-paga-o-assistente-2','honorarios-do-assistente-tecnico-como-sao-fixados-e-cobrados':'quem-paga-o-assistente-2','laudo-psicologico-para-processo-judicial':'laudo-o-que-o-cpc-exige','para-advogados':'depoimento-especial-assistente-tecnico','preciso-de-assistente-tecnico-urgente':'depoimento-especial-assistente-tecnico','preciso-de-assistente-tecnico':'estudo-psicossocial-assistente-tecnico','lista-de-conferencia-laudo-e-depoimento-especial':'laudo-o-que-o-cpc-exige','assistente-tecnico-em-depoimento-especial':'depoimento-especial-assistente-tecnico','assistente-tecnico-em-estudo-psicossocial':'estudo-psicossocial-assistente-tecnico','parecer-psicologico-para-revisao-criminal':'revisao-criminal-assistente-tecnico','assistente-tecnico-em-alienacao-parental-e-violencias':'laudo-na-alienacao-parental','quesitos-para-assistente-tecnico-psicologico':'o-seu-quesito-ajuda','como-contestar-um-laudo-psicologico-judicial':'ate-onde-o-perito-vai','assistente-tecnico-criminal':'acusado-pode-ter-assistente','assistente-tecnico-em-falsas-acusacoes':'o-caminho-do-relato-2'},
'perito':{'o-dever-de-fundamentacao-cientifica-do-laudo-pericial':'ate-onde-o-perito-vai','erros-metodologicos-que-invalidam-o-laudo-psicologico':'laudo-o-que-o-cpc-exige','parecer-para-revisao-criminal':'revisao-criminal-assistente-tecnico','modelo-de-parecer-psicologico':'parecer-as-cinco-partes'},
'depoimentoespecial':{'o-que-e-depoimento-especial':'como-a-crianca-e-ouvida','assistente-tecnico':'depoimento-especial-assistente-tecnico','analise-de-entrevista-forense':'o-caminho-do-relato-2','quanto-custa-assistente-tecnico':'quem-paga-o-assistente-2','escuta-especializada':'escuta-e-depoimento-especial'},
'estudopsicossocial':{'o-que-e-estudo-social-no-processo-de-guarda':'pericia-marcada-a-historia-da-doutora-helena','o-que-e-estudo-psicossocial':'estudo-psicossocial-assistente-tecnico','assistente-tecnico-estudo-psicossocial':'estudo-psicossocial-assistente-tecnico','laudo-psicossocial-desfavoravel':'saiu-o-laudo-e-agora','guarda-no-estudo-psicossocial':'disputa-de-guarda','quais-perguntas-sao-feitas-no-estudo-psicossocial':'o-seu-quesito-ajuda'},
'assistente':{'honorarios':'quem-paga-o-assistente-2','nova-pericia-psicologica':'segunda-pericia','impedimento-e-suspeicao-do-perito':'da-para-trocar-o-perito','assistente-tecnico-pode-acompanhar-a-pericia':'assistente-acompanha-a-pericia','prazos-do-assistente-tecnico':'perito-nomeado-e-agora','como-indicar-assistente-tecnico':'assistente-precisa-ser-neutro','laudo-psicologico-desfavoravel-o-que-fazer':'saiu-o-laudo-e-agora','parecer-do-assistente-tecnico':'parecer-as-cinco-partes','quesitos-do-assistente-tecnico':'o-seu-quesito-ajuda','criminal':'acusado-pode-ter-assistente','assistente-tecnico-na-revisao-criminal':'revisao-criminal-assistente-tecnico','assistente-tecnico-na-alienacao-parental':'laudo-na-alienacao-parental','assistente-tecnico-no-depoimento-especial':'depoimento-especial-assistente-tecnico','assistente-tecnico-no-estudo-psicossocial':'estudo-psicossocial-assistente-tecnico',}}
def bloco(r,k):
    tit,base,desc=V27[k]; b=H27+k
    return ('<!-- video-site --><figure class="video-site" style="margin:1.8rem auto;max-width:320px">'
     f'<video controls preload="none" playsinline width="720" height="1280" poster="{b}-capa.webp" aria-label="{html.escape(tit)}" style="display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:14px;background:#0c192d"><source src="{b}.mp4" type="video/mp4"></video>'
     f'<figcaption style="font-size:.9rem;text-align:center;margin-top:.5rem"><strong>{html.escape(tit)}</strong><br>{html.escape(desc)}<br><span style="opacity:.75">{html.escape(base)} · narração de IA</span></figcaption></figure>'
     f'<script type="application/ld+json">{json.dumps(ld27(k),ensure_ascii=False)}</script><!-- /video-site -->')
FIXAS.setdefault('estudopsicossocial',{}).update({'quanto-tempo-leva-o-estudo-psicossocial':'estudo-psicossocial-assistente-tecnico'})
FIXAS.setdefault('assistente',{}).update({'cliente-faltou-a-pericia-psicologica-o-que-pode-acontecer-e-o-que-requerer': 'pericia-sem-aviso', 'prontuario-psicologico-no-processo-quem-pode-pedir-e-como-o-advogado-requer': 'ate-onde-o-perito-vai', 'laudo-psicologico-juntado-na-vespera-da-audiencia-os-20-dias-do-cpc-e-o-que-requerer': 'saiu-o-laudo-e-agora', 'folhas-de-resposta-dos-testes-psicologicos-como-pedir-acesso-sem-quebrar-o-sigilo': 'laudo-o-que-o-cpc-exige', 'inteligencia-artificial-em-laudo-psicologico-o-que-o-advogado-confere-e-pergunta': 'laudo-o-que-o-cpc-exige', 'falsa-pericia-quando-o-laudo-errado-e-crime-e-quando-e-so-um-laudo-ruim': 'ate-onde-o-perito-vai', 'primeira-reuniao-com-o-cliente-o-que-perguntar-quando-o-processo-tera-prova-psicologica': 'perito-nomeado-e-agora', 'negocio-juridico-processual-na-pericia-psicologica-o-que-as-partes-podem-combinar': 'assistente-acompanha-a-pericia', 'processo-em-segredo-de-justica-como-o-assistente-tecnico-tem-acesso-aos-autos': 'depoimento-especial-assistente-tecnico', 'cliente-disse-uma-coisa-a-perita-e-outra-ao-juiz-como-tratar-versoes-diferentes': 'o-seu-quesito-ajuda', 'processo-de-familia-parado-a-espera-do-criminal-ate-quando-pode-ficar-suspenso': 'disputa-de-guarda'})  # artigos de 29/12/2026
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
    if '--tudo' not in sys.argv: sys.exit('NAO RODAR INTEIRO: desfaz escolhas feitas depois. Usar poe(site, arquivo, video) so nas paginas novas.')
    for r in DOM:
        c={}; ruim=[]; fix=dict(FIXAS.get(r,{}))
        if r=='robisonsouza': fix.update({os.path.basename(d):'depoimento-especial-assistente-tecnico' for d in glob.glob(r+'/assistente-tecnico-em-psicologia-forense-*')})
        alvo=[(f,None) for f in sorted(glob.glob(f'{r}/_fila/*/index.html'))]
        alvo+=[(f,None) for f in sorted(glob.glob(f'{r}/*/index.html')+glob.glob(f'{r}/blog/*/index.html')) if 'video-site -->' in open(f,encoding='utf-8').read() and os.path.basename(os.path.dirname(f)) not in fix]
        alvo+=[(f'{r}/{s}/index.html',k) for s,k in fix.items() if os.path.exists(f'{r}/{s}/index.html')]
        for f,k in alvo:
            x=open(f,encoding='utf-8').read(); t=N(re.search(r'<h1[^>]*>(.*?)</h1>',x,re.S).group(1))
            k=k or next((k for k,v in R if re.search(v,t) and k not in FORA.get(r,())),None)
            if not k:
                if 'video-site -->' in x: open(f,'w',encoding='utf-8').write(re.sub(r'<!-- video-site -->.*?<!-- /video-site -->','',x,flags=re.S))
                continue
            if poe(r,f,k): c[k]=c.get(k,0)+1
            else: ruim.append(f)
        print(r,c,'sem lugar',ruim)
