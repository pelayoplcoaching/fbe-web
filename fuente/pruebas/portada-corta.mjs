// Portada corta y «La app por dentro» (portada_corta.py, 22/12/2026): los siete bloques están enteros en la página nueva y no en la portada,
// la portada lleva a ella, está en el mapa del sitio y en el buscador, ninguna captura se queda sin imagen y el guion de la portada funciona en las dos.
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8'), ini = lee('index.html'), app = lee('la-app-por-dentro.html');
const h2 = h => [...h.slice(h.indexOf('<main'), h.lastIndexOf('</main>')).matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g)].map(m => m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
const FUERA = ['Hecha para que lo cumplas', 'Los detalles que hacen que sigas', 'Y todavía hay más', 'Del recetario, a tu día', 'No solo te digo qué hacer. Te explico por qué.', 'No es lo mismo que una app cualquiera', 'Qué puedes esperar'];
const ti = h2(ini), ta = h2(app);
ok(FUERA.every(t => ta.includes(t)) && FUERA.every(t => !ti.includes(t)), 'los siete bloques están en «La app por dentro» y no en la portada');
ok(JSON.stringify(ta.slice(0, 7)) === JSON.stringify(FUERA) && ta[7] === '¿Hablamos?', 'en su orden, y con el cierre «¿Hablamos?»');
ok(['Una semana con la app', 'Pruébalo aquí mismo', 'Y al otro lado, alguien mirando', 'Basada en evidencia, de verdad', 'Cómo empezamos', 'Pelayo Fernández Cidón', '¿Encaja contigo?', 'Dudas habituales', '¿Hablamos?'].every(t => ti.includes(t)), 'la portada conserva el resto de sus bloques');
ok(/<a class="mas-app-a" href="la-app-por-dentro\.html">/.test(ini), 'la portada lleva a la página nueva');
ok(lee('sitemap.xml').includes('/la-app-por-dentro.html</loc>') && JSON.parse(lee('buscar.json')).some(x => x.u === 'la-app-por-dentro.html'), 'está en el mapa del sitio y en el buscador');
const huerf = h => { const k = new Set([...h.matchAll(/<img[^>]*data-k="(\d+)"/g)].map(m => m[1])); return [...h.matchAll(/<img[^>]*data-de="(\d+)"/g)].map(m => m[1]).filter(n => !k.has(n)); };
ok(!huerf(ini).length && !huerf(app).length, 'ninguna captura repetida se queda sin su original');
ok(/<link rel="canonical" href="[^"]*\/la-app-por-dentro\.html">/.test(app) && !app.includes('application/ld+json') && (app.match(/<h1/g) || []).length === 1 && app.includes('<a class="salto" href="#contenido">'), 'página nueva: dirección propia, un solo título y salto al contenido');
const faltan = h => [...new Set([...h.matchAll(/href="#([\w-]+)"/g)].map(m => m[1]))].filter(i => !h.includes(`id="${i}"`));
ok(!faltan(ini).length && !faltan(app).length, 'ningún enlace interno apunta a un bloque que ya no está ' + faltan(ini).concat(faltan(app)).join(' '));
const s = await servir(RAIZ, 4287); const b = await chromium.launch(); const errs = [];
for (const [f, filas] of [['index.html', 2], ['la-app-por-dentro.html', 1]]) {
  const p = await b.newPage({ viewport: { width: 390, height: 844 } }); p.on('pageerror', e => errs.push(f + ': ' + e.message)); await p.route(/umami|youtube|ytimg|mailerlite|mlcdn/, r => r.abort());
  await p.goto(`http://localhost:4287/${f}`); await p.waitForTimeout(700); const alto = await p.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y < alto; y += 900) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(60); }
  ok(await p.evaluate(n => document.querySelectorAll('[role=region][tabindex="0"]').length === n, filas), `${f}: ${filas} fila(s) que se deslizan, con foco de teclado`);
  ok(await p.evaluate(() => !!document.querySelector('.busca-b') && [...document.querySelectorAll('main img[data-de]')].every(i => !i.src.startsWith('data:'))), `${f}: el guion funciona y las capturas repetidas tienen imagen`);
  await p.close(); }
ok(!errs.length, 'sin errores ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
