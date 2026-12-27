// «Pasa la ITV: tu cuerpo a partir de los 45» (curso45.py): el temario, la hoja de la cabecera, los cuatro personajes, el visor, y que siga oculta y sin inventar precio
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; }; const lee = f => fs.readFileSync(`${RAIZ}/${f}`, 'utf8');
const h = lee('curso-45.html'), T = JSON.parse(lee('fuente/curso45-temario.json')), pub = !/name="robots" content="noindex"/.test(h), txt = h.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|\s+/g, ' ');
ok(T.map(m => m.c.length).join() === '3,5,4,4,6,5' && T.every(m => m.c.every(([a, b, c]) => a && /\?$/.test(b) && c)), 'seis módulos y 27 clases, cada una con su pregunta y lo que se apunta');
ok(pub || ['sitemap.xml', 'buscar.json', 'llms.txt', 'programas.html', 'fuerza-45.html', 'index.html'].every(f => !lee(f).includes('curso-45')), pub ? 'publicada' : 'oculta: sin mapa, sin buscador y sin enlaces');
ok(pub || (/Todavía sin precio/.test(txt) && !/\d+ ?€/.test(txt.slice(txt.indexOf('Pasa la ITV: tu cuerpo'), txt.indexOf('Asesoría online')))), 'mientras Pelayo no decida, ningún precio en la página');
ok((h.match(/class="csn-pp"/g) || []).length > 0 === !pub, pub ? 'sin etiquetas de borrador' : 'lo que falta por confirmar va marcado');
ok(/Son inventados/.test(txt) && /No sustituye a la consulta/.test(txt) && /pide cita/.test(txt), 'dice que los personajes son inventados, que no es una consulta y cuándo no medirse');
ok([1, 2, 3, 4, 5, 6].every(i => fs.existsSync(`${RAIZ}/img/c45-clase-${i}.webp`)) && !/<img[^>]*c45-(?:clase|guia)[^>]*alt=""|<img[^>]*alt=""[^>]*c45-(?:clase|guia)/.test(h) && ['mod-1', 'mod-6', 'ines', 'andres', 'mercedes', 'paco', 'cuaderno', 'sofa', 'reserva', 'mesa'].every(n => h.includes(`img/c45-${n}.webp`)), 'las muestras tienen descripción y salen las ilustraciones');
ok(!fs.readdirSync(RAIZ).some(f => /^guia-\d-\d|^guion/.test(f)) && !fs.readdirSync(`${RAIZ}/pdf`).some(f => /^guia-\d-\d|cuaderno/.test(f)), 'el material de pago no está en la web');
const s = await servir(RAIZ, 8173), b = await chromium.launch(), er = [];
for (const [w, movil] of [[1280, false], [390, true]]) {
  const c = await b.newContext({ viewport: { width: w, height: 844 }, isMobile: movil, hasTouch: movil, reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', x => er.push(x.message)); await c.route(/umami|googleapis|gstatic/, x => x.abort());
  await p.goto('http://localhost:8173/curso-45.html');
  const ab = () => p.$$eval('.csn-mod', l => l.map((d, i) => d.open ? i + 1 : 0).filter(Boolean).join()), res = () => p.textContent('.c45-res');
  ok(await ab() === '2' && await p.$$eval('.csn-mod li', l => l.length) === 27, `${w} px: empieza con «Tu fuerza» abierto`);
  await p.click('.c45-cuatro li:nth-child(1) a'); await p.waitForTimeout(500); ok((await ab()).includes('3') && await p.$eval('#modulo-3', x => { const r = x.getBoundingClientRect(); return r.top > -5 && r.top < innerHeight; }), `${w} px: Inés lleva al módulo 3 y lo abre`);
  await p.evaluate(() => scrollTo(0, 0)); const L = await p.$$('.c45-hoja label'); await L[3].click(); const r1 = await res(); for (const i of [0, 1, 2, 4, 5, 6, 7, 8]) await L[i].click(); const r9 = await res(); await L[9].click(); const r10 = await res(); for (const l of L) await l.click(); const r0 = await res();
  ok(L.length === 10 && /^1 de 10\. Los otros 9/.test(r1) && /^9 de 10\. El que te falta/.test(r9) && /^Los 10\./.test(r10) && /^Ninguno/.test(r0), `${w} px: la hoja cuenta bien`);
  if (!movil) {
    const ve = () => p.$$eval('.csn-vis a', l => l.map((a, i) => getComputedStyle(a).visibility === 'visible' ? i + 1 : 0).filter(Boolean).join()); const a = await ve(); await p.click('.csn-vis li:nth-child(3) button'); await p.waitForTimeout(450); ok(a === '1' && await ve() === '3', 'el visor cambia de diapositiva');
    ok((await p.getAttribute('.cab a.btn', 'href')) === '#preventa' && /^mailto:/.test(await p.$eval('.cierre a.btn', x => x.href)), 'arriba, «Ver la preventa»; al final, «Escribirme»');
  } else ok(await p.$eval('.csn-vis', x => x.scrollWidth > x.clientWidth + 200) && await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'en el móvil las diapositivas se deslizan y nada se sale');
  ok(await p.evaluate(() => Object.keys(localStorage).every(k => !/c45|hoja/.test(k))), `${w} px: la hoja no guarda nada`); await c.close();
}
ok(!er.length, 'sin errores de guion ' + er.join(' | ')); await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
