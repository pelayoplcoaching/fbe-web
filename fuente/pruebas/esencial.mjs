// FBE Esencial: la función de reserva (plazas, ventanas y pago de Stripe, con Stripe simulado) y los estados de la página
import { chromium, servir, RAIZ, SALIDA } from './comun.mjs';
import * as F from '../formularios/funciones/esencial.mjs';
import { readFileSync } from 'node:fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const D = (t) => Date.parse(t);
// Apertura sin fecha (decisión de Pelayo del 10/12/2026: abrir solo con las condiciones publicadas). La página y la función tienen
// que ir a la par; el resto de la prueba mira la lógica de las ventanas con la fecha que estaba prevista (15/12).
const SIN_FECHA = !isFinite(F.FECHAS.abre), PAG_SIN_FECHA = /data-pronto="Muy pronto"/.test(readFileSync(`${RAIZ}/esencial.html`, 'utf8'));
ok(SIN_FECHA === PAG_SIN_FECHA, `la página y la función, a la par: ${SIN_FECHA ? 'las dos sin fecha de apertura' : 'las dos con fecha'}`);
if (SIN_FECHA) {
  ok(['2026-12-20T12:00:00+01:00', '2027-01-05T12:00:00+01:00'].every(t => F.ventana(D(t)) === 'pronto'), 'sin fecha de apertura: la función no abre ninguna ventana');
  F.FECHAS.abre = D('2026-12-15T00:00:00+01:00');
}

// ---- La función, sin red: Stripe simulado ----
ok([F.FECHAS.abre - 1000, F.FECHAS.abre, D('2027-01-02T23:59:59+01:00'), D('2027-01-03T00:00:00+01:00'), D('2027-01-10T23:59:59+01:00'), D('2027-01-11T00:00:00+01:00')]
  .map(t => F.ventana(t)).join(' ') === 'pronto lista lista video video cerrado', `ventanas: lista desde el ${new Date(F.FECHAS.abre).toLocaleDateString('es-ES', { timeZone: 'Europe/Madrid' })}, vídeo desde el 3/1, cierre el 10/1 a las 23:59`);
const ahora = D('2026-12-20T12:00:00+01:00'), c = F.datosPago('nut', 'a', 'lista', ahora);
ok(c.get('subscription_data[billing_cycle_anchor]') === String(D('2027-01-11T09:00:00+01:00') / 1000) && c.get('subscription_data[proration_behavior]') === 'none', 'primer cobro el lunes 11/1 y sin cobro hasta entonces (proration none)');
ok(c.get('line_items[0][price]') === F.PRECIOS['nut-a'] && c.get('mode') === 'subscription', 'precio del nivel y la forma de pago elegidos');
ok(c.get('subscription_data[metadata][ventana]') === 'lista' && c.get('metadata[tanda]') === F.TANDA && c.get('subscription_data[metadata][nivel]') === 'nut', 'la suscripción y el pago llevan tanda, ventana y nivel');
ok(+c.get('expires_at') - ahora / 1000 >= 1800 && /\/esencial-gracias\.html(\?s=\{CHECKOUT_SESSION_ID\})?$/.test(c.get('success_url')) && c.get('cancel_url').endsWith('/esencial.html#precios'), 'el pago caduca a los 31 min y vuelve a gracias o a precios');
ok(/11 de enero de 2027/.test(c.get('custom_text[submit][message]')) && c.get('consent_collection[terms_of_service]') === 'required', 'Stripe avisa de la fecha del primer cobro y pide aceptar');
{ const k = F.datosPago('ent', 'm', 'lista', ahora, true), t = k.get('custom_text[terms_of_service_acceptance][message]'), s = k.get('custom_text[submit][message]');
  { const pub = !/<meta name="fbe-cond" content="borrador">/.test(readFileSync(`${RAIZ}/condiciones.html`, 'utf8'));
    ok(F.CONDICIONES === pub, F.CONDICIONES ? 'condiciones publicadas y encendidas en la función, a la par' : 'los textos de las condiciones siguen apagados hasta publicar condiciones.html'); }
  ok(/condiciones\.html/.test(t) && /14,99 €/.test(t) && /cada mes/.test(t) && /14,99 € cada mes/.test(s) && t.length < 1200 && s.length < 1200, 'con las condiciones: casilla y botón con enlace, importe y renovación');
  const ta = F.datosPago('nut', 'a', 'lista', ahora, true).get('custom_text[terms_of_service_acceptance][message]');
  ok(!/no se devuelven los meses/.test(t) && /no se devuelven los meses que quedan/.test(ta) && ta.length < 1200, 'con las condiciones: en el anual, la casilla dice que la baja no devuelve los meses que quedan'); }
