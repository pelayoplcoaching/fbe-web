// Once añadidos pequeños de las 150 mejoras (22/12/2026, noche): fila de medios (67), botones cómodos en móvil (93), avisos con el mismo formato (100),
// mapa de la evidencia en móvil (110), enlaces que salen y PDF (138), gracias con su foto (146) y la hoja interna de piezas (10).
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8');
// 67. La fila de medios sale de la lista de «En los medios»: cada nombre tiene que estar en esa página
const medios = lee('medios.html'), fila = h => (h.match(/<a class="en-medios" href="medios\.html">([\s\S]*?)<\/a>/) || [])[1] || '';
for (const f of ['index.html', 'prensa.html']) { const n = [...fila(lee(f)).matchAll(/<b>([^<]+)<\/b>/g)].map(m => m[1]); ok(n.length >= 2 && n.every(x => medios.includes(x)), `${f}: fila de medios con ${n.length} nombres, todos en «En los medios»`); }
ok(!/<img|<svg/.test(fila(lee('index.html'))), 'la fila de medios va sin logotipos');
// 100. Avisos de seguridad con el formato común
for (const [f, t] of [['semaforo-dolor.html', 'No sirve para golpes'], ['suplementos.html', 'Si tomas medicación o tienes una enfermedad'], ['calorias.html', 'Si tienes o has tenido un trastorno']]) ok(lee(f).includes(`<p class="tool-aviso">${t}`), `${f}: su aviso usa el formato común`);
// 146. Gracias de Pedir plaza: su foto y los tres pasos
const gr = lee('gracias-plaza.html'); ok(/<p class="gr-yo"><img class="gr-foto" src="img\/foto-pelayo\.webp"/.test(gr) && (gr.match(/<li/g) || []).length >= 3, 'gracias de Pedir plaza: su foto junto a los tres pasos');
// 10. Hoja de piezas: existe, no se indexa y nadie la enlaza
const pz = lee('piezas.html'); ok(pz.includes('<meta name="robots" content="noindex">'), 'piezas.html lleva noindex');
ok(!lee('sitemap.xml').includes('piezas.html') && !lee('buscar.json').includes('piezas.html') && !lee('llms.txt').includes('piezas.html') && !lee('sw.js').includes('piezas.html'), 'piezas.html no está en el mapa del sitio, el buscador, llms.txt ni la copia sin conexión');
ok(!fs.readdirSync(RAIZ).filter(f => f.endsWith('.html') && f !== 'piezas.html').some(f => /href="(\.\/)?piezas\.html/.test(lee(f))), 'ninguna página enlaza a piezas.html');
const s = await servir(RAIZ, 4288); const b = await chromium.launch(); const errs = [];
const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' }); const p = await c.newPage(); p.on('pageerror', e => errs.push(e.message)); await p.route(/umami|youtube|ytimg|mailerlite|mlcdn/, r => r.abort());
// 110. Mapa en móvil
await p.goto('http://localhost:4288/mapa-evidencia.html'); await p.waitForTimeout(600);
ok(await p.evaluate(() => Math.min(...[...document.querySelectorAll('.me-mapa button.me-b')].map(e => e.getBoundingClientRect().width)) >= 35.5), 'mapa: ningún punto mide menos de 36 px en móvil');
ok(await p.evaluate(() => document.querySelector('.me-fija').hidden), 'mapa: arriba del todo, la barra de filtros no sale');
await p.evaluate(() => { const g = document.querySelector('.me-g'); scrollTo(0, g.getBoundingClientRect().top + scrollY + 600); }); await p.waitForTimeout(600);
ok(await p.evaluate(() => { const f = document.querySelector('.me-fija'), g = f.getBoundingClientRect(); return !f.hidden && getComputedStyle(f).position === 'fixed' && g.top >= 0 && g.top < 70 && g.height < 70 && document.documentElement.scrollWidth <= innerWidth; }), 'mapa: al bajar, los filtros se quedan arriba en una fila y no ensanchan la página');
await p.locator('.me-fija button').nth(2).click(); await p.waitForTimeout(400);
ok(await p.evaluate(() => { const a = document.querySelector('#me-f button[aria-pressed="true"]'), q = document.querySelector('.me-fija button[aria-pressed="true"]'); return !!a && !!q && a.dataset.k === q.dataset.k && a.dataset.k === document.querySelectorAll('#me-f button')[2].dataset.k; }), 'mapa: filtrar desde la barra cambia el filtro de verdad y los dos quedan iguales');
await p.evaluate(() => scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(600); ok(await p.evaluate(() => document.querySelector('.me-fija').hidden), 'mapa: al llegar al pie, la barra se quita');
// 93. Botones de las herramientas: 44 px en móvil
const chicos = [];
for (const f of ['calorias', 'paron', 'volumen-semanal', 'cafeina', 'suplementos', 'temporizador', 'semaforo-dolor', 'sppb', 'cintura-altura']) { await p.goto(`http://localhost:4288/${f}.html`); await p.waitForTimeout(250);
  chicos.push(...await p.evaluate(f => [...document.querySelectorAll('.tool button, .tool a.enl-b, .tool label.caf-check, .sem-nav > button')].filter(e => !e.closest('[hidden]')).map(e => [e, e.getBoundingClientRect()]).filter(([e, g]) => g.width && g.height && g.height < 43.5).map(([e, g]) => f + ' ' + String(e.className).split(' ')[0] + ' ' + Math.round(g.height)), f)); }
ok(!chicos.length, 'herramientas en móvil: ningún botón por debajo de 44 px ' + [...new Set(chicos)].slice(0, 6).join(', '));
// 138. Enlaces que salen de la web y PDF, marcados
await p.goto('http://localhost:4288/piezas.html'); await p.waitForTimeout(300);
ok(await p.evaluate(() => { const a = [...document.querySelectorAll('.pz-letra p a')], m = e => getComputedStyle(e, '::after').content; return a.length === 3 && m(a[0]) === 'none' && /\u2197/.test(m(a[1])) && /PDF/.test(m(a[2])); }), 'enlaces de texto: el de la web sin marca, el que sale con flecha y el PDF con su etiqueta');
ok(await p.evaluate(() => document.querySelectorAll('.pz-res .tool-res').length === 3 && !!document.querySelector('.tool-res.res-espera') && !!document.querySelector('main figure.gf table')), 'piezas.html: enseña el panel vacío, los tres estados y una gráfica con su tabla');
ok(!errs.length, 'sin errores ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
