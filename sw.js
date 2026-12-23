// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-5c5486cfb8';
const PRE = ["./","fbe.js?v=98a74278","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-7ecbfeb6a9.css","css/p-3172e8f312.css","css/p-ec34ac9649.css","css/p-3f91b3d750.css","css/p-1f2814ebfc.css","css/p-ffe7d71ca3.css","css/p-3b8777bf6b.css","css/p-e88b2fe962.css","css/p-ffd0995093.css","css/p-7d29aed64b.css","css/p-97b6acb254.css","css/p-07493537c7.css","css/p-2df22fd8ad.css","css/p-10fe73d525.css","css/p-59b40d5ce5.css","css/p-7ed17b97f4.css","css/p-14f75af119.css","css/p-590f956793.css","css/p-ca2b875695.css","css/p-1d255d644d.css","css/p-a6a2bc6604.css","css/p-230f9f94fc.css","css/p-85265798f8.css","css/p-925faa1639.css","css/p-20b59394d4.css","css/p-2e4ef85bf2.css","css/p-ee2fd80e14.css","css/p-6b80e441fa.css","css/p-dbc307ec33.css","css/p-b9d25afd1b.css","css/p-e64873224a.css"];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fbe-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
  // El video en bucle de la app: el navegador lo pide a trozos y aqui no se guarda; que lo pida el directamente
  if (u.pathname.endsWith('.mp4')) return;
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
