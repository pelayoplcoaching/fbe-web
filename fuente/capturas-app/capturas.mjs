// Capturas de la demo de FBE Esencial para el vídeo del 3/1 (solo lectura: sirve dist/ en local).
let pw; try { pw = await import('playwright'); } catch { pw = await import('/opt/npm-tools/node_modules/playwright/index.mjs'); }
const { chromium, devices } = pw;
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const DIST = path.resolve(process.env.FBE_APP_DIST || 'dist'), OUT = process.env.FBE_OUT || '/tmp/capturas';
const T = { '.html':'text/html; charset=utf-8', '.js':'text/javascript', '.mjs':'text/javascript', '.css':'text/css', '.json':'application/json', '.webmanifest':'application/manifest+json', '.svg':'image/svg+xml', '.png':'image/png', '.webp':'image/webp', '.jpg':'image/jpeg', '.woff2':'font/woff2', '.wasm':'application/wasm', '.mp3':'audio/mpeg', '.binarypb':'application/octet-stream', '.data':'application/octet-stream' };
const srv = http.createServer((q, r) => { let u = decodeURIComponent(q.url.split('?')[0]); if (u.endsWith('/')) u += 'index.html'; const f = path.join(DIST, u); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(4190);
const base = 'http://localhost:4190';
const b = await chromium.launch();
const nuevo = async () => {
  const ctx = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: +(process.env.FBE_ALTO || 844) }, deviceScaleFactor: 3, locale: 'es-ES', timezoneId: 'Europe/Madrid', reducedMotion: 'reduce', colorScheme: 'light' });
  await ctx.clock.install({ time: new Date('2027-01-11T10:00:00+01:00') });
  await ctx.addInitScript(() => { try { localStorage.setItem('fbe-escena-200', '1'); localStorage.setItem('fbe-avisos-apilados', '0'); } catch {} });
  const p = await ctx.newPage(); p.setDefaultTimeout(15000); return { ctx, p };
};
const limpia = (p) => p.evaluate(() => {
  if (!document.getElementById('cap-css')) { const st = document.createElement('style'); st.id = 'cap-css'; st.textContent = '.banda-demo,section.aniversario{display:none!important}'; document.head.appendChild(st); }
  for (const el of document.querySelectorAll('strong')) if (/No te está llegando ningún aviso/.test(el.textContent)) { const c = el.closest('section, article, .panel'); if (c) c.style.display = 'none'; }
});
const foto = async (p, n) => { await limpia(p); await p.waitForTimeout(700); await p.screenshot({ path: `${OUT}/${n}.png` }); console.log('captura', n); };
const cerrar = async (p) => { for (let i = 0; i < 6; i++) { const x = p.locator('[aria-modal="true"] button:has-text("Seguir"), [aria-modal="true"] button:has-text("Cerrar"), [aria-modal="true"] button:has-text("Vale"), [aria-modal="true"] .hoja-cerrar').first(); if (await x.isVisible().catch(() => false)) { await x.click().catch(() => {}); await p.waitForTimeout(400); } else break; } };
const entrar = async (p, quien) => {
  await p.goto(`${base}/?demo=esencial`);
  await p.getByRole('button', { name: quien }).first().click();
  await p.locator('nav.tabs').waitFor({ timeout: 30000 }); await p.waitForTimeout(800);
  const bv = p.locator('.bienvenida');
  if (await bv.isVisible().catch(() => false)) { for (let i = 0; i < 3; i++) { await bv.getByRole('button', { name: /Siguiente/ }).click().catch(() => {}); await p.waitForTimeout(250); } await bv.getByRole('button', { name: /Saltar|Empezar|Vamos|Listo/ }).first().click().catch(() => {}); await p.waitForTimeout(500); }
  await cerrar(p);
};
const que = process.argv[2] || 'todo';
if (que === 'todo' || que === 'marina') {
  const { ctx, p } = await nuevo();
  await entrar(p, /Marina/);
  const hero = p.locator('section.hero-espera'); await hero.first().waitFor();
  await foto(p, '00-hoy-antes');
  await hero.getByRole('button', { name: /Empezar|Seguir/ }).click();
  const hoja = p.locator('[aria-modal="true"]').last();
  await hoja.getByRole('button', { name: 'Siguiente' }).waitFor();
  await hoja.locator('.opciones button, [role="group"] button').first().click();
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await p.waitForTimeout(400);
  const g2 = hoja.locator('[role="group"]'); for (let i = 0; i < await g2.count(); i++) await g2.nth(i).locator('button').first().click().catch(() => {});
  await hoja.getByRole('group', { name: 'Días a la semana' }).getByRole('button', { name: '2', exact: true }).click().catch(() => {});
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await p.waitForTimeout(400);
  await hoja.locator('[role="group"]').first().locator('button').first().click().catch(() => {});
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await p.waitForTimeout(600);
  await foto(p, '01-salud-vacio');
  const g4 = hoja.locator('[role="group"]');
  for (let i = 0; i < await g4.count(); i++) { const g = g4.nth(i); if (await g.getByRole('button', { name: /^No$/ }).count()) await g.getByRole('button', { name: /^No$/ }).click(); if (await g.locator('label.ninguna input').count()) await g.locator('label.ninguna input').check(); }
  await hoja.evaluate((el) => { el.querySelectorAll('*').forEach((x) => { if (x.scrollTop) x.scrollTop = 0; }); el.scrollTop = 0; });
  await foto(p, '01-salud-contestado');
  await hoja.getByRole('button', { name: 'Siguiente' }).click(); await p.waitForTimeout(500);
  await hoja.getByRole('button', { name: 'Enviar', exact: true }).click();
  const fin = p.locator('[aria-modal="true"]').last(); await fin.getByRole('button', { name: 'Hecho' }).waitFor();
  await foto(p, '01b-cribado-resultado');
  await fin.getByRole('button', { name: 'Hecho' }).click(); await cerrar(p);
  await p.waitForFunction(() => /Día 1/.test(document.querySelector('.hero-dia')?.textContent || ''), null, { timeout: 20000 });
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(500);
  await foto(p, '02-hoy-semana1');
  const lista = p.getByText('Lo que vas a hacer').first();
  if (await lista.count()) { await limpia(p); await lista.evaluate((el) => el.scrollIntoView({ block: 'start' })); await p.evaluate(() => window.scrollBy(0, -66)); await foto(p, '02a-hoy-lo-que-vas-a-hacer'); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(300);
  await p.getByRole('button', { name: /Empezar sesión/ }).first().click();
  const portada = p.locator('.portada-vista');
  if (await portada.waitFor({ timeout: 10000 }).then(() => true).catch(() => false)) {
    await foto(p, '02b-sesion-portada');
    await portada.getByRole('button', { name: /^\s*Empezar\s*$/ }).last().click();
  }
  await p.locator('article.ejercicio, .enfoque').first().waitFor();
  await p.waitForTimeout(800); await cerrar(p);
  for (const n of ['Entendido', 'Ahora no']) { const x = p.getByRole('button', { name: n, exact: true }).first(); if (await x.isVisible().catch(() => false)) { await x.click().catch(() => {}); await p.waitForTimeout(400); } }
  const xs = p.locator('button[aria-label*="Cerrar"], button[aria-label*="Quitar"]').filter({ hasNot: p.locator('xx') });
  const sonido = p.getByText('¿Se oye bien el sonido?').first();
  if (await sonido.isVisible().catch(() => false)) { const c = sonido.locator('xpath=ancestor::*[self::div or self::section][1]').locator('button').last(); await c.click().catch(() => {}); await p.waitForTimeout(400); }
  const ej = p.locator('.sesion-vista .ejercicio, article.ejercicio').first();
  await ej.scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, -90));
  await foto(p, '02c-sesion-ejercicio');
  const cab = ej.locator('.ejercicio-cab');
  if (await cab.count() && await cab.getAttribute('aria-expanded') !== 'true') await cab.click().catch(() => {});
  await ej.locator('.ejercicio-cuerpo').waitFor({ timeout: 5000 }).catch(() => {});
  await ej.scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, -90));
  const kg = ej.locator('.serie[data-n="1"] .celda-kg input'), rp = ej.locator('.serie[data-n="1"] .celda-reps input');
  await kg.fill('40').catch(() => {}); await rp.fill('12').catch(() => {});
  await kg.click().catch(() => {}); await p.waitForTimeout(500);
  await foto(p, '03-apuntar-kilos-teclado');
  await p.locator('.teclado-serie').getByRole('button', { name: 'Ocultar el teclado' }).click().catch(() => {});
  await ej.getByRole('button', { name: 'Marcar la serie 1 como hecha' }).click().catch(() => {});
  await p.waitForTimeout(900);
  const tmp = p.locator('.temporizador');
  await foto(p, '03b-serie-hecha');
  if (await tmp.count()) { await tmp.getByRole('button', { name: /^(Saltar|Cerrar)$/ }).first().click().catch(() => {}); }
  await ej.scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, -90));
  await foto(p, '03c-serie-hecha-lista');
  fs.writeFileSync(`${OUT}/sesion.html`, await p.content());
  await ctx.close();
}
if (que === 'todo' || que === 'tomas') {
  const { ctx, p } = await nuevo();
  await entrar(p, /Tomás/);
  const t = p.locator('.tarjeta-marcas');
  if (await t.waitFor({ timeout: 15000 }).then(() => true).catch(() => false)) {
    await limpia(p); await t.evaluate((el) => el.scrollIntoView({ block: 'start' })); await p.evaluate(() => window.scrollBy(0, -76));
    await foto(p, '04a-tarjeta-marcas');
    await t.getByRole('button', { name: 'Ver tus marcas' }).click();
    const h = p.locator('[aria-modal="true"]').last(); await h.locator('.lista-marcas li').first().waitFor();
    await foto(p, '04-tus-marcas');
    await cerrar(p);
  }
  await p.waitForFunction(() => /Novato 2 días/.test(document.querySelector('.hero-dia')?.textContent || ''), null, { timeout: 20000 }).catch(() => {});
  await limpia(p); await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(500);
  await foto(p, '05-semana5-hoy');
  const lec = p.locator('.leccion-esencial');
  if (await lec.count()) { await limpia(p); await lec.evaluate((el) => el.scrollIntoView({ block: 'start' })); await p.evaluate(() => window.scrollBy(0, -76)); await foto(p, '05a-semana5-desde-aqui'); }
  await p.locator('.tab', { hasText: 'Progreso' }).click(); await p.waitForTimeout(1500); await cerrar(p);
  await limpia(p); await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(600);
  await foto(p, '06-progreso');
  fs.writeFileSync(`${OUT}/progreso.html`, await p.content());
  const dest = p.getByRole('heading', { name: 'Destacados' }).first();
  if (await dest.count()) { await dest.evaluate((el) => el.scrollIntoView({ block: 'start' })); await p.evaluate(() => window.scrollBy(0, -58)); await foto(p, '06a-progreso-destacados'); }
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(300);
  await p.getByRole('tab', { name: 'Fuerza' }).first().click().catch(async () => { await p.getByText('Fuerza', { exact: true }).first().click(); });
  await p.waitForTimeout(1200); await limpia(p); await foto(p, '06b-progreso-fuerza');
  for (const y of [450, 900]) { await p.evaluate((v) => window.scrollTo(0, v), y); await foto(p, `06b-progreso-fuerza-${y}`); }
  await ctx.close();
}
await b.close(); srv.close();
