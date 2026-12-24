// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-4b8e92540e';
const PRE = ["./","fbe.js?v=852b3cba","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-66d4512635.css","css/p-b5549d580b.css","css/p-08fd007141.css","css/p-a3c6bc9cda.css","css/p-f9be4c6625.css","css/p-fdabdce439.css","css/p-ef6683f18c.css","css/p-57a800192a.css","css/p-3e546c5a58.css","css/p-bd3aa37a72.css","css/p-e15dbef5c0.css","css/p-c03fb61346.css","css/p-b386e636fc.css","css/p-d41d62faf4.css","css/p-0e7b9cd49f.css","css/p-118d0666f0.css","css/p-2577013768.css","css/p-bee942f32a.css","css/p-5769c75bf8.css","css/p-a2a09b5af4.css","css/p-da2cd78d71.css","css/p-e04765027a.css","css/p-ab9742a935.css","css/p-e2efb8507a.css","css/p-6bf7a44eb7.css","css/p-da32a40379.css","css/p-e63fe87133.css","css/p-54eeee2c91.css","css/p-cf543e333e.css","css/p-33c0dac60b.css","css/p-f4fc11c308.css"];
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
