// Dibuja la baraja entera: 42 cartas y reverso (baraja/*.webp), cabecera (web-img/web-baraja.webp) y hoja para imprimir (pdf/baraja-fbe.pdf). Uso: node fuente/baraja/haz.mjs
import { chromium } from '../pruebas/comun.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process'; import { carta, reverso, CSS, PALOS, NUM, RA, D } from './cartas.mjs'; import { hoja, cabecera } from './hoja.mjs';
fs.mkdirSync(RA + '/baraja', { recursive: true });
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 620, height: 930 }, deviceScaleFactor: 1 }), T = [...PALOS.flatMap(x => NUM.map(n => [x, n])), ['comodin', 1], ['comodin', 2]];
const tmp = fs.mkdtempSync('/tmp/baraja-'), foto = async (h, n) => { await p.setContent(`<style>${CSS}</style>${h}`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(40); await p.screenshot({ path: `${tmp}/${n}.png` }); };
for (const [x, n] of T) await foto(carta(x, n), `${x}-${String(n).padStart(2, '0')}`); await foto(reverso, 'reverso');
execFileSync('python3', ['-c', `import glob,os\nfrom PIL import Image\nfor f in glob.glob('${tmp}/*.png'): Image.open(f).convert('RGB').resize((480,720),Image.LANCZOS).save('${RA}/baraja/'+os.path.basename(f)[:-4]+'.webp',quality=84,method=6)`]);
await cabecera(b, tmp); await hoja(b); await b.close(); console.log('cartas:', T.length, '· dibujos de Pelayo:', fs.existsSync(D) ? fs.readdirSync(D).length : 0, 'de 22'); process.exit(0);
