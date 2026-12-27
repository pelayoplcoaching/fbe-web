// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-65611359e9';
const PRE = ["./","fbe.js?v=5d0184c0","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-87440320e1.css","css/p-054db35d11.css","css/p-703a80342a.css","css/p-cfb6c844ba.css","css/p-67ea2de436.css","css/p-992130365c.css","css/p-f556ad5368.css","css/p-b7c62fd486.css","css/p-925d596379.css","css/p-8838101850.css","css/p-75a92760bb.css","css/p-680b08f6f5.css","css/p-08c154ff21.css","css/p-17a25f229c.css","css/p-58d90c14c6.css","css/p-1b033e7df9.css","css/p-4cdc25ec4e.css","css/p-a332575f28.css","css/p-2803023327.css","css/p-23ee1497df.css","css/p-0c835bbc5f.css","css/p-4262f9c73f.css","css/p-0717ee3430.css","css/p-c3edd79000.css","css/p-da8ee4d9d1.css","css/p-43537e6ce0.css","css/p-e2f8dd297c.css","css/p-79ccc2966e.css","css/p-465c58085e.css","css/p-a0fabb0de7.css","css/p-4355dcec57.css"];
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
