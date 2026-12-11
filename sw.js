// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-36802521e6';
const PRE = ["./","fbe.js?v=16ccb25a","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-c4bae78479.css","css/p-6cf9f278c2.css","css/p-40d271272a.css","css/p-1274f06802.css","css/p-88f4265107.css","css/p-0b7091863d.css","css/p-12c1b9b8a4.css","css/p-4ddc1c45d2.css","css/p-1a30be66e1.css","css/p-39778355b5.css","css/p-5ddd66eea8.css","css/p-90b9303c46.css","css/p-69b045b4f2.css","css/p-c35aed38a6.css","css/p-31f5f3b78f.css","css/p-e7afff96f0.css","css/p-1e81ffc5d1.css","css/p-b8bd329e2d.css","css/p-e268085c51.css","css/p-0d7dd843ee.css","css/p-4ca3836eb8.css","css/p-9d7f3eadb6.css","css/p-5faa93d434.css","css/p-6500a28143.css","css/p-3c70ed56ba.css","css/p-7821e0cc20.css","css/p-233e453a08.css","css/p-c97422f917.css","css/p-a474834f0c.css"];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(PRE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('fbe-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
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