// El precio mensual solo se puede reservar si el 11/1 cae dentro del primer mes (lo exige Stripe)
ok(Math.max(F.FECHAS.abre, D('2026-12-11T09:00:00+01:00')) + 31 * 864e5 >= F.FECHAS.ancla, 'desde que se puede reservar el mensual (11/12, 9:00), el 11/1 está a menos de un mes');
ok(F.sinPlaza({ vivas: 20, abiertos: 0 }, 'lista') === 'lleno-lista' && F.sinPlaza({ vivas: 20, abiertos: 0 }, 'video') === 'lleno' && F.sinPlaza({ vivas: 19, abiertos: 1 }, 'video') === 'casi' && F.sinPlaza({ vivas: 19, abiertos: 0 }, 'lista') === null, 'llenas, casi (pagos a medias) o con plaza');

ok(F.sinPlaza({ vivas: 0, abiertos: 40 }, 'video') === null && F.sinPlaza({ vivas: 14, abiertos: 40 }, 'video') === null && F.sinPlaza({ vivas: 15, abiertos: 5 }, 'video') === 'casi' && F.sinPlaza({ vivas: 15, abiertos: 4 }, 'video') === null, 'quien solo mira la página de reserva no bloquea plazas: los pagos a medias cuentan en las cinco últimas');
{ const w = F.datosPagoWeb('ent', 'm', 'lista', ahora); ok(w.get('payment_method_types[0]') === 'card' && w.get('wallet_options[link][display]') === 'never' && !w.has('payment_method_types[1]') && c.get('payment_method_types[0]') === 'card', 'solo tarjeta, como dicen la página y las condiciones (sin Klarna, Amazon Pay ni el recuadro de Link)'); }
{ const k = F.correoReserva({ metadata: { nivel: 'ent', pago: 'm' }, customer_details: { name: 'PELAYO FERNANDEZ' } }), n = F.correoReserva({ metadata: { nivel: 'nut', pago: 'a' }, customer_details: { name: null } });
  ok(/^Hola, Pelayo:/.test(k.texto) && /^Hola:/.test(n.texto) && [k.texto, k.html, n.texto].every(t => /Tu plaza en FBE Esencial: tu código para entrar/.test(t) && !/te escribo a este correo/.test(t)) && /199 € cada año/.test(n.texto), 'correo de la reserva: el nombre sin mayúsculas de tarjeta y dónde llega el código para entrar'); }

