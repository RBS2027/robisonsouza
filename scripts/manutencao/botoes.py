"""Auditoria diaria, item 11: todo botao (class com 'btn' ou <button>) precisa ter texto/nome e destino que existe. Rodar em /home/claude."""
import re,os,glob,collections
D={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
for r,dom in D.items():
    n=0; bad=collections.Counter(); ex={}
    red=open(r+'/_redirects').read() if os.path.exists(r+'/_redirects') else ''
    for f in glob.glob(r+'/**/index.html',recursive=True):
        if '/_gerador' in f or '/scripts/' in f: continue
        s=open(f,errors='ignore').read()
        L=[('a',m.group(1),m.group(2)) for m in re.finditer(r'<a ([^>]*class="[^"]*(?:btn|botao|whats|cta)[^"]*"[^>]*)>(.*?)</a>',s,re.S)]+[('b',m.group(1),m.group(2)) for m in re.finditer(r'<button([^>]*)>(.*?)</button>',s,re.S)]
        for t,at,tx in L:
            n+=1; e=''
            if not re.sub(r'<[^>]+>|\s','',tx) and 'aria-label' not in at and 'title=' not in at and not re.search(r'alt="[^"]+"',tx): e='sem nome'
            if t=='a':
                m=re.search(r'href="([^"]*)"',at); h=(m.group(1) if m else '')
                if h in('','#'): e='sem destino'
                elif 'wa.me' in h and '5511920882893' not in h: e='WhatsApp errado'
                else:
                    p=re.sub(r'^https://(www\.)?'+re.escape(dom),'',h).split('#')[0].split('?')[0]
                    if p.startswith('/') and not (os.path.exists(r+p) or os.path.exists(r+p+'/index.html') or p.rstrip('/') in red): e='destino nao existe: '+p
                    if h.startswith('#') and len(h)>1 and f'id="{h[1:]}"' not in s: e='ancora nao existe: '+h
            if e: bad[e]+=1; ex.setdefault(e,f)
    print(r,'botoes',n,'problemas',sum(bad.values()),[(k,v,ex[k]) for k,v in bad.most_common(8)])
