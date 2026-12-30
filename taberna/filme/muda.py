R='/home/user/aprendacomido-vidios/taberna/'
s=open(R+'index.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("#prota{position:relative;height:420vh;background:radial-gradient(90vmax 80vmax at 50% 62vh,#4a2412,#1b0f09 52%,var(--preto) 82%)}","#prota{position:relative;height:420vh;background:#070504}")
r("#prota .fixo{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}","""#prota .fixo{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}
#prota .fundo{position:absolute;inset:-6%;width:112%;height:112%;max-width:none;object-fit:cover;filter:blur(14px) brightness(.62);transform:scale(calc(1.12 - .1*var(--a,0)))}
#prota .fixo::before{content:"";position:absolute;inset:0;z-index:1;background:radial-gradient(60vmax 60vmax at 50% 58%,transparent,rgba(5,3,2,.78) 90%),linear-gradient(#000 54px,transparent 34%,transparent 80%,#000)}#prota h2,#cena3{z-index:2}""")
r("height:min(80svh,150vw);aspect-ratio:600/960}","height:min(82svh,150vw);aspect-ratio:640/1152}")
r("scale(calc(1.5 - .5*var(--a,0)))","scale(calc(1.24 - .24*var(--a,0)))")
r("{#cena3{height:min(76svh,138vw);","{#cena3{height:min(78svh,150vw);")
r('width="600" height="960"','width="640" height="1152"')
r("Hambúrguer que gira e se abre em camadas","Hambúrguer que se abre em camadas no ar")
r('<div class="fixo"><h2>O protagonista</h2>','<div class="fixo"><img class="fundo" alt="" data-src="i/fundo.webp"><h2>O protagonista</h2>')
i=s.index("#salao{position:relative");j=s.index("#salao .w{",i)
s=s[:i]+"""#salao{position:relative;height:min(100svh,940px);overflow:hidden;background:#0a0503;border-block:clamp(26px,6vh,64px) solid #000}
#salao video{position:absolute;inset:-3%;width:106%;height:106%;max-width:none;object-fit:cover;object-position:50% 50%;will-change:transform}@media(max-aspect-ratio:1/1){#salao video{object-position:24% 50%}}
#salao::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(6,3,2,.9),rgba(6,3,2,.35) 34%,transparent 56%,rgba(6,3,2,.4))}
"""+s[j:]
i=s.index('<div class="c" data-p="1">');j=s.index("\n",i)
s=s[:i]+'<video class="cena" data-src="v/salao.mp4" data-capa="i/salao.webp" muted loop playsinline preload="none" aria-label="Salão da taberna à noite, com lampiões, amigos brindando com chope, balcão e piso em ondas de Copacabana"></video>'+s[j:]
r('<video id="chapa" data-src="v/fogo.mp4"','<video class="cena" data-src="v/fogo.mp4" data-capa="i/fogo.webp"')
r("#critica{padding-block:clamp(70px,10vw,130px);background:var(--ouro);color:#1d0f06}","""#critica{position:relative;overflow:hidden;padding-block:clamp(80px,12vw,150px);background:#070403;border-bottom:clamp(26px,6vh,64px) solid #000}
#critica>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 70%}#critica::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(rgba(5,3,2,.9),rgba(5,3,2,.72))}#critica .w{position:relative;z-index:2}""")
r('<section id="critica">','<section id="critica"><img alt="" data-src="i/critica.webp">')
r("blockquote{margin:0;","blockquote{margin:0;text-align:center;text-shadow:0 2px 14px #000;")
r("#critica .g{display:grid;","#critica h2{text-align:center}#critica .g{display:grid;")
r("blockquote footer{margin-top:12px;","blockquote footer{margin-top:12px;color:var(--ouro);")
r('.grao{position:fixed;inset:0;','.grao{position:fixed;inset:-90px;')
r("/* 1 abertura */","body.pronto .grao{animation:gr 1s steps(1) infinite}@keyframes gr{0%{translate:0 0}17%{translate:-37px 22px}33%{translate:41px -31px}50%{translate:-19px -44px}67%{translate:28px 39px}83%{translate:-48px 7px}}\n/* 1 abertura */")
r(".cz img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .8s}",".cz img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 62%;transition:transform 1.4s ease-out}")
open(R+'index.html','w').write(s)

s=open(R+'site.js').read()
i=s.index("  const c = $('#chapa');");j=s.index("  camadas(); pinta();")
s=s[:i]+"""  $$('.cena').forEach(c => {
    c.poster = c.dataset.capa; if (calmo) return;
    new IntersectionObserver(e => {
      if (!e[0].isIntersecting) return c.pause();
      if (!c.src) c.src = c.dataset.src;
      c.play().catch(() => {});
    }, { rootMargin: '300px' }).observe(c);
  });
  if (!calmo) faiscas();
"""+s[j:]
i=s.index("/* ---------- protagonista ---------- */");j=s.index("const rola = () => {")
s=s[:i]+"""/* ---------- protagonista: cada ingrediente é uma foto que flutua ---------- */
const PECA = ['base', 'carne', 'queijo', 'bacon', 'tomate', 'cebola', 'alface', 'molho', 'topo'], fotos = [];
const NOME = ['Base do pão', 'Carne na brasa', 'Cheddar', 'Bacon', 'Tomate', 'Cebola roxa', 'Alface', 'Molho', 'Pão com gergelim'];
const pc = $('#cena3 canvas'), cx = pc.getContext('2d');
$('#cena3').insertAdjacentHTML('beforeend', NOME.map((n, i) => `<b class="${i % 2 ? 'd' : 'e'}" style="top:${(CAMADA[i].alt * 100).toFixed(1)}%">${n}</b>`).join(''));
let abre = 0, visto = false;
const desenha = t => {
  if (fotos.filter(f => f && f.complete && f.naturalWidth).length < 9) return;
  const a = abre * abre * (3 - 2 * abre); cx.clearRect(0, 0, 640, 1152);
  fotos.forEach((f, i) => {
    const c = CAMADA[i], v = calmo ? 0 : a * Math.sin(t / 900 + i * 1.3) * 5, g = calmo ? 0 : a * Math.sin(t / 1300 + i * 2.1) * .012;
    cx.save(); cx.translate(c.x + f.naturalWidth / 2, c.y + f.naturalHeight / 2 + (1 - a) * (c.fecha - 205) + v); cx.rotate(g);
    cx.drawImage(f, -f.naturalWidth / 2, -f.naturalHeight / 2); cx.restore();
  });
};
const anima = t => { if (!visto) return; desenha(t); requestAnimationFrame(anima); };
if (!calmo) new IntersectionObserver(e => { const v = e[0].isIntersecting; if (v && !visto) { visto = true; requestAnimationFrame(anima); } visto = v; }).observe(pc);
"""+s[j:]
a=s.index("  if (r.bottom > -H");b=s.index("  const f = $('#fim')")
s=s[:a]+"""  if (r.bottom > -H && r.top < 2 * H) {
    abre = calmo ? 1 : p < .46 ? p / .46 : p < .7 ? 1 : 1 - (p - .7) / .3;
    s.style.setProperty('--a', (abre * abre * (3 - 2 * abre)).toFixed(3)); $('#cena3').classList.toggle('aberto', abre > .93); if (calmo) desenha(0);
  }
  const l = $('#salao').getBoundingClientRect();
  if (!calmo && l.bottom > 0 && l.top < H) $('#salao video').style.transform = `scale(${(1 + (H - l.top) / (H + l.height) * .12).toFixed(4)})`;
"""+s[b:]
a=s.index("function camadas()");b=s.index("\n",a)
s=s[:a]+"function camadas() { PECA.forEach((n, i) => { const f = fotos[i] = new Image(); f.onload = ag; f.src = `peca/${n}.webp`; }); }"+s[b:]
open(R+'site.js','w').write(s)

import json,os,cv2,numpy as np
from pilha import *
os.makedirs(R+'peca',exist_ok=True); L=[]
for k in ORD:
    p=P[k];y,x=np.where(p[...,3]>.01);y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1
    c=p[y0:y1,x0:x1].copy(); c[...,:3]=np.clip(c[...,:3]*1.12,0,1); cv2.imwrite(R+f'peca/{k}.webp',(c*255).astype('uint8'),[cv2.IMWRITE_WEBP_QUALITY,84]); L.append(dict(x=int(x0),y=int(y0),fecha=DY[k],alt=round(float((y0+y1)/2/1152),3)))
L[7]['alt']=.198;L[8]['alt']=.115;L[6]['alt']=.268
d=open(R+'dados.js').read().split('// altura')[0]
open(R+'dados.js','w').write(d+'// posição de cada ingrediente no hambúrguer que abre (não mexer)\nconst CAMADA = '+json.dumps(L)+';\n')
print('ok')
