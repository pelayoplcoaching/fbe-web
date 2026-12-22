// Página en inglés: idioma, sin textos en español de la cabecera, cronómetro de la silla, enlaces y hreflang
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const s = await servir(RAIZ, 8151), b = await chromium.launch(), U = 'http://localhost:8151/';
const p = await (await b.newContext({ viewport: { width: 390, height: 800 }, reducedMotion: 'reduce' })).newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(U + 'english.html'); const h = fs.readFileSync(`${RAIZ}/english.html`, 'utf8');
ok(await p.getAttribute('html', 'lang') === 'en' && /hreflang="es"/.test(h) && fs.readFileSync(`${RAIZ}/index.html`, 'utf8').includes('hreflang="en"'), 'idioma y hreflang en las dos direcciones');
const t = await p.locator('body').innerText(); ok(!/\b(Inicio|Herramientas|Pedir plaza|Volver arriba|Compartir)\b/.test(t), 'sin restos de la interfaz en español');
ok(!/gmail\.com|esencial/i.test(h), 'sin el Gmail personal ni Esencial');
await p.clock.install(); await p.goto(U + 'english.html'); await p.click('#en-b'); await p.clock.runFor(16200); await p.click('#en-b'); ok(/Above 15 seconds/.test(await p.innerText('#en-r')), 'más de 15 s: señal de fuerza baja');
await p.click('#en-b'); await p.clock.runFor(9000); await p.click('#en-b'); ok(/Below both lines/.test(await p.innerText('#en-r')), 'menos de 12 s: por debajo de las dos');
ok(fs.readFileSync(`${RAIZ}/sitemap.xml`, 'utf8').includes('english.html') && fs.readFileSync(`${RAIZ}/dudas.html`, 'utf8').includes('href="english.html"'), 'en el sitemap y en el pie');
ok(!errs.length, 'sin errores ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
