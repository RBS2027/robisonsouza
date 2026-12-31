# -*- coding: utf-8 -*-
"""Cinco videos para jovens (31/12/2026)."""
import sys, os
from filmes_ref import *
from roteiros_jov import Y
monta.FUND.update({k:[b for _,b in v] for k,v in Y.items()})
def cta_j(n,t1,t2,site):
    L_=Camada(960,1010); folha(L_,ret(66,52,828,900),OU,sombra=20); folha(L_,ret(50,36,828,900),AZ,sombra=10); fita(L_,460,36,190,52,-3)
    txt(L_,t1,464,160,72,BR,larg=720); txt(L_,t2,464,284,124,OU,larg=740); txt(L_,'Ficou com dúvida?',464,376,50,BR,'Montserrat')
    folha(L_,ret(96,414,736,212),OU,sombra=12); txt(L_,'chame no WhatsApp',464,470,44,AZ,'Montserrat'); txt(L_,'(11) 92088-2893',464,596,114,AZ,larg=680)
    txt(L_,'Menor de 18 anos: chame junto com',464,680,32,BR,'Montserrat',larg=720); txt(L_,'seu pai, sua mãe ou responsável.',464,722,32,BR,'Montserrat',larg=720)
    txt(L_,'Robison Souza',464,796,52,BR,'Montserrat'); txt(L_,'Psicólogo · CRP 06/156275',464,842,34,A3,'Montserrat'); txt(L_,site,464,896,36,OU,'Montserrat'); salva(n,L_)
def jovem(n,capuz,pele,cab,longo=0):
    L_=Camada(560,760)
    if longo: folha(L_,[(160,230),(180,90),(280,50),(380,90),(400,230),(424,420),(136,420)],cab,sombra=14)
    folha(L_,[(50,720),(80,480),(180,396),(380,396),(480,480),(510,720)],BR,sombra=24); folha(L_,[(64,720),(92,490),(186,408),(374,408),(468,490),(496,720)],capuz,sombra=1,forca=0)
    folha(L_,[(150,420),(200,330),(360,330),(410,420),(340,470),(280,486),(220,470)],capuz,sombra=9)
    folha(L_,[(236,326),(324,326),(324,404),(280,436),(236,404)],pele,sombra=5); folha(L_,[(280+104*math.cos(t),238+126*math.sin(t)) for t in np.linspace(0,6.28,26)[:-1]],pele,sombra=10)
    if longo: folha(L_,[(172,240),(178,130),(280,84),(382,130),(388,240),(350,170),(250,150)],cab,sombra=6)
    else: folha(L_,[(168,206),(176,118),(236,74),(326,72),(386,120),(392,206),(360,158),(300,146),(214,152)],cab,sombra=6)
    [circ(L_,x,244,9,TI,sombra=1,forca=0) for x in (240,320)]; traco(L_,lambda c:(c.move_to(250,304),c.curve_to(268,320,292,320,310,304)),'7a3f30',7,1)
    [traco(L_,lambda c:(c.move_to(x,470),c.line_to(x+d,590)),BR,8,2) for x,d in ((250,-6),(310,6))]; folha(L_,[(180,610),(380,610),(400,720),(160,720)],capuz,sombra=6); salva(n,L_)
