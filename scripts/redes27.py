# -*- coding: utf-8 -*-
"""Amarração das páginas com as redes (MKT2027, 21/12/2026).
1) bloco "Este tema nas redes e em vídeo" dentro da seção rede27 de cada artigo;
2) faixa "Perfis" do rodapé com todas as redes oficiais;
3) sameAs do schema Person com todas as redes.
Idempotente: pode rodar quantas vezes quiser. Uso: python3 scripts/redes27.py [arquivos...]"""
import re, sys, glob, urllib.parse

YT = 'https://www.youtube.com/@robisonsouza.peritoforense'
TEMAS = [  # (trecho do slug do tema, termo de busca no canal, rótulo)
    ('revisao-criminal', 'revisão criminal', 'revisão criminal'),
    ('alienacao', 'alienação parental', 'alienação parental'),
    ('quesito', 'quesitos', 'quesitos'),
    ('depoimento', 'depoimento especial', 'depoimento especial'),
    ('vara-de-familia', 'depoimento especial', 'depoimento especial'),
    ('lei-e-protocolo', 'depoimento especial', 'depoimento especial'),
    ('memoria', 'relato', 'memória e relato'),
    ('falsas', 'acusação', 'falsas acusações'),
    ('acusacoes', 'acusação', 'falsas acusações'),
    ('processo-penal', 'acusação', 'prova no processo penal'),
    ('estudo', 'estudo psicossocial', 'estudo psicossocial'),
    ('como-funciona', 'estudo psicossocial', 'estudo psicossocial'),
    ('guarda', 'guarda', 'guarda e convivência'),
    ('laudo', 'laudo', 'laudos e pareceres'),
    ('assistente', 'assistente técnico', 'assistente técnico'),
]
PADRAO = ('perícia', 'perícia psicológica')

def tema_de(h):
    m = re.search(r'rede27-tema">[^<]*<a href="/temas/([^/"]+)', h)
    s = m.group(1) if m else ''
    for k, q, r in TEMAS:
        if k in s: return q, r
    return PADRAO

def bloco(h):
    q, r = tema_de(h)
    url = YT + '/search?query=' + urllib.parse.quote(q)
    c = lambda href, rot, txt: f'<a class="rede27-c" href="{href}" rel="noopener"><span class="rede27-r">{rot}</span><span class="rede27-t">{txt}</span></a>'
    return ('<!-- redes-2027 --><h2 class="rede27-h" id="redes-e-videos">Este tema nas redes e em vídeo</h2><div class="rede27-g">'
        + c(url, 'YouTube · vídeos', f'Vídeos sobre {r} no canal')
        + c('https://www.instagram.com/robison.psicologo/', 'Instagram · @robison.psicologo', 'Uma explicação nova por dia, em vídeo')
        + c('https://www.linkedin.com/in/robisonperitoforense/', 'LinkedIn · newsletter', 'Psicologia Jurídica e Forense: análises semanais para advogados')
        + c('https://medium.com/@robisonsouzaperito', 'Medium · artigos', 'Artigos técnicos completos, um por dia')
        + c('https://robisonsouza.substack.com', 'Substack · receba por e-mail', 'Inscreva-se e receba os artigos no seu e-mail')
        + c('https://psicologiajuridicaeforensenapratica.quora.com', 'Quora · perguntas e respostas', 'Tire dúvidas no espaço Psicologia Jurídica e Forense na Prática')
        + '</div><!-- /redes-2027 -->')

