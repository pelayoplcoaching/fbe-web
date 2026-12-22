// Tu año en FBE (22/12/2026): suma lo apuntado, encuentra lo que más ha mejorado, vacío claro, tarjeta para compartir y nada a otros servidores.
import { chromium, servir, RAIZ, SALIDA } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const s = await servir(RAIZ, 8145), b = await chromium.launch(); const U = 'http://localhost:8145/tu-ano.html';
for (const w of [360, 1280]) {
  const cx = await b.newContext({ viewport: { width: w, height: 850 }, reducedMotion: 'reduce', acceptDownloads: true }), p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.clock.setFixedTime(new Date('2026-12-28T10:00:00')); await p.goto(U); await p.waitForTimeout(300);
  ok(await p.isVisible('#ta-no') && !(await p.isVisible('#ta-si')) && (await p.textContent('#ta-y')) === '2026', `${w}: sin datos, invita a empezar`);
  await p.evaluate(() => { const t = d => new Date(d + 'T10:00:00').getTime();
    localStorage.setItem('fbe-semana', JSON.stringify({ '2026-11-30': [{ t: 'm', n: 90, d: 0 }, { t: 'v', n: 30, d: 2 }, { t: 'f', n: 1, d: 1 }, { t: 'f', n: 1, d: 3 }], '2026-12-07': [{ t: 'm', n: 150, d: 0 }, { t: 'f', n: 1, d: 1 }, { t: 'f', n: 1, d: 4 }], '2026-12-14': [{ t: 'm', n: 40, d: 0 }] }));
    localStorage.setItem('fbe-resultados', JSON.stringify({ 'silla-camara.html': { titulo: 'La silla, con la cámara', h: [{ t: t('2026-12-20'), v: 10.2, vt: '10,2', texto: 'x' }, { t: t('2026-11-25'), v: 13.6, vt: '13,6', texto: 'x' }] }, 'cintura-altura.html': { titulo: 'Cintura y altura', h: [{ t: t('2026-12-01'), v: .5, vt: '0,50' }] } }));
    localStorage.setItem('fbe-logros', JSON.stringify({ resultado: t('2026-11-25'), semana: t('2026-12-06') })); });
  await p.reload(); await p.waitForTimeout(300); const T = async q => (await p.textContent(q)).trim();
  ok(await T('#ta-min') === '340' && await T('#ta-fz') === '4' && await T('#ta-sem') === '2' && await T('#ta-res') === '3', `${w}: 340 min (vigorosos dobles), 4 días, 2 semanas y 3 resultados (${await T('#ta-min')}, ${await T('#ta-fz')}, ${await T('#ta-sem')}, ${await T('#ta-res')})`);
  const f = await T('#ta-f'); ok(/silla/i.test(f) && f.includes('13,6') && f.includes('10,2') && f.includes('2 semanas') && f.includes('2 logros'), `${w}: mejora, racha y logros`);
  ok(await p.locator('#ta-cel i').count() === 53 && await p.locator('#ta-cel .n3').count() === 2 && await p.locator('#ta-cel .n1').count() === 1, `${w}: las semanas en su sitio`);
  const [d] = await Promise.all([p.waitForEvent('download'), p.click('#ta-sh')]); await d.saveAs(`${SALIDA}/ano.png`); ok(fs.statSync(`${SALIDA}/ano.png`).size > 40000, `${w}: la tarjeta se descarga`);
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `${w}: nada se sale`); ok(!errs.length, `${w}: sin errores ${errs.join(' ')}`);
  await p.screenshot({ path: `${SALIDA}/ano-${w}.png`, fullPage: true }); await cx.close();
}
ok(/name="robots" content="noindex"/.test(fs.readFileSync(RAIZ + '/tu-ano.html', 'utf8')) && !fs.readFileSync(RAIZ + '/sitemap.xml', 'utf8').includes('tu-ano'), 'fuera de los buscadores');
ok(fs.readFileSync(RAIZ + '/mi-panel.html', 'utf8').includes('href="tu-ano.html"'), 'se llega desde Mi panel');
await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