let llamadas = [];
function stripeFalso({ subs = [], completas = [], abiertas = [], falla = false, sinElements = false } = {}) {
  llamadas = [];
  globalThis.fetch = async (url, op = {}) => {
    llamadas.push({ url, op }); const u = new URL(url); const r = (o, st = 200) => new Response(JSON.stringify(o), { status: st, headers: { 'Content-Type': 'application/json' } });
    if (falla) return r({ error: { message: 'Invalid API Key provided' } }, 401);
    if (u.pathname === '/v1/subscriptions/search') return r({ data: subs, has_more: false });
    if (u.pathname === '/v1/checkout/sessions' && op.method === 'GET') return r({ data: u.searchParams.get('status') === 'open' ? abiertas : completas, has_more: false });
    if (u.pathname === '/v1/checkout/sessions' && op.method === 'POST') {
      const m = new URLSearchParams(op.body).get('ui_mode');
      if (sinElements && m === 'elements') return r({ error: { message: 'Invalid ui_mode: must be one of hosted, embedded or custom' } }, 400);
      return r({ id: 'cs_prueba', url: m ? null : 'https://checkout.stripe.com/c/pay/cs_prueba', client_secret: m ? 'cs_prueba_secret_x' : null, ui_mode: m || 'hosted_page', amount_total: 0, payment_status: 'unpaid' });
    }
    if (/\/expire$/.test(u.pathname)) return r({ id: 'cs_prueba', status: 'expired' });
    return r({ error: { message: 'no simulado ' + u.pathname } }, 404);
  };
}
const M = { tanda: F.TANDA };
const sub = (id, v, status = 'active') => ({ id, status, metadata: { ...M, ventana: v } });
const llama = async (q, t, clave = 'rk_prueba') => {
  globalThis.Netlify = { env: { get: (k) => (k === 'STRIPE_KEY' ? clave : undefined) } };
  const real = Date.now; Date.now = () => D(t);
  try { return await F.default(new Request('https://fbe-formularios.netlify.app/.netlify/functions/esencial' + q)); } finally { Date.now = real; }
};
const a = (r) => r.headers.get('Location') || '';
stripeFalso();
ok(a(await llama('?n=ent&p=m', '2026-12-01T10:00:00+01:00')).endsWith('esencial.html?esencial=pronto#precios') && llamadas.length === 0, 'antes del 15/12: vuelve con «pronto» sin tocar Stripe');
ok(a(await llama('?n=ent&p=m', '2027-01-11T08:00:00+01:00')).endsWith('esencial=cerrado#precios'), 'tras el cierre: «cerrado»');
ok(a(await llama('?n=xx&p=m', '2026-12-20T10:00:00+01:00')).endsWith('esencial=error#precios'), 'nivel desconocido: «error»');
ok(a(await llama('?n=ent&p=m', '2026-12-20T10:00:00+01:00', '')).endsWith('esencial=error#precios'), 'sin la clave de Stripe en Netlify: «error»');
stripeFalso({ subs: [sub('sub_1', 'lista'), sub('sub_2', 'lista'), sub('sub_3', 'lista', 'canceled')] });
let r = await llama('?n=nut&p=a', '2026-12-20T10:00:00+01:00'); const post = llamadas.find(x => x.op.method === 'POST');
ok(r.status === 303 && a(r) === 'https://checkout.stripe.com/c/pay/cs_prueba', 'con plaza: va al pago de Stripe');
ok(post && new URLSearchParams(post.op.body).get('subscription_data[metadata][ventana]') === 'lista' && post.op.headers.Authorization === 'Bearer rk_prueba', 'el pago se abre en la ventana de la lista con la clave de Netlify');
ok(decodeURIComponent(llamadas[0].url).includes(`metadata['ventana']:'lista'`), 'cuenta solo las plazas de su ventana');
stripeFalso({ subs: Array.from({ length: 20 }, (_, i) => sub('sub_' + i, 'lista')) });
ok(a(await llama('?n=ent&p=m', '2026-12-28T10:00:00+01:00')).endsWith('esencial=lleno-lista#precios') && !llamadas.some(x => x.op.method === 'POST'), 'lista llena: «lleno-lista» y no abre pago');
stripeFalso({ subs: Array.from({ length: 20 }, (_, i) => sub('sub_' + i, 'video')) });
ok(a(await llama('?n=ent&p=m', '2027-01-05T10:00:00+01:00')).endsWith('esencial=lleno#precios'), 'vídeo lleno: «lleno»');
stripeFalso({ subs: Array.from({ length: 19 }, (_, i) => sub('sub_' + i, 'video')), abiertas: [{ id: 'cs_a', metadata: { ...M, ventana: 'video' } }, { id: 'cs_b', metadata: { ...M, ventana: 'lista' } }] });
ok(a(await llama('?n=ent&p=m', '2027-01-05T10:00:00+01:00')).endsWith('esencial=casi#precios'), '19 reservas y un pago a medias: «casi»');
// la búsqueda de Stripe aún no ve la suscripción recién creada: la cuenta por el pago terminado, sin repetirla
stripeFalso({ subs: [sub('sub_1', 'video')], completas: [{ id: 'cs_1', subscription: 'sub_1', metadata: { ...M, ventana: 'video' } }, { id: 'cs_2', subscription: 'sub_2', metadata: { ...M, ventana: 'video' } }, { id: 'cs_3', subscription: 'sub_9', metadata: { tanda: 'otra', ventana: 'video' } }] });
ok(JSON.stringify(await F.ocupadas('rk', 'video', D('2027-01-05T10:00:00+01:00'))) === '{"vivas":2,"abiertos":0}', 'suma los pagos terminados que la búsqueda aún no ve, sin contar dos veces');
stripeFalso({ subs: [sub('sub_1', 'video'), { ...sub('sub_2', 'video'), cancel_at_period_end: true }, { ...sub('sub_3', 'video'), cancel_at: 1799654400 }], completas: [{ id: 'cs_3', subscription: 'sub_3', metadata: { ...M, ventana: 'video' } }] });
ok(JSON.stringify(await F.ocupadas('rk', 'video', D('2027-01-05T10:00:00+01:00'))) === '{"vivas":1,"abiertos":0}', 'quien se da de baja antes del primer cobro deja su plaza libre');
stripeFalso({ falla: true });
ok(a(await llama('?n=ent&p=m', '2027-01-05T10:00:00+01:00')).endsWith('esencial=error#precios'), 'si Stripe falla: «error»');
stripeFalso({ subs: [sub('sub_1', 'lista')] });
let j = await (await llama('?comprobar=1', '2026-12-01T10:00:00+01:00')).json();
ok(j.ok && j.pago_de_prueba && j.pago_de_prueba.cobro_hoy === 0 && llamadas.some(x => /\/expire$/.test(x.url)) && j.ocupadas.lista.vivas === 1, 'comprobar antes de abrir: abre y cierra un pago de prueba y cuenta plazas');
stripeFalso({ subs: [sub('sub_1', 'lista')] }); j = await (await llama('?comprobar=1', '2026-12-20T10:00:00+01:00')).json();
ok(j.ok && !j.pago_de_prueba && !llamadas.some(x => x.op.method === 'POST'), 'comprobar con las reservas abiertas: solo cuenta, no abre pagos');
j = await (await llama('?comprobar=1', '2026-12-01T10:00:00+01:00', '')).json();
ok(!j.ok && /STRIPE_KEY/.test(j.fallo), 'comprobar sin clave: lo dice');

