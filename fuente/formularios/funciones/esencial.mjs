// Reserva de plaza de FBE Esencial (24/11/2026). Desde el 11/12/2026 la llama esencial-reserva.html (pago en la propia web):
//   https://fbe-formularios.netlify.app/.netlify/functions/esencial?sesion=1&n=ent|nut&p=m|a   (JSON con el client_secret)
// La forma antigua (?n=..&p=.., que lleva a la página de pago de Stripe) sigue funcionando, pero ya no la enlaza la web.
// Cuenta las plazas de la ventana (lista de espera o vídeo) y, si queda sitio, abre el pago de Stripe.
//
// Opción B (decidida por Pelayo el 24/11/2026): al reservar se deja la tarjeta y no se cobra nada; el primer cobro es el
// lunes 11 de enero de 2027 y desde ahí se renueva solo (billing_cycle_anchor con proration_behavior none: Stripe no hace
// factura hasta ese día). El precio de fundador se mantiene al renovar. Ojo: Stripe solo acepta la fecha del primer cobro
// si cae dentro del primer periodo, así que las cuotas mensuales no se pueden reservar antes del 11 de diciembre.
//
// Necesita la variable de entorno STRIPE_KEY: una clave restringida de Stripe con «Checkout Sessions: escritura» y
// «Subscriptions: lectura». La pone Pelayo en Netlify; no va nunca en el código.
// Comprobación: ?comprobar=1 devuelve en JSON la ventana y las plazas ocupadas; antes de abrir las reservas, además abre
// un pago de prueba (anual) y lo cierra en el acto, para ver que la clave sirve.
// Las cuatro tarifas (precio de fundador) y el portal para darse de baja se crearon en Stripe el 24/11/2026.

const WEB = 'https://fuerzabasadaenevidencia.com/';
export const PRECIOS = {
  'ent-m': 'price_1UfNOsAf1PxT1FDlAoMslvo8',  // Entrenamiento, 14,99 € al mes
  'ent-a': 'price_1UfNOuAf1PxT1FDl5vZOLQrw',  // Entrenamiento, 149 € al año
  'nut-m': 'price_1UfNOwAf1PxT1FDlGq25pHX5',  // Entrenamiento y nutrición, 19,99 € al mes
  'nut-a': 'price_1UfNOxAf1PxT1FDleKe1AY3C',  // Entrenamiento y nutrición, 199 € al año
};
const NOMBRES = { ent: 'Entrenamiento', nut: 'Entrenamiento y nutrición' };
const IMPORTES = { 'ent-m': '14,99 €', 'ent-a': '149 €', 'nut-m': '19,99 €', 'nut-a': '199 €' };  // los mismos de PRECIOS
// CONDICIONES (8/12/2026): textos de la casilla y del botón con las condiciones de contratación (revisión de esa fecha, parte D).
// Se queda en false hasta que se publique condiciones.html con el OK de su gestor; entonces, true (y en Stripe, con su OK,
// la dirección de «condiciones» de la cuenta pasa de privacidad.html a condiciones.html).
export const CONDICIONES = true;   // condiciones publicadas el 11/12/2026
export const FECHAS = {
  // Reservas de la lista de espera: sin fecha desde el 10/12/2026 (estaba previsto el 15/12). Pelayo decidió abrirlas solo con las
  // condiciones de contratación publicadas; entonces, Date.parse('AAAA-MM-DDT00:00:00+01:00') aquí y ESEN_ABRE en esencial.py, juntas.
  abre: Date.parse('2026-12-11T00:00:00+01:00'),   // abiertas el 11/12/2026, a la vez que ESEN_ABRE de esencial.py
  video: Date.parse('2027-01-03T00:00:00+01:00'),   // desde el vídeo del domingo 3 de enero, las plazas del vídeo
  cierra: Date.parse('2027-01-11T00:00:00+01:00'),  // último momento: domingo 10 de enero a las 23:59
  ancla: Date.parse('2027-01-11T09:00:00+01:00'),   // primer cobro: lunes 11 de enero (a las 9, para que sea día 11 en toda la UE)
};
export const PLAZAS = { lista: 20, video: 20 };
export const TANDA = 'fundador-2027-01';
const MUERTAS = ['canceled', 'incomplete_expired'];

