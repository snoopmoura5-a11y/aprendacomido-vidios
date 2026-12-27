import conf, comp as c,sys
from PIL import Image,ImageDraw,ImageFilter
K=c.K; T=dict(zero=('APRENDA A','CORTAR DO ZERO','AULA 1'),social=('PASSO A PASSO','CORTE SOCIAL','AULA 2'),degrade=('PASSO A PASSO','DEGRADÊ','AULA 3'),lowfade=('PASSO A PASSO','LOW FADE','AULA 4'),disfarcado=('PASSO A PASSO','DISFARÇADO','AULA 5'),raspado=('PASSO A PASSO','RASPADO','AULA 7'),militar=('PASSO A PASSO','CORTE MILITAR','AULA 8'),mullet=('PASSO A PASSO','MULLET','AULA 9'),navalhado=('PASSO A PASSO','NAVALHADO','AULA 10'),tclassico=('SÓ NA TESOURA','CLÁSSICO','AULA 12'),tdegrade=('SÓ NA TESOURA','DEGRADÊ','AULA 13'),tcamadas=('SÓ NA TESOURA','CAMADAS','AULA 14'),botox=('PASSO A PASSO','BOTOX CAPILAR','AULA 15'),selagem=('PASSO A PASSO','SELAGEM','AULA 16'),reflexo=('NA TOUCA, PASSO A PASSO','REFLEXO','AULA 17'),**({K:conf.A.TITULO} if conf.A else {}))[K]
im=c.bg(1.); p=Image.open(f'trab/{K}/capa3d.png'); _=[im.paste(z,q,z) for z,q in c.capa_telas()] if c.SITE else 0; s=p.getchannel('A').resize((270,480)).filter(ImageFilter.GaussianBlur(9)).resize((1080,1920)).point(lambda v:int(v*.42)); im.paste((20,12,14),(26,40),s); im.paste(p,(0,0),p)
d=ImageDraw.Draw(im); t=c.tag(T[2],(255,192,46,255),s=58); im.paste(t,(540-t.width//2,150),t)
d.text((540,320),T[0],font=c.F(64),fill='#FFFFFF',anchor='mm',stroke_width=8,stroke_fill='#0B1517')
z=150
while c.F(z).getlength(T[1])>960: z-=4
d.text((540,320+58+z*.55),T[1],font=c.F(z),fill='#FFD84A',anchor='mm',stroke_width=14,stroke_fill='#0B1517'); im.save(f'trab/{K}/capa.jpg',quality=94)
