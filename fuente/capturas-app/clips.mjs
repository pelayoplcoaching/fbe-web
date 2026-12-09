// Clips de vídeo de la demo de FBE Esencial para el vídeo del 3/1/2027 (solo lectura: sirve dist/ en local).
// Graba la pantalla del móvil con el screencast de Chromium (1170 × 2532, como un iPhone 13) y la pasa a MP4
// (H.264, 30 fps) con ffmpeg. Cada toque deja un círculo suave, para que se vea dónde se pulsa.
// Uso (desde la carpeta de la app, con dist/ construido): node clips.mjs [todo|marina|tomas]
let pw; try { pw = await import('playwright'); } catch { pw = await import('/opt/npm-tools/node_modules/playwright/index.mjs'); }
const { chromium, devices } = pw;
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';

const DIST = path.resolve(process.env.FBE_APP_DIST || 'dist'), OUT = process.env.FBE_OUT || '/tmp/clips';
const ESC = +(process.env.FBE_ESCALA || 3), FPS = +(process.env.FBE_FPS || 30), W = 390, H = 844;
// La app instalada en un iPhone deja sitio arriba (hora y batería) y abajo (la raya de inicio): se imita sirviendo
// el CSS con esos huecos (47 y 34 px) en lugar de env(safe-area-inset-*), que en el navegador vale 0
const ARRIBA = process.env.FBE_SIN_HUECOS ? 0 : 47, ABAJO = process.env.FBE_SIN_HUECOS ? 0 : 34;
fs.mkdirSync(OUT, { recursive: true });

const T = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.wasm': 'application/wasm', '.mp3': 'audio/mpeg', '.binarypb': 'application/octet-stream', '.data': 'application/octet-stream' };
const huecos = (s) => s.replace(/env\(\s*safe-area-inset-top\s*(,[^()]*(\([^()]*\))?[^()]*)?\)/g, `${ARRIBA}px`).replace(/env\(\s*safe-area-inset-bottom\s*(,[^()]*(\([^()]*\))?[^()]*)?\)/g, `${ABAJO}px`);
const srv = http.createServer((q, r) => {
  let u = decodeURIComponent(q.url.split('?')[0]); if (u.endsWith('/')) u += 'index.html';
  const f = path.join(DIST, u), ext = path.extname(f);
  fs.readFile(f, (e, d) => {
    if (e) { r.writeHead(404); r.end(); return; }
    if (ext === '.css' || ext === '.js' || ext === '.html') d = Buffer.from(huecos(d.toString('utf8')));
    r.writeHead(200, { 'content-type': T[ext] || 'application/octet-stream' }); r.end(d);
  });
}).listen(4191);
const base = 'http://localhost:4191';
const b = await chromium.launch();
const espera = (ms) => new Promise((ok) => setTimeout(ok, ms));

// Lo que se pone en cada página: sin la banda «Demo», sin la tarjeta de aniversario, y el círculo de cada toque
const PREPARA = (css) => {
  try { localStorage.setItem('fbe-escena-200', '1'); localStorage.setItem('fbe-avisos-apilados', '0'); } catch {}
  const pon = () => { if (document.getElementById('cap-css')) return; const st = document.createElement('style'); st.id = 'cap-css'; st.textContent = css; (document.head || document.documentElement).appendChild(st); };
  document.addEventListener('DOMContentLoaded', pon);
  addEventListener('pointerdown', (e) => {
    pon(); const d = document.createElement('div'); d.className = 'cap-toque';
    d.style.left = `${e.clientX}px`; d.style.top = `${e.clientY}px`; document.documentElement.appendChild(d);
    setTimeout(() => d.remove(), 900);
  }, true);
};
const CSS = '.banda-demo,section.aniversario{display:none!important}'
  + '.cap-toque{position:fixed;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;pointer-events:none;z-index:2147483647;'
  + 'background:radial-gradient(circle,rgba(255,255,255,.78) 0 34%,rgba(255,255,255,.38) 35% 66%,rgba(255,255,255,0) 67%);'
  + 'box-shadow:0 0 0 1.5px rgba(76,52,200,.38),0 3px 12px rgba(20,10,60,.22);animation:cap-toque .6s cubic-bezier(.2,.7,.3,1) forwards}'
  + '@keyframes cap-toque{0%{opacity:0;transform:scale(.5)}16%{opacity:1;transform:scale(1)}55%{opacity:.9;transform:scale(1.04)}100%{opacity:0;transform:scale(1.3)}}'
  + (process.env.FBE_SIN_TOQUES ? '.cap-toque{display:none!important}' : '');

