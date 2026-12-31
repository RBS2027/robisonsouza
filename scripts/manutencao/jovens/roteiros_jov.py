# -*- coding: utf-8 -*-
"""Cinco videos para jovens (31/12/2026). Fontes lidas em 31/12/2026: ECA 106 a 127; Lei 12.594/2012; LEP 146-B a 146-E; Lei 11.340/2006; Res. CNJ 213/2015; Ministerio da Saude (CAPS)."""
FD="Ficou com dúvida? Chame no WhatsApp."
SI='Lei 12.594/2012 (Sinase), art. '; LEP='Lei de Execução Penal, art. '; MP='Lei Maria da Penha, art. '
Y={
'recomeco':[("Você cumpre medida socioeducativa? Então este vídeo é para você.",'ECA, art. 112'),
 ("Na liberdade assistida, alguém acompanha, auxilia e orienta você.",'ECA, art. 118'),
 ("Você tem direito a um plano, feito com você e com a sua família.",SI.replace('art.','arts.')+'52 e 53'),
 ("Fale dos seus objetivos. Eles entram nesse plano.",SI+'54'),
 ("Internação, semiliberdade e liberdade assistida são reavaliadas, no máximo, a cada seis meses.",SI+'42'),
 ("E você, seus pais ou o defensor podem pedir a reavaliação antes disso.",SI+'43'),
 ("Escola, curso e trabalho fazem parte da caminhada.",'ECA, art. 119, II e III'),
 ("Errar não define quem você é. "+FD,SI+'35')],
'tornozeleira':[("Está usando tornozeleira eletrônica? Veja o que você não pode esquecer.",LEP+'146-C'),
 ("Cuide do aparelho e siga as orientações que recebeu, inclusive sobre a bateria.",LEP+'146-C'),
 ("Não tire, não abra e não deixe ninguém mexer.",LEP+'146-C, II'),
 ("A equipe de monitoração entrou em contato? Responda.",LEP+'146-C, I'),
 ("Deu defeito, ou teve uma emergência? Avise a central na hora, e guarde a prova.",'Orientação prática · LEP, art. 146-C'),
 ("Precisa mudar de endereço, de trabalho ou de horário? Peça antes, pela sua defesa.",'Orientação prática · quem autoriza é o juiz'),
 ("E o juiz pode mandar retirar, quando ela deixa de ser necessária.",LEP+'146-D, I'),
 ("Um dia de cada vez, você chega lá. "+FD,LEP+'146-D')],
'mandado':[("Tem um mandado de prisão em aberto? Respire. Existe um caminho.",'Constituição Federal, art. 5º, LV'),
 ("A consulta oficial fica no portal do Conselho Nacional de Justiça.",'portalbnmp.cnj.jus.br · Resolução CNJ 417/2021'),
 ("Mas atenção: não aparecer ali não garante que não existe. Há mandado com sigilo.",'TJSP, Comunicado Conjunto 36/2025'),
 ("Fugir não resolve o processo. E você não precisa enfrentar isso sozinho.",'Constituição Federal, art. 5º, LV'),
 ("Fale primeiro com um advogado. Não pode pagar? Procure a Defensoria Pública.",'Constituição Federal, arts. 5º, LXXIV, e 134'),
 ("Com a defesa ao lado, você se apresenta com orientação e com segurança.",'Constituição Federal, art. 5º, LXIII'),
 ("E quem é preso tem direito de ver um juiz em até vinte e quatro horas.",'Resolução CNJ 213/2015, arts. 1º e 13'),
 ("Ainda dá para recomeçar. "+FD,'Constituição Federal, art. 5º, LV')],
'drogas':[("Quer parar de usar drogas, e não sabe por onde começar?",'Ministério da Saúde · SUS'),
 ("Pedir ajuda não é fraqueza. É o primeiro passo.",'Orientação do psicólogo'),
 ("O CAPS é do SUS. Você pode ir direto, sem encaminhamento e sem marcar consulta.",'Ministério da Saúde · gov.br/saude/caps'),
 ("O CAPS álcool e drogas cuida de quem quer mudar essa história.",'Ministério da Saúde · CAPS AD'),
 ("Chame alguém de confiança para ir com você: um familiar, um amigo, um professor.",'Orientação do psicólogo'),
 ("Em casa está difícil? Escolha uma hora calma, e diga: eu quero ajuda.",'Orientação do psicólogo'),
 ("Alguém passou mal ou corre perigo? Ligue cento e noventa e dois.",'SAMU 192 · CVV 188 (apoio emocional, 24 horas)'),
 ("Você não está sozinho. "+FD,'Ministério da Saúde · SUS')],
'protetiva':[("Recebeu uma medida protetiva? Leia a ordem inteira, antes de qualquer coisa.",MP+'22'),
 ("Ela vale mesmo sem boletim de ocorrência e sem processo criminal.",MP+'19, § 5º'),
 ("O contato foi proibido? Não mande mensagem, nem peça para alguém mandar.",MP+'22, III, b'),
 ("Descumprir é crime. A pena é de dois a cinco anos de reclusão, e multa.",MP+'24-A'),
 ("Não concorda? Quem pode mudar a ordem é o juiz. Procure um advogado ou a Defensoria.",'Constituição Federal, art. 5º, LV e LXXIV'),
 ("O juiz também pode determinar programa de reeducação e acompanhamento psicossocial.",MP+'22, VI e VII'),
 ("Aproveite essa ajuda. Dá para aprender a agir de outro jeito.",'Orientação do psicólogo'),
 ("Respeitar a ordem protege todo mundo. "+FD,MP+'22')]}
if __name__=='__main__':
    for k,v in Y.items():
        n=sum(len(a.split()) for a,_ in v); print('##',k,n,'~%ds'%(n/2.45+6)); print(' '.join(a for a,_ in v)); assert len(v)==8
