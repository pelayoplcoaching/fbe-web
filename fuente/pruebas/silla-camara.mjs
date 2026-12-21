// La silla con la cámara (21/12/2026): la cuenta con posturas inventadas (de lado, de frente, con ruido y trampas), los percentiles,
// el cronómetro a mano, y la cámara de mentira de Chromium con dos ilustraciones de la web (el detector carga de /postura y ve a la persona).
import { chromium, servir, RAIZ, SALIDA } from './comun.mjs';
import fs from 'fs'; import { execFileSync } from 'child_process';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const s = await servir(RAIZ, 8143), U = 'http://localhost:8143/silla-camara.html';
let b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' })).newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(U); await p.waitForTimeout(300);
const sim = o => p.evaluate(o => {
  // persona de palitos: fase 0 sentado, 1 de pie; de lado o de frente; la cámara a 20 imágenes por segundo
  const F = window.fbeSilla, E = F.nueva(), w = 480, h = 640, out = [], per = o.per || 1600; let t = 1000, t0 = null, seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647 - .5) * (o.ruido || 0);
  const lm = f => { const L = [...Array(33)].map(() => ({ x: .5, y: .5, visibility: .2 })), tr = 170, th = 140 * (o.muslo || 1), rod = 470, ang = f * Math.PI / 2, caY = rod - Math.sin(ang) * th, caX = 240 - Math.cos(ang) * (o.frente ? 15 : th);
    const pon = (i, x, y, v = .95) => { L[i] = { x: (x + rnd()) / w, y: (y + rnd()) / h, visibility: v }; };
    pon(11, caX, caY - tr); pon(12, caX + (o.frente ? 60 : 4), caY - tr, o.frente ? .95 : .4); pon(23, caX, caY); pon(24, caX + (o.frente ? 50 : 4), caY, o.frente ? .95 : .4); pon(25, 240, rod); pon(26, 244 + (o.frente ? 50 : 0), rod, o.frente ? .95 : .4); pon(27, 240, 610); pon(28, 244, 610, .4); return L; };
  for (; t < 60000; t += 50) {
    let f = 0; if (o.antes && t > 3200 && t < 3900) f = 1;
    if (t0 != null) { const k = (t - t0 - 300) / per; if (k > 0) f = .5 - .5 * Math.cos(Math.min(k, 9) * 2 * Math.PI); if (o.corto) f *= o.corto; }
    const visto = !(o.tapa && t > o.tapa[0] && t < o.tapa[1]); const q = F.paso(E, visto ? F.mide(lm(f), w, h) : null, t); if (q) out.push(q); if (q === 'ya') t0 = t; if (E.f === 'fin') break; }
  return { out, n: E.n, total: E.total, rep: E.rep };
}, o);
let r = await sim({}); const esp = 300 + 4.5 * 1600;
ok(r.n === 5 && Math.abs(r.total - esp) < 500, `de lado: cinco levantadas en ${(r.total / 1000).toFixed(1)} s (lo esperado, ${(esp / 1000).toFixed(1)} o un poco menos)`);
r = await sim({ frente: true, ruido: 8 }); ok(r.n === 5 && Math.abs(r.total - esp) < 500, `de frente y con ruido: ${r.n} en ${(r.total / 1000).toFixed(1)} s`);
r = await sim({ muslo: .8, ruido: 5, per: 2600 }); ok(r.n === 5 && Math.abs(r.total - (300 + 4.5 * 2600)) < 700, `piernas cortas y despacio: ${r.n} en ${(r.total / 1000).toFixed(1)} s`);
r = await sim({ antes: true }); ok(r.out.includes('antes') && r.n === 5, 'si se levanta antes del pitido, espera y vuelve a empezar');
r = await sim({ corto: .55 }); ok(r.n === 0, 'levantarse a medias no cuenta');
r = await sim({ tapa: [2000, 5000] }); ok(r.out.includes('perdido') && r.n === 5, 'si deja de verte, avisa y sigue cuando vuelves');
await p.evaluate(() => { for (const d of document.querySelectorAll('.tool details')) d.open = true; });
const pon = async (seg, edad, sexo) => { await p.fill('#k5-edad', String(edad)); await p.evaluate(x => { const i = document.querySelector(`input[name="k5-sexo"][value="${x}"]`); i.checked = true; i.dispatchEvent(new Event('change', { bubbles: true })); }, sexo); await p.fill('#k5-s', String(seg)); return p.evaluate(() => ({ t: document.getElementById('k5-txt').textContent, c: document.getElementById('k5-chip').textContent, z: document.querySelector('.tool-res').className, cur: !document.getElementById('k5-cur').hidden })); };
r = await pon(9, 62, 'm'); ok(/Igual o más rápido que el 70 % de las mujeres de 60 a 64/.test(r.t) && /z-alto/.test(r.z) && r.cur, 'mujer de 62, 9 s: percentil 70 de su grupo (tabla de Grgic 2025) y gráfica');
r = await pon(13, 72, 'h'); ok(/el 30 % de los hombres de 70 a 74/.test(r.t) && /z-medio/.test(r.z) && /Entre las dos/.test(r.c), 'hombre de 72, 13 s: percentil 30, entre las dos alarmas');
r = await pon(18, 58, 'm'); ok(/z-bajo/.test(r.z) && /consulta/.test(r.t), '18 s: por encima de las dos, y a comentarlo en consulta');
r = await pon(8, 30, 'h'); ok(!r.cur && !/hombres de/.test(r.t), 'con 30 años no compara con nadie');
await p.click('#k5-man'); await p.waitForTimeout(1300); await p.click('#k5-man'); ok(Math.abs(parseFloat(await p.inputValue('#k5-s')) - 1.4) < .4, 'cronómetro a mano');
ok(!(await p.evaluate(() => performance.getEntriesByType('resource').some(x => /postura/.test(x.name)))), 'el detector no se descarga hasta abrir la cámara');
await b.close();
// cámara de mentira
try {
  const v = SALIDA + '/silla.y4m', W = RAIZ + '/fuente/web-img/', f = [];
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-loop', '1', '-t', '9', '-i', W + 'silla-1.webp', '-loop', '1', '-t', '1', '-i', W + 'silla-2.webp', '-loop', '1', '-t', '1', '-i', W + 'silla-1.webp', '-filter_complex', '[0][1][2]concat=n=3,scale=640:640,fps=10,format=yuv420p', v]);
  b = await chromium.launch({ args: ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--use-file-for-fake-video-capture=' + v, '--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, permissions: ['camera'] }); p = await c.newPage(); const e2 = [], red = []; p.on('pageerror', e => e2.push(e.message)); p.on('request', q => { if (!q.url().startsWith('http://localhost')) red.push(q.url()); });
  await p.goto(U); await p.click('#k5-abre'); let q = ''; for (let i = 0; i < 90 && !/^(ya|rep|fin)$/.test(q); i++) { await p.waitForTimeout(500); q = await p.getAttribute('#k5-cam', 'data-q') || ''; }
  ok(/^(ya|rep|fin)$/.test(q), 'cámara de mentira: carga el detector, ve a la persona sentada, cuenta tres y pita (' + (q || await p.textContent('#k5-msg')) + ')');
  if (process.env.FOTO) await p.screenshot({ path: process.env.FOTO });
  ok(!red.some(u => /google|gstatic|mediapipe|jsdelivr/.test(u)), 'nada sale a otros servidores'); await p.click('#k5-cierra'); ok(await p.locator('#k5-v').isHidden(), 'al cerrar, la cámara se apaga'); errs.push(...e2); await b.close();
} catch (e) { ok(false, 'cámara de mentira: ' + e.message.slice(0, 200)); }
ok(!errs.length, 'sin errores de guion ' + errs.join(' | ')); s.close(); console.log(mal ? `${mal} fallos` : 'todo correcto'); process.exit(mal ? 1 : 0);