def pecas_jov():
    P.rng=np.random.default_rng(77)
    for n,c in (('jv_rec',('2f5d50','376b5c',OU)),('jv_tor',('1b2744','24386a','e6b98f')),('jv_man',('3f5f8a','4c6f9e','f1e2b6')),('jv_dro',('b9683a','c87a4b','cfe0d8')),('jv_pro',('5a2430','6b2f3c','f1d9a0'))): fundo(n,*c)
    jovem('jov1',A2,'b9825c','1c1a1c'); jovem('jov2',VM,'8a5a3c','17120f'); jovem('jov3',VD,PELE,'6b4226'); jovem('jova',OU,'a8714c','1c1a1c',1)
    for n,a,b in (('num6','6','meses'),('num24','24','horas'),('num25','2 a 5','anos')):
        L_=Camada(560,520); folha(L_,ret(30,26,476,440),BR,sombra=9); txt(L_,a,268,356,330,VM,larg=400); txt(L_,b,268,432,50,TI,'Montserrat'); salva(n,L_)
    # perna com tornozeleira
    L_=Camada(700,600); borda(L_,[(224,40),(446,40),(424,250),(432,390),(248,390),(240,250)],A2,sombra=20); folha(L_,[(262,350),(418,350),(424,450),(258,450)],'b9825c',sombra=4)
    folha(L_,[(236,440),(436,440),(470,480),(610,510),(640,560),(230,560)],BR,sombra=16); folha(L_,ret(226,540,420,32),VM,sombra=3)
    folha(L_,ret(232,352,216,74),TI,sombra=12); folha(L_,ret(290,322,140,134),'2b2f3a',sombra=10); circ(L_,360,388,24,'4fc27a',sombra=3); salva('perna',L_)
    L_=Camada(780,560); borda(L_,ret(50,60,660,430),BR,sombra=22); folha(L_,ret(66,76,628,398),CR,sombra=1,forca=0); folha(L_,[(66,76),(694,76),(380,300)],OU,sombra=12); circ(L_,380,292,58,VM,sombra=8); txt(L_,'!',380,326,96,BR,larg=60); txt(L_,'ORDEM DO JUIZ',380,440,76,AZ,larg=440); salva('ordem_env',L_)
    # bateria, celular, porta aberta
    L_=Camada(620,380); borda(L_,ret(50,60,470,240),AZ,sombra=20); folha(L_,ret(524,130,44,100),AZ,sombra=8); [folha(L_,ret(78+i*108,88,92,184),c_,sombra=4) for i,c_ in enumerate((VD,VD,VD,OU))]; salva('bateria',L_)
    L_=Camada(460,760); borda(L_,ret(50,40,350,660),TI,sombra=22); folha(L_,ret(72,96,306,530),'cfe0d8',sombra=1,forca=0); circ(L_,225,664,20,BR,sombra=2); folha(L_,ret(98,140,200,96),BR,sombra=5); folha(L_,ret(150,270,204,96),'9fd0b4',sombra=5); folha(L_,ret(98,400,170,96),BR,sombra=5); salva('celular',L_)
    predio('caps','CAPS',VD,'4f8a78'); predio('defen','DEFENSORIA',CR,A2,1); predio('justica','JUSTIÇA',CR,AZ,1)
    L_=Camada(820,620); borda(L_,ret(60,50,690,500),BR,sombra=22); folha(L_,ret(60,50,690,84),AZ,sombra=2); [circ(L_,100+i*44,92,13,c_,sombra=1,forca=0) for i,c_ in enumerate((VM,OU,VD))]; txt(L_,'PORTAL DO CNJ',405,232,92,AZ,larg=560); folha(L_,ret(110,270,590,84),A3,sombra=4); txt(L_,'portalbnmp.cnj.jus.br',405,326,44,TI,'Montserrat',larg=560); folha(L_,ret(250,400,310,96),VM,sombra=6); txt(L_,'CONSULTAR',405,474,66,BR,larg=270); salva('portal',L_)
    L_=Camada(980,760); 
    for i in range(5): folha(L_,ret(70+i*160,560-i*110,190,150+i*110),(CO,OU,A2,VD,VM)[i],sombra=14)
    traco(L_,lambda c:(c.move_to(850,120),c.line_to(850,20)),AZ,10,3); folha(L_,[(856,22),(940,48),(856,76)],OU,sombra=6); salva('degraus',L_)
    cta_j('cj_rec','ERRAR NÃO DEFINE','QUEM VOCÊ É','robisonsouza.com.br'); cta_j('cj_tor','UM DIA DE CADA VEZ','VOCÊ CHEGA LÁ','robisonsouza.com.br'); cta_j('cj_man','AINDA DÁ PARA','RECOMEÇAR','robisonsouza.com.br'); cta_j('cj_dro','VOCÊ NÃO ESTÁ','SOZINHO','robisonsouza.com.br'); cta_j('cj_pro','RESPEITAR A ORDEM','PROTEGE TODOS','robisonsouza.com.br')
