// Grava o site funcionando, quadro a quadro, no tempo da fala. Uso: node grava_site.js <cenas,> [passo]
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const D=__dirname+'/trab/site/',J=JSON.parse(fs.readFileSync(D+'t.json')),PH=J.PH.map(p=>p[0]),F=24,passo=+(process.argv[3]||1),R=path.resolve(__dirname,'../site');
const sm=(x,a,b)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
(async()=>{const sv=http.createServer((q,s)=>{const f=path.join(R,q.url.split('?')[0].replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.webp':'image/webp'}[path.extname(f)]||'application/octet-stream'});s.end(d)})}).listen(0,'127.0.0.1');await new Promise(r=>sv.on('listening',r));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
for(const c of process.argv[2].split(',').map(Number)){const p=await b.newPage({viewport:{width:390,height:693},deviceScaleFactor:1.75});p.on('pageerror',e=>console.log('ERR',e.message));await p.clock.install({time:0});await p.goto(`http://127.0.0.1:${sv.address().port}/`);await p.waitForLoadState('networkidle');await p.addStyleTag({content:'*{transition-duration:.05s!important}'});
 const tool=i=>p.evaluate(i=>document.querySelector(`#tools button:nth-child(${i})`).click(),i),pc=k=>p.evaluate(k=>{const b=document.querySelector(`[data-k=${k}]`);if(b.getAttribute('aria-pressed')!='true')b.click()},k),op=()=>p.evaluate(()=>document.getElementById('op').click());
 const M=await p.evaluate(()=>{const o=e=>e.getBoundingClientRect().top+scrollY,c=document.getElementById('cut'),h=document.getElementById('hero');return{H:innerHeight,hero:h.offsetHeight-innerHeight,cut:o(c),cutH:c.offsetHeight-innerHeight,cen:o(document.getElementById('cenas')),ig:o(document.querySelector('.ig')),fim:o(document.getElementById('agendar'))}});
 let ev=[],sy=()=>0;
 if(c==1){await p.evaluate(()=>{const d=document.createElement('div');d.id='chat';d.style.cssText='position:fixed;inset:0;z-index:99;background:#f4f1ea;color:#1b1b1b;padding:120px 20px;font:600 25px/1.35 Barlow,sans-serif';d.innerHTML='<div style="margin-left:34px;background:#123740;color:#fff6ee;border-radius:18px 18px 4px 18px;padding:18px 20px;min-height:140px" id="ms"></div><div id="rs" style="margin:22px 34px 0 0;background:#fff;border-radius:18px 18px 18px 4px;padding:16px 20px;visibility:hidden">Bora! Vou montar.</div>';document.body.append(d)})}
 if(c==2)ev=[[13.3,()=>tool(4)],[14.2,()=>tool(3)],[15.0,()=>tool(2)]];
 if(c==3){sy=t=>M.hero*.62*sm(t,16.6,17.7);ev=[[18.35,()=>pc('fixa')],[18.7,()=>pc('motor')],[19.05,()=>pc('placa')],[19.45,()=>pc('bateria')]]}
 if(c==4){await tool(3);sy=t=>M.hero*.62*sm(t,20.9,22.1);ev=[[23.1,()=>pc('resistencia')],[23.95,()=>pc('helice')]]}
 if(c==5){await tool(2);await op();ev=[[26.0,()=>tool(4)],[26.85,()=>tool(5)],[27.75,()=>tool(6)]]}
 if(c==6)sy=t=>M.cut+M.cutH*sm(t,29.4,32.3);
 if(c==7)sy=t=>M.cen+M.H*(-.9*(1-sm(t,33.0,33.9))+sm(t,35.75,36.0)+sm(t,36.2,36.45)+sm(t,36.7,36.95));
 if(c==8)sy=t=>M.fim*sm(t,37.6,41.2);
 if(c==9)sy=t=>M.ig-60+(M.fim-M.ig+60)*sm(t,42.4,43.4);
 const n0=Math.ceil((PH[c]-.10)*F),n1=Math.ceil((PH[c+1]-.10)*F);await p.evaluate(y=>scrollTo(0,y),sy(n0/F));await p.clock.runFor(c==5?300:2600);await p.waitForTimeout(400);
 for(let n=n0;n<n1;n++){const t=n/F;while(ev.length&&t>=ev[0][0])await ev.shift()[1]();
  await p.evaluate(([y,t,c])=>{scrollTo(0,y);if(c==1){const s='Quero um site cinematográfico de barbearia, com o meu personagem.',k=Math.round(s.length*Math.min(1,Math.max(0,(t-6.0)/2.2)));document.getElementById('ms').textContent=s.slice(0,k)+(k<s.length?'|':'');document.getElementById('rs').style.visibility=t>8.45?'visible':'hidden';document.getElementById('chat').style.transform=`translateY(${-100*Math.min(1,Math.max(0,(t-9.0)/.35))**2}%)`}},[sy(t),t,c]);
  await p.clock.runFor(n%3?42:41);if((n-n0)%passo==0)await p.screenshot({path:D+`tela/${String(n).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}
 console.log('CENA',c,n0,n1);await p.close()}
await b.close();sv.close()})()
