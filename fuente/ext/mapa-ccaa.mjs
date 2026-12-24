// Fronteras de las comunidades (Instituto Geografico Nacional, CC-BY 4.0, a traves de es-atlas 0.6.0) -> trazos SVG para el mapa de «Radiografia de la fuerza».
// Escribe fuente/ext/mapa-ccaa.json. Solo hace falta si se cambia el tamano o el detalle: las fronteras no cambian con los datos.
// Uso: mkdir -p /tmp/mapa && cd /tmp/mapa && npm i es-atlas@0.6.0 d3-geo topojson-client topojson-simplify && node <ruta>/fuente/ext/mapa-ccaa.mjs
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { fileURLToPath, pathToFileURL } from 'url';
const R = createRequire(process.cwd() + '/'), carga = async n => import(pathToFileURL(R.resolve(n)).href), M = m => m.default && !m.feature && !m.geoPath && !m.presimplify ? m.default : m;
const { feature } = M(await carga('topojson-client')), { geoPath, geoConicConformal } = M(await carga('d3-geo')), { presimplify, simplify } = M(await carga('topojson-simplify'));
const t = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'node_modules/es-atlas/es/autonomous_regions.json'), 'utf8')), W = 400, DET = +(process.env.DETALLE || .45);
const N = { '01': 'AND', '02': 'ARA', '03': 'AST', '04': 'BAL', '05': 'CAN', '06': 'CTB', '07': 'CYL', '08': 'CLM', '09': 'CAT', '10': 'VAL', '11': 'EXT', '12': 'GAL', '13': 'MAD', '14': 'MUR', '15': 'NAV', '16': 'PVA', '17': 'RIO', '18': 'CEU', '19': 'MEL' };
const f = feature(t, t.objects.autonomous_regions), pen = { type: 'FeatureCollection', features: f.features.filter(x => N[x.id] && x.id !== '05') }, can = f.features.find(x => x.id === '05');
const A = geoConicConformal().rotate([3.5, 0]).parallels([37.5, 42.5]).center([0, 40]).fitExtent([[3, 3], [W - 3, 2000]], pen); A.translate([A.translate()[0], A.translate()[1] - geoPath(A).bounds(pen)[0][1] + 3]);
const B = geoConicConformal().rotate([15.7, 0]).parallels([27.5, 29.5]).center([0, 28.5]).scale(A.scale()), c0 = geoPath(B).bounds(can), CX = W - 6 - (c0[1][0] - c0[0][0]), CY = 262; B.translate([B.translate()[0] - c0[0][0] + CX, B.translate()[1] - c0[0][1] + CY]);
// los arcos, ya en el plano del dibujo, y simplificados todos a la vez para que dos comunidades vecinas sigan compartiendo frontera
const { scale: [kx, ky], translate: [tx, ty] } = t.transform, arcosCan = new Set(); const ve = a => Array.isArray(a) ? a.forEach(ve) : arcosCan.add(a < 0 ? ~a : a); ve(t.objects.autonomous_regions.geometries.find(g => g.id === '05').arcs);
const arcs = t.arcs.map((arc, i) => { let x = 0, y = 0; return arc.map(p => { x += p[0]; y += p[1]; return (arcosCan.has(i) ? B : A)([x * kx + tx, y * ky + ty]); }); });
const s = simplify(presimplify({ type: 'Topology', objects: t.objects, arcs }), DET), g = geoPath(null).digits(1), out = {};
for (const x of feature(s, s.objects.autonomous_regions).features) { if (!N[x.id]) continue;
  if (x.geometry.type === 'MultiPolygon') { const ar = q => g.area({ type: 'Polygon', coordinates: q }), mx = Math.max(...x.geometry.coordinates.map(ar)); x.geometry.coordinates = x.geometry.coordinates.filter(q => ar(q) > .5 || ar(q) === mx); }
  out[N[x.id]] = { d: g(x), c: g.centroid(x).map(v => +v.toFixed(1)) }; }
const alto = Math.ceil(Math.max(geoPath(A).bounds(pen)[1][1], geoPath(B).bounds(can)[1][1]) + 8), sal = path.join(path.dirname(fileURLToPath(import.meta.url)), 'mapa-ccaa.json');
fs.writeFileSync(sal, JSON.stringify({ _: 'Fronteras de las comunidades autonomas: Instituto Geografico Nacional (CC-BY 4.0), a traves de es-atlas 0.6.0. Lo escribe mapa-ccaa.mjs.', w: W, h: alto, can: [CX - 5, CY - 6, W - 1 - (CX - 5), alto - 2 - (CY - 6)].map(v => +v.toFixed(1)), r: out }));
console.log(fs.statSync(sal).size, 'bytes', W, alto, Object.keys(out).length, JSON.stringify(Object.fromEntries(Object.entries(out).map(([k, v]) => [k, v.c]))));
