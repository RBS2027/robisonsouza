# -*- coding: utf-8 -*-
"""Publica no robisonsouza os artigos do modulo dado, com video, capa, blog, mapa, feed e temas. Uso: publica.py modulo pasta_dos_videos"""
import sys,os,re,json,html,subprocess,shutil,datetime,email.utils
J=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,J); mod=sys.argv[1]; src='/mnt/user-data/outputs/'+sys.argv[2]+'/'; M=__import__(mod); novos=__import__(sys.argv[3]).A if len(sys.argv)>3 else M.A
R='/home/claude/robisonsouza'; P4='/home/claude/papel4/'; hoje=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=3)).date()
from fichas_jov import FV   # video -> (chave papel4, titulo, base, descricao)
os.chdir(R); S='assets/social/videos-2027/'; L='assets/videos/2027/'
T=json.load(open(P4+'tempos.json')) if os.path.exists(P4+'tempos.json') else {}; fj='scripts/manutencao/videos2027_falas.json'; F=json.load(open(fj)); vp='scripts/manutencao/videos2027.py'; v=open(vp,encoding='utf-8').read()
for a in novos.values():
    n=a['video']
    if n in F and os.path.exists(L+n+'.mp4'): continue   # video que ja esta no site: so entra no artigo
    k,ti,ba,de=FV[n]
    for e in ('.mp4','.jpg'): shutil.copy(src+n+e,S+n+e)
    assert os.path.getsize(S+n+'.mp4')<25e6,n
    if not os.path.exists(L+n+'.mp4'):
        subprocess.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',S+n+'.mp4','-vf','scale=720:-2','-c:v','libx264','-preset','medium','-crf','25','-maxrate','1300k','-bufsize','3M','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',L+n+'.mp4'])
        subprocess.check_call(['ffmpeg','-nostdin','-y','-loglevel','error','-i',S+n+'.jpg','-vf','scale=720:-2','-quality','80',L+n+'-capa.webp'])
    F[n]={'dur':T[k]['dur'],'falas':[[x[0],x[2]] for x in T[k]['falas']]}
    if f"'{n}':(" not in v: v=v.replace('V={\n','V={\n'+f"{n!r}:({ti!r},{ba!r},{de!r}),\n",1)
for a in novos.values():
    if f"DIAS['{a['video']}']" not in v and f"'{a['video']}':'" not in v: v=v.replace('DIAS={','DIAS={'+repr(a['video'])+':'+repr(hoje.isoformat())+',',1)
json.dump(F,open(fj,'w'),ensure_ascii=False,indent=0); open(vp,'w',encoding='utf-8').write(v)
subprocess.check_call(['python3',J+'/gera.py',mod]); subprocess.check_call(['python3',J+'/capas.py',mod])
os.chdir('/home/claude'); sys.path.insert(0,R+'/scripts/manutencao'); from videos_site import poe
for s,a in M.A.items(): assert poe('robisonsouza',f'robisonsouza/{s}/index.html',a['video']),s
import videos2027 as V2
sec=V2.secao('robisonsouza'); p=R+'/videos/index.html'; o=open(p,encoding='utf-8').read()
# so os quadros novos, na secao que ja existe
for a in reversed(list(novos.values())):
    n=a['video']
    if n+'.mp4' in o: continue
    fig=re.search(r'<figure(?:(?!</figure>).)*'+re.escape(n)+r'\.mp4.*?</figure>',sec,re.S)[0]; ld=f'<script type="application/ld+json">{json.dumps(V2.ld(n),ensure_ascii=False)}</script>'
    i=o.index('<!-- videos-2027 -->'); j=o.index('<figure',i); o=o[:j]+fig+o[j:]; o=o.replace('<!-- /videos-2027 -->',ld+'<!-- /videos-2027 -->',1)
open(p,'w',encoding='utf-8').write(o)
os.chdir(R); posts=json.load(open('blog/posts.json',encoding='utf-8')); idx=open('blog/index.html',encoding='utf-8').read(); sm=open('sitemap.xml',encoding='utf-8').read(); feed=open('blog/feed.xml',encoding='utf-8').read()
for s,a in reversed(list(novos.items())):
    if any(x['slug']==s for x in posts): continue
    posts.insert(1,{'slug':s,'titulo':a['h1'],'desc':a['desc'],'date':hoje.isoformat()}); u=f'https://robisonsouza.com.br/{s}/'
    idx=re.sub(r'(<div class="grade-servicos"[^>]*>)',lambda m:m[1]+f'<div class="cartao"><p class="migalha">{hoje:%d/%m/%Y}</p><h3><a href="/{s}/" style="text-decoration:none">{html.escape(a["h1"])}</a></h3><p>{html.escape(a["desc"])}</p></div>',idx,count=1)
    if u not in sm: sm=sm.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>{hoje}</lastmod></url></urlset>')
json.dump(posts,open('blog/posts.json','w',encoding='utf-8'),ensure_ascii=False); open('blog/index.html','w',encoding='utf-8').write(idx)
sm=re.sub(r'(<loc>https://[^<]+/videos/</loc><lastmod>)[^<]+',lambda m:m[1]+hoje.isoformat(),sm); open('sitemap.xml','w',encoding='utf-8').write(sm)
for c in ('clusters','temas','redes27'): subprocess.run(['python3',f'scripts/{c}.py'],check=True)
print(subprocess.run('git status --short | wc -l',shell=True,capture_output=True,text=True).stdout)