export function ventana(ahora) {
  if (ahora < FECHAS.abre) return 'pronto';
  if (ahora >= FECHAS.cierra) return 'cerrado';
  return ahora < FECHAS.video ? 'lista' : 'video';
}

async function stripe(clave, metodo, ruta, cuerpo, version) {
  const r = await fetch('https://api.stripe.com' + ruta, {
    method: metodo,
    headers: { Authorization: `Bearer ${clave}`, ...(cuerpo ? { 'Content-Type': 'application/x-www-form-urlencoded' } : {}), ...(version ? { 'Stripe-Version': version } : {}) },
    body: cuerpo ? cuerpo.toString() : undefined,
  });
  const datos = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`Stripe ${r.status} en ${ruta.split('?')[0]}: ${(datos.error && datos.error.message) || ''}`);
  return datos;
}

// Plazas de una ventana: suscripciones vivas de la tanda («vivas») y pagos abiertos sin terminar («abiertos», caducan a
// los 31 minutos). La búsqueda de Stripe tarda hasta un minuto en ver una suscripción nueva: por eso se suman también las
// de los pagos terminados en las dos últimas horas, sin contar dos veces la misma.
export async function ocupadas(clave, v, ahora) {
  const vivas = new Set(), muertas = new Set();
  let pagina = null;
  do {
    const q = new URLSearchParams({ query: `metadata['tanda']:'${TANDA}' AND metadata['ventana']:'${v}'`, limit: '100' });
    if (pagina) q.set('page', pagina);
    const r = await stripe(clave, 'GET', '/v1/subscriptions/search?' + q);
    // Quien se da de baja antes del primer cobro deja su plaza libre: el portal no borra la suscripción en el acto, le pone fecha de fin
    for (const s of r.data || []) (MUERTAS.includes(s.status) || s.cancel_at_period_end || s.cancel_at ? muertas : vivas).add(s.id);
    pagina = r.has_more ? r.next_page : null;
  } while (pagina);
  let abiertos = 0;
  for (const estado of ['complete', 'open']) {
    const q = new URLSearchParams({ status: estado, 'created[gte]': String(Math.floor(ahora / 1000) - 7200), limit: '100' });
    const r = await stripe(clave, 'GET', '/v1/checkout/sessions?' + q);
    for (const x of r.data || []) {
      if (!x.metadata || x.metadata.tanda !== TANDA || x.metadata.ventana !== v) continue;
      if (estado === 'open') abiertos++;
      else if (x.subscription && !muertas.has(x.subscription)) vivas.add(x.subscription);
    }
  }
  return { vivas: vivas.size, abiertos };
}

// Con plaza: null. Sin plaza: el aviso que enseña la página. «lleno-lista»: llena la lista de espera (el 3/1 se abren las
// del vídeo); «lleno»: llenas las del vídeo; «casi»: solo faltan pagos a medias, que pueden dejar la plaza libre.
// Los pagos a medias solo cuentan en las ULTIMAS plazas (25/12/2026, simulacro del lanzamiento): el pago se abre al cargar
// esencial-reserva.html, así que veinte curiosos en media hora habrían dejado la página en «no quedan plazas» sin ninguna reserva.
export const ULTIMAS = 5;
export function sinPlaza(o, v) {
  const libres = PLAZAS[v] - o.vivas;
  if (libres <= 0) return v === 'lista' ? 'lleno-lista' : 'lleno';
  return libres <= ULTIMAS && o.abiertos >= libres ? 'casi' : null;
}

