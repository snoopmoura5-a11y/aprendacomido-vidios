// Grava o site funcionando, quadro a quadro, no tempo da fala. Uso: node grava_site.js <cenas,> [passo]
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const D=__dirname+'/trab/site/',J=JSON.parse(fs.readFileSync(D+'t.json')),PH=J.PH.map(p=>p[0]),F=24,passo=+(process.argv[3]||1),R=path.resolve(__dirname,'../site');
const WW=(p,c,k=0)=>J.W.filter(x=>x[0].toLowerCase().startsWith(p)&&x[1]>=PH[c]-.01)[k][1];  // hora da palavra na cena
const sm=(x,a,b)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
(async()=>{const sv=http.createServer((q,s)=>{const f=path.join(R,q.url.split('?')[0].replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.webp':'image/webp','.mp4':'video/mp4'}[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0,'127.0.0.1');await new Promise(r=>sv.on('listening',r));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
for(const c of process.argv[2].split(',').map(Number)){const p=await b.newPage({viewport:{width:390,height:693},deviceScaleFactor:1.75});p.on('pageerror',e=>console.log('ERR',e.message));await p.clock.install({time:0});await p.goto(`http://127.0.0.1:${sv.address().port}/`);await p.waitForLoadState('networkidle');await p.addStyleTag({content:'*{transition-duration:.05s!important}'});
 const tool=i=>p.evaluate(i=>document.querySelector(`#tools button:nth-child(${i})`).click(),i),pc=k=>p.evaluate(k=>{const b=document.querySelector(`[data-k=${k}]`);if(b.getAttribute('aria-pressed')!='true')b.click()},k),op=()=>p.evaluate(()=>document.getElementById('op').click());
 const M=await p.evaluate(()=>{const o=e=>e.getBoundingClientRect().top+scrollY,c=document.getElementById('cut'),h=document.getElementById('hero');return{H:innerHeight,hero:h.offsetHeight-innerHeight,cut:o(c),cutH:c.offsetHeight-innerHeight,cat:Object.fromEntries([...document.querySelectorAll('.cat')].map(c=>[c.id,o(c)-118])),ig:o(document.querySelector('.ig')),fim:o(document.getElementById('fim'))}});
 let ev=[],sy=()=>0;
 if(c==1){await p.evaluate(()=>{const d=document.createElement('div');d.id='chat';d.style.cssText='position:fixed;inset:0;z-index:99;background:#f4f1ea;color:#1b1b1b;padding:120px 20px;font:600 25px/1.35 Barlow,sans-serif';d.innerHTML='<div style="margin-left:34px;background:#123740;color:#fff6ee;border-radius:18px 18px 4px 18px;padding:18px 20px;min-height:140px" id="ms"></div><div id="rs" style="margin:22px 34px 0 0;background:#fff;border-radius:18px 18px 18px 4px;padding:16px 20px;visibility:hidden">Bora! Vou montar.</div>';document.body.append(d)})}
 const w=(p,k)=>WW(p,c,k);
 if(c==2)ev=[[w('ferramentas'),()=>tool(4)],[w('giram')+.25,()=>tool(3)],[w('em')+.05,()=>tool(2)]];
 if(c==3){const a=w('se');sy=t=>M.hero*.62*sm(t,a-.3,a+.8);ev=['fixa','motor','placa','bateria'].map((k,i)=>[w(['lâmina','motor','placa','bateria'][i])+.2,()=>pc(k)])}
 if(c==4){await tool(3);const a=w('secador');sy=t=>M.hero*.62*sm(t,a-.3,a+.9);ev=[[w('resist'),()=>pc('resistencia')],[w('hélice'),()=>pc('helice')]]}
 if(c==5){await tool(2);await op();ev=[[w('tesoura')-.1,()=>tool(4)],[w('navalha')-.1,()=>tool(5)],[w('peça')-.1,()=>tool(6)]]}
 if(c==6)sy=t=>M.cut+M.cutH*sm(t,PH[6]+.25,PH[7]-.35);
 if(c==7){const S=['degradê','máquina','tesoura','barba','química'].map(x=>w(x)-.25),K=['comece','degrades','maquina','tesoura','barbas','quimica'].map(k=>M.cat[k]);sy=t=>{let y=K[0]-260*(1-sm(t,PH[7]-.1,PH[7]+.8));S.forEach((a,i)=>y+=(K[i+1]-K[i])*sm(t,a,a+.3));return y}}
 if(c==8){await p.evaluate(async()=>{const b=await(await fetch('v/aula-degrade.mp4')).blob();window._u=URL.createObjectURL(b)});sy=()=>M.cat.degrades+300;ev=[[w('aparece')-.5,()=>p.evaluate(async()=>{location.hash='degrade';await new Promise(r=>setTimeout(r,0));}).catch(()=>{})]]}
 if(c==9)sy=t=>M.fim*sm(t,PH[9]+.1,PH[10]-.5);
 if(c==10)sy=t=>M.cat.degrades+(M.cat.maquina-M.cat.degrades)*.9*sm(t,PH[10]+.2,PH[11]-.2);
 const n0=Math.ceil((PH[c]-.10)*F),n1=Math.ceil((PH[c+1]-.10)*F);await p.evaluate(y=>scrollTo(0,y),sy(n0/F));await p.clock.runFor(c==5?300:2600);await p.waitForTimeout(400);
 for(let n=n0;n<n1;n++){const t=n/F;while(ev.length&&t>=ev[0][0])await ev.shift()[1]();
  await p.evaluate(([y,t,c,c1])=>{scrollTo(0,y);if(c==1){const s='Quero um site cinematográfico, com o meu personagem, para ensinar a cortar cabelo.',k=Math.round(s.length*Math.min(1,Math.max(0,(t-c1)/2.4)));document.getElementById('ms').textContent=s.slice(0,k)+(k<s.length?'|':'');document.getElementById('rs').style.visibility=t>c1+2.6?'visible':'hidden';document.getElementById('chat').style.transform=`translateY(${-100*Math.min(1,Math.max(0,(t-c1-3.4)/.35))**2}%)`}},[sy(t),t,c,PH[1]+1.0]);
  await p.clock.runFor(n%3?42:41);
  if(c==8)await p.evaluate(async([t,a,b])=>{const v=document.getElementById('dv'),d=document.getElementById('dl');if(!d.open)return;v.controls=false;if(v.src!==_u){v.src=_u;await new Promise(r=>v.onloadeddata=r)}v.pause();const s=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};await new Promise(r=>{v.onseeked=r;v.currentTime=9+t-a});d.scrollTop=(d.scrollHeight-innerHeight)*s((t-b)/.6)},[t,WW('aparece',8)-.5,WW('que',8)-.4]);if((n-n0)%passo==0)await p.screenshot({path:D+`tela/${String(n).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}
 console.log('CENA',c,n0,n1);await p.close()}
await b.close();sv.close()})()
