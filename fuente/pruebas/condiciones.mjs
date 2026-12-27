// Condiciones de contratación (8/12/2026): página oculta mientras es borrador, pendientes marcados, datos de la web,
// PDF para el correo, y el correo de confirmación de la reserva de FBE Esencial (función de Netlify, sin red).
import { chromium, servir, RAIZ, paginas } from './comun.mjs';
import fs from 'fs';
let mal = 0; const ok = (c, m) => { console.log((c ? '  ✔ ' : '  ✘ ') + m); if (!c) mal++; };
const lee = f => fs.readFileSync(RAIZ + '/' + f, 'utf8');
const h = lee('condiciones.html');
const borrador = h.includes('class="cond-aviso"');

console.log('Página');
if (borrador) {
  ok(h.includes('name="robots" content="noindex"'), 'borrador: noindex');
  ok(!lee('sitemap.xml').includes('condiciones'), 'borrador: fuera del sitemap');
  ok(!lee('buscar.json').includes('condiciones.html'), 'borrador: fuera del buscador');
  ok(!lee('sw.js').includes('condiciones'), 'borrador: fuera de la caché sin conexión');
  // esencial-reserva (pago en la web) lleva el enlace en la casilla, pero no se puede usar hasta abrir las reservas, y las reservas
  // solo abren con las condiciones publicadas (decisión de Pelayo del 10/12/2026): por eso no cuenta aquí.
  const enl = paginas().filter(p => p !== 'condiciones' && p !== 'esencial-reserva' && lee(p + '.html').includes('condiciones.html'));
  ok(enl.length === 0, 'borrador: ninguna página la enlaza' + (enl.length ? ' (' + enl.join(', ') + ')' : ''));
  const n = (h.split('<details class="cond-mas">')[0].match(/class="pend"/g) || []).length, cab = h.match(/(\d+) marcas? en (\d+) puntos?/);
  ok(cab && +cab[1] === n, `el aviso cuenta los pendientes (${n}${n === 0 ? ': lista para publicar' : ''})`);
} else {
  ok(!h.includes('class="pend"'), 'publicada: sin pendientes');
}
const nh2 = (h.match(/<h2 id="/g) || []).length;
ok(nh2 === 15, `15 apartados con ancla en la primera versión: 13 comunes, FBE Esencial y el formulario (${nh2})`);
ok(!/una vez por persona/.test(h) && /del día en que reservas o, si te suscribes después del lanzamiento, del día en que te suscribes/.test(h), 'garantía sin «una vez por persona» y desistimiento también para quien se suscriba después');
// Tercera revisión (10/12/2026): plazo con la fórmula del modelo oficial, cualquier otro medio, baja con la garantía,
// aviso si falla un cobro y qué incluye y qué no cada modalidad dentro del texto, igual que la página de venta
const es = lee('esencial.html');
ok(/El plazo vence a los 14 días naturales del día en que/.test(h) && !/El plazo empieza el día/.test(h) && /cualquier otro medio que deje clara tu decisión/.test(h)
   && /y damos de baja tu suscripción/.test(h) && /si un cobro falla, te avisamos por correo/.test(h), 'tercera revisión: plazo, cualquier medio, baja con la garantía y aviso de cobro fallido');
ok(/Qué incluye Entrenamiento:<\/strong> plantilla según tu objetivo/.test(h) && /Qué incluye Entrenamiento y nutrición:<\/strong> todo lo de Entrenamiento/.test(h)
   && /Qué no incluye:<\/strong> chat conmigo \(no hay mensajes uno a uno\)/.test(h) && es.includes('<b>Chat conmigo</b><span>No hay mensajes uno a uno.</span>'), 'qué incluye y qué no, igual que la página de FBE Esencial');
ok(es.includes('Si en los 14 días siguientes al primer cobro no te convence') && !es.includes('en los primeros 14 días'), 'la página de FBE Esencial dice que la garantía cuenta desde el primer cobro, como las condiciones');
// Datos de la app (10/12/2026): dónde funciona, Supabase en Fráncfort y la política de privacidad de la app, en las condiciones y en la privacidad de la web
const pv = lee('privacidad.html');
ok(/Funciona en iPhone y iPad con iOS 15 o posterior/.test(h) && !/Pendiente · Dispositivos/.test(h) && /Supabase guarda los datos de la app en servidores de Fráncfort/.test(h)
   && h.includes('atletas.fuerzabasadaenevidencia.com/privacidad.html'), 'condiciones: dónde funciona la app, Supabase y la política de privacidad de la app');
ok(/<h2[^>]*>La app de atletas y FBE Esencial/.test(pv) && /Supabase para guardar los datos de la app de atletas/.test(pv) && pv.includes('atletas.fuerzabasadaenevidencia.com/privacidad.html')
   && /casilla aparte antes de darnos esos datos/.test(pv) && !/al reservar el servicio marcando la casilla/.test(pv), 'privacidad: apartado de la app y FBE Esencial, Supabase y consentimiento en casilla aparte');
ok(!/Desistir del contrato aquí|44\/2026/.test(h), 'sin la frase condicional del enlace «Desistir del contrato aquí»');
// Versión del 18/12/2026: la app también está en el App Store (y su compra dentro de la app, desde el 3/1, la cobra Apple)
ok(!/ninguna tienda/.test(h) && /con la app FBE Equipo, del App Store o de Google Play, entrando con tu misma cuenta/.test(h) && /Si te suscribes desde la app de iPhone.<\/strong> Desde el 3 de enero de 2027/.test(h) && /No lleva la garantía de 14 días/.test(h), 'App Store: dónde funciona y compra desde la app de iPhone');
ok(/Resend envía los correos de confirmación/.test(h) && /Resend para enviarte los correos que confirman tus solicitudes y reservas/.test(lee('privacidad.html')), 'Resend en datos personales y en la política de privacidad');
if (borrador) ok(/<details class="cond-mas">/.test(h) && /<h3 id="programas">/.test(h), 'borrador: programas, Puesta a punto, guías y Revisión plegados al final, fuera del índice');
if (borrador || /<h2 id="programas">/.test(h)) ok(['960 €', '1.920 €', '3.200 €', '540 €', '1.080 €', '1.800 €'].every(x => h.includes(x)), 'tarifas semestral y anual de los programas, de TARIFA');
else ok(!/id="programas"/.test(h) && !/<details class="cond-mas">/.test(h), 'publicada solo con FBE Esencial: sin el apartado de programas ni lo de «para más adelante»');
ok(['14,99 €', '149 €', '19,99 €', '199 €', '29,99 €', '299 €'].every(x => h.includes(x)) && h.includes('Fundador, Entrenamiento y nutrición'), 'precios y modalidades de FBE Esencial');
ok(/Garantía de 14 días.<\/strong> Cuenta desde el primer cobro/.test(h) && /la reserva ya es el contrato/.test(h) && /30 días de antelación/.test(h) && /15 días antes de cada renovación, mensual o anual/.test(h), 'las cinco decisiones de Pelayo (C8, C9, C10, C11, C13)');
ok(/Lo pierdes si te das de baja o si un cobro falla/.test(h) && /Lo conservas si cambias entre mensual y anual/.test(h), 'precio de fundador: cuándo se pierde y cuándo se conserva');
ok(!/@gmail/i.test(h) && h.includes('colegiado n.º 282875610'), 'sin Gmail y con el número de colegiado');
ok(/copia fechada de cada versión/.test(h) && /te enviamos el impreso por correo/.test(h) && /No estamos adheridos a ningún sistema de arbitraje/.test(h), 'archivo del contrato (C14), hojas de reclamaciones y arbitraje (C16), como decidió Pelayo');
ok(/<meta name="fbe-cond" content="(borrador|\d{4}-\d{2}-\d{2})">/.test(h), 'la página dice su versión (para la copia fechada del PDF)');
ok(fs.existsSync(RAIZ + '/condiciones.pdf') && fs.statSync(RAIZ + '/condiciones.pdf').size > 50000, 'condiciones.pdf existe');

const s = await servir(RAIZ, 4623); const b = await chromium.launch();
for (const w of [390, 1280]) {
  const p = await b.newPage({ viewport: { width: w, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:4623/condiciones.html'); await p.waitForTimeout(400);
  const d = await p.evaluate(() => ({ des: document.documentElement.scrollWidth > innerWidth + 1, ind: document.querySelectorAll('.indice-p a').length, copia: (document.querySelector('.cond-form .copiar-c') || {}).dataset?.c || '' }));
  ok(!d.des && d.ind === 15 && errs.length === 0, `${w} px: sin desbordes, índice de 15 y sin errores`);
  if (w === 390) ok(/Táchese lo que no proceda/.test(d.copia) && /Fernández de los Ríos 63/.test(d.copia) && !/</.test(d.copia), 'el botón copia el formulario modelo en texto');
  await p.close();
}
await b.close(); s.close();

console.log('Correo de la reserva de FBE Esencial');
const F = await import(RAIZ + '/fuente/formularios/funciones/esencial.mjs?' + Math.random());
const c = F.correoReserva({ metadata: { nivel: 'ent', pago: 'm' }, customer_details: { name: 'Ana López', email: 'ana@ejemplo.com' } });
ok(/Hola, Ana:/.test(c.texto) && /11 de enero de 2027, 14,99 €/.test(c.texto) && /14,99 € cada mes/.test(c.texto) && /billing\.stripe\.com/.test(c.texto) && /Garantía de 14 días desde el primer cobro/.test(c.texto), 'texto: fecha, importe, renovación, portal y garantía');
const fetch0 = globalThis.fetch, llam = [];
globalThis.Netlify = { env: { get: k => ({ RESEND_KEY: 'r' })[k] } };
const ses = { id: 'cs_test_abc', status: 'complete', created: Math.floor(Date.now() / 1000) - 60, metadata: { tanda: F.TANDA, nivel: 'nut', pago: 'a' }, customer_details: { name: 'Ana', email: 'ana@ejemplo.com' } };
globalThis.fetch = async (u, o = {}) => { llam.push({ u, o }); if (u.includes('api.stripe.com')) return new Response(JSON.stringify(ses), { status: 200 }); return new Response('{"id":"x"}', { status: 200 }); };
let r = await (await F.confirmar('sk', 'cs_test_abc', Date.now(), false)).json();
ok(!r.ok && llam.length === 0, 'con las condiciones apagadas no manda nada');
r = await (await F.confirmar('sk', 'cs_test_abc', Date.now(), true)).json();
const env = llam.find(x => x.u.includes('resend'));
const cuerpo = env && JSON.parse(env.o.body);
ok(r.ok && cuerpo && cuerpo.to[0] === 'ana@ejemplo.com' && env.o.headers['Idempotency-Key'] === 'reserva-cs_test_abc', 'con las condiciones: correo a quien reserva, sin repetir (clave de idempotencia)');
{ const k = F.datosPago('nut', 'a', 'lista', Date.now(), true); ok(/Responsable: Pelayo Fernández Cidón/.test(k.get('custom_text[after_submit][message]') || '') && /privacidad\.html/.test(k.get('custom_text[after_submit][message]')), 'con las condiciones: línea de privacidad bajo el botón de pago'); ok(k.get('submit_type') === 'subscribe' && !F.datosPago('nut', 'a', 'lista', Date.now(), false).has('submit_type'), 'con las condiciones: botón de pago de Stripe (sin ellas, como hoy)'); }
ok(cuerpo && cuerpo.attachments[0].path.endsWith('/condiciones.pdf') && /199 € cada año/.test(cuerpo.text) && cuerpo.reply_to === 'pelayofbe@fuerzabasadaenevidencia.com', 'adjunta el PDF, importe anual y responde al correo público');
llam.length = 0; ses.status = 'open';
r = await (await F.confirmar('sk', 'cs_test_abc', Date.now(), true)).json();
ok(!r.ok && !llam.some(x => x.u.includes('resend')), 'un pago sin terminar no recibe correo');
llam.length = 0;
r = await (await F.confirmar('sk', 'cualquier-cosa', Date.now(), true)).json();
ok(!r.ok && llam.length === 0, 'un id raro no llega ni a Stripe');
globalThis.fetch = fetch0;
const g = lee('esencial-gracias.html');
ok(/confirmar=/.test(g) && /replaceState/.test(g), 'la página de gracias pide el correo y quita el id de la dirección');

console.log(mal ? `${mal} fallos` : 'todo correcto'); process.exit(mal ? 1 : 0);
