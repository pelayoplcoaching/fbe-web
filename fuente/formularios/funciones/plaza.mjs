// Recibe el formulario «Pedir plaza» de la web (pedir-plaza.html) y crea una fila en la base de Notion
// «Leads – Nuevos contactos», con las mismas columnas que rellenaba NoteForms.
// Direccion: https://fbe-formularios.netlify.app/.netlify/functions/plaza
// Necesita la variable de entorno NOTION_TOKEN (clave de la integracion interna de Notion «Web FBE»,
// con acceso a esa base). La clave la pone Pelayo en Netlify; no va nunca en el codigo.
//
// El formulario se envia como un formulario normal (sin depender de JavaScript): esta funcion responde
// con una redireccion a la pagina de gracias o, si algo falla, de vuelta al formulario con ?error=1 o 2.

const BASE_NOTION = 'a5c4e10c-7a3f-4155-9384-ab91a3a0b12a'; // Leads – Nuevos contactos

// Webs desde las que se acepta el formulario, y a donde se vuelve despues
const WEBS = {
  'https://pelayoplcoaching.github.io': 'https://pelayoplcoaching.github.io/fbe-web/',
  'https://fuerzabasadaenevidencia.com': 'https://fuerzabasadaenevidencia.com/',
  'https://www.fuerzabasadaenevidencia.com': 'https://fuerzabasadaenevidencia.com/',
};

// Opciones exactas de las columnas de Notion
const OBJETIVOS = ['Hipertrofia', 'Fuerza', 'Pérdida de grasa corporal', 'Recomposición Corporal', 'Salud general', 'Prevención de lesiones/Rehabilitación'];
const CONOCIDO = ['Instagram', 'Referido', 'YouTube', 'Web', 'Otro'];  // en la web, «Referido» se muestra como «Recomendación»
const COL_NOTA = 'Muchas gracias por llegar hasta el final! Algo que añadir o algo más que tenga que saber?';
const NUEVO = '🆕 Nuevo (formulario enviado)';

const linea = (v, n) => String(v ?? '').replace(/\s+/g, ' ').trim().slice(0, n);

