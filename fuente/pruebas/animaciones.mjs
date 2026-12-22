// Animaciones: el dibujo sale igual para el mismo instante, el reproductor arranca, para y termina, y solo una a la vez
import { chromium, servir, RAIZ } from './comun.mjs';
import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const s = await servir(RAIZ, 8154), b = await chromium.launch(), U = 'http://localhost:8154/';
const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }), p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(U + 'animaciones.html'); const n = await p.locator('.anim').count(); ok(n === 8, 'ocho animaciones en su página');
ok((await p.$$eval('.an-f a[href^="https://doi.org/"]', l => l.length)) === n && (await p.$$eval('.an-f a:not([href^="http"])', l => l.map(a => a.getAttribute('href')))).every(f => fs.existsSync(`${RAIZ}/${f}`)), 'cada una con su estudio y su página');
ok(await p.$$eval('.anim details p', l => l.every(x => x.textContent.length > 120)), 'cada una, también en texto');
await p.locator('#anim-silla').scrollIntoViewIfNeeded(); await p.waitForSelector('#anim-silla.lista'); 
const m = i => p.evaluate(i => { const c = document.querySelector(`#${i} canvas`); return c.toDataURL().length + ':' + c.toDataURL().slice(-60) }, i), q0 = await m('anim-silla');
ok(q0.length > 10, 'la portada se pinta al acercarse'); await p.locator('#anim-silla .an-b').click(); await p.waitForTimeout(900);
ok(await p.locator('#anim-silla.va').count() === 1 && await m('anim-silla') !== q0, 'al pulsar, se mueve'); ok(/Parar/.test(await p.locator('#anim-silla .an-b').textContent()), 'el botón dice lo que hace');
await p.locator('#anim-musculo').scrollIntoViewIfNeeded(); await p.waitForTimeout(300); await p.locator('#anim-musculo .an-b').click(); await p.waitForTimeout(400);
ok(await p.locator('.anim.va').count() === 1 && await p.locator('#anim-musculo.va').count() === 1, 'solo una en marcha a la vez'); await p.locator('#anim-musculo .an-b').click(); ok(await p.locator('.anim.va').count() === 0, 'se puede parar');
const det = await p.evaluate(() => { const c = document.createElement('canvas'), x = c.getContext('2d'), r = {}; for (const [w, h] of [[270, 480], [480, 270]]) { c.width = w; c.height = h; for (const k in FBEanim.E) { const e = FBEanim.E[k]; for (let t = 0; t <= e.d; t += 1.5) { FBEanim.dibuja(x, k, t, w, h) } FBEanim.dibuja(x, k, 7, w, h); const a = c.toDataURL(); FBEanim.dibuja(x, k, 3, w, h); FBEanim.dibuja(x, k, 7, w, h); r[k + w] = a === c.toDataURL() } } return r });
ok(Object.values(det).every(Boolean) && Object.keys(det).length === 16, 'las ocho, en vertical y horizontal, dan siempre el mismo dibujo');
await p.goto(U + 'boletin-la-fuerza-de-tus-padres.html'); ok(await p.locator('#anim-silla').count() === 1, 'la de la silla, dentro de su artículo');
ok(!errs.length, 'sin errores de JavaScript ' + errs.join(' | ')); console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
