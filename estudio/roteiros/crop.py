from passos import *
import passos
NOME='CROP'; TITULO=('FRANJA TEXTURIZADA','CROP','AULA 25'); COR=('#4FA84A','#17401F'); MUSICA=(105,1)
FALAS=["Corte cróp do zero, passo a passo!","Passo um: pente três na lateral e atrás, pra tirar o volume.","Passo dois: máquina sem pente até a altura da têmpora.","Passo três: abre a alavanca, usa o pente um, e apaga as marcas.","Passo quatro: topo na tesoura. Deixa a frente mais curta, caindo na testa.","Passo cinco: tesoura em pé, picotando as pontas. É isso que dá a textura.","Passo seis: faz o contorno. Depois, pomada efeito seco, jogando a franja pra frente.","Cróp pronto! Você usaria a franja curta assim? Escreve aqui nos comentários!"]
CRT=lambda v,ax:np.where(v>.80,15+7*np.sin(passos.PHI*.31)*np.sin(v*31),99.)
PASSOS=[(1,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(2,U(0,.44,.01),M_,'SEM PENTE',.44,''),(3,FADE(.38,.42,0,9),M_,'APAGA AS MARCAS',None,'ponta'),(4,lambda v,ax:np.where(v>.82,18-6*np.clip((60-passos.PHI)/60,0,1),99.),T_,'FRENTE MAIS CURTA',None,''),(5,CRT,'textura','TESOURA EM PÉ',None,''),(6,None,'pomada','CONTORNO + POMADA',None,'arruma')]
ROSTO=(.75,.35,1.2,(-.10,.0),-5,-.07,.12)
OBJETOS=[('tes',(-1.38,-1.0,.15),.95,(0,-.3,.3)),('pomada',(1.34,-1.0,.05),.85,(.2,.2,.1))]
