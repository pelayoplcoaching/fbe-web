// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-2ab14ba7b4';
const PRE = ["./","fbe.js?v=52e58a1c","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-fe527f523a.css","css/p-55a3fe3e86.css","css/p-2d86ec8052.css","css/p-71c315f468.css","css/p-6637bc4bea.css","css/p-2012dd2d03.css","css/p-7acb63949e.css","css/p-66322e0624.css","css/p-a638fce9da.css","css/p-0dcda0dae5.css","css/p-e1ac5b0a15.css","css/p-e2a1fb7af9.css","css/p-d55cf7b14d.css","css/p-5bafad6ff7.css","css/p-a040076021.css","css/p-eff127da46.css","css/p-eabb026ff8.css","css/p-192b4c19fd.css","css/p-7bdd49c30d.css","css/p-41764798d1.css","css/p-bde6d37bf6.css","css/p-7f7a1359a6.css","css/p-2d9870b513.css","css/p-f684d561f4.css","css/p-bd2be27d08.css","css/p-f1fc5a44d2.css","css/p-f9c3eabaa1.css","css/p-03cb4d45b7.css","css/p-a4439527e3.css"];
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
