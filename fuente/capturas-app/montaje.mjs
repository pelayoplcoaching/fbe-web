// Montaje del clip 5 del vídeo del 3/1/2027 (1920 × 1080, 30 fps, unos 13 s): los cuatro trozos de la demo
// (cuestionario de salud, semana 1, apuntar kilos y Tus marcas) en un móvil, sobre el fondo de noche de la web, con el
// rótulo «FBE Esencial · fuerzabasadaenevidencia.com/esencial». Usa los clips de clips.mjs y sus marcas de tiempo.
// Uso: node montaje.mjs   (lee /tmp/clips, o FBE_OUT; el icono sale de dist/ de la app, FBE_APP_DIST)
let pw; try { pw = await import('playwright'); } catch { pw = await import('/opt/npm-tools/node_modules/playwright/index.mjs'); }
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';

const OUT = process.env.FBE_OUT || '/tmp/clips', DIST = path.resolve(process.env.FBE_APP_DIST || '/tmp/fbe-equipo/dist');
const AQUI = path.dirname(fileURLToPath(import.meta.url)), LETRA = path.resolve(AQUI, '../../img/archivo.woff2');
const m = JSON.parse(fs.readFileSync(path.join(OUT, 'marcas.json'), 'utf8'));
const FPS = 30, FUNDE = 0.3;
// El móvil: la pantalla (1170 × 2532 reducida), su marco y dónde va
const PW = 452, PH = 978, PX = 374, PY = 51, BORDE = 14, RADIO = 54;
// Los trozos: [clip, desde (s), cuánto (s)]
const TROZOS = [
  ['1-cuestionario-salud', m['1-cuestionario-salud']['primer-no'] - 0.35, 2.5],
  ['2-semana-1', m['2-semana-1'].baja - 0.3, 4.2],
  ['3-apuntar-kilos', m['3-apuntar-kilos'].kg - 0.25, 3.8],
  ['4-tus-marcas', m['4-tus-marcas'].ver - 0.6, 3.4],
];
const TOTAL = TROZOS.reduce((s, t) => s + t[2], 0) - FUNDE * (TROZOS.length - 1);

const icono = fs.readFileSync(path.join(DIST, 'esencial-512.png')).toString('base64');
const letra = fs.readFileSync(LETRA).toString('base64');
const CSS = `@font-face{font-family:Archivo;src:url(data:font/woff2;base64,${letra}) format('woff2');font-weight:100 900;font-stretch:62% 125%}
*{margin:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:transparent}`;
const cx = PX + PW / 2, cy = PY + PH / 2;
const capas = {
  fondo: `<style>${CSS}
    body{background:radial-gradient(900px 760px at ${cx}px ${cy}px,rgba(89,62,222,.42),rgba(89,62,222,0) 70%),
      radial-gradient(1200px 900px at 1500px 300px,rgba(164,156,255,.10),rgba(164,156,255,0) 70%),
      linear-gradient(160deg,#1c1150 0%,#140B3A 45%,#0b0626 100%)}
    .rej{position:absolute;inset:0;background-image:linear-gradient(rgba(238,236,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(238,236,255,.045) 1px,transparent 1px);background-size:48px 48px;
      -webkit-mask-image:radial-gradient(1100px 800px at 1300px 540px,#000 0%,transparent 75%)}
    .sombra{position:absolute;left:${PX - BORDE}px;top:${PY - BORDE}px;width:${PW + 2 * BORDE}px;height:${PH + 2 * BORDE}px;border-radius:${RADIO + BORDE}px;
      box-shadow:0 40px 90px rgba(4,2,20,.65),0 0 0 1px rgba(164,156,255,.18),0 0 120px rgba(89,62,222,.35)}</style>
    <div class="rej"></div><div class="sombra"></div>`,
  marco: (() => {
    const x0 = PX - BORDE, y0 = PY - BORDE, w0 = PW + 2 * BORDE, h0 = PH + 2 * BORDE, r0 = RADIO + BORDE;
    const rr = (x, y, w, h, r) => `M${x + r},${y}H${x + w - r}A${r},${r} 0 0 1 ${x + w},${y + r}V${y + h - r}A${r},${r} 0 0 1 ${x + w - r},${y + h}H${x + r}A${r},${r} 0 0 1 ${x},${y + h - r}V${y + r}A${r},${r} 0 0 1 ${x + r},${y}Z`;
    return `<style>${CSS}</style><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">
      <defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b3462"/><stop offset=".5" stop-color="#15112a"/><stop offset="1" stop-color="#2c2650"/></linearGradient></defs>
      <path fill-rule="evenodd" fill="#0c0a18" d="${rr(x0, y0, w0, h0, r0)} ${rr(PX, PY, PW, PH, RADIO)}"/>
      <path fill="none" stroke="url(#b)" stroke-width="2.5" d="${rr(x0 + 1.25, y0 + 1.25, w0 - 2.5, h0 - 2.5, r0 - 1.25)}"/>
      <path fill="none" stroke="rgba(0,0,0,.55)" stroke-width="1.5" d="${rr(PX - .75, PY - .75, PW + 1.5, PH + 1.5, RADIO + .75)}"/></svg>`;
  })(),
  texto: `<style>${CSS}
    .r{position:absolute;left:930px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:0;font-family:Archivo,sans-serif;color:#fff}
    .ico{width:132px;height:132px;border-radius:30px;box-shadow:0 18px 40px rgba(4,2,20,.5),0 0 0 1px rgba(255,255,255,.12);margin-bottom:38px}
    h1{font-size:112px;line-height:1;font-weight:800;font-stretch:125%;letter-spacing:-.01em}
    .linea{width:96px;height:6px;border-radius:3px;background:linear-gradient(90deg,#F0C674,#A49CFF);margin:34px 0 30px}
    p{font-size:44px;line-height:1.2;font-weight:600;color:#C9C3FF;letter-spacing:.005em}</style>
    <div class="r"><img class="ico" src="data:image/png;base64,${icono}" alt=""><h1>FBE Esencial</h1><div class="linea"></div><p>fuerzabasadaenevidencia.com/esencial</p></div>`,
};
const dir = fs.mkdtempSync(path.join(OUT, '.m-'));
const b = await pw.chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
for (const [n, html] of Object.entries(capas)) { await pg.setContent(html); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(200); await pg.screenshot({ path: path.join(dir, `${n}.png`), omitBackground: n !== 'fondo' }); }
// la máscara de las esquinas redondas de la pantalla (si no, las esquinas del vídeo asoman por fuera del marco)
await pg.setContent(`<style>${CSS} body{background:#000}</style><div style="position:absolute;left:0;top:0;width:${PW}px;height:${PH}px;border-radius:${RADIO}px;background:#fff"></div>`);
await pg.screenshot({ path: path.join(dir, 'mascara.png'), clip: { x: 0, y: 0, width: PW, height: PH } });
await b.close();

