# -*- coding: utf-8 -*-
"""Amarração das páginas com as redes (MKT2027, 21/12/2026).
1) bloco "Este tema nas redes e em vídeo" dentro da seção rede27 de cada artigo;
2) faixa "Perfis" do rodapé com todas as redes oficiais;
3) sameAs do schema Person com todas as redes.
Idempotente: pode rodar quantas vezes quiser. Uso: python3 scripts/redes27.py [arquivos...]"""
import re, sys, glob, html, json, urllib.parse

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

# --- vídeo do tema incorporado em cada artigo (23/12/2026) ---
# (trechos procurados no título e, depois, no tema da página; id no YouTube; título do vídeo; 'long' ou 'short')
VIDEO_TEMA = [
    (('revisão criminal', 'revisao-criminal', 'condenad', 'trânsito em julgado'), 'P7sW5UseLHo', 'A condenação já é definitiva? Veja a revisão criminal', 'short'),
    (('falsa acusa', 'falsas acusa', 'falsas-acusacoes', 'acusado', 'acusada', 'acusacoes', 'denunciação', 'denúncia caluniosa'), '0Btns4P0oUU', 'Falsas acusações: análise técnica do relato', 'long'),
    (('memória', 'sugestion', 'memoria-e-relato', 'relato'), '44WlQCvryEc', 'As perguntas sugeriram a resposta? Análise técnica do relato', 'short'),
    (('escuta especializada',), 'B1R4uzvZ-h8', 'Escuta especializada não é depoimento especial', 'short'),
    (('depoimento especial', 'depoimento-especial', 'lei-e-protocolo', 'vara-de-familia', 'entrevista forense'), 'qatOQYUcuzk', 'Depoimento especial: assistência técnica psicológica', 'long'),
    (('estudo psicossocial', 'estudo social', 'estudo-psicossocial', 'como-funciona'), 'msi_t5PwJnE', 'Estudo psicossocial: o que é e como acompanhar', 'long'),
    (('alienação parental', 'alienacao'), 'lHjS1TbYnFY', 'Alienação parental: perícia psicológica ou biopsicossocial', 'short'),
    (('quesito',), '1V1aB3A-_qE', 'Quesitos: as perguntas que o perito deve responder', 'short'),
    (('impedimento', 'suspeição'), 'nMKkJj1onu0', 'Impedimento e suspeição do perito', 'short'),
    (('guarda', 'convivência', 'visita'), 'ySRhPiXKsFU', 'Sem acordo, a regra é a guarda compartilhada', 'short'),
    (('laudo', 'parecer', 'contestacao', 'impugna'), 'L5-Fce4O8vk', 'O juiz é obrigado a seguir o laudo pericial?', 'short'),
    (('processo penal', 'processo-penal', 'crimin'), 'NLDnwpnq8jk', 'A defesa pode indicar assistente técnico', 'short'),
]
VIDEO_PADRAO = ('SDfBk7SwNes', 'Perito e assistente técnico: qual é a diferença?', 'short')

def video_de(h):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    titulo = re.sub(r'<[^>]+>', '', html.unescape(m.group(1))).lower() if m else ''
    t = re.search(r'rede27-tema">[^<]*<a href="/temas/([^/"]+)', h)
    for alvo in (titulo, t.group(1) if t else ''):
        for chaves, vid, tit, tipo in VIDEO_TEMA:
            if any(c in alvo for c in chaves): return vid, tit, tipo
    return VIDEO_PADRAO

def player(vid, tit, tipo):
    larg, prop = ('640px', '16/9') if tipo == 'long' else ('300px', '9/16')
    return ''  # 28/12/2026: sem vídeo antigo do YouTube; o vídeo do tema fica no artigo (videos_todos.py)
    return (f'<div style="max-width:{larg};margin:0 auto 1.4rem"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{html.escape(tit)}" '
            f'loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" '
            f'style="display:block;width:100%;aspect-ratio:{prop};border:0;border-radius:14px"></iframe>'
            f'<p style="margin:.5rem 0 0;font-size:.9rem;text-align:center"><strong>{html.escape(tit)}</strong> · <a href="https://www.youtube.com/watch?v={vid}" rel="noopener">ver no YouTube</a></p></div>')

