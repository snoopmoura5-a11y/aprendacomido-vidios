from passos import *
NOME='TOPETE'; CABECA=.83; TITULO=('PASSO A PASSO','TOPETE','AULA 30'); COR=('#7A4FD0','#2A1458'); MUSICA=(116,0)
FALAS=["Topete do zero, passo a passo!","Passo um: pente três na lateral e atrás, pra tirar o volume.","Passo dois: faz o degradê baixo, com a ponta da máquina.","Passo três: topo na tesoura. Atrás mais curto, e a frente mais comprida.","Passo quatro: contorno bem reto, da costeleta até a nuca.","Passo cinco: secador, de baixo pra cima, levantando a frente.","Passo seis: pomada na palma da mão, e puxa da frente pra trás.","Topete pronto! Você usa mais alto, ou mais baixo? Escreve aqui nos comentários!"]
PASSOS=[(1,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(2,FADE(.10,.50,0,10),M_,'DEGRADÊ BAIXO',None,'ponta'),(3,FRL,T_,'FRENTE MAIS COMPRIDA',None,''),(4,None,'cont','CONTORNO',None,''),(5,None,'secador','SECADOR PRA CIMA',None,''),(6,None,'finaliza','POMADA',None,'')]
ROSTO=(.5,.4,1.3,(.03,.10),4,.08,-.20)
OBJETOS=[('sec',(1.40,-1.0,-.05),.70,(0,.3,2.6)),('pomada',(-1.34,-1.0,.05),.85,(.2,-.2,.1))]
