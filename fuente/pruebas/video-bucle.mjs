// El vídeo en bucle de la app en «La app por dentro» (23/12/2026, portada_corta.py): está solo en esa página, no arranca al cargar si no se ve,
// se para al dejar de verse, respeta «reducir movimiento» y «sin animaciones», y el botón lo para y lo pone en marcha.
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8'), app = lee('la-app-por-dentro.html'), v = (app.match(/<video[^>]*>/) || [''])[0];
ok(['muted', 'loop', 'playsinline', 'preload="none"', 'poster="vid/app-bucle.jpg"', 'width="480"', 'height="1040"', 'aria-label="'].every(x => v.includes(x)) && !/autoplay|controls/.test(v), 'vídeo: sin sonido, en bucle, sin bajarse al cargar, con póster, tamaño y descripción; sin autoplay');
ok(fs.existsSync(`${RAIZ}/vid/app-bucle.mp4`) && fs.statSync(`${RAIZ}/vid/app-bucle.mp4`).size < 1.5e6 && fs.existsSync(`${RAIZ}/vid/app-bucle.jpg`), 'los dos archivos están en vid/ y el vídeo pesa menos de 1,5 MB');
ok(!lee('index.html').includes('<video') && fs.readdirSync(RAIZ).filter(f => f.endsWith('.html') && lee(f).includes('vid/app-bucle.mp4')).join() === 'la-app-por-dentro.html', 'solo está en «La app por dentro» (en la portada, no)');
// FBE Esencial tiene su hueco: solo sale con su propio vídeo (fuente/web-vid/esencial-bucle.*). El de FBE Equipo no va ahí nunca: enseña «Tu coach» y Mensajes.
const es = lee('esencial.html'), hayEs = fs.existsSync(`${RAIZ}/fuente/web-vid/esencial-bucle.mp4`) && fs.existsSync(`${RAIZ}/fuente/web-vid/esencial-bucle.jpg`);
ok(!es.includes('app-bucle'), 'FBE Esencial no enseña el vídeo de FBE Equipo');
ok(hayEs ? /<figure class="pa-tel vb-tel" id="vb"><video[^>]*poster="vid\/esencial-bucle\.jpg"[^>]*><source src="vid\/esencial-bucle\.mp4"/.test(es) && !/<video[^>]*(autoplay|controls)/.test(es) : !es.includes('<video'), hayEs ? 'FBE Esencial: su vídeo, en el marco de las capturas y sin autoplay' : 'FBE Esencial: sin vídeo hasta que llegue el suyo (la página no cambia)');
const sw = lee('sw.js'); ok(sw.includes("u.pathname.endsWith('.mp4')) return") && !/app-bucle\.mp4/.test(sw), 'la copia sin conexión no toca el vídeo ni lo guarda');
const s = await servir(RAIZ, 4289); const b = await chromium.launch(); const errs = [];
const abre = async (red, w = 390) => { const c = await b.newContext({ viewport: { width: w, height: 844 }, isMobile: w < 700, hasTouch: w < 700, reducedMotion: red }); const p = await c.newPage(); p.on('pageerror', e => errs.push(e.message)); p.pide = []; p.on('request', r => { if (r.url().endsWith('.mp4')) p.pide.push(1); });
  await p.route(/umami|youtube|ytimg|mailerlite|mlcdn/, r => r.abort()); await p.goto('http://localhost:4289/la-app-por-dentro.html'); await p.waitForTimeout(1200); return p; };
const est = p => p.evaluate(() => { const v = document.querySelector('.vb-v'); return { anda: !v.paused, et: document.querySelector('.vb-b').getAttribute('aria-label'), on: document.getElementById('vb').classList.contains('vb-on'), alto: Math.round(v.getBoundingClientRect().height), ancho: Math.round(v.getBoundingClientRect().width) }; });
const baja = async (p, y) => { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(500); };
const puede = async p => (await p.evaluate(() => document.querySelector('.vb-v').canPlayType('video/mp4; codecs="avc1.640028"'))) !== '';
{ const p = await abre('no-preference'); let e = await est(p);
  ok(Math.abs(e.alto / e.ancho - 1040 / 480) < .03, 'el hueco del vídeo tiene su forma desde el principio (no salta la página)');
  if (await puede(p)) {
    ok(e.anda && e.on && /^Pausar/.test(e.et), 'a la vista: se pone en marcha y el botón dice «Pausar»');
    await baja(p, 3000); e = await est(p); ok(!e.anda && /^Reproducir/.test(e.et), 'al dejar de verse, se para');
    await baja(p, 0); e = await est(p); ok(e.anda, 'al volver, sigue');
    await p.locator('.vb-b').click(); await p.waitForTimeout(300); e = await est(p); ok(!e.anda && !e.on && /^Reproducir/.test(e.et), 'el botón lo para');
    await baja(p, 3000); await baja(p, 0); e = await est(p); ok(!e.anda, 'y parado se queda aunque se vuelva a ver');
    await p.locator('.vb-b').click(); await p.waitForTimeout(400); e = await est(p); ok(e.anda, 'el botón lo vuelve a poner en marcha');
    await p.evaluate(() => { document.querySelector('.vb-b').click(); }); await p.waitForTimeout(200);
  } else console.log('· este navegador de pruebas no reproduce H.264: se comprueba solo lo que no depende de reproducir');
  await p.close(); }
{ const p = await abre('no-preference'); await p.evaluate(() => document.documentElement.classList.add('quieto')); await p.waitForTimeout(400); const e = await est(p); ok(!e.anda, 'con «sin animaciones» (html.quieto) se para'); await p.close(); }
{ const p = await abre('reduce'); let e = await est(p); ok(!e.anda && !e.on && /^Reproducir/.test(e.et) && p.pide.length === 0, 'con «reducir movimiento»: quieto, con el botón de reproducir, y sin bajar el vídeo');
  if (await puede(p)) { await p.locator('.vb-b').click(); await p.waitForTimeout(900); e = await est(p); ok(e.anda && /^Pausar/.test(e.et), 'y si la persona pulsa, se reproduce'); } await p.close(); }
{ const p = await abre('reduce', 1280); const g = await p.evaluate(() => { const v = document.querySelector('.vb').getBoundingClientRect(), t = document.querySelector('.hero.mini .txt').getBoundingClientRect(), bt = document.querySelector('.vb-b').getBoundingClientRect(); return { lado: v.left > t.right - 4, dentro: bt.right <= innerWidth && document.documentElement.scrollWidth <= innerWidth, boton: Math.round(Math.min(bt.width, bt.height)) }; });
  ok(g.lado && g.dentro && g.boton >= 44, 'en ordenador va al lado del texto, nada se sale y el botón mide 44 px'); await p.close(); }
ok(!errs.length, 'sin errores ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
