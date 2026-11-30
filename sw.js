// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-eb6434bf3f';
const PRE = ["./","fbe.js?v=29c28555","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-5e06a8b2cf.css","css/p-b7da405207.css","css/p-5fdf13997d.css","css/p-f67fe3fc32.css","css/p-ca3927bf82.css","css/p-3b5ec03aa6.css","css/p-7fd590e4a7.css","css/p-cd18d638c9.css","css/p-80b6a05cd6.css","css/p-f7fa8eed57.css","css/p-e2a2304bd9.css","css/p-c41adf4574.css","css/p-3d49a2bc8d.css","css/p-1a24957247.css","css/p-930bf82602.css","css/p-5df7de64b7.css","css/p-6369f5d028.css","css/p-66ac1ddaa6.css","css/p-d965e15f4d.css","css/p-1d3d605009.css","css/p-1c5d7e7f73.css","css/p-b0d3017c1b.css","css/p-04c8dbec84.css","css/p-516d0bd4be.css","css/p-6329af3f56.css","css/p-9d9f9dc1fe.css","css/p-6ca66583a2.css","css/p-5580e91093.css","css/p-338f9c9263.css"];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fbe-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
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
