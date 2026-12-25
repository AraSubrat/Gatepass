/* Keeps the game on the device. FILES (path -> content hash) is filled in by tools/build_web.py, so a changed file is fetched again and an unchanged one is not. */
const FILES=/*FILES*/{}, SHELL=/*SHELL*/[], BASE=new URL('./',location).pathname, NAME='letter-box';
const key=p=>p+'?v='+FILES[p];
async function get(p){
  const c=await caches.open(NAME), had=await c.match(key(p)); if(had) return had;
  let r=await fetch(p,{cache:'no-cache'}); if(r.redirected) r=new Response(r.body,{status:r.status,headers:r.headers});      // some hosts send index.html on to /, and a browser refuses such an answer for a page
  if(r.ok) await c.put(key(p),r.clone()).catch(()=>{}); return r;
}
addEventListener('install',e=>e.waitUntil(Promise.all(SHELL.map(async p=>{if(!(await get(p)).ok) throw p}))));
addEventListener('activate',e=>e.waitUntil((async()=>{
  const c=await caches.open(NAME), keep=new Set(Object.keys(FILES).map(p=>new URL(key(p),location).href));
  for(const q of await c.keys()) if(!keep.has(q.url)) await c.delete(q);
  await clients.claim();
})()));
addEventListener('fetch',e=>{
  const u=new URL(e.request.url); if(e.request.method!='GET'||u.origin!=location.origin||!u.pathname.startsWith(BASE)) return;
  const p=u.pathname.slice(BASE.length)||'index.html'; if(FILES[p]) e.respondWith(get(p));
});