# vídeos curtos já públicos no YouTube: número na página /videos/ -> id
YT_CURTOS = json.loads("""{"v01": "txzT1hIiNbo", "v02": "SDfBk7SwNes", "v03": "7cZxaGNMIgI", "v04": "L5-Fce4O8vk", "v05": "6EYv40ydo4Y", "v06": "gCVcD9f6JmM", "v07": "XYniw7mC4Eo", "v08": "1V1aB3A-_qE", "v09": "nMKkJj1onu0", "v10": "sg99ul6Q5Vc", "v11": "9TNxXBs_Lgo", "v12": "GpMyYygtuUM", "v13": "B1R4uzvZ-h8", "v14": "F74OqV4wC34", "v15": "OycBMzeUUpE", "v16": "T9wHBDr5lSA", "v17": "ywBzRMS-j4g", "v18": "ySRhPiXKsFU", "v19": "gz-X5hm15nQ", "v20": "fn-_6qpRfEI", "v21": "0mQ7wXLhFBM", "v22": "f_F8QoGXuZg", "v23": "LQOBcRDI5lE", "v24": "ieQXFchqri4", "v25": "qCu91HwraP4", "v26": "jInxi-C_XDo", "v27": "SH3cRKUvsDc", "v28": "sZa_RxgIYfQ", "v29": "ylidNhuiQC8", "v30": "ochPGdYpCwA", "v36": "TSNHfd9N6CA", "v37": "oxaoHQq75ZY", "v38": "uHxZP8SDO8k", "v39": "yzkRaAaUPes", "v40": "p9sMg4KQ474", "v47": "ueTn6q68CAc", "v51": "9FaahWdUSx8", "v52": "LIIr9VlXHFA", "v53": "M5VxF509OY4", "v54": "n2gpW12_1oA", "v55": "ZYZ0fAgdagA", "v56": "Cw_nP2YR3k8", "v57": "lgpPwU-Gk60", "v58": "VVCQtsy0Xd4", "v59": "dE6MVFz0skA", "v60": "4kijW7qVeWQ", "v61": "eLh49GpKGqs", "v62": "THCwX0G4UHk", "v63": "vss_i1MkUvQ", "v64": "ppGibOtTNEs", "v65": "RU9nRJpO15E", "v66": "ZPhCS75or2E", "v67": "-XU7JRY3xJM", "v68": "qfdMe0oWpEA", "v69": "U3p1-_onmGA", "v70": "ToKWuOVOQrY", "v71": "5L96mxKWoEQ", "v72": "QmyxonCKDhw", "v73": "lHjS1TbYnFY"}""")

def liga_curtos(h):
    """Põe o link do YouTube nos vídeos curtos que ainda estavam sem ele (artigos e página /videos/)."""
    def cel(m):
        c, v = m.group(0), m.group(1)
        if v not in YT_CURTOS or 'youtube.com/' in c: return c
        return c[:-6] + f'<span style="font-size:.78rem;display:block;margin-top:.2rem;line-height:1.4"><a href="https://www.youtube.com/shorts/{YT_CURTOS[v]}" rel="noopener">YouTube</a></span></div>'
    h = re.sub(r'<div style="flex:0 0 150px;max-width:150px;text-align:center"><a href="[^"]*/videos/#(v\d+)">.*?</div>', cel, h, flags=re.S)
    def sec(m):
        c, v = m.group(0), m.group(1)
        if v not in YT_CURTOS or 'youtube.com/' in c: return c
        return c.replace('</div></section>', f'<p style="margin:.3rem 0 0;font-size:.85rem">Assista em: <a href="https://www.youtube.com/shorts/{YT_CURTOS[v]}" rel="noopener">YouTube</a></p></div></section>')
    return re.sub(r'<section id="(v\d+)".*?</section>', sec, h, flags=re.S)

