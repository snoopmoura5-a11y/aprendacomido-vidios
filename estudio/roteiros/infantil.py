from passos import *
NOME='CORTE INFANTIL'; PRONTO='CORTE SEM CHORO!'; TITULO=('SEM CHORO','CORTE INFANTIL','AULA 27'); COR=('#F2A52B','#8A4A12'); MUSICA=(112,3)
FALAS=["Cortar cabelo de criança sem choro? Segue esse passo a passo!","Passo um: mostra a máquina antes, e deixa a criança ouvir o barulho de longe.","Passo dois: molha pouco, e penteia com calma.","Passo três: pente quatro na lateral e atrás. Movimento leve, sem apertar.","Passo quatro: pente dois, só embaixo. E confere sempre se a lâmina não esquentou!","Passo cinco: topo na tesoura, tirando pouco. Se a criança mexer, para e espera.","Passo seis: contorno bem leve, sem navalha. E no final, elogia!","Seu filho fica quietinho, ou dá trabalho? Escreve aqui nos comentários!"]
PASSOS=[(1,None,'mostra','MOSTRA A MÁQUINA',None,''),(2,None,'pente','MOLHA E PENTEIA',None,'gotas'),(3,U(13,.80),M_,'PENTE 4  •  13 mm',None,''),(4,U(6,.32),M_,'PENTE 2  •  6 mm',.32,''),(5,TOP(20),T_,'TESOURA COM CALMA',None,''),(6,None,'cont','CONTORNO LEVE',None,'')]
ROSTO=(.9,.35,1.3,(.11,.11),-5,.08,-.12)
OBJETOS=[('maq',(-1.40,-1.0,.10),.95,(0,-.25,.4)),('pente',(1.36,-1.0,.15),.80,(0,.35,.2))]
