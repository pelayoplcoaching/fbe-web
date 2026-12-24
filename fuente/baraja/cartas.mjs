// La baraja FBE (24/12/2026): como es cada carta. haz.mjs dibuja las 42 cartas y el reverso (../../baraja/*.webp), la cabecera de la pagina (web-img/web-baraja.webp)
// y la hoja para imprimir (../../pdf/baraja-fbe.pdf). No lo ejecuta generar.sh: se lanza a mano cuando cambia un dibujo o una regla.
//   node fuente/baraja/haz.mjs
// Los dibujos de Pelayo entran solos si estan en fuente/baraja/dibujos/ (webp con fondo transparente): palo-oros, as-oros, sota-oros,
// caballo-oros, rey-oros..., comodin-descansa y comodin-manda. Lo que falte sale con el palo provisional de palos.mjs.
import fs from 'fs'; import path from 'path'; import { SVG, INK } from './palos.mjs';
export const AQ = path.dirname(new URL(import.meta.url).pathname), RA = path.resolve(AQ, '../..'), D = AQ + '/dibujos/';
const R = JSON.parse(fs.readFileSync(AQ + '/reglas.json', 'utf8'));
export const LOBO = fs.readFileSync(AQ + '/../ext/lobo-trazo.js', 'utf8').match(/LOBO_D = '([^']+)'/)[1];
const letra = 'data:font/woff2;base64,' + fs.readFileSync(['/tmp/fnt/node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2', AQ + '/../ext/archivo.woff2'].find(f => fs.existsSync(f))).toString('base64');
const dib = n => fs.existsSync(D + n + '.webp') ? `<img src="data:image/webp;base64,${fs.readFileSync(D + n + '.webp').toString('base64')}" alt="">` : '';
const pip = p => dib('palo-' + p) || SVG[p];
export const PALOS = ['oros', 'copas', 'espadas', 'bastos'], NUM = [1, 2, 3, 4, 5, 6, 7, 10, 11, 12], FIG = { 10: 'sota', 11: 'caballo', 12: 'rey' };
// posiciones de los palos (centro, en % de la zona de dibujo) y su tamano (% del ancho de la zona)
const POS = { 2: [[50, 25], [50, 75]], 3: [[50, 17], [50, 50], [50, 83]], 4: [[25, 26], [75, 26], [25, 74], [75, 74]], 5: [[22, 20], [78, 20], [50, 50], [22, 80], [78, 80]],
  6: [[25, 17], [75, 17], [25, 50], [75, 50], [25, 83], [75, 83]], 7: [[21, 16], [79, 16], [50, 33], [21, 50], [79, 50], [21, 84], [79, 84]] }, TAM = { 2: 62, 3: 46, 4: 44, 5: 40, 6: 43, 7: 35 };
// la pinta: cortes en el marco, como en la baraja de siempre (oros ninguno, copas uno, espadas dos, bastos tres)
function marco(p) { const n = PALOS.indexOf(p), c = INK[p].m, x0 = 26, x1 = 594, h = 16, X = n < 0 ? [] : [...Array(n)].map((_, i) => 310 + (i - (n - 1) / 2) * 92);
  const lin = y => { let s = '', a = x0 + 24; for (const x of X) { s += `M${a} ${y}H${x - h}`; a = x + h; } return s + `M${a} ${y}H${x1 - 24}`; };
  return `<svg class="marco" viewBox="0 0 620 930" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round"><path d="${lin(26)}${lin(904)}M26 50V880M594 50V880M50 26A24 24 0 0 0 26 50M570 26A24 24 0 0 1 594 50M26 880A24 24 0 0 0 50 904M594 880A24 24 0 0 1 570 904"/></svg>`; }