const nuevo = async () => {
  const ctx = await b.newContext({ ...devices['iPhone 13'], viewport: { width: W, height: H }, deviceScaleFactor: ESC, locale: 'es-ES', timezoneId: 'Europe/Madrid', reducedMotion: 'no-preference', colorScheme: 'light' });
  await ctx.clock.install({ time: new Date('2027-01-11T10:00:00+01:00') });
  await ctx.addInitScript(PREPARA, CSS);
  const p = await ctx.newPage(); p.setDefaultTimeout(15000); return { ctx, p };
};
const sinAvisoNotis = (p) => p.evaluate(() => {
  for (const el of document.querySelectorAll('strong')) if (/No te está llegando ningún aviso/.test(el.textContent)) { const c = el.closest('section, article, .panel'); if (c) c.style.display = 'none'; }
});
const cerrar = async (p) => { for (let i = 0; i < 6; i++) { const x = p.locator('[aria-modal="true"] button:has-text("Seguir"), [aria-modal="true"] button:has-text("Cerrar"), [aria-modal="true"] button:has-text("Vale"), [aria-modal="true"] .hoja-cerrar').first(); if (await x.isVisible().catch(() => false)) { await x.click().catch(() => {}); await espera(450); } else break; } };
const entrar = async (p, quien) => {
  await p.goto(`${base}/?demo=esencial`);
  await p.getByRole('button', { name: quien }).first().click();
  await p.locator('nav.tabs').waitFor({ timeout: 30000 }); await espera(800);
  const bv = p.locator('.bienvenida');
  if (await bv.isVisible().catch(() => false)) { for (let i = 0; i < 3; i++) { await bv.getByRole('button', { name: /Siguiente/ }).click().catch(() => {}); await espera(250); } await bv.getByRole('button', { name: /Saltar|Empezar|Vamos|Listo/ }).first().click().catch(() => {}); await espera(500); }
  await cerrar(p); await sinAvisoNotis(p);
};

// Movimiento suave (como un dedo): la página entera o una caja con scroll
const desliza = (p, y, ms = 1000) => p.evaluate(([y, ms]) => new Promise((ok) => {
  const e = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2), y0 = scrollY, max = document.documentElement.scrollHeight - innerHeight;
  const d = Math.max(0, Math.min(y, max)) - y0, t0 = performance.now();
  const paso = () => { const k = Math.min(1, (performance.now() - t0) / ms); scrollTo({ top: y0 + d * e(k), behavior: 'instant' }); if (k < 1) requestAnimationFrame(paso); else ok(); };
  requestAnimationFrame(paso);
}), [y, ms]);
// Lleva un elemento a «arriba» px del borde de arriba de la pantalla, deslizando
const llevaA = async (p, loc, arriba = 120, ms = 1000) => { const y = await loc.evaluate((el, a) => el.getBoundingClientRect().top + scrollY - a, arriba); await desliza(p, y, ms); };
// Dentro de una hoja: la caja con scroll que contiene al elemento
const llevaEnCaja = (loc, arriba = 140, ms = 700) => loc.evaluate((el, [a, ms]) => new Promise((ok) => {
  let c = el.parentElement; while (c && !(c.scrollHeight > c.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(c).overflowY))) c = c.parentElement;
  if (!c) return ok();
  const e = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2), y0 = c.scrollTop, cr = c.getBoundingClientRect();
  const fin = Math.max(0, Math.min(c.scrollHeight - c.clientHeight, y0 + el.getBoundingClientRect().top - cr.top - a)), t0 = performance.now();
  if (Math.abs(fin - y0) < 3) return ok();
  const paso = () => { const k = Math.min(1, (performance.now() - t0) / ms); c.scrollTop = y0 + (fin - y0) * e(k); if (k < 1) requestAnimationFrame(paso); else ok(); };
  requestAnimationFrame(paso);
}), [arriba, ms]);
const toca = async (loc, pausa = 420) => { await loc.click(); await espera(pausa); };

