from passos import *
NOME='PEZINHO'; CABECA=.85; FINAL='PEZINHO NA RÉGUA!'; TITULO=('RETO, SEM ERRAR','PEZINHO','AULA 28'); COR=('#2E8FD8','#0F3A66'); MUSICA=(100,-1); NAV=.10
FALAS=["Pezinho na régua, sem errar! Olha o passo a passo!","Passo um: penteia o cabelo, e procura a linha natural. Não inventa outra!","Passo dois: pente dois na lateral e atrás, pra linha aparecer.","Passo três: máquina sem pente, só na pontinha, pra limpar embaixo.","Passo quatro: máquina de acabamento. Vai da costeleta até a nuca, seguindo a linha.","Passo cinco: espuma, e navalha com lâmina nova. Estica a pele, e passa de leve.","Passo seis: dá um passo pra trás, e confere se os dois lados tão iguais.","Você prefere a nuca reta, ou arredondada? Escreve aqui nos comentários!"]
PASSOS=[(1,None,'pente','ACHA A LINHA NATURAL',None,''),(2,U(6,.80),M_,'PENTE 2  •  6 mm',None,''),(3,U(0,.08,.02),M_,'SEM PENTE',.08,''),(4,None,'cont','MÁQUINA DE ACABAMENTO',None,''),(5,None,'navalha','ESPUMA + NAVALHA',None,''),(6,None,'olha','CONFERE OS 2 LADOS',None,'')]
ROSTO=(.2,.4,1.1,(.12,-.02),6,-.09,.22)
OBJETOS=[('navalha',(-1.52,-1.0,.15),.85,(0,-.3,.2)),('maq',(1.40,-1.0,.10),.85,(0,.25,-.3))]
