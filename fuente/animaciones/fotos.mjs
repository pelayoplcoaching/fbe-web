// node fotos.mjs <escena> <v|h> <seg,seg,...> <salida.png>: una tira con esos instantes, para mirarlos antes de grabar
import { chromium } from '../pruebas/comun.mjs'; import path from 'path'; import fs from 'fs'; import http from 'http';
const F = path.resolve(import.meta.dirname, '..'), [id, modo, segs, out] = process.argv.slice(2);
const s = http.createServer((q, r) => { try { r.end(fs.readFileSync(path.join(F, decodeURIComponent(q.url.split('?')[0])))) } catch { r.statusCode = 404; r.end() } }).listen(8161);
const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => m.type() === 'error' && !/404/.test(m.text()) && console.log(m.text()));
await p.goto('http://localhost:8161/animaciones/hoja.html'); await p.evaluate(() => Promise.all([document.fonts.load('800 80px Archivo'), document.fonts.load('600 30px Archivo'), fondos()]));
const L = segs.split(',').map(Number), W = modo === 'h' ? 960 : 540, H = modo === 'h' ? 540 : 960;
const u = await p.evaluate(({ id, L, W, H }) => { const n = L.length, k = W > H ? 2 : n, c = document.getElementById('c'), x = c.getContext('2d'), m = document.createElement('canvas'), y = m.getContext('2d'); m.width = W; m.height = H; c.width = (W + 10) * k; c.height = (H + 10) * Math.ceil(n / k); L.forEach((t, i) => { FBEanim.dibuja(y, id, t, W, H); x.drawImage(m, (i % k) * (W + 10), Math.floor(i / k) * (H + 10)) }); return c.toDataURL('image/jpeg', .9) }, { id, L, W, H });
fs.writeFileSync(out, Buffer.from(u.split(',')[1], 'base64')); await b.close(); s.close();