// La grabadora: el screencast de Chromium da un fotograma cada vez que cambia la pantalla, con su hora; al parar,
// ffmpeg los pasa a 30 fotogramas por segundo (repite el último mientras no cambia nada)
const marcas = {};
async function grabadora(ctx, p) {
  const cdp = await ctx.newCDPSession(p);
  let fotos = [], on = false, t0 = 0, nombre = '';
  cdp.on('Page.screencastFrame', ({ data, metadata, sessionId }) => { if (on) fotos.push({ t: metadata.timestamp, data }); cdp.send('Page.screencastFrameAck', { sessionId }).catch(() => {}); });
  return {
    async empezar(n) {
      nombre = n; fotos = []; on = true; marcas[n] = {};
      await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 93, maxWidth: W * ESC, maxHeight: H * ESC, everyNthFrame: 1 });
      // un cambio mínimo para que llegue el primer fotograma aunque la pantalla esté quieta
      await p.evaluate(() => { const d = document.createElement('div'); d.style.cssText = 'position:fixed;left:0;top:0;width:1px;height:1px;opacity:.01;pointer-events:none'; document.body.appendChild(d); requestAnimationFrame(() => requestAnimationFrame(() => d.remove())); });
      const ini = Date.now(); while (!fotos.length && Date.now() - ini < 3000) await espera(20);
      t0 = fotos[0]?.t ?? Date.now() / 1000;
    },
    marca(m) { marcas[nombre][m] = +(Date.now() / 1000 - t0).toFixed(2); },
    async parar(cola = 700) {
      await espera(cola); const fin = Date.now() / 1000; on = false;
      await cdp.send('Page.stopScreencast').catch(() => {});
      const lista = fotos.slice(); marcas[nombre].dura = +(fin - t0).toFixed(2);
      codifica(nombre, lista, fin);
    },
  };
}
function codifica(nombre, fotos, fin) {
  if (!fotos.length) { console.log('sin fotogramas:', nombre); return; }
  const dir = fs.mkdtempSync(path.join(OUT, '.f-')); let lista = 'ffconcat version 1.0\n';
  fotos.forEach((f, i) => {
    const n = `f${String(i).padStart(6, '0')}.jpg`; fs.writeFileSync(path.join(dir, n), Buffer.from(f.data, 'base64'));
    lista += `file '${n}'\nduration ${Math.max(0.001, (fotos[i + 1]?.t ?? fin) - f.t).toFixed(4)}\n`;
  });
  lista += `file 'f${String(fotos.length - 1).padStart(6, '0')}.jpg'\n`;
  fs.writeFileSync(path.join(dir, 'lista.txt'), lista);
  const sal = path.join(OUT, `${nombre}.mp4`);
  spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(dir, 'lista.txt'), '-vf', `fps=${FPS},scale=${W * ESC}:${H * ESC}:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-movflags', '+faststart', sal], { stdio: 'inherit' });
  const dur = (fin - fotos[0].t).toFixed(1);
  console.log(`clip ${nombre}: ${fotos.length} fotogramas en ${dur} s (${(fotos.length / dur).toFixed(0)} por segundo de media)`);
  fs.rmSync(dir, { recursive: true, force: true });
}

const que = process.argv[2] || 'todo';
if (que === 'todo' || que === 'marina') {
  const { ctx, p } = await nuevo(); const g = await grabadora(ctx, p);
  await entrar(p, /Marina/);
  // Los tres primeros pasos del cuestionario, sin grabar
  const hero = p.locator('section.hero-espera'); await hero.first().waitFor();
  await hero.getByRole('button', { name: /Empezar|Seguir/ }).click();
  const hoja = p.locator('[aria-modal="true"]').last();
  await hoja.getByRole('button', { name: 'Siguiente' }).waitFor();
  await hoja.locator('.opciones button, [role="group"] button').first().click();
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await espera(400);
  const g2 = hoja.locator('[role="group"]'); for (let i = 0; i < await g2.count(); i++) await g2.nth(i).locator('button').first().click().catch(() => {});
  await hoja.getByRole('group', { name: 'Días a la semana' }).getByRole('button', { name: '2', exact: true }).click().catch(() => {});
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await espera(400);
  await hoja.locator('[role="group"]').first().locator('button').first().click().catch(() => {});
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await espera(1200);

  // 1 · El cuestionario de salud: «No» a cada pregunta, enviar y el resultado
  await g.empezar('1-cuestionario-salud'); await espera(1100);
  const g4 = hoja.locator('[role="group"]');
  for (let i = 0; i < await g4.count(); i++) {
    const grupo = g4.nth(i);
    const no = grupo.getByRole('button', { name: /^No$/ }), ninguna = grupo.locator('label.ninguna');
    if (!(await no.count()) && !(await ninguna.count())) continue;
    await llevaEnCaja(grupo, 150, 650); await espera(250);
    if (i === 0) g.marca('primer-no');
    if (await no.count()) await toca(no.first(), 520); else await toca(ninguna.first(), 520);
  }
  g.marca('ultimo-no'); await espera(500);
  await toca(hoja.getByRole('button', { name: 'Siguiente' }), 1300);
  g.marca('enviar');
  await toca(hoja.getByRole('button', { name: 'Enviar', exact: true }), 300);
  const fin = p.locator('[aria-modal="true"]').last(); await fin.getByRole('button', { name: 'Hecho' }).waitFor();
  g.marca('resultado'); await espera(2600);
  await g.parar(300);
  await fin.getByRole('button', { name: 'Hecho' }).click(); await cerrar(p);
  await p.waitForFunction(() => /Día 1/.test(document.querySelector('.hero-dia')?.textContent || ''), null, { timeout: 20000 });
  await sinAvisoNotis(p); await p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await espera(1500);

  // 2 · La semana 1: la bienvenida, los cinco ejercicios con «Te sobran 4-5» y la portada del Día 1
  await g.empezar('2-semana-1'); await espera(1600);
  const lista = p.getByText('Lo que vas a hacer').first();
  g.marca('baja'); await llevaA(p, lista, ARRIBA + 108, 1700);
  g.marca('ejercicios'); await espera(2600);
  g.marca('empezar'); await toca(p.getByRole('button', { name: /Empezar/ }).last(), 300);
  await p.locator('.portada-vista').waitFor({ timeout: 10000 }).catch(() => {});
  g.marca('portada'); await espera(2600);
  await g.parar(300);

  // Entrar en la sesión y dejar el primer ejercicio abierto, sin grabar
  const portada = p.locator('.portada-vista');
  if (await portada.isVisible().catch(() => false)) await portada.getByRole('button', { name: /^\s*Empezar\s*$/ }).last().click();
  await p.locator('article.ejercicio, .enfoque').first().waitFor(); await espera(900); await cerrar(p);
  for (const n of ['Entendido', 'Ahora no']) { const x = p.getByRole('button', { name: n, exact: true }).first(); if (await x.isVisible().catch(() => false)) { await x.click().catch(() => {}); await espera(400); } }
  const sonido = p.getByText('¿Se oye bien el sonido?').first();
  if (await sonido.isVisible().catch(() => false)) { const c = sonido.locator('xpath=ancestor::*[self::div or self::section][1]').locator('button').last(); await c.click().catch(() => {}); await espera(400); }
  const ej = p.locator('.sesion-vista .ejercicio, article.ejercicio').first();
  const cab = ej.locator('.ejercicio-cab');
  if (await cab.count() && await cab.getAttribute('aria-expanded') !== 'true') await cab.click().catch(() => {});
  await ej.locator('.ejercicio-cuerpo').waitFor({ timeout: 5000 }).catch(() => {});
  // la pista de «desliza la serie» se cierra (sale una vez)
  const pista = p.locator('.pista .pista-cerrar').first();
  if (await pista.isVisible().catch(() => false)) { await pista.click().catch(() => {}); await espera(600); }
  // se abre y se cierra el teclado una vez: la app deja la fila de la serie arriba, y al grabar no hay salto
  const kg0 = ej.locator('.serie[data-n="1"] .celda-kg input');
  await kg0.click(); await espera(900);
  await p.locator('.teclado-serie').getByRole('button', { name: 'Ocultar el teclado' }).click().catch(() => {});
  await espera(1400);

  // 3 · Apuntar kilos: 40 kg, 12 repeticiones, cuántas te sobraban, serie hecha y el descanso
  await g.empezar('3-apuntar-kilos'); await espera(1100);
  const kg = ej.locator('.serie[data-n="1"] .celda-kg input');
  g.marca('kg'); await toca(kg, 650);
  const tecla = (t) => p.locator('.teclado-serie button.tecla', { hasText: new RegExp(`^${t}$`) }).first();
  await toca(tecla('4'), 380); await toca(tecla('0'), 520);
  await toca(p.locator('.teclado-serie button.tecla-siguiente').first(), 600);
  g.marca('reps'); await toca(tecla('1'), 380); await toca(tecla('2'), 560);
  await toca(p.locator('.teclado-serie button.tecla-siguiente').first(), 750);
  const rpe = p.locator('.teclado-rpe button.tecla[data-esf="6"]').first();
  if (await rpe.isVisible().catch(() => false)) { g.marca('sobran'); await toca(rpe, 750); }
  const sig = p.locator('.teclado-serie button.tecla-siguiente').first();
  g.marca('hecha');
  if (await sig.isVisible().catch(() => false)) await toca(sig, 400);
  else await toca(ej.getByRole('button', { name: 'Marcar la serie 1 como hecha' }), 400);
  g.marca('descanso'); await espera(2800);
  await g.parar(300);
  fs.writeFileSync(`${OUT}/sesion.html`, await p.content());
  await ctx.close();
}
if (que === 'todo' || que === 'tomas') {
  const { ctx, p } = await nuevo(); const g = await grabadora(ctx, p);
  await entrar(p, /Tomás/);
  const t = p.locator('.tarjeta-marcas'); await t.waitFor({ timeout: 15000 });
  // que se vaya el aviso de «Tu plan desde la semana 5 ya está listo» antes de grabar
  for (let i = 0; i < 40 && await p.locator('.toast').first().isVisible().catch(() => false); i++) await espera(250);
  await sinAvisoNotis(p);
  await t.evaluate((el) => el.scrollIntoView({ block: 'start', behavior: 'instant' })); await p.evaluate((a) => scrollBy({ top: -(a + 150), behavior: 'instant' }), ARRIBA);
  await espera(1200);

  // 4 · Tus marcas de la semana 4
  await g.empezar('4-tus-marcas'); await espera(1300);
  g.marca('ver'); await toca(t.getByRole('button', { name: 'Ver tus marcas' }), 300);
  const h = p.locator('[aria-modal="true"]').last(); await h.locator('.lista-marcas li').first().waitFor();
  g.marca('marcas'); await espera(3600);
  await g.parar(300);
  await cerrar(p); await espera(600);

  // 5 · La semana 5: la app le prepara la semana con sus marcas
  await p.waitForFunction(() => /Novato 2 días/.test(document.querySelector('.hero-dia')?.textContent || ''), null, { timeout: 20000 }).catch(() => {});
  await sinAvisoNotis(p); await p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await espera(1400);
  await g.empezar('5-semana-5'); await espera(2200);
  const lec = p.locator('.leccion-esencial').first();
  if (await lec.count()) { g.marca('baja'); await llevaA(p, lec, ARRIBA + 90, 1500); await espera(2600); }
  await g.parar(300);
  await ctx.close();
}
fs.writeFileSync(`${OUT}/marcas.json`, JSON.stringify(marcas, null, 1));
console.log(JSON.stringify(marcas));
await b.close(); srv.close();
