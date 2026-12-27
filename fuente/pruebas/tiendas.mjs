// Botones del App Store y de Google Play (18 y 27/12/2026): el archivo es el oficial de Apple sin tocar y, si está encendido (TIENDAS en sitio-cab.py),
// sale en FBE Esencial y en Programas con el enlace bueno; si está apagado, no sale en ninguna página.
import { RAIZ } from './comun.mjs';
import fs from 'fs';
import crypto from 'crypto';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const svg = RAIZ + '/img/app-store-es.svg';
ok(fs.existsSync(svg) && crypto.createHash('sha256').update(fs.readFileSync(svg)).digest('hex') === '42c32420f24d853ae62fecd29f5e275687cc622e590b3633d82e4556c645d49c', 'el botón es el archivo oficial de Apple, sin tocar');
const pags = fs.readdirSync(RAIZ).filter(f => f.endsWith('.html'));
const gp = RAIZ + '/img/google-play-es.svg';      // Google Play (27/12/2026)
ok(fs.existsSync(gp) && crypto.createHash('sha256').update(fs.readFileSync(gp)).digest('hex') === '495edc47ee864c6a46ce52ce0354c4d64bb5d5f4ab873b9047617277e8a2b27c', 'el botón de Google Play es el oficial, sin tocar');
const lee = f => fs.readFileSync(RAIZ + '/' + f, 'utf8');
const con = pags.filter(f => lee(f).includes('class="tienda-ap"')).sort(), conGp = pags.filter(f => lee(f).includes('class="tienda-ap tienda-gp"')).sort();
const src = fs.readFileSync(new URL('../sitio-cab.py', import.meta.url), 'utf8');
const duda = lee('index.html').includes('No hace falta ir a ninguna tienda de aplicaciones');
if (!con.length) { ok(!conGp.length, 'apagado: ningún botón de tienda en ninguna página'); ok(duda, 'apagado: la duda de la portada sigue como estaba'); }
else {
  const l = con.join(',');
  ok(l === 'esencial.html,la-app-por-dentro.html,programas.html' || l === 'la-app-por-dentro.html,programas.html', 'encendido solo donde toca (' + con.join(', ') + ')');
  ok(l === conGp.join(','), 'los dos botones van siempre juntos');
  const url = 'https://apps.apple.com/es/app/fbe-equipo/id6845258120', and = 'href="https://play.google.com/store/apps/details?id=com.fuerzabasadaenevidencia.equipo&amp;hl=es"';
  for (const f of con) {
    const h = lee(f); ok(h.includes(and) && h.includes(`href="${url}${f === 'esencial.html' ? '?ppid=bcab1c23-a15a-46e5-9be1-c09d493820bc' : ''}"`), f + ': cada botón lleva a su ficha');
    ok(/<img src="img\/app-store-es\.svg" width="120" height="40" alt="Consíguelo en el App Store"/.test(h) && /<img src="img\/google-play-es\.svg" width="135" height="40" alt="Descargar en Google Play"/.test(h), f + ': imágenes con tamaño y texto alternativo');
  }
  ok(!duda, 'la duda de la portada ya dice que está en las dos tiendas');
}
ok(/^TIENDAS = os\.environ\.get\('FBE_TIENDAS'\) == '1'$/m.test(src) || /^TIENDAS = True$/m.test(src), 'interruptor TIENDAS en su sitio');
console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(0);