const idx = (t, p) => `<div class="ix"><b>${t}</b>${p ? `<i>${pip(p)}</i>` : ''}</div>`;
export function carta(p, n) {
  if (p === 'comodin') { const c = R.comodines[n - 1], im = dib(c.dibujo); return `<div class="carta" style="--t:#462ABF">${marco('comodin')}${idx('★')}<div class="ix ab"><b>★</b></div><div class="fig">${im || `<svg viewBox="150 82 954 1092" class="lobo"><path fill-rule="evenodd" d="${LOBO}"/></svg>`}</div><p class="pie">${c.nombre}</p></div>`; }
  const v = R.palos[p], f = FIG[n]; let c;
  if (n === 1) c = `<div class="fig as">${dib('as-' + p) || pip(p)}</div>`;
  else if (f) c = `<div class="fig">${dib(f + '-' + p) || `<div class="falta">${pip(p)}<em>${f[0].toUpperCase() + f.slice(1)}</em></div>`}</div>`;
  else c = '<div class="pips">' + POS[n].map(([x, y]) => `<i style="left:${x}%;top:${y}%;width:${TAM[n]}%">${pip(p)}</i>`).join('') + '</div>';
  return `<div class="carta" style="--t:${INK[p].t}">${marco(p)}${idx(n, n === 1 ? '' : p)}<div class="ix ab"><b>${n}</b>${n === 1 || f ? '' : `<i>${pip(p)}</i>`}</div>${c}<p class="pie">${n === 1 ? v.as_corto : v.verbo}</p></div>`; }
const cab = `<svg viewBox="150 82 954 1092" class="lobo"><path fill-rule="evenodd" d="${LOBO}"/></svg>`;
export const reverso = `<div class="carta rev"><div class="tr">${[...Array(54)].map((_, i) => `<i>${SVG[PALOS[(i + Math.floor(i / 6)) % 4]]}</i>`).join('')}</div><div class="ov">${cab}<span></span>${cab}</div></div>`;
export const CSS = `@font-face{font-family:Archivo;src:url(${letra}) format('woff2');font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0}body{font-family:Archivo,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.carta{position:relative;width:620px;height:930px;background:#fff;overflow:hidden;color:#151423}.carta img,.carta svg{display:block;width:100%;height:100%;object-fit:contain}
.marco{position:absolute;inset:0}.ix{position:absolute;left:46px;top:42px;width:96px;text-align:center;color:var(--t)}.ix b{display:block;font-size:84px;line-height:.92;font-weight:800;font-stretch:88%;letter-spacing:-3px;font-variant-numeric:lining-nums}.ix i{display:block;width:52px;height:52px;margin:8px auto 0}
.ix.ab{left:auto;top:auto;right:46px;bottom:42px;rotate:180deg}.pips{position:absolute;left:110px;right:110px;top:118px;bottom:148px}.pips i{position:absolute;aspect-ratio:1;translate:-50% -50%}
.fig{position:absolute;left:78px;right:78px;top:100px;bottom:132px}.fig.as{left:88px;right:88px;top:112px}.falta{height:100%;display:grid;place-items:center;align-content:center;gap:24px}.falta svg,.falta img{width:300px;height:300px}.falta em{font-style:normal;font-size:60px;font-weight:800;font-stretch:116%;color:var(--t)}
.pie{position:absolute;left:150px;right:150px;bottom:52px;text-align:center;font-size:37px;line-height:1.05;font-weight:760;font-stretch:108%;letter-spacing:-.3px;color:var(--t);white-space:nowrap}
.lobo{fill:#593EDE}.fig .lobo{padding:70px}
.rev{background:#1E1548}.rev .tr{position:absolute;inset:40px;display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:repeat(9,1fr);place-items:center;border:5px solid #E9B949;border-radius:26px;padding:16px;background:#241a5e}.rev .tr i{width:52px;height:52px;opacity:.5;filter:grayscale(1) brightness(1.15) sepia(1) hue-rotate(205deg) saturate(2.2)}
.rev .ov{position:absolute;left:145px;top:185px;width:330px;height:560px;border-radius:165px;background:#1E1548;border:5px solid #E9B949;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px}.rev .ov svg{width:170px;height:195px;fill:#A49CFF}.rev .ov svg:last-child{rotate:180deg}.rev .ov span{width:150px;height:5px;border-radius:9px;background:#E9B949}`;
