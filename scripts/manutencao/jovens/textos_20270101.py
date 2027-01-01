# -*- coding: utf-8 -*-
from textos import a,T,U,O,ECA,CAPS
SM='https://www.planalto.gov.br/ccivil_03/leis/leis_2001/l10216.htm'; LD='https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11343.htm'
CON='https://www.gov.br/mdh/pt-br/assuntos/noticias/2024/julho/acolhimento-de-criancas-e-adolescentes-em-comunidades-terapeuticas-e-proibido-ressalta-resolucao-do-conanda'
STJ='https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/13122021-Terceira-Turma-libera-paciente-internado-compulsoriamente-sem-a-concordancia-do-psiquiatra.aspx'
D100='https://www.gov.br/mdh/pt-br/assuntos/noticias/2026/defeso-eleitoral/agosto/disque-100-a-denuncia-pode-ser-anonima-tire-suas-principais-duvidas/'
PL='https://www25.senado.leg.br/web/atividade/materias/-/materia/174758'
A={}
A['internacao-compulsoria-minha-familia-quer-me-internar']=dict(video='quer-parar-de-usar-drogas',zap='internação',tit='Internação compulsória: minha família quer me internar. E agora?',
h1='Minha família quer me internar: o que é internação compulsória e quais são os seus direitos',
desc='Internação compulsória, involuntária ou voluntária: quem decide, quanto tempo dura, quais são os seus direitos e como conversar em casa. Com a lei.',
resumo=f'A sua família pode pedir a internação, mas não decide sozinha: na internação involuntária, um médico precisa autorizar. Na internação compulsória, quem determina é o juiz. Em qualquer caso, ela só cabe quando o tratamento fora do hospital não basta ({a(SM,"Lei 10.216/2001")}, arts. 4º, 6º, 8º e 9º; no uso de drogas, também a {a(LD,"Lei 11.343/2006")}, art. 23-A). Você continua tendo direitos. Se não for emergência, vale procurar antes o CAPS, serviço do SUS que atende sem encaminhamento.',
sec=[
('respire','Antes de tudo, respire',[
'<p>Ouvir "vou te internar" assusta. Pode vir raiva, vergonha, vontade de sair de perto. Tudo isso é compreensível. Quem fala assim muitas vezes também está com medo.</p>',
'<p>Este texto não diz se você deve ou não ser internado. Essa avaliação é de um médico que examine você. Aqui você vê o que a lei garante e o que dá para fazer hoje.</p>',
'<p>Se vier vontade de morrer ou de se machucar, não fique só. Chame um adulto de confiança e ligue 188 (CVV), a qualquer hora. Se houver risco agora, ligue 192.</p>']),
('tipos','Os três tipos de internação',[
'<p>Muita gente chama tudo de "internação compulsória". Na lei, são três situações:</p>',
T(['Tipo','Quem pede ou decide','Como termina'],[
['Voluntária','Você aceita e assina uma declaração. Um médico autoriza','Quando o médico dá alta ou quando você pede por escrito para sair'],
['Involuntária','É sem o seu consentimento. Outra pessoa pede, em geral a família ou o responsável legal, e um médico precisa autorizar','Por decisão do médico ou a partir de pedido da família ou do responsável legal'],
['Compulsória','O juiz determina, com base em laudo médico','Depende do processo. Um defensor ou advogado pode pedir ao juiz que reveja a decisão']]),
'<p>Quando o motivo é o uso de drogas, a internação involuntária dura só o tempo da desintoxicação, com limite de 90 dias (Lei 11.343/2006, art. 23-A, § 5º, III).</p>',
'<p><strong>Não confunda:</strong> a internação por ato infracional é uma medida da Justiça, e não um tratamento. Veja <a href="/medida-socioeducativa-como-funciona-e-como-recomecar/">como funciona a medida socioeducativa</a>.</p>']),
('o-que-a-lei-exige','O que a lei exige na internação por uso de drogas',[
U('<strong>Um médico precisa autorizar.</strong> Só um médico com registro no conselho do estado pode autorizar (art. 23-A, § 2º).',
'<strong>O lugar é de saúde.</strong> Tem de ser unidade de saúde ou hospital geral, com equipe de várias áreas (§ 2º).',
'<strong>É o último recurso.</strong> A internação só é indicada quando o cuidado fora do hospital não é suficiente (§ 6º).',
'<strong>Alguém de fora fica sabendo.</strong> O Ministério Público e a Defensoria Pública devem ser avisados de toda internação e de toda alta em até 72 horas (§ 7º).',
'<strong>Comunidade terapêutica não interna.</strong> A lei proíbe qualquer tipo de internação nesses lugares (§ 9º). Lá, a entrada e a permanência são voluntárias e por escrito, e isolar fisicamente a pessoa é proibido (art. 26-A, II e VI).'),
'<p>Quando o motivo não é o uso de drogas, a regra é a Lei 10.216/2001. Ela exige laudo médico com os motivos (art. 6º). Se a internação for involuntária, o Ministério Público deve ser avisado em até 72 horas (art. 8º, § 1º).</p>']),
('seus-direitos','Os seus direitos durante a internação',[
f'<p>A {a(SM,"lei da saúde mental")} garante (art. 2º, parágrafo único):</p>',
U('ser tratado com humanidade e respeito, sem abuso nem exploração;',
'pedir a presença de um médico, a qualquer hora, para explicar se a internação sem o seu consentimento é mesmo necessária;',
'ter acesso aos meios de comunicação disponíveis;',
'receber informações sobre a sua saúde e o tratamento;',
'ter sigilo sobre o que você conta. Se houver risco grave, a equipe pode precisar agir para proteger você;',
'ser cuidado do jeito menos invasivo possível.')]),
('menos-de-18','Tenho menos de 18 anos. O que muda?',[
f'<p>A proibição de internar em comunidade terapêutica vale para todas as idades. Sobre o acolhimento de adolescentes nesses lugares, a {a(CON,"Resolução 249/2024 do Conanda")}, conselho nacional dos direitos da criança e do adolescente, mandou não acolher menores de 18 anos. O assunto está em debate no Congresso ({a(PL,"PL 1.822/2024")}). Antes de decidir, a família deve perguntar ao Conselho Tutelar ou à Defensoria qual é a regra de hoje.</p>',
'<p>O caminho é a rede de saúde: CAPS infantojuvenil, CAPS AD e, em urgência, hospital geral.</p>',
f'<p>No hospital, você tem direito à companhia de um dos pais ou do responsável o tempo todo ({a(ECA,"ECA")}, art. 12). Se essa pessoa machuca ou ameaça você, conte à equipe de saúde. E, quando se decide uma medida de proteção, você tem direito de ser informado e de ser ouvido (art. 100, parágrafo único, XI e XII).</p>']),
('conversa-em-casa','Como conversar em casa, passo a passo',[
'<p>Se em casa há agressão ou ameaça, não enfrente isso sozinho. Ligue 190 se houver perigo agora. Se você tem menos de 18 anos, procure também o Conselho Tutelar ou o Disque 100.</p>',
O('<strong>Espere a hora calma.</strong> Diga: "quero conversar sobre isso amanhã, com calma".',
'<strong>Pergunte o que preocupa.</strong> "O que você viu que te deixou com medo?" Ouça até o fim.',
'<strong>Diga a sua verdade.</strong> Se está difícil parar ou se você anda sofrendo, falar disso pode abrir outras saídas.',
f'<strong>Proponha um primeiro passo.</strong> "Vamos juntos ao CAPS nesta semana?" O atendimento é {a(CAPS,"sem encaminhamento e sem marcar hora")}. <a href="/quer-parar-de-usar-drogas-como-funciona-o-caps-ad/">Veja como funciona</a>.',
'<strong>Pergunte à equipe sobre a internação.</strong> Quem examina você pode dizer o que é necessário. Alguns CAPS funcionam 24 horas.',
'<strong>Combine dia e hora, e cumpra.</strong> Isso ajuda a reconstruir a confiança.'),
'<p><strong>Um cuidado sério:</strong> não pare de repente, por conta própria, se você bebe muito ou usa calmante todos os dias. Pode ser perigoso. Procure logo o CAPS AD ou a unidade de saúde, para parar com acompanhamento. Desmaio, convulsão, falta de ar ou confusão: ligue 192 na hora.</p>']),
('algo-errado','Fui internado e acho que está errado',[
'<p>Não arrisque a sua saúde saindo por conta própria. Existem caminhos seguros:</p>',
U('pergunte ao médico responsável o motivo, o prazo e o plano de tratamento;',
'se a internação é involuntária, um familiar ou o responsável legal pode pedir o fim ao médico, por escrito (Lei 11.343/2006, art. 23-A, § 5º, IV; Lei 10.216/2001, art. 8º, § 2º);',
'se você é adulto e aceitou a internação, pode pedir por escrito para sair (Lei 10.216/2001, art. 7º). Converse antes com o médico sobre os riscos;',
'peça contato com a Defensoria Pública ou com o Ministério Público. Veja <a href="/defensoria-publica-como-ser-atendido-e-o-que-levar/">como ser atendido pela Defensoria</a>;',
f'em caso de maus-tratos, alguém pode ligar por você para o Disque 100. Funciona 24 horas, e {a(D100,"a denúncia pode ser anônima")}.'),
f'<p>A Justiça pode rever uma internação. Em 2021, o {a(STJ,"Superior Tribunal de Justiça")} liberou um paciente internado contra a recomendação do próprio psiquiatra. Cada caso é um caso.</p>']),
('para-a-familia','Para a mãe, o pai ou quem cuida',[
'<p>O seu medo também merece cuidado. Ameaçar com internação durante a briga costuma afastar. Vá ao CAPS ou à unidade de saúde e conte o que está acontecendo, mesmo que ele ou ela ainda não queira ir.</p>',
'<p>Desconfie de quem oferece buscar a pessoa à força sem avaliação de um médico. Antes de assinar qualquer papel, pergunte o nome e o registro do médico, o endereço, as regras de visita e se o lugar é uma unidade de saúde.</p>',
'<p>Se a internação for mesmo necessária, ela não é o fim da história. Visita, escuta, estudo, trabalho e acompanhamento perto de casa contam muito.</p>'])],
faq=[
('Minha família pode me internar à força?','A família pode pedir, mas um médico precisa autorizar. Quando o motivo é o uso de drogas, ele precisa avaliar o caso, e deve ficar comprovado que não é possível usar outras opções da rede de saúde (Lei 11.343/2006, art. 23-A, § 5º).'),
('Qual é a diferença entre internação involuntária e compulsória?','A involuntária é feita sem o consentimento da pessoa, a pedido de outra, e autorizada por um médico. A compulsória é determinada pela Justiça (Lei 10.216/2001, art. 6º).'),
('Quanto tempo dura a internação involuntária?','Quando o motivo é o uso de drogas, só o tempo da desintoxicação, com limite de 90 dias (Lei 11.343/2006, art. 23-A, § 5º, III). Nos outros casos, termina por decisão do especialista que cuida do tratamento ou por pedido escrito da família ou do responsável legal (Lei 10.216/2001, art. 8º, § 2º).'),
('Podem me internar em uma comunidade terapêutica?','Não. A lei proíbe qualquer tipo de internação nesses lugares (Lei 11.343/2006, art. 23-A, § 9º). Lá, só existe acolhimento, com entrada e permanência voluntárias. Para quem tem menos de 18 anos, procure antes o Conselho Tutelar ou a Defensoria.'),
('Estou com medo e não sei com quem falar. E agora?','Procure um adulto de confiança e o CAPS ou a unidade de saúde do seu bairro. Para conversar em um momento de dor, ligue 188 (CVV), a qualquer hora. Em perigo imediato, ligue 190. Em emergência de saúde, 192.')])
