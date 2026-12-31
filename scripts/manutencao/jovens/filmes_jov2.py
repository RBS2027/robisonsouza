# -*- coding: utf-8 -*-
"""Segunda leva para jovens (31/12/2026)."""
import sys, os
from filmes_jov import *
from roteiros_jov2 import Y2
monta.FUND.update({k:[b for _,b in v] for k,v in Y2.items()})
def pecas2():
    P.rng=np.random.default_rng(99)
    for n,c in (('jv_tra',('1b2744','2b4a86',OU)),('jv_est',('2f5d50','3c7362','f1e2b6')),('jv_ant',('4a2f5d','5c3d72','e2c48f')),('jv_def',('24506b','306683','f1d9a0')),('jv_sai',('8a4a2a','a35a35','cfe0d8'))): fundo(n,*c)
    for n,a,b in (('num2','2','anos'),('num1518','15 e 18','anos'),('num1424','14 a 24','anos'),('num2024','2024','mudou a lei'),('num15','15','fundamental'),('num18','18','médio')):
        L_=Camada(560,520); folha(L_,ret(30,26,476,440),BR,sombra=9); txt(L_,a,268,356 if len(a)<3 else 310,330 if len(a)<3 else 190,VM,larg=400); txt(L_,b,268,432,46,TI,'Montserrat',larg=400); salva(n,L_)
    # carteira digital, curriculo, certidao, prova
    L_=Camada(460,760); borda(L_,ret(50,40,350,660),TI,sombra=22); folha(L_,ret(72,96,306,530),AZ,sombra=1,forca=0); circ(L_,225,664,20,BR,sombra=2); txt(L_,'CARTEIRA',225,190,70,BR,larg=260); txt(L_,'DE TRABALHO',225,250,54,OU,larg=260); folha(L_,ret(110,290,110,130),BR,sombra=4); circ(L_,165,335,26,'b9825c',sombra=1); folha(L_,ret(125,368,80,44),A2,sombra=1); [folha(L_,ret(236,300+i*42,110,18),'9fb4d6',sombra=1) for i in range(3)]; [folha(L_,ret(110,460+i*46,236,22),'9fb4d6',sombra=1) for i in range(3)]; salva('ctps',L_)
    for n,t1,ls,c in (('curric','CURRÍCULO',['NOME E CONTATO','ESTUDO','CURSOS','O QUE SEI FAZER'],A2),('certid','CERTIDÃO',['NOME: ________','DATA: ________','NADA CONSTA'],VD),('prova','ENCCEJA',['PORTUGUÊS','MATEMÁTICA','CIÊNCIAS','HISTÓRIA'],VM)):
        L_=Camada(600,760); borda(L_,ret(46,40,490,650),BR,sombra=22); folha(L_,ret(66,60,450,110),c,sombra=3); txt(L_,t1,290,142,82,BR,larg=400)
        for i,x in enumerate(ls):
            folha(L_,ret(84,212+i*112,34,34),OU if n!='certid' else c,sombra=2); txt(L_,x,316,246+i*112,40,AZ,'Montserrat',larg=350); folha(L_,ret(140,264+i*112,340,8),'cfc4b0',sombra=1,forca=0)
        salva(n,L_)
    L_=Camada(680,520); borda(L_,ret(46,40,570,410),CR,sombra=20); folha(L_,ret(74,68,514,354),BR,sombra=2); txt(L_,'CERTIFICADO',331,190,98,AZ,larg=440); [folha(L_,ret(150,236+i*40,362,9),'cfc4b0',sombra=1,forca=0) for i in range(3)]; circ(L_,331,382,40,OU,sombra=6); salva('certif',L_)
    cta_j('cj_tra','O PRIMEIRO PASSO','É SEU','robisonsouza.com.br'); cta_j('cj_est','VOLTAR A ESTUDAR','É RECOMEÇAR','robisonsouza.com.br'); cta_j('cj_ant','O PASSADO NÃO DECIDE','O SEU FUTURO','robisonsouza.com.br'); cta_j('cj_def','VOCÊ TEM DIREITO','À DEFESA','robisonsouza.com.br'); cta_j('cj_sai','ESTUDAR','ABRE PORTAS','robisonsouza.com.br')
