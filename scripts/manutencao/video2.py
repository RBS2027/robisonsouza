# segundo vídeo, de assunto complementar, no fim do artigo (31/12/2026). Marca <!-- video-2 -->. Idempotente.
import re,glob,os,sys,json,collections
sys.path.insert(0,'/home/claude/robisonsouza/scripts/manutencao')
from videos_site import bloco,N,FORA
D='depoimento-especial-assistente-tecnico';C='como-a-crianca-e-ouvida';E='estudo-psicossocial-assistente-tecnico';X='estudo-psicossocial-desfavoravel-da-para-contestar'
M={D:C,C:D,'o-caminho-do-relato-2':C,'o-que-protege-a-crianca':'escuta-e-depoimento-especial','escuta-e-depoimento-especial':C,'depoimento-especial-antecipado':'a-crianca-ouvida-de-novo','a-crianca-ouvida-de-novo':'depoimento-especial-antecipado',
E:X,'pericia-marcada-a-historia-da-doutora-helena':E,'disputa-de-guarda':E,'laudo-na-alienacao-parental':'disputa-de-guarda','saiu-o-laudo-e-agora':'segunda-pericia','segunda-pericia':'saiu-o-laudo-e-agora',
'laudo-o-que-o-cpc-exige':'saiu-o-laudo-e-agora','ate-onde-o-perito-vai':'laudo-o-que-o-cpc-exige','parecer-as-cinco-partes':'saiu-o-laudo-e-agora','o-seu-quesito-ajuda':'perito-nomeado-e-agora','perito-nomeado-e-agora':'o-seu-quesito-ajuda',
'acusado-pode-ter-assistente':'questionar-a-pericia-criminal','revisao-criminal-assistente-tecnico':'quando-cabe-revisao-criminal','questionar-a-pericia-criminal':'quem-faz-a-pericia-criminal','quem-faz-a-pericia-criminal':'questionar-a-pericia-criminal',
'da-para-trocar-o-perito':'perito-pode-recusar','perito-pode-recusar':'da-para-trocar-o-perito','quem-paga-o-assistente-2':'perito-nomeado-e-agora'}
SEM=re.compile(r'suicid|cvv|luto|sofrimento grave|morte|vergonha|terapia|jovem|jovens|adolescente em conflito|historia da psicologia|concurso|carreira|salario|quanto ganha|o que faz um|cadastro')
FIMRE=r'<h2[^>]*id="perguntas-frequentes"|<h2[^>]*>\s*(?:Perguntas frequentes|FAQ)|<!-- rede-2027 -->|<section class="rede27"'
def lista():
    L=[]
    for r in ['robisonsouza','perito','depoimentoespecial','estudopsicossocial','assistente']:
        for f in sorted(glob.glob(r+'/*/index.html')+glob.glob(r+'/blog/*/index.html')):
            h=open(f,encoding='utf-8').read()
            if 'video-2 -->' in h or 'video-adv -->' in h or 'tema:jovens' in h or 'noindex' in h[:6000] or 'http-equiv="refresh"' in h: continue
            m=re.search(r'<!-- video-site -->.*?/2027/([a-z0-9-]+)\.mp4.*?<!-- /video-site -->',h,re.S)
            if not m or not re.search(r'"@type"\s*:\s*"(Article|BlogPosting)"',h): continue
            t=N(re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S)[1])
            if SEM.search(t) or SEM.search(f): continue
            k=M.get(m[1])
            if m[1] in('acusado-pode-ter-assistente',D) and re.search(r'acusac|acusad',t) and not re.search(r'escola|professor|trabalho|clube|igreja|servidor',t): k='acusado-de-abuso-o-que-fazer-primeiro'
            if m[1]==D and k==C and not re.search(r'depoimento|crianca|escuta|relato|oitiva|entrevista|infantil',t): k='perito-nomeado-e-agora'
            if not k or k==m[1] or k in FORA.get(r,()): continue
            q=re.search(FIMRE,h[m.end():])
            if not q: continue
            p=m.end()+q.start()
            if len(re.sub('<[^>]+>','',h[m.end():p]))<900: continue   # longe do primeiro vídeo
            L.append((r,f,m[1],k,p,t))
    return L
if __name__=='__main__':
    alvo=int(sys.argv[1]); L=lista(); print('possíveis',len(L),collections.Counter(x[0] for x in L))
    pr=lambda x:(0 if re.search(r'depoimento especial|psicossocial|revisao criminal|acusac|acusad|laudo|quesito|parecer|assistente tecnico|alienacao',x[5]) else 1)
    B={r:sorted([x for x in L if x[0]==r],key=pr) for r in {x[0] for x in L}}
    tot=len(L); S=[]
    for r,v in B.items(): S+=v[:round(alvo*len(v)/tot+.49)]
    S=S[:alvo]
    print(len(S),collections.Counter(x[0] for x in S),collections.Counter((x[2],x[3]) for x in S).most_common(40)); print('fora do tema principal',sum(pr(x) for x in S))
    json.dump([x[1] for x in S],open('/home/claude/video2_lista.json','w'))
    if '--faz' in sys.argv:
        for r,f,a,k,p,t in S:
            h=open(f,encoding='utf-8').read(); b=bloco(r,k).replace('video-site -->','video-2 -->')
            open(f,'w',encoding='utf-8').write(h[:p]+b+h[p:])
