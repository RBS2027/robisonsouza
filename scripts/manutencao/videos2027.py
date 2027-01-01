#!/usr/bin/env python3
"""Vídeos novos (dez/2026) nos cinco sites: seção na página /videos/ e histórias (Web Stories). Idempotente.
Uso, na pasta dos cinco repositórios: python3 robisonsouza/scripts/manutencao/videos2027.py [historias]
Vídeos leves: robisonsouza/assets/videos/2027/. Falas e tempos: videos2027_falas.json."""
import os,re,json,html,sys,subprocess
AQ=os.path.dirname(os.path.abspath(__file__)); H='https://robisonsouza.com.br/assets/videos/2027/'
DOM={'robisonsouza':'robisonsouza.com.br','perito':'peritoempsicologiaforense.com.br','depoimentoespecial':'depoimentoespecial.com.br','estudopsicossocial':'estudopsicossocial.com.br','assistente':'assistente.tec.br'}
GA={'robisonsouza':'G-CFNRCMDJCD','perito':'G-3ZHD80EL5J','depoimentoespecial':'G-9JZ4XB8LZB','estudopsicossocial':'G-2VRJKEKT81','assistente':'G-GPTPJZS0WP'}
F=json.load(open(AQ+'/videos2027_falas.json'))
# nome: (título, base legal, descrição)
V={
'laudo-psicologico-antigo-ainda-vale':('O laudo psicológico tem dois anos: ele ainda vale?','Resolução CFP 06/2019, art. 17; CPC, arts. 477, 480 e 493','O que fazer quando a vida da criança mudou depois do laudo.'),
'laudo-assinado-por-quem-nao-e-psicologo':('O laudo foi assinado por quem não é psicólogo?','Lei 4.119/1962, art. 13, § 1º; Resolução CFP 06/2019; Lei 13.431/2017, art. 13','O que conferir na assinatura antes de discutir o conteúdo do documento.'),
'laudo-na-vespera-da-audiencia':('O laudo chegou na véspera da audiência: e agora?','CPC, arts. 282 e 477','As saídas possíveis quando o perito entrega o laudo em cima da hora.'),
'prontuario-psicologico-quem-pode-pedir':('Prontuário psicológico no processo: quem pode pedir?','Resolução CFP 001/2009, art. 5º; CPC, arts. 397 e 404','Quem tem acesso, como pedir ao juiz e o que conferir antes de juntar.'),
'relatorio-da-psicologa-vale-como-laudo':('O relatório da psicóloga da criança vale como laudo?','Resolução CFP 08/2010, arts. 8º e 10','A diferença entre quem cuida e quem avalia, e o que conferir no documento.'),
'cliente-faltou-a-pericia-psicologica':('O cliente faltou à perícia psicológica: o que fazer?','CPC, arts. 378, 379, 469, 473 e 474','O que fazer logo depois da falta, para a prova não sair incompleta.'),
'recesso-forense-2027-o-que-adiantar':('Recesso forense: o que adiantar até 20 de janeiro?','CPC, arts. 220, 465 e 477; CPP, art. 798-A; Lei 13.431/2017, art. 12','O que para, o que continua correndo e o que preparar com o assistente técnico antes de 21 de janeiro.'),
'depoimento-especial-sem-assistente-tecnico-anula':('Depoimento especial sem assistente técnico: isso anula?','STJ, REsp 2.224.903/SP; CPP, arts. 159 e 563','O que o STJ decidiu em outubro de 2026 e por que chamar o assistente técnico antes do ato.'),
'escuta-especializada-vale-como-depoimento-especial-stj':('Escuta especializada vale como depoimento especial?','STJ, AREsp 3.144.975/GO e AREsp 3.099.858/GO; Lei 13.431/2017, arts. 7º, 8º e 11','O que o STJ decidiu em 2026, por que a defesa precisa participar e o que mostrar no pedido.'),
'depoimento-especial-voce-ja-assistiu-ao-video-inteiro':('Depoimento especial: você já assistiu ao vídeo inteiro?','Lei 13.431/2017, art. 12; CPP, art. 159, § 5º, II','O que aparece no vídeo e não no resumo, e como cuidar do sigilo.'),
'duvida-sobre-a-saude-mental-do-acusado':('Dúvida sobre a saúde mental do acusado: o que acontece?','CPP, arts. 149 e 150; Código Penal, art. 26','Quem pode pedir o exame, quando o processo fica suspenso, o prazo e a pergunta central.'),
'inquerito-policial-ja-da-para-ter-assistente-tecnico':('Inquérito policial: já dá para ter assistente técnico?','CPP, arts. 3º-B, XVI, e 159; STJ, RHC 200.979/SP','O que o STJ decidiu, qual é a exceção e o que a defesa ganha ao entrar cedo.'),
'tribunal-do-juri-quem-explica-a-prova-psicologica':('Tribunal do Júri: quem explica a prova psicológica?','CPP, arts. 159, 422, 473 e 479; STJ, AREsp 3.115.023/RS','O papel do assistente técnico no plenário e os dois prazos que decidem se a prova chega aos jurados.'),
'estudo-psicossocial-desfavoravel-da-para-contestar':('Estudo psicossocial desfavorável? Ainda dá para contestar','CPC, arts. 473, 477, 479 e 480','O prazo de 15 dias, as três perguntas ao documento e os pedidos de esclarecimento e de nova perícia.'),
'acusado-de-abuso-o-que-fazer-primeiro':('Foi acusado de abuso e nega? O que fazer primeiro','ECA, art. 17; Lei 13.431/2017, arts. 11 e 12; CPP, art. 159, § 3º','Advogado no mesmo dia, nenhum contato, provas guardadas, nada nas redes e preparo do depoimento especial.'),
'a-saidinha-acabou-o-que-a-lei-diz':('A saidinha acabou? O que a lei diz hoje','Lei de Execução Penal, arts. 122, 123 e 125; Lei 14.843/2024','A saída para estudo, quem fica de fora e quem autoriza.'),
'defensoria-publica-como-ser-atendido':('Precisa de advogado e não pode pagar? Procure a Defensoria','Constituição Federal, art. 134; Lei Complementar 80/1994','Quem atende, o que levar e como a família ajuda quem está preso ou internado.'),
'ja-cumpriu-a-pena-o-que-aparece-na-ficha':('Já cumpriu a pena? O que aparece na sua ficha','Lei de Execução Penal, art. 202; Código Penal, arts. 93 e 94','A certidão depois da pena cumprida e a reabilitação criminal.'),
'parou-de-estudar-da-para-voltar':('Parou de estudar? Dá para voltar','Constituição Federal, art. 208, I; LDB, arts. 37 e 38','EJA e Encceja: idade mínima, inscrição e edição para quem está privado de liberdade.'),
'quer-trabalhar-e-nao-sabe-por-onde-comecar':('Quer trabalhar e não sabe por onde começar?','CLT, arts. 428 e 429; Constituição Federal, art. 7º, XXXIII','Carteira digital, vaga de aprendiz, currículo simples e entrevista.'),
'recebeu-medida-protetiva':('Recebeu medida protetiva? Leia isto antes de tudo','Lei Maria da Penha, arts. 19, 22 e 24-A','O que a ordem proíbe, a pena para quem descumpre e como discordar do jeito certo.'),
'quer-parar-de-usar-drogas':('Quer parar de usar drogas? Por onde começar','Ministério da Saúde · CAPS AD · SUS','O CAPS atende sem encaminhamento e sem marcar consulta. Em emergência, 192.'),
'mandado-de-prisao-em-aberto':('Mandado de prisão em aberto? Respire. Existe um caminho','Constituição Federal, art. 5º; Resolução CNJ 213/2015','A consulta oficial, a conversa com a defesa e o direito de ver um juiz.'),
'tornozeleira-eletronica-o-que-nao-esquecer':('Tornozeleira eletrônica: o que você não pode esquecer','Lei de Execução Penal, arts. 146-C e 146-D','Bateria, defeito, mudança de horário e quando o juiz pode mandar retirar.'),
'medida-socioeducativa-da-para-recomecar':('Medida socioeducativa: dá para recomeçar','ECA, arts. 112, 118 e 119; Lei 12.594/2012, arts. 42, 43 e 52','O plano individual, a reavaliação a cada seis meses e quem pode pedir antes.'),
'pericia-marcada-a-historia-da-doutora-helena':('Perícia marcada? A história da doutora Helena','CPC, arts. 220, 465, 466 e 473','História fictícia: a advogada que usa o fim de ano para se preparar com o assistente técnico antes da perícia psicológica.'),
'depoimento-especial-assistente-tecnico':('Depoimento especial: o que faz o assistente técnico?','Lei 13.431/2017, arts. 8º e 12','O trabalho do psicólogo assistente técnico antes, durante e depois do depoimento especial.'),
'estudo-psicossocial-assistente-tecnico':('Estudo psicossocial: o que faz o assistente técnico?','CPC, art. 465, § 1º, II','Quesitos, reunião técnica com a perita, orientação à família e conferência do laudo.'),
'revisao-criminal-assistente-tecnico':('Revisão criminal: o que faz o assistente técnico?','CPP, arts. 621 e 622','Como o psicólogo assistente técnico examina o relato, as versões e o laudo na revisão criminal.'),
'depoimento-especial-antecipado':('Depoimento especial antecipado: em que casos?','Lei 13.431/2017, art. 11','Os dois casos em que a lei manda antecipar a prova e por que chegar antes faz diferença.'),
'escuta-e-depoimento-especial':('Escuta especializada e depoimento especial são iguais?','Lei 13.431/2017, arts. 7º e 8º','A diferença entre a entrevista na rede de proteção e a oitiva perante a polícia ou o juiz.'),
'saiu-o-laudo-e-agora':('Saiu o laudo. E agora?','CPC, art. 477','O que cabe nos 15 dias: conferir os quesitos, apontar divergências e levar o perito à audiência.'),
'da-para-trocar-o-perito':('Dá para trocar o perito do processo?','CPC, arts. 467 e 468','Os motivos que o CPC aceita e o caminho quando a parte só discorda do resultado.'),
'quando-cabe-revisao-criminal':('Quando cabe a revisão criminal?','CPP, arts. 621, 622 e 626','As três hipóteses do CPP, a ausência de prazo e a vedação de agravar a pena.'),
'assistente-acompanha-a-pericia':('O assistente técnico pode acompanhar a perícia?','CPC, art. 466, § 2º; Resolução CFP 08/2010, art. 2º','O acesso às diligências, o aviso de cinco dias e o cuidado próprio da psicologia.'),
'a-crianca-ouvida-de-novo':('A criança pode ser ouvida de novo?','Lei 13.431/2017, art. 11','A regra da oitiva única e quando a lei admite novo depoimento especial.'),
'disputa-de-guarda':('Disputa de guarda: o que o juiz leva em conta?','Código Civil, arts. 1.583 e 1.584','A regra, as exceções e o lugar do estudo psicossocial na decisão.'),
'segunda-pericia':('Cabe uma segunda perícia?','CPC, art. 480','Quando cabe, para que serve e o que acontece com o primeiro laudo.'),
'assistente-precisa-ser-neutro':('O assistente técnico precisa ser neutro?','CPC, art. 466, § 1º','De confiança da parte, com fundamento técnico e científico.'),
'quando-chamar-o-assistente':('Quando chamar o assistente técnico?','CPC, arts. 465, 466 e 477; CPP, art. 622','Cinco momentos do processo, da nomeação do perito à revisão criminal.'),
'perito-nomeado-e-agora':('O perito foi nomeado. E agora, o que fazer?','CPC, arts. 465 e 473','Os 15 dias depois da nomeação: conferir o perito, indicar o assistente técnico e apresentar os quesitos.'),
'pericia-sem-aviso':('A perícia pode ser feita sem avisar as partes?','CPC, arts. 466, § 2º, e 474','Quem marca, quem precisa ser avisado e o que fazer quando o aviso não veio.'),
'questionar-a-pericia-criminal':('A perícia criminal pode ser questionada?','CPP, arts. 159, 181 e 182','Quesitos, assistente técnico, perito ouvido em audiência e parecer: os caminhos do CPP.'),
'perito-pode-recusar':('O perito pode recusar a nomeação?','CPC, arts. 157 e 467','O motivo legítimo, o prazo de 15 dias e a nomeação de outro perito.'),
'quem-faz-a-pericia-criminal':('Quem faz a perícia no processo penal?','CPP, arts. 159 e 276','O perito oficial, as duas pessoas idôneas e o lugar do assistente técnico da parte.'),
'laudo-na-alienacao-parental':('Alienação parental: o que a lei exige do laudo?','Lei 12.318/2010, art. 5º','Avaliação ampla, profissional com aptidão comprovada e prazo de 90 dias.'),
'o-caminho-do-relato-2':('Por onde o relato passou antes do juiz?','Lei 13.431/2017, arts. 11 e 12','Quem perguntou, quando e de que forma: o caminho do relato até o depoimento especial.'),
'laudo-o-que-o-cpc-exige':('O laudo psicológico cumpre o CPC?','CPC, arts. 473 e 480','As quatro exigências do CPC para o laudo e o que fazer quando falta alguma.'),
'quem-paga-o-assistente-2':('Quem paga o assistente técnico?','CPC, art. 95','Cada parte paga o assistente técnico que indicou. Veja como fica o perito do juízo.'),
'como-a-crianca-e-ouvida':('Como a criança é ouvida no depoimento especial?','Lei 13.431/2017, art. 12','A livre narrativa, a transmissão em tempo real e as perguntas complementares.'),
'ate-onde-o-perito-vai':('Até onde o perito pode ir no laudo?','CPC, arts. 473 e 479','Os limites da perícia psicológica e a conferência feita pelo assistente técnico.'),
'o-seu-quesito-ajuda':('Seu quesito ajuda ou atrapalha?','CPC, arts. 465, § 1º, e 469','A diferença entre o quesito que fecha a resposta e o que pede o método.'),
'acusado-pode-ter-assistente':('O acusado pode ter assistente técnico?','CPP, art. 159, §§ 3º a 6º','Quando a defesa pode indicar assistente técnico no processo criminal e o que ele examina.'),
'parecer-as-cinco-partes':('O parecer psicológico está completo?','Resolução CFP 06/2019, art. 14','As cinco partes do parecer psicológico e a diferença entre parecer e laudo.'),
'o-que-protege-a-crianca':('O que protege a criança no depoimento especial?','Lei 13.431/2017, arts. 9º, 10 e 12','As garantias da lei e a conferência de cada uma no vídeo do depoimento especial.')}
LISTA={'robisonsouza':list(V),
'perito':['pericia-marcada-a-historia-da-doutora-helena','perito-pode-recusar','questionar-a-pericia-criminal','perito-nomeado-e-agora','quem-faz-a-pericia-criminal','da-para-trocar-o-perito','segunda-pericia','assistente-acompanha-a-pericia','saiu-o-laudo-e-agora','ate-onde-o-perito-vai','laudo-o-que-o-cpc-exige','laudo-na-alienacao-parental','o-seu-quesito-ajuda','parecer-as-cinco-partes','quem-paga-o-assistente-2'],
'depoimentoespecial':['depoimento-especial-antecipado','questionar-a-pericia-criminal','depoimento-especial-assistente-tecnico','escuta-e-depoimento-especial','a-crianca-ouvida-de-novo','quando-cabe-revisao-criminal','como-a-crianca-e-ouvida','o-caminho-do-relato-2','o-que-protege-a-crianca','acusado-pode-ter-assistente','revisao-criminal-assistente-tecnico'],
'estudopsicossocial':['pericia-marcada-a-historia-da-doutora-helena','perito-nomeado-e-agora','pericia-sem-aviso','estudo-psicossocial-assistente-tecnico','disputa-de-guarda','saiu-o-laudo-e-agora','segunda-pericia','assistente-acompanha-a-pericia','o-seu-quesito-ajuda','laudo-na-alienacao-parental','laudo-o-que-o-cpc-exige','ate-onde-o-perito-vai'],
'assistente':['pericia-marcada-a-historia-da-doutora-helena','perito-nomeado-e-agora','pericia-sem-aviso','questionar-a-pericia-criminal','quando-chamar-o-assistente','assistente-precisa-ser-neutro','assistente-acompanha-a-pericia','saiu-o-laudo-e-agora','da-para-trocar-o-perito','segunda-pericia','quem-paga-o-assistente-2','parecer-as-cinco-partes','o-seu-quesito-ajuda','laudo-o-que-o-cpc-exige','acusado-pode-ter-assistente','depoimento-especial-assistente-tecnico','estudo-psicossocial-assistente-tecnico','revisao-criminal-assistente-tecnico']}
# histórias: cada tema num site só, com o artigo de destino
HIST={'robisonsouza':{'quem-faz-a-pericia-criminal':'/assistente-tecnico-criminal/','revisao-criminal-assistente-tecnico':'/parecer-psicologico-para-revisao-criminal/','laudo-na-alienacao-parental':'/assistente-tecnico-em-alienacao-parental-e-violencias/','acusado-pode-ter-assistente':'/assistente-tecnico-criminal/','quando-cabe-revisao-criminal':'/parecer-psicologico-para-revisao-criminal/'},
'perito':{'perito-pode-recusar':'/nomeacao-do-perito-pelo-juiz-criterios-de-escolha-e-rodizio/','questionar-a-pericia-criminal':'/contra-laudo-em-pericia-criminal-passo-a-passo-da-contestacao-tecnica/','da-para-trocar-o-perito':'/impedimento-e-suspeicao-do-perito-judicial-hipoteses-previstas-no-cpc/','ate-onde-o-perito-vai':'/o-dever-de-fundamentacao-cientifica-do-laudo-pericial/','laudo-o-que-o-cpc-exige':'/erros-metodologicos-que-invalidam-o-laudo-psicologico/'},
'depoimentoespecial':{'depoimento-especial-antecipado':'/o-que-e-depoimento-especial/','escuta-e-depoimento-especial':'/escuta-especializada/','a-crianca-ouvida-de-novo':'/o-que-e-depoimento-especial/','depoimento-especial-assistente-tecnico':'/assistente-tecnico/','como-a-crianca-e-ouvida':'/o-que-e-depoimento-especial/','o-caminho-do-relato-2':'/analise-de-entrevista-forense/','o-que-protege-a-crianca':'/o-que-e-depoimento-especial/'},
'estudopsicossocial':{'disputa-de-guarda':'/guarda-no-estudo-psicossocial/','estudo-psicossocial-assistente-tecnico':'/assistente-tecnico-estudo-psicossocial/','o-seu-quesito-ajuda':'/quais-perguntas-sao-feitas-no-estudo-psicossocial/'},
'assistente':{'perito-nomeado-e-agora':'/como-indicar-assistente-tecnico/','pericia-sem-aviso':'/assistente-tecnico-pode-acompanhar-a-pericia/','quando-chamar-o-assistente':'/prazos-do-assistente-tecnico/','assistente-precisa-ser-neutro':'/como-indicar-assistente-tecnico/','assistente-acompanha-a-pericia':'/assistente-tecnico-pode-acompanhar-a-pericia/','segunda-pericia':'/nova-pericia-psicologica/','saiu-o-laudo-e-agora':'/prazos-do-assistente-tecnico/','quem-paga-o-assistente-2':'/honorarios/','parecer-as-cinco-partes':'/parecer-do-assistente-tecnico/'}}
e=html.escape; slug=lambda n:re.sub('-2$','',n)
def iso(n): return 'PT%dS'%round(F[n]['dur'])
N28={'perito-nomeado-e-agora','pericia-sem-aviso','questionar-a-pericia-criminal','perito-pode-recusar','quem-faz-a-pericia-criminal'}
DIAS={'laudo-psicologico-antigo-ainda-vale':'2027-01-01','laudo-assinado-por-quem-nao-e-psicologo':'2027-01-01','laudo-na-vespera-da-audiencia':'2026-12-31','prontuario-psicologico-quem-pode-pedir':'2026-12-31','relatorio-da-psicologa-vale-como-laudo':'2026-12-31','cliente-faltou-a-pericia-psicologica':'2026-12-31','recesso-forense-2027-o-que-adiantar':'2026-12-31','depoimento-especial-sem-assistente-tecnico-anula':'2026-12-31','escuta-especializada-vale-como-depoimento-especial-stj':'2026-12-31','depoimento-especial-voce-ja-assistiu-ao-video-inteiro':'2026-12-31','duvida-sobre-a-saude-mental-do-acusado':'2026-12-31','inquerito-policial-ja-da-para-ter-assistente-tecnico':'2026-12-31','tribunal-do-juri-quem-explica-a-prova-psicologica':'2026-12-31','estudo-psicossocial-desfavoravel-da-para-contestar':'2026-12-31','acusado-de-abuso-o-que-fazer-primeiro':'2026-12-31','a-saidinha-acabou-o-que-a-lei-diz':'2026-12-31','defensoria-publica-como-ser-atendido':'2026-12-31','ja-cumpriu-a-pena-o-que-aparece-na-ficha':'2026-12-31','parou-de-estudar-da-para-voltar':'2026-12-31','quer-trabalhar-e-nao-sabe-por-onde-comecar':'2026-12-31','recebeu-medida-protetiva':'2026-12-31','quer-parar-de-usar-drogas':'2026-12-31','mandado-de-prisao-em-aberto':'2026-12-31','tornozeleira-eletronica-o-que-nao-esquecer':'2026-12-31','medida-socioeducativa-da-para-recomecar':'2026-12-31',}  # nome: data de publicacao
dia=lambda n:DIAS.get(n) or '2026-12-31' if n in DIAS or n=='pericia-marcada-a-historia-da-doutora-helena' else '2026-12-28' if n in N28 else '2026-12-27'
def ld(n): t,b,d=V[n]; return {'@context':'https://schema.org','@type':'VideoObject','name':t,'description':d,'thumbnailUrl':H+n+'-capa.webp','uploadDate':dia(n)+'T14:00:00-03:00','contentUrl':H+n+'.mp4','inLanguage':'pt-BR','duration':iso(n),'transcript':' '.join(x[1] for x in F[n]['falas'])}
def secao(r):
    c=''.join(f'<figure style="margin:0"><video controls preload="none" playsinline width="720" height="1280" poster="{H}{n}-capa.webp" aria-label="{e(V[n][0])}" style="display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:14px;background:#0c192d"><source src="{H}{n}.mp4" type="video/mp4"></video><figcaption style="font-size:.9rem;margin-top:.5rem;line-height:1.35"><strong>{e(V[n][0])}</strong><br><span style="opacity:.8">{e(V[n][1])}</span></figcaption></figure>' for n in LISTA[r])
    hs=''.join(f'<li><a href="/web-stories/{slug(n)}/">{e(V[n][0])}</a></li>' for n in HIST[r])
    return ('<!-- videos-2027 --><section aria-label="Vídeos novos"><h2 id="videos-novos">Vídeos novos</h2>'
     '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(clamp(150px,17vw,190px),1fr));gap:1.3rem;margin:0 0 1.2rem">'+c+'</div>'
     '<p style="font-size:.85rem;opacity:.8">Vídeos com narração de IA.</p>'
     f'<h3 id="historias">Em formato de história</h3><ul>{hs}</ul>'
     '<h2 id="mais-videos">Mais vídeos</h2></section>'
     +''.join(f'<script type="application/ld+json">{json.dumps(ld(n),ensure_ascii=False)}</script>' for n in LISTA[r])+'<!-- /videos-2027 -->')
