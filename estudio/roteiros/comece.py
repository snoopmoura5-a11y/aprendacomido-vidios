from passos import *
NOME='SEJA BARBEIRO'; PRONTO=''; TITULO=('COMECE POR AQUI','SEJA BARBEIRO','AULA 19'); COR=('#E08A2E','#7A3410'); MUSICA=(100,0)
FALAS=["Quer ser barbeiro, e não sabe por onde começar? Segue esse caminho!","Passo um: treina na cabeça de boneca, antes de pegar cliente.","Passo dois: aprende a passar um pente só, com a mão firme.","Passo três: aprende o corte social, juntando dois pentes.","Passo quatro: agora sim, o degradê. Sem pressa, linha por linha.","Passo cinco: treina a tesoura, tirando pouco de cada vez.","Passo seis: contorno, e higiene. Ferramenta desinfetada, e lâmina nova em cada cliente!","Em qual passo você tá hoje? Escreve aqui nos comentários!"]
PASSOS=[(1,None,'pente','TREINA NO BONECO',None,''),(2,U(13,.80),M_,'UM PENTE SÓ',None,''),(3,FADE(.10,.60,6,13),M_,'CORTE SOCIAL',.32,''),(4,FADE(.10,.60,0,11),M_,'DEGRADÊ',.46,'ponta'),(5,TOP(20),T_,'TESOURA',None,''),(6,None,'cont','CONTORNO + HIGIENE',None,'')]
ROSTO=(.85,.3,1.2,(.10,.10),-4,-.06,.14)
OBJETOS=[('maq',(-1.40,-1.0,.10),1.0,(0,-.2,.4)),('pente',(1.36,-1.0,.15),.80,(0,.35,.2))]
