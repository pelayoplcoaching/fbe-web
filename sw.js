// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-9f51bde7a9';
const PRE = ["./","fbe.js?v=57888ada","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-ea411f58bd.css","css/p-7a65213c11.css","css/p-7148ea154a.css","css/p-36474ffab4.css","css/p-df206ce3c9.css","css/p-3f500b10eb.css","css/p-681ee53d1d.css","css/p-c3f6872fb4.css","css/p-22438bb8b5.css","css/p-1922f5cab9.css","css/p-2016acaffc.css","css/p-d53e168cff.css","css/p-f8ab56bb60.css","css/p-1f0d55cee4.css","css/p-5e47e8d6dd.css","css/p-70325139bf.css","css/p-8c63ecf312.css","css/p-e2b51bbf6f.css","css/p-e2f8f69557.css","css/p-2bce5b92d3.css","css/p-25a20f7333.css","css/p-467281714a.css","css/p-c4b752617f.css","css/p-e431032ee0.css","css/p-221c11d594.css","css/p-cfe24ed47d.css","css/p-94503decd5.css","css/p-6509cb8d66.css","css/p-cdf7856c14.css","css/p-daf38bd508.css","css/p-9fcede540d.css"];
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
