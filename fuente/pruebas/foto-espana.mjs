// «Radiografía de la fuerza en España» (foto_espana.py): las cifras de la pagina son las de ext/esde-fuerza.json, las graficas responden y nada promete mas de lo que dice la encuesta
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const D = JSON.parse(fs.readFileSync(RAIZ + '/fuente/ext/esde-fuerza.json', 'utf8')), r = x => Math.floor(x + .5), A = D.edad;
const s = await servir(RAIZ, 8152), b = await chromium.launch(), U = 'http://localhost:8152/fuerza-espana.html';
const c = await b.newContext({ viewport: { width: 360, height: 800 }, reducedMotion: 'reduce', permissions: ['clipboard-read', 'clipboard-write'] }); await c.route(/umami|mlcdn|youtube/, x => x.abort());
const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(U);
for (const [k, g] of Object.entries(A)) for (const [e, v] of Object.entries(g)) if (Math.abs(v.reduce((a, x) => a + x, 0) - 100) > .03) ok(false, `datos: ${k} ${e} no suma 100`);
const pon = async (sx, ed) => { await p.click(`#graf-foto [data-op="s"] [data-v="${sx}"]`); await p.click(`#graf-foto [data-op="e"] [data-v="${ed}"]`); };
let bien = 0, n = 0;
for (const sx of ['t', 'm', 'h']) for (const ed of ['total', '15', '25', '45', '65']) {
  await pon(sx, ed); n++; const x = await p.evaluate(() => { const f = document.getElementById('graf-foto'), k = [0, 1, 2, 3].map(q => f.querySelectorAll(`.fe-cien use[data-k="${q}"]`).length); return { k, l: [...f.querySelectorAll('.fe-ley b')].map(e => +e.textContent), t: f.querySelector('.gf-r').textContent }; });
  if (x.k.join() === x.l.join() && x.k.reduce((a, y) => a + y, 0) === 100 && x.k[0] === r(A[sx][ed][0]) && x.t.startsWith(`${x.k[0]} de cada 100`)) bien++;
}
ok(bien === n, `cien personas: los ${n} grupos pintan cien y coinciden con el INE`);
await pon('m', '65'); ok(/^71 de cada 100 mujeres de 65 años o más no hacen fuerza ningún día$/.test(await p.innerText('#graf-foto .gf-r')), 'dice de qué grupo habla');
const mapa = await p.locator('.fe-c').evaluateAll(l => l.map(e => [e.dataset.n, +e.dataset.p, +e.querySelector('.fe-cn').textContent, e.dataset.t, +e.dataset.a, +e.dataset.b, (e.querySelector('path.fe-z') || {}).outerHTML || e.dataset.n]));
ok(mapa.length === 19 && D.ccaa.every(x => mapa.some(m => m[0] === x[1] && m[1] === r(x[4]) && m[2] === r(x[4]) && m[4] < m[1] && m[5] > m[1])) && new Set(mapa.map(m => m[6])).size === 19, 'mapa: las 19, cada una con su contorno, su cifra y su margen');
ok(mapa.every(m => m[3] === 'igu' ? m[4] <= 56 && m[5] >= 55 : m[3] === 'men' ? m[5] <= 55 : m[4] >= 55), 'solo se marca mejor o peor lo que se sale del margen');
await p.locator('.fe-c[data-n="Asturias"]').focus(); await p.keyboard.press('Enter'); ok(await p.evaluate(() => document.querySelector('.fe-sel').getAttribute('d') === document.querySelector('.fe-c[data-n="Asturias"] path').getAttribute('d')) && /Asturias: 61.*entre 56 y 66\. Mujeres, 64; hombres, 58/s.test(await p.innerText('.fe-det')) && await p.locator('.fe-c[aria-pressed="true"]').count() === 1, 'mapa: con el teclado también se elige');
const g = await p.locator('.fe .gf').evaluateAll(l => l.map(f => { const q = f.getBoundingClientRect(); return { i: f.id, f: !!f.querySelector('.gf-pie a[href^="https://www.ine.es/jaxi/Tabla.htm"]'), n: f.querySelectorAll('tbody tr').length, d: q.left >= 0 && q.right <= innerWidth, x: [...f.querySelectorAll('*')].filter(e => { const z = e.getBoundingClientRect(); return z.width && !e.closest('details') && (z.right > q.right + 1 || z.left < q.left - 1); }).length }; }));
ok(g.length === 7 && g.every(x => x.f && x.n > 2 && x.d && !x.x), 'siete gráficas, con su tabla del INE y dentro de la pantalla');
const t = await p.innerText('.fe');
ok(t.includes(`${r(A.t.total[0])} de cada 100 personas no entrenan la fuerza ni un solo día`) && t.includes(`entre ${r(A.t.total[2] + A.t.total[3] + A.t.total[4])} y ${r(100 - A.t.total[0])} de cada 100`) && t.includes(`En 2023 eran ${r(D.edad2023.total)}`) && t.includes('12,7'), 'las cifras del texto salen de los datos');
ok(/Una cifra no demuestra la otra/.test(t) && /No es una clasificación/.test(t) && /La encuesta no dice por qué/.test(t) && /Parte del salto puede venir de ahí/.test(t) && /Nadie lo ha medido/.test(t), 'no pierde ninguna de las cinco cautelas');
await p.click('#fe-co'); const co = await p.evaluate(() => navigator.clipboard.readText()); ok(co.split('\n').length === 7 && /INE y Ministerio de Sanidad/.test(co) && /fuerza-espana$/.test(co), 'copiar las cifras: seis frases y la fuente');
const csv = fs.readFileSync(RAIZ + '/prensa/fuerza-espana-2025.csv', 'utf8'); ok(csv.charCodeAt(0) === 0xFEFF && csv.includes('2025;15 años o más;Ambos;55,40;15,57;16,88;7,40;4,76;') && csv.includes('2025;Asturias;Ambos;60,99') && csv.split('\r\n').filter(l => /^20\d\d;/.test(l)).every(l => l.split(';').length === 9), 'los datos en CSV abren en columnas');
ok(fs.existsSync(RAIZ + '/prensa/fuerza-espana-2025.png') && fs.existsSync(RAIZ + '/prensa/fuerza-espana-2025-mapa.png') && await p.locator('.fe-des a[download]').count() === 3, 'la imagen y los datos se descargan');
ok(['prensa', 'tema-envejecer', 'fuerza-45', 'boletin-fuerza-por-edad', 'boletin-la-fuerza-de-tus-padres'].every(x => fs.readFileSync(`${RAIZ}/${x}.html`, 'utf8').includes('href="fuerza-espana.html"')) && fs.readFileSync(RAIZ + '/sitemap.xml', 'utf8').includes('/fuerza-espana.html'), 'se llega desde cinco páginas y está en el mapa del sitio');
const mi = await p.locator('.fe-ic, .fe-gi').evaluateAll(async l => { const o = []; for (const e of l) { e.loading = 'eager'; await e.decode().catch(() => 0); o.push([e.naturalWidth > 0, Math.abs(e.getBoundingClientRect().width - e.getBoundingClientRect().height) < 1]); } return o; });
ok(mi.length === 17 && mi.every(x => x[0] && x[1]), `las ${mi.length} miniaturas cargan y salen cuadradas`);
ok(!errs.length, 'sin errores de JavaScript' + (errs.length ? ': ' + errs[0] : ''));
console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