export function datosPago(n, p, v, ahora, cond = CONDICIONES) {
  const meta = { programa: 'esencial', tanda: TANDA, ventana: v, nivel: n, pago: p };
  const c = new URLSearchParams({
    mode: 'subscription',
    'line_items[0][price]': PRECIOS[`${n}-${p}`],
    'line_items[0][quantity]': '1',
    'subscription_data[billing_cycle_anchor]': String(Math.floor(FECHAS.ancla / 1000)),
    'subscription_data[proration_behavior]': 'none',
    'subscription_data[description]': `FBE Esencial · ${NOMBRES[n]} · precio de fundador`,
    payment_method_collection: 'always',
    'payment_method_types[0]': 'card',
    locale: 'es',
    success_url: WEB + 'esencial-gracias.html' + (cond ? '?s={CHECKOUT_SESSION_ID}' : ''),
    cancel_url: WEB + 'esencial.html#precios',
    expires_at: String(Math.floor(ahora / 1000) + 31 * 60),  // Stripe pide al menos 30 minutos
    'consent_collection[terms_of_service]': 'required',
    'custom_text[terms_of_service_acceptance][message]': 'Acepto la [política de privacidad](https://fuerzabasadaenevidencia.com/privacidad.html) y que el lunes 11 de enero de 2027 se cobre la primera cuota, que se renovará sola hasta que me dé de baja.',
    'custom_text[submit][message]': 'Hoy no se cobra nada. El primer cobro es el lunes 11 de enero de 2027, el día que empezamos todos. Puedes darte de baja cuando quieras.',
  });
  if (cond) {
    const imp = IMPORTES[`${n}-${p}`], cada = p === 'm' ? 'mes' : 'año';
    // Revisión del 8/12: el botón final tiene que decir que el pedido obliga a pagar; Stripe solo deja palabras fijas y
    // la de pago es la más clara (Pelayo eligió esta opción el 8/12/2026; su gestor confirma la palabra al verla).
    // Ojo (11/12/2026): en modo suscripción Stripe rechaza 'pay' («You can not pass submit_type: 'pay' in subscription
    // mode»), y con él fallaría toda reserva; 'subscribe' sí lo admite (probado en real ese día con una sesión de prueba).
    c.set('submit_type', 'subscribe');
    c.set('custom_text[terms_of_service_acceptance][message]', `He leído y acepto las [condiciones de contratación](${WEB}condiciones.html). Entiendo que hoy no pago nada, que el lunes 11 de enero de 2027 se me cobrarán ${imp} y que la suscripción se renovará sola cada ${cada} hasta que me dé de baja.${p === 'a' ? ' En el plan anual, si me doy de baja no se devuelven los meses que quedan.' : ''}`);
    c.set('custom_text[submit][message]', `Hoy no pagas nada. El lunes 11 de enero de 2027 te cobraremos ${imp} y después ${imp} cada ${cada} hasta que te des de baja. Puedes cancelar sin coste antes del primer cobro.`);
    // Revisión del 8/12: al quitar la casilla de privacidad, la información básica tiene que seguir a la vista (art. 13 RGPD, art. 11 LOPDGDD)
    c.set('custom_text[after_submit][message]', `Responsable: Pelayo Fernández Cidón. Uso tus datos para gestionar tu reserva y tu suscripción y para enviarte los correos del servicio. Más información y tus derechos en la [política de privacidad](${WEB}privacidad.html).`);
  }
  for (const [k, val] of Object.entries(meta)) { c.set(`subscription_data[metadata][${k}]`, val); c.set(`metadata[${k}]`, val); }
  return c;
}

