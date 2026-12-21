// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-1417dcb5ed';
const PRE = ["./","fbe.js?v=3e9208cd","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-0b2458d659.css","css/p-3eb9b7d1a4.css","css/p-30b9ec51fd.css","css/p-c585740f7f.css","css/p-bb69476e29.css","css/p-cbf0ee2721.css","css/p-0c04a49b8b.css","css/p-eeba691dd7.css","css/p-4393a272ff.css","css/p-e0d1846afb.css","css/p-3e9c2cc1b4.css","css/p-1b10051a75.css","css/p-98e709684f.css","css/p-26b5cabdd6.css","css/p-50e7fdc0f0.css","css/p-65a0d3bf7e.css","css/p-d182718e36.css","css/p-a601376891.css","css/p-1c8e4b42a9.css","css/p-24231b00b2.css","css/p-e289bce8c6.css","css/p-a93c883ed9.css","css/p-eb94bcb3bb.css","css/p-52a588e26e.css","css/p-b4739aebd0.css","css/p-8ece29161c.css","css/p-50b65735cf.css","css/p-3a9d8a7123.css","css/p-8c197a0824.css"];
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
