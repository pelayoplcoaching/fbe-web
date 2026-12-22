// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-f810c9a9d2';
const PRE = ["./","fbe.js?v=3e5714a1","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-be0776410d.css","css/p-2f5d72187d.css","css/p-bedf2f7f95.css","css/p-f5de016af0.css","css/p-c63b07c5c2.css","css/p-19efd58549.css","css/p-7b184116e6.css","css/p-9d7afa2d3c.css","css/p-68bec22bf0.css","css/p-8481beb544.css","css/p-99fb43ba45.css","css/p-46810a17b9.css","css/p-63da9f719b.css","css/p-6a34899eb6.css","css/p-443abe9ae7.css","css/p-b0174e9173.css","css/p-4f7d050ece.css","css/p-6df3223b6d.css","css/p-247d9475db.css","css/p-1f914b5fc7.css","css/p-cc12e53907.css","css/p-09a9969914.css","css/p-056f0aa35f.css","css/p-ed6643ce34.css","css/p-a781a90be4.css","css/p-19010b3d2f.css","css/p-5cfb0911a0.css","css/p-2490f4c2d6.css","css/p-774718f88e.css","css/p-81b1cfb25d.css","css/p-e7ec1e39b4.css"];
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
