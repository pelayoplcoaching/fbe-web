// Moviles muy estrechos (22/12/2026): a 320 px de ancho ninguna pagina de la raiz ensancha el documento.
// desbordes.mjs mira a 390 y 1280; a 320 se salian 50 paginas (46 por «Anterior / Siguiente») y no se veia.
// Uso: node fuente/pruebas/estrecho.mjs [ancho] [paginas sin .html...]. Los desvios cortos (nivel, dosdias...) no cuentan.
import { chromium, servir, RAIZ } from './comun.mjs';
import fs from 'fs';
const args = process.argv.slice(2); const ancho = /^\d+$/.test(args[0] || '') ? +args.shift() : 320;
const todas = fs.readdirSync(RAIZ).filter(f => f.endsWith('.html') && !f.startsWith('google') && !/http-equiv="refresh"/.test(fs.readFileSync(`${RAIZ}/${f}`, 'utf8').slice(0, 1500)));
const pags = args.length ? args.map(a => a + '.html') : todas;
const s = await servir(RAIZ, 4296); const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: ancho, height: 640 }, isMobile: true, hasTouch: true }); const mal = [];
for (const pag of pags) {
  const p = await c.newPage(); await p.route(/umami|youtube|ytimg|mailerlite|mlcdn|googleapis/, r => r.abort());
  try {
    await p.goto(`http://localhost:4296/${pag}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(250);
    const r = await p.evaluate(() => {
      const W = document.documentElement.clientWidth, D = document.documentElement.scrollWidth; if (D <= W + 1) return null; let peor = '', max = 0;
      for (const e of document.querySelectorAll('body *')) {
        if (e instanceof SVGElement) continue; const q = e.getBoundingClientRect(); if (q.right <= W + 1 || q.width === 0 || getComputedStyle(e).position === 'fixed') continue;
        let a = e.parentElement, tapado = false; while (a && a !== document.body) { if (/hidden|clip|auto|scroll/.test(getComputedStyle(a).overflowX)) { tapado = true; break; } a = a.parentElement; }
        if (!tapado && q.right > max) { max = q.right; peor = e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0]; }
      }
      return `${D} px (${peor})`;
    });
    if (r) mal.push(`${pag}: ${r}`);
  } catch (e) { mal.push(`${pag}: no carga (${e.message.slice(0, 50)})`); }
  await p.close();
}
await b.close(); s.close();
if (mal.length) { console.log(`PROBLEMA: a ${ancho} px se salen ${mal.length} de ${pags.length}`); mal.forEach(m => console.log('  ✘ ' + m)); process.exit(1); }
console.log(`${pags.length} páginas a ${ancho} px: sin problemas`);
