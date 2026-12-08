// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-638b71702f';
const PRE = ["./","fbe.js?v=89d78098","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-7e584a55af.css","css/p-91a422e7f4.css","css/p-a971c2350c.css","css/p-ac0c33729a.css","css/p-d19358174f.css","css/p-f24f7af4d8.css","css/p-25e86c7bc0.css","css/p-3bec526e42.css","css/p-2c9b9f394c.css","css/p-accfdb5f63.css","css/p-2efc72213f.css","css/p-24c9f5f018.css","css/p-e5cf910973.css","css/p-5cd2e7b0f4.css","css/p-0dd2f5e0c2.css","css/p-f735c2e5b7.css","css/p-f66f3f06fb.css","css/p-53b154d60d.css","css/p-60616fb19b.css","css/p-c065e1ca44.css","css/p-d9c0fc772f.css","css/p-738122158b.css","css/p-f39d657ee5.css","css/p-ed662ddb6f.css","css/p-db6d7fbaba.css","css/p-0f1f1d8fed.css","css/p-bf9cb0687f.css","css/p-664ec22576.css","css/p-a3f1dbd10f.css"];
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
