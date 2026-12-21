// Mapa de la evidencia (21/12/2026): una burbuja y una ficha por estudio, la ficha se abre al pulsar, filtro por tipo y enlace directo.
import { chromium, servir, RAIZ } from './comun.mjs';
import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const N = fs.readFileSync(RAIZ + '/fuente/mapa.txt', 'utf8').split('\n').filter(l => l.trim() && !l.startsWith('#')).length;
const s = await servir(RAIZ, 8142), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' })).newPage();
const errs = []; p.on('pageerror', e => errs.push(e.message)); const U = 'http://localhost:8142/mapa-evidencia.html';
await p.goto(U); await p.waitForTimeout(300);
const n = q => p.locator(q).count();
ok(await n('button.me-b') === N && await n('.me-f') === N, `${N} estudios, con su burbuja y su ficha`);
ok(await p.evaluate(() => [...document.querySelectorAll('.me-f')].every(f => f.querySelector('.me-u a[href^="https://doi.org/"],.me-u a[href^="https://pubmed"]') && f.querySelector('.me-r').textContent && f.querySelector('.me-o').textContent.length > 8)), 'cada ficha: resultado, letra pequeña y enlace al estudio');
ok(await p.evaluate(() => [...document.querySelectorAll('button.me-b')].every(x => x.getBoundingClientRect().width >= 24)), 'las burbujas se pueden pulsar con el dedo (24 px o más)');
await p.locator('button.me-b').nth(2).click(); ok(await n('.me-aqui') === 1 && await p.getAttribute('button.me-b >> nth=2', 'aria-expanded') === 'true', 'al pulsar, la ficha se abre debajo');
await p.locator('button.me-b').nth(2).click(); ok(await n('.me-aqui') === 0, 'y se cierra al volver a pulsar');
await p.click('#me-f button[data-k="ensayo"]'); ok(await p.evaluate(() => [...document.querySelectorAll('.me-l .me-f:not([hidden])')].every(f => f.dataset.k === 'ensayo') && document.querySelectorAll('.me-b.me-no').length > 0), 'el filtro por tipo deja solo esos');
const id = await p.getAttribute('button.me-b >> nth=5', 'data-e'); await p.goto(U + '?x=1#' + id); await p.waitForTimeout(300); ok(await n('.me-aqui') === 1, 'el enlace directo a un estudio lo abre');
ok(!errs.length, 'sin errores de guion ' + errs.join(' | '));
await b.close(); s.close(); console.log(mal ? `${mal} fallos` : 'todo correcto'); process.exit(mal ? 1 : 0);