// ---- Pago en la propia web (11/12/2026) ----
{ const w = F.datosPagoWeb('nut', 'a', 'lista', ahora);
  ok(w.get('ui_mode') === 'elements' && w.get('return_url') === 'https://fuerzabasadaenevidencia.com/esencial-gracias.html?s={CHECKOUT_SESSION_ID}' && !w.has('success_url') && !w.has('cancel_url') && !w.has('custom_text[submit][message]'), 'pago en la web: modo elements, vuelve a gracias con la sesión y sin textos de la página de Stripe');
  ok(w.get('subscription_data[billing_cycle_anchor]') === c.get('subscription_data[billing_cycle_anchor]') && w.get('line_items[0][price]') === F.PRECIOS['nut-a'] && w.get('metadata[tanda]') === F.TANDA && w.get('subscription_data[metadata][alta]') === 'web', 'pago en la web: el mismo primer cobro, el mismo precio y la misma tanda');
  ok(F.datosPagoWeb('ent', 'm', 'prueba', ahora).get('metadata[tanda]') === 'prueba-web', 'la sesión de prueba lleva otra tanda: no cuenta como plaza'); }
const jl = async (q, t, clave) => { const r = await llama(q, t, clave); return { j: await r.json(), cors: r.headers.get('Access-Control-Allow-Origin') }; };
stripeFalso(); let w = await jl('?sesion=1&n=ent&p=m', '2026-12-01T10:00:00+01:00');
ok(!w.j.ok && w.j.estado === 'pronto' && llamadas.length === 0 && w.cors === 'https://fuerzabasadaenevidencia.com', 'sesión web antes de abrir: «pronto», sin tocar Stripe, y solo la web puede leerla');
stripeFalso({ subs: [sub('sub_1', 'lista')] }); w = await jl('?sesion=1&n=nut&p=a', '2026-12-20T10:00:00+01:00');
{ const pw = llamadas.find(x => x.op.method === 'POST');
  ok(w.j.ok && w.j.cs === 'cs_prueba_secret_x' && pw.op.headers['Stripe-Version'] === F.API_ELEMENTS && new URLSearchParams(pw.op.body).get('ui_mode') === 'elements', 'sesión web con plaza: devuelve el client_secret, con la versión de la API que trae elements'); }
