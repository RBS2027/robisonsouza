import json
D='https://robisonsouza.com.br/'; MD=D+'assets/social/videos-2027/'
AS='Robison Souza · Psicólogo · CRP 06/156275\nVídeo com narração de IA.'
W='Ficou com dúvida? Chame no WhatsApp: (11) 92088-2893. Menor de 18 anos: chame junto com seu pai, sua mãe ou responsável.'
W2='Dúvida? WhatsApp (11) 92088-2893. Menor de 18: com pai, mãe ou responsável.'
P=[
('mandado-de-prisao-em-aberto','mandado-de-prisao-em-aberto-como-consultar-e-o-que-fazer','Mandado de prisão em aberto: o que fazer',
 'Mandado de prisão em aberto dá medo e tira o sono. Antes de agir no desespero, respire: a consulta oficial é no portal do CNJ e a primeira conversa é com a defesa. Quem não pode pagar procura a Defensoria Pública.',
 'Existe um mandado? Fugir não resolve o processo. Apresentar-se com um advogado ou defensor é diferente de ser surpreendido na rua. O adulto preso tem direito de ver um juiz em até 24 horas (Resolução CNJ 213/2015).',
 'Seu filho, irmão ou amigo tem mandado em aberto? Ajude do jeito certo: ache a defesa, junte os documentos e ouça sem gritar.',['mandado de prisão','defensoria pública','audiência de custódia'],'#MandadoDePrisao #Defensoria #Recomeço'),
('medida-socioeducativa-da-para-recomecar','medida-socioeducativa-como-funciona-e-como-recomecar','Medida socioeducativa: dá para recomeçar',
 'Você cumpre medida socioeducativa? O plano é feito com você. Fale dos seus objetivos. E a reavaliação acontece, no máximo, a cada seis meses, mas pode ser pedida antes (Lei 12.594/2012, arts. 42, 43 e 54).',
 'Errar não define quem você é. Na liberdade assistida, alguém acompanha e orienta você. Escola, curso e trabalho fazem parte da caminhada (ECA, arts. 118 e 119).',
 'Mãe, pai, responsável: vocês também podem pedir a reavaliação da medida (Lei 12.594/2012, art. 43). Participar do plano faz diferença para ele e para ela.',['medida socioeducativa','liberdade assistida','ECA'],'#MedidaSocioeducativa #LiberdadeAssistida #Recomeço'),
('tornozeleira-eletronica-o-que-nao-esquecer','tornozeleira-eletronica-regras-bateria-trabalho-e-viagem','Tornozeleira eletrônica: o que não esquecer',
 'Usa tornozeleira eletrônica? A bateria descarregou, deu defeito, teve uma emergência? Avise a central na hora e guarde a prova. Não tire, não abra e não deixe ninguém mexer (LEP, art. 146-C).',
 'Vai mudar de emprego, de endereço ou de horário e usa tornozeleira? Peça antes, pela sua defesa. E o juiz pode mandar retirar o aparelho quando ele deixa de ser necessário (LEP, art. 146-D).',
 'A tornozeleira é uma fase do processo. Não é o seu nome. Dois alarmes no celular para a carga e o telefone da central anotado já evitam muita dor de cabeça.',['tornozeleira eletrônica','monitoração eletrônica','execução penal'],'#Tornozeleira #ExecucaoPenal #Recomeço'),
('quer-parar-de-usar-drogas','quer-parar-de-usar-drogas-como-funciona-o-caps-ad','Quer parar de usar drogas? Por onde começar',
 'Quer parar de usar drogas e não sabe por onde começar? O CAPS AD é do SUS e atende sem encaminhamento e sem marcar consulta. Leve alguém de confiança. Passou mal? 192. Precisa conversar? 188, a qualquer hora.',
 'Pedir ajuda não é fraqueza. É o primeiro passo. Uma frase já basta para começar em casa: "eu estou com um problema e quero ajuda". O CAPS AD recebe você direto. Emergência: 192. Apoio emocional: 188.',
 'Para a família: escute primeiro, diga o que você viu sem acusar e procure o serviço de saúde junto. O CAPS AD também orienta quem cuida. Emergência: 192. Apoio emocional: 188.',['CAPS AD','parar de usar drogas','SUS'],'#CAPSAD #SaudeMental #Recomeço'),
('recebeu-medida-protetiva','recebeu-medida-protetiva-o-que-pode-e-o-que-nao-pode-fazer','Recebeu medida protetiva? Leia isto antes',
 'Recebeu medida protetiva? Leia a ordem inteira e cumpra desde já. Nem mensagem, nem recado por outra pessoa. Descumprir é crime, com pena de 2 a 5 anos de reclusão e multa (Lei Maria da Penha, art. 24-A). Precisa de proteção? Ligue 180.',
 'Não concorda com a medida protetiva? Quem muda a ordem é o juiz. Procure um advogado ou a Defensoria, e não a pessoa protegida. Se você é quem precisa de proteção, ligue 180.',
 'Mão fechada, coração rápido, voz subindo: é hora de parar e sair de perto. Respeitar a medida protetiva protege todo mundo, e dá para aprender a agir de outro jeito. Quem precisa de proteção liga 180.',['medida protetiva','Lei Maria da Penha','violência doméstica'],'#MedidaProtetiva #LeiMariaDaPenha #Recomeço')]
