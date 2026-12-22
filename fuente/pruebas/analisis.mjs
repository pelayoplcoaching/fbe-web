// Lo hecho tras el análisis del 8/12/2026: correo de confirmación de «Pedir plaza», imagen propia de cada artículo,
// filtro «En la web» del archivo, «Siguiente artículo», aviso de «Tu día» en Recetas, cabecera compacta en móvil,
// filas que se deslizan en la portada en móvil.
import { chromium, servir, RAIZ } from './comun.mjs';
import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const lee = f => fs.readFileSync(RAIZ + '/' + f, 'utf8');

console.log('Correo de confirmación (función de Netlify, sin red)');
const envio = async (conClave, falla) => {
  const llamadas = [];
  globalThis.Netlify = { env: { get: k => ({ NOTION_TOKEN: 'n', RESEND_KEY: conClave ? 'r' : undefined })[k] } };
  globalThis.fetch = async (u, o) => { llamadas.push({ u, b: JSON.parse(o.body) }); if (falla && u.includes('resend')) throw new Error('caída'); return new Response('{}', { status: 200 }); };
  const m = await import(RAIZ + '/fuente/formularios/funciones/plaza.mjs?' + Math.random());
  const fd = new FormData(); fd.set('nombre', 'Ana López'); fd.set('correo', 'ana@ejemplo.com'); fd.set('telefono', '600 000 000'); fd.set('privacidad', 'si'); fd.set('t0', String(Date.now() - 10000));
  const r = await m.default(new Request('https://x/', { method: 'POST', body: fd, headers: { origin: 'https://fuerzabasadaenevidencia.com' } }));
  return { r, llamadas, m };
};
const fetch0 = globalThis.fetch;
let e = await envio(false); ok(e.r.status === 303 && e.r.headers.get('location').endsWith('gracias-plaza.html') && e.llamadas.length === 1, 'sin clave de Resend: solo Notion y a la página de gracias');
e = await envio(true); ok(e.llamadas.length === 2 && e.llamadas[1].u.includes('api.resend.com') && e.llamadas[1].b.to[0] === 'ana@ejemplo.com', 'con clave: correo a quien pide plaza');
ok(e.llamadas[1].b.reply_to === 'pelayofbe@fuerzabasadaenevidencia.com' && /20 minutos/.test(e.llamadas[1].b.text) && !/@gmail/.test(JSON.stringify(e.llamadas[1].b)), 'responde al correo público, dice 20 minutos y no lleva su Gmail');
e = await envio(true, true); ok(e.r.status === 303 && e.r.headers.get('location').endsWith('gracias-plaza.html'), 'si Resend falla, el formulario acaba bien igual');
globalThis.fetch = fetch0;

console.log('Artículos');
const arts = fs.readdirSync(RAIZ).filter(f => /^boletin-.+\.html$/.test(f));
const lista = JSON.parse(lee('og/lista.json'));
ok(arts.every(f => lee(f).includes(`og:image" content="https://fuerzabasadaenevidencia.com/og/${f.slice(0, -5)}.jpg"`) && lista.some(x => x.f === `og/${f.slice(0, -5)}.jpg`)), `los ${arts.length} artículos tienen imagen propia al compartir`);
ok(arts.every(f => fs.existsSync(`${RAIZ}/og/${f.slice(0, -5)}.jpg`)), 'y la imagen existe');
ok(arts.every(f => /class="art-sig/.test(lee(f))), 'cada artículo enlaza al siguiente');
ok(arts.every(f => { const t = lee(f).match(/<title>(.*?)<\/title>/)[1]; return t.length <= 110; }), 'títulos sin la coletilla cuando son largos');
const ar = lee('boletin.html');
ok(/data-t="art"[^>]*>En la web<em>\d+<\/em>/.test(ar) && (ar.match(/data-t="[^"]* art"/g) || []).length === arts.length, 'archivo: filtro «En la web» con los artículos');

const s = await servir(RAIZ, 4473); const b = await chromium.launch(); const errs = [];
const pag = async (f, w) => { const p = await (await b.newContext({ viewport: { width: w, height: 844 } })).newPage(); p.on('pageerror', x => errs.push(f + ': ' + x.message)); await p.route(/umami|ytimg|mlcdn|mailerlite|youtube/, r => r.abort()); await p.goto(`http://localhost:4473/${f}`); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' }); await p.waitForTimeout(400); return p; };
let p = await pag('boletin.html', 1280);
await p.click('#bol-f button[data-t="art"]'); await p.waitForTimeout(150);
ok(await p.evaluate(() => [...document.querySelectorAll('.bol-it:not([hidden])')].every(a => a.getAttribute('href').startsWith('boletin-')) && document.querySelectorAll('.bol-it:not([hidden])').length > 5), 'el filtro deja solo los artículos');

console.log('Móvil');
p = await pag('test-silla.html', 390);
ok(await p.evaluate(() => document.querySelector('.tool-form').getBoundingClientRect().top < 700), 'herramienta: el formulario asoma en la primera pantalla');
p = await pag('recetas.html', 390);
ok(await p.evaluate(() => document.querySelector('#rec-rej').getBoundingClientRect().top < document.querySelector('.rec-dia').getBoundingClientRect().top), 'recetas: primero las recetas y luego «Tu día»');
ok(await p.isHidden('#rec-pill'), 'sin recetas añadidas no hay aviso');
await p.locator('.rec-b').first().click(); await p.waitForTimeout(200);
ok(await p.isVisible('#rec-pill') && /de \d+ g/.test(await p.textContent('#rec-pill')), 'al añadir una, el aviso enseña la proteína del día');
p = await pag('index.html', 390);
ok(!lee('index.html').includes('portada.js'), 'portada: su código sigue dentro de la página (el archivo aparte la hacía más lenta)');
// desde el 22/12/2026 la tercera fila («Los detalles que hacen que sigas») está en «La app por dentro»: la mira portada-corta.mjs
ok(await p.evaluate(() => document.querySelectorAll('[role=region][tabindex="0"]').length === 2), 'portada en móvil: dos filas que se deslizan, con foco de teclado');
ok(await p.evaluate(() => !!document.querySelector('.busca-b') && document.documentElement.classList.contains('js')), 'portada: el buscador y el resto del guion funcionan');
ok(!errs.length, 'sin errores ' + errs.join(' | '));
await b.close(); s.close();
console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(mal ? 1 : 0);
