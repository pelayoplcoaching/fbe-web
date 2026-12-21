// Tu cuerpo, por partes: doce zonas, cada una con vídeo y minuto, artículos y herramientas; ratón, teclado, ancla y sin JavaScript.
import { chromium, servir, RAIZ, SALIDA } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const h = fs.readFileSync(RAIZ + '/cuerpo.html', 'utf8'); const zs = [...h.matchAll(/<article class="cu-p" id="z-([a-z]+)"[\s\S]*?<\/article>/g)];
ok(zs.length === 12, 'doce zonas');
ok(zs.every(z => /videos\.html#v-[\w-]+&amp;t=\d+/.test(z[0]) && /class="cu-a"><li>/.test(z[0]) && /class="cu-h"/.test(z[0])), 'todas con minuto, artículo y herramienta');
ok([...h.matchAll(/class="cu-h" href="([^"#]+)/g)].concat([...h.matchAll(/class="cu-a">([\s\S]*?)<\/ul>/g)].flatMap(m => [...m[1].matchAll(/href="([^"#]+)/g)])).every(m => fs.existsSync(RAIZ + '/' + m[1])), 'todos los enlaces existen');
const s = await servir(RAIZ, 8143), b = await chromium.launch();
for (const [w, al] of [[360, 780], [1280, 900]]) {
  const p = await b.newPage({ viewport: { width: w, height: al } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8143/cuerpo.html'); await p.waitForTimeout(400);
  const ve = () => p.evaluate(() => [...document.querySelectorAll('.cu-p')].filter(x => !x.hidden).map(x => x.dataset.z).join());
  ok(await ve() === 'corazon', `${w}: empieza en el corazón`);
  for (const z of ['rodillas', 'cerebro', 'manos', 'sangre']) { await p.locator(`.cu-z[data-z="${z}"]`).dispatchEvent('click'); if (await ve() !== z) ok(false, `${w}: tocar ${z}`); }
  await p.locator('.cu-c[data-z="pies"]').click(); ok(await ve() === 'pies' && new URL(p.url()).hash === '#z-pies', `${w}: el botón «Equilibrio» cambia el panel y la dirección`);
  await p.locator('.cu-z[data-z="higado"]').focus(); await p.keyboard.press('Enter'); ok(await ve() === 'higado' && await p.getAttribute('.cu-z[data-z="higado"]', 'aria-pressed') === 'true', `${w}: con el teclado`);
  // cada zona tiene sitio de sobra para el dedo o su botón de abajo
  ok(await p.evaluate(() => [...document.querySelectorAll('.cu-c')].every(c => c.getBoundingClientRect().height >= 30)), `${w}: botones con altura suficiente`);
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `${w}: nada se sale`); ok(!errs.length, `${w}: sin errores ${errs.join(' ')}`);
  await p.goto('http://localhost:8143/cuerpo.html#z-muslos'); await p.reload(); await p.waitForTimeout(300); ok(await ve() === 'muslos', `${w}: el enlace a una zona la abre`);
  await p.screenshot({ path: `${SALIDA}/cuerpo-${w}.png`, fullPage: true }); await p.close();
}
await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
