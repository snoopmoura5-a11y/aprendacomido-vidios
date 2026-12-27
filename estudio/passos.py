import numpy as np
sm=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
# v = altura no lado (0 = pé/nuca, .30 topo da orelha, .55 têmpora, .95 topo);  comprimentos em mm
TOPO=30.
def U(mm,ate,curva=.07): return lambda v,ax:np.where(v<ate+curva,mm+ (TOPO-mm)*sm(v,ate,ate+curva),99.)
def TOP(mm): return lambda v,ax:np.where(v>.84,mm+0*v,99.)
def FADE(z0,larg,ini=0.,fim=6.):  # transição lisa
    return lambda v,ax:np.where(v<z0+larg,ini+(fim-ini)*np.clip((v-z0)/larg,0,1)**1.2,99.)
MOI=.30
def LADO(f): return lambda v,ax:np.where(ax>MOI,f(v,ax),99.)
M_='maq'; T_='tes'
PHI=None
LAT=lambda f:(lambda v,ax:np.where(PHI<118,f(v,ax),99.))
SID=lambda f:(lambda v,ax:(lambda m,k:np.where(m<90,m+(40-m)*k,99.))(f(v,ax),(1-sm(PHI,34,52))*sm(v,.56,.70)))  # so lados e nuca: nao mexe na linha da testa (usar em degrade alto)
TODO=lambda mm:(lambda v,ax:mm+0*v)
FRT=lambda v,ax:np.where(v>.84,9+5*np.clip((60-PHI)/60,0,1),99.)
TXT=lambda v,ax:np.where(v>.80,23+9*np.sin(PHI*.31)*np.sin(v*31),99.)
FRL=lambda v,ax:np.where(v>.82,26+14*np.clip((75-PHI)/75,0,1),99.)
# (frase, funcao de corte|None, ferramenta, etiqueta, linha v|None, extra)
S={
'social':[(1,None,'pente','MOLHA E PENTEIA',.86,'gotas'),(2,U(13,.80),M_,'PENTE 4  •  13 mm',None,''),(3,U(6,.32),M_,'PENTE 2  •  6 mm',.32,''),(4,FADE(.26,.34,6,13),M_,'PENTE 3  •  10 mm',None,''),(5,TOP(20),T_,'TESOURA',None,''),(6,None,'cont','CONTORNO',None,'')],
'degrade':[(1,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(2,U(0,.46,.01),M_,'SEM PENTE',.46,''),(3,U(1.5,.55,.01),M_,'ALAVANCA ABERTA',.55,''),(4,U(3,.64,.01),M_,'PENTE 1  •  3 mm',.64,''),(5,U(6,.74,.03),M_,'PENTE 2  •  6 mm',None,''),(6,FADE(.40,.42,0,9),M_,'FECHA A ALAVANCA',None,'ponta'),(7,None,'cont','CONTORNO + NAVALHA',None,'')],
'lowfade':[(2,U(10,.80),M_,'PENTE 3  •  10 mm',None,''),(3,U(0,.18,.01),M_,'SEM PENTE',.18,''),(4,U(1.5,.235,.01),M_,'ALAVANCA ABERTA',.235,''),(5,U(3,.29,.01),M_,'PENTE 1  •  3 mm',.29,''),(6,U(6,.36,.03),M_,'PENTE 2  •  6 mm',None,''),(7,FADE(.13,.30,0,10),M_,'APAGA AS MARCAS',None,'ponta')],
'disfarcado':[(2,U(13,.80),M_,'PENTE 4  •  13 mm',None,''),(3,U(10,.56),M_,'PENTE 3  •  10 mm',.56,''),(4,U(6,.34),M_,'PENTE 2  •  6 mm',.34,''),(5,U(3,.12),M_,'PENTE 1  •  3 mm',.12,''),(6,FADE(.05,.82,3,18),'tespente','TESOURA SOBRE PENTE',None,''),(7,None,'cont','CONTORNO',None,'')],
'moicano':[(1,None,'riscos','MARCA AS LINHAS',None,'riscos'),(2,None,'pente','PRENDE O MEIO',None,'prende'),(3,LADO(lambda v,ax:0*v+6),M_,'PENTE 2  •  6 mm',None,'riscos'),(4,LADO(FADE(.22,.45,0,6)),M_,'DEGRADÊ EMBAIXO',.46,''),(5,None,T_,'TESOURA',None,'crista'),(6,None,'pomada','CONTORNO + POMADA',None,'levanta')],
'raspado':[(1,TODO(10),M_,'PENTE 3  •  10 mm',None,''),(2,TODO(9.6),M_,'VÁRIAS DIREÇÕES',None,''),(3,U(6,.56),M_,'PENTE 2  •  6 mm',.56,''),(4,U(3,.26),M_,'PENTE 1  •  3 mm',.26,''),(5,FADE(.10,.62,2.5,9.6),M_,'MARCAS + CONTORNO',None,'ponta')],
'militar':[(1,U(6,.82,.03),M_,'PENTE 2  •  6 mm',None,''),(2,U(3,.48,.02),M_,'PENTE 1  •  3 mm',.48,''),(3,U(0,.18,.01),M_,'SEM PENTE',.18,''),(4,FADE(.14,.62,0,6),M_,'APAGA AS MARCAS',None,'ponta'),(5,FRT,T_,'TESOURA',None,''),(6,None,'cont','CONTORNO RETO',None,'')],
'mullet':[(1,None,'pente','SEPARA EM 3 PARTES',None,''),(2,LAT(U(10,.78)),M_,'PENTE 3  •  10 mm',None,''),(3,LAT(FADE(.12,.55,1.5,10)),M_,'DEGRADÊ DO LADO',None,'ponta'),(4,TOP(24),T_,'TESOURA EM CAMADAS',None,''),(5,None,'pontas','SÓ AS PONTAS',None,''),(6,None,'pomada','CONTORNO + POMADA',None,'arruma')],
'navalhado':[(1,U(6,.82,.03),M_,'PENTE 2  •  6 mm',None,''),(2,U(0,.56,.01),M_,'SEM PENTE',.56,''),(3,U(1.5,.65,.01),M_,'ALAVANCA ABERTA',.65,''),(4,U(3,.74,.01),M_,'PENTE 1  •  3 mm',.74,''),(5,FADE(.52,.32,0,6),M_,'APAGA AS MARCAS',None,'ponta'),(6,None,'navalha','ESPUMA + NAVALHA',None,''),(7,None,'cont','CONTORNO + LOÇÃO',None,'')],
'barba':[(1,None,'','PENTEIA PRA BAIXO',None,''),(2,None,'','PENTE 3  •  10 mm',None,''),(3,None,'','LINHA DO PESCOÇO',None,''),(4,None,'','LINHA DA BOCHECHA',None,''),(5,None,'','JUNTA COM O CABELO',None,''),(6,None,'','NAVALHA + ÓLEO',None,'')],
'tclassico':[(1,None,'pente','MOLHA E SEPARA',.86,'gotas'),(2,U(15,.80),'tespente','TESOURA SOBRE PENTE',None,''),(3,FADE(0,.45,6,15),'tespente','MAIS CURTO EMBAIXO',.40,''),(4,TOP(23),T_,'TOPO NOS DEDOS',None,''),(5,TOP(21),T_,'CONFERE O CORTE',None,'penteia'),(6,None,'contes','CONTORNO NA TESOURA',None,'')],
'tdegrade':[(1,None,'pente','SECO E PENTEADO',None,''),(2,FADE(0,.85,5,22),'tespente','PENTE INCLINADO',None,''),(3,FADE(0,.82,2.5,16),'tespente','SOBE DEVAGAR',None,''),(4,FADE(.03,.80,1.2,14),'tespente','TIRA AS MARCAS',.45,''),(5,TOP(20),T_,'TOPO NOS DEDOS',None,''),(6,None,'contes','CONTORNO NA TESOURA',None,'')],
'tcamadas':[(1,None,'pente','MOLHA E DIVIDE',None,'gotas'),(2,None,'pontas2','CORTA AS PONTAS',None,''),(3,U(23,.84),'tespente','CRIA AS CAMADAS',None,''),(4,FRL,T_,'FRENTE MAIOR',None,''),(5,TXT,'textura','TESOURA EM PÉ',None,''),(6,None,'finaliza','SECA + POMADA',None,'')],
'botox':[(1, None, '', 'CONFERE O PRODUTO', None, ''), (2, None, '', 'SHAMPOO ANTIRRESÍDUO', None, ''), (3, None, '', 'PASSA O PRODUTO', None, ''), (4, None, '', 'TEMPO DO RÓTULO', None, ''), (5, None, '', 'SECA BEM', None, ''), (6, None, '', 'PRANCHA', None, '')],
'selagem':[(1, None, '', 'FORMOL É PROIBIDO!', None, ''), (2, None, '', 'TESTE DE MECHA', None, ''), (3, None, '', 'LAVA E SECA', None, ''), (4, None, '', 'LUVA + MÁSCARA', None, ''), (5, None, '', 'TEMPO DO RÓTULO', None, ''), (6, None, '', 'SECA + PRANCHA', None, '')],
'reflexo':[(1, None, '', 'TESTE 2 DIAS ANTES', None, ''), (2, None, '', 'TOUCA E AGULHA', None, ''), (3, None, '', 'MISTURA NA MEDIDA', None, ''), (4, None, '', 'PASSA NOS FIOS', None, ''), (5, None, '', 'ENXÁGUA NA TOUCA', None, ''), (6, None, '', 'MATIZA + HIDRATA', None, '')],
}