H={'a':['13:20','15:15','18:00','20:00','21:30'],'b':['13:50','15:45','18:30','20:30','22:00'],'d':['14:20','16:30','18:50','20:50','22:15'],'e':['14:45','16:50','19:20','21:10','22:30']}
def base(x,h,t,nets,**k):
    v=MD+x; return {'autoPublish':True,'draft':False,'text':t,'media':[v+'.mp4'],'videoThumbnailUrl':v+'.jpg','providers':[{'network':n} for n in nets],'publicationDate':{'dateTime':DIA+'T'+h+':00','timezone':'America/Sao_Paulo'},**k}
DIA='2026-12-31'
def gera(P,H,dia=lambda i:'2026-12-31'):
    global DIA; out=[]
    for i,(v,s,ti,ta,tb,tc,tg,hs) in enumerate(P):
        DIA=dia(i); L=D+s+'/'; ig={'type':'REEL','showReelOnFeed':True,'isAiGenerated':True}
        out.append(('9035751',H['a'][i],base(v,H['a'][i],f'{ta}\n\nTexto completo, com a lei: robisonsouza.com.br\n\n{W}\n\n{AS}\n\n{hs}',['instagram','facebook','tiktok'],instagramData=ig,facebookData={'type':'REEL','title':ti},tiktokData={'privacyOption':'PUBLIC_TO_EVERYONE','title':ti,'isAigc':True,'commercialContentOwnBrand':True})))
        out.append(('9035751',H['b'][i],base(v,H['b'][i],f'{tb}\n\nLeia mais: {L}\n\n{W2}\n\nRobison Souza, Psicólogo, CRP 06/156275. Narração de IA.',['youtube','pinterest'],youtubeData={'title':ti,'type':'short','privacy':'public','tags':tg,'category':'EDUCATION','madeForKids':False,'isAiGeneratedContent':True},pinterestData={'boardId':'247838854433389827','pinTitle':ti,'pinLink':L,'pinNewFormat':False,'isAiGenerated':True,'isAiGeneratedPerson':False})))
        out.append(('9217464',H['d'][i],base(v,H['d'][i],f'{tb}\n\nTexto completo: robisonsouza.com.br\n\n{W}\n\n{AS}\n\n{hs}',['instagram','facebook'],instagramData=ig,facebookData={'type':'REEL','title':ti})))
        out.append(('9217276',H['e'][i],base(v,H['e'][i],f'{tc}\n\nLeia mais: {L}\n\n{W}\n\n{AS}',['facebook'],facebookData={'type':'REEL','title':ti})))
    return sorted(out,key=lambda x:x[2]['publicationDate']['dateTime'])
if __name__=='__main__':
    for b,h,i in gera(P,H):
        print(b,h,len(i['text'])); print(json.dumps(i,ensure_ascii=False))
        assert len(i['text'])<2200, len(i['text'])
        if 'pinterestData' in i and len(i['text'])>500: print('PIN>500')