// Pago en la propia web (11/12/2026). La revisión de las condiciones pidió que el botón final diga que el pedido obliga a pagar
// (art. 98.2 TRLGDCU; para el TJUE solo cuenta lo que pone el propio botón) y la página de Stripe en suscripciones solo deja
// «Suscribirse». Con los Elements de Stripe (Checkout Sessions con ui_mode 'elements') el formulario de la tarjeta es de Stripe,
// pero el botón, la casilla de las condiciones y el texto de debajo los pone esencial-reserva.html, que llama aquí con ?sesion=1
// y recibe el client_secret. La tarjeta va directa a Stripe; esta función no la ve. Probado en real el 11/12/2026: Stripe crea la
// sesión de suscripción en ese modo con estos datos (versión de la API fijada a 2026-03-25.dahlia, la que trae 'elements').
// PRUEBA_WEB: con ?prueba=1 abre una sesión aunque las reservas no estén abiertas, para ver el formulario; lleva tanda 'prueba-web'
// (no cuenta como plaza ni manda correo). Apagarlo (false) en cuanto Pelayo haya visto el formulario.
export const PRUEBA_WEB = false;   // apagado el 11/12/2026, tras la reserva de prueba de Pelayo (hecha y cancelada)
export const API_ELEMENTS = '2026-03-25.dahlia';
export function datosPagoWeb(n, p, v, ahora, modo = 'elements') {
  const tanda = v === 'prueba' ? 'prueba-web' : TANDA;
  const meta = { programa: 'esencial', tanda, ventana: v, nivel: n, pago: p, alta: 'web' };
  const c = new URLSearchParams({
    mode: 'subscription', ui_mode: modo,
    'line_items[0][price]': PRECIOS[`${n}-${p}`],
    'line_items[0][quantity]': '1',
    'subscription_data[billing_cycle_anchor]': String(Math.floor(FECHAS.ancla / 1000)),
    'subscription_data[proration_behavior]': 'none',
    'subscription_data[description]': `FBE Esencial · ${NOMBRES[n]} · precio de fundador`,
    payment_method_collection: 'always',
    // Solo tarjeta (con Apple Pay y Google Pay), que es lo que dicen la página y las condiciones; sin esto, Stripe ofrece también
    // Klarna y Amazon Pay, y el recuadro de Link pide otra vez el correo (25/12/2026)
    'payment_method_types[0]': 'card',
    'wallet_options[link][display]': 'never',
    locale: 'es',
    return_url: WEB + 'esencial-gracias.html?s={CHECKOUT_SESSION_ID}',
    expires_at: String(Math.floor(ahora / 1000) + 31 * 60),
  });
  for (const [k, val] of Object.entries(meta)) { c.set(`subscription_data[metadata][${k}]`, val); c.set(`metadata[${k}]`, val); }
  return c;
}
const jsonWeb = (o) => new Response(JSON.stringify(o), { headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', 'Access-Control-Allow-Origin': WEB.replace(/\/$/, '') } });
export async function sesionWeb(clave, n, p, v, ahora, prueba) {
  if (!PRECIOS[`${n}-${p}`]) return jsonWeb({ ok: false, estado: 'error' });
  if (!prueba && (v === 'pronto' || v === 'cerrado')) return jsonWeb({ ok: false, estado: v });
  if (!clave) { console.error('Falta la variable STRIPE_KEY'); return jsonWeb({ ok: false, estado: 'error' }); }
  try {
    if (!prueba) { const falta = sinPlaza(await ocupadas(clave, v, ahora), v); if (falta) return jsonWeb({ ok: false, estado: falta }); }
    const vv = prueba ? 'prueba' : v;
    let s;
    try { s = await stripe(clave, 'POST', '/v1/checkout/sessions', datosPagoWeb(n, p, vv, ahora), API_ELEMENTS); }
    catch (e) {   // por si la cuenta no acepta esa versión: el nombre antiguo del mismo modo
      if (!/ui_mode|version/i.test(e.message)) throw e;
      s = await stripe(clave, 'POST', '/v1/checkout/sessions', datosPagoWeb(n, p, vv, ahora, 'custom'));
    }
    return jsonWeb({ ok: true, cs: s.client_secret, modo: s.ui_mode, prueba: !!prueba });
  } catch (e) {
    console.error('No se pudo abrir el pago en la web:', e.message);
    return jsonWeb({ ok: false, estado: 'error' });
  }
}

// Correo de confirmación de la reserva (8/12/2026; condiciones, parte D y E: confirmación en soporte duradero, art. 98.7
// TRLGDCU). Solo con CONDICIONES = true. Stripe vuelve a esencial-gracias.html?s=<id de la sesión>; la página llama a
// ?confirmar=<id>; aquí se lee la sesión en Stripe (tiene que estar terminada, ser de la tanda y de los dos últimos días)
// y se manda con Resend (RESEND_KEY, la misma de Pedir plaza), con las condiciones en PDF. Resend no repite el envío con la
// misma clave de idempotencia (24 h), así que recargar la página no manda dos correos.
const PORTAL = 'https://billing.stripe.com/p/login/9B6bJ0ccQ4exeMxcsKbV601';
const esc = (t) => String(t || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// El código lo manda la app (función stripe-esencial de fbe-equipo) en cuanto Stripe avisa de la reserva; este es su asunto
export const ASUNTO_CODIGO = 'Tu plaza en FBE Esencial: tu código para entrar';
export function correoReserva(s) {
  const m = s.metadata || {}, k = `${m.nivel}-${m.pago}`, imp = IMPORTES[k], cada = m.pago === 'm' ? 'mes' : 'año';
  let nom = ((s.customer_details && s.customer_details.name) || '').trim().split(/\s+/)[0];
  if (nom.length > 1 && nom === nom.toUpperCase()) nom = nom[0] + nom.slice(1).toLowerCase();   // como va en la tarjeta: «PELAYO»
  const lineas = [
    `Tu reserva de FBE Esencial (${NOMBRES[m.nivel]}, pago ${m.pago === 'm' ? 'mensual' : 'anual'}) está hecha. Hoy no se te ha cobrado nada.`,
    `Primer cobro: lunes 11 de enero de 2027, ${imp}. Después, ${imp} cada ${cada}, con el precio de fundador, hasta que te des de baja.`,
    `Puedes cancelar sin ningún coste antes del primer cobro desde el portal de clientes: ${PORTAL}`,
    'Garantía de 14 días desde el primer cobro: si en esos días decides que no es para ti, te devuelvo el primer cobro entero.',
    `Tu código para entrar en la app va en otro correo, con el asunto «${ASUNTO_CODIGO}». Si no lo ves en unos minutos, mira en el correo no deseado; si tampoco está, contesta a este correo.`,
    'Te adjunto las condiciones de contratación en PDF. También están en ' + WEB + 'condiciones.html',
  ];
  const texto = `Hola${nom ? ', ' + nom : ''}:\n\n${lineas.join('\n\n')}\n\nPelayo Fernández Cidón\nMédico internista · Fuerza Basada en Evidencia\n${WEB}\n`;
  const p = (t) => `<p style="margin:0 0 14px">${t}</p>`;
  const html = `<div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.55;color:#151423;max-width:560px">`
    + p(`Hola${nom ? ', ' + esc(nom) : ''}:`) + p(esc(lineas[0]))
    + `<ul style="margin:0 0 14px;padding-left:20px"><li style="margin-bottom:6px"><b>Primer cobro:</b> lunes 11 de enero de 2027, ${imp}.</li><li style="margin-bottom:6px"><b>Después:</b> ${imp} cada ${cada}, con el precio de fundador, hasta que te des de baja.</li><li style="margin-bottom:6px"><b>Cancelar sin coste</b> antes del primer cobro: desde el <a href="${PORTAL}" style="color:#593ede">portal de clientes</a>.</li><li><b>Garantía de 14 días</b> desde el primer cobro: si no es para ti, te devuelvo el primer cobro entero.</li></ul>`
    + p(esc(lineas[4])) + p(`Te adjunto las <a href="${WEB}condiciones.html" style="color:#593ede">condiciones de contratación</a> en PDF.`)
    + `<p style="margin:22px 0 0"><b>Pelayo Fernández Cidón</b><br>Médico internista · Fuerza Basada en Evidencia<br><a href="${WEB}" style="color:#593ede">fuerzabasadaenevidencia.com</a></p></div>`;
  return { asunto: 'Tu plaza en FBE Esencial está reservada', texto, html };
}
export async function confirmar(clave, id, ahora, cond = CONDICIONES) {
  if (!cond || !/^cs_(test|live)_[A-Za-z0-9]+$/.test(id || '')) return json({ ok: false });
  const rk = Netlify.env.get('RESEND_KEY');
  if (!clave || !rk) { console.error('Falta STRIPE_KEY o RESEND_KEY para el correo de la reserva'); return json({ ok: false }); }
  try {
    const s = await stripe(clave, 'GET', `/v1/checkout/sessions/${id}`);
    const correo = s.customer_details && s.customer_details.email;
    if (s.status !== 'complete' || !s.metadata || s.metadata.tanda !== TANDA || s.created * 1000 < ahora - 2 * 864e5 || !correo) return json({ ok: false });
    const c = correoReserva(s);
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${rk}`, 'Content-Type': 'application/json', 'Idempotency-Key': `reserva-${id}` },
      body: JSON.stringify({ from: Netlify.env.get('RESEND_DE') || 'Pelayo · FBE <pelayofbe@fuerzabasadaenevidencia.com>', to: [correo], reply_to: 'pelayofbe@fuerzabasadaenevidencia.com',
        subject: c.asunto, text: c.texto, html: c.html, attachments: [{ filename: 'condiciones-de-contratacion-FBE.pdf', path: WEB + 'condiciones.pdf' }] }),
      signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) { console.error('Resend respondio', r.status, (await r.text()).slice(0, 300)); return json({ ok: false }); }
    return json({ ok: true });
  } catch (e) {
    console.error('No se pudo mandar el correo de la reserva:', e.message);
    return json({ ok: false });
  }
}

const json = (o) => new Response(JSON.stringify(o), { headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });

async function comprobar(clave, v, ahora) {
  if (!clave) return json({ ok: false, ventana: v, fallo: 'Falta la variable STRIPE_KEY en Netlify' });
  try {
    const r = { ok: true, ventana: v };
    if (v === 'pronto') {
      const s = await stripe(clave, 'POST', '/v1/checkout/sessions', datosPago('ent', 'a', 'prueba', ahora));
      await stripe(clave, 'POST', `/v1/checkout/sessions/${s.id}/expire`);
      r.pago_de_prueba = { abierto_y_cerrado: true, cobro_hoy: s.amount_total, estado: s.payment_status };
    }
    r.ocupadas = { lista: await ocupadas(clave, 'lista', ahora), video: await ocupadas(clave, 'video', ahora) };
    r.plazas = PLAZAS;
    return json(r);
  } catch (e) {
    return json({ ok: false, ventana: v, fallo: e.message });
  }
}

export default async (req) => {
  const u = new URL(req.url), ahora = Date.now(), v = ventana(ahora);
  const clave = Netlify.env.get('STRIPE_KEY');
  if (u.searchParams.has('comprobar')) return comprobar(clave, v, ahora);
  if (u.searchParams.has('confirmar')) return confirmar(clave, u.searchParams.get('confirmar'), ahora);
  if (u.searchParams.has('sesion')) return sesionWeb(clave, u.searchParams.get('n'), u.searchParams.get('p'), v, ahora, PRUEBA_WEB && u.searchParams.get('prueba') === '1');
  const ir = (estado) => new Response(null, { status: 303, headers: { Location: `${WEB}esencial.html?esencial=${estado}#precios` } });
  const n = u.searchParams.get('n'), p = u.searchParams.get('p');
  if (!PRECIOS[`${n}-${p}`]) return ir('error');
  if (v === 'pronto' || v === 'cerrado') return ir(v);
  if (!clave) { console.error('Falta la variable STRIPE_KEY'); return ir('error'); }
  try {
    const falta = sinPlaza(await ocupadas(clave, v, ahora), v);
    if (falta) return ir(falta);
    const s = await stripe(clave, 'POST', '/v1/checkout/sessions', datosPago(n, p, v, ahora));
    return new Response(null, { status: 303, headers: { Location: s.url } });
  } catch (e) {
    console.error('No se pudo abrir el pago:', e.message);
    return ir('error');
  }
};
