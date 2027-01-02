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
 (r'(?:[Ss]em|[Nn]ão tem|nem) (?:contato com|atendimento à|atender) [^.()]{3,90}\((?:<a [^>]*>)?Res(?:olução|\.) CFP (?:nº )?0?8/2010(?:</a>)?\)', 'a Res. CFP 8/2010 não proíbe contato; escrever "sem avaliar a criança (Resolução CFP nº 08/2010, art. 8º)"'),  # 29/12/2026, conferido na fonte
 (r'assistente técnico no momento da admissão da prova', 'o CPP, art. 159, § 3º, não fixa momento para indicar assistente; quesitos até o ato da diligência (art. 176)'),  # 29/12/2026, conferido na fonte
 (r'(?:veda|vedação de|impugnar(?: qualquer)?|impugnação de) laudo derivado|Laudo derivado d[eo] depoimento especial(?: é vedado|</td>)', 'a Res. 16/2026, art. 4º, § 7º, veda relatório ou estudo psicológico decorrente da entrevista'),  # 29/12/2026, conferido na fonte
 (r'dentro dos dados e da competência', 'Res. CFP 6/2019, art. 13: dados e demanda'),  # 29/12/2026, conferido na fonte
 (r'ultrapassa a competência \((?:CPC, art\. 473|art\. 13 da Res)', 'CPC, art. 473, § 2º: limites da designação'),  # 29/12/2026, conferido na fonte
 (r'não conclui sobre fato \(Res\. CFP 0?6/2019', 'o art. 14 diz o que é parecer: responde a uma questão técnica'),  # 29/12/2026, conferido na fonte
 (r'fontes e limites de cada inferência', 'Res. CFP 6/2019, art. 13, §§ 4º e 5º: procedimentos e nada sem sustentação em fatos ou teorias'),  # 29/12/2026, conferido na fonte
 (r'intimação da nomeação (?:do perito )?ou da determinação|Em ambos os casos a parte pode indicar assistente|Em ambas, a parte tem 15 dias', 'CPC, art. 465, § 1º: o prazo é da intimação da nomeação do perito; equipe do tribunal: pedir a mesma oportunidade'),  # 29/12/2026, conferido na fonte
 (r'como cada um se conduz em relação à criança', 'Lei 12.318, art. 5º, § 1º: como a criança se manifesta sobre a acusação contra genitor'),  # 29/12/2026, conferido na fonte
 (r'privado de liberdade — salvo se contrária', 'o ECA, art. 19, § 4º, não tem essa ressalva; motivo grave é CC, art. 1.586'),  # 29/12/2026, conferido na fonte
 (r'assistente técnico ao lado da parte que o indicou', 'Res. 16/2026, art. 5º, § 3º: auxilia a parte'),  # 29/12/2026, conferido na fonte
 (r'\(ECA, arts\. (?:112 e 186|186 e 112)\)', 'quesitos: regras gerais da legislação processual (ECA, art. 152)'),  # 29/12/2026, conferido na fonte
 (r'acesso ao material da perícia \(art\. 466|Material bruto \(art\. 466', 'CPC, art. 466, § 2º: acesso às diligências e aos exames'),  # 29/12/2026, conferido na fonte
 (r'bloco único de perguntas|em bloco único (?:ao|via) ', 'Res. 16/2026, art. 5º, § 4º: em bloco, de preferência único'),  # 29/12/2026, conferido na fonte
 (r'enviado (?:pela Câmara (?:dos Deputados )?)?ao Senado em (?:11/11|novembro)', 'PL 2.812/2022: remetido ao Senado em 15/12/2026'),  # 29/12/2026, conferido na fonte
 (r'base também do modelo brasileiro PBEF|NICHD e derivados, como o Protocolo Brasileiro', 'o Protocolo Brasileiro foi adaptado do NCAC'),  # 29/12/2026, conferido na fonte
 (r'(?:[Rr]esposta|[Rr]etorno|[Rr]espondo|[Rr]etornamos|[Aa]valiação inicial(?: sai)?)(?: ao escritório)?(?: sai| chega)? em (?:até )?24 ?(?:horas|h\b)(?!["”])', 'ordem dele, 29/12/2026: não prometer resposta em 24 horas'),
 (r'10% de desconto|R\$ ?4\.860', 'ordem dele, 29/12/2026: sem desconto nos sites (Código de Ética, art. 20)'),
 (r'bloqueio emocional impedir a conclusão, o ato pode ser|pode ser (?:remarcado|reagendado) se um bloqueio emocional', 'Decreto 9.603/2018, art. 26, § 3º: deve ser remarcado'),  # 02/01/2027, conferido na fonte
 (r'(?:cena|imagem) de sexo explícito ou pornográfica', 'ECA, arts. 241-A, 241-B e 241-E, na redação da Lei 15.487/2026: registro de violência sexual contra criança ou adolescente'),  # 02/01/2027, conferido na fonte
 (r'(?:assinar o parecer|atuar no meu processo)\?(?:</[a-z]+>)*\s*<[a-z]+>\s*Não é recomendável', 'Res. CFP 8/2010, art. 10: é vedado ao psicoterapeuta atuar como perito ou assistente técnico de quem atende'),  # 02/01/2027, conferido na fonte
 (r'"description": ?""[^,}\s]', 'aspas sem escape na descrição do JSON-LD: o Google não lê o bloco; escrever \\" dentro do texto'),  # 02/01/2027, achado em 3 artigos da fila
 (r'((?:Código|Lei|Decreto|Resolução|Constituição|Estatuto)[^<>,()]{2,50}), ?<a [^>]*>\1</a>', 'nome da norma repetido: deixar só o nome com o link'),  # 02/01/2027, achado em 2 artigos da fila
]
C = [(re.compile(a), a, b) for a, b in E]
def erros(h):
    t = html.unescape(h); return [f'{m.group(0)[:60]} -> {b}' for r, a, b in C for m in [r.search(t)] if m]
if __name__ == '__main__':
    n = 0
    for f in sys.argv[1:] or sorted(glob.glob('**/index.html', recursive=True)):
        for x in erros(open(f, encoding='utf-8').read()): n += 1; print(f, '|', x)
    print('erros conhecidos', n); sys.exit(1 if n else 0)
