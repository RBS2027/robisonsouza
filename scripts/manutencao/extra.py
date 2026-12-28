"""Auditoria diaria, itens extras: paginas sem link interno, imagens, og:image, WhatsApp, video, titulos parecidos no mesmo site, links externos (/tmp/ext.json). Rodar em /home/claude."""
import re,os,glob,collections,difflib,json,html
S={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
ext=collections.Counter()
for r,dom in S.items():
    P={}
    for f in glob.glob(r+'/**/index.html',recursive=True):
        if '/_' in f or '/scripts/' in f: continue
        s=open(f,errors='ignore').read()
        if 'http-equiv="refresh"' in s.lower() : continue
        P['/'+f[len(r)+1:-10]]=s
    n=len(P); idx={k:v for k,v in P.items() if 'noindex' not in v[:6000]}
    inl=collections.Counter()
    noalt=L=[];noog=nowa=nowords=novid=nocal=0; brokenimg=set(); T=[]; big=0
    for k,s in idx.items():
        for h in set(re.findall(r'href="(?:https://(?:www\.)?'+re.escape(dom)+r')?(/[^"#?]*)',s)):
            if h!=k: inl[h if h.endswith('/') else h+'/']+=1
        for h in re.findall(r'href="(https?://[^"]+)"',s):
            if dom not in h: ext[html.unescape(h).split('#')[0]]+=1
        im=re.findall(r'<img [^>]*>',s)
        noalt+=sum(1 for i in im if not re.search(r'alt="[^"]+"',i) and 'alt=""' not in i)
        for i in im:
            m=re.search(r'src="(/[^"?]+)',i)
            if m and not os.path.exists(r+m.group(1)): brokenimg.add(m.group(1))
        noog+='og:image' not in s; nowa+='wa.me/5511920882893' not in s; L+=[k] if 'wa.me/5511920882893' not in s else []
        m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S); t=re.sub('<[^>]+>','',m.group(1)).strip() if m else ''
        if k.startswith('/blog/') : T.append((t,k))
        novid+= (k.startswith('/blog/') and k!='/blog/' and '<video' not in s and 'youtube' not in s)
    orf=[k for k in idx if k!='/' and not inl[k]]
    st=set('a o de do da e em no na que para com por um uma os as dos das ao à como o que é quando qual se ou'.split())
    w=lambda t:{x for x in re.findall(r'\w+',t.lower()) if x not in st and len(x)>2}
    W=[(w(t),t,k) for t,k in T]; sim=[]
    for i in range(len(W)):
        for j in range(i):
            a,b=W[i][0],W[j][0]
            if a and b and len(a&b)/len(a|b)>=.7: sim.append((W[i][2],W[j][2]))
    print(f"{r}: paginas {n} index {len(idx)} sem-link-interno {len(orf)} img-sem-alt {noalt} img-quebrada {len(brokenimg)} sem-og:image {noog} sem-whats {nowa} artigos-sem-video {novid} titulos-parecidos {len(sim)} form {sum('<form' in s for s in idx.values())} priv {[k for k in P if 'priva' in k]}")
    print('   sem link interno:',orf[:20]); print('   imagem quebrada:',list(brokenimg)[:20]); print('   sem WhatsApp:',L); print('   titulos parecidos:',sim)
json.dump(ext.most_common(),open('/tmp/ext.json','w')); print('externos',len(ext)); 
print(collections.Counter(u.split('/')[2] for u in ext).most_common(25))