def recomeco():
    s=F('recomeco','m_verde',Ca,1.1); capa(s,'jv_rec','MEDIDA','SOCIOEDUCATIVA','DÁ PARA','RECOMEÇAR',[('jov1',330,905,.78,-3),('degraus',745,880,.40,4)],cb=(OU,AZ))
    s.cena(2,'LIBERDADE ASSISTIDA',None,('jov1',-225,60,.88,-3,'esq',.1),('perita',225,60,.86,3,'dir','alguém'),(t('ACOMPANHA E ORIENTA',G),0,390,.92,-2,'bate','auxilia'))
    s.cena(3,'O SEU PLANO',1,(D('MEU PLANO',A2,['COMIGO','COM A FAMÍLIA','COM A EQUIPE']),-120,90,.76,-2,'sobe',.1),('mae',290,150,.66,3,'dir','família',9)); s.selos(s.ant[2] if False else s.ant[-2],['plano','com você','família'])
    s.cena(4,'OS SEUS OBJETIVOS',2,('jova',-225,70,.90,-3,'esq',.1),(BL(['EU QUERO','ESTUDAR'],VD,110,560,320),205,-90,.80,4,'pop','objetivos'),(t('ELES ENTRAM NO PLANO'),0,390,.92,-2,'bate','Eles'))
    s.cena(5,'REAVALIAÇÃO',3,('cal_base',0,10,.98,-2,'cai',.1),('num6',0,70,.90,-2,'cai','seis'),(t('NO MÁXIMO, A CADA 6 MESES'),0,385,.94,2,'bate','no máximo'))
    s.cena(6,'DÁ PARA PEDIR ANTES',None,('jov1',-280,70,.70,-3,'esq',.1),('mae',0,40,.70,0,'sobe','seus pais'),('advo',280,70,.70,3,'dir','defensor'),(t('PEÇA A REAVALIAÇÃO',G),0,385,.92,-2,'bate','reavaliação'))
    s.cena(7,'UM PASSO DE CADA VEZ',None,('degraus',0,30,.78,0,'sobe',.05),('escola',-265,-60,.46,-4,'pop','Escola'),(t('CURSO',(A2,BR)),-20,-120,.46,3,'bate','curso'),(t('TRABALHO',V),210,-205,.58,-3,'bate','trabalho'),(t('FAZ PARTE DA CAMINHADA'),0,392,.92,-2,'bate','caminhada'))
    s.fim('cj_rec')
def tornozeleira():
    s=F('tornozeleira','m_azul',Cb,1.1); capa(s,'jv_tor','TORNOZELEIRA','ELETRÔNICA','O QUE VOCÊ NÃO','PODE ESQUECER',[('perna',330,860,.68,-3),('jov2',760,910,.68,3)],cb=(OU,AZ))
    s.cena(2,'CUIDE DO APARELHO',1,('perna',-190,10,.80,-3,'esq',.1),('bateria',220,20,.70,4,'dir','bateria'),(t('SIGA AS ORIENTAÇÕES',G),0,390,.92,-2,'bate','orientações'))
    s.cena(3,'NÃO MEXA',2,('perna',-20,0,1.05,-2,'cai',.05),('selo1',290,-170,1.4,8,'pop','não abra',12),(t('NÃO TIRE. NÃO ABRA.',V),0,390,.92,-2,'bate','Não tire'))
    s.cena(4,'RESPONDA AO CONTATO',3,('celular',215,30,.74,4,'dir',.1),('jov2',-225,70,.90,-3,'esq',.2),(t('A EQUIPE CHAMOU? RESPONDA'),0,392,.94,-2,'bate','Responda'))
    s.cena(5,'DEU DEFEITO?',4,('celular',-225,20,.72,-4,'esq','Avise'),(BL(['DEU','DEFEITO'],VM,120,540,320,-1),205,-110,.80,4,'pop',.1),(t('AVISE NA HORA',G),215,150,.60,-3,'bate','na hora',16),(t('E GUARDE A PROVA'),0,390,.90,-2,'bate','guarde'))
    s.cena(6,'VAI MUDAR ALGO?',5,('casa',-240,-10,.38,-4,'esq','endereço'),('relogio',235,-20,.52,5,'cai','horário'),('advo',0,120,.62,0,'sobe','Peça',9),(t('PEÇA ANTES, PELA DEFESA',V),0,392,.94,-2,'bate','antes'))
    s.cena(7,'ELA PODE SAIR',None,('juiz',-225,50,.88,-3,'esq',.1),('perna',215,60,.66,3,'dir','retirar'),('selo0',330,-190,1.3,8,'pop','deixa',12),(t('QUANDO NÃO É MAIS NECESSÁRIA'),0,390,.94,-2,'bate','necessária'))
    s.fim('cj_tor')
