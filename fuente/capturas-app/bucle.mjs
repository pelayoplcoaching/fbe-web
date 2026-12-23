// El vídeo en bucle de FBE Esencial para su página (fuente/web-vid/esencial-bucle.mp4 y .jpg). 23/12/2026.
// Pelayo: «puedes regrabar el vídeo para FBE esencial?». Mismo formato que el de FBE Equipo (app-bucle): 480 x 1040, 30 fps, sin sonido.
// Cuenta de demostración (Tomás, semana 5), sin datos reales. Recorrido: Hoy -> portada -> apuntar una serie -> Progreso -> Hoy.
// Acaba en la misma pantalla en la que empieza, así que al repetirse no se nota el corte.
// Uso, desde la carpeta de la app con dist/ construido (ver LEEME.md): node .../capturas-app/bucle.mjs   -> /tmp/clips/esencial-bucle.mp4 y .jpg
let pw; try { pw = await import('playwright'); } catch { pw = await import('/opt/npm-tools/node_modules/playwright/index.mjs'); }
const { chromium, devices } = pw;
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';
const DIST = path.resolve(process.env.FBE_APP_DIST || 'dist'), OUT = process.env.FBE_OUT || '/tmp/clips', ESC = +(process.env.FBE_ESCALA || 2), W = 402, H = 871, ARRIBA = 50, ABAJO = 34;   // 402 pt: el ancho de los iPhone con isla (16 Pro, 17); 402 x 871 es la proporción de 480 x 1040
fs.mkdirSync(OUT, { recursive: true });
const T = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const huecos = s => s.replace(/env\(\s*safe-area-inset-top\s*(,[^()]*(\([^()]*\))?[^()]*)?\)/g, `${ARRIBA}px`).replace(/env\(\s*safe-area-inset-bottom\s*(,[^()]*(\([^()]*\))?[^()]*)?\)/g, `${ABAJO}px`);
const srv = http.createServer((q, r) => { let u = decodeURIComponent(q.url.split('?')[0]); if (u.endsWith('/')) u += 'index.html'; const f = path.join(DIST, u), ext = path.extname(f);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } if (['.css', '.js', '.html'].includes(ext)) d = Buffer.from(huecos(d.toString('utf8'))); r.writeHead(200, { 'content-type': T[ext] || 'application/octet-stream' }); r.end(d); }); }).listen(4193);
const espera = ms => new Promise(ok => setTimeout(ok, ms)), b = await chromium.launch();

