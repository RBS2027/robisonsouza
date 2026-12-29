import re,glob,os,html,collections,statistics as st
def txt(h):
    h=re.sub(r'(?s)<(script|style|noscript|nav|footer|header)\b.*?</\1>',' ',h); return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
bad={'numero antigo':r'99740-?2674','endereco antigo':r'Paulista,? 352|16291','gratuita (oferta)':r'(consulta|avalia[cç][aã]o|an[aá]lise)[^.]{0,30}gratuit','valores justos':r'valores justos','Perito do TJSP':r'Perito do TJ','reconhecido CFP':r'reconhecid[oa] (pelo|por) (CRP|CFP)','CFP 09/2018':r'0?9/2018','promessa':r'garant(imos|o) (o )?(resultado|absolvi|[eê]xito)|100% de (sucesso|[eê]xito)','sem titulo Psicologo Juridico':r'Robison[^.<]{0,40}Psic[oó]logo Jur[ií]dico(?! e)'}
base=r'\bLei\b|\bart\.|C[oó]digo|Resolu[cç][aã]o|STJ|Constitui|\bECA\b|CPC|CPP'
for s in 'robisonsouza perito depoimentoespecial estudopsicossocial assistente'.split():
    pub=[p for p in glob.glob(s+'/**/index.html',recursive=True) if '/_fila' not in p and 'web-stories' not in p and '/_gerador' not in p]
    fila=[p for p in glob.glob(s+'/_fila/**/*',recursive=True) if p.endswith('.html')]
    for nome,L in(('publicado',pub),('fila',fila)):
        c=collections.Counter(); ex={}; n=0; w=[]
        for p in L:
            h=open(p,errors='ignore').read()
            art='"BlogPosting"' in h or '"Article"' in h or 'article:published' in h
            t=txt(h)
            for k,r in bad.items():
                if re.search(r,t,re.I): c[k]+=1; ex.setdefault(k,p)
            if art or nome=='fila':
                n+=1; q=len(t.split()); w.append(q)
                for k,ok in(('sem base legal',re.search(base,t)),('sem (11) 92088-2893/wa.me','5511920882893' in h),('sem autor/CRP','156275' in h),('sem video',re.search(r'youtu|<video|VideoObject',h)),('sem outro dos 5 sites',sum(d in h for d in('robisonsouza.com.br','peritoempsicologiaforense.com.br','depoimentoespecial.com.br','estudopsicossocial.com.br','assistente.tec.br'))>1),('menos de 800 palavras',q>=800)):
                    if not ok: c[k]+=1; ex.setdefault(k,p)
        print(s,nome,'paginas',len(L),'artigos',n,'mediana palavras',int(st.median(w)) if w else 0)
        for k,v in c.most_common(): print('   ',k,v,ex[k])
