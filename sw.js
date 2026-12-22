// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-06e136788a';
const PRE = ["./","fbe.js?v=87991a01","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-0cc8055428.css","css/p-4441376e6b.css","css/p-ce04e970de.css","css/p-90be51a076.css","css/p-9000bfe6df.css","css/p-7c7ec754fc.css","css/p-8a669dc06d.css","css/p-4269300c9c.css","css/p-80a1ea4b7f.css","css/p-845f0bf8a6.css","css/p-66f03c5d50.css","css/p-362be580fb.css","css/p-04ee21d1b1.css","css/p-c7a0f3fb47.css","css/p-525d2ea94f.css","css/p-cba50e8817.css","css/p-30b99198e6.css","css/p-c2e8188e5c.css","css/p-ced8302acf.css","css/p-2e4cbc11d1.css","css/p-e376410cf8.css","css/p-a076a294c8.css","css/p-ace201cf5d.css","css/p-44ba3e31d1.css","css/p-01f2359835.css","css/p-a4b8adfdf8.css","css/p-7db2c92b8d.css","css/p-04cbfc3a7c.css","css/p-e6c15d36ac.css","css/p-28336e6175.css","css/p-7f9244e4bd.css"];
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
