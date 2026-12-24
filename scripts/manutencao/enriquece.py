#!/usr/bin/env python3
"""Qualidade dos artigos da fila (pedido do Robison, 24/12/2026): cada artigo ganha
1) um quadro-resumo em imagem, feito com a tabela do próprio artigo;
2) a foto e a apresentação de quem assina, antes das perguntas frequentes.
O vídeo do tema entra pelo redes27.py. Uso, a partir da pasta que contém os cinco repositórios:
   python3 robisonsouza/scripts/manutencao/enriquece.py [repo ...]
Idempotente. Precisa de cairocffi e Pillow."""
import re,html,os,sys,json,io,zlib
import cairocffi as cairo
from PIL import Image
SITES={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.abspath(os.path.join(AQUI,'..','..'))
FOTOS=[1,2,4,5,6,8,9,10,11,12]
NAVY=(.047,.098,.176); CREAM=(.969,.941,.906); COPPER=(.812,.561,.337); INK=(.063,.118,.2); BRZ=(.60,.36,.14)
W=1080; M=60
cl=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
cx0=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,8,8))
def F(c,s,b=False,fam='Montserrat'):
    c.select_font_face(fam,0,1 if b else 0); c.set_font_size(s)
def wrap(s,size,w,b=False,fam='Montserrat'):
    F(cx0,size,b,fam); out=[];cur=''
    for p in s.split():
        t=(cur+' '+p).strip()
        if cx0.text_extents(t)[4]<=w or not cur: cur=t
        else: out.append(cur);cur=p
    return out+[cur] if cur else out
def T(c,s,x,y,size,col,b=False,fam='Montserrat',al='l',a=1):
    F(c,size,b,fam)
    if al!='l': x-=c.text_extents(s)[4]*(1 if al=='r' else .5)
    c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(s)
def RR(c,x,y,w,h,r):
    from math import pi
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def logo():
    im=Image.open(os.path.join(RAIZ,'assets/logo-horizontal-white.webp')).convert('RGBA'); b=io.BytesIO(); im.save(b,'PNG'); b.seek(0)
    return cairo.ImageSurface.create_from_png(b)
