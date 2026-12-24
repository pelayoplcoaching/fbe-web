// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-6b372d0160';
const PRE = ["./","fbe.js?v=2f927b36","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","silla-camara.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","hoja-nevera.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-7ecbfeb6a9.css","css/p-b47172051f.css","css/p-cea52b2f80.css","css/p-2c75772873.css","css/p-3e4bca0df8.css","css/p-1a2dfe4cf1.css","css/p-21ae1549e0.css","css/p-f837f96510.css","css/p-a4ac931f34.css","css/p-a95f0f6249.css","css/p-0b1c52f8cc.css","css/p-e1cf3cf8bd.css","css/p-ec6f81c452.css","css/p-7bb842f40b.css","css/p-aa124248ae.css","css/p-5090eb2882.css","css/p-563bcb8774.css","css/p-a3f98ce047.css","css/p-2092d52c50.css","css/p-b564610b64.css","css/p-4b0d7bb935.css","css/p-08b7f2a7c6.css","css/p-85265798f8.css","css/p-2494c030c3.css","css/p-aa542e7bab.css","css/p-290b48bb19.css","css/p-77311ceb7b.css","css/p-0152499097.css","css/p-cf93212899.css","css/p-12c2c62e21.css","css/p-0573d5f47a.css"];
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
