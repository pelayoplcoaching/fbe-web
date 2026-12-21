// Artículos de vídeo (21/12/2026): los vídeos del canal, todos con su página; «En un minuto», minutos que llevan al vídeo,
// lo que dice por capítulos, ficha de la página Vídeos y datos para buscadores.
import { chromium, servir, RAIZ } from './comun.mjs';
import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const lee = f => fs.readFileSync(RAIZ + '/' + f, 'utf8');
const VID = JSON.parse(lee('fuente/videos.json')), seg = d => d.split(':').reduce((a, x) => a * 60 + +x, 0);
const X = JSON.parse(lee('videos.html').match(/id="vid-x">([\s\S]*?)<\/script>/)[1]);
ok(VID.every(v => X[v.id] && X[v.id].a && fs.existsSync(RAIZ + '/' + X[v.id].a)), `los ${VID.length} vídeos tienen artículo y la página existe`);
ok(new Set(VID.map(v => X[v.id].a)).size === VID.length, 'cada vídeo, un artículo distinto');
ok(VID.every(v => X[v.id].m && X[v.id].m.length >= 3 && X[v.id].m.every(m => m[0] < seg(v.d))), '«En un minuto»: tres ideas o más y ningún minuto pasa del final');
let malos = [];
for (const v of VID) {
  const h = lee(X[v.id].a), ms = [...h.matchAll(/class="art-min" href="videos\.html#v-([\w-]{11})&amp;t=(\d+)"/g)];
  if (ms.length < 10 || ms.some(m => m[1] !== v.id || +m[2] >= seg(v.d)) || !h.includes('class="art-un"') || !h.includes('class="art-dicho"') || !h.includes('"@type": "VideoObject"') || /\{\d+:\d\d\}/.test(h)) malos.push(X[v.id].a);
}
ok(!malos.length, 'en cada artículo: resumen, minutos de su vídeo, texto y datos del vídeo ' + malos.join(' '));
const arts = fs.readdirSync(RAIZ).filter(f => /^video-.+\.html$/.test(f)), sm = lee('sitemap.xml'), bj = JSON.parse(lee('buscar.json')).map(x => x.u);
ok(arts.length >= 25 && arts.every(a => sm.includes('/' + a) && bj.includes(a) && fs.existsSync(RAIZ + '/og/' + a.replace('.html', '.jpg'))), `${arts.length} artículos de vídeo en el mapa, en el buscador y con imagen para compartir`);
ok(arts.every(a => !/Ver el correo original|Del boletín del [^<]* · lectura/.test(lee(a))), 'no dicen que vienen del boletín');
const s = await servir(RAIZ, 8141), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce' })).newPage();
const errs = []; p.on('pageerror', e => errs.push(e.message));
const v0 = VID.find(v => v.id === 'ZyGOIeDkmpE') || VID[1];
await p.goto(`http://localhost:8141/videos.html#v-${v0.id}`); await p.waitForTimeout(500);
ok(await p.locator('.vf-min li').count() >= 3 && await p.getAttribute('.vf-leer', 'href') === X[v0.id].a, 'la ficha del vídeo enseña el resumen y el enlace para leerlo');
await p.locator('.vf-min button').nth(1).click(); await p.waitForTimeout(300);
ok((await p.getAttribute('#vid iframe', 'src')).includes('start=' + X[v0.id].m[1][0]), 'pulsar un minuto del resumen empieza el vídeo ahí');
await p.goto('http://localhost:8141/' + X[v0.id].a); await p.waitForTimeout(300);
await p.click('.art-dicho summary'); ok(await p.locator('.art-dicho p').nth(3).isVisible(), 'el texto del vídeo se despliega');
await p.locator('.art-un .art-min').nth(1).click(); await p.waitForTimeout(700);
ok(p.url().includes('videos.html#v-' + v0.id + '&t=') && (await p.getAttribute('#vid', 'data-s')) === String(X[v0.id].m[1][0]), 'desde el artículo, el minuto abre el vídeo en ese punto');
ok(!errs.length, 'sin errores de guion ' + errs.join(' | '));
await b.close(); s.close();
console.log(mal ? `${mal} fallos` : 'todo correcto'); process.exit(mal ? 1 : 0);
