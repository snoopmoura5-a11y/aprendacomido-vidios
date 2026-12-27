from passos import *
NOME='MID FADE'; EXTRA='DEGRADÊ MÉDIO'; TITULO=('PASSO A PASSO','MID FADE','AULA 22'); COR=('#6C5CE7','#2A1E6B'); MUSICA=(104,1)
FALAS=["Mid feide do zero, passo a passo!","Mid feide é o degradê médio. A linha fica no meio da lateral, um pouco acima da orelha.","Passo um: pente três em toda a lateral e atrás.","Passo dois: máquina sem pente. Marca a linha acima da orelha, e limpa tudo embaixo.","Passo três: abre a alavanca, e sobe um dedo.","Passo quatro: pente um, e sobe mais um dedo.","Passo cinco: pente dois, pra juntar com a parte de cima.","Passo seis: apaga as marcas com a ponta da máquina, e faz o contorno.","Mid feide pronto! Você prefere o baixo, o médio, ou o alto? Escreve aqui nos comentários!"]
PASSOS=[(2,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(3,U(0,.34,.01),M_,'SEM PENTE',.34,''),(4,U(1.5,.42,.01),M_,'ALAVANCA ABERTA',.42,''),(5,U(3,.50,.01),M_,'PENTE 1  •  3 mm',.50,''),(6,U(6,.60,.03),M_,'PENTE 2  •  6 mm',None,''),(7,FADE(.28,.42,0,10),M_,'APAGA AS MARCAS',None,'ponta')]
ROSTO=(.9,.25,1.1,(.11,.06),-5,.08,-.15)
OBJETOS=[('maq',(1.40,-1.0,.20),1.05,(0,.25,-.3)),('pente',(-1.34,-1.0,.10),.78,(0,-.35,.2))]
