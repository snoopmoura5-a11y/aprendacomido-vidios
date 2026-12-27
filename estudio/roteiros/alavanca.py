from passos import *
NOME='A ALAVANCA'; TITULO=('COMO USAR','A ALAVANCA','AULA 24'); COR=('#3E7BE0','#12295C'); MUSICA=(102,-1); SEMNUM=0; FINAL='ALAVANCA DOMINADA!'
FALAS=["Sabe pra que serve a alavanca da máquina? É o segredo do degradê!","Passo um: tira o volume com o pente três, e deixa a lateral igual.","Passo dois: alavanca fechada. Corta mais baixo, quase na pele.","Passo três: alavanca aberta. Deixa um pouquinho maior. Sobe um dedo.","Passo quatro: pente um com a alavanca aberta. Fica entre o um, e o dois.","Passo cinco: agora junta tudo. Vai da aberta pra fechada, aos poucos, em cima da marca.","Passo seis: faz o contorno. E no fim, limpa a lâmina, e pinga óleo, pra não puxar o cabelo.","Você usa mais a alavanca aberta, ou fechada? Escreve aqui nos comentários!"]
PASSOS=[(1,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(2,U(0,.32,.01),M_,'FECHADA = MAIS BAIXO',.32,''),(3,U(1.5,.41,.01),M_,'ABERTA = MAIS ALTO',.41,''),(4,U(4.5,.51,.02),M_,'PENTE 1 ABERTO',.51,''),(5,FADE(.26,.42,0,10),M_,'ABERTA → FECHADA',None,'ponta'),(6,None,'cont','CONTORNO + ÓLEO',None,'')]
ROSTO=(.3,.5,.9,(.10,.02),-7,-.05,.20)
OBJETOS=[('maq',(1.38,-1.0,.20),1.25,(0,.2,-.35))]
