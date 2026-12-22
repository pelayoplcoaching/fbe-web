// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-302c3a647a';
const PRE = ["./","fbe.js?v=f7a23f81","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-0cc8055428.css","css/p-eebac82280.css","css/p-a00ad82e12.css","css/p-4be3564e79.css","css/p-29fce0b89e.css","css/p-f0ef1113dc.css","css/p-9cee1b6929.css","css/p-205b16178d.css","css/p-4421324641.css","css/p-180758b873.css","css/p-0df06c5ee6.css","css/p-25f55c0a65.css","css/p-c9cdec2e95.css","css/p-18a9d1c98e.css","css/p-a6b213aa9a.css","css/p-a6e0faf0d8.css","css/p-d60f053a75.css","css/p-886c6f9ed2.css","css/p-b914f3cf3a.css","css/p-ce3e223b01.css","css/p-a39799b364.css","css/p-dea4b921c5.css","css/p-839f250b75.css","css/p-f622081336.css","css/p-d17963ff3d.css","css/p-b580ec7c7f.css","css/p-6cbfff442f.css","css/p-3ed6a649ff.css","css/p-181dc9f61c.css","css/p-cf75b9e271.css","css/p-3b2d50aa34.css"];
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
