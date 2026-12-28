from passos import *
NOME='6 ERROS'; CABECA=.85; FINAL='DEGRADÊ SEM ERRO!'; TITULO=('NÃO FAÇA ISSO','ERROS NO DEGRADÊ','AULA 29'); COR=('#D63A4A','#4A0F1E'); MUSICA=(104,1)
FALAS=["Seu degradê fica marcado? Olha esses seis erros!","Erro um: não tirar o volume antes. Passa o pente três primeiro.","Erro dois: começar alto demais. Marca a primeira linha baixa, que depois dá pra subir.","Erro três: pular a alavanca. Abre ela, e sobe um dedo.","Erro quatro: subir colado na cabeça. Usa o pente um, e sai pra fora no final.","Erro cinco: apertar a máquina, pra tirar a marca. Usa só a ponta, bem de leve.","Erro seis: não olhar de longe. Dá dois passos pra trás, e confere os dois lados.","Qual desses erros você já cometeu? Escreve aqui nos comentários!"]
PASSOS=[(1,U(10,.80),M_,'TIRE O VOLUME ANTES',None,''),(2,U(0,.18,.01),M_,'COMECE BAIXO',.18,''),(3,U(1.5,.26,.01),M_,'USE A ALAVANCA',.26,''),(4,U(3,.34,.02),M_,'SAIA PRA FORA',.34,''),(5,FADE(.13,.36,0,10),M_,'SÓ A PONTA, DE LEVE',None,'ponta'),(6,None,'olha','OLHE DE LONGE',None,'')]
ROSTO=(.95,-.1,.4,(.12,.12),-6,-.07,-.18)
OBJETOS=[('maq',(1.38,-1.0,.20),1.15,(0,.2,-.35))]
