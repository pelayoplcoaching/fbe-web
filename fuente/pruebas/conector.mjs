// El conector para ChatGPT y Claude (24/12/2026): la biblioteca que se publica no lleva nada comercial, oculto ni personal, sus enlaces existen y la página dice lo que tiene que decir.
// El buscador y el protocolo se prueban aparte, en fuente/conector (npm install y npm run prueba): aquí se lanzan solo si ya están instalados.
import { readFileSync, existsSync } from 'node:fs'; import { spawnSync } from 'node:child_process'; import { chromium, servir, RAIZ } from './comun.mjs';
let mal = 0; const ve = (t, ok, x = '') => { if (!ok) mal++; console.log(`  ${ok ? '✔' : '✘'} ${t}${ok ? '' : ' ' + x}`); };
const crudo = readFileSync(`${RAIZ}/conector-indice.json`, 'utf8'), { d } = JSON.parse(crudo), T = d.map((x) => `${x.t} ${x.u} ${x.p.map((p) => p.join(' ')).join(' ')}`).join('\n');
ve('biblioteca: preguntas, artículos, vídeos y estudios', d.length > 300 && ['Pregunta', 'Artículo', 'Vídeo', 'Estudio', 'Mito', 'Noticia', 'Glosario', 'Herramienta', 'Página'].every((k) => d.some((x) => x.k === k)));
ve('no entra nada comercial ni oculto', !/FBE Esencial|esencial\.html|pedir-plaza|tarifas\.html|asesor[ií]a|FBE Equipo/i.test(T)); ve('ni correos ni marcas de código', !/[\w.]+@[\w.]+\.\w+|\{\{|\]\(|<\/?[a-z]+[ >]/i.test(T), (T.match(/[\w.]+@[\w.]+\.\w+|\{\{|\]\(|<\/?[a-z]+[ >]/i) || [])[0]);
const rotos = d.filter((x) => x.u.startsWith('https://fuerzabasadaenevidencia.com/')).filter((x) => { const [u, h] = x.u.replace('https://fuerzabasadaenevidencia.com/', '').split('#'), f = `${RAIZ}/${u}.html`; return !existsSync(f) || (h && !readFileSync(f, 'utf8').match(new RegExp(`(id|data-e)="${h}"`))); });
ve('cada pieza lleva a su página y a su apartado', !rotos.length, rotos.slice(0, 4).map((x) => x.u).join(' ')); ve('pesa menos de 1,5 MB', crudo.length < 1.5e6);
const s = await servir(RAIZ, 8184), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage(), er = []; p.on('pageerror', (e) => er.push(e.message));
await p.goto('http://localhost:8184/chatgpt-y-claude.html'); const dir = (await p.locator('.cg-dir code').innerText()).trim(), cl = await p.locator('#claude .btn').getAttribute('href');
ve('la dirección termina en /mcp y es la del botón de Claude', /^https:\/\/[\w.-]+\/mcp$/.test(dir) && decodeURIComponent(cl).endsWith(`connectorUrl=${dir}`), dir); ve('dice que no es una consulta y que redacta el asistente', /No es una consulta/.test(await p.locator('#limites').innerText()) && /Redacta tu asistente/.test(await p.locator('#limites').innerText()));
ve('lleva a su nota de privacidad, que existe', await p.locator('a[href="privacidad-conector.html"]').count() > 0 && existsSync(`${RAIZ}/privacidad-conector.html`)); ve('sin errores de JavaScript', !er.length, er[0]);
await b.close(); s.close();
if (existsSync(`${RAIZ}/fuente/conector/node_modules/snowball-stemmers`)) { const r = spawnSync(process.execPath, [`${RAIZ}/fuente/conector/pruebas/preguntas.mjs`], { encoding: 'utf8' }); ve('el buscador responde bien a las preguntas de siempre', r.status === 0, r.stdout.trim().split('\n').slice(-3).join(' | ')); }
console.log(mal ? `FALLOS: ${mal}` : 'todo correcto'); process.exit(mal ? 1 : 0);
