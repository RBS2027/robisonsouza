# -*- coding: utf-8 -*-
"""Trava dos erros já corrigidos (ordem do Robison, 28/12/2026: "Tudo que corrigimos hoje aprenda para não errar de novo!").
Cada linha: o que procurar, o que está certo. Artigo da fila com um destes erros não é publicado (qualidade_texto.py usa esta lista).
Uso: python3 scripts/erros_conhecidos.py [arquivos]; sem arquivos, confere o site todo. Erro novo achado = linha nova aqui, nos cinco sites."""
import re, sys, glob, html
E = [
 (r'participação expressa do assistente técnico no ato', 'assistente não participa do ato; perguntas vão ao juiz, em bloco (Lei 13.431, art. 12, IV)'),
 (r'O perito não avalia a parte contrária|perito não avalia quem não é seu avaliando', 'quem não avalia as partes é o assistente técnico; perito: Res. CFP 8/2010, art. 7º'),
 (r'CPC, art\. 470; CPP|art\. 465, ?§ ?1º, III, e 470', 'art. 470 é o juiz indeferindo quesito; quesito das partes é art. 465, § 1º, III'),
 (r'arts\. 6º a 13\) e vede|arts\. 8º a 11 da Res', 'Res. CFP 6/2019: laudo é art. 13; parecer, art. 14'),
 (r'laudo[^.<]{0,60}\(Res(\.|olução) CFP (nº )?0?6/2019, art\. 1[12]\b', 'laudo é art. 13 da Res. CFP 6/2019'),
 (r'grava[^.<]{0,50}\(art\. 12, V\)|art\. 12, V e VI\)', 'gravação é Lei 13.431, art. 12, VI'),
 (r'TL;DR', 'usar "Em resumo"'),
 (r'pelo o\b|\bde o tribunal de', 'português'),
 (r'casos acompanhados por Robison', 'não citar casos dele'),
 (r'mas a manifestação preclui', 'dizer que o prazo é comum, de 15 dias'),
 (r'(15|[Qq]uinze) dias (da|após a) nomeação', 'o prazo conta da intimação da nomeação (CPC, art. 465, § 1º)'),
 (r'ECA, art\. 161, ?§ ?1º', 'perícia ou estudo na perda do poder familiar é ECA, art. 157, § 1º'),
 (r'pode (determinar|declarar) a suspensão da autoridade parental', 'suspensão da autoridade parental foi revogada pela Lei 14.340/2022'),
 (r'[Mm]ulta de até 20% da renda', 'não existe na Lei 12.318'),
 (r'ADI 4\.983', 'ADI 4.983 é a da vaquejada; religião afro-brasileira é RE 494.601'),
 (r'299/2019[^.<]{0,40}(foi )?revogada|revogou a Res[^.<]{0,20}299/2019', 'a Res. CNJ 299/2019 continua em vigor'),
 (r'por analogia e por força da Res', 'não é base para ouvir criança em ação sem violência'),
 (r'Lei Maria da Penha (veda|proíbe) a (guarda )?compartilhada', 'é o CC, art. 1.584, § 2º (Lei 14.713/2023)'),
 (r'neste tipo de ação — ["“&]', 'título do artigo colado no meio da frase'),
 (r'mesma validade do ato presencial', 'não há norma que diga isso'),
 (r'é feita integralmente online', 'online ou presencial'),
 (r'obra seminal de Jorge Trindade', 'a autora é Lila Spadoni'),
 (r'A escola não deve entregar registros', 'CC, art. 1.584, § 6º: a escola deve informar qualquer dos pais'),
 (r'ECA, arts?\. 143 e 247', 'tratam de ato infracional; sigilo da vítima é Lei 13.431, art. 5º, XIV, e art. 12, § 6º'),
 (r'leitura preliminar em 48 horas|em 48 horas há uma leitura', 'promessa retirada por ordem dele'),
 (r'análise gratuita|gratuitamente a an', 'nunca oferecer serviço sem custo'),
 (r'<meta name="description" content="[^"]*(…|\.\.\.|,\.)"', 'descrição cortada'),
 (r'youtube-nocookie\.com/embed/(?!BQcNbcM_h_o)', 'vídeo antigo; usar o vídeo novo (videos_todos.py)'),
]
C = [(re.compile(a), a, b) for a, b in E]
def erros(h):
    t = html.unescape(h); return [f'{m.group(0)[:60]} -> {b}' for r, a, b in C for m in [r.search(t)] if m]
if __name__ == '__main__':
    n = 0
    for f in sys.argv[1:] or sorted(glob.glob('**/index.html', recursive=True)):
        for x in erros(open(f, encoding='utf-8').read()): n += 1; print(f, '|', x)
    print('erros conhecidos', n); sys.exit(1 if n else 0)
