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
console.log('✔ redondeos: solo las seis piezas, la píldora y el círculo\ntodo correcto');
