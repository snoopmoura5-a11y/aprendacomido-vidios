{ // Área do aluno: as aulas ficam criptografadas em aulas.js e só abrem com o código de quem pagou.
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const ler=(k,p)=>{try{return JSON.parse(localStorage.getItem('ac-'+k))??p}catch{return p}},grava=(k,v)=>{try{localStorage.setItem('ac-'+k,JSON.stringify(v))}catch{}};
const A=$('#area'),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches,NOME={b:'Básico',t:'Saber tudo'};
let S=null,plano='',feito=new Set(ler('feito',[])),ras=ler('rascunho',{});
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),abre=(k,o)=>crypto.subtle.decrypt({name:'AES-GCM',iv:b64(o[0])},k,b64(o[1]));
// O código de cada aluno é feito a partir do Gmail dele: só abre com o mesmo Gmail.
const SITE=/claude|localhost/.test(location.hostname)?'https://claude.ai/artifact/Wkoa6tNxrufuM4VV527X3M':location.origin+location.pathname,AB='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',limpo=c=>c.toUpperCase().replace(/[^A-Z0-9]/g,'');
const correio=e=>{e=e.trim().toLowerCase();const[u,d]=e.split('@');return/^(gmail|googlemail)\.com$/.test(d||'')?u.split('+')[0].replace(/\./g,'')+'@gmail.com':e},valido=e=>/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e.trim());
const deriva=async(t,n)=>{if(!crypto?.subtle)throw Error('Abra esta página por um endereço https para entrar.');const m=await crypto.subtle.importKey('raw',new TextEncoder().encode(t),'PBKDF2',false,['deriveBits']);return new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:b64(COFRE.sal),iterations:COFRE.it},m,n))};
const aes=x=>crypto.subtle.importKey('raw',x,'AES-GCM',false,['decrypt']);
const troca=async(c,email)=>{const m=c.match(/^(BAS|TUDO)([A-HJ-NP-Z2-9]{10})$/);if(!m)return'';const k=await deriva(correio(email)+'|'+m[1],256);return m[1]+[...m[2]].map((x,i)=>AB[AB.indexOf(x)^(k[i]&31)]).join('')};
async function entra(email,cod){
  const c=limpo(cod);let d,r;
  for(const t of[await troca(c,email),c]){if(!t)continue;d=await deriva(t,384);r=COFRE.k[[...d.slice(32,38)].map(x=>x.toString(16).padStart(2,'0')).join('')];if(r)break}
  if(!r)throw Error('Não abriu. Confira a senha do curso e use o mesmo Gmail que você informou na compra.');
  const chave=await aes(await abre(await aes(d.slice(0,32)),r.slice(1)));
  S=JSON.parse(new TextDecoder().decode(await abre(chave,COFRE[r[0]])));plano=r[0];grava('codigo',cod);grava('email',email.trim());
}
const copia=async(b,t)=>{const o=b.dataset.o??=b.textContent;try{await navigator.clipboard.writeText(t);b.textContent='Copiado'}catch{b.textContent='Selecione o texto e copie'}setTimeout(()=>b.textContent=o,2000)};
const toca=()=>{if(!calmo)$$('#area video[loop]').forEach(v=>v.play().catch(()=>{}))},lv=(n,x='')=>`<video src="media/${n}.mp4" poster="media/${n}.jpg" muted loop playsinline ${x}></video>`;
const topo=()=>`<div class="at"><b>Aprenda Comigo</b><span>Área do aluno: ${NOME[plano]}</span>${D?'<button class="alt" data-vai="painel-dono">Painel do dono</button>':''}<button class="alt" data-vai="${plano==='t'?'alunos-saber-tudo':'alunos-basico'}">Todas as aulas</button><button class="alt" id="sair">Sair</button></div>`;
const vai=h=>{if(location.hash==='#'+h)rota();else location.hash=h};

