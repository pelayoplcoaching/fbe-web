// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-844be07222';
const PRE = ["./","fbe.js?v=b24a93fc","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-e905b6b84c.css","css/p-28c4e987b5.css","css/p-e4a53c5616.css","css/p-d0084bfe08.css","css/p-39d573f789.css","css/p-be2869641b.css","css/p-440266bcb5.css","css/p-0ed2ceb979.css","css/p-dc0a2df524.css","css/p-199cb6ca1d.css","css/p-96cf48b2b8.css","css/p-85c74ddf18.css","css/p-046e41bc4e.css","css/p-9cf5d85a0e.css","css/p-b1550433fd.css","css/p-c5215e7f62.css","css/p-170c88fb27.css","css/p-e7b01b1f55.css","css/p-61ffacbd1a.css","css/p-299b465395.css","css/p-cdeef1721f.css","css/p-4fa23fd933.css","css/p-cba177c5d3.css","css/p-72e79d0121.css","css/p-875ba8261d.css","css/p-804725bae0.css","css/p-3706721fe2.css","css/p-13fabde44c.css","css/p-f1e193e1bb.css","css/p-5f43d24538.css","css/p-47ca501e56.css"];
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
