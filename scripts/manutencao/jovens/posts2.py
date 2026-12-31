import json,posts1
P=[
('parou-de-estudar-da-para-voltar','parou-de-estudar-como-voltar-pela-eja-e-pelo-encceja','Parou de estudar? Dá para voltar',
 'Parou de estudar? Dá para voltar. A EJA é a escola pública para jovens e adultos, e o Encceja é uma prova sem taxa que pode dar o certificado: a partir dos 15 anos no fundamental e dos 18 no médio (LDB, arts. 37 e 38). Comece o ano com esse passo.',
 'Está internado ou preso e quer estudar? Existe o Encceja PPL, e quem inscreve é a unidade. Peça ao responsável pedagógico. Passou só em uma parte? Ela conta.',
 'Tem alguém em casa que parou de estudar? Vá junto até a escola pública mais perto e pergunte sobre a EJA. Companhia no primeiro dia ajuda muito.',['Encceja','EJA','voltar a estudar'],'#Encceja #EJA #Recomeço'),
('quer-trabalhar-e-nao-sabe-por-onde-comecar','jovem-com-passagem-pela-justica-como-conseguir-trabalho','Quer trabalhar? Por onde começar',
 'Quer trabalhar e não sabe por onde começar? Carteira digital, currículo de uma folha e vaga de aprendiz. Quem cumpre medida socioeducativa também tem vaga de aprendiz prevista na lei (CLT, art. 429, § 2º).',
 'Vai a uma entrevista? Chegue no horário, fale a verdade e peça uma chance. Antes dos 18, nada de trabalho noturno, perigoso ou insalubre (Constituição, art. 7º, XXXIII).',
 'Ouviu um "não"? Faz parte da busca. Ponha uma meta que dependa só de você, como entregar cinco currículos por semana. E desconfie de vaga que cobra taxa.',['primeiro emprego','jovem aprendiz','carteira de trabalho digital'],'#PrimeiroEmprego #JovemAprendiz #Recomeço'),
('defensoria-publica-como-ser-atendido','defensoria-publica-como-ser-atendido-e-o-que-levar','Não pode pagar advogado? Procure a Defensoria',
 'Precisa de advogado e não pode pagar? A Defensoria Pública é um direito seu (Constituição, art. 134). Leve documento, comprovante de renda e o número do processo. Não entendeu? Pergunte de novo, até entender.',
 'Está preso ou internado? A Defensoria também atua lá dentro, e a família pode procurar o atendimento (Lei Complementar 80/1994, art. 4º, XVII). A conversa com o defensor é reservada.',
 'Para a família: leve à Defensoria o nome completo, a data de nascimento, o nome da mãe e o local em que a pessoa está. Isso adianta o atendimento.',['Defensoria Pública','advogado','direito de defesa'],'#DefensoriaPublica #DireitoDeDefesa #Recomeço'),
('ja-cumpriu-a-pena-o-que-aparece-na-ficha','ja-cumpri-a-pena-o-que-aparece-nos-antecedentes-criminais','Já cumpriu a pena? O que aparece na ficha',
 'Já cumpriu a pena? A certidão comum não pode mostrar a condenação, com as exceções da lei (LEP, art. 202). Apareceu mesmo assim? Procure a defesa e peça a correção.',
 'Dois anos depois do fim da pena, quem cumpre os requisitos pode pedir a reabilitação, que garante o sigilo dos registros (Código Penal, arts. 93 e 94). E antes dos 18 anos, o nome é ato infracional: não é condenação criminal.',
 'O passado não precisa decidir o seu futuro. Se perguntarem no trabalho, responda curto, sem mentir e sem se diminuir, e volte para o que você sabe fazer.',['antecedentes criminais','reabilitação criminal','execução penal'],'#AntecedentesCriminais #ReabilitacaoCriminal #Recomeço'),
('a-saidinha-acabou-o-que-a-lei-diz','saidinha-acabou-o-que-diz-a-lei-da-saida-temporaria','A saidinha acabou? O que a lei diz hoje',
 'A saidinha acabou? Desde 2024, a saída temporária prevista em lei é só para estudo: curso profissionalizante, ensino médio ou superior, no semiaberto (LEP, art. 122, II). Quem autoriza é o juiz.',
 'O crime foi antes da mudança de 2024? A discussão ainda está no STF (Tema 1.381). Pergunte ao advogado ou ao defensor qual regra vale para o seu caso. Conseguiu sair? Respeite o horário e as condições.',
 'Para a família: a cadeira vazia pesa mais nas datas especiais. Fale com as crianças com palavras simples e verdadeiras, e mantenha o contato pelos caminhos permitidos. Estudar é hoje o caminho previsto para a saída.',['saída temporária','saidinha','Lei 14.843/2024'],'#SaidaTemporaria #ExecucaoPenal #Recomeço')]
H={'a':['11:40']*5,'b':['16:20']*5,'d':['13:10']*5,'e':['17:40']*5}
for b,h,i in posts1.gera(P,H,lambda i:f'2027-01-{i+1:02d}'):
    if 'pinterestData' in i and len(i['text'])>500: print('PIN>500')
    print(b,i['publicationDate']['dateTime'],len(i['text'])); print(json.dumps(i,ensure_ascii=False))