let porta='entrar';
const PORTAS=[['entrar','Entrar'],['criar','Criar conta'],['dono','Sou o dono']];
const campoSenha=(l,a)=>`<label for="cod">${l}<input id="cod" type="password" autocomplete="${a}" autocapitalize="characters" spellcheck="false"></label><button type="button" class="alt" id="ver">Mostrar senha</button>`;
const campoPlano=l=>`<label for="plano">${l}<select id="plano"><option value="">Escolha o plano</option><option value="b">Básico, R$ 19,90</option><option value="t">Saber tudo, R$ 36,90</option></select></label>`;
const campoEmail=l=>`<label for="email">${l}<input id="email" type="email" inputmode="email" autocomplete="username" autocapitalize="none" spellcheck="false" placeholder="seunome@gmail.com"></label>`;
function login(){
  const dn=porta==='dono',cr=porta==='criar';A.className=dn?'mestre':'';
  const tit=dn?'Entrada do dono':cr?'Crie a sua conta':'Entre com Gmail e senha';
  const sub=dn?'Só o dono do curso entra aqui. É preciso o Gmail e a senha de dono.':cr?'Preencha seus dados e escolha o plano. A conta é liberada depois que o pagamento for conferido.':'As aulas só abrem para quem já pagou. Use o Gmail da compra e a senha do curso que você recebeu nele.';
  const form=cr?`<form id="fe"><label for="nome">Seu nome<input id="nome" autocomplete="name"></label>${campoEmail('Seu Gmail')}${campoPlano('Plano')}<p class="erro" role="alert"></p><button type="submit">Criar conta</button><p class="mut">Nunca pedimos a senha da sua conta Google.</p></form>`
    :`<form id="fe">${campoEmail(dn?'Gmail do dono':'Seu Gmail')}${campoSenha(dn?'Senha do dono':'Senha do curso','current-password')}${dn?'':campoPlano('Seu plano')}<p class="erro" role="alert"></p><button type="submit">${dn?'Entrar como dono':'Entrar'}</button><p class="mut">Não use a senha da sua conta Google.${dn?'':' A senha do curso chegou no seu Gmail.'}</p></form>`;
  A.innerHTML=`<div class="at"><b>Aprenda Comigo</b><span>${dn?'Área do dono':'Área do aluno'}</span><button class="alt" data-vai="inicio">Voltar ao site</button></div><div class="aw"><div class="po" role="group" aria-label="Como você quer entrar">${PORTAS.map(p=>`<button type="button" data-porta="${p[0]}" aria-pressed="${p[0]===porta}">${p[1]}</button>`).join('')}</div>
  <div class="en${dn?' so':''}"><div><h1>${tit}</h1><p class="mut" style="margin:10px 0 20px">${sub}</p><article class="mold" id="caixa">${form}</article></div>${dn?'':'<div class="mold"><video src="media/como-entrar.mp4" poster="media/como-entrar.jpg" controls playsinline preload="metadata"></video></div>'}</div></div>`;
  if(!dn){$('#email').value=ler('email','');$('#plano').value=ler('pedido','')}
  $$('[data-porta]').forEach(b=>b.onclick=()=>{porta=b.dataset.porta;login()});
  if(cr){criar();return}
  $('#ver').onclick=e=>{const c=$('#cod'),v=c.type==='password';c.type=v?'text':'password';e.currentTarget.textContent=v?'Esconder senha':'Mostrar senha'};
  $('#fe').onsubmit=async e=>{
    e.preventDefault();const b=e.target.querySelector('[type=submit]'),er=e.target.querySelector('.erro'),m=$('#email').value,c=$('#cod').value,o=b.textContent;
    er.textContent=!valido(m)?'Digite o seu Gmail completo.':!c.trim()?'Digite a senha.':'';const ehDono=dn||/^DONO/.test(limpo(c)),q=ehDono?'':$('#plano').value;if(!er.textContent&&!ehDono&&!q)er.textContent='Escolha o seu plano.';if(er.textContent)return;
    b.disabled=true;b.textContent='Abrindo...';
    try{if(ehDono){await abreDono(m,c);vai('painel-dono')}else{await entra(m,c);if(plano!==q){const nome=NOME[plano];S=null;plano='';grava('codigo','');throw Error(`Esta senha é do plano ${nome}. Troque o plano acima para entrar.`)}grava('pedido',q);vai(plano==='t'?'alunos-saber-tudo':'alunos-basico')}}
    catch(x){er.textContent=x.message;b.disabled=false;b.textContent=o}
  };
}
window.abreConta=p=>{grava('pedido',p);porta='criar';if(location.hash==='#alunos')login();else location.hash='alunos'};
// Criar conta: monta o pedido que o aluno manda junto com o comprovante. Quem libera é o dono.
function criar(){
  $('#nome').value=ler('nome','');
  $('#fe').onsubmit=e=>{
    e.preventDefault();const n=$('#nome').value.trim(),m=$('#email').value.trim().toLowerCase(),p=$('#plano').value,er=e.target.querySelector('.erro');
    er.textContent=!n?'Digite o seu nome.':!valido(m)?'Digite o seu Gmail completo.':!p?'Escolha o plano.':'';if(er.textContent)return;
    grava('nome',n);grava('email',m);grava('pedido',p);
    const tx=`Oi! Quero liberar minha conta no curso de vídeos em 3D.\nNome: ${n}\nGmail: ${m}\nPlano: ${NOME[p]}, ${p==='b'?'R$ 19,90':'R$ 36,90'}\nVou mandar o comprovante do Pix aqui.`;
    $('#caixa').innerHTML=`<div class="pd"><h2>Falta pouco, ${esc(n.split(' ')[0])}</h2><p><b>1. Pague o Pix</b> do plano ${NOME[p]}.</p><button data-compra="${p==='b'?'basico':'tudo'}">Ver o Pix</button><p><b>2. Copie o seu pedido</b> e mande junto com o comprovante.</p><pre>${esc(tx)}</pre><button id="cped">Copiar pedido</button><a class="btn alt" target="_blank" rel="noopener" href="https://www.instagram.com/aprendacomigo_o/">Abrir o Instagram</a><p><b>3. Espere a senha</b> no Gmail ${esc(m)}. Ela chega depois que o pagamento for conferido. Aí é só tocar em Entrar.</p><button class="alt" id="muda">Mudar meus dados</button></div>`;
    $('#cped').onclick=x=>copia(x.currentTarget,tx);$('#muda').onclick=()=>login();
  };
}
// Painel do dono: só abre com o Gmail e a senha do dono juntos. A chave fica criptografada em COFRE.dono.
let D=null;
const abreDono=async(m,s)=>{
  const k=await aes((await deriva(correio(m)+'|'+limpo(s),384)).slice(0,32));
  for(const o of COFRE.dono)try{D=JSON.parse(new TextDecoder().decode(await abre(k,o)));break}catch{}
  if(!D)throw Error('Não abriu. Confira o Gmail e a senha do dono.');
  grava('dono',[m.trim(),s]);
};
const lembraDono=async()=>{const g=ler('dono','');if(!D&&Array.isArray(g))try{await abreDono(...g)}catch{}return!!D};
const verComo=async p=>{const c=ler('codigo',''),e=ler('email','');await entra('dono',D[p]);grava('codigo',c);grava('email',e)};
async function dono(){
  if(!await lembraDono()){porta='dono';login();return}
  A.className='mestre';const topoD=`<div class="at"><b>Aprenda Comigo</b><span>Área do dono</span><button class="alt" data-vai="inicio">Ver o site</button><button class="alt" id="sair">Sair</button></div>`;
  A.innerHTML=topoD+`<div class="aw"><h1 style="font-size:clamp(32px,5vw,54px);text-transform:none">Criar senha de aluno</h1><p style="margin-top:10px">Primeiro confira no seu banco se o Pix caiu.</p><div class="en" style="margin-top:22px"><article class="mold"><form id="fg"><label for="ge">Gmail do aluno<input id="ge" type="email" inputmode="email" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="aluno@gmail.com"></label><label for="gp">Plano que ele pagou<select id="gp"><option value="">Escolha o plano</option><option value="b">Básico, R$ 19,90</option><option value="t">Saber tudo, R$ 36,90</option></select></label><p class="erro" role="alert"></p><button>Criar senha</button></form></article><div id="gr"></div></div><h2 class="nv">Ver o curso como aluno</h2><p>Abra cada plano para conferir como o aluno vê.</p><div class="lin" style="margin-top:16px"><button class="alt" data-como="b">Abrir o Básico</button><button class="alt" data-como="t">Abrir o Saber tudo</button></div><h2 class="nv">Senhas que você criou</h2><p>Esta lista fica só neste aparelho. Se perder, digite o mesmo Gmail e plano: a senha sai igual.</p><div class="ls" id="gl"></div></div>`;
  $$('[data-como]').forEach(b=>b.onclick=async()=>{b.disabled=true;await verComo(b.dataset.como);vai(plano==='t'?'alunos-saber-tudo':'alunos-basico')});
  const lista=()=>{const l=ler('vendas',[]);$('#gl').innerHTML=l.length?l.map(v=>`<div><b>${esc(v[0])}</b><span>${NOME[v[1]]}</span><span>${esc(v[2])}</span><span>${esc(v[3])}</span></div>`).join(''):'<p class="mut">Nenhuma senha criada ainda.</p>'};lista();
  $('#fg').onsubmit=async e=>{e.preventDefault();const m=$('#ge').value.trim().toLowerCase(),p=$('#gp').value,er=e.target.querySelector('.erro'),b=e.target.querySelector('button');er.textContent=!valido(m)?'Digite o Gmail completo do aluno.':!p?'Escolha o plano que ele pagou.':'';if(er.textContent)return;b.disabled=true;
    const c=(await troca(D[p],m)).replace(/^([A-Z]+?)(.{4})(.{4})(.{2})$/,(x,...g)=>g.slice(0,4).join('-')),as='Seu acesso ao curso de vídeos em 3D',tx=`Oi! Seu pagamento foi confirmado.\n\nPlano: ${NOME[p]}\nSeu Gmail de acesso: ${m}\nSua senha do curso: ${c}\n\nComo entrar:\n1. Abra ${SITE}#alunos\n2. Digite este mesmo Gmail e a senha do curso.\n3. Toque em Entrar.\n\nEsta senha só funciona com o seu Gmail e não é a senha da sua conta Google. Boas aulas!\nAprenda Comigo`;b.disabled=false;
    const l=ler('vendas',[]).filter(v=>v[2]!==c);l.unshift([m,p,c,new Date().toLocaleDateString('pt-BR')]);grava('vendas',l);lista();
    $('#gr').innerHTML=`<div class="cx"><b>Senha criada</b><div class="gr">${c}</div><pre>${esc(tx)}</pre><a class="btn" target="_blank" rel="noopener" href="https://mail.google.com/mail/?view=cm&fs=1&to=${encodeURIComponent(m)}&su=${encodeURIComponent(as)}&body=${encodeURIComponent(tx)}">Abrir no Gmail para enviar</a><button class="alt" id="cm">Copiar mensagem</button><button class="alt" id="ce">Copiar Gmail do aluno</button></div>`;$('#cm').onclick=x=>copia(x.currentTarget,tx);$('#ce').onclick=x=>copia(x.currentTarget,m);if(innerWidth<821)$('#gr').scrollIntoView({behavior:calmo?'auto':'smooth'})};
}
const mmss=s=>Math.floor(s/60)+':'+String(Math.round(s%60)).padStart(2,'0');
const NIVEL=[[1,'Nível 1: Aprendiz','Do zero ao primeiro vídeo publicado.'],[15,'Nível 2: Criador','Personagem fixo, boca sincronizada, novelas e todos os estilos.'],[21,'Nível 3: Mestre','Crescer, vender e nunca ficar sem ideia.']];
const FERR=[[3,'Contador de roteiro'],[4,'Montador de comando'],[6,'Biblioteca de movimentos'],[7,'Teste de voz'],[19,'Receitas dos 16 estilos'],[24,'Calculadora de preço'],[26,'Sorteio de ideias']];
function painel(){
  A.className=plano==='t'?'mestre':'';const n=S.aulas.length,f=S.aulas.filter((_,i)=>feito.has(i+1)).length,prox=S.aulas.findIndex((_,i)=>!feito.has(i+1))+1||n;
  let m='',h='';S.aulas.forEach((a,i)=>{const nv=plano==='t'&&NIVEL.find(x=>x[0]===i+1);if(nv||a.m!==m){if(m)h+='</div>';if(nv)h+=`<h2 class="nv">${nv[1]}</h2><p>${nv[2]}</p>`;m=a.m;h+=`<h3 class="mo">${esc(m)}</h3><div class="la">`}h+=`<button class="mold${feito.has(i+1)?' ok':''}" data-vai="aula-${i+1}"><img src="${a.v}.jpg" alt="" loading="lazy"><b>${i+1}. ${esc(a.t)}</b><small>${feito.has(i+1)?'Concluída':'Vídeo de '+mmss(a.dur)}</small></button>`});h+='</div>';
  A.innerHTML=topo()+`<div class="aw"><div class="bv"><div class="mold"><video src="${S.bv}.mp4" poster="${S.bv}.jpg" controls playsinline preload="metadata" style="aspect-ratio:1"></video></div><div><h1>${plano==='t'?'Bem-vindo ao Saber tudo':'Bem-vindo ao Básico'}</h1><p>${plano==='t'?'Aqui você vai além do primeiro vídeo: cria uma turma, escreve novela e aprende a vender.':'Siga as aulas em ordem. No fim, você terá um vídeo seu publicado.'}</p><div class="pg" role="progressbar" aria-valuemin="0" aria-valuemax="${n}" aria-valuenow="${f}" aria-label="Aulas concluídas"><i style="width:${f/n*100}%"></i></div><p class="mut">${f} de ${n} aulas concluídas. ${D?'Você está vendo como dono.':'Você entrou com '+esc(ler('email',''))}</p><button data-vai="aula-${prox}">${f===n?'Rever o curso':f?'Continuar na aula '+prox:'Começar a aula 1'}</button></div></div>
  ${plano==='t'?`<h2 class="nv" style="margin-top:0">Suas ferramentas</h2><p>Atalhos para usar todo dia.</p><div class="lin" style="margin-top:16px">${FERR.map(x=>`<button class="alt" data-vai="aula-${x[0]}" data-fer="1">${x[1]}</button>`).join('')}</div>`:''}${h}
  ${plano==='b'?`<div class="up mold"><h2>Quer ir além?</h2><p>O Saber tudo tem mais 12 aulas: boca acompanhando a fala, conversa entre dois bonecos, novela em episódios, os 16 estilos, Blender e como vender.</p><button data-compra="tudo">Conhecer o Saber tudo, R$ 36,90</button></div>`:''}</div>`;toca();scrollTo(0,0);
}
let irFer=0;
function aula(n){
  const a=S.aulas[n-1];if(!a){painel();return}A.className=plano==='t'?'mestre':'';
  A.innerHTML=topo()+`<div class="aw"><div class="ax"><div><div class="mold"><video id="av" src="${a.v}.mp4" poster="${a.v}.jpg" controls playsinline preload="metadata"></video></div><button id="feita">${feito.has(n)?'Aula concluída':'Marcar como concluída'}</button></div><div><p class="mut">Aula ${n} de ${S.aulas.length}, ${esc(a.m)}</p><h1>${esc(a.t)}</h1><p style="margin-top:10px">${esc(a.obj)}</p>
  <h2>Passo a passo</h2><p class="mut" style="margin-bottom:12px">Toque em um passo para ouvir a explicação.</p><ol id="passo">${a.p.map((p,i)=>`<li><button data-s="${a.tp[i]}">${esc(p)}</button></li>`).join('')}</ol>
  ${a.x?`<h2 id="fer">${({roteiro:'Contador de roteiro',montador:'Montador de comando',movimentos:'Biblioteca de movimentos',voz:'Teste de voz',estilos:'As 16 receitas',preco:'Calculadora de preço',ideias:'Sorteio de ideias'})[a.x]}</h2><div class="fe" id="fx"></div>`:''}
  ${a.c.length?`<h2>Para copiar</h2>`+a.c.map((c,i)=>`<div class="cx"><b>${esc(c[0])}</b><pre>${esc(c[1])}</pre><button data-cmd="${i}">Copiar</button></div>`).join(''):''}
  <h2>Evite estes erros</h2><ul class="er">${a.e.map(e=>`<li>${esc(e)}</li>`).join('')}</ul><h2>Sua vez</h2><div class="ta"><b>Tarefa</b>${esc(a.ta)}</div>
  <div class="pn">${n>1?`<button class="alt" data-vai="aula-${n-1}">Aula anterior</button>`:''}${n<S.aulas.length?`<button data-vai="aula-${n+1}">Próxima aula</button>`:`<button data-vai="alunos-${plano==='t'?'saber-tudo':'basico'}">Ver todas as aulas</button>`}</div></div></div></div>`;
  const v=$('#av'),bs=$$('#passo button');
  // se o servidor não deixar pular no vídeo, baixa o arquivo inteiro uma vez e pula nele
  const pula=async t=>{if(v.readyState<1){v.load();await new Promise(r=>{v.onloadedmetadata=r;setTimeout(r,6000)})}if(!v.src.startsWith('blob:')&&(!v.seekable.length||v.seekable.end(0)<t))try{const u=URL.createObjectURL(await(await fetch(v.src)).blob());v.src=u;await new Promise((r,j)=>{v.onloadedmetadata=r;v.onerror=j})}catch{}v.currentTime=t;v.play().catch(()=>{})};
  bs.forEach(b=>b.onclick=()=>{pula(+b.dataset.s);if(innerWidth<821)v.scrollIntoView({behavior:calmo?'auto':'smooth',block:'start'})});
  v.ontimeupdate=()=>{let k=-1;bs.forEach((b,i)=>{if(v.currentTime>=+b.dataset.s-.05)k=i});if(v.currentTime>=a.fim)k=-1;bs.forEach((b,i)=>b.parentNode.classList.toggle('on',i===k))};
  $$('[data-cmd]').forEach(b=>b.onclick=()=>copia(b,a.c[b.dataset.cmd][1]));
  $('#feita').onclick=e=>{feito.has(n)?feito.delete(n):feito.add(n);grava('feito',[...feito]);e.currentTarget.textContent=feito.has(n)?'Aula concluída':'Marcar como concluída'};
  if(a.x)FX[a.x]($('#fx'));$$('#fx input,#fx textarea,#fx select').forEach(i=>{if(i.id in ras)i.value=ras[i.id];i.addEventListener('input',()=>{ras[i.id]=i.value;grava('rascunho',ras)});i.dispatchEvent(new Event('input'))});
  toca();if(irFer&&$('#fer'))$('#fer').scrollIntoView();else scrollTo(0,0);irFer=0;
}
const falaTxt=(t,p,r)=>{if(!('speechSynthesis'in window))return false;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='pt-BR';u.pitch=p;u.rate=r;const v=speechSynthesis.getVoices().find(v=>/^pt[-_]BR/i.test(v.lang));if(v)u.voice=v;speechSynthesis.speak(u);return true};
const sel=(id,l,o)=>`<label for="${id}">${l}<select id="${id}">${o.map(x=>`<option>${x}</option>`).join('')}</select></label>`,txt=(id,l,v)=>`<label for="${id}">${l}<input id="${id}" value="${v}"></label>`;
const FX={
roteiro(f){f.innerHTML=`<label for="rt">Cole o seu roteiro<textarea id="rt">Chefe, eu queria um aumento.\nDe salário ou de sachê?\nDe salário, ué.\nQue pena. O sachê estava aprovado.</textarea></label><div class="res"><div class="gr" id="rs"></div><span id="rd"></span></div><button id="ro">Ouvir o roteiro</button>`;
 $('#rt').addEventListener('input',e=>{const t=e.target.value.trim(),w=t.split(/\s+/).filter(Boolean).length,l=t.split('\n').filter(x=>x.trim()),s=Math.round(w/2.6+l.length*.4),g=(l[0]||'').split(/\s+/).filter(Boolean).length;$('#rs').textContent=s+' segundos';$('#rd').textContent=`${w} palavras em ${l.length} falas. `+(w>60?'Está comprido: corte uma fala. ':'Bom tamanho. ')+(g>8?`A primeira frase tem ${g} palavras; tente até 8.`:'A primeira frase está curta, ótimo.')});
 $('#ro').onclick=e=>{if(!falaTxt($('#rt').value,1.1,1))e.currentTarget.textContent='Seu navegador não tem voz'}},
montador(f){f.innerHTML=`<div class="duo">${txt('m1','Quem é?','uma formiguinha com chapéu de palha')}${txt('m2','O que veste?','macacão azul e sapatos vermelhos')}${sel('m3','O que está fazendo?',['acenando e sorrindo','dançando','assustado, com as mãos no rosto','pensando, com a mão no queixo','correndo','falando para a câmera'])}${txt('m4','Onde está?','num jardim visto de perto')}${sel('m5','Estilo',['filme de animação 3D','massinha, stop motion','pelúcia 3D','blocos, como videogame','low poly','anime 3D','papel recortado'])}${sel('m6','Distância',['corpo inteiro','do peito para cima','só o rosto'])}</div><div class="res" id="mr"></div><button id="mc">Copiar comando</button>`;
 const g=()=>{$('#mr').textContent=`Personagem original: ${$('#m1').value}, vestindo ${$('#m2').value}, ${$('#m3').value}, ${$('#m4').value}. Estilo ${$('#m5').value}, cores alegres, luz suave, olhos grandes e expressivos, ${$('#m6').value}, imagem vertical 9:16, sem texto.`};$$('#fx input,#fx select').forEach(i=>i.addEventListener('input',g));$('#mc').onclick=e=>copia(e.currentTarget,$('#mr').textContent)},
movimentos(f){f.innerHTML=`<div class="mv">${S.mov.map((m,i)=>`<button class="mold" data-m="${i}" aria-pressed="${!i}">${lv('mov_'+m[0])}${m[1]}</button>`).join('')}</div><div class="res" id="vr"></div><button id="vc">Copiar movimento</button>`;const m=i=>{$('#vr').textContent=S.mov[i][2];$$('[data-m]').forEach(b=>b.ariaPressed=b.dataset.m==i)};m(0);$$('[data-m]').forEach(b=>b.onclick=()=>m(b.dataset.m));$('#vc').onclick=e=>copia(e.currentTarget,$('#vr').textContent)},
voz(f){f.innerHTML=`<p>Ouça a mesma fala em quatro tipos de voz e veja qual combina com o seu boneco.</p><div class="lin">${S.vozes.map(v=>`<button class="alt" data-a="${v[0]}">${v[1]}</button>`).join('')}</div><label for="vt">Agora teste a sua fala<textarea id="vt">Oi! Eu sou o seu novo boneco.</textarea></label><div class="duo"><label for="vp">Tom: grave ou agudo<input id="vp" type="range" min="0.4" max="2" step="0.1" value="1.3"></label><label for="vv">Velocidade<input id="vv" type="range" min="0.6" max="1.5" step="0.1" value="1"></label></div><div class="lin"><button id="vo">Ouvir</button></div><p class="mut">Este teste usa a voz do seu aparelho, só para sentir o ritmo. O áudio do vídeo você gera no CapCut ou no ElevenLabs.</p>`;let au;$$('[data-a]').forEach(b=>b.onclick=()=>{au?.pause();au=new Audio('media/'+b.dataset.a+'.mp3');au.play().catch(()=>{})});$('#vo').onclick=e=>{if(!falaTxt($('#vt').value,+$('#vp').value,+$('#vv').value))e.currentTarget.textContent='Seu navegador não tem voz'}},
estilos(f){f.innerHTML=`<div class="mv">${ESTILOS.map((e,i)=>`<button class="mold" data-m="${i}" aria-pressed="${!i}">${lv(e[0])}${e[1]}</button>`).join('')}</div><div class="res" id="sr"></div><button id="sc">Copiar comando da imagem</button>`;let k=0;const m=i=>{k=i;const e=ESTILOS[i],c=S.est[e[0]];$('#sr').textContent=`${e[1]}\n\nImagem: ${c[0]}, sem texto.\n\n${c[1]}\n\nVoz: ${S.vz[e[0]]}`;$$('[data-m]').forEach(b=>b.ariaPressed=b.dataset.m==i)};m(0);$$('[data-m]').forEach(b=>b.onclick=()=>{m(b.dataset.m);$('#sr').scrollIntoView({block:'nearest'})});$('#sc').onclick=e=>copia(e.currentTarget,S.est[ESTILOS[k][0]][0]+', sem texto.')},
preco(f){const n=(i,l,v)=>`<label for="${i}">${l}<input id="${i}" type="number" inputmode="decimal" min="0" value="${v}"></label>`;f.innerHTML=`<div class="duo">${n('p1','Horas para fazer 1 vídeo',3)}${n('p2','Quanto vale sua hora (R$)',25)}${n('p3','Ferramentas por mês (R$)',60)}${n('p4','Vídeos que você faz por mês',6)}${n('p5','Margem de lucro (%)',30)}</div><div class="res"><div class="gr" id="pr"></div><span id="pd"></span></div><p class="mut">Os valores acima são exemplos. Troque pelos seus.</p>`;
 const g=()=>{const v=i=>Math.max(0,+$('#p'+i).value||0),r=x=>x.toLocaleString('pt-BR',{style:'currency',currency:'BRL'}),c=v(1)*v(2)+v(3)/Math.max(1,v(4)),t=c*(1+v(5)/100);$('#pr').textContent=r(t)+' por vídeo';$('#pd').textContent=`Custo: ${r(c)}. Pacote com 4 vídeos e 10% de desconto: ${r(t*4*.9)}.`};$$('#fx input').forEach(i=>i.addEventListener('input',g))},
ideias(f){f.innerHTML=sel('ic','Categoria',['Todas',...Object.keys(S.ideias)])+`<div class="res gr" id="ir" style="font-size:24px"></div><div class="lin"><button id="is">Sortear</button><button class="alt" id="ik">Copiar</button></div><details><summary>Ver a lista completa</summary>${Object.entries(S.ideias).map(([c,l])=>`<h3 style="margin:14px 0 6px">${c}</h3><ul class="er">${l.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`).join('')}</details>`;const s=()=>{const c=$('#ic').value,l=S.ideias[c]||Object.values(S.ideias).flat();let x;do x=l[Math.random()*l.length|0];while(l.length>1&&x===$('#ir').textContent);$('#ir').textContent=x};$('#is').onclick=s;$('#ic').addEventListener('input',s);$('#ik').onclick=e=>copia(e.currentTarget,$('#ir').textContent)}
};
A.addEventListener('click',e=>{const b=e.target.closest('[data-vai],[data-compra],#sair');if(!b)return;if(b.id==='sair'){porta=D?'dono':'entrar';S=D=null;plano='';grava('codigo','');grava('dono','');vai('alunos');return}if(b.dataset.compra){compra(b.dataset.compra);return}irFer=b.dataset.fer;vai(b.dataset.vai)});
async function rota(){
  const h=location.hash.slice(1),al=/^(alunos|aula-|painel-dono)/.test(h);window.speechSynthesis?.cancel();
  if(!al){if(document.body.classList.contains('aluno')){document.body.classList.remove('aluno');A.innerHTML='';const x=h&&document.getElementById(h);x?x.scrollIntoView():scrollTo(0,0)}return}
  document.body.classList.add('aluno');$$('body>:not(#area) video').forEach(v=>v.pause());
  if(h==='painel-dono'){A.innerHTML='';await dono();scrollTo(0,0);return}
  if(!S&&await lembraDono())await verComo('t');
  if(!S){const c=ler('codigo','');if(c){A.innerHTML='<div class="aw"><p>Abrindo suas aulas...</p></div>';try{await entra(ler('email',''),c)}catch{}}}
  if(!S){login();toca();scrollTo(0,0);return}
  const n=+(h.match(/^aula-(\d+)$/)||[])[1];n?aula(n):painel();
}
addEventListener('hashchange',rota);rota();
}
