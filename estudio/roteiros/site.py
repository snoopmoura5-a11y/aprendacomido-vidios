from passos import *
SITE=True
NOME='CRIEI ESTE SITE'; TITULO=('COMO EU CRIEI ESSE','SITE EM 3D','BASTIDORES'); COR=('#23868C','#0A2A35'); MUSICA=(102,1)
FALAS=["Esse sáite da Moura Stúdio ensina a cortar cabelo, e parece filme! Vou te contar como eu aprendi a fazer!",
"Passo um: a ideia. Conversei com a inteligência artificial, e pedi um sáite com o meu personagem.",
"Passo dois: a abertura. Eu fico no fundo, e as ferramentas giram na frente, em três-dê.",
"Passo três: a máquina se abre em camadas! Lâmina, motor, placa e bateria.",
"E não é só ela! O secador também abre, com a resistência, e a hélice girando.",
"O acabamento, a tesoura e a navalha, tudo separado, peça por peça.",
"Passo quatro: rolando a tela, o degradê acontece na sua frente!",
"Passo cinco: cada aula no seu lugar! Degradê, máquina, tesoura, barba e química.",
"Toca na aula, e aparece o vídeo, o que é, e o passo a passo.",
"O segredo é pedir, olhar e corrigir. Fui mudando, até ficar do meu jeito!",
"E você? Qual aula quer ver primeiro? Comenta aqui!"]
LABELS=['CRIEI ESTE SITE','1   A IDEIA','2   A ABERTURA','3   A MÁQUINA ABRE','O SECADOR','PEÇA POR PEÇA','4   O DEGRADÊ','5   CADA AULA NO LUGAR','VÍDEO + PASSO A PASSO','PEDIR, OLHAR, CORRIGIR','QUAL AULA PRIMEIRO?','@gersonbarber7_']
PASSOS=[(n,None,'',LABELS[n],None,'') for n in range(1,10)]
ROSTO=(.80,.35,1.25,(.12,.12),-4,.05,-.12)
OBJETOS=[('maq',(-1.40,-1.0,.10),1.0,(0,-.2,.4)),('tes',(1.40,-1.0,.25),.85,(0,.35,.2))]
CAPA_TELAS=['trab/site/capa/a.jpg','trab/site/capa/b.jpg']
