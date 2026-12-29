import re,html
PL='https://www.planalto.gov.br/ccivil_03/'
U={'13431':PL+'_ato2015-2018/2017/lei/l13431.htm','CPC':PL+'_ato2015-2018/2015/lei/l13105.htm','CPP':PL+'decreto-lei/del3689compilado.htm','CC':PL+'leis/2002/l10406compilada.htm','4119':PL+'leis/1950-1969/l4119.htm'}
L=lambda k,t:f'<a href="{U[k]}" rel="noopener" target="_blank">{t}</a>'
DE=L('13431','Lei nº 13.431/2017'); CPC=L('CPC','Código de Processo Civil'); CPP=L('CPP','Código de Processo Penal'); CC=L('CC','Código Civil'); PS=L('4119','Lei nº 4.119/1962')
priv=f'A {PS}, no art. 13, § 1º, reserva ao psicólogo o uso de métodos e técnicas psicológicas com o objetivo de diagnóstico psicológico.'
aval='A avaliação segue a Resolução CFP nº 31/2022, e o documento que dela resulta, a Resolução CFP nº 6/2019.'
per=f'Na perícia, o art. 465, § 1º, do {CPC} dá às partes 15 dias, contados da intimação da nomeação do perito, para indicar assistente técnico e apresentar quesitos; o art. 473 exige que o laudo indique o método utilizado.'
pos=f'Entregue o laudo, o art. 477, § 1º, do {CPC} abre prazo comum de 15 dias para as partes se manifestarem e para o assistente técnico apresentar parecer.'
crim=f'No processo penal, o art. 159, § 3º, do {CPP} permite ao Ministério Público, ao ofendido e ao acusado formular quesitos e indicar assistente técnico.'
r='robisonsouza/'; d='depoimentoespecial/blog/'; e='estudopsicossocial/blog/'
T={
r+'avaliacoes-psicologicas-em-sao-paulo':[priv+' '+aval,per],
r+'como-conversar-com-os-filhos-quando-voce-esta-sendo-acusado':[f'Se a criança vier a ser ouvida como vítima ou testemunha, a {DE} assegura a ela o direito de falar e também o de permanecer em silêncio (art. 5º, VI) e a livre narrativa no depoimento especial (art. 12, II).','É mais uma razão para não ensaiar respostas nem conversar com ela sobre o conteúdo da acusação. Havendo medida que restrinja o contato, vale o que o juiz determinou: confirme com o seu advogado antes de qualquer conversa.'],
r+'como-e-feita-a-avaliacao-psicologica':[priv+' '+aval,'Quando a avaliação acontece dentro de um processo, valem também as regras da perícia. '+per],
r+'como-funciona-avaliacao-psicologica':[aval+' '+priv,pos],
r+'entrevistas-previas-e-contaminacao-do-relato-infantil':[f'A {DE} foi escrita para reduzir repetições: na escuta especializada, o relato fica limitado ao estritamente necessário (art. 7º); o depoimento especial segue protocolos e, sempre que possível, acontece uma única vez (art. 11).','Novo depoimento só é admitido se a autoridade justificar que ele é imprescindível e houver concordância da vítima ou testemunha, ou de quem a representa (art. 11, § 2º).'],
r+'estudo-psicosocial-em-sao-paulo':[per,pos],
r+'o-psicologo-juridico-pode-exercer-as-seguintes-funcoes':[priv,per+' '+crim],
r+'o-que-e-avaliacao-psicologica-compulsoria':[priv+' '+aval,'Mesmo quando a avaliação é determinada por juiz ou autoridade, o psicólogo continua obrigado a explicar o método e os limites do que concluiu.'],
r+'o-que-e-um-trauma-psicologico':[f'No processo, a presença de sofrimento psicológico não prova, por si só, que um fato ocorreu nem quem o praticou. O art. 155 do {CPP} manda o juiz formar a convicção pela apreciação da prova produzida em contraditório.','A avaliação psicológica desse sofrimento segue a Resolução CFP nº 31/2022.'],
r+'o-trabalho-do-psicologo-no-campo-juridico':[priv,crim+' '+per],
r+'profissional-de-saude-acusado-por-paciente-como-a-psicologia-forense-analisa-o-relato':[f'O art. 155 do {CPP} não permite que a decisão se baseie apenas em elementos colhidos na investigação, com ressalva das provas cautelares, não repetíveis e antecipadas.',crim+' O assistente atua depois de admitido pelo juiz e de concluído o laudo oficial (art. 159, § 4º).'],
r+'psicologia-forense-casos':[crim,f'As partes também podem pedir que os peritos esclareçam o laudo, com quesitos encaminhados ao menos 10 dias antes (art. 159, § 5º, I, do {CPP}).'],
r+'psicologia-juridica-e-psicologia-forense-aproximacoes-e-distincoes':['A especialidade registrada pelo Conselho Federal de Psicologia é a psicologia jurídica (Resolução CFP nº 23/2022). “Forense” costuma designar a parte do trabalho voltada à prova no processo.',per],
r+'psicologia-realmente-aplicada-ao-direito':[per,crim],
r+'psicologo-clinico':[priv,'O psicólogo que atende a pessoa em terapia não deve ser o mesmo que a avalia como perito no processo: são papéis diferentes, com finalidades diferentes.'],
r+'psicologo-juridico-pode-atuar-em-diversas-areas-do-direito':[per+' '+crim,f'Em casos de violência contra criança ou adolescente, a {DE} organiza a escuta especializada (art. 7º) e o depoimento especial (art. 8º).'],
r+'qual-a-funcao-do-psicologo-juridico-na-vara-da-familia':[f'O art. 699 do {CPC} determina que, em processo que envolva discussão sobre abuso ou alienação parental, o juiz esteja acompanhado por especialista ao tomar o depoimento do incapaz.',per],
r+'vieses-do-entrevistador-na-coleta-do-relato-infantil':[f'A {DE} traz proteções que ajudam a conter esses vieses: é vedada a leitura da denúncia ou de outras peças à criança (art. 12, I), a livre narrativa é assegurada (art. 12, II) e o depoimento é gravado em áudio e vídeo (art. 12, VI).','É essa gravação que permite conferir, depois, como cada pergunta foi feita.'],
r+'vitimologia-psicologia-juridica':[f'A {DE} trata como violência institucional a praticada por instituição pública ou conveniada, inclusive quando gera revitimização (art. 4º, IV), e prevê que o depoimento especial ocorra, sempre que possível, uma única vez (art. 11).'],
d+'convivencia-supervisionada':[f'O art. 1.589 do {CC} assegura ao pai ou à mãe que não tem a guarda o direito de visitar os filhos e tê-los em sua companhia, conforme o que for acordado ou fixado pelo juiz.',f'Se a criança for ouvida sobre situação de violência, valem as regras da {DE}, entre elas a proibição de contato, ainda que visual, com o suposto autor ou com quem represente ameaça (art. 9º).'],
d+'exame-de-corpo-de-delito-negativo':[f'Quando a infração deixa vestígios, o exame de corpo de delito é indispensável, e há prioridade para ele nos casos de violência contra criança ou adolescente (art. 158 e parágrafo único do {CPP}).','Se os vestígios desapareceram, a prova testemunhal pode suprir a falta do exame (art. 167). Por isso o resultado negativo não encerra a discussão, nem para um lado nem para o outro.'],
d+'gravacao-caseira-do-relato-da-crianca':[f'A lei reserva a escuta sobre a violência a dois procedimentos: a escuta especializada, na rede de proteção, e o depoimento especial, perante autoridade policial ou judiciária ({DE}, arts. 7º e 8º). A gravação feita em casa não é nenhum dos dois.','Se ela pode ser usada, e com que peso, é questão jurídica que o advogado examina no caso concreto.'],
d+'linha-do-tempo-da-revelacao':[f'O depoimento especial segue protocolos e, sempre que possível, acontece uma única vez ({DE}, art. 11). Quando houve conversas e entrevistas anteriores, a linha do tempo mostra o que veio antes dele.','O depoimento é gravado em áudio e vídeo (art. 12, VI), o que permite comparar os registros.'],
d+'mentira-deliberada-em-relatos-infantis':[f'A {DE} assegura à criança a livre narrativa (art. 12, II) e proíbe que se leia a ela a denúncia ou outras peças do processo (art. 12, I).',f'Dizer se o fato ocorreu cabe ao juiz, que forma a convicção pela prova produzida em contraditório (art. 155 do {CPP}).'],
d+'relato-generico-x-relato-detalhado':[f'As perguntas complementares do depoimento especial são avaliadas pelo juiz, depois de ouvidos o Ministério Público, a defesa e os assistentes técnicos, e apresentadas em bloco ({DE}, art. 12, IV). É a oportunidade de esclarecer um relato genérico sem interromper a narrativa.','O profissional pode adaptar as perguntas à linguagem que a criança compreende melhor (art. 12, V).'],
e+'aplicativos-de-coparentalidade-comunicacao':[f'Na guarda compartilhada, o tempo de convívio com os filhos deve ser dividido de forma equilibrada entre mãe e pai, conforme as condições de fato e os interesses dos filhos (art. 1.583, § 2º, do {CC}).','O descumprimento imotivado de cláusula de guarda pode reduzir prerrogativas de quem a detém (art. 1.584, § 4º). Registros claros ajudam a mostrar o que de fato aconteceu.'],
e+'criancas-mentem-mito-e-ciencia':[f'Quando há notícia de violência, a criança é ouvida por escuta especializada ou depoimento especial, com livre narrativa assegurada ({DE}, arts. 7º, 8º e 12, II).',f'Em processo de família com discussão sobre abuso ou alienação parental, o juiz deve estar acompanhado por especialista ao tomar o depoimento do incapaz (art. 699 do {CPC}).'],
e+'genitor-que-trabalha-muito-disponibilidade':[f'O art. 1.583, § 2º, do {CC} fala em divisão equilibrada do convívio, conforme as condições de fato e os interesses dos filhos. Equilibrada não quer dizer igual em horas, e a jornada de trabalho entra nas condições de fato.',per],
e+'laudo-saiu-e-agora-cumprimento-pos-sentenca':[f'A alteração não autorizada ou o descumprimento imotivado de cláusula de guarda pode levar à redução de prerrogativas de quem a detém (art. 1.584, § 4º, do {CC}).','Mudou a situação da criança? O caminho é levar o fato ao juiz, por meio do advogado, e não alterar o combinado por conta própria.'],
e+'morando-com-avos-casa-multigeracional':[f'O direito de visita se estende a qualquer dos avós, a critério do juiz e observados os interesses da criança ou do adolescente (art. 1.589, parágrafo único, do {CC}).','No estudo, o que se examina é quem cuida, como a rotina funciona e se o arranjo atende à criança.'],
e+'o-que-nao-dizer-na-entrevista-do-estudo':[per,'Conhecer o que o laudo precisa conter ajuda a entender por que cada resposta é registrada: o perito terá de explicar de onde tirou cada conclusão.'],
}
if __name__=='__main__':
    assert len(T)==31,len(T)
    for p,ps in T.items():
        f=p+'/index.html'; h=open(f,encoding='utf-8').read()
        if 'id="base-legal"' in h: print('ja',p); continue
        assert h.count('<!-- rede-2027 -->')==1
        b='<h2 id="base-legal">O que diz a lei</h2>'+''.join(f'<p>{x}</p>' for x in ps)+'\n'
        open(f,'w',encoding='utf-8').write(h.replace('<!-- rede-2027 -->',b+'<!-- rede-2027 -->'))
    print('ok')
