// La foto de la fuerza, en una imagen de 1080 x 1350 para la prensa y para compartir: fuente/prensa/fuerza-espana-2025.png (prensa.py la copia a prensa/).
// Se lanza a mano cuando cambian los datos: cd fuente && FBE_FUENTE=/tmp/fnt/node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2 node foto-espana-imagen.mjs
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs'; import fs from 'fs';
const D = JSON.parse(fs.readFileSync('ext/esde-fuerza.json', 'utf8')), F = process.env.FBE_FUENTE, r = x => Math.floor(x + .5), A = D.edad;
const letra = F && fs.existsSync(F) ? `@font-face{font-family:Archivo;src:url(data:font/woff2;base64,${fs.readFileSync(F).toString('base64')});font-weight:100 900;font-stretch:62% 125%}` : '';
const lobo = fs.readFileSync('../favicon.svg', 'utf8').match(/ d="([^"]+)"/)[1], T = r(A.t.total[0]);
const p = '<circle cx="10" cy="5.5" r="4.6"/><path d="M1.800 22.500c0-6.600 3.300-10.900 8.200-10.900s8.200 4.300 8.200 10.900z"/>'.replace(/(\.\d)00/g, '$1');
const gente = [...Array(100)].map((_, i) => `<g transform="translate(${i % 20 * 20} ${Math.floor(i / 20) * 26})" fill="${i < 100 - T ? '#6A5BC9' : '#F0C674'}">${p}</g>`).join('');
const fila = (t, v) => `<div class="f"><span>${t}</span><i><b style="width:${v}%"></b></i><strong>${r(v)}</strong></div>`;
const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await g.setContent(`<style>${letra}*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;padding:76px 80px 64px;background:radial-gradient(900px 620px at 88% 8%,#3b2ba6 0,transparent 64%),#140B3A;color:#fff;font-family:Archivo,Arial,sans-serif;display:flex;flex-direction:column}
.m{display:flex;align-items:center;gap:16px;font-size:26px;font-weight:700;font-stretch:118%}.m span{width:54px;height:54px;border-radius:14px;background:#593EDE;display:grid;place-items:center}.m svg{width:36px;fill:#fff}
h1{margin:52px 0 0;font-size:66px;line-height:1.05;font-weight:780;font-stretch:116%;letter-spacing:-1px}h1 em{font-style:normal;color:#F0C674}
.g{display:block;width:100%;margin:46px 0 14px}.k{display:flex;gap:34px;font-size:24px;color:#D4D0F5}.k i{display:inline-block;width:20px;height:20px;border-radius:5px;margin-right:12px;vertical-align:-2px}
h2{margin:50px 0 20px;font-size:28px;font-weight:700}.f{display:grid;grid-template-columns:250px 1fr 60px;align-items:center;gap:22px;height:50px;font-size:27px}.f span{color:#D4D0F5}.f i{height:22px;border-radius:0 6px 6px 0;background:rgba(164,156,255,.14)}.f b{display:block;height:22px;border-radius:0 6px 6px 0;background:#F0C674}.f strong{font-size:32px;font-weight:800;text-align:right}
.p{margin-top:auto;padding-top:26px;border-top:1px solid rgba(255,255,255,.18);font-size:21px;line-height:1.45;color:#B9B2EA}</style>
<div class="m"><span><svg viewBox="150 82 954 1092"><path fill-rule="evenodd" d="${lobo}"/></svg></span>Fuerza Basada en Evidencia</div>
<h1><em>${T} de cada 100</em> personas en España no entrenan la fuerza ningún día</h1>
<svg class="g" viewBox="0 0 400 128">${gente}</svg><div class="k"><span><i style="background:#6A5BC9"></i>Al menos un día a la semana</span><span><i style="background:#F0C674"></i>Ningún día</span></div>
<h2>Cuántas no hacen ningún día, por edad</h2>${fila('15 a 24 años', A.t['15'][0])}${fila('25 a 44 años', A.t['25'][0])}${fila('45 a 64 años', A.t['45'][0])}${fila('65 años o más', A.t['65'][0])}
<p class="p">INE y Ministerio de Sanidad, Encuesta de Salud de España 2025. Personas de 15 años o más, en su tiempo libre.<br>Elaboración: Fuerza Basada en Evidencia · fuerzabasadaenevidencia.com/fuerza-espana</p>`);
await g.waitForTimeout(500); await g.screenshot({ path: 'prensa/fuerza-espana-2025.png' }); console.log(await g.evaluate(() => [document.body.scrollHeight, document.fonts.check('700 20px Archivo')])); await b.close();
