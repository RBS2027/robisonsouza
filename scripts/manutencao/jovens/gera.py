# -*- coding: utf-8 -*-
"""Gera os artigos para jovens a partir do modelo do site. Uso: gera.py [arquivo de textos]"""
import re,json,html,glob,os,sys,datetime,urllib.parse
J=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,J); M=__import__(sys.argv[1] if len(sys.argv)>1 else 'textos'); A=M.A
R='/home/claude/robisonsouza/'; HOJE=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=3)).date(); iso=HOJE.isoformat(); br=HOJE.strftime('%d/%m/%Y')
mod=open(J+'/modelo.txt',encoding='utf-8').read()
LJ=J+'/lista.json'; LI=json.load(open(LJ)) if os.path.exists(LJ) else {}; LI.update({k:v['h1'] for k,v in A.items()}); json.dump(LI,open(LJ,'w'),ensure_ascii=False,indent=0)  # todos os artigos do tema
S0='quesitos-suplementares-na-pericia-psicologica-quando-e-como-apresentar'; e=lambda s:html.escape(s,quote=True)
W=lambda t:'https://wa.me/5511920882893?text='+urllib.parse.quote(t)
T0=re.search(r'<title>(.*?)</title>',mod)[1]; H0='Quesitos Suplementares na Perícia Psicológica: Quando e Como Apresentar'; D0=re.search(r'<meta name="description" content="(.*?)"',mod)[1]
AV=('<aside class="rbs-meio-2026"><p class="rbs-meio-t">Ficou com dúvida?</p><p>Chame no WhatsApp. É só para uma dúvida ou uma orientação curta, com respeito e sem julgamento. <strong>Tem menos de 18 anos?</strong> Chame junto com seu pai, sua mãe ou responsável. Se você chamar sozinho, eles serão avisados. Se o perigo está dentro de casa, procure o Conselho Tutelar, o Disque 100 ou o 190.</p><p class="rbs-meio-b"><a class="btn" href="%s" rel="noopener">Falar no WhatsApp</a></p></aside>')
TEL='<h2 id="telefones">Telefones que ajudam na hora</h2>\n'+M.T(['Situação','Quem chamar'],[['Perigo imediato','190, Polícia Militar'],['Alguém passou mal','192, SAMU'],['Dor muito forte, vontade de desistir','188, CVV, 24 horas'],['Violência contra criança ou adolescente','Disque 100'],['Violência contra a mulher','Ligue 180']])
for slug,a in A.items():
    h=mod; z=W('Olá! Li no site um artigo sobre '+a.get('zap',a['tit'].split(':')[0].lower())+' e fiquei com uma dúvida.')
    h=h.replace(S0,slug).replace('<title>'+T0+'</title>','<title>'+e(a['tit'])+'</title>').replace(H0,a['h1']).replace(D0,a['desc']).replace('{{DATA_ISO}}',iso).replace('{{DATA}}',br)
    # abertura: fala com o jovem, não com o advogado
    i=h.index('<section class="heroi">'); j=h.index('<div class="wrap"><div class="leiaute-artigo">')
    h=h[:i]+f'<section class="heroi"><div class="wrap"><p class="lead sub-wrap"><strong class="sub-hero">Todo mundo pode recomeçar. Aqui você encontra informação certa, sem julgamento.</strong></p><div class="acoes"><a class="botao ouro" href="{z}">Tirar uma dúvida no WhatsApp</a><a class="botao vazado" href="/temas/jovens-e-justica/">Ver todos os temas para jovens</a></div></div></section>\n'+h[j:]
    c=f'<p><strong>Em resumo:</strong> {a["resumo"]}</p>\n'; n=len(a['sec'])
    for k,(id_,t,ps) in enumerate(a['sec']):
        c+=f'<h2 id="{id_}">{t}</h2>\n'+'\n'.join(ps)+'\n'
        if k==1: c+=AV%z+'\n'
    c+=TEL+'\n<p>Este texto informa e orienta. Ele não substitui o advogado, a Defensoria nem o atendimento de saúde do seu caso.</p>\n'
    i=h.index('<p><strong>Em resumo:'); j=h.index('<!-- quem-assina -->'); h=h[:i]+c+h[j:]
    i=h.index('<h2 id="perguntas-frequentes">'); j=h.index('<!-- rede-2027 -->')
    fq='<h2 id="perguntas-frequentes">Perguntas frequentes</h2>\n'+'\n'.join(f'<p><strong>{q}</strong></p><p>{r}</p>' for q,r in a['faq'])+'\n<script type="application/ld+json" class="rbs-faq-2026">'+json.dumps({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':r}} for q,r in a['faq']]},ensure_ascii=False)+'</script>\n\n'
    h=h[:i]+fq+h[j:]
    i=h.index('<!-- rede-2027 -->'); j=h.index('<!-- redes-2027 -->'); ou=[s for s in LI if s!=slug]; ou=(ou*2)[list(LI).index(slug)%max(1,len(ou)):][:4]
    h=h[:i]+'<!-- tema:jovens-e-justica --><!-- rede-2027 --><section class="rede27" aria-label="Leituras relacionadas"><h2 class="rede27-h" id="continue-lendo">Continue lendo</h2><div class="rede27-g">'+''.join(f'<a class="rede27-c" href="/{s}/"><span class="rede27-r">Jovens e Justiça</span><span class="rede27-t">{e(LI[s])}</span></a>' for s in ou)+'</div>'+h[j:]
    h=re.sub(r'<div class="faixa-cta">.*?</div>',f'<div class="faixa-cta"><h2>Ficou com dúvida? Chame no WhatsApp.</h2>\n<p>(11) 92088-2893. Menor de 18 anos: chame junto com seu pai, sua mãe ou responsável.</p>\n<a class="botao ouro" href="{z}">Falar no WhatsApp <span class="seta">&#8599;</span></a></div>',h,count=1,flags=re.S)
    h=re.sub(r'(<a class="zap" href=")[^"]*',lambda m:m[1]+z,h)
    su='<aside class="sumario"><strong>Neste artigo</strong>'+''.join(f'<a href="#{i_}">{t}</a>' for i_,t,_ in a['sec'])+'<a href="#telefones">Telefones que ajudam na hora</a><a href="#perguntas-frequentes">Perguntas frequentes</a></aside>'
    h=re.sub(r'<aside class="sumario">.*?</aside>',lambda m:su,h,flags=re.S)
    assert 'Quesitos Suplementares' not in h and 'quesitos-suplementares' not in h.replace('/quesitos-suplementares','X') , slug
    os.makedirs(R+slug,exist_ok=True); open(R+slug+'/index.html','w',encoding='utf-8').write(h); print(slug,len(re.sub('<[^>]+>',' ',c).split()),'palavras',len(a['tit']),len(a['desc']))
