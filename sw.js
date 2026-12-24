// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-77158b4af2';
const PRE = ["./","fbe.js?v=e9e9a001","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-66d4512635.css","css/p-b5549d580b.css","css/p-08fd007141.css","css/p-2d53d5f557.css","css/p-a70e575dbf.css","css/p-1f95603615.css","css/p-8153a39c6a.css","css/p-0934a49c59.css","css/p-6c57b5632b.css","css/p-46ef4b08f5.css","css/p-326961d87c.css","css/p-1a6878e4fe.css","css/p-2fa8154e73.css","css/p-ecd1c8f6a3.css","css/p-57f1be2283.css","css/p-8abbbcaaf8.css","css/p-0f5327496f.css","css/p-411abe333f.css","css/p-98d2864997.css","css/p-90c529e84e.css","css/p-e055879f1b.css","css/p-cc88ebe79d.css","css/p-7f96930221.css","css/p-c09a928ba9.css","css/p-76487bbf65.css","css/p-da32a40379.css","css/p-e63fe87133.css","css/p-54eeee2c91.css","css/p-cf543e333e.css","css/p-33c0dac60b.css","css/p-f4fc11c308.css"];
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
