// node grabar.mjs <carpeta de salida> [escena,escena,...|todas] [v,h]: un MP4 por escena y formato (1080 x 1920 y 1920 x 1080, 30 imágenes por segundo, sin sonido)
import { chromium } from '../pruebas/comun.mjs'; import path from 'path'; import fs from 'fs'; import http from 'http'; import { spawn } from 'child_process'; import { once } from 'events';
const F = path.resolve(import.meta.dirname, '..'), [out, ids = 'todas', fm = 'v,h'] = process.argv.slice(2), FPS = 30; fs.mkdirSync(out, { recursive: true });
const s = http.createServer((q, r) => { try { r.end(fs.readFileSync(path.join(F, decodeURIComponent(q.url.split('?')[0])))) } catch { r.statusCode = 404; r.end() } }).listen(0); await once(s, 'listening');
const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => { console.log('ERROR', e.message); process.exit(1) });
await p.goto(`http://localhost:${s.address().port}/animaciones/hoja.html`); await p.evaluate(() => Promise.all([document.fonts.load('800 80px Archivo'), document.fonts.load('600 30px Archivo'), document.fonts.load('700 30px Archivo'), fondos()]));
const E = await p.evaluate(() => Object.fromEntries(Object.entries(FBEanim.E).map(([k, e]) => [k, e.d])));
for (const id of ids === 'todas' ? Object.keys(E) : ids.split(',')) for (const m of fm.split(',')) {
  const [W, H] = m === 'h' ? [1920, 1080] : [1080, 1920], fin = path.join(out, `fbe-${id}-${m === 'h' ? 'horizontal' : 'vertical'}.mp4`), tmp = fin.replace('.mp4', '.tmp.mp4'), N = Math.round(E[id] * FPS), t0 = Date.now();
  await p.evaluate(([W, H]) => { const c = document.getElementById('c'); c.width = W; c.height = H; window.X = c.getContext('2d') }, [W, H]);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i += 5) { const L = await p.evaluate(({ id, i, n, W, H, F }) => { const o = []; for (let k = i; k < n; k++) { FBEanim.dibuja(X, id, k / F, W, H); o.push(document.getElementById('c').toDataURL('image/jpeg', .93).slice(23)) } return o }, { id, i, n: Math.min(N, i + 5), W, H, F: FPS }); for (const x of L) if (!ff.stdin.write(Buffer.from(x, 'base64'))) await once(ff.stdin, 'drain') }
  ff.stdin.end(); const [cod] = await once(ff, 'close'); if (cod) { console.log('ffmpeg falló en', id, m); process.exit(1) } fs.renameSync(tmp, fin); console.log(path.basename(fin), Math.round((Date.now() - t0) / 1000) + ' s', (fs.statSync(fin).size / 1e6).toFixed(1) + ' MB');
}
await b.close(); s.close();
