// Service worker de Fuerza Basada en Evidencia: guarda las calculadoras para usarlas sin conexion.
const V = 'fbe-391ef57493';
const PRE = ["./","fbe.js?v=7a5e7bba","img/archivo.woff2","favicon.svg","icono-192.png","manifest.webmanifest","buscar.json","herramientas.html","mis-resultados.html","glosario.html","test-silla.html","calculadora-1rm.html","volumen-semanal.html","cafeina.html","revision-medica.html","zonas-pulso.html","semaforo-dolor.html","test-sppb.html","paron.html","suplementos.html","actividad-oms.html","cintura-altura.html","prension.html","calorias.html","temporizador.html","semana-activa.html","pasos.html","tension.html","equilibrio.html","mi-panel.html","aprende.html","ayuda.html","sin-conexion.html","chequeo.html","empieza-aqui.html","css/p-77e7116a32.css","css/p-2dc3183838.css","css/p-c855ec8390.css","css/p-a8dd16f359.css","css/p-f1114dfa74.css","css/p-56c0204537.css","css/p-30635a8abe.css","css/p-ad1b1748ec.css","css/p-f008c741da.css","css/p-71ac099ca2.css","css/p-dc983808a3.css","css/p-770fdcfca7.css","css/p-e125648194.css","css/p-eef2058de0.css","css/p-d23c64ce7a.css","css/p-76c384d6ee.css","css/p-cb9e6bf016.css","css/p-8fa3f52942.css","css/p-f98cc22224.css","css/p-bc1edd415f.css","css/p-864858edaf.css","css/p-4b3a21776c.css","css/p-2081f9b396.css","css/p-845ccad353.css","css/p-bbd31a9c94.css","css/p-07a847daf7.css","css/p-40d90b3a31.css","css/p-53ad7fce7a.css","css/p-625ea5fe92.css"];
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