// En cada página: sin la banda «Demo» ni la tarjeta de aniversario, la barra de estado del móvil (hora, cobertura, batería y raya de abajo) y el círculo de cada toque
const CSS = `.banda-demo,section.aniversario{display:none!important}
.cb{view-transition-name:cap-barra;position:fixed;left:0;right:0;top:0;height:${ARRIBA}px;z-index:2147483646;pointer-events:none;color:#14121f;font:600 15.5px/1 -apple-system,Archivo,system-ui,sans-serif;transition:color .25s}
.cb.claro{color:#fff}.cb b{position:absolute;left:43px;top:15px;font-weight:650;letter-spacing:-.01em}.cb i{position:absolute;left:50%;top:11px;width:112px;height:32px;margin-left:-56px;border-radius:99px;background:#000}
.cb svg{position:absolute;right:25px;top:16px;width:69px;height:13px;fill:currentColor}.cb-r{view-transition-name:cap-raya;position:fixed;left:50%;bottom:8px;width:136px;height:5px;margin-left:-68px;border-radius:99px;background:#000;z-index:2147483646;pointer-events:none}
.cap-toque{position:fixed;width:50px;height:50px;margin:-25px 0 0 -25px;border-radius:50%;pointer-events:none;z-index:2147483647;background:radial-gradient(circle,rgba(255,255,255,.78) 0 34%,rgba(255,255,255,.38) 35% 66%,rgba(255,255,255,0) 67%);box-shadow:0 0 0 1.5px rgba(76,52,200,.38),0 3px 12px rgba(20,10,60,.22);animation:cap-toque .6s cubic-bezier(.2,.7,.3,1) forwards}
@keyframes cap-toque{0%{opacity:0;transform:scale(.5)}16%{opacity:1;transform:scale(1)}55%{opacity:.9;transform:scale(1.04)}100%{opacity:0;transform:scale(1.3)}}`;
const PREPARA = css => {
  try { localStorage.setItem('fbe-escena-200', '1'); localStorage.setItem('fbe-avisos-apilados', '0'); } catch {}
  document.addEventListener('DOMContentLoaded', () => {
    const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    const c = document.createElement('div'); c.className = 'cb'; c.innerHTML = '<b>9:41</b><i></i><svg viewBox="0 0 69 13"><path d="M0 9h3v4H0zM5 6.500h3V13H5zM10 3.500h3V13h-3zM15 .5h3V13h-3z"/><path d="M32 2.200c2.700 0 5.100 1.100 6.900 2.800l-1.300 1.400A8.100 8.100 0 0 0 32 4.200a8.100 8.100 0 0 0-5.600 2.200L25.100 5A9.900 9.900 0 0 1 32 2.200zm0 4c1.600 0 3.100.6 4.200 1.700L34.900 9.300a4.200 4.200 0 0 0-5.800 0l-1.300-1.400A6 6 0 0 1 32 6.200zm0 3.900 1.900.9L32 13l-1.900-2z"/><path d="M47.500.5h15A3.500 3.500 0 0 1 66 4v5a3.500 3.500 0 0 1-3.500 3.500h-15A3.500 3.500 0 0 1 44 9V4A3.500 3.500 0 0 1 47.500.5zm0 1A2.500 2.500 0 0 0 45 4v5a2.500 2.500 0 0 0 2.500 2.500h15A2.500 2.500 0 0 0 65 9V4a2.500 2.500 0 0 0-2.500-2.500zM47.800 3h14.400c.7 0 1.300.6 1.300 1.300v4.400c0 .7-.6 1.300-1.300 1.300H47.800c-.7 0-1.300-.6-1.300-1.300V4.300c0-.7.6-1.300 1.300-1.300zM67 4.700c.9.3 1.500 1 1.500 1.800S67.900 8 67 8.300z"/></svg>';
    const r = document.createElement('div'); r.className = 'cb-r'; document.documentElement.append(c, r);
    setInterval(() => { const v = document.querySelector('.portada-vista'); c.classList.toggle('claro', !!v && v.getBoundingClientRect().top < 40 && getComputedStyle(v).visibility !== 'hidden'); }, 60);
  });
  addEventListener('pointerdown', e => { const d = document.createElement('div'); d.className = 'cap-toque'; d.style.left = `${e.clientX}px`; d.style.top = `${e.clientY}px`; document.documentElement.appendChild(d); setTimeout(() => d.remove(), 900); }, true);
};
const ctx = await b.newContext({ ...devices['iPhone 13'], viewport: { width: W, height: H }, deviceScaleFactor: ESC, locale: 'es-ES', timezoneId: 'Europe/Madrid', reducedMotion: 'no-preference', colorScheme: 'light' });
await ctx.clock.install({ time: new Date('2027-01-11T10:00:00+01:00') }); await ctx.addInitScript(PREPARA, CSS);
const p = await ctx.newPage(); p.setDefaultTimeout(15000);

const visible = l => l.isVisible().catch(() => false);
const cierra = async (...ls) => { for (const l of ls) if (await visible(l)) { await l.click().catch(() => {}); await espera(450); } };
const desliza = (y, ms) => p.evaluate(([y, ms]) => new Promise(ok => { const e = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, y0 = scrollY, d = Math.max(0, Math.min(y, document.documentElement.scrollHeight - innerHeight)) - y0, t0 = performance.now();
  const paso = () => { const k = Math.min(1, (performance.now() - t0) / ms); scrollTo({ top: y0 + d * e(k), behavior: 'instant' }); if (k < 1) requestAnimationFrame(paso); else ok(); }; requestAnimationFrame(paso); }), [y, ms]);
