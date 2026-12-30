{
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const real = v => v == null ? '[COLOCAR preço]' : 'R$ ' + v.toFixed(2).replace('.', ',');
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
  fi.play().then(() => { comSom = ouviu = true; ok(); }).catch(() => { fi.muted = true; fi.play().then(ok).catch(() => fecha(true)); });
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
/* ---------- som dos hambúrgueres caindo ---------- */
if (navigator.audioSession) try { navigator.audioSession.type = 'playback'; } catch {}
let mesa = null; const sons = {};
function ligaMesa() {                      // só funciona a partir de um toque
  if (mesa) { if (mesa.state !== 'running') mesa.resume().catch(() => {}); return; }
  const A = window.AudioContext || window.webkitAudioContext; if (!A) return;
  mesa = new A(); mesa.resume().catch(() => {});
  ['tum1', 'tum2', 'cai'].forEach(n => { sons[n] = fetch(`v/${n}.mp3`).then(r => r.arrayBuffer()).then(b => new Promise((o, e) => mesa.decodeAudioData(b, o, e))); sons[n].catch(() => {}); });
}
function som(n, vol = 1, tom = 1) {
  if (!mesa || !sons[n]) return; const t = performance.now();
  sons[n].then(b => {
    if (performance.now() - t > 400) return;
    const s = mesa.createBufferSource(), g = mesa.createGain(); s.buffer = b; s.playbackRate.value = tom; g.gain.value = vol;
    s.connect(g).connect(mesa.destination); s.start(); (window.tocados ||= []).push(n);
  }).catch(() => {});
}
['pointerup', 'click', 'keydown'].forEach(e => addEventListener(e, ligaMesa, true));
/* navegador bloqueou o som: entra sozinho no primeiro toque */
const eventos = ['pointerup', 'touchend', 'click', 'keydown'];
let brasa = null;
let caindo = false, ouviu = false;
function caiComSom() {
  if (caindo || ouviu || calmo || !fi.ended) return; caindo = true; fi.muted = false;
  fi.play().then(() => {
    comSom = ouviu = true; solta(); ab.classList.remove('parou', 'treme'); requestAnimationFrame(olha);
    fi.addEventListener('ended', () => { ab.classList.add('parou'); caindo = false; }, { once: true });
  }).catch(() => { caindo = false; fi.muted = true; });
}
/* rolou antes de tocar? ao voltar para a capa, a queda acontece com som */
if (window.IntersectionObserver) new IntersectionObserver(e => { if (e[0].isIntersecting && mesa) caiComSom(); }, { threshold: .7 }).observe(ab);
const primeiro = ev => {
  if (comSom || calmo) return solta();
  if (!fi.ended && !fi.paused) { fi.muted = false; if (fi.paused) { fi.muted = true; fi.play().catch(() => {}); return; } comSom = ouviu = true; solta(); }
  else if (fi.ended && scrollY < innerHeight * .5 && !ev.target.closest?.('a,button')) {   // a queda acontece de novo, agora com som
    caiComSom();
  }
  else if (ev.target.closest?.('.cz')) solta();                                           // o cartaz já tem o som dele
  else { if (brasa) return; brasa = new Audio('v/brasa.mp3'); brasa.volume = .7; brasa.play().then(() => { comSom = true; solta(); }).catch(() => { brasa = null; }); }
};
const solta = () => eventos.forEach(e => removeEventListener(e, primeiro, true));
eventos.forEach(e => addEventListener(e, primeiro, true));

/* ---------- tudo que só carrega depois da abertura ---------- */
function depois() {
  $$('img[data-src]').forEach(i => { i.decoding = 'async'; i.src = i.dataset.src; });
  $$('.cena').forEach(c => {
    c.poster = c.dataset.capa; if (calmo) return;
    new IntersectionObserver(e => {
      if (!e[0].isIntersecting) return c.pause();
      c.play().catch(() => {});
    }, { rootMargin: '40px' }).observe(c);
    const l = new IntersectionObserver(e => { if (e[0].isIntersecting) { l.disconnect(); c.preload = 'auto'; c.src = c.dataset.src; } }, { rootMargin: '900px' }); l.observe(c);
  });
  if (!calmo) faiscas();
  camadas(); pinta();
}
/* faíscas leves */
function faiscas() {
  const cv = $('#faiscas'), x = cv.getContext('2d'); let W, H, vis = true, p = [];
  const med = () => { W = cv.width = cv.clientWidth; H = cv.height = cv.clientHeight; }; med(); addEventListener('resize', med);
  const nova = (y) => ({ x: Math.random() * W, y: y ?? H + 5, v: 25 + Math.random() * 60, r: .7 + Math.random() * 1.7, f: Math.random() * 6, a: .4 + Math.random() * .6 });
  p = Array.from({ length: Math.min(34, W / 20) }, () => nova(Math.random() * H));
  new IntersectionObserver(e => { vis = e[0].isIntersecting; if (vis) { u = 0; requestAnimationFrame(q); } }).observe(cv);
  let u = 0;
  const q = t => { if (!vis) return; const d = Math.min(.05, (t - u) / 1000 || 0); u = t; x.clearRect(0, 0, W, H);
    p.forEach((o, i) => { o.y -= o.v * d; o.x += Math.sin(t / 700 + o.f) * 14 * d; if (o.y < H * .1) p[i] = nova(); x.globalAlpha = o.a * Math.min(1, o.y / H) * (.6 + .4 * Math.sin(t / 130 + o.f)); x.fillStyle = o.r > 1.6 ? '#ffc169' : '#ff7a33'; x.beginPath(); x.arc(o.x, o.y, o.r, 0, 7); x.fill(); });
    requestAnimationFrame(q); };
}
/* ---------- protagonista: cada ingrediente é uma foto que flutua ---------- */
const PECA = ['base', 'carne', 'queijo', 'bacon', 'tomate', 'cebola', 'alface', 'molho', 'topo'], LARG = [449, 427, 436, 511, 414, 370, 550, 390, 447];
const NOME = ['Base do pão', 'Carne na brasa', 'Cheddar', 'Bacon', 'Tomate', 'Cebola roxa', 'Alface', 'Molho', 'Pão com gergelim'];
const c3 = $('#cena3'), pil = $('#pilha'), fotos = PECA.map((n, i) => { const f = new Image(); f.alt = ''; f.decoding = 'async'; f.style.cssText = `left:${CAMADA[i].x / 6.4}%;top:${CAMADA[i].y / 11.52}%;width:${LARG[i] / 6.4}%`; pil.append(f); return f; });
$('#cena3').insertAdjacentHTML('beforeend', NOME.map((n, i) => `<b class="${i % 2 ? 'd' : 'e'}" style="top:${(CAMADA[i].alt * 100).toFixed(1)}%">${n}</b>`).join(''));
let abre = 0, visto = false;
/* cada pedaço sobe e cai na sua vez: o pão de cima é o último a encostar */
const solto = i => { const k = Math.max(0, Math.min(1, (abre - (8 - i) / 8 * .5) / .5)); return k * k * (3 - 2 * k); };
const noAr = Array(9).fill(false);
function quedas() {
  for (let i = 1; i < 9; i++) {
    const s = solto(i);
    if (s > .25) noAr[i] = true;
    else if (noAr[i] && s < .03) { noAr[i] = false; if (visto) i === 8 ? som('cai', .9) : som(i % 2 ? 'tum2' : 'tum1', .8, .9 + i * .04); }
  }
}
/* só mexe na posição das fotos: quem desenha é a placa de vídeo do aparelho */
function desenha() {
  const a = abre * abre * (3 - 2 * abre), k = M.pilha / 1152;
  fotos.forEach((f, i) => { f.style.transform = `translate3d(0,${(((1 - solto(i)) * CAMADA[i].fecha - (1 - a) * 205) * k).toFixed(1)}px,0)`; });
  pil.style.transform = `scale(${(1.24 - .24 * a).toFixed(4)})`;
  c3.style.transform = `translate3d(calc(-50% + ${M.pe ? (a * M.W * .155).toFixed(1) : 0}px),0,0)`;
}
/* medidas guardadas: rolar a página não precisa medir nada de novo */
const M = {}; let ultimo = -1;
function mede() {
  const y = scrollY, s = $('#prota'), f = $('#fim').getBoundingClientRect();
  M.H = innerHeight; M.W = innerWidth; M.pe = M.W <= M.H; M.pilha = c3.offsetHeight;
  M.p0 = s.getBoundingClientRect().top + y; M.ph = s.offsetHeight; M.f0 = f.top + y; ultimo = -1; ag();
}
const rola = () => {
  const y = scrollY, H = M.H; if (H === undefined) return;
  const p = Math.max(0, Math.min(1, (y - M.p0) / (M.ph - H || 1))), perto = y > M.p0 - H && y < M.p0 + M.ph;
  if (perto !== visto) { visto = perto; $('#prota').classList.toggle('perto', perto); }
  abre = calmo ? 1 : p < .42 ? p / .42 : p < .66 ? 1 : 1 - (p - .66) / .3; if (abre < 0) abre = 0;
  if (abre !== ultimo && (perto || ultimo < 0)) { ultimo = abre; quedas(); desenha(); c3.classList.toggle('aberto', abre > .93); }
  const ft = M.f0 - y;
  if (!calmo && ft < H) $('#rolo').style.transform = `translate3d(0,${(Math.max(0, ft / H) * 150).toFixed(1)}px,0)`;
  $('#pedir').classList.toggle('off', !pedido.length && (y < H * .7 || ft < H * .45));
};
let pede = 0; const ag = () => { if (!pede) pede = requestAnimationFrame(() => { pede = 0; rola(); }); };
addEventListener('scroll', ag, { passive: true }); addEventListener('resize', mede);
if (window.ResizeObserver) new ResizeObserver(mede).observe(document.body);
function camadas() { PECA.forEach((n, i) => { fotos[i].src = `peca/${n}.webp`; }); mede(); }

/* ---------- cardápio ---------- */
const ABAS = [['Tradicionais', TRAD], ['Linha Taberna', LINHA], ['Combos', COMBOS], ['Adicionais', ADIC], ['Bebidas', BEB], ['Sobremesas', []]];
let aba = 1, podeFoto = false;
/* pedido: cada linha é { k, n, p, ex: [[nome, preço, quantidade]], q } */
let pedido = []; try { pedido = JSON.parse(sessionStorage.getItem('pedido')) || []; } catch {}
const MAX = 20;
const qt = (id, q, nome, min = 0) => `<span class="qt" data-id="${id}" role="group" aria-label="Quantidade de ${nome}"><button type="button" data-d="-1" aria-label="Menos ${nome}"${q <= min ? ' disabled' : ''}>−</button><output>${q}</output><button type="button" data-d="1" aria-label="Mais ${nome}"${q >= MAX ? ' disabled' : ''}>+</button></span>`;
const poeQt = (el, q, min = 0) => { el.children[1].textContent = q; el.children[0].disabled = q <= min; el.children[2].disabled = q >= MAX; };
const cada = l => l.p + l.ex.reduce((a, x) => a + x[1] * x[2], 0);
const somaTudo = () => pedido.reduce((a, l) => a + cada(l) * l.q, 0);
const tem = k => pedido.find(l => l.k === k)?.q || 0;
function muda(l, d) {
  const a = pedido.find(x => x.k === l.k);
  if (a) a.q = Math.min(MAX, a.q + d); else if (d > 0) pedido.push({ ...l, q: Math.min(MAX, d) });
  pedido = pedido.filter(x => x.q > 0); guarda();
}
const falta = () => pedido.some(l => l.p == null), val = l => l.p == null ? 'preço a confirmar' : real(cada(l) * l.q);
function guarda() {
  try { sessionStorage.setItem('pedido', JSON.stringify(pedido)); } catch {}
  const n = pedido.reduce((a, l) => a + l.q, 0);
  $('#pedir').textContent = n ? `Meu pedido (${n}) ${real(somaTudo())}` : 'Pedir agora'; ag();
}
const lista = v => `<ul class="lis">${v.map(([n, p], i) => `<li>${n}<b${p == null ? ' class="np"' : ''}>${real(p)}</b>${qt(i, tem(n), n)}</li>`).join('')}</ul>`;
$('.abas').innerHTML = ABAS.map(([n], i) => `<button role="tab" id="aba${i}" aria-controls="lista">${n}</button>`).join('');
const tam = n => { const m = Math.max(...n.split(/[ ]/).map(w => w.length)); return `--fs:clamp(30px,min(${(98 / m).toFixed(1)}vw,14vw),${Math.min(84, 520 / m).toFixed(0)}px)`; };
/* os cartazes caem um por um quando aparecem na tela */
let olho = null;
function cartazes() {
  if (olho) olho.disconnect(); if (calmo || !window.IntersectionObserver) return;
  const v = $$('#lista .cz'); v.forEach(c => c.classList.add('espera'));
  olho = new IntersectionObserver(es => es.filter(e => e.isIntersecting).forEach((e, i) => {
    olho.unobserve(e.target);
    setTimeout(() => {
      if (!e.target.isConnected) return; e.target.classList.replace('espera', 'cai');
      setTimeout(() => som(i % 2 ? 'tum2' : 'tum1', .6, .9 + i * .05), 270);
    }, i * 150);
  }), { threshold: .3 });
  v.forEach(c => olho.observe(c));
}
function mostra() {
  $$('.abas button').forEach((b, i) => { b.setAttribute('aria-selected', i === aba); b.tabIndex = i === aba ? 0 : -1; });
  $('#lista').setAttribute('aria-labelledby', 'aba' + aba);
  const v = ABAS[aba][1];
  $('#lista').innerHTML = aba < 3
    ? `<div class="car">${v.map(([n, p, i, f, e], k) => `<button class="cz${e ? ' v' : ''}" data-k="${k}" style="${tam(n)}"><img alt="" decoding="async" ${podeFoto ? 'src' : 'data-f'}="i/${i}.webp"><h3>${n}</h3><i>${f}</i><span>${real(p)}</span></button>`).join('')}</div>` + (aba === 2 ? `<p class="nota" style="font-size:18px;color:inherit">Monte seu combo: qualquer burger com batata e refri por mais ${real(MAIS_COMBO)}.</p>` : '')
    : aba === 3 ? lista(v)
    : aba === 4 ? `<div class="beb"><img alt="Copo de refrigerante gelado" ${podeFoto ? 'src' : 'data-f'}="i/copo.webp">${lista(v)}</div>`
    : `<ul class="lis"><li>[COLOCAR sobremesas]<b>[COLOCAR preço]</b></li></ul>`;
  if (aba < 3) cartazes();
}
const pinta = () => { podeFoto = true; $$('img[data-f]').forEach(i => { i.src = i.dataset.f; }); };
$('.abas').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; aba = +b.id.slice(3); mostra(); b.scrollIntoView({ inline: 'center', block: 'nearest' }); });
$('.abas').addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; aba = (aba + d + ABAS.length) % ABAS.length; mostra(); $('#aba' + aba).focus(); });
const dl = $('#det'), dp = $('#ped');
$('#lista').addEventListener('click', e => {
  const m = e.target.closest('.qt button');
  if (m) { const g = m.parentNode, [n, p] = ABAS[aba][1][g.dataset.id]; muda({ k: n, n, p, ex: [] }, +m.dataset.d); poeQt(g, tem(n)); return; }
  const b = e.target.closest('.cz'); if (!b) return;
  const [n, p, i, f] = ABAS[aba][1][b.dataset.k], op = /combo/i.test(n) ? ADIC : [['Virar combo, com batata e refri', MAIS_COMBO], ...ADIC];
  const q = op.map(() => 0); let un = 1;
  dl.innerHTML = `<button class="fx" aria-label="Fechar">×</button><div class="det"><img class="cai" src="i/${i}.webp" alt="Imagem ilustrativa: ${n}"><div><h3>${n}</h3><em>${f}</em><p>Ingredientes: [COLOCAR]</p><p style="margin:16px 0 4px"><b>Adicionais em cada lanche</b></p>${op.map(([o, v], k) => `<div class="ln">${o}<span>+ ${real(v)}</span>${qt(k, 0, o)}</div>`).join('')}<div class="fim-p">${qt('un', 1, n, 1)}<button class="bt" type="button"></button></div></div></div>`;
  const linha = () => ({ n, p, ex: op.map((o, k) => [o[0], o[1], q[k]]).filter(x => x[2]) });
  const soma = () => { dl.querySelector('.fim-p .bt').textContent = `Adicionar ${real(cada(linha()) * un)}`; };
  dl.onclick = ev => {
    const c = ev.target.closest('.qt button');
    if (c) {
      const g = c.parentNode, id = g.dataset.id, d = +c.dataset.d;
      if (id === 'un') { un = Math.max(1, Math.min(MAX, un + d)); poeQt(g, un, 1); }
      else { const teto = op[id][1] === MAIS_COMBO ? 1 : MAX; q[id] = Math.max(0, Math.min(teto, q[id] + d)); poeQt(g, q[id]); if (q[id] >= teto) g.children[2].disabled = true; }
      soma();
    } else if (ev.target.closest('.fim-p .bt')) { const l = linha(); muda({ ...l, k: n + '|' + aba + JSON.stringify(l.ex) }, un); dl.close(); abrePedido(); }
    else if (ev.target === dl || ev.target.closest('.fx')) dl.close();
  };
  soma(); ligaMesa(); som('cai', 1); dl.showModal(); dl.scrollTop = 0;
});
/* ---------- meu pedido ---------- */
function desenhaPedido() {
  dp.innerHTML = `<button class="fx" aria-label="Fechar">×</button><div class="ped"><h3>Meu pedido</h3>${pedido.length ? `<ul>${pedido.map((l, i) => `<li><strong>${l.n}</strong>${l.ex.length ? `<small>${l.ex.map(x => `+ ${x[2]}x ${x[0]}`).join('<br>')}</small>` : ''}<span class="pr">${val(l)}</span>${qt(i, l.q, l.n)}</li>`).join('')}</ul>` : '<p style="padding:18px 0">Seu pedido está vazio.</p>'}<div class="tot">${pedido.length ? `<p aria-live="polite"><span>Total${falta() ? ' parcial' : ''}</span><span>${real(somaTudo())}</span></p><a class="bt" target="_blank" rel="noopener">Enviar no WhatsApp</a>` : ''}<button class="mais" type="button">Escolher mais itens</button></div></div>`;
  const a = dp.querySelector('a.bt');
  if (a) a.href = zap(`Olá, Taberna Carioca! Quero fazer este pedido:\n${pedido.map(l => `\n${l.q}x ${l.n} (${val(l)})${l.ex.map(x => `\n   + ${x[2]}x ${x[0]}${l.q > 1 ? ' em cada' : ''}`).join('')}`).join('')}\n\nTotal: ${real(somaTudo())}${falta() ? ' + itens a confirmar' : ''}`);
}
function abrePedido() { desenhaPedido(); dp.showModal(); dp.scrollTop = 0; }
dp.addEventListener('click', e => {
  const c = e.target.closest('.qt button');
  if (c) { const id = c.parentNode.dataset.id, d = c.dataset.d, y = dp.scrollTop; muda(pedido[id], +d); desenhaPedido(); dp.scrollTop = y; (dp.querySelector(`.qt[data-id="${id}"] [data-d="${d}"]:not(:disabled)`) || dp.querySelector('.fx')).focus(); }
  else if (e.target === dp || e.target.closest('.fx,.mais')) { const m = e.target.closest('.mais'); dp.close(); if (m) $('#elenco').scrollIntoView(); }
});
dp.addEventListener('close', () => { if (aba > 2) mostra(); });
$$('[data-z]').forEach(a => { if (/pedido/.test(a.dataset.z)) a.addEventListener('click', e => { if (pedido.length) { e.preventDefault(); abrePedido(); } }); });
guarda();
mostra();

/* ---------- crítica e créditos ---------- */
$('#critica .g').innerHTML = CASA.avaliacoes.map(() => '<blockquote><div></div><footer></footer></blockquote>').join('');
$$('#critica blockquote').forEach((b, i) => { b.children[0].textContent = `“${CASA.avaliacoes[i][0]}”`; b.children[1].textContent = CASA.avaliacoes[i][1]; });
$('#d-hor').textContent = CASA.horario;
$('#d-zap').textContent = `${CASA.ddd ? '(' + CASA.ddd + ')' : '[COLOCAR DDD]'} ${CASA.fone[0]} ${CASA.fone.slice(1, 5)}-${CASA.fone.slice(5)}`;
rola();
}
