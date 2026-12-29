#!/usr/bin/env python3
"""Iguala o resumo dos cartões (blog, temas, feed e posts.json) à descrição atual de cada página. Rodar na auditoria, na pasta dos cinco repositórios, depois de mudar descrições.
Uso: python3 robisonsouza/scripts/manutencao/cartoes.py"""
import json,re,html,os,glob
E=lambda s:html.escape(s,quote=False)
for r in ['robisonsouza','perito','depoimentoespecial','estudopsicossocial','assistente']:
    D={}
    for f in glob.glob(r+'/*/index.html')+glob.glob(r+'/blog/*/index.html'):
        m=re.search(r'<meta name="description" content="([^"]*)"',open(f,encoding='utf-8').read())
        if m and not m[1].rstrip().endswith(('…','...')): D[f[len(r):-10]]=html.unescape(m[1])
    p=r+'/blog/posts.json'; o=open(p,encoding='utf-8').read(); P=json.loads(o); n=0
    for x in P:
        d=D.get(f"/blog/{x['slug']}/") or D.get(f"/{x['slug']}/")
        if d and d!=x['desc']: x['desc']=d; n+=1
    ind=None if '\n' not in o.strip() else (len(re.search(r'\n( +)',o)[1]) if re.search(r'\n( +)',o) else 0)
    if n: open(p,'w',encoding='utf-8').write(json.dumps(P,ensure_ascii=False,indent=ind)+('\n' if o.endswith('\n') else ''))
    c=0
    for f in [r+'/blog/index.html']+glob.glob(r+'/temas/**/index.html',recursive=True):
        if not os.path.exists(f): continue
        h=open(f,encoding='utf-8').read()
        def t(m):
            global c
            d=D.get(m[2]); 
            if not d or html.unescape(m[4])==d: return m[0]
            c+=1; return m[1]+m[2]+m[3]+E(d)+m[5]
        h2=re.sub(r'(<h[23][^>]*><a href=")(/[^"#?]*/)("[^>]*>(?:(?!</a>).)*</a></h[23]>\s*<p>)((?:(?!</p>|<a ).)*)(</p>)',t,h,flags=re.S)
        if h2!=h: open(f,'w',encoding='utf-8').write(h2)
    f=r+'/blog/feed.xml'; h=open(f,encoding='utf-8').read()
    def g(m):
        d=D.get(m[2]); return m[1]+m[2]+m[3]+(E(d) if d else m[4])+m[5]
    h2=re.sub(r'(<item>(?:(?!</item>).)*?<link>https://[^/<]*)(/[^<]*/)(</link>(?:(?!</item>).)*?<description>)([^<]*)(</description>)',g,h,flags=re.S)
    if h2!=h: open(f,'w',encoding='utf-8').write(h2)
    print(r,'posts.json',n,'cartões',c,'feed','mudou' if h2!=h else 'igual')
