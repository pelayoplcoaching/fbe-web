// Botón del App Store (18/12/2026): el archivo es el oficial de Apple sin tocar y, si está encendido (TIENDAS en sitio-cab.py),
// sale en FBE Esencial y en Programas con el enlace bueno; si está apagado, no sale en ninguna página.
import { RAIZ } from './comun.mjs';
import fs from 'fs';
import crypto from 'crypto';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const svg = RAIZ + '/img/app-store-es.svg';
ok(fs.existsSync(svg) && crypto.createHash('sha256').update(fs.readFileSync(svg)).digest('hex') === '42c32420f24d853ae62fecd29f5e275687cc622e590b3633d82e4556c645d49c', 'el botón es el archivo oficial de Apple, sin tocar');
const pags = fs.readdirSync(RAIZ).filter(f => f.endsWith('.html'));
const con = pags.filter(f => fs.readFileSync(RAIZ + '/' + f, 'utf8').includes('class="tienda-ap"'));
const src = fs.readFileSync(new URL('../sitio-cab.py', import.meta.url), 'utf8');
if (!con.length) ok(true, 'apagado: no sale en ninguna página (se enciende el 3/1 con el visto bueno de Pelayo)');
else {
  ok(con.sort().join(',') === 'esencial.html,programas.html', 'encendido: solo en FBE Esencial y Programas (' + con.join(', ') + ')');
  const es = fs.readFileSync(RAIZ + '/esencial.html', 'utf8'), pr = fs.readFileSync(RAIZ + '/programas.html', 'utf8');
  ok(es.includes('href="https://apps.apple.com/es/app/fbe-equipo/id6845258120?ppid=bcab1c23-a15a-46e5-9be1-c09d493820bc"'), 'FBE Esencial lleva a su página de producto');
  ok(pr.includes('href="https://apps.apple.com/es/app/fbe-equipo/id6845258120"'), 'Programas lleva a la ficha de la app');
  ok([es, pr].every(h => /<img src="img\/app-store-es\.svg" width="120" height="40" alt="Consíguelo en el App Store"/.test(h)), 'imagen con tamaño y texto alternativo');
}
ok(/^TIENDAS = os\.environ\.get\('FBE_TIENDAS'\) == '1'$/m.test(src) || /^TIENDAS = True$/m.test(src), 'interruptor TIENDAS en su sitio');
console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(0);
