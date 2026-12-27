from passos import *
NOME='HIGH FADE'; EXTRA='DEGRADÊ ALTO'; TITULO=('PASSO A PASSO','HIGH FADE','AULA 23'); COR=('#E0523E','#5C1420'); MUSICA=(108,2)
FALAS=["Rai feide do zero, passo a passo!","Rai feide é o degradê alto. A pele sobe até a têmpora, e o topo fica bem marcado.","Passo um: pente dois em toda a lateral e atrás.","Passo dois: máquina sem pente. Marca a linha na altura da têmpora, e limpa tudo embaixo.","Passo três: abre a alavanca, e sobe um dedo. Aqui o espaço é curto!","Passo quatro: pente um, e sobe mais meio dedo, até quase encostar no topo.","Passo cinco: apaga as marcas, com a ponta da máquina.","Passo seis: acerta o topo na tesoura, e finaliza.","Rai feide pronto! Você teria coragem de usar tão alto? Escreve aqui nos comentários!"]
PASSOS=[(2,U(6,.82,.03),M_,'PENTE 2  •  6 mm',None,''),(3,U(0,.52,.01),M_,'SEM PENTE',.52,''),(4,U(1.5,.61,.01),M_,'ALAVANCA ABERTA',.61,''),(5,U(3,.70,.02),M_,'PENTE 1  •  3 mm',.70,''),(6,FADE(.46,.36,0,6.5),M_,'APAGA AS MARCAS',None,'ponta'),(7,TOP(21),T_,'TOPO NA TESOURA',None,'')]
ROSTO=(.6,.2,1.3,(-.08,.06),6,.07,-.16)
OBJETOS=[('maq',(-1.40,-1.0,.15),1.05,(0,-.25,.3)),('tes',(1.36,-1.0,.15),.85,(0,.3,-.2))]
