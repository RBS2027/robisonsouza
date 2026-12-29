# põe o link oficial na primeira menção de cada norma, nos artigos da fila
import re,glob,sys
P='https://www.planalto.gov.br/ccivil_03/'
N=[(r'(?:Código de Processo Civil|CPC)',P+'_ato2015-2018/2015/lei/l13105.htm'),(r'(?:Código de Processo Penal(?! Militar)|CPP(?!M))',P+'decreto-lei/del3689compilado.htm'),
(r'(?:Código Civil)',P+'leis/2002/l10406compilada.htm'),(r'(?:Código Penal(?! Militar))',P+'decreto-lei/del2848compilado.htm'),
(r'(?:Estatuto da Criança e do Adolescente|ECA(?! Digital))',P+'leis/l8069.htm'),(r'Lei (?:nº )?13\.431(?:/2017)?',P+'_ato2015-2018/2017/lei/l13431.htm'),
(r'Lei (?:nº )?12\.318(?:/2010)?',P+'_ato2007-2010/2010/lei/l12318.htm'),(r'Decreto (?:nº )?9\.603(?:/2018)?',P+'_ato2015-2018/2018/decreto/d9603.htm'),
(r'Lei (?:nº )?13\.146(?:/2015)?',P+'_ato2015-2018/2015/lei/l13146.htm'),(r'Lei (?:nº )?11\.340(?:/2006)?',P+'_ato2004-2006/2006/lei/l11340.htm'),
(r'Lei (?:nº )?4\.119/1962',P+'leis/1950-1969/l4119.htm'),(r'Lei (?:nº )?13\.140(?:/2015)?',P+'_ato2015-2018/2015/lei/l13140.htm'),
(r'Resolução Conjunta (?:CNJ/CNMP )?(?:nº )?16/2026','https://atos.cnj.jus.br/atos/detalhar/1434'),
(r'Resolução CFP (?:nº )?0*8/2010','https://site.cfp.org.br/wp-content/uploads/2010/07/resolucao2010_008.pdf'),
(r'Resolução CFP (?:nº )?0*6/2019','https://site.cfp.org.br/wp-content/uploads/2019/09/Resolu%C3%A7%C3%A3o-CFP-n-06-2019-comentada.pdf'),
(r'Código de Ética(?: Profissional do Psicólogo)?(?! e Disciplina| da OAB| d[aoe]s? (?:Advoga|Assistente|Serviço|M[ée]d|Enferm|Magist))','https://site.cfp.org.br/wp-content/uploads/2012/07/codigo-de-etica-psicologia.pdf')]
def linka(t):
    m=re.search(r'<article[^>]*>([\s\S]*?)(?:<!-- rede-2027 -->|<div class="faixa-cta"|<div class="caixa-autor"|</article>)',t)
    if not m: return t,0
    a=m[1]; n=0
    for r,u in N:
        if u in a: continue
        # só dentro de <p> e <li> comuns, fora de <a>, <h*>, <strong> de título, svg
        def bloco(b):
            nonlocal feito
            if feito or '<svg' in b[0] or 'class="' in b[0][:b[0].find('>')]: return b[0]
            ps=re.split(r'(<a\b[\s\S]*?</a>|<[^>]+>)',b[0])
            for i,x in enumerate(ps):
                if x.startswith('<'): continue
                y=re.sub(r'(?<![\w/])('+r+r')(?![\w/])',lambda z:f'<a href="{u}" rel="noopener" target="_blank">{z[1]}</a>',x,count=1)
                if y!=x: ps[i]=y; feito=True; break
            return ''.join(ps)
        feito=False; a2=re.sub(r'<(p|li)\b[^>]*>(?:(?!<\1\b)[\s\S])*?</\1>',bloco,a)
        if feito: a=a2; n+=1
    return t[:m.start(1)]+a+t[m.end(1):],n
if __name__=='__main__':
    for f in sorted(glob.glob('/home/claude/*/_fila/*/index.html')):
        t=open(f).read(); y,n=linka(t)
        if '--grava' in sys.argv and n: open(f,'w').write(y)
        print(n,f.split('claude/')[1])