def trabalho():
    s=F('trabalho','m_azul',Cb,1.1); capa(s,'jv_tra','QUER','TRABALHAR?','POR ONDE','COMEÇAR',[('jov2',320,905,.78,-3),('ctps',755,860,.52,5)],cb=(OU,AZ))
    s.cena(2,'CARTEIRA DIGITAL',1,('ctps',-200,20,.78,-3,'esq',.1),(t('CPF',(A2,BR)),215,-120,.60,3,'bate','CPF'),(t('CONTA GOV.BR',G),215,40,.62,-3,'bate','conta',16),(t('É SÓ BAIXAR E ENTRAR'),0,390,.92,-2,'bate','ponto br'))
    s.cena(3,'JOVEM APRENDIZ',2,('jov1',-225,70,.90,-3,'esq',.3),('num1424',220,-20,.80,5,'cai',.1),(t('CONTRATO E CURSO',G),0,390,.92,-2,'bate','contrato'))
    s.cena(4,'CUMPRE MEDIDA?',3,('jova',-225,70,.90,-3,'esq',.1),(BL(['TEM VAGA','PARA VOCÊ'],VD,110,560,320),205,-90,.80,4,'pop','vagas'),(t('ESTÁ NA CLT, ART. 429'),0,390,.92,-2,'bate','para você'))
    s.cena(5,'ANTES DOS 18',None,('relogio',-225,-10,.62,-4,'cai','noturno'),('selo1',245,-60,1.5,8,'pop','perigoso',12),(t('NEM NOTURNO, NEM PERIGOSO',V),0,390,.94,-2,'bate','insalubre'))
    s.cena(6,'CURRÍCULO SIMPLES',4,('curric',-165,20,.80,-3,'sobe',.1),('jov2',270,110,.70,3,'dir','você sabe',9),(t('UMA FOLHA BASTA',G),0,392,.90,-2,'bate','cursos'))
    s.cena(7,'NA ENTREVISTA',None,('jov1',-245,70,.82,-3,'esq',.1),('perita',245,80,.80,3,'dir',.25),(t('HORÁRIO'),0,-190,.56,3,'bate','horário',16),(t('VERDADE',G),0,-60,.56,-3,'bate','verdade',16),(t('PEÇA UMA CHANCE',V),0,390,.92,-2,'bate','chance'))
    s.fim('cj_tra')
def estudo():
    s=F('estudo','m_verde',Ca,1.1); capa(s,'jv_est','PAROU DE','ESTUDAR?','DÁ PARA','VOLTAR',[('jova',320,905,.78,-3),('escola',755,880,.54,4)],cb=(OU,AZ))
    s.cena(2,'É UM DIREITO SEU',None,('escola',-190,-10,.72,-3,'esq',.1),('jov3',255,80,.80,3,'dir','mesmo'),(t('EM QUALQUER IDADE',G),0,390,.92,-2,'bate','idade'))
    s.cena(3,'EJA',1,('livros',-225,60,.66,-3,'esq',.1),(BL(['JOVENS','E ADULTOS'],VD,120,560,330),205,-80,.82,4,'pop','jovens'),(t('PERGUNTE NA ESCOLA PÚBLICA'),0,390,.94,-2,'bate','Pergunte'))
    s.cena(4,'ENCCEJA',2,('prova',-190,20,.80,-3,'sobe',.1),('certif',235,-10,.62,4,'cai','certificado'),(t('SEM TAXA DE INSCRIÇÃO',G),0,390,.92,-2,'bate','sem taxa'))
    s.cena(5,'IDADE MÍNIMA',None,('num15',-225,10,.84,-4,'esq','quinze'),('num18',225,10,.84,4,'dir','dezoito'),(t('ANOS COMPLETOS NA PROVA'),0,390,.92,-2,'bate','dezoito'))
    s.cena(6,'PRIVADO DE LIBERDADE?',3,('cadeado',-235,20,.74,-4,'cai',.1),('prova',215,20,.70,4,'dir','edição'),(t('A UNIDADE INSCREVE VOCÊ',G),0,390,.94,-2,'bate','Quem'))
    s.cena(7,'PASSOU EM UMA PARTE?',4,('degraus',-190,20,.66,0,'sobe',.1),('selo0',290,-150,1.5,8,'pop','conta',12),(t('ELA CONTA',G),225,60,.56,-3,'bate','conta',16),(t('DEPOIS, FAÇA O QUE FALTOU'),0,392,.94,-2,'bate','Depois'))
    s.fim('cj_est')
