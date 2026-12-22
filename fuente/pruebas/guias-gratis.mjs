// Guías gratuitas, todas juntas (guias_gratis.py): cada una con su portada y su página, sin adelantar las de vídeos sin publicar, y enlazada
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8'), e = f => fs.existsSync(`${RAIZ}/${f}`), h = lee('guias-gratis.html');
const L = [...h.matchAll(/<li><a href="(guia-[^"]+)"><img src="([^"]+)"/g)].map(m => [m[1], m[2]]), G = Object.keys(JSON.parse(lee('fuente/guias-pdf/guias.json'))).filter(k => k[0] !== '_');
ok(L.length >= G.length + 4 && new Set(L.map(x => x[0])).size === L.length, `${L.length} guías, sin repetir`);
ok(L.every(([u, i]) => e(u.endsWith('/') ? u + 'index.html' : u) && e(i)), 'cada una lleva a su página y tiene portada');
const V = new Set(JSON.parse(lee('fuente/videos.json')).map(v => v.id)), X = JSON.parse(lee('fuente/videos-extra.json')), ya = new Set(Object.entries(X).filter(([k]) => V.has(k)).map(([, v]) => String(v.g || '').replace('https://fuerzabasadaenevidencia.com/', '')));
ok(L.every(([u]) => ya.has(u)), 'solo las de vídeos ya publicados'); ok([...ya].filter(g => /^guia-/.test(g)).every(g => L.some(([u]) => u === g)), 'no falta ninguna de un vídeo publicado');
ok(h.includes(`${L.length} guías en PDF`), 'el número del título es el de verdad');
const sm = lee('sitemap.xml'); ok(sm.includes('guias-gratis.html') && !L.some(([u]) => sm.includes('/' + u + '<')), 'la página, en el sitemap; las de cada guía, no');
ok(['index.html', 'guias.html', 'aprende.html', 'guia-semaforo-de-la-rodilla.html'].every(f => lee(f).includes('href="guias-gratis.html"')), 'enlazada desde el pie, Guías, Aprende y cada guía');
const s = await servir(RAIZ, 8171), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 800 }, reducedMotion: 'reduce' })).newPage(), errs = []; p.on('pageerror', x => errs.push(x.message));
await p.goto('http://localhost:8171/guias-gratis.html'); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no se sale en móvil');
await p.locator('.pr-i a').nth(2).click(); await p.waitForTimeout(300); ok(await p.evaluate(() => { const y = document.getElementById('comer').getBoundingClientRect().top; return y > -5 && y < 300; }), 'los temas saltan a su sitio');
await p.locator('a[href="guia-creatina-doce-respuestas.html"]').first().click(); await p.waitForLoadState(); ok(/guia-creatina/.test(p.url()) && await p.locator('#gw-m').count() === 1, 'al tocar una se abre su formulario');
ok(!errs.length, 'sin errores ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
