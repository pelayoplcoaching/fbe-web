// Graficas de los estudios dentro de los articulos (graficas.py): salen, responden, llevan fuente y tabla, y no chocan con clases globales
import { chromium, servir, RAIZ } from './comun.mjs';
let mal = 0; const ok = (c, t) => { console.log((c ? '✔ ' : '✘ ') + t); if (!c) mal++; };
const s = await servir(RAIZ, 8146), b = await chromium.launch(), U = 'http://localhost:8146/';
const P = { edad45: 'fuerza-45', tension: 'video-tension-alta-y-pesas', proteina: 'boletin-cuanta-proteina-necesitas', comer: 'boletin-diez-minutos-despues-de-comer', cama: 'video-salir-andando-del-hospital', agarre: 'boletin-fuerza-de-prension', pulso: 'video-220-menos-tu-edad', forma: 'video-cinco-numeros-de-longevidad', miostatina: 'boletin-anti-miostatina-y-fuerza', alcohol: 'boletin-alcohol-la-copita-no-es-medicina', series: 'boletin-solo-dos-dias-de-gimnasio', pasos: 'boletin-10000-pasos-no-hacen-falta' };
const ctx = await b.newContext({ viewport: { width: 360, height: 800 }, reducedMotion: 'reduce' }); await ctx.route(/ytimg|youtube|umami/, r => r.abort());
const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
const G = '#contenido .gf', r = () => p.locator(G + ' .gf-r').innerText(), mueve = v => p.locator(G + ' input').evaluate((e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }, v);
for (const [g, u] of Object.entries(P)) {
  await p.goto(U + u + '.html');
  const d = await p.locator(`#graf-${g}`).evaluate(f => { const a = document.documentElement.clientWidth, c = f.getBoundingClientRect(); return { n: document.querySelectorAll('.gf').length, doi: !!f.querySelector('.gf-pie a[href^="https://doi.org/"]'), filas: f.querySelectorAll('tbody tr').length, th: f.querySelectorAll('tbody th[scope=row]').length,
    fuera: [...f.querySelectorAll('*')].filter(e => { const z = e.getBoundingClientRect(); return z.width && !e.closest('details') && (z.right > c.right + 1 || z.left < c.left - 1); }).length, dentro: c.right <= a && c.left >= 0, trazo: [...f.querySelectorAll('svg text')].some(t => getComputedStyle(t).stroke !== 'none'),
    glob: [...f.querySelectorAll('*')].filter(e => ['m', 'v', 's', 'h', 'fin', 'linea', 'sube', 'tema'].some(k => e.classList.contains(k))).length, enc: document.getElementById('fuentes') ? true : false }; });
  ok(d.n === 1 && d.doi && d.filas > 1 && d.th === d.filas && d.dentro && !d.fuera && !d.trazo && !d.glob, `${g}: con fuente, tabla (${d.filas} filas) y dentro de la pantalla` + (d.fuera ? ` · ${d.fuera} fuera` : '') + (d.trazo ? ' · letras con trazo' : '') + (d.glob ? ' · clase global' : ''));
}
await p.goto(U + P.tension + '.html'); await p.click(G + ' .gf-op button:nth-child(2)');
ok((await p.locator(G + ' .gf-v b').allInnerTexts()).join() === '−4,0,−2,5,−3,0,−2,5,−2,5' && await p.getAttribute(G + ' .gf-op button:nth-child(2)', 'aria-pressed') === 'true', 'tensión: al pulsar «La baja» cambian las cinco cifras');
await p.goto(U + P.proteina + '.html'); await mueve('1.3'); ok(/^\+2,0 kg|^\+1,9 kg/.test(await r()), 'proteína: a 1,3 g por kilo, unos 2 kg'); await mueve('0.8'); ok(/0,0 kg/.test(await r()), 'proteína: a 0,8 g, cero');
await p.goto(U + P.pulso + '.html'); await mueve('70'); ok(/^159 .* 150 /.test((await r()).replace(/\s+/g, ' ')), 'pulso: a los 70, 159 con la nueva y 150 con la vieja');
await p.goto(U + P.alcohol + '.html'); await p.click(G + ' .gf-op button:nth-child(3)'); ok((await r()).startsWith('40 de 1.000'), 'alcohol: 14 a la semana, 40 de cada 1.000');
await p.goto(U + P.pasos + '.html'); await p.locator(G + ' .gf-q').nth(3).focus(); await p.keyboard.press('Enter'); ok(/10\.901 pasos: un 53 % menos/.test(await r()), 'pasos: con el teclado también se elige un punto');
const q = await b.newContext({ viewport: { width: 390, height: 800 } }); await q.route(/ytimg|youtube|umami/, x => x.abort()); const w = await q.newPage(); await w.goto(U + P.forma + '.html'); await w.waitForTimeout(300);
const esp = await w.locator('.gf').evaluate(e => e.classList.contains('gf-esp')); await w.locator('.gf').scrollIntoViewIfNeeded(); await w.waitForTimeout(1100);
ok(esp && !await w.locator('.gf').evaluate(e => e.classList.contains('gf-esp')) && await w.locator('.gf-v i').first().evaluate(e => e.offsetWidth > 60), 'las barras crecen al llegar a ellas y se quedan');
ok(!errs.length, 'sin errores de JavaScript' + (errs.length ? ': ' + errs[0] : ''));
console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); await b.close(); s.close(); process.exit(mal ? 1 : 0);