LG=logo()
def quadro(titulo,cab,linhas,site,saida):
    todas=len(linhas); linhas=linhas[:7]; iw=W-2*M-150
    tl=wrap(titulo.upper(),62,W-2*M,False,'Anton')
    while len(tl)>4: titulo=titulo.rsplit(':',1)[0] if ':' in titulo else titulo[:90]; tl=wrap(titulo.upper(),62,W-2*M,False,'Anton'); break
    hd=110+len(tl)*76+34; blocos=[]
    for r in linhas:
        b=[('t',x) for x in wrap(r[0],33,iw,True)]
        for k,v in list(enumerate(r))[1:]:
            if v: b.append(('l',cab[k] if k<len(cab) else '')); b+=[('p',x) for x in wrap(v,29,iw)]
        blocos.append((b,46+sum({'t':43,'l':46,'p':38}[q] for q,_ in b)))
    H=hd+40+sum(h+22 for _,h in blocos)+(50 if todas>7 else 0)+210
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,int(H)); c=cairo.Context(s); c.set_source_rgb(*CREAM); c.paint()
    c.set_source_rgb(*NAVY); c.rectangle(0,0,W,hd); c.fill(); c.set_source_rgb(*COPPER); c.rectangle(0,hd-8,W,8); c.fill()
    T(c,'QUADRO-RESUMO  ·  '+cab[0].upper()[:44],M,66,24,COPPER,True)
    for i,l in enumerate(tl): T(c,l,M,140+i*76,62,CREAM,False,'Anton')
    y=hd+40
    for i,(b,h) in enumerate(blocos):
        c.set_source_rgba(0,0,0,.07); RR(c,M-2,y+6,W-2*M+4,h,24); c.fill(); c.set_source_rgb(1,1,1); RR(c,M,y,W-2*M,h,24); c.fill()
        c.set_source_rgb(*INK); c.arc(M+58,y+56,32,0,6.3); c.fill(); T(c,str(i+1),M+58,y+71,42,CREAM,False,'Anton','c')
        yy=y+24
        for q,x in b:
            if q=='t': yy+=43; T(c,x,M+116,yy-6,33,INK,True)
            elif q=='l': yy+=46; T(c,x.upper()[:58],M+116,yy-8,20,BRZ,True)
            else: yy+=38; T(c,x,M+116,yy-6,29,INK)
        y+=h+22
    if todas>7: T(c,'A tabela completa está no artigo.',M,y+26,26,INK,True); y+=50
    c.set_source_rgb(*NAVY); c.rectangle(0,H-180,W,180); c.fill()
    lw=LG.get_width(); k=430/lw; c.save(); c.translate(M,H-90-LG.get_height()*k/2); c.scale(k,k); c.set_source_surface(LG,0,0); c.paint(); c.restore()
    T(c,'WhatsApp (11) 92088-2893',W-M,H-98,29,CREAM,True,al='r'); T(c,site,W-M,H-56,26,COPPER,True,al='r')
    im=Image.frombuffer('RGBA',(W,int(H)),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB'); im.save(saida,'WEBP',quality=80,method=4); return im.size
def dados(h):
    ts=re.findall(r'<table.*?</table>',h,re.S)
    for t in reversed(ts):
        R=[[cl(x) for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in re.findall(r'<tr.*?</tr>',t,re.S)]
        R=[r for r in R if len(r)>1]
        if len(R)>=4: return R[0],R[1:]
    return None
def bio(slug):
    n=FOTOS[zlib.crc32(slug.encode())%len(FOTOS)]
    return ('<!-- quem-assina --><aside class="quem-assina" style="display:flex;flex-wrap:wrap;gap:1.2rem;align-items:center;margin:2.2rem 0;padding:1.2rem;border-radius:16px;background:rgba(201,143,86,.12);border:1px solid rgba(201,143,86,.45)">'
     f'<img src="/assets/fotos/robison-souza-{n:02d}.webp?v=1" alt="Robison Souza, psicólogo, perito em psicologia forense" width="180" height="225" loading="lazy" decoding="async" style="width:180px;height:auto;border-radius:12px;margin:0">'
     '<div style="flex:1 1 260px"><p style="margin:0 0 .4rem"><strong>Quem assina este artigo</strong></p><p style="margin:0">Robison Souza é psicólogo (CRP 06/156275) e bacharel em Direito. Atua como assistente técnico e parecerista em psicologia jurídica e forense, em todo o território nacional, de forma online ou presencial. <a href="https://robisonsouza.com.br/quem-sou/">Conheça a formação e o trabalho</a>.</p></div></aside><!-- /quem-assina -->')
def main():
    base=os.getcwd()
    for r in sys.argv[1:] or SITES:
        n=q=0; fd=f'{base}/{r}/_fila'
        for d in sorted(os.listdir(fd)):
            f=f'{fd}/{d}/index.html'
            if not os.path.exists(f): continue
            h=open(f,encoding='utf-8').read(); o=h; slug=json.load(open(f'{fd}/{d}/meta.json',encoding='utf-8'))['slug']
            i=h.find('<article'); i=i if i>=0 else h.find('<main'); h1=cl(re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S).group(1))
            D=dados(h[i:])
            h=re.sub(r'<!-- quadro -->.*?<!-- /quadro -->','',h,flags=re.S); h=re.sub(r'<!-- quem-assina -->.*?<!-- /quem-assina -->','',h,flags=re.S)
            if D and 'class="diagrama"' not in h:
                os.makedirs(f'{base}/{r}/assets/quadros',exist_ok=True); w_,h_=quadro(h1,D[0],D[1],SITES[r],f'{base}/{r}/assets/quadros/{slug}.webp')
                H2=[m.start() for m in re.finditer(r'<h2',h) if m.start()>i]
                fig=(f'<!-- quadro --><figure class="quadro" style="margin:1.8rem auto;max-width:560px"><a href="/assets/quadros/{slug}.webp"><img src="/assets/quadros/{slug}.webp" alt="Quadro-resumo: {html.escape(h1,quote=True)}" width="{w_}" height="{h_}" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;display:block"></a>'
                     '<figcaption style="font-size:.88rem;text-align:center;margin-top:.5rem">Quadro-resumo para salvar e consultar. Prefere em vídeo? <a href="#redes-e-videos">Veja o vídeo do tema</a>.</figcaption></figure><!-- /quadro -->')
                if len(H2)>1: h=h[:H2[1]]+fig+h[H2[1]:]; q+=1
            m=re.search(r'<h2[^>]*id="perguntas-frequentes"',h) or re.search(r'<section class="rede27"',h)
            if m: h=h[:m.start()]+bio(slug)+h[m.start():]
            if h!=o: open(f,'w',encoding='utf-8').write(h); n+=1
        print(r,'artigos',n,'quadros',q)
if __name__=='__main__': main()