def antecedentes():
    s=F('antecedentes','p_agua',Cc,1); capa(s,'jv_ant','JÁ CUMPRIU','A PENA?','O QUE APARECE','NA SUA FICHA',[('jov3',320,905,.78,-3),('certid',760,870,.50,5)],cb=(OU,AZ))
    s.cena(2,'PENA CUMPRIDA',1,('certid',-165,20,.80,-3,'sobe',.1),('selo0',250,-130,1.7,8,'pop','não pode',12),(t('A CONDENAÇÃO NÃO APARECE',G),0,392,.94,-2,'bate','mostrar'))
    s.cena(3,'EXISTEM EXCEÇÕES',None,('pasta_capa',-200,0,.66,-4,'esq',.1),('juiz',250,70,.78,3,'dir','processo'),(t('NOVO PROCESSO, OU LEI',V),0,390,.92,-2,'bate','previstos'))
    s.cena(4,'APARECEU MESMO ASSIM?',2,('certid',-225,20,.66,-4,'esq',.1),('advo',235,60,.82,3,'dir','defesa'),(t('PEÇA A CORREÇÃO',G),0,390,.92,-2,'bate','correção'))
    s.cena(5,'REABILITAÇÃO',3,('num2',-210,10,.80,-4,'cai',.1),('justica',225,10,.66,3,'dir','pedir'),(t('SE CUMPRIR OS REQUISITOS'),0,390,.94,-2,'bate','requisitos'))
    s.cena(6,'O QUE ELA FAZ',None,('pasta_capa',-170,0,.70,-3,'esq',.1),('cadeado',220,20,.80,5,'cai','sigilo'),(t('REGISTROS EM SIGILO',G),0,390,.92,-2,'bate','registros'))
    s.cena(7,'E ANTES DOS 18?',4,('jov1',-225,70,.90,-3,'esq',.1),(BL(['ATO','INFRACIONAL'],A2,110,560,320),205,-90,.82,4,'pop','ato'),(t('NÃO É CONDENAÇÃO CRIMINAL',G),0,390,.94,-2,'bate','Não é'))
    s.fim('cj_ant')
