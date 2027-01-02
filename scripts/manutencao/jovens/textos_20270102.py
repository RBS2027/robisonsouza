# -*- coding: utf-8 -*-
from textos import a,T,U,O,LEP
CP='https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm'; LC='https://www.planalto.gov.br/ccivil_03/leis/l7210compilado.htm'
DF='https://www.tjdft.jus.br/informacoes/execucoes-penais/vepera/informacoes/regime-aberto-em-prisao-domiciliar'
VAG='https://www.cnj.jus.br/wp-content/uploads/2022/03/manual-central-de-regulacao-de-vagas-1.pdf'
ESC='https://www.cnj.jus.br/wp-content/uploads/2021/04/folder_escritorio_social-1.pdf'
A={}
A['regime-semiaberto-e-regime-aberto-o-que-muda-na-rotina']=dict(video='a-saidinha-acabou-o-que-a-lei-diz',zap='regime semiaberto e regime aberto',tit='Regime semiaberto e regime aberto: o que muda na rotina',
h1='Regime semiaberto e regime aberto: o que muda na sua rotina',
desc='Regime semiaberto e aberto: onde você dorme, se pode trabalhar, estudar e viajar, o que faz voltar de regime e como organizar a primeira semana.',
resumo=f'No semiaberto, você ainda cumpre a pena em uma unidade, mas pode haver trabalho e estudo fora, com autorização. No aberto, você trabalha ou estuda sem vigilância durante o dia e fica recolhido à noite e nas folgas ({a(CP,"Código Penal")}, arts. 35 e 36). Nos dois, o que vale na prática é a decisão do juiz no seu processo. Leia essa decisão com a defesa.',
sec=[
('diferenca','A diferença, em uma tabela',[
'<p>Mudar de regime mexe com a hora de dormir, o emprego, a família e a cabeça. Os dois regimes são de pena de adulto:</p>',
T(['Dúvida','Semiaberto','Aberto'],[
['Onde se cumpre','Colônia agrícola, industrial ou lugar parecido','Casa do albergado ou outro lugar adequado. Em algumas cidades, o juiz autoriza cumprir em casa'],
['Trabalho','Durante o dia, na unidade. Fora dela, com autorização','Fora e sem vigilância, nos horários marcados'],
['Estudo','Pode haver curso fora, com autorização. Há crimes em que a lei não permite','Pode estudar fora'],
['Noite e folga','Na unidade','Recolhido no lugar que o juiz definiu'],
['Viagem','Só com autorização','Só sai da cidade com autorização do juiz']]),
'<p><strong>Tem menos de 18 anos?</strong> Semiaberto não é a mesma coisa que semiliberdade. Veja <a href="/medida-socioeducativa-como-funciona-e-como-recomecar/">como funciona a medida socioeducativa</a>.</p>']),
('semiaberto','No semiaberto: trabalho e estudo',[
f'<p>Para trabalhar fora, é preciso ter autorização. A {a(LC,"Lei de Execução Penal")} olha aptidão, disciplina e responsabilidade, e também fala em tempo mínimo de pena (art. 37). Pergunte à defesa como isso se aplica a você.</p>',
'<p><strong>Atenção a um limite.</strong> Desde 2024, a lei não permite saída temporária (a que hoje serve para estudar fora) nem trabalho externo sem vigilância direta para quem cumpre pena por crime hediondo ou com violência ou grave ameaça contra pessoa (art. 122, § 2º). Se o crime foi antes dessa mudança, a defesa precisa analisar qual regra vale. Veja <a href="/saidinha-acabou-o-que-diz-a-lei-da-saida-temporaria/">a lei da saída temporária</a>.</p>',
'<p>Trabalho e estudo também podem diminuir a pena (art. 126):</p>',
U('a cada 3 dias de trabalho, 1 dia a menos;',
'a cada 12 horas de estudo, divididas em pelo menos 3 dias, 1 dia a menos;',
'no regime aberto, a lei prevê o desconto pelo estudo, e não pelo trabalho (§ 6º).'),
'<p>Você tem direito a receber a relação dos seus dias descontados (art. 129, § 2º). Peça e guarde.</p>']),
('aberto','No aberto: as quatro regras que valem para todos',[
'<p>O regime aberto se apoia na sua autodisciplina. A lei fixa quatro condições obrigatórias (art. 115):</p>',
O('ficar no lugar definido durante o repouso e nos dias de folga;',
'sair para o trabalho e voltar nos horários marcados;',
'não sair da cidade onde mora sem autorização do juiz;',
'ir ao juízo informar e justificar as suas atividades, quando for chamado.'),
f'<p>O juiz pode somar outras, como a tornozeleira. A regra do seu amigo pode não ser a sua. No {a(DF,"Distrito Federal, no aberto cumprido em casa")}, a pessoa fica em casa da meia-noite às 5 horas e se apresenta a cada dois meses. Nos dois primeiros meses, também fica em casa aos domingos e feriados. Em outro lugar, pode ser diferente.</p>',
'<p>Vai mudar de turno, de emprego ou de endereço? O juiz pode alterar as condições, e você pode pedir isso (art. 116). Peça antes e espere a resposta. Até lá, vale a regra antiga.</p>']),
('progressao','Quando dá para passar para o regime seguinte',[
f'<p>A mudança depende de tempo de pena, boa conduta e decisão do juiz, com a defesa ouvida (art. 112). A lei de hoje também pede o exame criminológico; se o crime foi antes da mudança de 2024, isso ainda está em discussão no Supremo. O tempo varia conforme o crime, a data dele e se a pessoa já tinha condenação. Essas regras mudaram de novo em 2026: veja o {a(LC,"texto atual da lei")}.</p>',
'<p>Não confie em conta feita por vídeo ou por colega. Peça o <strong>atestado de pena a cumprir</strong>, que deve ser emitido todo ano (art. 41, XVI), e confira as datas com o defensor.</p>',
'<p>Para entrar no aberto, é preciso estar trabalhando ou mostrar que pode começar logo (art. 114, I). Uma proposta de emprego por escrito, com endereço e horário, ajuda. Há exceções, como gestante, mãe de filho menor ou com deficiência e pessoa com doença grave: a defesa pode pedir a dispensa do trabalho e o aberto em casa (arts. 114 e 117). Veja <a href="/jovem-com-passagem-pela-justica-como-conseguir-trabalho/">como conseguir trabalho</a>.</p>',
f'<p><strong>E se não houver vaga?</strong> Pela Súmula Vinculante 56 do Supremo Tribunal Federal, a falta de lugar adequado não autoriza manter a pessoa em regime mais grave ({a(VAG,"manual do CNJ")}, p. 20). A defesa pode levar isso ao juiz.</p>']),
('voltar','O que pode fazer você voltar de regime',[
'<p>A lei permite a volta a um regime mais rígido nestes casos, entre outros (arts. 50 e 118):</p>',
U('praticar crime doloso, isto é, com intenção;',
'cometer falta grave, como fugir, ter celular na unidade ou descumprir as condições do aberto;',
'chegar perto da casa ou do trabalho da vítima ou da família dela, quando há condenação por violência doméstica contra a mulher e medida protetiva. Proibição de contato se cumpre sempre: <a href="/recebeu-medida-protetiva-o-que-pode-e-o-que-nao-pode-fazer/">veja o que pode e o que não pode</a>;',
'no aberto, deixar de pagar a multa da condenação, quando a pessoa podia pagar. Se você não pode, avise a defesa e comprove.'),
'<p>A falta grave também pode custar até um terço dos dias já descontados (art. 127) e reiniciar a contagem para progredir (art. 112, § 6º). Em caso de crime doloso, falta grave ou descumprimento, você tem direito de ser ouvido antes (art. 118, § 2º).</p>',
'<p><strong>Atrasou ou faltou? Não suma.</strong> No mesmo dia, avise a unidade (semiaberto) ou o fórum (aberto) e fale com a defesa. Guarde o atestado, a passagem ou a declaração do trabalho. Explicar cedo ajuda a defesa a mostrar o que houve. Desaparecer piora a situação.</p>']),
('primeira-semana','A primeira semana, passo a passo',[
O('<strong>Peça uma cópia da decisão.</strong> Marque horários, endereço, datas de apresentação e proibições.',
'<strong>Ponha dois alarmes:</strong> um para a hora de sair de onde você está e outro para a hora de já estar recolhido. Não entre com celular na unidade: é falta grave.',
'<strong>Calcule o caminho,</strong> com folga para o atraso do ônibus.',
'<strong>Monte uma pasta.</strong> Decisão, documentos, declaração de trabalho ou matrícula, comprovantes de apresentação.',
'<strong>Anote dois contatos:</strong> o da defesa e o do fórum ou da unidade.',
'<strong>Combine com a família.</strong> Conte os seus horários a todos.',
'<strong>Tenha uma frase pronta para recusar:</strong> "hoje não dá, tenho horário".'),
f'<p>Precisa de documento, curso, emprego ou apoio? Veja se há um {a(ESC,"Escritório Social")} no seu estado. Ele atende quem saiu, quem está para sair e a família. Participar é escolha sua. Se você ainda está no semiaberto, só vá com autorização. Onde não houver, procure o CRAS.</p>']),
('cabeca','A cabeça também muda de regime',[
'<p>Muita gente espera só alegria e se assusta com o resto: sono ruim, irritação, medo de errar, vergonha do vizinho. Isso pode acontecer com quem viveu sob regras rígidas. Não quer dizer que você vai falhar.</p>',
'<p>Ajuda ter hora para acordar e comer, um passo pequeno por dia e uma pessoa com quem falar a verdade. Se a tristeza ou a ansiedade não passa, procure a unidade básica de saúde ou o CAPS. Se vier vontade de morrer ou de se machucar, ligue 188 a qualquer hora. Se houver risco agora, ligue 192.</p>',
'<p><strong>Para a família:</strong> receba sem cobrar tudo no primeiro dia. Pergunte "como eu ajudo você a cumprir os horários?". A lei também permite que cônjuge e parentes façam pedidos ao juiz da execução (art. 195). A <a href="/defensoria-publica-como-ser-atendido-e-o-que-levar/">Defensoria Pública</a> pode orientar.</p>'])],
faq=[
('Quem está no semiaberto dorme em casa?','Em regra, não. O semiaberto é cumprido em colônia agrícola, industrial ou lugar parecido (Código Penal, art. 33, § 1º). Pode haver decisão diferente, por exemplo, quando falta vaga.'),
('Quem está no regime aberto pode viajar?','Só com autorização do juiz para sair da cidade onde mora (Lei de Execução Penal, art. 115, III). Peça com antecedência, pela defesa, com motivo, datas e endereço.'),
('Perdi o emprego no regime aberto. Volto para a prisão?','A lei não diz que a volta é automática. Avise a defesa logo, conte ao juízo e mostre que está procurando trabalho ou estudando. Quem decide é o juiz, e você tem direito de ser ouvido.'),
('Posso sair à noite no regime aberto?','A regra é ficar recolhido à noite e nos dias de folga (Código Penal, art. 36, § 1º). O horário exato está na sua decisão. Para trabalho ou curso noturno, peça autorização antes. Em emergência de saúde, procure socorro (192), guarde o atestado com o horário e avise a defesa e o fórum assim que puder.'),
('Regime aberto é o mesmo que liberdade?','Não. A pena continua, com condições a cumprir. Cada dia cumprido direito conta, e o descumprimento pode levar a um regime mais rígido.')])
