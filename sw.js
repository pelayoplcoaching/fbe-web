// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-77f342b82f';
const PRE = ["./","fbe.js?v=2a0ad759","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-156496a6d9.css","css/p-f5dcd96772.css","css/p-2f5aa9c840.css","css/p-c7225b1bab.css","css/p-73075808ef.css","css/p-3f63495267.css","css/p-4e46e2c1dd.css","css/p-ff0a9d2713.css","css/p-482d9d7b0a.css","css/p-ca7f011825.css","css/p-97e002185c.css","css/p-2d39349478.css","css/p-db95fd6e33.css","css/p-499921b73d.css","css/p-caeae3fab0.css","css/p-2472ba503b.css","css/p-138ae561c2.css","css/p-64b20bd6cb.css","css/p-f492aaff5f.css","css/p-983354f7d5.css","css/p-6b53d31d60.css","css/p-bde5793b81.css","css/p-56529ebc03.css","css/p-d73cfa62fc.css","css/p-febb71d89d.css","css/p-0706bb6161.css","css/p-4e410f25f2.css","css/p-dd2bb7e877.css","css/p-26ffa9c9ad.css","css/p-8eb52b4685.css","css/p-bcb83cff47.css"];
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
