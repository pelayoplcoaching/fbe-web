// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-b2727f5a5d';
const PRE = ["./","fbe.js?v=19b363fe","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-f0a1435f54.css","css/p-5359af705f.css","css/p-b93fa09ddf.css","css/p-cca03e9f0f.css","css/p-6ae8d88c66.css","css/p-9c71ddd2ca.css","css/p-8da19c0866.css","css/p-c1e94b0f18.css","css/p-726ee59531.css","css/p-506c433992.css","css/p-97802ead79.css","css/p-efb5f1bb6a.css","css/p-b4a684fc25.css","css/p-e137a3a4f2.css","css/p-44977ecb47.css","css/p-9a2754145a.css","css/p-116a20fdbe.css","css/p-19fdadcec7.css","css/p-b5602a1958.css","css/p-3bfe454b68.css","css/p-26b739f37a.css","css/p-79bae63712.css","css/p-dff2e58c8b.css","css/p-db6468a8aa.css","css/p-6fe622918e.css","css/p-07f9c36770.css","css/p-dc44bae18d.css","css/p-2d8ef763cb.css","css/p-83e7fbfe8d.css","css/p-5a543eeea4.css","css/p-1b46adff5f.css"];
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
