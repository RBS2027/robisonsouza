"""31/12/2026: dois videos novos (acusado, estudo desfavoravel) nas paginas do tema e em /videos/. Nao repete."""
import re,os,json,html,subprocess,shutil
B='/mnt/user-data/outputs/Videos-Advogados/'; S='robisonsouza/assets/social/videos-2027/'; L='robisonsouza/assets/videos/2027/'; H='https://robisonsouza.com.br/assets/videos/2027/'
T=json.load(open('papel4/tempos.json')); e=html.escape
V={'acusado-de-abuso-o-que-fazer-primeiro':('acusadofazer','Foi acusado de abuso e nega? O que fazer primeiro','ECA, art. 17; Lei 13.431/2017, arts. 11 e 12; CPP, art. 159, § 3º','Advogado no mesmo dia, nenhum contato, provas guardadas, nada nas redes e preparo do depoimento especial.'),
'estudo-psicossocial-desfavoravel-da-para-contestar':('estudoruim','Estudo psicossocial desfavorável? Ainda dá para contestar','CPC, arts. 473, 477, 479 e 480','O prazo de 15 dias, as três perguntas ao documento e os pedidos de esclarecimento e de nova perícia.')}
P={'acusado-de-abuso-o-que-fazer-primeiro':['robisonsouza/acusado-injustamente','robisonsouza/fui-falsamente-acusado-como-a-assistencia-tecnica-ajuda','robisonsouza/assistente-tecnico-em-falsas-acusacoes'],
'estudo-psicossocial-desfavoravel-da-para-contestar':['robisonsouza/impugnacao-do-estudo-psicossocial-diferencas-da-contestacao-de-laudo-comum','robisonsouza/estudo-psicossocial-o-que-revela-e-como-usar','robisonsouza/assistente-tecnico-em-estudo-psicossocial','estudopsicossocial/laudo-psicossocial-desfavoravel']}
ST='display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:14px;background:#0c192d'
fal=json.load(open('robisonsouza/scripts/manutencao/videos2027_falas.json'))
for n,(k,t,b,d) in V.items():
    shutil.copy(B+n+'.mp4',S); shutil.copy(B+n+'.jpg',S)
    if not os.path.exists(L+n+'.mp4'):
        subprocess.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',B+n+'.mp4','-vf','scale=720:-2','-c:v','libx264','-preset','medium','-crf','25','-maxrate','1500k','-bufsize','3M','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',L+n+'.mp4'])
        subprocess.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',B+n+'.jpg','-vf','scale=720:-2','-quality','80',L+n+'-capa.webp'])
    fal[n]={'dur':T[k]['dur'],'falas':[[a,x] for a,_,x in T[k]['falas']]}
    ld='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'VideoObject','name':t,'description':d,'thumbnailUrl':H+n+'-capa.webp','uploadDate':'2026-12-31T15:00:00-03:00','contentUrl':H+n+'.mp4','inLanguage':'pt-BR','duration':'PT%dS'%round(T[k]['dur']),'transcript':' '.join(x for _,_,x in T[k]['falas'])},ensure_ascii=False)+'</script>'
    vd=f'<video controls preload="none" playsinline width="720" height="1280" poster="{H}{n}-capa.webp" aria-label="{e(t)}" style="{ST}"><source src="{H}{n}.mp4" type="video/mp4"></video>'
    bl=f'<!-- video-adv --><figure class="video-site" style="margin:1.8rem auto;max-width:320px">{vd}<figcaption style="font-size:.9rem;text-align:center;margin-top:.5rem"><strong>{e(t)}</strong><br>{e(d)}<br><span style="opacity:.75">{e(b)} · narração de IA</span></figcaption></figure>{ld}<!-- /video-adv -->'
    for p in P[n]:
        f=p+'/index.html'; h=open(f).read()
        if n+'.mp4' in h: print('ja',p); continue
        a=h.find('</aside>',h.find('rbs-meio-2026">')) if 'class="rbs-meio-2026"' in h else -1
        v=h.find('<!-- video-site -->'); i=h.find('<h2',(a if a>0 else h.find('<h1')))
        if a>0 and h[i-60:i].find('/video-site')>=0: i=h.find('<h2',i+5)
        assert i>0,p; open(f,'w').write(h[:i]+bl+h[i:]); print(p,'antes de',re.sub('<[^>]+>','',h[i:i+140])[:60])
    f='robisonsouza/videos/index.html'; h=open(f).read()
    if n+'.mp4' not in h:
        i=h.find('<figure style="margin:0">'); g=f'<figure style="margin:0">{vd}<figcaption style="font-size:.9rem;margin-top:.5rem;line-height:1.35"><strong>{e(t)}</strong><br><span style="opacity:.8">{e(b)}</span></figcaption></figure>'
        h=h[:i]+g+h[i:]; j=h.find('<!-- /videos-2027 -->'); h=h[:j]+ld+h[j:]; open(f,'w').write(h)
    m='robisonsouza/scripts/manutencao/videos2027.py'; s=open(m).read()
    if n not in s: s=s.replace("V={\n",f"V={{\n{n!r}:({t!r},{b!r},{d!r}),\n",1).replace("DIAS={",f"DIAS={{{n!r}:'2026-12-31',",1); open(m,'w').write(s)
json.dump(fal,open('robisonsouza/scripts/manutencao/videos2027_falas.json','w'),ensure_ascii=False)