BP='<style amp-boilerplate>body{-webkit-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:-amp-start 8s steps(1,end) 0s 1 normal both;animation:-amp-start 8s steps(1,end) 0s 1 normal both}@-webkit-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}</style><noscript><style amp-boilerplate>body{-webkit-animation:none;-moz-animation:none;-ms-animation:none;animation:none}</style></noscript>'
def historia(r,n,dest):
    s=slug(n); d=f'{r}/web-stories/{s}'; os.makedirs(d,exist_ok=True); t,b,ds=V[n]; dom=DOM[r]; u=f'https://{dom}/web-stories/{s}/'
    ap='/assets/apple-touch-icon.png' if r in('robisonsouza','perito') else '/assets/img/apple-touch-icon.png'
    ic='/favicon.ico' if r in('robisonsouza','perito') else '/assets/img/favicon.png'
    src='robisonsouza/assets/social/videos-2027/'+n; f=F[n]['falas']; c=[0]+[x[0]-.35 for x in f[1:]]+[F[n]['dur']]
    if not os.path.exists(d+'/capa.jpg'): subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',src+'.jpg','-vf','scale=720:-2,crop=720:960:0:100','-q:v','4',d+'/capa.jpg'])
    pg=''
    for i,x in enumerate(f):
        k=f'{i+1:02d}'; mp=f'{d}/{k}.mp4'
        if not os.path.exists(mp):
            subprocess.check_call(['ffmpeg','-y','-loglevel','error','-ss',f'{c[i]:.3f}','-i',src+'.mp4','-t',f'{c[i+1]-c[i]:.3f}','-vf','scale=720:-2','-af','afade=t=in:d=0.04','-c:v','libx264','-preset','medium','-crf','25','-maxrate','1500k','-bufsize','3M','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',mp])
            subprocess.check_call(['ffmpeg','-y','-loglevel','error','-ss',f'{min(1.2,(c[i+1]-c[i])/2) if i else .1:.2f}','-i',mp,'-frames:v','1','-q:v','6',f'{d}/{k}.jpg'])
        O='<amp-story-page-outlink layout="nodisplay" theme="custom" cta-accent-color="#C9A227" cta-accent-element="background"><a href="%s" title="%s">%s</a></amp-story-page-outlink>'
        fim=(O%('https://wa.me/5511920882893?text='+__import__('urllib.parse').parse.quote(f'Olá! Vi no site {dom} um vídeo e gostaria de marcar uma consulta.'),'Marcar consulta no WhatsApp','Marcar consulta') if i==len(f)-1 else
             O%(f'https://{dom}{dest}','Ler o artigo','Ler o artigo') if i==len(f)-2 else '')
        pg+=(f'<amp-story-page id="p{k}" auto-advance-after="v{k}"><amp-story-grid-layer template="fill"><amp-video id="v{k}" autoplay width="720" height="1280" layout="responsive" poster="{u}{k}.jpg" title="{e(x[1])}" alt="{e(x[1])}" cache="google"><source src="{u}{k}.mp4" type="video/mp4"></amp-video></amp-story-grid-layer>'+(f'<amp-story-grid-layer template="vertical"><h1 class="t">{e(t)}</h1></amp-story-grid-layer>' if i==0 else '')+fim+'</amp-story-page>')
    J=[{'@context':'https://schema.org','@type':'Article','headline':t,'description':ds,'image':[u+'capa.jpg'],'datePublished':dia(n)+'T14:00:00-03:00','dateModified':dia(n)+'T14:00:00-03:00','mainEntityOfPage':u,'inLanguage':'pt-BR','author':{'@type':'Person','name':'Robison de Souza Alves Pereira','url':'https://robisonsouza.com.br/'},'publisher':{'@type':'Organization','name':'Instituto Robison Souza','logo':{'@type':'ImageObject','url':f'https://{dom}{ap}'}}}]
    h=(f'<!doctype html><html amp lang="pt-BR"><head><meta charset="utf-8"><script async src="https://cdn.ampproject.org/v0.js"></script><script async custom-element="amp-story" src="https://cdn.ampproject.org/v0/amp-story-1.0.js"></script><script async custom-element="amp-video" src="https://cdn.ampproject.org/v0/amp-video-0.1.js"></script><script async custom-element="amp-story-auto-analytics" src="https://cdn.ampproject.org/v0/amp-story-auto-analytics-0.1.js"></script>'
     f'<title>{e(t)} | História</title><meta name="viewport" content="width=device-width"><link rel="canonical" href="{u}"><meta name="description" content="{e(ds)}"><meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1"><link rel="icon" href="{ic}"><link rel="apple-touch-icon" href="{ap}">'
     f'<meta property="og:type" content="article"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(ds)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{u}capa.jpg"><meta name="twitter:card" content="summary_large_image">'
     f'<script type="application/ld+json">{json.dumps(J[0],ensure_ascii=False)}</script>{BP}<style amp-custom>amp-story{{font-family:Arial,sans-serif}}.t{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}</style></head>'
     f'<body><amp-story standalone title="{e(t)}" publisher="Instituto Robison Souza" publisher-logo-src="https://{dom}{ap}" poster-portrait-src="{u}capa.jpg">{pg}<amp-story-auto-analytics gtag-id="{GA[r]}"></amp-story-auto-analytics></amp-story></body></html>')
    open(d+'/index.html','w',encoding='utf-8').write(h); return u
if __name__=='__main__':
    import sys
    if '--tudo' not in sys.argv: sys.exit('NAO RODAR INTEIRO: apaga os id e campos incluidos depois. Incluir so o quadro novo na pagina /videos/.')
    for r in DOM:
        us=[historia(r,n,x) for n,x in HIST[r].items()]
        for x in HIST[r].values(): assert os.path.exists(r+x+'index.html'),r+x
        p=r+'/videos/index.html'; s=open(p,encoding='utf-8').read(); s=re.sub(r'<!-- videos-2027 -->.*?<!-- /videos-2027 -->\n?','',s,flags=re.S)
        i=s.index('</p>',s.index('<h1'))+4; s=s[:i]+secao(r)+s[i:]; open(p,'w',encoding='utf-8').write(s)
        sm=r+'/sitemap.xml'; m=open(sm,encoding='utf-8').read()
        for u in us:
            if u not in m: m=m.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>2026-12-31</lastmod></url></urlset>')
        m=re.sub(r'(<loc>https://[^<]+/videos/</loc><lastmod>)[^<]+',r'\g<1>2026-12-31',m); open(sm,'w',encoding='utf-8').write(m)
        print(r,len(LISTA[r]),'vídeos',len(us),'histórias')
