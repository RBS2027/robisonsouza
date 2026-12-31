"""31/12/2026, 14h40: chamada do assunto nas páginas mais visitadas (Search Console 01 a 28/12). Só muda o bloco do WhatsApp. Não repete."""
import re
A='A análise é feita em todo o território nacional, de forma online ou presencial.'
EP=('/assistente-tecnico-em-estudo-psicossocial/','Assistência técnica no estudo psicossocial'); DE=('/assistente-tecnico-em-depoimento-especial/','Assistência técnica no depoimento especial'); FA=('/assistente-tecnico-em-falsas-acusacoes/','Assistência técnica em falsas acusações'); LD=('/como-contestar-um-laudo-psicologico-judicial/','Como contestar um laudo psicológico'); AP=('/assistente-tecnico-em-alienacao-parental-e-violencias/','Assistência técnica em alienação parental')
q='O assistente técnico prepara os quesitos com o seu advogado ou a sua advogada e confere o documento.'
P={'robisonsouza':{
'quem-tem-guarda-unilateral-precisa-de-autorizacao-para-viajar':('A viagem virou discussão no processo?','Se houver estudo psicossocial ou perícia, '+q[0].lower()+q[1:],EP),
'quesitos-no-depoimento-especial-o-que-perguntar':('O depoimento especial já tem data?','As perguntas são preparadas antes, junto com o advogado ou a advogada. Depois, o assistente técnico examina o vídeo.',DE),
'como-funciona-a-regulamentacao-de-visitas':('Vai haver estudo psicossocial no processo de visitas?',q,EP),
'guarda-compartilhada-como-funciona-15-dias':('A divisão dos 15 dias está sendo discutida na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'guarda-compartilhada-visitas-quinzenais':('As visitas quinzenais viraram processo?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'honorarios-do-assistente-tecnico-como-sao-fixados-e-cobrados':('Precisa indicar um assistente técnico?','Tenha em mãos a decisão que nomeou o perito e a data da intimação: o prazo é de 15 dias.',None),
'honorarios-do-assistente-tecnico-quem-paga-e-quando-ha-reembolso-pelo-vencido':('Precisa indicar um assistente técnico?','Tenha em mãos a decisão que nomeou o perito e a data da intimação: o prazo é de 15 dias.',None),
'quem-paga-honorarios-periciais-cpc':('A perícia psicológica já foi determinada?','Além do perito do juiz, a parte pode indicar o seu assistente técnico, que prepara os quesitos e confere o laudo.',None),
'laudo-psicologico-para-processo-judicial':('Recebeu um laudo psicológico no processo?','O assistente técnico confere o método, os dados e a conclusão, e escreve o parecer com a folha do processo.',LD),
'como-passar-a-guarda-do-filho-para-o-pai-criterios-e-passo-a-passo':('Vai pedir a guarda do seu filho ou da sua filha?','Se o juiz determinar estudo psicossocial, você pode ter um assistente técnico desde o começo.',EP),
'o-pai-pode-abrir-mao-da-guarda-compartilhada':('A guarda está sendo discutida na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'o-pai-pode-recusar-a-guarda-compartilhada':('A guarda está sendo discutida na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'quando-o-pai-nao-quer-a-guarda-compartilhada':('A guarda está sendo discutida na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'pai-ausente-tem-direito-a-guarda-compartilhada':('O pedido de guarda já está na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'guarda-compartilhada-crianca-2-anos':('A rotina da criança pequena está em discussão no processo?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'madrasta-pode-pedir-guarda-compartilhada':('A guarda está sendo discutida na Justiça?','Se houver estudo psicossocial, '+q[0].lower()+q[1:],EP),
'o-que-impede-a-guarda-compartilhada':('Alguém pediu para mudar a guarda?','Se houver estudo psicossocial ou perícia, '+q[0].lower()+q[1:],EP),
'guarda-compartilhada-visita-assistida':('O juiz determinou visita assistida?','O estudo psicossocial costuma pesar na revisão da medida. O assistente técnico confere o que ele sustenta.',EP),
'modelo-guarda-compartilhada':('Não houve acordo sobre a guarda?','Quando o caso vai para estudo psicossocial, '+q[0].lower()+q[1:],EP),
'modelo-guarda-compartilhada-com-residencia-fixa-materna':('Não houve acordo sobre a guarda?','Quando o caso vai para estudo psicossocial, '+q[0].lower()+q[1:],EP),
'o-que-e-estudo-psicossocial-regulamentacao-de-visitas':('O estudo psicossocial já foi determinado?','A preparação começa antes da primeira entrevista: quesitos, documentos e orientação sobre como o estudo funciona.',EP),
'estudo-psicossocial-o-que-revela-e-como-usar':('O estudo psicossocial saiu e você não concorda?','O assistente técnico confere o documento e mostra, com a folha do processo, o que ele sustenta e o que não sustenta.',EP),
'estudo-psicossocial-o-que-e-e-quando-e-solicitado':('O estudo psicossocial já foi determinado?','A preparação começa antes da primeira entrevista: quesitos, documentos e orientação sobre como o estudo funciona.',EP),
'estudo-social-x-estudo-psicossocial-a-diferenca-que-poucos-explicam':('Qual estudo foi determinado no seu processo?','Na parte psicológica, o assistente técnico prepara os quesitos e confere o documento.',EP),
'impugnacao-do-estudo-psicossocial-diferencas-da-contestacao-de-laudo-comum':('Vai impugnar o estudo psicossocial?','O prazo é curto. O assistente técnico aponta as falhas de método, com a folha do processo, para o advogado ou a advogada usar.',EP),
'o-que-faz-um-psicologo-perito-judicial':('O juiz nomeou um perito psicólogo no seu processo?','Em 15 dias, a parte pode indicar o seu assistente técnico e apresentar os quesitos.',None),
'laudo-psicologico-alienacao-parental':('O laudo fala em alienação parental?','A lei pede avaliação ampla. O assistente técnico confere, ponto por ponto, se ela foi feita.',AP),
'pericia-psicologica-alienacao-parental':('Vai haver perícia por alienação parental?','O assistente técnico prepara os quesitos antes, acompanha as etapas e confere o laudo depois.',AP),
'quanto-tempo-leva-um-processo-de-alienacao-parental-prazos-e-fases':('Seu processo tem alegação de alienação parental?','O assistente técnico prepara os quesitos antes da perícia e confere o laudo depois.',AP),
'areas-de-atuacao-da-psicologia-juridica':('Procura um psicólogo para atuar em um processo?','Robison Souza atua como assistente técnico da parte: quesitos, acompanhamento e parecer.',None),
'quanto-custa-um-parecer-psicologico':('Quer saber o valor para o seu caso?','Diga a fase do processo, o que já existe (laudo, estudo ou vídeo) e a data do prazo.',None),
'parecer-psicologico-o-que-e-para-que-serve-e-como-e-estruturado':('Precisa de um parecer psicológico no processo?','Ele examina o laudo, o estudo psicossocial ou o vídeo do depoimento especial, sempre com a folha do processo.',None),
'parecer-psicologico-judicial-o-que-e-para-que-serve-e-como-e-usado-no-processo':('Precisa de um parecer psicológico no processo?','Ele examina o laudo, o estudo psicossocial ou o vídeo do depoimento especial, sempre com a folha do processo.',None),
'exemplo-de-parecer-psicologico-infantil':('Precisa do parecer para um processo de verdade?','O exemplo mostra a forma. O conteúdo depende dos autos do seu caso, e a criança não precisa ser atendida de novo.',None),
'pericia-psicologica-exemplos':('Há uma perícia psicológica no seu processo?','O assistente técnico prepara os quesitos, acompanha as etapas e confere o laudo.',None),
'pericia-psicologica-guarda':('A perícia da guarda já foi marcada?','O assistente técnico prepara os quesitos antes e confere o laudo depois.',EP),
'pericia-forense-significado':('Há uma perícia psicológica no seu processo?','O assistente técnico prepara os quesitos, acompanha as etapas e confere o laudo.',None),
'como-e-feita-a-avaliacao-psicologica':('A avaliação psicológica foi pedida pelo juiz?','A parte pode ter um assistente técnico, que prepara os quesitos e confere se o método aparece no laudo.',None),
'violencia-psicologica-como-provar':('A violência psicológica está sendo discutida no processo?','O assistente técnico examina laudos e relatórios e mostra o que eles sustentam. Em perigo, ligue 190; para orientação, 180.',None),
'como-provar-violencia-psicologica-contra-o-homem':('A violência psicológica está sendo discutida no processo?','O assistente técnico examina laudos e relatórios e mostra o que eles sustentam.',None),
'violencia-psicologica-familiar-o-que-fazer':('O caso já chegou à Justiça?','O assistente técnico examina laudos e relatórios e mostra o que eles sustentam. Em perigo, ligue 190; para orientação, 180.',None),
'abuso-psicologico-como-se-prova-no-processo':('O dano psicológico está sendo discutido no processo?','O assistente técnico prepara os quesitos da perícia e confere o laudo.',None),
'falsas-memorias-e-testemunho-infantil-o-que-a-ciencia-diz':('Há um relato de criança no centro do processo?','O assistente técnico examina o vídeo do depoimento especial e o caminho do relato, sem presumir verdade nem mentira.',FA),
'depoimento-especial-como-a-lei-13-431-2017-protege-criancas':('Haverá depoimento especial no seu processo?','O assistente técnico prepara as perguntas com o advogado ou a advogada e, depois, examina o vídeo.',DE),
'falsa-acusacao-de-abuso-como-provar-consequencias-juridicas-e-defesa-tecnica':('Você está sendo acusado e nega o fato?','Quanto antes a defesa tiver um assistente técnico, mais dá para preparar: perguntas, vídeo do depoimento especial e laudos.',FA),
'acusado-injustamente':('Acabou de saber da acusação?','Fale primeiro com o seu advogado ou a sua advogada. O assistente técnico entra junto, para cuidar da prova psicológica.',FA)},
'perito':{
'viagem-do-filho-guarda-unilateral-visao-pericial':('A viagem virou discussão no processo?','Se houver estudo psicossocial ou perícia, '+q[0].lower()+q[1:],None),
'idade-da-crianca-e-regime-de-convivencia-ciencia':('A convivência está sendo discutida na Justiça?','Se houver estudo psicossocial ou perícia, '+q[0].lower()+q[1:],None),
'transtorno-bipolar-em-juizo-limites-da-pericia':('Um diagnóstico está sendo usado no seu processo?','O assistente técnico confere se o laudo explica o método e se a conclusão vem dos dados.',None),
'o-que-e-pericia-psicologica-forense':('Há uma perícia psicológica no seu processo?','O assistente técnico prepara os quesitos, acompanha as etapas e confere o laudo.',None),
'estudo-psicossocial-o-que-e-e-como-pode-mudar-seu-processo':('O estudo psicossocial já foi determinado?','A preparação começa antes da primeira entrevista: quesitos, documentos e orientação sobre como o estudo funciona.',None),
'alienacao-parental-como-denunciar':('Seu processo tem alegação de alienação parental?','O assistente técnico prepara os quesitos antes da perícia e confere o laudo depois.',None),
'impedimento-e-suspeicao-do-perito-judicial-hipoteses-previstas-no-cpc':('Tem dúvida sobre o perito nomeado?','O prazo para agir é curto. O assistente técnico confere a especialização e o trabalho do perito para o advogado ou a advogada.',None),
'como-solicitar-copia-de-laudo-pericial-em-processo-criminal':('Já tem a cópia do laudo?','O assistente técnico confere o método, os dados e a conclusão, e escreve o parecer com a folha do processo.',None),
'pericia-em-crimes-sexuais-particularidades-da-avaliacao-psicologica':('O processo tem laudo psicológico ou depoimento especial?','O assistente técnico examina o material com método, sem presumir verdade nem mentira.',None),
'prova-tecnica-em-processos-criminais-o-que-o-laudo-psicologico-pode-e-nao-pode-provar':('A acusação se apoia em um laudo psicológico?','O assistente técnico mostra o que o laudo sustenta e o que ele não pode provar.',None)}}
n=0
for s,D in P.items():
    for k,(t,x,l) in D.items():
        f=f'{s}/{k}/index.html'; h=open(f).read(); m=re.search(r'<aside class="rbs-meio-2026">.*?</aside>',h,re.S); b=m.group(0)
        if t in b: continue
        zap=re.search(r'<a class="btn" href="https://wa\.me/[^>]*>[^<]*</a>',b).group(0); lk=re.findall(r'<a href="(/[^"]*)">([^<]*)</a>',b); assert lk,k
        if l: assert __import__('os').path.exists(s+l[0]+'index.html'),l
        o=f'<a href="{l[0]}">{l[1]}</a>' if l else ' '.join(f'<a href="{u}">{y}</a>' for u,y in lk)
        open(f,'w').write(h[:m.start()]+f'<aside class="rbs-meio-2026"><p class="rbs-meio-t">{t}</p><p>{x} {A} <strong>Entre em contato e marque uma consulta</strong>.</p><p class="rbs-meio-b">{zap} {o}</p></aside>'+h[m.end():]); n+=1
print(n)
