// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-204cf3e531';
const PRE = ["./","fbe.js?v=b2033cc5","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-a54a9af6e0.css","css/p-f92e51ecb4.css","css/p-dfa1dc6288.css","css/p-113f7bacd7.css","css/p-9ceb877233.css","css/p-4dfa60abde.css","css/p-88f6dec729.css","css/p-fc8242c728.css","css/p-c5328ccfbf.css","css/p-cf3cf3b577.css","css/p-06fda69dc0.css","css/p-d9f75031fb.css","css/p-82ba4de4b5.css","css/p-2fff10f85c.css","css/p-e8fcffe170.css","css/p-3b8ff70570.css","css/p-3a10a9d85b.css","css/p-b6776a6f6d.css","css/p-3c5ee0485e.css","css/p-43e9add8ac.css","css/p-53b62e95de.css","css/p-142f5f0d6e.css","css/p-4a9f423b4a.css","css/p-2bcc14973a.css","css/p-661668fd49.css","css/p-3335c2cf5c.css","css/p-2d8e5e8634.css","css/p-4e6647c197.css","css/p-7af0d2fbe5.css","css/p-6d8429d2f8.css","css/p-1b51cf7001.css"];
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