const yDe = (l, arriba) => l.evaluate((el, a) => el.getBoundingClientRect().top + scrollY - a, arriba);

// Un trozo: los fotogramas que da la pantalla, con su hora
const cdp = await ctx.newCDPSession(p); let fotos = [], on = false; const trozos = [];
cdp.on('Page.screencastFrame', ({ data, metadata, sessionId }) => { if (on) fotos.push({ t: metadata.timestamp, data }); cdp.send('Page.screencastFrameAck', { sessionId }).catch(() => {}); });
const graba = async (nombre, fn) => {
  fotos = []; on = true; await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 95, maxWidth: W * ESC, maxHeight: H * ESC, everyNthFrame: 1 });
  while (!fotos.length) await espera(20); const t0 = fotos[0].t; await fn(); const fin = Date.now() / 1000; on = false; await cdp.send('Page.stopScreencast').catch(() => {});
  const dir = `${OUT}/.b-${nombre}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); let lista = 'ffconcat version 1.0\n';
  fotos.forEach((f, i) => { const n = `f${String(i).padStart(5, '0')}.jpg`; fs.writeFileSync(`${dir}/${n}`, Buffer.from(f.data, 'base64')); lista += `file '${n}'\nduration ${Math.max(.001, (fotos[i + 1]?.t ?? fin) - f.t).toFixed(4)}\n`; });
  lista += `file 'f${String(fotos.length - 1).padStart(5, '0')}.jpg'\n`; fs.writeFileSync(`${dir}/lista.txt`, lista); trozos.push(`${dir}/lista.txt`);
  console.log(`${nombre}: ${(fin - t0).toFixed(1)} s, ${(fotos.length / (fin - t0)).toFixed(0)} fotogramas por segundo`);
};

// Preparación, sin grabar: entrar, cerrar la celebración y los avisos de primera vez (con sus propias equis), como los cierra cualquiera
await p.goto('http://localhost:4193/?demo=esencial'); await p.getByRole('button', { name: /Tomás/ }).first().click(); await p.locator('nav.tabs').waitFor({ timeout: 30000 }); await espera(1200);
const ventanas = async () => { for (let i = 0; i < 8; i++) { const x = p.locator('[aria-modal="true"] button:has-text("Seguir"), [aria-modal="true"] button:has-text("Cerrar"), [aria-modal="true"] button:has-text("Vale"), [aria-modal="true"] .hoja-cerrar').first(); if (!(await visible(x))) break; await x.click().catch(() => {}); await espera(600); } };
await ventanas(); await espera(1500); await ventanas(); for (let i = 0; i < 40 && await visible(p.locator('.toast').first()); i++) await espera(250);
const equis = async txt => { const t = p.getByText(txt).first(); if (await visible(t)) await t.locator('xpath=ancestor::*[.//button][1]').locator('button').last().click().catch(() => {}); await espera(450); };
await equis('Esta lista es lo que te toca hoy'); await equis('Esta semana estoy en un congreso');
// En el navegador de pruebas no hay avisos del móvil: fuera ese panel, que en un móvil con avisos no sale
const sinAviso = () => p.evaluate(() => { for (const el of document.querySelectorAll('strong')) if (/No te está llegando ningún aviso/.test(el.textContent)) { const c = el.closest('section, article, .panel'); if (c) c.style.display = 'none'; } });
const pestana = n => p.locator('nav.tabs').first().getByText(n, { exact: true });
await sinAviso(); await desliza(0, 50); await espera(400); await pestana('Progreso').click(); await espera(1200); await equis('Esto se rellena solo'); 
// 3. Progreso y vuelta a Hoy (se graba antes que la sesión, para que Hoy salga igual al principio y al final)
await p.evaluate(() => scrollTo(0, 0)); await espera(1500);
await graba('3-progreso', async () => { await espera(900); await desliza(await yDe(p.getByText('Destacados', { exact: true }).first(), 130), 1000); await espera(1300); await pestana('Hoy').click(); await espera(2900); });   // Hoy escribe su rótulo al entrar: hay que dejarle acabar para que el final sea igual que el principio
await sinAviso(); await desliza(0, 50); await espera(1500);

// 1. Hoy: lo que toca, y a la portada de la sesión
const dia = p.locator('main').getByText('Tu día', { exact: true }).first();
await graba('1-hoy', async () => {
  await espera(500); await desliza(await yDe(dia, 330), 1000); await espera(1100); await desliza(0, 800); await espera(200);
  await p.getByRole('button', { name: /Empezar sesión/ }).first().click(); await espera(1700);
  await p.locator('.portada-vista').getByRole('button', { name: /^\s*Empezar\s*$/ }).last().click(); await espera(260);
});
await espera(1600);
await cierra(p.getByRole('button', { name: 'Entendido', exact: true }).first(), p.getByRole('button', { name: 'Ahora no', exact: true }).first()); await equis('¿Se oye bien el sonido?'); await equis('Desliza una serie a la derecha');
const ej = p.locator('article.ejercicio, .sesion-vista .ejercicio').first(), fila = ej.locator('.serie[data-n="1"]');
await desliza(await yDe(ej, 178), 60); await espera(1500);

// 2. La sesión: el ejercicio y la primera serie, apuntada
await graba('2-serie', async () => {
  await espera(900); await desliza(await yDe(fila, 430), 900); await espera(500);
  await ej.getByRole('button', { name: 'Marcar la serie 1 como hecha' }).click(); await espera(2100);
});
if (process.env.FBE_MIRA) console.log('cabecera de la sesión:', await p.evaluate(() => { const h = [...document.querySelectorAll('h1,h2,strong,b')].find(x => x.textContent.trim() === 'Día 1' && x.getBoundingClientRect().top < 120); const f = h.parentElement.parentElement; return JSON.stringify({ alto: h.getBoundingClientRect().height, ancho: h.parentElement.getBoundingClientRect().width, vecinos: [...f.children].map(c => [(c.getAttribute('aria-label') || c.className || c.tagName).toString().slice(0, 40), Math.round(c.getBoundingClientRect().width)]) }); }));
await b.close(); srv.close();

// Montaje: Hoy -> sesión -> Progreso, con un fundido corto entre trozos, a 480 x 1040 y 30 fps, sin sonido y listo para empezar sin bajarse entero
const [prog, hoy, serie] = trozos, F = .24;
const orden = [hoy, serie, prog], D = orden.map(l => fs.readFileSync(l, 'utf8').match(/duration ([\d.]+)/g).reduce((a, x) => a + +x.slice(9), 0)), base = '[IN]fps=30,scale=480:1040:flags=lanczos:in_range=full:out_range=tv,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30';
const fc = orden.map((_, i) => base.replace('IN', `${i}:v`) + `,trim=duration=${D[i].toFixed(3)}[v${i}]`).join(';') + `;[v0][v1]xfade=transition=fade:duration=${F}:offset=${(D[0] - F).toFixed(3)}[x];[x][v2]xfade=transition=fade:duration=${F}:offset=${(D[0] + D[1] - 2 * F).toFixed(3)}[o]`;
const sal = `${OUT}/esencial-bucle`, r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', ...orden.flatMap(l => ['-f', 'concat', '-safe', '0', '-i', l]), '-filter_complex', fc, '-map', '[o]', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-preset', 'slow', '-crf', '24', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', `${sal}.mp4`], { encoding: 'utf8' });
if (r.status) { console.log(r.stderr); process.exit(1); }
spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', `${sal}.mp4`, '-frames:v', '1', '-update', '1', '-q:v', '3', `${sal}.jpg`]);
console.log(`esencial-bucle.mp4: ${(D[0] + D[1] + D[2] - 2 * F).toFixed(1)} s, ${Math.round(fs.statSync(`${sal}.mp4`).size / 1024)} KB`);
