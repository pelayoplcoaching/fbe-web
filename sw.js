// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-7d9eb2d74e';
const PRE = ["./","fbe.js?v=841cf035","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-4b67452844.css","css/p-3f257c5989.css","css/p-cf32907031.css","css/p-bd2b7e7a60.css","css/p-424acdaaa3.css","css/p-0f4bc81cc0.css","css/p-af9f7fdc69.css","css/p-2307caa70c.css","css/p-4045eb429d.css","css/p-9c6f874206.css","css/p-f5742b08d7.css","css/p-6a925c188d.css","css/p-caf7602513.css","css/p-82f0f89779.css","css/p-f74fe00b02.css","css/p-0a01d6cb84.css","css/p-cb45825d59.css","css/p-2e608cc678.css","css/p-48deb865e2.css","css/p-cecff77f4e.css","css/p-ef9786d8ea.css","css/p-57e0a90bcb.css","css/p-07450b1b92.css","css/p-a1c081d2cf.css","css/p-327f58933b.css","css/p-b9341d58ad.css","css/p-11ee6dfcec.css","css/p-d605a8ae2c.css","css/p-550f13fc33.css","css/p-28ea5c47fc.css","css/p-f001173ec5.css"];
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
