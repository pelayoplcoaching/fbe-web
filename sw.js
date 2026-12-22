// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-1cfcc11be9';
const PRE = ["./","fbe.js?v=a89b6cdb","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-d4c7d1485a.css","css/p-0fc0c0302e.css","css/p-26b2899997.css","css/p-efda93c228.css","css/p-992eefbc0a.css","css/p-93ecff2f9e.css","css/p-e653958680.css","css/p-cf79e98b2b.css","css/p-774235c1aa.css","css/p-2e563bcfd6.css","css/p-3c31ba1aa7.css","css/p-4d2022b841.css","css/p-fb523a005d.css","css/p-8f958dcfee.css","css/p-3d2352be82.css","css/p-f17a5e4203.css","css/p-dbd7929be1.css","css/p-4061a6ca5e.css","css/p-de3de3f903.css","css/p-0b40fb42a4.css","css/p-d91f00ee75.css","css/p-5c7ff3e67f.css","css/p-0a9e13c742.css","css/p-31a2f5b108.css","css/p-2c6532558d.css","css/p-196f489e33.css","css/p-37fd55e4b2.css","css/p-775f3b959a.css","css/p-af2ec6ce71.css","css/p-ec4ef16c58.css","css/p-2b5e8787a3.css"];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fbe-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
  // El detector de postura de la silla con la camara pesa unos 8 MB: se guarda aparte y no se vuelve a bajar al cambiar la web
  if (u.pathname.includes('/postura/')) { e.respondWith(caches.open('postura-1').then(c => c.match(r).then(m => m || fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; })))); return; }
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); } return res; })
      .catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || caches.match('sin-conexion.html'))));
    return;
  }
  e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => {
    if (res.ok && /\.(css|js|json|woff2|webp|png|jpg|svg)$/.test(u.pathname)) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); }
    return res;
  })));
});