// Correo de confirmacion a quien pide plaza (analisis del 8/12/2026, con el OK de Pelayo). Solo se manda si en Netlify
// existe la variable RESEND_KEY (una clave de Resend con permiso de envio; la pone Pelayo, nunca va en el codigo).
// Remitente: RESEND_DE (por defecto, el correo publico de la web) en un dominio verificado en Resend. Si falla, el
// formulario sigue igual: la fila de Notion ya esta creada y se vuelve a la pagina de gracias.
const WEB_FBE = 'https://fuerzabasadaenevidencia.com/';
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
export function correoConfirmacion(f) {
  const nombre = f.nombre.split(' ')[0] || f.nombre;
  const asunto = 'He recibido tu solicitud · Fuerza Basada en Evidencia';
  const texto = [
    `Hola, ${nombre}:`, '',
    'Gracias por contarme tu caso: tu solicitud ha llegado bien.', '',
    'Cómo sigue:',
    '1. Leo lo que me has contado. Te respondo yo.',
    '2. Antes de empezar hacemos una videollamada gratuita de 20 minutos.', '',
    'Trabajo con un grupo pequeño: si ahora no hay plaza, entras en la lista de espera.', '',
    `Mientras tanto, puedes ver los programas: ${WEB_FBE}programas.html`, '',
    'Pelayo Fernández Cidón',
    'Médico internista · Fuerza Basada en Evidencia',
    WEB_FBE, '',
    'Si no has rellenado tú el formulario, ignora este correo.',
  ].join('\n');
  // Imagen de cabecera (tanda 1 de imágenes, 11/12/2026, con el visto bueno de Pelayo): correo/cabeceras/plaza.jpg, alojada en la web.
  const html = `<div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.55;color:#1d1b2e;max-width:560px">
<p style="margin:0 0 1.2em"><img src="${WEB_FBE}correo/cabeceras/plaza.jpg" width="560" height="280" alt="" style="display:block;width:100%;max-width:560px;height:auto;border:0;border-radius:14px"></p>
<p>Hola, ${esc(nombre)}:</p>
<p>Gracias por contarme tu caso: tu solicitud ha llegado bien.</p>
<p style="margin-bottom:.3em"><b>Cómo sigue</b></p>
<ol style="margin-top:0;padding-left:1.3em"><li>Leo lo que me has contado. Te respondo yo.</li><li>Antes de empezar hacemos una videollamada gratuita de 20 minutos.</li></ol>
<p>Trabajo con un grupo pequeño: si ahora no hay plaza, entras en la lista de espera.</p>
<p>Mientras tanto, puedes ver <a href="${WEB_FBE}programas.html" style="color:#593EDE">los programas</a>.</p>
<p style="margin-top:1.6em"><b>Pelayo Fernández Cidón</b><br>Médico internista · Fuerza Basada en Evidencia<br><a href="${WEB_FBE}" style="color:#593EDE">fuerzabasadaenevidencia.com</a></p>
<p style="font-size:13px;color:#6b6880;margin-top:2em">Si no has rellenado tú el formulario, ignora este correo.</p></div>`;
  return { asunto, texto, html };
}
async function mandaConfirmacion(f) {
  const clave = Netlify.env.get('RESEND_KEY');
  if (!clave) return 'sin clave';
  const de = Netlify.env.get('RESEND_DE') || 'Pelayo · FBE <pelayofbe@fuerzabasadaenevidencia.com>';
  const c = correoConfirmacion(f);
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST', signal: AbortSignal.timeout(5000),
    headers: { Authorization: `Bearer ${clave}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: de, to: [f.correo], reply_to: 'pelayofbe@fuerzabasadaenevidencia.com', subject: c.asunto, text: c.texto, html: c.html }),
  });
  if (!r.ok) { console.error('Resend respondio', r.status, (await r.text()).slice(0, 300)); return 'fallo'; }
  return 'enviado';
}

export function webDeVuelta(req) {
  const origen = req.headers.get('origin') || '';
  if (WEBS[origen]) return WEBS[origen];
  const ref = req.headers.get('referer') || '';
  for (const o of Object.keys(WEBS)) if (ref.startsWith(o + '/')) return WEBS[o];
  return null;
}

export function leeFormulario(datos) {
  const nombre = linea(datos.get('nombre'), 200);
  const correo = linea(datos.get('correo'), 200).toLowerCase();
  const telefono = linea(datos.get('telefono'), 40);
  const objetivos = [...new Set(datos.getAll('objetivos').map(String))].filter((o) => OBJETIVOS.includes(o));
  const c = String(datos.get('conocido') ?? '');
  const conocido = CONOCIDO.includes(c) ? c : null;
  const nota = String(datos.get('nota') ?? '').trim().slice(0, 1900);
  const okCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(correo);
  const okTel = /^[+()\d\s.\-]+$/.test(telefono) && telefono.replace(/\D/g, '').length >= 6;
  const okPriv = datos.get('privacidad') === 'si';
  return { ok: Boolean(nombre && okCorreo && okTel && okPriv), nombre, correo, telefono, objetivos, conocido, nota };
}

export function propiedades(f) {
  const p = {
    'Nombre y apellidos': { title: [{ text: { content: f.nombre } }] },
    'Correo electrónico': { email: f.correo },
    'Teléfono de contacto': { phone_number: f.telefono },
    'Objetivos:': { multi_select: f.objetivos.map((name) => ({ name })) },
    'Estado del Lead': { select: { name: NUEVO } },
  };
  if (f.conocido) p['¿Cómo me has conocido?'] = { select: { name: f.conocido } };
  if (f.nota) p[COL_NOTA] = { rich_text: [{ text: { content: f.nota } }] };
  return p;
}

export default async (req) => {
  if (req.method !== 'POST') return new Response('Este formulario solo acepta envíos.', { status: 405 });
  const web = webDeVuelta(req);
  if (!web) return new Response('Origen no permitido.', { status: 403 });
  const ir = (pag) => new Response(null, { status: 303, headers: { Location: web + pag } });

  let datos;
  try { datos = await req.formData(); } catch { return ir('pedir-plaza.html?error=1'); }

  // Trampas para robots: campo invisible relleno, o envio en menos de 3 segundos desde que se abrio la pagina
  if (linea(datos.get('web'), 200)) return ir('gracias-plaza.html');
  const t0 = Number(datos.get('t0')) || 0;
  if (t0 && Date.now() - t0 < 3000) return ir('gracias-plaza.html');

  const f = leeFormulario(datos);
  if (!f.ok) return ir('pedir-plaza.html?error=1');

  const clave = Netlify.env.get('NOTION_TOKEN');
  if (!clave) { console.error('Falta la variable NOTION_TOKEN'); return ir('pedir-plaza.html?error=2'); }

  try {
    let r = await fetch('https://api.notion.com/v1/pages', {
      method: 'POST',
      headers: { Authorization: `Bearer ${clave}`, 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json' },
      body: JSON.stringify({ parent: { database_id: BASE_NOTION }, properties: propiedades(f) }),
    });
    if (!r.ok && r.status === 400 && f.conocido) {
      // Si Notion no acepta la opcion de «¿Cómo me has conocido?» (por ejemplo, una nueva como YouTube), se guarda igual: va a la nota
      console.error('Notion respondio 400 con la opcion', f.conocido, (await r.text()).slice(0, 300));
      const g = { ...f, conocido: null, nota: `${f.nota ? f.nota + '\n\n' : ''}Cómo me conoció: ${f.conocido}`.slice(0, 1990) };
      r = await fetch('https://api.notion.com/v1/pages', {
        method: 'POST',
        headers: { Authorization: `Bearer ${clave}`, 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json' },
        body: JSON.stringify({ parent: { database_id: BASE_NOTION }, properties: propiedades(g) }),
      });
    }
    if (!r.ok) { console.error('Notion respondio', r.status, (await r.text()).slice(0, 500)); return ir('pedir-plaza.html?error=2'); }
  } catch (e) {
    console.error('No se pudo hablar con Notion', e);
    return ir('pedir-plaza.html?error=2');
  }
  try { await mandaConfirmacion(f); } catch (e) { console.error('No se pudo mandar la confirmacion', e); }
  return ir('gracias-plaza.html');
};