def bloco(h):
    q, r = tema_de(h)
    url = YT + '/search?query=' + urllib.parse.quote(q)
    c = lambda href, rot, txt: f'<a class="rede27-c" href="{href}" rel="noopener"><span class="rede27-r">{rot}</span><span class="rede27-t">{txt}</span></a>'
    return ('<!-- redes-2027 --><h2 class="rede27-h" id="redes-e-videos">Este tema nas redes e em vídeo</h2>' + player(*video_de(h)) + '<div class="rede27-g">'
        + c(url, 'YouTube · vídeos', f'Vídeos sobre {r} no canal')
        + c('https://www.instagram.com/robison.psicologo/', 'Instagram · @robison.psicologo', 'Uma explicação nova por dia, em vídeo')
        + c('https://www.linkedin.com/in/robisonperitoforense/', 'LinkedIn · newsletter', 'Psicologia Jurídica e Forense: três análises por semana para advogados')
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
 '<a href="https://www.kwai.com/@robisonsouza.perito" rel="noopener">Kwai</a>'
 '<a href="https://pt.slideshare.net/rbsperitoempsicologi" rel="noopener">SlideShare</a>'
 '<a href="https://orcid.org/0009-0004-3806-666X" rel="noopener">ORCID</a>'
 '<a href="https://x.com/robisonpsicolog" rel="noopener">X</a>'
 '<a href="https://bsky.app/profile/robisonpsicologo.bsky.social" rel="noopener">Bluesky</a>'
 '<a href="https://robisonsouzaperito.wordpress.com" rel="noopener">WordPress</a>'
 '<a href="https://linktr.ee/robisonsouza.perito" rel="noopener">Linktree</a>'
 '<a href="/videos/">V&iacute;deos</a>'
 '<a href="https://www.google.com/maps/place/?q=place_id:ChIJqWcXDiu1zZQR8bblca5RhKc" rel="noopener">Avalia&ccedil;&otilde;es no Google</a></div>')

SAME = ["https://www.instagram.com/robison.psicologo/", "https://www.instagram.com/robisonsouza.peritoforense/",
 "https://www.youtube.com/@robisonsouza.peritoforense", "https://www.linkedin.com/in/robisonperitoforense/",
 "https://www.linkedin.com/company/robison-perito-forense/", "https://www.facebook.com/robison.psicologo",
 "https://www.facebook.com/profile.php?id=61597257926867", "https://www.tiktok.com/@robisonsouza.perito",
 "https://www.threads.com/@robisonsouza.peritoforense", "https://br.pinterest.com/robisonsouzaperitoforense/",
 "https://medium.com/@robisonsouzaperito", "https://robisonsouza.substack.com",
 "https://pt.quora.com/profile/Robison-Souza-1", "https://robison-psicologo036800.jusbrasil.com.br/",
 "https://lattes.cnpq.br/3674694446987973", "https://orcid.org/0009-0004-3806-666X",
 "https://www.kwai.com/@robisonsouza.perito", "https://pt.slideshare.net/rbsperitoempsicologi",
 "https://linktr.ee/robisonsouza.perito", "https://www.doctoralia.com.br/perfil/robison-de-souza-alves-pereira",
 "https://independent.academia.edu/RobisondeSouzaAlvesPereira", "https://bsky.app/profile/robisonpsicologo.bsky.social",
 "https://x.com/robisonpsicolog", "https://robisonsouzaperito.wordpress.com"]

def aplicar(h):
    if '<section class="rede27"' in h:
        h = re.sub(r'<!-- redes-2027 -->.*?<!-- /redes-2027 -->', '', h, flags=re.S)
        i = h.find('<section class="rede27"'); j = h.find('</section>', i)
        if j > 0: h = h[:j] + bloco(h) + h[j:]
    h = re.sub(r'<div class="rd27-perfis">.*?</div>', lambda m: PERFIS, h, count=1, flags=re.S)
    h = liga_curtos(h)
    def fix_same(m):
        atuais = re.findall(r'"([^"]+)"', m.group(1))
        sites = [u for u in atuais if not any(x in u for x in ('instagram','youtube','linkedin','facebook','tiktok','threads','pinterest','medium','substack','quora','jusbrasil','lattes')) and u not in SAME]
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
