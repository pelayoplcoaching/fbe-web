// «La gran prueba de la silla»: lo unico que se guarda de cada persona son cuatro datos (tramo de edad, sexo, provincia y segundos), el mes y si conto la camara.
// Ni nombre, ni correo, ni IP, ni identificador del movil: una respuesta no se puede unir a otra ni a nadie. Aqui no se escribe nada en el registro.
export const ORIGEN = 'https://fuerzabasadaenevidencia.com';
export const ABRE = '2027-01-11';  // antes de esta fecha, lo que llega va al almacen de pruebas
export const EDADES = 7, PROVINCIAS = 52, MIN_GRUPO = 30;  // la mediana de un grupo no se ensena con menos de 30 respuestas
const HOY = d => d.toISOString().slice(0, 10), num = v => typeof v === 'number' && Number.isFinite(v);
/** Devuelve la respuesta limpia, o null si algo no cuadra. Todo lo que no este en la lista se tira. */
export function limpia(b, ahora = new Date()) {
  if (!b || typeof b !== 'object' || Array.isArray(b)) return null;
  const { e, x, p, s, c, a } = b;
  if (!Number.isInteger(e) || e < 0 || e >= EDADES) return null;
  if (!['m', 'h', ''].includes(x)) return null;
  if (!Number.isInteger(p) || p < 0 || p > PROVINCIAS) return null;   // 0: no lo dice o vive fuera
  if (!num(s) || s < 3 || s > 90) return null;                        // el record de cinco levantadas anda cerca de 3 s
  const r = { m: HOY(ahora).slice(0, 7), e, x, p, s: Math.round(s * 10) / 10, c: c ? 1 : 0 };
  if (a && num(a.s) && a.s >= 3 && a.s <= 90 && Number.isInteger(a.d) && a.d >= 21 && a.d <= 400) r.a = { s: Math.round(a.s * 10) / 10, d: a.d };  // la segunda vez: su tiempo de antes y cuantos dias han pasado
  return r;
}
export const vacia = () => ({ v: 1, n: 0, p: Array(PROVINCIAS + 1).fill(0), g: {}, a: { n: 0, mejor: 0 } });
/** Suma una respuesta al recuento. Los tiempos van en cajas de medio segundo: basta para la mediana y no guarda valores sueltos. */
export function suma(t, r) {
  const o = structuredClone(t || vacia()); o.n++; o.p[r.p]++;
  if (r.x) { const k = r.e + r.x, g = (o.g[k] ||= { n: 0, h: {} }), b = Math.floor(r.s * 2); g.n++; g.h[b] = (g.h[b] || 0) + 1; }
  if (r.a) { o.a.n++; if (r.s < r.a.s) o.a.mejor++; }
  return o;
}
export function mediana(g) { let k = 0; const m = g.n / 2; for (const b of Object.keys(g.h).map(Number).sort((x, y) => x - y)) { if (k + g.h[b] >= m) return Math.round((b + (m - k) / g.h[b]) * 5) / 10; k += g.h[b]; } return null; }
/** Lo que ve todo el mundo: cuantas hay, cuantas por provincia y la mediana de cada grupo con bastantes respuestas. */
export function publica(t) {
  const o = t || vacia(), g = {}; for (const [k, v] of Object.entries(o.g)) if (v.n >= MIN_GRUPO) g[k] = { n: v.n, m: mediana(v) };
  return { n: o.n, p: o.p, g, ...(o.a.n >= MIN_GRUPO ? { a: o.a } : {}) };
}
const cab = { 'access-control-allow-origin': ORIGEN, vary: 'Origin', 'x-content-type-options': 'nosniff' };
const di = (c, st, mas = {}) => new Response(c === null ? null : JSON.stringify(c), { status: st, headers: { ...cab, 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...mas } });
/** El recuento se cambia solo si nadie lo ha tocado entre medias (etag); si no, se vuelve a leer. */
export async function apunta(alm, r) {
  for (let k = 0; k < 6; k++) {
    const a = await alm.getWithMetadata('suma', { type: 'json' }), t = suma(a?.data, r);
    const q = await alm.setJSON('suma', t, a ? { onlyIfMatch: a.etag } : { onlyIfNew: true }); if (q?.modified !== false) return t;
    await new Promise(z => setTimeout(z, 25 + Math.random() * 90 * (k + 1)));
  }
  return null;  // la respuesta suelta ya esta guardada: el recuento se rehace con recuenta()
}
export async function recuenta(alm) { let t = vacia(); const { blobs } = await alm.list({ prefix: 'r/' }); for (const b of blobs) { const r = await alm.get(b.key, { type: 'json' }); if (r) t = suma(t, r); } await alm.setJSON('suma', t); return t; }
/** almacen(nombre) devuelve un almacen de Netlify Blobs (o el de mentira de las pruebas). */
export function crea(almacen, reloj = () => new Date()) {
  return async function (req) {
    const ahora = reloj(), alm = almacen(HOY(ahora) < ABRE ? 'gran-silla-pruebas' : 'gran-silla');
    if (req.method === 'OPTIONS') return di(null, 204, { 'access-control-allow-methods': 'GET, POST', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '86400' });
    if (req.method === 'GET') return di(publica(await alm.get('suma', { type: 'json' })), 200, { 'cache-control': 'public, max-age=60', 'netlify-cdn-cache-control': 'public, max-age=60, stale-while-revalidate=300' });
    if (req.method !== 'POST') return di({ mal: 'metodo' }, 405);
    if (req.headers.get('origin') !== ORIGEN) return di({ mal: 'origen' }, 403);
    const tx = await req.text(); if (tx.length > 400) return di({ mal: 'largo' }, 413);
    let b; try { b = JSON.parse(tx); } catch { return di({ mal: 'formato' }, 400); }
    if (b?.web) return di({ ok: 1, n: 0 }, 200);  // casilla trampa: solo la rellena un robot
    const r = limpia(b, ahora); if (!r) return di({ mal: 'dato' }, 422);
    await alm.setJSON(`r/${r.m}/${crypto.randomUUID()}`, r); const t = await apunta(alm, r);
    return di({ ok: 1, ...publica(t || await alm.get('suma', { type: 'json' })) }, 200);
  };
}
