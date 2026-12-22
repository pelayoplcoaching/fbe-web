// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-69414f1441';
const PRE = ["./","fbe.js?v=b2136060","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-e00c698497.css","css/p-b491776a88.css","css/p-96c36f487f.css","css/p-a8adf0314d.css","css/p-39c8227751.css","css/p-80d6cecfff.css","css/p-8ca933ccdc.css","css/p-ccc957b596.css","css/p-f8b367076c.css","css/p-849689a498.css","css/p-15f96a26c4.css","css/p-4b1d562147.css","css/p-70cfcf5d61.css","css/p-740a2c30cf.css","css/p-23f05ff11e.css","css/p-384fe7d12e.css","css/p-f51b15e8c9.css","css/p-1a675f8f0f.css","css/p-fae93e48c2.css","css/p-f7233b9513.css","css/p-0ff8fb065e.css","css/p-a9f5cac2e6.css","css/p-eb7d7fb767.css","css/p-cf76ac6407.css","css/p-247803bfc7.css","css/p-e42dc09f53.css","css/p-8fbbda7fca.css","css/p-2bec3f6fa9.css","css/p-7734613ff4.css","css/p-d72786d3e5.css","css/p-5c93980678.css"];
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
