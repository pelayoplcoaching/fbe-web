// Piezas iguales (22/12/2026, punto 1 de las 150 mejoras de diseño): en fbe.css solo hay seis redondeos de esquina
// (.2, .4, .7, 1, 1.4 y 2 rem), más la píldora (99px), el círculo (50%), 0, inherit y los pocos con clamp().
// Si falla: usa una de las fichas --r-1..--r-6 de equi.css o pasa `python3 fuente/pruebas/redondeos.py --escribe` (desde fuente/).
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const css = fs.readFileSync(path.join(RAIZ, 'fbe.css'), 'utf8');
const BIEN = new Set(['.2rem', '.4rem', '.7rem', '1rem', '1.4rem', '2rem', '99px', '50%', '0', 'inherit']);
const mal = new Map();
for (const m of css.matchAll(/border(?:-(?:top|bottom)-(?:left|right))?-radius:\s*([^;}]+)/g)) {
  const v = m[1].replace(/\s*!important/, '').trim();
  if (/clamp\(|var\(|em\b(?<!rem)/.test(v)) continue;
  for (const t of v.replace(/calc\(([^()]*)\)/g, (_, x) => x.split(/\s[-+]\s/)[0]).split(/[\s/]+/)) if (t && !BIEN.has(t)) mal.set(v, (mal.get(v) || 0) + 1);
}
if (mal.size) { console.log('✘ redondeos fuera de las seis piezas:'); for (const [v, n] of mal) console.log(`   ${v} (${n})`); console.log('FALLOS:', mal.size); process.exit(1); }
console.log('✔ redondeos: solo las seis piezas, la píldora y el círculo');
// La rúbrica (22/12/2026): el trazo va una vez por página, en el pie (id="rub"), y el resto lo repite con <use href="#rub">.
// Una página que lo use sin llevar el pie común enseñaría un hueco; y dos trazos en la misma página, un id repetido.
const sinTrazo = [], doble = [];
for (const f of fs.readdirSync(RAIZ).filter(f => f.endsWith('.html'))) {
  const h = fs.readFileSync(path.join(RAIZ, f), 'utf8'); const n = (h.match(/id="rub"/g) || []).length;
  if (h.includes('href="#rub"') && n === 0) sinTrazo.push(f); if (n > 1) doble.push(f);
}
if (sinTrazo.length || doble.length) { console.log('✘ rúbrica sin su trazo en: ' + sinTrazo.join(', ') + (doble.length ? ' | trazo repetido en: ' + doble.join(', ') : '')); console.log('FALLOS:', sinTrazo.length + doble.length); process.exit(1); }
console.log('✔ rúbrica: cada página que la usa lleva su trazo, una sola vez\ntodo correcto');
