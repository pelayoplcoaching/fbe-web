// Las 10 buenas noticias (noticias.py): estan las once paginas, con su fuente, su letra pequeña y sus cautelas; las graficas responden y nada se sale
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const md = fs.readdirSync(RAIZ + '/fuente/noticias').filter(f => f.endsWith('.md')).sort(), pags = md.map(f => 'noticia-' + f.slice(3, -3) + '.html');
const s = await servir(RAIZ, 8153), b = await chromium.launch(), U = 'http://localhost:8153/';
const c = await b.newContext({ viewport: { width: 360, height: 800 }, reducedMotion: 'reduce' }); await c.route(/umami|mlcdn|youtube/, x => x.abort());
const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); const T = {};
let pie = 0, gr = 0, bot = 0, malbot = 0, fuera = 0;
for (const [i, f] of pags.entries()) {
  await p.goto(U + f); T[i + 1] = await p.innerText('.no');
  const x = await p.evaluate(() => ({ h2: [...document.querySelectorAll('.no h2')].map(e => e.textContent), ev: document.querySelectorAll('.no .art-evid a[href^="http"], .no .art-evid ~ p a[href^="http"]').length, n: document.querySelectorAll('.no-nums a').length, cur: document.querySelector('.no-nums [aria-current]')?.textContent, sig: document.querySelector('.no-sig')?.getAttribute('href'), der: document.querySelector('.sigue .der').getAttribute('href'), fi: document.querySelectorAll('.no-ficha dt').length, w: document.documentElement.scrollWidth, ld: [...document.querySelectorAll('script[type="application/ld+json"]')].some(e => /"@type": "Article"/.test(e.textContent)) }));
  const sg = pags[(i + 1) % 10];
  if (x.h2.some(t => t.startsWith('La letra pequeña')) && x.h2.some(t => t.startsWith('La evidencia')) && x.ev && x.n === 10 && x.cur.startsWith(String(i + 1)) && x.sig === sg && x.der === sg && x.fi === 3 && x.w <= 360 && x.ld) pie++; else console.log('   ', f, JSON.stringify(x));
  for (const g of await p.locator('.no .gf').all()) { gr++; const B = g.locator('.gf-op button'), n = await B.count(); for (let k = 0; k < n; k++) { await B.nth(k).click(); bot++; const v = await g.locator('.no-pan:visible').evaluateAll(l => l.map(e => e.dataset.p)); if (v.join() !== String(k) || await B.nth(k).getAttribute('aria-pressed') !== 'true') malbot++;
      fuera += await g.evaluate(e => { const r = e.getBoundingClientRect(); return [...e.querySelectorAll('.no-pan:not([hidden]) *, .gf-b *, .no-dv *, .no-tres *')].filter(q => { const z = q.getBoundingClientRect(); return z.width && (z.right > r.right + 1 || z.left < r.left - 1); }).length; }); } if (!n) fuera += await g.evaluate(e => { const r = e.getBoundingClientRect(); return [...e.querySelectorAll('.gf-b *, .no-dv *, .no-i *, svg *, .no-tres li, .no-tres b')].filter(q => { const z = q.getBoundingClientRect(); return z.width && (z.right > r.right + 1 || z.left < r.left - 1); }).length; }); }
}
ok(pags.length === 10 && pie === 10, `diez noticias con ficha, letra pequeña, fuente, siguiente y las diez a mano (${pie})`);
ok(gr === 11 && bot === 10 && !malbot, `${gr} gráficas; ${bot} botones, y cada uno enseña lo suyo`); ok(!fuera, 'nada se sale de las gráficas a 360 px');
// las cautelas que no se pueden perder
const debe = { 1: [/no un ensayo/, /no de ti/], 2: [/adultos sanos/], 3: [/no una prueba de causa/, /No sustituye a moverte/], 4: [/no lo dejes por tu cuenta/, /024/, /112/, /[Cc]erteza es baja/], 5: [/No sustituye a la medicación/, /No te fíes del orden/], 6: [/Lilly/, /lo vigila tu médico/, /semaglutida/], 7: [/No hubo un grupo que no entrenara/, /no es una invitación/], 8: [/No se multiplican/, /no una prueba de causa/], 9: [/listón bajo/, /un poco menos que en 2020/], 10: [/No dice cuánto vas a vivir tú/, /casi empatados/] };
const falta = Object.entries(debe).flatMap(([n, l]) => l.filter(r => !r.test(T[n])).map(r => n + ' ' + r)); ok(!falta.length, 'ninguna pierde sus cautelas' + (falta.length ? ': ' + falta.join('; ') : ''));
// cifras contra la fuente
const dic = { 1: ['40.327', '4.895', '94.719'], 2: ['137 revisiones'], 3: ['147.374', '35.798', '13 %'], 4: ['73 ensayos'], 5: ['284 ensayos', '18.750', '387'], 6: ['3,6 kilos frente a 4,7', '91 %'], 7: ['101 kilos', '126', '234 de los 295'], 8: ['53.242', '2.034', '57 %'], 9: ['59,5 %', '66,2 %', '52,5 %', '54,8 %'], 10: ['84,05', '86,53', '81,47', '84,2', '15,4 %'] };
const nb = t => t.replace(/[\u00a0\u202f\u2009]/g, ' '), fc = Object.entries(dic).flatMap(([n, l]) => l.filter(x => !nb(T[n]).includes(x)).map(x => n + ' ' + x)); ok(!fc.length, 'las cifras son las de la fuente' + (fc.length ? ': falta ' + fc.join('; ') : ''));
await p.goto(U + 'buenas-noticias-2026.html'); const h = await p.evaluate(() => ({ a: [...document.querySelectorAll('.no-lista a')].map(e => e.getAttribute('href')), w: document.documentElement.scrollWidth, im: document.querySelectorAll('.no-lista img').length }));
ok(h.a.join() === pags.join() && h.im === 10 && h.w <= 360, 'la portada enlaza las diez, en orden y con su miniatura');
const sm = fs.readFileSync(RAIZ + '/sitemap.xml', 'utf8'), bu = JSON.parse(fs.readFileSync(RAIZ + '/buscar.json', 'utf8')).map(x => x.u), og = JSON.parse(fs.readFileSync(RAIZ + '/og/lista.json', 'utf8')).map(x => x.f);
ok([...pags, 'buenas-noticias-2026.html'].every(f => sm.includes('/' + f.replace(/\.html$/, '')) && bu.includes(f) && og.includes('og/' + f.replace('.html', '.jpg')) && fs.existsSync(`${RAIZ}/og/${f.replace('.html', '.jpg')}`)), 'en el mapa del sitio, en el buscador y con imagen para compartir');
ok(['aprende'].every(x => fs.readFileSync(`${RAIZ}/${x}.html`, 'utf8').includes('href="buenas-noticias-2026.html"')) && ['video-lo-que-importa-en-fuerza', 'video-tension-alta-y-pesas', 'boletin-anti-miostatina-y-fuerza', 'boletin-la-fuerza-de-tus-padres', 'video-once-minutos-mas-de-sueno'].every(x => /href="noticia-/.test(fs.readFileSync(`${RAIZ}/${x}.html`, 'utf8'))), 'se llega desde Aprende y desde cinco artículos');
ok(!errs.length, 'sin errores de JavaScript' + (errs.length ? ': ' + errs[0] : ''));
console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
