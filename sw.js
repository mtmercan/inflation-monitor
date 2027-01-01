const CACHE='inflation-monitor-20270101-v3.1.1';
const FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./snapshot.json','./collection.json'];
// Opening the app must never wait on a slow network: after these limits the saved copy is shown.
const PAGE_WAIT=2500,FILE_WAIT=6000;
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('inflation-monitor-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
// A page counts only when it arrived whole; an error page or a cut-off download is never shown or saved.
async function fromNetwork(req,page){
  const r=await fetch(req);if(!r.ok)throw Error('HTTP '+r.status);
  let out=r;if(page){const t=await r.text();if(!t.trimEnd().endsWith('</html>'))throw Error('Incomplete page');out=new Response(t,{headers:{'content-type':'text/html; charset=utf-8'}})}
  const copy=out.clone();try{await (await caches.open(CACHE)).put(page?'./index.html':req,copy)}catch(_){}
  return out}
async function answer(e,page){
  const net=fromNetwork(e.request,page);e.waitUntil(net.catch(()=>{}));
  let timer;const wait=new Promise(r=>{timer=setTimeout(r,page?PAGE_WAIT:FILE_WAIT)});
  const first=await Promise.race([net.catch(()=>null),wait]);clearTimeout(timer);if(first)return first;
  const saved=await caches.match(page?'./index.html':e.request);if(saved)return saved;
  return net.catch(()=>page?fetch(e.request):Response.error())}
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==self.location.origin)return;e.respondWith(answer(e,e.request.mode==='navigate'))});
