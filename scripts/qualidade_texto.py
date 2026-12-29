# -*- coding: utf-8 -*-
"""Trava de qualidade do texto (ordem do Robison, 28/12/2026: "para que nunca mais ocorra isso").
Uso: python3 scripts/qualidade_texto.py --fila | --publicados | arquivo.html
publicar.py chama aprovado(html): artigo reprovado nao sai; publica-se o proximo bom da fila."""
import re, sys, os, html, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from erros_conhecidos import erros as _erros  # erros já corrigidos em 28/12/2026: não podem voltar
CLICHE = r'\b(?:fundamental|fundamentais|essencia(?:l|is)|crucia(?:l|is)|robust[oa]s?|indispensáve(?:l|is)|imprescindíve(?:l|is)|estratégic[oa]s?|pilar(?:es)?|primordia(?:l|is)|holístic[oa]s?|verdade real|é importante (?:ressaltar|destacar|notar)|vale (?:ressaltar|destacar)|torna-se vital|nesse cenário|nesse contexto)\b'
VEDADO = {r'perito assistente': 'usar "assistente técnico"', r'(?-i:Perito do TJSP)': 'titulo vedado', r'99740[- ]?2674': 'telefone antigo',
          r'especialista reconhecid[oa] pel[oa] (?:CRP|CFP)': 'titulo vedado', r'(?:consulta|avaliação|análise) (?:inicial )?gratuita': 'nao dizer gratuita',
          r'valores justos e acessíveis': 'frase vedada', r'\{\{(?!DATA)': 'marcador sem preencher', r'lorem ipsum|\[inserir|\[preencher': 'texto de modelo'}
def corpo(t):
    m = re.search(r'<article[^>]*>([\s\S]*?)(?:<!-- rede-2027 -->|<div class="faixa-cta"|<div class="caixa-autor"|</article>)', t)
    b = m[1] if m else t
    b = re.sub(r'<(script|style|svg|aside|figure|figcaption|nav)\b[\s\S]*?</\1>', ' ', b)
    b = re.sub(r'<p class="(?:rbs-|siga-|migalha|editorial)[^>]*>[\s\S]*?</p>', ' ', b)
    b = re.sub(r'<div class="assinatura">[\s\S]*?</div>', ' ', b)
    b = re.sub(r'<(h[1-6]|p)[^>]*>\s*(?:<strong>)?\s*(?:Refer[êe]ncias(?: bibliogr[áa]ficas)?|Fontes(?: oficiais| consultadas)?)\s*:?\s*(?:</strong>)?\s*</\1>[\s\S]*$', ' ', b, flags=re.I)
    b = re.sub(r'</(?:p|li|h\d|td|th|tr|div)>', ' . ', b)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', b))).strip()
def checar(t):
    x = corpo(t); low = x.lower(); w = re.findall(r'[a-zà-úç0-9]+', low); n = len(w); p = []
    if n < 700: p.append(f'texto curto: {n} palavras')
    tk = re.findall(r"[A-Za-zÀ-ú']+", x)
    PT = set('que se o a os as de do da dos das para por e em no na um uma como com ao à é não ou sua seu'.split())
    EN = set('of in for to on from by an is are as at or review journal psychology child children law'.split())
    for i, z in enumerate(tk):
        if z in ('the', 'he', 'she', 'and', 'with', 'which', 'however', 'his', 'her', 'they'):
            v = tk[max(0, i-5):i] + tk[i+1:i+6]
            if sum(q.lower() in PT for q in v) >= 3 and not any(q.lower() in EN - {'as'} for q in v):
                p.append('palavra em ingles no meio do texto: ...' + ' '.join(tk[max(0, i-4):i+5]) + '...'); break
    c = len(re.findall(CLICHE, low)); k = c * 1000 / max(n, 1)
    if k > 9: p.append(f'frases feitas demais: {c} em {n} palavras')
    nome = len(re.findall(r'Robison (?:de )?Souza', x))
    if nome > 4: p.append(f'nome dele {nome} vezes no texto (maximo 4)')
    g = collections.Counter(' '.join(w[i:i+5]) for i in range(n-4))
    ok = ('art', 'lei', 'cpc', 'cpp', '13', 'código')
    r = [(a, q) for a, q in g.most_common(8) if q >= 7 and not any(z in a.split() for z in ok)]
    if r: p.append(f'mesma frase repetida {r[0][1]} vezes: "{r[0][0]}"')
    if not re.search(r'\b[Aa]rt(?:s|igos?)?\.? ?\d|\bLei (?:n[ºo°.]* ?)?\d|Resolução|Decreto|Súmula|CPC|CPP|\bECA\b', x) and not re.search(r'>\s*(?:<strong>)?\s*Refer[êe]ncias|\((?:[A-ZÀ-Ú][^()]{2,60},? )?(?:19|20)\d\d\)', t): p.append('sem nenhuma fonte: nem lei, nem norma, nem referencia')
    for a, m in VEDADO.items():
        if re.search(a, x, re.I): p.append(m)
    p += ['ERRO CONHECIDO: ' + z for z in _erros(t)]
    return p
def aprovado(t): return not checar(t)
if __name__ == '__main__':
    a = sys.argv[1:] or ['--fila']
    fs = sorted(glob.glob('_fila/*/index.html')) if a[0] == '--fila' else sorted(glob.glob('*/index.html') + glob.glob('blog/*/index.html')) if a[0] == '--publicados' else a
    bad = 0
    for f in fs:
        t = open(f, encoding='utf-8').read()
        if a[0] == '--publicados' and ('<article' not in t or '"Article"' not in t and '"BlogPosting"' not in t): continue
        p = checar(t)
        if p: bad += 1; print(f, '|', ' ; '.join(p))
    print(f'QUALIDADE: {len(fs)} lidos, {bad} reprovados'); sys.exit(1 if bad and a[0] != '--publicados' else 0)
