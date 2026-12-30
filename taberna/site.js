{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const real = v => 'R$ ' + v.toFixed(2).replace('.', ',');
const zap = m => 'https://wa.me/' + (CASA.ddd ? '55' + CASA.ddd + CASA.fone : '') + '?text=' + encodeURIComponent(m);
$$('[data-z]').forEach(a => { a.href = zap(a.dataset.z); a.target = '_blank'; a.rel = 'noopener'; });

/* ---------- abertura ---------- */
const ab = $('#abertura'), fi = $('#filme'), pt = matchMedia('(max-aspect-ratio: 1/1)').matches ? 'm' : 'd';
let fechou = false, comSom = false;
$('#final').src = `i/final-${pt}.webp`;
function fecha(rapido) {
  if (fechou) return; fechou = true;
  ab.classList.add('fim', 'parou'); if (!rapido) ab.classList.add('treme');
  document.body.classList.add('pronto');
  setTimeout(depois, rapido ? 0 : 500);
}
const FECHO = 3.02;                       // instante em que o pão de cima encosta
const olha = () => { if (fi.currentTime >= FECHO || fi.ended) { ab.classList.add('fim', 'treme'); document.body.classList.add('pronto'); } else if (!fi.ended) requestAnimationFrame(olha); };
function toca() {
  if (toca.ja) return; toca.ja = 1;
  fi.muted = false; fi.volume = 1;
  const ok = () => requestAnimationFrame(olha);
  fi.play().then(() => { comSom = true; ok(); }).catch(() => { fi.muted = true; fi.play().then(ok).catch(() => fecha(true)); });
}
if (calmo) fecha(true);
else {
  fi.addEventListener('canplaythrough', toca, { once: true });
  fi.addEventListener('ended', () => fecha());
  fi.addEventListener('error', () => fecha(true));
  fi.src = `v/queda-${pt}.mp4`; fi.load();
  setTimeout(toca, 1500);                                  // aparelhos que só carregam ao tocar
  setTimeout(() => { if (fi.currentTime === 0) fecha(true); }, 9000); // internet ruim: não prende ninguém
}
/* navegador bloqueou o som: entra sozinho no primeiro toque */
const eventos = ['pointerup', 'touchend', 'click', 'keydown'];
let brasa = null;
const primeiro = () => {
  if (comSom || calmo) return solta();
  if (!fi.ended && !fi.paused) { fi.muted = false; if (fi.paused) { fi.muted = true; fi.play().catch(() => {}); return; } comSom = true; solta(); }
  else { if (brasa) return; brasa = new Audio('v/brasa.mp3'); brasa.volume = .7; brasa.play().then(() => { comSom = true; solta(); }).catch(() => { brasa = null; }); }
};
const solta = () => eventos.forEach(e => removeEventListener(e, primeiro, true));
eventos.forEach(e => addEventListener(e, primeiro, true));

/* ---------- tudo que só carrega depois da abertura ---------- */
function depois() {
  $$('img[data-src]').forEach(i => { i.src = i.dataset.src; });
  $$('.cena').forEach(c => {
    c.poster = c.dataset.capa; if (calmo) return;
    new IntersectionObserver(e => {
      if (!e[0].isIntersecting) return c.pause();
      if (!c.src) c.src = c.dataset.src;
      c.play().catch(() => {});
    }, { rootMargin: '300px' }).observe(c);
  });
  if (!calmo) faiscas();
  camadas(); pinta();
}
/* faíscas leves */
function faiscas() {
  const cv = $('#faiscas'), x = cv.getContext('2d'); let W, H, vis = true, p = [];
  const med = () => { W = cv.width = cv.clientWidth; H = cv.height = cv.clientHeight; }; med(); addEventListener('resize', med);
  const nova = (y) => ({ x: Math.random() * W, y: y ?? H + 5, v: 25 + Math.random() * 60, r: .7 + Math.random() * 1.7, f: Math.random() * 6, a: .4 + Math.random() * .6 });
  p = Array.from({ length: Math.min(46, W / 14) }, () => nova(Math.random() * H));
  new IntersectionObserver(e => { vis = e[0].isIntersecting; if (vis) { u = 0; requestAnimationFrame(q); } }).observe(cv);
  let u = 0;
  const q = t => { if (!vis) return; const d = Math.min(.05, (t - u) / 1000 || 0); u = t; x.clearRect(0, 0, W, H);
    p.forEach((o, i) => { o.y -= o.v * d; o.x += Math.sin(t / 700 + o.f) * 14 * d; if (o.y < H * .1) p[i] = nova(); x.globalAlpha = o.a * Math.min(1, o.y / H) * (.6 + .4 * Math.sin(t / 130 + o.f)); x.fillStyle = o.r > 1.6 ? '#ffc169' : '#ff7a33'; x.beginPath(); x.arc(o.x, o.y, o.r, 0, 7); x.fill(); });
    requestAnimationFrame(q); };
}
/* ---------- protagonista: cada ingrediente é uma foto que flutua ---------- */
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
const rola = () => {
  const s = $('#prota'), r = s.getBoundingClientRect(), H = innerHeight, p = Math.max(0, Math.min(1, -r.top / (r.height - H || 1)));
  if (r.bottom > -H && r.top < 2 * H) {
    abre = calmo ? 1 : p < .46 ? p / .46 : p < .7 ? 1 : 1 - (p - .7) / .3;
    s.style.setProperty('--a', (abre * abre * (3 - 2 * abre)).toFixed(3)); $('#cena3').classList.toggle('aberto', abre > .93); if (calmo) desenha(0);
  }
  const l = $('#salao').getBoundingClientRect();
  if (!calmo && l.bottom > 0 && l.top < H) $('#salao video').style.transform = `scale(${(1 + (H - l.top) / (H + l.height) * .12).toFixed(4)})`;
  const f = $('#fim').getBoundingClientRect();
  if (!calmo && f.top < H) $('#rolo').style.transform = `translate3d(0,${Math.max(0, (f.top / H)) * 150}px,0)`;
  const ap = $('#pedir'), d = f.top < H * .45; ap.classList.toggle('off', scrollY < H * .7 || d);
};
let pede = 0; const ag = () => { if (!pede) pede = requestAnimationFrame(() => { pede = 0; rola(); }); };
addEventListener('scroll', ag, { passive: true }); addEventListener('resize', ag);
function camadas() { PECA.forEach((n, i) => { const f = fotos[i] = new Image(); f.onload = ag; f.src = `peca/${n}.webp`; }); }

/* ---------- cardápio ---------- */
const ABAS = [['Tradicionais', TRAD], ['Linha Taberna', LINHA], ['Combos', COMBOS], ['Adicionais', ADIC], ['Bebidas', BEB], ['Sobremesas', []]];
let aba = 1, podeFoto = false;
const lista = v => `<ul class="lis">${v.map(([n, p]) => `<li>${n}<b>${real(p)}</b></li>`).join('')}</ul>`;
$('.abas').innerHTML = ABAS.map(([n], i) => `<button role="tab" id="aba${i}" aria-controls="lista">${n}</button>`).join('');
const tam = n => { const m = Math.max(...n.split(/[ ]/).map(w => w.length)); return `--fs:clamp(30px,min(${(98 / m).toFixed(1)}vw,14vw),${Math.min(84, 520 / m).toFixed(0)}px)`; };
function mostra() {
  $$('.abas button').forEach((b, i) => { b.setAttribute('aria-selected', i === aba); b.tabIndex = i === aba ? 0 : -1; });
  $('#lista').setAttribute('aria-labelledby', 'aba' + aba);
  const v = ABAS[aba][1];
  $('#lista').innerHTML = aba < 3
    ? `<div class="car">${v.map(([n, p, i, f, e], k) => `<button class="cz${e ? ' v' : ''}" data-k="${k}" style="${tam(n)}"><img alt="" ${podeFoto ? 'src' : 'data-f'}="i/${i}.webp"><h3>${n}</h3><i>${f}</i><span>${real(p)}</span></button>`).join('')}</div>` + (aba === 2 ? `<p class="nota" style="font-size:18px;color:inherit">Monte seu combo: qualquer burger com batata e refri por mais ${real(MAIS_COMBO)}.</p>` : '')
    : aba === 3 ? lista(v)
    : aba === 4 ? `<div class="beb"><img alt="Copo de refrigerante gelado" ${podeFoto ? 'src' : 'data-f'}="i/copo.webp">${lista(v)}</div>`
    : `<ul class="lis"><li>[COLOCAR sobremesas]<b>[COLOCAR preço]</b></li></ul>`;
}
const pinta = () => { podeFoto = true; $$('img[data-f]').forEach(i => { i.src = i.dataset.f; }); };
$('.abas').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; aba = +b.id.slice(3); mostra(); b.scrollIntoView({ inline: 'center', block: 'nearest' }); });
$('.abas').addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; aba = (aba + d + ABAS.length) % ABAS.length; mostra(); $('#aba' + aba).focus(); });
const dl = $('#det');
$('#lista').addEventListener('click', e => {
  const b = e.target.closest('.cz'); if (!b) return; const [n, p, i, f] = ABAS[aba][1][b.dataset.k], combo = /combo/i.test(n);
  const op = [...(combo ? [] : [[`Virar combo, com batata e refri`, MAIS_COMBO]]), ...ADIC];
  dl.innerHTML = `<button class="fx" aria-label="Fechar">×</button><div class="det"><img src="i/${i}.webp" alt="Imagem ilustrativa: ${n}"><div><h3>${n}</h3><em>${f}</em><p>Ingredientes: [COLOCAR]</p><p style="margin:16px 0 4px"><b>Quer incrementar?</b></p>${op.map(([q, v], k) => `<label for="op${k}"><input type="checkbox" id="op${k}" data-k="${k}">${q}<span>+ ${real(v)}</span></label>`).join('')}<a class="bt" target="_blank" rel="noopener"></a></div></div>`;
  const soma = () => { const s = [...dl.querySelectorAll('input:checked')].map(x => op[x.dataset.k]), t = s.reduce((a, x) => a + x[1], p), a = dl.querySelector('.bt'); a.textContent = `Pedir por ${real(t)}`; a.href = zap(`Olá, Taberna Carioca! Quero pedir:\n1 ${n} (${real(p)})${s.map(x => `\n+ ${x[0]} (${real(x[1])})`).join('')}\nTotal: ${real(t)}`); };
  dl.onchange = soma; soma(); dl.showModal(); dl.scrollTop = 0;
});
dl.addEventListener('click', e => { if (e.target === dl || e.target.closest('.fx')) dl.close(); });
mostra();

/* ---------- crítica e créditos ---------- */
$('#critica .g').innerHTML = CASA.avaliacoes.map(() => '<blockquote><div></div><footer></footer></blockquote>').join('');
$$('#critica blockquote').forEach((b, i) => { b.children[0].textContent = `“${CASA.avaliacoes[i][0]}”`; b.children[1].textContent = CASA.avaliacoes[i][1]; });
$('#d-end').textContent = CASA.endereco; $('#d-hor').textContent = CASA.horario;
$('#d-zap').textContent = `${CASA.ddd ? '(' + CASA.ddd + ')' : '[COLOCAR DDD]'} ${CASA.fone[0]} ${CASA.fone.slice(1, 5)}-${CASA.fone.slice(5)}`;
$('#d-mapa').innerHTML = CASA.endereco.startsWith('[') ? 'Mapa: [COLOCAR endereço]' : `<a class="bt b" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent('Taberna Carioca ' + CASA.endereco)}">Abrir no mapa</a>`;
rola();
}