const ent = [], fil = [];
ent.push('-loop', '1', '-framerate', String(FPS), '-i', path.join(dir, 'fondo.png'));
TROZOS.forEach(([c]) => ent.push('-i', path.join(OUT, `${c}.mp4`)));
ent.push('-loop', '1', '-framerate', String(FPS), '-i', path.join(dir, 'marco.png'), '-loop', '1', '-framerate', String(FPS), '-i', path.join(dir, 'texto.png'), '-loop', '1', '-framerate', String(FPS), '-i', path.join(dir, 'mascara.png'));
TROZOS.forEach(([, desde, cuanto], i) => fil.push(`[${i + 1}:v]trim=start=${desde.toFixed(3)}:duration=${cuanto},setpts=PTS-STARTPTS,fps=${FPS},scale=${PW}:${PH}:flags=lanczos,format=yuv420p,setsar=1[s${i}]`));
let prev = 's0', largo = TROZOS[0][2];
for (let i = 1; i < TROZOS.length; i++) { const sal = i === TROZOS.length - 1 ? 'tel' : `x${i}`; fil.push(`[${prev}][s${i}]xfade=transition=fade:duration=${FUNDE}:offset=${(largo - FUNDE).toFixed(3)}[${sal}]`); largo += TROZOS[i][2] - FUNDE; prev = sal; }
const nm = TROZOS.length + 1, nt = TROZOS.length + 2, nk = TROZOS.length + 3;
fil.push(`[${nk}:v]format=gray[mk]`, `[tel]format=yuva420p[tv]`, `[tv][mk]alphamerge[tm]`, `[0:v]format=yuv420p[f]`, `[f][tm]overlay=${PX}:${PY}:eof_action=pass[b1]`, `[b1][${nm}:v]overlay=0:0[b2]`,
  `[${nt}:v]format=rgba,fade=t=in:st=0.15:d=0.7:alpha=1[tx]`, `[b2][tx]overlay=x='36*max(0\\,1-(t-0.15)/0.7)':y=0:eval=frame,format=yuv420p[sal]`);
const sal = path.join(OUT, 'clip5-demo-app-16x9.mp4');
const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', ...ent, '-filter_complex', fil.join(';'), '-map', '[sal]', '-t', TOTAL.toFixed(3), '-r', String(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sal], { stdio: 'inherit' });
if (r.status !== 0) process.exit(r.status || 1);
fs.copyFileSync(path.join(dir, 'texto.png'), path.join(OUT, 'rotulo-transparente.png'));
fs.rmSync(dir, { recursive: true, force: true });
console.log(`${sal}: ${TOTAL.toFixed(1)} s`, TROZOS.map(([c, d, n]) => `${c} ${d.toFixed(2)}+${n}`).join(' · '));
