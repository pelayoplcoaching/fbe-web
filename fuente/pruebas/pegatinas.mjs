// «Pegatinas del lobo» (pegatinas.py): estan las 200 en sus dos tamanos y con la medida de WhatsApp, se filtran, se buscan, se guardan (PNG o zip) y se comparten en webp
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs'; import path from 'path'; import os from 'os'; import { execFileSync } from 'child_process';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const C = JSON.parse(fs.readFileSync(`${RAIZ}/fuente/pegatinas/catalogo.json`, 'utf8')), P = C.pegatinas;
ok(P.length === 200 && new Set(P.map(x => x[0])).size === 200 && P.every(x => ['', 'm/'].every(d => fs.existsSync(`${RAIZ}/pegatinas-lobo/${d}lobo-${x[0]}.webp`))), 'las 200, en grande y en pequeño');
const lado = f => { const b = fs.readFileSync(f); return b.toString('latin1', 12, 16) === 'VP8X' ? [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)] : [0, 0]; };
ok(P.every(x => { const f = `${RAIZ}/pegatinas-lobo/lobo-${x[0]}.webp`, [w, h] = lado(f); return w === 512 && h === 512 && fs.statSync(f).size < 1e5; }), 'todas de 512 × 512 y de menos de 100 KB, como pide WhatsApp');
ok(C.grupos.every(([g]) => { const n = P.filter(x => x[2] === g).length; return n >= 3 && n <= 30; }), 'cada grupo cabe en un paquete de WhatsApp (de 3 a 30)');
const s = await servir(RAIZ, 8161), b = await chromium.launch(), errs = [];
async function abre({ fecha = '2027-02-10T10:00:00+01:00', movil = false, comparte = false, ios = false } = {}) {
  const ctx = await b.newContext({ viewport: { width: movil ? 390 : 1200, height: 844 }, isMobile: movil, hasTouch: movil, reducedMotion: 'reduce', acceptDownloads: true, ...(ios ? { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X)' } : {}) });
  await ctx.addInitScript(([t, c]) => { const f = Date.parse(t), O = Date; window.Date = class extends O { constructor(...a) { a.length ? super(...a) : super(f); } static now() { return f; } }; if (c) { navigator.canShare = () => true; navigator.share = o => { window.__s = (o.files || []).map(x => [x.name, x.type, x.size]); return Promise.resolve(); }; } else { navigator.canShare = undefined; } }, [fecha, comparte]);
  await ctx.route(/umami|mlcdn|mailerlite|ytimg|youtube/, r => r.abort()); const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); await p.goto('http://localhost:8161/pegatinas.html'); await p.waitForTimeout(300); return p;
}
const ven = p => p.$$eval('.pgt-l li:not([hidden]) img', l => l.map(x => x.alt)), B = '.pgt-l li:not([hidden]) .pgt-b';
let p = await abre(); ok((await ven(p)).length === 20 && (await p.$eval('.pgt-g [aria-pressed=true]', x => x.textContent)) === 'Reacciones' && await p.isHidden('#pgt-barra') && await p.isHidden('#pgt-manda'), 'empieza por Reacciones, sin barra; en el ordenador no sale «Compartir»');
await p.click('.pgt-g [data-g=todas]'); ok((await ven(p)).length === 200, '«Todas» enseña las 200');
await p.fill('#pgt-q', 'ESPAÑA'); ok(await p.isVisible('#pgt-nada'), 'si no hay ninguna, lo dice'); await p.fill('#pgt-q', 'dia de'); ok((await ven(p)).includes('Día de pierna'), 'busca sin mirar las tildes'); await p.fill('#pgt-q', '💪'); ok((await ven(p)).includes('¡Vamos!'), 'busca también por emoji');
await p.click('.pgt-g [data-g=humor]'); await p.locator(B).nth(0).click(); let [d] = await Promise.all([p.waitForEvent('download'), p.click('#pgt-guarda')]); let f = path.join(os.tmpdir(), 'pgt.png'); await d.saveAs(f);
ok(d.suggestedFilename() === 'lobo-pierna-siempre.png' && fs.readFileSync(f).toString('latin1', 1, 4) === 'PNG' && fs.readFileSync(f).readUInt32BE(16) === 512, 'una: baja un PNG de 512 con su nombre');
await p.click('#pgt-todo'); [d] = await Promise.all([p.waitForEvent('download'), p.click('#pgt-guarda')]); f = path.join(os.tmpdir(), 'pgt.zip'); await d.saveAs(f);
const z = execFileSync('python3', ['-I', '-c', 'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);print(z.testzip(),len(z.namelist()),z.namelist()[1])', f]).toString().trim();
ok(d.suggestedFilename() === 'pegatinas-del-lobo.zip' && z === 'None 10 lobo-te-queda-mucho.png', 'el grupo entero: un zip correcto con las diez (' + z + ')');
await p.click('.pgt-g [data-g=coach]'); await p.click('#pgt-todo'); await p.click('.pgt-g [data-g=humor]'); await p.locator(B).nth(1).click(); ok((await p.textContent('#pgt-cu')) === '30 elegidas' && /30 de una vez/.test(await p.textContent('#pgt-di')), 'como mucho treinta de una vez');
await p.click('#pgt-quita'); ok(await p.isHidden('#pgt-barra'), '«Quitar» las suelta todas'); await p.context().close();
p = await abre({ movil: true, comparte: true, ios: true }); await p.locator(B).nth(0).click(); await p.locator(B).nth(1).click(); await p.waitForTimeout(300); await p.click('#pgt-manda'); await p.waitForTimeout(300); let q = await p.evaluate(() => window.__s);
ok(q.length === 2 && q.every(x => x[1] === 'image/webp' && x[2] > 1000), 'en el móvil, «Compartir» manda las pegatinas en webp'); await p.click('#pgt-guarda'); await p.waitForTimeout(300); q = await p.evaluate(() => window.__s); ok(q.length === 2 && q.every(x => x[1] === 'image/png'), 'en el iPhone, «Guardar» abre el menú con las fotos en PNG');
const c = await p.evaluate(() => { const a = document.getElementById('pgt-barra').getBoundingClientRect(), t = document.querySelector('.tabs').getBoundingClientRect(); return a.bottom <= t.top + 1; }); ok(c, 'la barra no tapa las pestañas de abajo'); await p.context().close();
p = await abre({ fecha: '2026-12-31T20:00:00+01:00' }); ok((await ven(p)).includes('¡Feliz año!'), 'del 20/12 al 6/1 empieza por las fechas'); await p.context().close();
ok(errs.length === 0, 'sin errores de guion ' + errs.join(' | ')); await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