def defensoria():
    s=F('defensoria','p_areia',Cd,1.1); capa(s,'jv_def','PRECISA DE ADVOGADO','E NÃO PODE PAGAR?','PROCURE A','DEFENSORIA',[('jov1',320,905,.78,-3),('defen',755,880,.54,4)],cb=(OU,AZ))
    s.cena(2,'DEFENSORIA PÚBLICA',None,('defen',0,-10,.92,-2,'cai',.1),(t('É UM DIREITO SEU',G),0,390,.92,-2,'bate','direito'))
    s.cena(3,'ELA ATENDE',1,('adv',-245,60,.80,-3,'esq',.1),(t('CRIMINAL',V),190,-200,.66,3,'bate','criminal'),(t('MEDIDA',(A2,BR)),190,-50,.66,-3,'bate','medida'),(t('FAMÍLIA',G),190,100,.66,3,'bate','família'),(t('E OUTROS ASSUNTOS'),0,390,.92,-2,'bate','outros'))
    s.cena(4,'O QUE LEVAR',2,('ident',-190,-120,.56,-4,'esq','documento'),('moeda',245,-90,.60,4,'cai','renda'),('pasta_capa',0,140,.52,-2,'sobe','número'),(t('LEVE TUDO ISSO'),0,398,.86,-2,'bate','processo'))
    s.cena(5,'PRESO OU INTERNADO?',3,('cadeado',-245,-10,.66,-4,'cai',.1),('mae',215,70,.86,3,'dir','família'),(t('A FAMÍLIA PODE PROCURAR',G),0,390,.94,-2,'bate','procurar'))
    s.cena(6,'CONTE TUDO',None,('jov1',-245,70,.82,-3,'esq',.1),('adv',245,60,.82,3,'dir',.25),(t('CONVERSA RESERVADA',G),0,390,.92,-2,'bate','reservada'))
    s.cena(7,'NÃO ENTENDEU?',4,('jova',-225,70,.90,-3,'esq',.1),(BL(['PODE','REPETIR?'],VD,120,560,320),205,-90,.82,4,'pop','Pergunte'),(t('PERGUNTE ATÉ ENTENDER'),0,390,.92,-2,'bate','até'))
    s.fim('cj_def')
def saidinha():
    s=F('saidinha','m_vinho',Ca,1.1); capa(s,'jv_sai','A SAIDINHA','ACABOU?','O QUE A LEI','DIZ HOJE',[('jov2',320,905,.78,-3),('porta',770,870,.56,5)],cb=(OU,AZ))
    s.cena(2,'O QUE MUDOU',1,('num2024',-200,0,.84,-4,'cai',.1),('livros',235,50,.60,4,'dir','estudo'),(t('SÓ PARA ESTUDAR',V),0,390,.92,-2,'bate','só para'))
    s.cena(3,'PARA QUAL ESTUDO?',2,('escola',-225,0,.60,-3,'esq',.1),(t('CURSO',(A2,BR)),215,-190,.60,3,'bate','curso'),(t('MÉDIO',G),215,-50,.60,-3,'bate','médio'),(t('SUPERIOR',V),215,90,.60,3,'bate','superior'),(t('NO REGIME SEMIABERTO'),0,390,.92,-2,'bate','semiaberto'))
    s.cena(4,'QUEM FICA DE FORA',None,('pasta_capa',-190,0,.70,-3,'esq',.1),('selo1',230,-60,1.8,8,'pop','fica de',12),(t('HEDIONDO OU COM VIOLÊNCIA',V),0,390,.94,-2,'bate','violência'))
    s.cena(5,'QUEM AUTORIZA',3,('juiz',-225,50,.90,-3,'esq',.1),(BL(['BOM','COMPORTAMENTO'],VD,110,580,320),205,-80,.80,4,'pop','bom'),(t('É O JUIZ'),0,390,.86,-2,'bate','o juiz'))
    s.cena(6,'O CRIME FOI ANTES?',None,('calendario',-225,10,.66,-4,'cai',.1),('adv',235,60,.82,3,'dir','defensor'),(t('PERGUNTE QUAL REGRA VALE',G),0,390,.94,-2,'bate','qual regra'))
    s.cena(7,'CONSEGUIU SAIR?',4,('jov2',-225,70,.90,-3,'esq',.1),('relogio',225,-10,.60,5,'cai','horário'),(t('RESPEITE AS CONDIÇÕES',G),0,390,.92,-2,'bate','condições'))
    s.fim('cj_sai')
if __name__=='__main__':
    if not os.path.exists(S.O+'cj_sai2.png'): pecas2(); open(S.O+'cj_sai2.png','w').close()
    for k in sys.argv[1:] or Y2: globals()[k](); print(k)