stripeFalso({ subs: Array.from({ length: 20 }, (_, i) => sub('sub_' + i, 'lista')) }); w = await jl('?sesion=1&n=ent&p=m', '2026-12-28T10:00:00+01:00');
ok(!w.j.ok && w.j.estado === 'lleno-lista' && !llamadas.some(x => x.op.method === 'POST'), 'sesión web con la lista llena: «lleno-lista» y no abre pago');
stripeFalso({ sinElements: true }); w = await jl('?sesion=1&n=ent&p=m', '2026-12-20T10:00:00+01:00');
ok(w.j.ok && w.j.modo === 'custom' && llamadas.filter(x => x.op.method === 'POST').length === 2, 'si Stripe no acepta elements, prueba con el nombre antiguo (custom)');
stripeFalso(); w = await jl('?sesion=1&n=ent&p=m&prueba=1', '2026-12-01T10:00:00+01:00');
ok(F.PRUEBA_WEB ? (w.j.ok && w.j.prueba && new URLSearchParams(llamadas.find(x => x.op.method === 'POST').op.body).get('metadata[tanda]') === 'prueba-web') : (!w.j.ok && w.j.estado === 'pronto'), F.PRUEBA_WEB ? 'con ?prueba=1 abre una sesión de prueba aunque no esté abierto' : 'la prueba está apagada: ?prueba=1 no abre nada');
w = await jl('?sesion=1&n=xx&p=m', '2026-12-20T10:00:00+01:00'); ok(!w.j.ok && w.j.estado === 'error', 'sesión web con nivel desconocido: «error»');

// ---- La página ----
const s = await servir(RAIZ, 4431); const b = await chromium.launch(); const errs = [];
async function pagina(q, { w = 1280, fecha = null } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
  if (fecha) await ctx.addInitScript(t => { const f = Date.parse(t); Date.now = () => f; }, fecha);
  await ctx.route(/umami|mlcdn|mailerlite|ytimg|youtube/, rr => rr.abort());
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(e.message)); await p.goto('http://localhost:4431/esencial.html' + q); await p.waitForTimeout(400); return p;
}
const est = (p) => p.evaluate(() => {
  const s = document.getElementById('precios'), v = [...document.querySelectorAll('[data-aviso]')].filter(x => !x.hidden).map(x => x.dataset.aviso);
  const bs = [...document.querySelectorAll('.es-b')].map(x => ({ h: x.getAttribute('href') || '', t: x.textContent, dis: x.getAttribute('aria-disabled') === 'true', ver: getComputedStyle(x).display !== 'none' }));
  return { e: s.getAttribute('data-estado') || '', v: v.join(','), bs };
});
let p = await pagina('', { fecha: '2026-12-01T10:00:00+01:00' }); let e = await est(p);
{ const txt = await p.$eval('#precios', x => x.getAttribute('data-pronto'));
  ok(e.e === 'pronto' && e.v === 'pronto' && e.bs.every(x => x.dis && x.t === txt && !x.h), `antes de abrir: aviso de cuándo abren y botones desactivados («${txt}»)`); }
