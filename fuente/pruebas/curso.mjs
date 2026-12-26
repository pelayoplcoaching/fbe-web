// Curso para sanitarios (curso.py): el temario entero, la ficha de la cabecera abre cada modulo, el visor de una clase, las cifras de Pelayo y la pagina oculta
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; }; const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8');
const h = lee('curso-sanitarios.html'), T = JSON.parse(lee('fuente/curso-temario.json')), pub = !/name="robots" content="noindex"/.test(h), txt = h.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\s+/g, ' ');
ok(T.length === 8 && T.map(m => m.c.length).join() === '5,5,6,5,5,4,4,7' && T.every(m => m.c.every(([a, b]) => a && /\.$/.test(b))), 'ocho módulos y 41 clases, cada una con su título y lo que enseña');
ok(pub || (!lee('sitemap.xml').includes('curso-sanitarios') && !lee('buscar.json').includes('curso-sanitarios') && !lee('llms.txt').includes('curso-sanitarios') && !lee('profesionales.html').includes('curso-sanitarios')), pub ? 'publicada' : 'oculta: sin mapa, sin buscador y sin enlaces');
ok(/149 ?€ en la preventa\. 199 ?€ cuando esté grabado/.test(txt) && /IVA incluido/.test(txt) && /cuando haya 20 alumnos/.test(txt) && /Si no se llega, no se cobra a nadie/.test(txt) && /Un módulo al mes/.test(txt), 'precio, mínimo y ritmo: los que decidió Pelayo');
ok((h.match(/class="csn-pp"/g) || []).length > 0 === !pub, pub ? 'sin etiquetas de borrador' : 'lo que falta por confirmar va marcado');
ok(!/href="[^"]*(pedir-plaza|newsletter\.html#alta)[^"]*"[^>]*>(Pedir plaza|Avisarme)/.test(h.slice(h.indexOf('<header class="hero'), h.indexOf('<footer'))) , 'ningún botón de la página lleva a la asesoría ni promete un aviso que no existe');
ok([1, 2, 3, 4, 5, 6].every(i => fs.existsSync(`${RAIZ}/img/csn-clase-${i}.webp`)) && !/<img[^>]*csn-(?:clase|guia)[^>]*alt=""|<img[^>]*alt=""[^>]*csn-(?:clase|guia)/.test(h) && ['mod-1', 'mod-8', 'rol-5', 'preventa', 'grabar', 'reserva', 'servicio'].every(n => h.includes(`img/csn-${n}.webp`)), 'las seis diapositivas y las hojas de la guía están y tienen descripción; y salen las ilustraciones');
ok(!fs.readdirSync(RAIZ).some(f => /^guia-\d-\d/.test(f)) && !fs.readdirSync(`${RAIZ}/pdf`).some(f => /^guia-\d-\d/.test(f)), 'el material de pago no está en la web');
const s = await servir(RAIZ, 8172), b = await chromium.launch(), er = [];
for (const [w, movil] of [[1280, false], [390, true]]) {
  const c = await b.newContext({ viewport: { width: w, height: 844 }, isMobile: movil, hasTouch: movil, reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', x => er.push(x.message)); await c.route(/umami|googleapis|gstatic/, x => x.abort());
  await p.goto('http://localhost:8172/curso-sanitarios.html');
  const ab = () => p.$$eval('.csn-mod', l => l.map((d, i) => d.open ? i + 1 : 0).filter(Boolean).join());
  ok(await ab() === '1' && await p.$$eval('.csn-mod li', l => l.length) === 41, `${w} px: empieza con el primer módulo abierto`);
  await p.click('.csn-ft li:nth-child(5) a'); await p.waitForTimeout(500); ok((await ab()).includes('5') && await p.$eval('#modulo-5', x => { const r = x.getBoundingClientRect(); return r.top > -5 && r.top < innerHeight; }), `${w} px: la ficha lleva al módulo 5 y lo abre`);
  if (!movil) {
    const ve = () => p.$$eval('.csn-vis a', l => l.map((a, i) => getComputedStyle(a).visibility === 'visible' ? i + 1 : 0).filter(Boolean).join()); const a = await ve(); await p.click('.csn-vis li:nth-child(4) button'); await p.waitForTimeout(450);
    ok(a === '1' && await ve() === '4' && await p.getAttribute('.csn-vis li:nth-child(4) button', 'aria-pressed') === 'true', 'el visor cambia de diapositiva'); ok((await p.getAttribute('.cab a.btn', 'href')) === '#preventa' && /^mailto:/.test(await p.$eval('.cierre a.btn', x => x.href)), 'arriba, «Ver la preventa»; al final, «Escribirme»');
    ok(await p.$$eval('.csn-sillas svg', l => l.length) === 20, 'veinte sillas, una por alumno');
  } else ok(await p.$eval('.csn-vis', x => x.scrollWidth > x.clientWidth + 200) && await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'en el móvil las diapositivas se deslizan y nada se sale');
  await c.close();
  const c2 = await b.newContext({ viewport: { width: w, height: 844 }, reducedMotion: 'reduce' }), q = await c2.newPage(); await c2.route(/umami|googleapis|gstatic/, x => x.abort()); await q.goto('http://localhost:8172/curso-sanitarios.html#modulo-7'); await q.waitForTimeout(300); ok(await q.$eval('#modulo-7', x => x.open), `${w} px: un enlace directo abre su módulo`); await c2.close();
}
ok(!er.length, 'sin errores de guion ' + er.join(' | ')); await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
