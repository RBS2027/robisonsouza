import re
R='https://robisonsouza.com.br/'
A='falsa-acusacao-de-abuso-como-provar-consequencias-juridicas-e-defesa-tecnica'; B='acusado-injustamente'
X={'robisonsouza/assistente-tecnico-em-acao-de-guarda-entre-avos-e-genitores': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Avós e pais costumam passar pelas mesmas etapas: veja [como se preparar para o estudo psicossocial na guarda].'),
'robisonsouza/assistente-tecnico-em-acao-de-revisao-de-guarda-o-que-fundamenta-o-pedido': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Se o juiz determinar o estudo, leia antes [o estudo psicossocial na ação de guarda, passo a passo].'),
'robisonsouza/assistente-tecnico-em-acao-de-guarda-de-irmaos-separados': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Para saber o que acontece nas entrevistas, veja [como funciona o estudo psicossocial na disputa de guarda].'),
'robisonsouza/assistente-tecnico-em-disputa-de-guarda-com-mudanca-unilateral-de-cidade': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'A mudança costuma aparecer nas entrevistas: veja [como se preparar para o estudo psicossocial].'),
'robisonsouza/assistente-tecnico-em-guarda-com-genitor-que-trabalha-embarcado-ou-em-rodizio': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'A rotina de trabalho entra nas perguntas da equipe: veja [estudo psicossocial na guarda: como se preparar].'),
'robisonsouza/assistente-tecnico-em-guarda-com-genitor-caminhoneiro-autonomo': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Antes da primeira entrevista, leia [como se preparar para o estudo psicossocial em disputa de guarda].'),
'robisonsouza/assistente-tecnico-em-guarda-com-filho-neurodivergente-necessidades-de-rotina': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Leve a rotina da criança por escrito. Veja o que mais ajuda em [estudo psicossocial para guarda de menor].'),
'robisonsouza/assistente-tecnico-em-acao-de-divorcio-litigioso-onde-a-psicologia-entra': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Quando a guarda entra na discussão, veja [como é o estudo psicossocial na ação de guarda].'),
'robisonsouza/assistente-tecnico-em-processo-de-guarda-de-netos-quando-os-avos-podem-pleitear': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'O estudo também ouve os avós: veja [como se preparar para o estudo psicossocial de guarda].'),
'robisonsouza/assistente-tecnico-em-processos-de-familia-seu-papel': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Para a família que vai ser entrevistada, há um guia: [estudo psicossocial em disputa de guarda].'),
'perito/recusa-paterna-da-guarda-leitura-pericial': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Do lado de quem vai ser ouvido, veja [como se preparar para o estudo psicossocial na guarda].'),
'perito/mudanca-de-cidade-guarda-unilateral-avaliacao-pericial': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Se houver estudo no processo, veja [o que esperar do estudo psicossocial em disputa de guarda].'),
'estudopsicossocial/guarda-no-estudo-psicossocial': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Um guia prático para a véspera das entrevistas: [como se preparar para o estudo psicossocial de guarda].'),
'estudopsicossocial/o-que-e-estudo-social-no-processo-de-guarda': ('estudo-psicossocial-em-disputa-de-guarda-como-se-preparar', 'Quando o estudo é também psicológico, veja [estudo psicossocial na ação de guarda: como se preparar].'),
'robisonsouza/assistente-tecnico-em-acoes-de-indenizacao-por-dano-moral': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'O prazo é curto e começa cedo: veja [até quando indicar o assistente técnico, segundo o CPC].'),
'robisonsouza/assistente-tecnico-em-acoes-trabalhistas-assedio-e-dano-psiquico': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'No processo civil, a regra está explicada em [prazo para indicar assistente técnico].'),
'robisonsouza/assistente-tecnico-em-interdicao-por-transtorno-mental': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'Não deixe passar a data: veja [qual é o prazo para indicar assistente técnico].'),
'robisonsouza/assistente-tecnico-em-acao-indenizatoria-por-acidente-com-sequela-psicologica': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'Antes da perícia, confira [o prazo do CPC para indicar assistente técnico].'),
'perito/nomeacao-do-perito-pelo-juiz-criterios-de-escolha-e-rodizio': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'A nomeação abre prazo para as partes: veja [prazo para indicar assistente técnico: o que diz o CPC].'),
'perito/como-avaliar-um-assistente-tecnico-criterios-antes-de-contratar-para-pericia': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'Escolha com calma, mas dentro da data: veja [quantos dias a parte tem para indicar assistente técnico].'),
'assistente/assistente-tecnico-urgente': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'Para contar os dias corretamente, veja [o prazo de indicação do assistente técnico no CPC].'),
'assistente/diferenca-entre-perito-e-assistente-tecnico': ('prazo-para-indicar-assistente-tecnico-o-que-diz-o-cpc', 'Cada um entra em um momento. Veja [até quando a parte pode indicar assistente técnico].')}
if __name__=='__main__':
    n=0
    for p,(t,f) in X.items():
        a=p+'/index.html'; h=open(a).read()
        if 'rbs-liga-guarda' in h: continue
        m=[x for x in re.finditer(r'<h2[^>]*>(?:(?!</h2>).)*</h2>',h,re.S) if re.search('Perguntas frequentes|Continue lendo|Dúvidas',x.group(0))]
        if not m: print('SEM FAQ',p); continue
        i=m[0].start(); url=('/' if p.startswith('robisonsouza') else R)+t+'/'
        s=re.sub(r'\[(.*?)\]',lambda k:f'<a href="{url}">{k.group(1)}</a>',f)
        # se o h2 abre um section/div, entrar antes dele
        ant=re.search(r'(<(?:section|div|details)[^>]*>\s*)$',h[:i]); j=ant.start() if ant else i
        h=h[:j]+f'<p class="rbs-liga-guarda">{s}</p>\n'+h[j:]; open(a,'w').write(h); n+=1; print(p.split('/')[0],repr(h[j-90:j])[-90:],'|',repr(ant.group(0)) if ant else '')
    print(n)
