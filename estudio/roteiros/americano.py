from passos import *
NOME='AMERICANO'; TITULO=('PASSO A PASSO','CORTE AMERICANO','AULA 18'); COR=('#3E63C9','#1A2A63'); MUSICA=(102,-1)
FALAS=["Corte americano do zero, passo a passo!","Passo um: pente três nas laterais e atrás, até a altura da têmpora.","Passo dois: pente dois, até dois dedos acima da orelha.","Passo três: pente um, só no pezinho e na costeleta.","Passo quatro: apaga as marcas com a alavanca, sempre de baixo pra cima.","Passo cinco: no topo, só tesoura. Deixa a franja maior, pra pentear pro lado.","Passo seis: faz o contorno, e finaliza com pomada.","Americano pronto! Você prefere a franja curta, ou comprida? Escreve aqui nos comentários!"]
PASSOS=[(1,U(10,.58),M_,'PENTE 3  •  10 mm',.58,''),(2,U(6,.36),M_,'PENTE 2  •  6 mm',.36,''),(3,U(3,.14),M_,'PENTE 1  •  3 mm',.14,''),(4,FADE(.05,.75,2,15),M_,'APAGA AS MARCAS',None,''),(5,FRL,T_,'FRANJA MAIOR',None,''),(6,None,'cont','CONTORNO + POMADA',None,'')]
ROSTO=(.7,.35,1.15,(.08,.05),0,.07,-.18)
OBJETOS=[('maq',(-1.40,-1.0,.10),1.0,(0,-.2,.4)),('tes',(1.42,-1.0,.30),.85,(0,.3,.2))]
