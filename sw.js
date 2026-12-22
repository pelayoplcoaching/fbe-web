// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-14fa18e29a';
const PRE = ["./","fbe.js?v=1855fd8b","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-b3eb382dfb.css","css/p-cccffeea94.css","css/p-445816ecb7.css","css/p-ff9a5215c8.css","css/p-2ad2212ec1.css","css/p-1dc6909250.css","css/p-c813385f15.css","css/p-0e26c0e082.css","css/p-012decbf7d.css","css/p-95323cc9bf.css","css/p-68d0948b6a.css","css/p-3ce571c110.css","css/p-6a11b0d255.css","css/p-836fb74215.css","css/p-b8bdb90d57.css","css/p-975dc4c2f4.css","css/p-b1800b12b4.css","css/p-2dc381b169.css","css/p-b9b6cffe63.css","css/p-2cb665173a.css","css/p-8e23b6d682.css","css/p-fd572fea22.css","css/p-8c9c17a88d.css","css/p-f622acc986.css","css/p-c134aec563.css","css/p-ff0bcd6804.css","css/p-c41864447e.css","css/p-8b87d6153d.css","css/p-64858cea82.css","css/p-0c0fa613b9.css","css/p-bac6d05f39.css"];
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
