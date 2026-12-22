/* Animaciones de FBE (22/12/2026). Un solo motor para la web y para los videos: FBEanim.dibuja(ctx, id, t, W, H) pinta el
   instante t (segundos) de la escena id en un lienzo de W x H, vertical u horizontal. Sin azar ni reloj: el mismo t da siempre
   el mismo dibujo. Las escenas y sus textos, en escenas.js. */
(function (G) {
var C = { n1: '#0F0830', n2: '#241665', m: '#593EDE', mc: '#A49CFF', la: '#D4D0F5', o: '#F0C674', b: '#FFFFFF', v: '#6FD8A6', r: '#FF8F8F', g: '#6C62B8', piel: '#E9E4FF', agua: '#6EC3FF' };
function lim(x, a, b) { return x < a ? a : x > b ? b : x }
function lerp(a, b, k) { return a + (b - a) * k }
function suave(x) { x = lim(x, 0, 1); return x * x * (3 - 2 * x) }
function sale(x) { x = lim(x, 0, 1); return 1 - Math.pow(1 - x, 4) }
function rebote(x) { x = lim(x, 0, 1); var c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2) }
function tr(t, a, b) { return lim((t - a) / (b - a), 0, 1) }
function num(x, d) { var s = Math.abs(x).toFixed(d || 0).split('.'); s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.'); return (x < 0 ? '\u2212' : '') + s.join(',') }
var FT = 'Archivo, system-ui, sans-serif';
function letra(c, px, peso, ancha) { c.font = (peso || 700) + ' ' + px + 'px ' + FT; try { c.fontStretch = ancha ? 'expanded' : 'normal' } catch (e) {} c.letterSpacing = '0px' }
function rr(c, x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath() }
function texto(c, s, x, y, px, col, al, peso, ancha, alfa) { c.save(); letra(c, px, peso, ancha); c.textAlign = al || 'center'; c.textBaseline = 'alphabetic'; c.fillStyle = col || C.b; if (alfa != null) c.globalAlpha *= alfa; c.fillText(s, x, y); var w = c.measureText(s).width; c.restore(); return w }
/* frase grande: *asi* va en dorado; las palabras entran una a una */
function parte(c, s, px, ancho) {
  letra(c, px, 800, true); var L = [], l = [], w = 0, oro = false, esp = c.measureText(' ').width;
  s.replace(/(\d) (%|kg|g|años|puntos)(?![a-zñ])/g, '$1\u00a0$2').split(/[ \n]+/).forEach(function (p) { var ini = p[0] === '*'; if (ini) { oro = true; p = p.slice(1) } var m = /^(.*?)\*(\W*)$/.exec(p), fin = !!m, cola = ''; if (fin) { p = m[1]; cola = m[2] } var q = p + cola, a = c.measureText(q).width; if (l.length && w + esp + a > ancho) { L.push({ p: l, w: w }); l = []; w = 0 } l.push({ s: p, cola: cola, oro: oro, w: a }); w += (l.length > 1 ? esp : 0) + a; if (fin) oro = false }); if (l.length) L.push({ p: l, w: w }); L.esp = esp; return L
}
function frase(c, s, x, y, px, ancho, k, kf, al, maxl) {
  var L = parte(c, s, px, ancho); while (L.length > (maxl || 4) && px > 40) { px -= 4; L = parte(c, s, px, ancho) } /* lineas parejas, sin palabras sueltas al final */ var W = ancho, M; while (W > ancho * .55 && (M = parte(c, s, px, W -= 16)).length === L.length && M.every(function (l) { return l.w <= W })) L = M; var i = 0, n = 0; L.forEach(function (l) { n += l.p.length });
  c.save(); c.globalAlpha *= 1 - kf; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; letra(c, px, 800, true);
  L.forEach(function (l, j) { var X = al === 'left' ? x : x - l.w / 2, Y = y + j * px * 1.14; l.p.forEach(function (p) { var q = sale(k * (1 + n * .13) - i * .13); c.save(); c.globalAlpha *= q; c.translate(0, (1 - q) * px * .45 - kf * px * .3); c.fillStyle = p.oro ? C.o : C.b; c.fillText(p.s, X, Y); if (p.cola) { c.fillStyle = C.b; c.fillText(p.cola, X + c.measureText(p.s).width, Y) } c.restore(); X += p.w + L.esp; i++ }) });
  c.restore(); return L.length * px * 1.14
}
function fondo(c, W, H, t) {
  var g = c.createRadialGradient(W * .5, H * .42, 0, W * .5, H * .42, Math.max(W, H) * .75); g.addColorStop(0, '#33218F'); g.addColorStop(.55, '#1B0F52'); g.addColorStop(1, C.n1); c.fillStyle = g; c.fillRect(0, 0, W, H);
  var p = Math.round(Math.min(W, H) / 12), d = (t * 6) % p; c.strokeStyle = 'rgba(164,156,255,.07)'; c.lineWidth = 2; c.beginPath(); for (var x = p / 2; x < W; x += p) { c.moveTo(x, 0); c.lineTo(x, H) } for (var y = -d + p; y < H; y += p) { c.moveTo(0, y); c.lineTo(W, y) } c.stroke()
}
function sombra(c, x, y, w, a) { var g = c.createRadialGradient(x, y, 0, x, y, w); g.addColorStop(0, 'rgba(5,2,25,' + (a || .55) + ')'); g.addColorStop(1, 'rgba(5,2,25,0)'); c.save(); c.translate(0, y * .82); c.scale(1, .18); c.translate(0, 0); c.fillStyle = g; c.setTransform(c.getTransform()); c.beginPath(); c.restore(); c.save(); c.translate(x, y); c.scale(1, .16); g = c.createRadialGradient(0, 0, 0, 0, 0, w); g.addColorStop(0, 'rgba(5,2,25,' + (a || .55) + ')'); g.addColorStop(1, 'rgba(5,2,25,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, w, 0, 7); c.fill(); c.restore() }
/* ---- figura humana: cada miembro, un trazo grueso de punta redonda; las rodillas y los codos salen solos ---- */
function codo(a, b, l1, l2, s) { var dx = b[0] - a[0], dy = b[1] - a[1], d = Math.min(Math.hypot(dx, dy), l1 + l2 - .01), k = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - k * k)), q = Math.hypot(dx, dy) || 1; return [a[0] + dx / q * k + s * -dy / q * h, a[1] + dy / q * k + s * dx / q * h] }
function trazo(c, P, w, col) { c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(P[0][0], P[0][1]); for (var i = 1; i < P.length; i++) c.lineTo(P[i][0], P[i][1]); c.stroke() }
function miembro(c, P, w1, w2, col) { for (var i = 0; i < P.length - 1; i++) { var a = P[i], b = P[i + 1], n = 14, r1 = lerp(w1, w2, i / (P.length - 1)) / 2, r2 = lerp(w1, w2, (i + 1) / (P.length - 1)) / 2, an = Math.atan2(b[1] - a[1], b[0] - a[0]); c.fillStyle = col; c.beginPath(); c.arc(a[0], a[1], r1, an + Math.PI / 2, an - Math.PI / 2); c.arc(b[0], b[1], r2, an - Math.PI / 2, an + Math.PI / 2); c.closePath(); c.fill() } }
/* o: cad (cadera), tronco (grados, + hacia delante), pies [[x,y],[x,y]], manos [[x,y],[x,y]] o 'cruzados', mira 1 */
var LP = 178, LS = 172, LT = 214, LB = 116, LA = 108;
function persona(c, o) {
  var a = o.tronco * Math.PI / 180, cad = o.cad, ho = [cad[0] + Math.sin(a) * LT, cad[1] - Math.cos(a) * LT], ca = [ho[0] + Math.sin(a * .7) * 78 + 8, ho[1] - Math.cos(a * .7) * 78];
  var ro = o.ropa || C.m, ro2 = '#3B28A6', pi = C.piel, pi2 = '#BDB4EE', pan = '#CFC9F7', pan2 = '#8E84D6';
  [1, 0].forEach(function (k) { var p = o.pies[k], r = codo(cad, p, LP, LS, -1), c1 = k ? pan2 : pan; miembro(c, [cad, r, [p[0], p[1] - 10]], 82, 40, c1); c.fillStyle = k ? '#A8812F' : C.o; c.save(); c.translate(p[0], p[1]); c.rotate((o.pie && o.pie[k] || 0)); c.beginPath(); c.moveTo(-26, -34); c.quadraticCurveTo(-34, 14, -24, 16); c.lineTo(70, 16); c.quadraticCurveTo(84, 14, 72, -4); c.quadraticCurveTo(44, -14, 24, -36); c.closePath(); c.fill(); c.restore();
    if (k === 1 && o.manos !== 'cruzados') brazo(1, pi2, ro2) });
  c.fillStyle = ro; c.beginPath(); var nx = Math.cos(a), ny = Math.sin(a); c.moveTo(cad[0] - nx * 45, cad[1] - ny * 45 + 16); c.quadraticCurveTo(cad[0] - nx * 58 + Math.sin(a) * LT * .55, cad[1] - ny * 58 - Math.cos(a) * LT * .55, ho[0] - nx * 40, ho[1] - ny * 40 - 14); c.quadraticCurveTo(ho[0], ho[1] - 44, ho[0] + nx * 42, ho[1] + ny * 42 - 8); c.quadraticCurveTo(cad[0] + nx * 62 + Math.sin(a) * LT * .5, cad[1] + ny * 62 - Math.cos(a) * LT * .5, cad[0] + nx * 45, cad[1] + ny * 45 + 16); c.quadraticCurveTo(cad[0], cad[1] + 46, cad[0] - nx * 45, cad[1] - ny * 45 + 16); c.fill();
  trazo(c, [[ho[0] + 2, ho[1] - 18], [ca[0] - 4, ca[1] + 20]], 38, pi2);
  c.fillStyle = pi; c.beginPath(); c.ellipse(ca[0], ca[1], 45, 52, a * .6, 0, 7); c.fill(); c.fillStyle = o.pelo || '#1C1148'; c.save(); c.translate(ca[0], ca[1]); c.rotate(a * .6); c.beginPath(); c.moveTo(34, -34); c.quadraticCurveTo(10, -68, -26, -50); c.quadraticCurveTo(-60, -28, -46, 18); c.quadraticCurveTo(-40, 26, -32, 14); c.quadraticCurveTo(-30, -16, -10, -26); c.quadraticCurveTo(14, -22, 34, -34); c.fill(); c.restore();
  if (o.manos === 'cruzados') { var e = [ho[0] + nx * 44 + Math.sin(a) * -96, ho[1] + ny * 44 + Math.cos(a) * 96], m = [ho[0] + nx * 58 - Math.sin(a) * 36, ho[1] + ny * 58 + Math.cos(a) * 36]; miembro(c, [ho, e], 50, 42, ro2); miembro(c, [e, m], 40, 32, pi); c.fillStyle = pi; c.beginPath(); c.arc(m[0], m[1], 21, 0, 7); c.fill() } else brazo(0, pi, ro);
  function brazo(k, cp, cr) { var m = o.manos[k], e = codo(ho, m, LB, LA, 1); miembro(c, [ho, e], 50, 40, k ? cr : '#6C53EE'); miembro(c, [e, m], 38, 30, cp); c.fillStyle = cp; c.beginPath(); c.arc(m[0], m[1], 20, 0, 7); c.fill() }
}
/* de la silla a de pie: s = 0 sentado, 1 de pie. Devuelve la pose para persona() con los pies en (0, 0) */
function deSilla(s, x, y) { var e = suave(s), cx = lerp(-168, 4, e), cy = lerp(-186, -371, Math.pow(e, 1.25)), lean = 6 + 40 * Math.sin(Math.PI * Math.pow(s, .8)) * (s < 1 ? 1 : 0) * (1 - s * .25) - 3 * e; return { cad: [x + cx, y + cy], tronco: lean, pies: [[x, y - 16], [x - 26, y - 22]], manos: 'cruzados' } }
/* andar: f = fase en ciclos */
function andando(f, x, y) { function pie(p) { p = p - Math.floor(p); var z = 118; if (p < .56) return [lerp(z, -z, p / .56), 0, 0]; var q = (p - .56) / .44; return [lerp(-z, z, suave(q)), -72 * Math.sin(Math.PI * q), Math.sin(Math.PI * q) * .5 - .12] } var a = pie(f), b = pie(f + .5), al = Math.sin(f * 2 * Math.PI) * 70, bo = Math.abs(Math.cos(f * 2 * Math.PI)) * 9, cy = y - 338 + bo; return { cad: [x, cy], tronco: 5, pies: [[x + a[0], y - 16 + a[1]], [x + b[0], y - 16 + b[1]]], pie: [a[2], b[2]], manos: [[x + 26 - al * 1.15, cy - 24 - Math.abs(al) * .22], [x + 26 + al * 1.15, cy - 24 - Math.abs(al) * .22]] } }
function silla(c, x, y, k) { c.save(); c.globalAlpha *= k == null ? 1 : k; var m = '#4B3BB0', m2 = '#35278A'; trazo(c, [[x - 262, y - 6], [x - 262, y - 420]], 24, m2); trazo(c, [[x - 92, y - 6], [x - 92, y - 140]], 24, m); trazo(c, [[x - 262, y - 6], [x - 262, y - 140]], 24, m); rr(c, x - 284, y - 158, 214, 38, 19); c.fillStyle = '#7A67E8'; c.fill(); rr(c, x - 284, y - 440, 46, 176, 22); c.fillStyle = '#7A67E8'; c.fill(); c.restore() }
function suelo(c, x1, x2, y) { var g = c.createLinearGradient(x1, 0, x2, 0); g.addColorStop(0, 'rgba(164,156,255,0)'); g.addColorStop(.5, 'rgba(164,156,255,.65)'); g.addColorStop(1, 'rgba(164,156,255,0)'); c.strokeStyle = g; c.lineWidth = 5; c.beginPath(); c.moveTo(x1, y); c.lineTo(x2, y); c.stroke() }
function crono(c, x, y, r, seg, tot, col, tx) { c.save(); c.lineWidth = r * .13; c.strokeStyle = 'rgba(164,156,255,.22)'; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.strokeStyle = col || C.o; c.lineCap = 'round'; c.beginPath(); c.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.max(.001, lim(seg / tot, 0, 1)) * Math.PI * 2); c.stroke(); texto(c, tx || num(seg, 1), x, y + r * .2, r * .62, C.b, 'center', 800, true); texto(c, 's', x, y + r * .56, r * .24, C.la, 'center', 600); c.restore() }
function barra(c, x, y, w, h, k, et, val, col, alfa) { c.save(); c.globalAlpha *= alfa == null ? 1 : alfa; texto(c, et, x, y - 20, 42, C.b, 'left', 600); rr(c, x, y, w, h, 16); c.fillStyle = 'rgba(164,156,255,.13)'; c.fill(); if (k > .004) { rr(c, x, y, Math.max(h * .6, w * k), h, 16); var g = c.createLinearGradient(x, 0, x + w * k, 0); g.addColorStop(0, col); g.addColorStop(1, col); c.fillStyle = g; c.fill() } texto(c, val, x + w, y - 18, 58, col === C.g ? C.la : C.b, 'right', 800, true); c.restore() }
/* fondo ilustrado opcional (F['silla' + 'v' o 'h']): entra detras del dibujo, muy oscurecido arriba, donde va la frase, y se apaga en el cierre */
function telon(c, f, w, h, t, D, hz, fin) { var z = 1.06 - .06 * suave(t / D), k = Math.max(w / f.width, h / f.height) * z, a = tr(t, 0, .9) * (1 - .75 * suave(fin)); c.save(); c.globalAlpha = .62 * a; c.drawImage(f, (w - f.width * k) / 2, (h - f.height * k) / 2, f.width * k, f.height * k); c.globalAlpha = a; var g = hz ? c.createLinearGradient(0, 0, w, 0) : c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(20,11,58,.92)'); g.addColorStop(hz ? .42 : .3, 'rgba(20,11,58,.78)'); g.addColorStop(hz ? .7 : .55, 'rgba(20,11,58,.3)'); g.addColorStop(1, 'rgba(20,11,58,.55)'); c.fillStyle = g; c.fillRect(0, 0, w, h); c.restore() }
G.FBEanim = { E: {}, F: {}, C: C, u: { lim: lim, lerp: lerp, suave: suave, sale: sale, rebote: rebote, tr: tr, num: num, texto: texto, rr: rr, letra: letra, sombra: sombra, persona: persona, deSilla: deSilla, andando: andando, silla: silla, suelo: suelo, crono: crono, barra: barra, trazo: trazo, miembro: miembro },
  dibuja: function (c, id, t, W, H) {
    var e = this.E[id], hz = W > H, D = e.d; t = lim(t, 0, D); c.save(); c.setTransform(W / (hz ? 1920 : 1080), 0, 0, H / (hz ? 1080 : 1920), 0, 0); var w = hz ? 1920 : 1080, h = hz ? 1080 : 1920; fondo(c, w, h, t);
    var fin = tr(t, D - 3.2, D - 2.7), te = this.F[id + (hz ? 'h' : 'v')]; if (te && te.width) telon(c, te, w, h, t, D, hz, fin);
    var S = hz ? { x: 900, y: 130, w: 940, h: 820 } : { x: 80, y: 640, w: 920, h: 820 };
    /* dibujo, en una caja de 920 x 820 */
    if (fin < 1) { c.save(); c.globalAlpha = 1 - suave(fin); c.translate(S.x + (S.w - 920) / 2, S.y); e.f(c, t); c.restore() }
    /* frases */
    e.x.forEach(function (b, i) { var n = e.x[i + 1], z = n ? n[0] : D - 3; if (t < b[0] || t > z + .3) return; var k = tr(t, b[0], b[0] + .9), kf = suave(tr(t, z, z + .28)); if (hz) frase(c, b[1], 110, 330, 84, 740, k, kf, 'left', 6); else frase(c, b[1], 540, 318, 88, 920, k, kf, 'center', 4) });
    if (e.fu) { c.save(); c.globalAlpha = .8 * (1 - fin); texto(c, e.fu, hz ? 110 : 540, hz ? 960 : 1530, 30, C.la, hz ? 'left' : 'center', 500); c.restore() }
    marca(c, hz ? 110 : 540, hz ? 170 : 170, hz, 1 - fin);
    if (fin > 0) cierre(c, w, h, tr(t, D - 2.9, D - 1.9), e.c); c.restore() } };
function lobo(c, x, y, s, col) { var L = G.FBElobo; if (!L) return; c.save(); c.translate(x, y); c.scale(s / 1092, s / 1092); c.translate(-627, -628); c.fillStyle = col; c.fill(L.p || (L.p = new Path2D(L.d)), 'evenodd'); c.restore() }
function marca(c, x, y, izq, k) { c.save(); c.globalAlpha = .92 * k; letra(c, 32, 700, true); var s = 'Fuerza Basada en Evidencia', w = c.measureText(s).width, X = izq ? x : x - (w + 62) / 2; lobo(c, X + 22, y - 11, 50, C.mc); texto(c, s, X + 62, y, 32, C.la, 'left', 700, true); c.restore() }
function cierre(c, w, h, k, x) { var q = sale(k), cx = w / 2, cy = h * .4; c.save(); c.globalAlpha = q; c.translate(0, (1 - q) * 40); lobo(c, cx, cy - 170, 230, C.b); c.restore(); c.save(); c.globalAlpha = q; frase(c, x[0], cx, cy + 70, 80, Math.min(920, w - 160), k, 0, 'center', 3); c.restore(); var b = sale(k * 1.6 - .6), L = parte(c, x[0], 80, Math.min(920, w - 160)).length, y = cy + 70 + L * 91 + 10; c.save(); c.globalAlpha = b; letra(c, 44, 700); var W = c.measureText(x[1]).width + 110; rr(c, cx - W / 2, y, W, 104, 52); c.fillStyle = C.b; c.fill(); texto(c, x[1], cx, y + 67, 44, '#241665', 'center', 700); c.restore() }
})(typeof window === 'undefined' ? globalThis : window);