def mandado():
    s=F('mandado','p_agua',Cc,1); capa(s,'jv_man','MANDADO DE PRISÃO','EM ABERTO?','RESPIRE. EXISTE','UM CAMINHO',[('jov3',320,905,.78,-3),('defen',755,880,.54,4)],cb=(OU,AZ))
    s.cena(2,'A CONSULTA OFICIAL',1,('portal',0,20,.94,-2,'cai',.1),(t('CONSELHO NACIONAL DE JUSTIÇA'),0,390,.94,-2,'bate','Conselho')); s.lupa(430,300,'portal',200,120,1.4)
    s.cena(3,'ATENÇÃO',None,('portal',-150,-20,.66,-4,'esq',.1),('cadeado',245,40,.76,5,'cai','mandado com'),(t('NÃO APARECEU? PODE EXISTIR',V),0,390,.94,-2,'bate','não garante'))
    s.cena(4,'FUGIR NÃO RESOLVE',None,('jov3',-200,70,.92,-3,'esq',.1),(BL(['E AGORA?'],VM,130,520,250),215,-120,.80,4,'pop','Fugir'),(t('VOCÊ NÃO PRECISA'),205,130,.60,-3,'bate','não precisa',16),(t('ENFRENTAR ISSO SOZINHO',G),0,390,.94,-2,'bate','enfrentar'))
    s.cena(5,'FALE COM A DEFESA',2,('adv',-225,50,.86,-3,'esq','advogado'),('defen',215,10,.68,3,'dir','Procure'),(t('NÃO PODE PAGAR? DEFENSORIA'),0,390,.94,-2,'bate','Defensoria'))
    s.cena(6,'APRESENTE-SE COM ELA',3,('jov3',-245,70,.80,-3,'esq',.1),('adv',10,60,.80,0,'sobe',.3),('justica',290,-60,.52,4,'dir','apresenta',2),(t('COM ORIENTAÇÃO',G),0,390,.88,-2,'bate','orientação'))
    s.cena(7,'O SEU DIREITO',None,('juiz',-225,50,.90,-3,'esq',.1),('num24',215,10,.84,5,'cai','vinte'),(t('VER UM JUIZ EM ATÉ 24 HORAS'),0,390,.94,-2,'bate','até'))
    s.fim('cj_man')
