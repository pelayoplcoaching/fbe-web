// Las cuentas de «Recomienda FBE Esencial»: a quien le toca un mes gratis y cuanto se le debe a cada entrenador. No toca nada: solo dice lo que sale.
// Las reglas son las de recomienda.html (decididas por Pelayo el 25/12/2026). Importes en centimos y fechas en segundos, como en Stripe.
//   suscripciones: [{ id, customer, created, status, ended_at, metadata: { de, mes_dado } }]   mes_dado: «2027-05-02» cuando ya se le dio el mes a quien la trajo
//   facturas:      [{ id, subscription, amount_paid, pagada, devuelto }]                       solo las pagadas
//   clientes:      [{ id, email, metadata: { codigo, codigo_tipo: 'entrenador' | 'suscriptor', pagado_hasta: '2027-T2' } }]
import { vale } from './codigo.mjs';
export const REGLAS = { iva: 1.21, comision: 0.20, meses: 12, tope: 12, minimo: 3000, garantia: 14 };
const DIA = 86400, VIVAS = ['active', 'trialing', 'past_due'];
const fecha = (s) => new Date(s * 1000).toLocaleDateString('en-CA', { timeZone: 'Europe/Madrid' });
const trimestre = (s) => { const [a, m] = fecha(s).split('-'); return `${a}-T${Math.ceil(+m / 3)}`; };
const correo = (t) => String(t || '').trim().toLowerCase();
function masMeses(s, n) { const d = new Date(s * 1000), q = d.getUTCDate(); d.setUTCDate(1); d.setUTCMonth(d.getUTCMonth() + n); d.setUTCDate(Math.min(q, new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate())); return d / 1000; }
export function cuentas({ suscripciones, facturas, clientes, ahora }, R = REGLAS) {
  const cli = new Map(clientes.map((c) => [c.id, c])), dueno = new Map(), meses = [], avisos = [], ent = new Map();
  for (const c of clientes) { const k = vale(c.metadata && c.metadata.codigo); if (!k) continue; if (dueno.has(k)) avisos.push(`El código ${k} lo tienen dos personas.`); else dueno.set(k, c); }
  const mia = (a, b) => a === b || (correo(cli.get(a)?.email) && correo(cli.get(a)?.email) === correo(cli.get(b)?.email));
  const orden = [...suscripciones].sort((a, b) => a.created - b.created), dados = new Map();
  for (const s of orden) if (s.metadata?.mes_dado) { const d = dueno.get(vale(s.metadata.de)); if (d) { const k = d.id + s.metadata.mes_dado.slice(0, 4); dados.set(k, (dados.get(k) || 0) + 1); } }
  for (const s of orden) {
    if (!s.metadata?.de) continue;
    const k = vale(s.metadata.de), d = k && dueno.get(k);
    if (!d) { avisos.push(`${s.id}: el código «${s.metadata.de}» no es de nadie.`); continue; }
    if (mia(d.id, s.customer)) { avisos.push(`${s.id}: se recomendó a sí mismo con ${k}. No cuenta.`); continue; }
    if (orden.some((x) => x.created < s.created && mia(x.customer, s.customer))) { avisos.push(`${s.id}: ya había estado suscrita. No cuenta.`); continue; }
    const fs = facturas.filter((f) => f.subscription === s.id && f.amount_paid > 0).sort((a, b) => a.pagada - b.pagada);
    if (!fs.length) continue;
    const t0 = fs[0].pagada, g = t0 + R.garantia * DIA;
    if (ahora < g || (fs[0].devuelto || 0) >= fs[0].amount_paid || (s.ended_at && s.ended_at < g)) continue;   // en garantia, devuelta o fuera antes de tiempo
    if (d.metadata.codigo_tipo === 'entrenador') {
      const fin = masMeses(t0, R.meses) - DIA;
      for (const f of fs) if (f.pagada < fin) {
        const c = Math.round((f.amount_paid - (f.devuelto || 0)) / R.iva * R.comision); if (c <= 0) continue;
        const q = trimestre(Math.max(f.pagada, g)), e = ent.get(d.id) || ent.set(d.id, { codigo: k, tri: new Map() }).get(d.id), x = e.tri.get(q) || e.tri.set(q, { importe: 0, subs: new Set() }).get(q);
        x.importe += c; x.subs.add(s.id);
      }
      continue;
    }
    if (s.metadata.mes_dado) continue;
    if (!orden.some((x) => x.customer === d.id && VIVAS.includes(x.status) && !x.ended_at)) { avisos.push(`${s.id}: quien la trajo (${k}) ya no está suscrito. No hay mes.`); continue; }
    const a = d.id + fecha(ahora).slice(0, 4), n = dados.get(a) || 0;
    if (n >= R.tope) { avisos.push(`${s.id}: ${k} ya tiene sus ${R.tope} meses de este año.`); continue; }
    dados.set(a, n + 1); meses.push({ codigo: k, cliente: d.id, por: s.id });
  }
  const comisiones = [], hoy = trimestre(ahora);
  for (const [id, e] of ent) {
    const hasta = cli.get(id).metadata.pagado_hasta || ''; let suma = 0;
    for (const q of [...e.tri.keys()].sort()) {
      if (q <= hasta || q >= hoy) continue;   // ya pagado, o trimestre sin cerrar
      const x = e.tri.get(q); suma += x.importe; const paga = suma >= R.minimo;
      comisiones.push({ codigo: e.codigo, cliente: id, trimestre: q, clientes: x.subs.size, importe: x.importe, acumulado: suma, paga }); if (paga) suma = 0;
    }
  }
  return { meses, comisiones, avisos };
}
