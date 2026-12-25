const {chromium}=require('playwright'),fs=require('fs'),{execSync}=require('child_process');const U='http://localhost:8130/letterbox/';(async()=>{
const b=await chromium.launch({args:['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']}),c=await b.newContext({viewport:{width:1180,height:740},hasTouch:true,permissions:['microphone']});const ext=new Set();
c.on('request',r=>{if(!r.url().startsWith(U)&&!/^(data|blob):/.test(r.url()))ext.add(r.url())});
const p=await c.newPage();p.setDefaultTimeout(8000);p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('CONSOLE',m.text().slice(0,200)));
let t=Date.now();await p.goto(U);await p.waitForSelector('.stop');console.log('map shown',Date.now()-t,'ms');
await p.waitForFunction(()=>/Ready to play/.test(document.querySelector('#off').textContent),null,{timeout:90000});console.log('all stored',Date.now()-t,'ms',await p.evaluate(async()=>[(await(await caches.open('letter-box')).keys()).length,Math.round((await navigator.storage.estimate()).usage/1e6)+'MB']));
await p.screenshot({path:'site_home.png'});
await p.tap('#help');console.log('kept:',await p.textContent('#kept'),'| site part',await p.isVisible('#site'),'| msg',JSON.stringify(await p.textContent('#mineMsg')));
await p.click('[data-add]');await p.setInputFiles('#fPhoto','/home/user/Gatepass/phonics/img/pig.jpg');await p.fill('#fWord','zara');await p.waitForSelector('#fImg:visible');await p.click('#fRec');await p.waitForTimeout(1500);await p.click('#fRec');await p.waitForTimeout(1500);console.log('rec',await p.textContent('#fHow'));
await p.click('#fSave');await p.waitForTimeout(700);console.log('save',await p.textContent('#mineMsg'),await p.locator('[data-own]').count());
await c.setOffline(true);await p.reload();await p.waitForSelector('.stop');await p.waitForTimeout(800);console.log('OFFLINE map ok; level 2:',(await p.locator('.stop').nth(1).textContent()).trim());
await p.tap('#tCards');if(await p.locator('#wake[open]').count())await p.tap('#wakeGo');await p.tap('#pics');await p.click('[data-word=zara]');await p.waitForTimeout(400);console.log('own photo',await p.evaluate(()=>{const i=document.querySelector('#photo img');return[i.src.slice(0,22),i.naturalWidth]}));
await p.tap('#pics');await p.click('[data-word=dog]');await p.waitForTimeout(400);console.log('built photo',await p.evaluate(()=>{const i=document.querySelector('#photo img');return[i.src,i.naturalWidth]}));
await p.tap('#tSand');for(const x of 'vind')await p.tap(`#tray [data-c=${x}]`),await p.waitForTimeout(150);console.log('letters',await p.textContent('#line'));
await p.goto(U+'privacy.html');console.log('privacy offline',await p.textContent('h1'));await p.screenshot({path:'site_priv.png'});
await c.setOffline(false);
// a new version: change one file, rebuild the list
await p.goto(U);await p.waitForTimeout(800);let s=fs.readFileSync('site/index.html','utf8'),w=fs.readFileSync('site/sw.js','utf8');const h=JSON.parse(w.match(/FILES=(\{.*?\})/)[1])['index.html'];fs.writeFileSync('site/index.html',s.replace('Welcome! Pick a level.','NEW Pick a level.'));fs.writeFileSync('site/sw.js',w.replaceAll(h,'aaaaaaaaaa'));
await p.evaluate(()=>navigator.serviceWorker.getRegistration().then(r=>r.update()));await p.waitForTimeout(1500);console.log('while open:',await p.textContent('#hi'));await p.close();await new Promise(r=>setTimeout(r,800));
const q=await c.newPage();await q.goto(U);await q.waitForSelector('.stop');await q.waitForTimeout(1500);console.log('next open:',await q.textContent('#hi'),'| word kept',await q.evaluate(()=>document.querySelectorAll('[data-own]').length),'| files kept',await q.evaluate(async()=>(await(await caches.open('letter-box')).keys()).length));
fs.writeFileSync('site/index.html',s);fs.writeFileSync('site/sw.js',w);
await q.tap('#help');await q.click('[data-own=zara]');await q.click('#fDel');await q.click('#fDel');await q.waitForTimeout(400);console.log(await q.textContent('#mineMsg'),await q.locator('[data-own]').count());
console.log('contacted other sites:',[...ext]);await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,400));process.exit(1)})