PERFIS = ('<div class="rd27-perfis"><b>Siga nas redes</b>'
 '<a href="https://www.instagram.com/robison.psicologo/" rel="noopener">Instagram @robison.psicologo</a>'
 '<a href="https://www.instagram.com/robisonsouza.peritoforense/" rel="noopener">Instagram @robisonsouza.peritoforense</a>'
 '<a href="https://www.youtube.com/@robisonsouza.peritoforense" rel="noopener">YouTube</a>'
 '<a href="https://www.linkedin.com/in/robisonperitoforense/" rel="noopener">LinkedIn</a>'
 '<a href="https://www.linkedin.com/company/robison-perito-forense/" rel="noopener">LinkedIn (Página)</a>'
 '<a href="https://www.facebook.com/robison.psicologo" rel="noopener">Facebook</a>'
 '<a href="https://www.tiktok.com/@robisonsouza.perito" rel="noopener">TikTok</a>'
 '<a href="https://www.threads.com/@robisonsouza.peritoforense" rel="noopener">Threads</a>'
 '<a href="https://br.pinterest.com/robisonsouzaperitoforense/" rel="noopener">Pinterest</a>'
 '<a href="https://medium.com/@robisonsouzaperito" rel="noopener">Medium</a>'
 '<a href="https://robisonsouza.substack.com" rel="noopener">Substack</a>'
 '<a href="https://pt.quora.com/profile/Robison-Souza-1" rel="noopener">Quora</a>'
 '<a href="https://robison-psicologo036800.jusbrasil.com.br/" rel="noopener">JusBrasil</a>'
 '<a href="https://lattes.cnpq.br/3674694446987973" rel="noopener">Curr&iacute;culo Lattes</a>'
 '<a href="/videos/">V&iacute;deos</a>'
 '<a href="https://www.google.com/maps/place/?q=place_id:ChIJqWcXDiu1zZQR8bblca5RhKc" rel="noopener">Avalia&ccedil;&otilde;es no Google</a></div>')

SAME = ["https://www.instagram.com/robison.psicologo/", "https://www.instagram.com/robisonsouza.peritoforense/",
 "https://www.youtube.com/@robisonsouza.peritoforense", "https://www.linkedin.com/in/robisonperitoforense/",
 "https://www.linkedin.com/company/robison-perito-forense/", "https://www.facebook.com/robison.psicologo",
 "https://www.facebook.com/profile.php?id=61597257926867", "https://www.tiktok.com/@robisonsouza.perito",
 "https://www.threads.com/@robisonsouza.peritoforense", "https://br.pinterest.com/robisonsouzaperitoforense/",
 "https://medium.com/@robisonsouzaperito", "https://robisonsouza.substack.com",
 "https://pt.quora.com/profile/Robison-Souza-1", "https://robison-psicologo036800.jusbrasil.com.br/",
 "https://lattes.cnpq.br/3674694446987973"]

def aplicar(h):
    if '<section class="rede27"' in h:
        h = re.sub(r'<!-- redes-2027 -->.*?<!-- /redes-2027 -->', '', h, flags=re.S)
        i = h.find('<section class="rede27"'); j = h.find('</section>', i)
        if j > 0: h = h[:j] + bloco(h) + h[j:]
    h = re.sub(r'<div class="rd27-perfis">.*?</div>', lambda m: PERFIS, h, count=1, flags=re.S)
    def fix_same(m):
        atuais = re.findall(r'"([^"]+)"', m.group(1))
        sites = [u for u in atuais if not any(x in u for x in ('instagram','youtube','linkedin','facebook','tiktok','threads','pinterest','medium','substack','quora','jusbrasil','lattes'))]
        return '"sameAs": [' + ', '.join(f'"{u}"' for u in SAME + sites) + ']'
    h = re.sub(r'"sameAs": \[([^\]]*)\]', lambda m: fix_same(m) if 'lattes' in m.group(1) or 'instagram' in m.group(1) else m.group(0), h)
    return h

if __name__ == '__main__':
    arqs = sys.argv[1:] or [f for f in glob.glob('**/*.html', recursive=True) if '.git/' not in f]
    n = 0
    for f in arqs:
        h = open(f, encoding='utf-8').read(); h2 = aplicar(h)
        if h2 != h: open(f, 'w', encoding='utf-8').write(h2); n += 1
    print('redes27: arquivos alterados', n)
