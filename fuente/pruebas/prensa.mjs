// Para la prensa: textos que se copian, archivos que existen y pagina enlazada
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const s = await servir(RAIZ, 8147), b = await chromium.launch(), U = 'http://localhost:8147/';
const ctx = await b.newContext({ viewport: { width: 390, height: 800 }, reducedMotion: 'reduce', permissions: ['clipboard-read', 'clipboard-write'] }), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(U + 'prensa.html');
const t = (await p.locator('.prn-b p').allInnerTexts()); ok(t.length === 3 && t[0].length < 110 && t[2].length < 700, 'tres presentaciones, de corta a larga');
await p.locator('.prn-c').nth(1).click(); await p.waitForTimeout(100); ok(await p.evaluate(() => navigator.clipboard.readText()) === t[1] && await p.locator('.prn-c span').nth(1).innerText().then(x => /copiado/i.test(x)), 'el botón copia ese texto y lo dice');
const d = await p.$$eval('.prn-d a', l => l.map(a => a.getAttribute('href'))); ok(d.length === 4 && d.every(f => fs.existsSync(`${RAIZ}/${f}`) && fs.statSync(`${RAIZ}/${f}`).size > 50000), 'foto y tres logotipos para descargar');
ok((await p.$$eval('.prn-t a', l => l.map(a => a.getAttribute('href')))).every(f => fs.existsSync(`${RAIZ}/${f}`)), 'cada tema lleva a un artículo que existe');
ok(!/gmail\.com|NIF|DNI/.test(await p.content()), 'sin el Gmail personal ni documentos');
await p.goto(U + 'medios.html'); ok(await p.locator('main a[href="prensa.html"]').count() >= 1, 'enlazada desde En los medios'); ok(fs.readFileSync(`${RAIZ}/sitemap.xml`, 'utf8').includes('/prensa.html'), 'en el sitemap'); ok(!errs.length, 'sin errores de JavaScript');
console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
