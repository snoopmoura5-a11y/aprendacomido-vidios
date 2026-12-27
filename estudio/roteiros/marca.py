from passos import *
NOME='TIRAR A MARCA'; PRONTO=''; TITULO=('DEGRADÊ SEM','MARCA','AULA 20'); COR=('#D9485F','#5E1430'); MUSICA=(106,2)
FALAS=["Seu degradê fica marcado? Aprende a tirar a marca!","A marca aparece quando fica um degrau, entre um pente e outro.","Passo um: penteia o cabelo, e procura a marca com uma luz boa.","Passo dois: na marca de baixo, máquina sem pente, com a alavanca aberta. Só em cima dela.","Passo três: vai fechando a alavanca aos poucos, com a ponta da máquina.","Passo quatro: na marca de cima, pente um com a alavanca aberta, sem apertar.","Passo cinco: sobrou sombra? Tesoura sobre o pente, tirando só a pontinha.","Marca apagada! A sua fica mais embaixo, ou mais em cima? Escreve aqui nos comentários!"]
DEGRAU=lambda v,ax:np.where(v<.28,.6,np.where(v<.56,6.,np.where(v<.80,14.,99.)))
PASSOS=[(1,DEGRAU,M_,'POR QUE MARCA?',None,''),(2,None,'pente','ACHA A MARCA',.28,''),(3,lambda v,ax:np.where((v>.24)&(v<.42),1.5+4.5*np.clip((v-.28)/.14,0,1),99.),M_,'ALAVANCA ABERTA',.28,''),(4,FADE(.16,.42,.4,7),M_,'FECHA AOS POUCOS',None,'ponta'),(5,FADE(.44,.36,4.5,14),M_,'PENTE 1 ABERTO',.56,''),(6,FADE(.16,.68,.4,16),'tespente','TESOURA SOBRE PENTE',None,'')]
ROSTO=(.0,.1,.45,(.09,-.04),6,.09,-.20)
OBJETOS=[('maq',(1.40,-1.0,.20),1.05,(0,.25,-.3))]
SEMNUM=1; FINAL='MARCA APAGADA!'  # a 1a cena e explicacao, sem numero (a voz comeca o passo um na 2a)