def drogas():
    s=F('drogas','p_areia',Cd,1.1); capa(s,'jv_dro','QUER PARAR','DE USAR DROGAS?','POR ONDE','COMEÇAR',[('jov2',320,905,.78,-3),('caps',755,880,.54,4)],cb=(OU,AZ))
    s.cena(2,'PEDIR AJUDA',None,('jov2',-225,70,.92,-3,'esq',.1),(BL(['EU PRECISO','DE AJUDA'],VD,104,560,320),205,-90,.82,4,'pop','ajuda'),(t('É O PRIMEIRO PASSO',G),0,390,.92,-2,'bate','primeiro'))
    s.cena(3,'VÁ DIRETO AO CAPS',1,('caps',0,-10,.92,-2,'cai',.1),(t('SEM ENCAMINHAMENTO',V),-120,265,.62,-3,'bate','sem encaminhamento',16),(t('SEM MARCAR CONSULTA'),60,395,.80,2,'bate','sem marcar'))
    s.cena(4,'ÁLCOOL E DROGAS',2,('caps',-190,0,.74,-3,'esq',.1),('perita',245,80,.80,3,'dir','cuida'),(t('CAPS AD CUIDA DE VOCÊ',G),0,390,.92,-2,'bate','mudar'))
    s.cena(5,'NÃO VÁ SOZINHO',3,('jov2',0,60,.84,0,'sobe',.1),('mae',-290,80,.70,-4,'esq','familiar'),('pai',290,80,.70,4,'dir','professor'),(t('LEVE ALGUÉM DE CONFIANÇA'),0,390,.94,-2,'bate','confiança'))
    s.cena(6,'EM CASA',4,('casa',-225,20,.46,-3,'esq',.1),(BL(['EU QUERO','AJUDA'],VD,120,540,320,-1),215,-60,.82,4,'pop','eu quero'),(t('ESCOLHA UMA HORA CALMA'),0,390,.92,-2,'bate','calma'))
    s.cena(7,'É URGENTE?',None,('celular',-215,20,.76,-4,'esq',.1),(T('192',330,VM,BR,maxw=560),205,-60,.86,4,'pop','cento'),(t('LIGUE PARA O SAMU',V),0,390,.92,-2,'bate','Ligue'))
    s.fim('cj_dro')
def protetiva():
    s=F('protetiva','m_vinho',Ca,1.1); capa(s,'jv_pro','RECEBEU MEDIDA','PROTETIVA?','LEIA ISTO','ANTES DE TUDO',[('jov1',320,905,.78,-3),('ordem_env',755,890,.54,5)],cb=(OU,AZ))
    s.cena(2,'ELA JÁ VALE',1,('juiz',-225,50,.88,-3,'esq',.1),('cadeado',225,10,.70,4,'cai','vale'),(t('MESMO SEM PROCESSO CRIMINAL'),0,390,.94,-2,'bate','sem processo'))
    s.cena(3,'CONTATO PROIBIDO?',2,('celular',-215,20,.76,-4,'esq',.1),('selo1',-130,-150,1.5,8,'pop','Não mande',12),(t('NEM MENSAGEM',V),215,-70,.62,3,'bate','mensagem'),(t('NEM RECADO',V),215,110,.62,-3,'bate','nem peça'))
    s.cena(4,'DESCUMPRIR É CRIME',None,('justica',-190,0,.74,-3,'esq',.1),('num25',235,20,.80,5,'cai','dois a'),(t('RECLUSÃO E MULTA',V),0,390,.90,-2,'bate','reclusão'))
    s.cena(5,'NÃO CONCORDA?',3,('adv',-225,50,.84,-3,'esq','advogado'),('defen',215,10,.68,3,'dir','Defensoria'),(t('QUEM MUDA A ORDEM É O JUIZ'),0,390,.94,-2,'bate','o juiz'))
    s.cena(6,'O JUIZ PODE MANDAR',4,('sala',0,-10,.80,-2,'cai',.05),('perita',-265,150,.56,-3,'esq','programa',9),('jov1',265,150,.56,3,'dir','acompanhamento',9),(t('GRUPO E ACOMPANHAMENTO',G),0,392,.92,-2,'bate','psicossocial'))
    s.cena(7,'APROVEITE A AJUDA',None,('jov1',-225,70,.90,-3,'esq',.1),('degraus',220,-20,.50,3,'sobe','aprender'),(t('DÁ PARA AGIR DIFERENTE'),0,390,.92,-2,'bate','outro jeito'))
    s.fim('cj_pro')
if __name__=='__main__':
    if not os.path.exists(S.O+'ordem_env.png'): pecas_jov()
    for k in sys.argv[1:] or Y: globals()[k](); print(k)
