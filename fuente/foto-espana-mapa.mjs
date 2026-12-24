// El mapa de «Radiografia de la fuerza en Espana», en una imagen de 1080 x 1350 para la prensa: fuente/prensa/fuerza-espana-2025-mapa.png. Se lanza a mano, como foto-espana-imagen.mjs.
// Toma el dibujo ya hecho de ../fuerza-espana.html, asi que primero hay que generar la web.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs'; import fs from 'fs';
const F = process.env.FBE_FUENTE, letra = F && fs.existsSync(F) ? `@font-face{font-family:Archivo;src:url(data:font/woff2;base64,${fs.readFileSync(F).toString('base64')});font-weight:100 900;font-stretch:62% 125%}` : '';
const lobo = fs.readFileSync('../favicon.svg', 'utf8').match(/ d="([^"]+)"/)[1], h = fs.readFileSync('../fuerza-espana.html', 'utf8');
const mapa = h.match(/<svg class="fe-mapa"[\s\S]*?<\/svg>/)[0].replace(/<path class="fe-sel"[^>]*>/, ''), T = JSON.parse(fs.readFileSync('ext/esde-fuerza.json', 'utf8')).edad.t.total[0];
const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await g.setContent(`<style>${letra}*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;padding:56px 64px 48px;background:radial-gradient(900px 620px at 88% 8%,#3b2ba6 0,transparent 64%),#140B3A;color:#fff;font-family:Archivo,Arial,sans-serif;display:flex;flex-direction:column}
.m{display:flex;align-items:center;gap:16px;font-size:26px;font-weight:700;font-stretch:118%}.m span{width:54px;height:54px;border-radius:14px;background:#593EDE;display:grid;place-items:center}.m svg{width:36px;fill:#fff}
h1{margin:30px 0 0;font-size:54px;line-height:1.06;font-weight:780;font-stretch:116%;letter-spacing:-1px}.s{margin-top:14px;font-size:26px;color:#D4D0F5}
.fe-mapa{display:block;width:95%;margin:18px auto 14px;overflow:visible}.fe-z{stroke:#140B3A;stroke-width:1.1;fill:#4A3F7D}[data-t=men] .fe-z{fill:#A49CFF}[data-t=mas] .fe-z{fill:#F0C674}.fe-h{fill:none}.fe-can{fill:none;stroke:rgba(255,255,255,.25)}.fe-mapa text{font:800 13px Archivo;text-anchor:middle;fill:#fff}[data-t=men] .fe-cn,[data-t=mas] .fe-cn{fill:#140B3A}.fe-c .fe-fu.fe-cn{fill:#fff}.fe-mapa .fe-zn{font-size:10.5px;font-weight:650;text-anchor:start;fill:#D4D0F5}.fe-mapa .fe-iz{text-anchor:end}
.k{display:flex;gap:30px;font-size:22px;color:#D4D0F5}.k i{display:inline-block;width:20px;height:20px;border-radius:5px;margin-right:10px;vertical-align:-2px}
.p{margin-top:auto;padding-top:22px;border-top:1px solid rgba(255,255,255,.18);font-size:19px;line-height:1.45;color:#B9B2EA}</style>
<div class="m"><span><svg viewBox="150 82 954 1092"><path fill-rule="evenodd" d="${lobo}"/></svg></span>Fuerza Basada en Evidencia</div>
<h1>Radiografía de la fuerza, por comunidades</h1><p class="s">De cada 100 personas, cuántas no la entrenan ningún día de la semana</p>${mapa}
<div class="k"><span><i style="background:#A49CFF"></i>Menos que en España (${Math.floor(T + .5)})</span><span><i style="background:#4A3F7D"></i>No se distingue</span><span><i style="background:#F0C674"></i>Más</span></div>
<p class="p">INE y Ministerio de Sanidad, Encuesta de Salud de España 2025. Personas de 15 años o más, en su tiempo libre. «No se distingue»: la diferencia cabe en el margen de error, calculado por FBE. Fronteras: © Instituto Geográfico Nacional, CC BY 4.0.<br>Elaboración: Fuerza Basada en Evidencia · fuerzabasadaenevidencia.com/fuerza-espana</p>`);
await g.waitForTimeout(500); await g.screenshot({ path: 'prensa/fuerza-espana-2025-mapa.png' }); console.log(await g.evaluate(() => document.body.scrollHeight)); await b.close();
