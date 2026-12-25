// Los codigos de «Recomienda FBE Esencial»: el nombre, dos signos al azar y uno de control, que descubre casi todas las erratas sin consultar nada.
// En la parte al azar no hay 0, 1, I ni O. Si alguien escribe un 0 o un 1, se lee como O o como I. La funcion de reservas lleva una copia de limpia, control y vale
// (funcion.patch) y la pagina de reserva, otra (la pone esencial.py leyendo este archivo): si cambia algo aqui, cambian las tres.
const S = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', T = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ23456789';
export function limpia(t) { return String(t || '').normalize('NFD').toUpperCase().replace(/0/g, 'O').replace(/1/g, 'I').replace(/[^A-Z2-9]/g, ''); }
export function control(c) { let s = 0; for (let i = 0; i < c.length; i++) s += (T.indexOf(c[i]) + 1) * (i + 2); return S[s % 31]; }
export function vale(t) { const c = limpia(t); return c.length >= 5 && c.length <= 10 && control(c.slice(0, -1)) === c.slice(-1) ? c : ''; }
export function crea(nombre, usados = [], azar = Math.random) {
  let p = limpia(String(nombre || '').trim().split(/\s+/)[0]).replace(/[^A-Z]/g, '').slice(0, 6); if (p.length < 2) p = 'FBE';
  const hay = new Set(usados.map(limpia));
  for (let k = 0; k < 5000; k++) { const c = p + S[Math.floor(azar() * 32)] + S[Math.floor(azar() * 32)], e = c + control(c); if (!hay.has(e)) return e; }
  throw new Error('no quedan codigos para ' + p);
}
