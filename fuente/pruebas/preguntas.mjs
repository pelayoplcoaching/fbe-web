// Preguntas de los comentarios (22/12/2026): una página por pregunta, con respuesta corta, minuto y estudios; buscador del índice y enlaces cruzados.
import { chromium, servir, RAIZ } from './comun.mjs'; import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const lee = f => fs.readFileSync(RAIZ + '/' + f, 'utf8'); const txt = lee('fuente/preguntas.txt');
const slugs = [...txt.matchAll(/^@@([\w-]+)/gm)].map(m => m[1]); const pag = slugs.map(s => `pregunta-${s}.html`);
ok(pag.every(f => fs.existsSync(RAIZ + '/' + f)), `${pag.length} preguntas, cada una con su página`);
const malas = pag.filter(f => { const h = lee(f); return !/class="pr-c"/.test(h) || !/"@type": "FAQPage"/.test(h) || !/class="firma"/.test(h) || !/no una consulta/.test(h) || h.includes('href="https://doi.org/undefined'); });
ok(!malas.length, 'respuesta corta, firma, datos y aviso en todas ' + malas.join(', '));
const dois = [...txt.matchAll(/^f: (\S+)/gm)].map(m => m[1]); ok(dois.every(d => /^10\.\d{4,}\//.test(d)), `${dois.length} citas con su DOI`);
ok(!/@\w{3,}|usuario|comentarista/i.test(txt.replace(/^(@@|#).*$/gm, '')), 'sin nombres de quien pregunta');
const sm = lee('sitemap.xml'); ok(pag.every(f => sm.includes(f)) && sm.includes('preguntas.html'), 'todas en el mapa del sitio');
const s = await servir(RAIZ, 8144), b = await chromium.launch();
for (const w of [360, 1280]) {
  const p = await (await b.newContext({ viewport: { width: w, height: 850 }, reducedMotion: 'reduce' })).newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8144/preguntas.html'); const n = () => p.locator('.pr-g li:visible').count(); ok(await n() === pag.length, `${w}: las ${pag.length} en el índice`);
  await p.fill('#pr-q', '¿puedo tomar creatina con café?'); const k = await n(); ok(k >= 1 && k < 6 && (await p.locator('.pr-g li:visible').first().textContent()).includes('café'), `${w}: buscar la frase entera da ${k}`);
  await p.fill('#pr-q', 'zzzz'); ok(await p.isVisible('#pr-no'), `${w}: sin resultados, aviso`);
  await p.click('[data-busca]'); await p.waitForTimeout(200); ok(await p.evaluate(() => !!document.querySelector('.busca-d[open]')), `${w}: el botón abre el buscador`);
  await p.goto('http://localhost:8144/pregunta-creatina-con-cafe.html'); ok(await p.locator('.pr-v').count() === 1 && await p.locator('.pr-f a').count() >= 1, `${w}: la página lleva minuto y estudio`);
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `${w}: nada se sale`); ok(!errs.length, `${w}: sin errores ${errs.join(' ')}`); await p.context().close();
}
await b.close(); s.close();
// enlaces cruzados
const arts = fs.readdirSync(RAIZ).filter(f => /^(boletin|video|pregunta)-.*\.html$/.test(f)); let gl = 0, rep = 0, dentro = 0;
const glos = lee('glosario.html');
for (const f of arts) { const h = lee(f); const l = [...h.matchAll(/<a class="gl" href="glosario\.html#([\w-]+)"/g)].map(m => m[1]); gl += l.length; if (new Set(l).size !== l.length || l.length > 5) rep++; if (/<a [^>]*>(?:(?!<\/a>).)*<a class="gl"/s.test(h)) dentro++; if (l.some(i => !glos.includes(`id="${i}"`))) rep++; }
ok(gl > 40, `${gl} palabras de los textos llevan al glosario`); ok(!rep, 'sin repetir, con tope y a palabras que existen'); ok(!dentro, 'ninguna dentro de otro enlace');
ok((glos.match(/class="term-sale"/g) || []).length >= 10, 'el glosario dice dónde sale cada palabra');
ok(/Me lo habéis preguntado/.test(lee('video-como-tomar-creatina.html')) && /Lo explico en/.test(lee('cafeina.html')), 'artículos con sus preguntas y herramientas con sus artículos');
// el archivo para los buscadores con IA
const ia = lee('llms.txt'), iaf = lee('llms-full.txt');
ok(pag.every(f => ia.includes(f) && iaf.includes(f)) && !/FBE Esencial|esencial\.html/.test(ia + iaf) && !/gmail/i.test(ia + iaf), 'llms.txt lleva todas las preguntas y nada oculto');
ok([...ia.matchAll(/\]\(https:\/\/fuerzabasadaenevidencia\.com\/([^)#]+)/g)].every(m => fs.existsSync(RAIZ + '/' + m[1])), 'sus enlaces existen');
console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
