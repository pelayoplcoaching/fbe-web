// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-351d58873d';
const PRE = ["./","fbe.js?v=a213d754","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-4b6bc9e772.css","css/p-41622300d9.css","css/p-303edfde27.css","css/p-4bcf44a94b.css","css/p-1188b37e88.css","css/p-1bb85a4469.css","css/p-b54762f790.css","css/p-5a3ec73b03.css","css/p-e43214918a.css","css/p-37825cb57c.css","css/p-76e7803ccb.css","css/p-03ab1a97eb.css","css/p-6d4c374815.css","css/p-95654a30fd.css","css/p-b6ec267bf9.css","css/p-3f5af1b2f3.css","css/p-50d073eee3.css","css/p-42f4cd7dd2.css","css/p-bf86c81a56.css","css/p-3ea5580300.css","css/p-865e33aa92.css","css/p-1f189e68d7.css","css/p-6540c112e4.css","css/p-7003b9f14f.css","css/p-de1183e933.css","css/p-27e698a572.css","css/p-4223869d01.css","css/p-a4ff0e2fdb.css","css/p-7592718463.css","css/p-af8fff4c17.css","css/p-c2e682d728.css"];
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