if (PAG_SIN_FECHA) ok(await p.$eval('[data-aviso="pronto"]', x => /abren muy pronto/.test(x.textContent)), 'sin fecha: «Las reservas abren muy pronto»');
await p.locator('#precios').screenshot({ path: `${SALIDA}/esencial-pronto.png` }); await p.context().close();
if (PAG_SIN_FECHA) { p = await pagina('', { fecha: '2026-12-20T10:00:00+01:00' }); e = await est(p); ok(e.e === 'pronto' && e.bs.every(x => x.dis && !x.h), 'sin fecha: el 20/12 sigue sin abrir'); await p.context().close(); }
p = await pagina(PAG_SIN_FECHA ? '?esencial=abierto' : '', { fecha: '2026-12-20T10:00:00+01:00' }); e = await est(p);
ok(e.e === '' && e.v === '' && e.bs.every(x => !x.dis && x.t === 'Reservar plaza' && /^esencial-reserva\.html\?n=(ent|nut)&p=m$/.test(x.h)), 'con las reservas abiertas: botones a la página de reserva, pago mensual');
await p.click('#es-per [data-p="a"]'); e = await est(p);
const precios = await p.$$eval('.es-v', x => x.map(y => y.textContent).join(' '));
ok(e.bs.every(x => /&p=a$/.test(x.h)) && precios === '149 € 199 €', 'al pasar a anual: enlaces con p=a y precios de 149 y 199 €');
ok(await p.$eval('.es-b', x => x.getAttribute('data-umami-event-pago')) === 'anual', 'Umami apunta la forma de pago');
await p.locator('#precios').screenshot({ path: `${SALIDA}/esencial-abierto.png` }); await p.context().close();
for (const [q, av, botones] of [['casi', 'casi', false], ['lleno', 'lleno', false], ['lleno-lista', 'lleno-lista', false], ['cerrado', 'cerrado', false], ['error', 'error', true]]) {
  p = await pagina('?esencial=' + q + '#precios', { fecha: '2026-12-20T10:00:00+01:00' }); e = await est(p);
  ok(e.e === q && e.v === av && e.bs.every(x => x.ver === botones), `?esencial=${q}: su aviso${botones ? ', y los botones siguen' : ' y sin botones'}`);
  if (q === 'casi' || q === 'error') await p.locator('#precios').screenshot({ path: `${SALIDA}/esencial-${q}.png` });
  await p.context().close();
}
p = await pagina('', { fecha: '2027-01-11T00:00:01+01:00' }); e = await est(p);
ok(e.e === 'cerrado' && e.v === 'cerrado' && e.bs.every(x => !x.ver), 'tras el cierre, sola: «plazas cerradas»'); await p.context().close();
p = await pagina('?esencial=abierto', { fecha: '2026-12-01T10:00:00+01:00' }); e = await est(p);
ok(e.e === '' && e.bs.every(x => !x.dis), '?esencial=abierto enseña los botones activos antes de abrir'); await p.context().close();
p = await pagina('', { w: 390, fecha: '2026-12-20T10:00:00+01:00' });
await p.locator('#precios').screenshot({ path: `${SALIDA}/esencial-movil.png` }); await p.context().close();
// Página de reserva (pago en la web), con la función y Stripe.js simulados
const STRIPE_FALSO = `window.Stripe=function(pk,o){window.__pk=pk;return{initCheckoutElementsSdk:function(op){window.__op=op;return{createPaymentElement:function(o){window.__pe=o;return{mount:function(s){document.querySelector(s).innerHTML='<div class="falso">tarjeta</div>'},on:function(e,f){if(e==='ready')setTimeout(f,20)}}},
loadActions:function(){return Promise.resolve({type:'success',actions:{updateEmail:function(e){window.__email=e;return Promise.resolve({type:'success'})},confirm:function(){window.__conf=(window.__conf||0)+1;return Promise.resolve(window.__rechaza?{type:'error',error:{message:'Tu tarjeta ha sido rechazada.'}}:{type:'success'})}}})}}}}};`;
async function reserva(q, { fn = { ok: true, cs: 'cs_prueba_secret_x' }, pk = 'pk_live_falsa', w = 1280 } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' }); const pedidas = [];
  await ctx.route(/umami|mlcdn|mailerlite|ytimg|youtube/, rr => rr.abort());
  await ctx.route('https://js.stripe.com/**', rr => rr.fulfill({ contentType: 'application/javascript', body: STRIPE_FALSO }));
  await ctx.route(/fbe-formularios\.netlify\.app/, rr => { pedidas.push(rr.request().url()); rr.fulfill({ contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: JSON.stringify(fn) }); });
  await ctx.route(/esencial-reserva\.html/, async rr => { const r = await rr.fetch(); rr.fulfill({ response: r, body: (await r.text()).replace(/"pk": "[^"]*"/, `"pk": "${pk}"`) }); });
  const p = await ctx.newPage(); p.on('pageerror', x => errs.push(x.message)); await p.goto('http://localhost:4431/esencial-reserva.html' + q); await p.waitForTimeout(500); p.pedidas = pedidas; return p;
}
const rs = (p) => p.evaluate(() => ({ e: document.getElementById('reserva').getAttribute('data-estado') || '', v: [...document.querySelectorAll('[data-aviso]')].filter(x => !x.hidden).map(x => x.dataset.aviso).join(','),
  form: !document.getElementById('r-form').hidden, imp: [...document.querySelectorAll('.r-imp')].map(x => x.textContent).join('|'), cada: document.querySelector('.r-cada').textContent,
  anual: [...document.querySelectorAll('.r-anual')].every(x => !x.hidden), boton: document.getElementById('r-boton').textContent, dis: document.getElementById('r-boton').disabled,
  err: document.getElementById('r-error').hidden ? '' : document.getElementById('r-error').textContent, tarjeta: !!document.querySelector('#r-pago-el .falso'), prueba: !document.getElementById('r-prueba').hidden,
  robots: document.querySelector('meta[name=robots]')?.content, tabs: document.body.classList.contains('con-tabs') }));
p = await reserva('?n=ent&p=m'); let rr = await rs(p);
ok(rr.form && rr.tarjeta && !rr.dis && rr.boton === 'Reservar con obligación de pago' && rr.imp.split('|').every(x => x === '14,99 €') && rr.cada === 'mes' && !rr.anual && rr.robots === 'noindex', 'reserva: formulario de Stripe montado, botón «Reservar con obligación de pago», 14,99 € al mes, noindex');
ok(p.pedidas.length === 1 && /\?sesion=1&n=ent&p=m$/.test(p.pedidas[0]) && await p.evaluate(() => window.__pk === 'pk_live_falsa' && window.__op.clientSecret === 'cs_prueba_secret_x'), 'reserva: pide la sesión a la función y arranca Stripe con su client_secret');
ok(await p.evaluate(() => window.__pe && window.__pe.fields.billingDetails.name === 'always' && window.__pe.wallets.link === 'never'), 'reserva: el formulario pide el nombre (con él saluda la app) y no enseña Link');
await p.click('#r-boton'); rr = await rs(p); ok(/correo válido/.test(rr.err) && !(await p.evaluate(() => window.__conf)), 'sin correo: lo pide y no paga');
await p.fill('#r-correo', 'ana@ejemplo.es'); await p.click('#r-boton'); rr = await rs(p);
ok(/aceptar las condiciones/.test(rr.err) && !(await p.evaluate(() => window.__conf)), 'sin la casilla: pide aceptar las condiciones y no paga');
await p.check('#r-acepto'); await p.click('#r-boton'); await p.waitForTimeout(200);
ok(await p.evaluate(() => window.__conf === 1 && window.__email === 'ana@ejemplo.es') && (await rs(p)).err === '', 'con correo y casilla: pasa el correo a Stripe y confirma una vez');
await p.locator('#reserva').screenshot({ path: `${SALIDA}/esencial-reserva.png` }); await p.context().close();
p = await reserva('?n=nut&p=a', { w: 390 }); await p.evaluate(() => { window.__rechaza = true }); rr = await rs(p);
ok(rr.imp.split('|').every(x => x === '199 €') && rr.cada === 'año' && rr.anual && !rr.tabs, 'anual: 199 € al año, la frase del plan anual a la vista y sin pestañas de abajo');
await p.fill('#r-correo', 'ana@ejemplo.es'); await p.check('#r-acepto'); await p.click('#r-boton'); await p.waitForTimeout(200); rr = await rs(p);
ok(rr.err === 'Tu tarjeta ha sido rechazada.' && !rr.dis && rr.boton === 'Reservar con obligación de pago', 'si Stripe rechaza la tarjeta: lo dice y se puede volver a probar');
await p.screenshot({ path: `${SALIDA}/esencial-reserva-movil.png`, fullPage: true }); await p.context().close();
for (const est of ['lleno', 'lleno-lista', 'pronto', 'casi', 'cerrado']) {
  p = await reserva('?n=ent&p=m', { fn: { ok: false, estado: est } }); rr = await rs(p);
  ok(rr.e === est && rr.v === est && !rr.form, `reserva, la función dice «${est}»: su aviso y sin formulario`); await p.context().close();
}
p = await reserva(''); rr = await rs(p); ok(rr.e === 'elige' && rr.v === 'elige' && !rr.form && p.pedidas.length === 0, 'reserva sin nivel ni forma de pago: «Elige primero tu plaza» y no pide nada'); await p.context().close();
p = await reserva('?n=ent&p=m', { pk: '' }); rr = await rs(p);
ok(rr.e === 'error' && !rr.form && p.pedidas.length === 0, 'reserva sin la clave publicable de Stripe: «No se ha podido abrir el pago» y no pide sesión'); await p.context().close();
p = await reserva('?n=ent&p=a&prueba=1'); rr = await rs(p); ok(rr.prueba && /&prueba=1$/.test(p.pedidas[0] || ''), 'vista de prueba: aviso arriba y pide una sesión de prueba'); await p.context().close();
// Página de gracias
const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, reducedMotion: 'reduce' }); await ctx.route(/umami/, rr => rr.abort());
p = await ctx.newPage(); p.on('pageerror', x => errs.push(x.message)); await p.goto('http://localhost:4431/esencial-gracias.html'); await p.waitForTimeout(400);
const g = await p.evaluate(() => ({ h1: document.querySelector('h1').textContent, portal: !!document.querySelector('a[href^="https://billing.stripe.com/p/login/"]'), robots: document.querySelector('meta[name=robots]')?.content, pasos: document.querySelectorAll('.pasitos li').length, tabs: document.body.classList.contains('con-tabs') }));
ok(await p.evaluate(() => /código para entrar en la app/.test(document.body.textContent) && !/te escribo al correo/.test(document.body.textContent)), 'gracias: dice que el código llega por correo en unos minutos');
ok(g.h1 === 'Plaza reservada.' && g.portal && g.robots === 'noindex' && g.pasos === 4 && !g.tabs, 'gracias: título, enlace a la suscripción, noindex, cuatro pasos y sin pestañas de abajo');
await p.evaluate(() => document.querySelectorAll('.sube').forEach(x => x.classList.add('ya'))); await p.screenshot({ path: `${SALIDA}/esencial-gracias.png`, fullPage: true });
ok(errs.length === 0, 'sin errores de guion ' + errs.join(' | '));
await b.close(); s.close(); console.log(mal ? 'FALLOS ' + mal : 'todo correcto'); process.exit(0);
