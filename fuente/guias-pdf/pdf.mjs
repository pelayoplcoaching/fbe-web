// Reparte una guía (HTML de pinta.py) en páginas A4 y saca el PDF: node pdf.mjs <entrada.html> <salida.pdf>
import { createRequire } from 'module'; const q = createRequire('/home/claude/fbe-web/'); let pw; for (const r of ['playwright', '/usr/local/lib/node_modules/playwright', '/usr/lib/node_modules/playwright', '/opt/node22/lib/node_modules/playwright']) try { pw = q(r); break; } catch {}
const [ent, sal] = process.argv.slice(2), nav = await pw.chromium.launch(), p = await nav.newPage({ viewport: { width: 794, height: 1122 } });
await p.goto('file://' + ent); await p.evaluate(() => document.fonts.ready);
const r = await p.evaluate(() => {
  const F = document.getElementById('fuente'), B = [...F.children], lobo = document.getElementById('lobo').innerHTML, P = [], AV = []; F.remove(); let c;
  const nueva = () => { const g = document.createElement('div'); g.className = 'pag'; g.innerHTML = '<div class="raya"><i></i></div><div class="cu"></div><div class="pie"><span class="marca">' + lobo + 'Fuerza Basada en Evidencia</span><span class="t"></span><b></b></div>'; document.body.append(g); P.push(g); c = g.querySelector('.cu'); };
  const usado = () => { let y = 0; for (const x of c.children) y = Math.max(y, x.offsetTop + x.offsetHeight); return y; }, H = 984, cabe = () => usado() <= H + .5;
  const alto = b => { c.append(b); const h = b.offsetHeight; b.remove(); return h; };
  const minimo = b => !b ? 0 : b.matches('table') ? (() => { c.append(b); const f = b.tBodies[0].rows, h = (b.tHead ? b.tHead.offsetHeight : 0) + f[0].offsetHeight + (f[1] ? f[1].offsetHeight : 0) + 20; b.remove(); return h; })() : b.matches('h3') ? 90 : alto(b);
  nueva();
  for (const b of B) if (b.matches('table')) { c.append(b); const w = [...b.rows[0].cells].map(x => x.offsetWidth); b.querySelectorAll('col').forEach((x, i) => x.style.width = w[i] + 'px'); b.style.tableLayout = 'fixed'; b.remove(); } // la palabra más larga cabe siempre
  // página nueva llevándose los títulos que se quedarían solos al final
  const salta = () => { const L = []; let u = c.lastElementChild; while (u && u.previousElementSibling && (u.matches('.sec,h3') || (u.matches('.tx') && L.length === 0 && u.previousElementSibling.matches('.sec,h3') && u.offsetHeight < 120))) { L.unshift(u); u = u.previousElementSibling; } if (L.length === 1 && L[0].matches('.tx')) L.pop(); L.forEach(x => x.remove()); nueva(); L.forEach(x => c.append(x)); const s = c.querySelector('.sec'); if (s && s === c.firstElementChild) s.classList.remove('medio'); };
  for (let i = 0; i < B.length; i++) { const b = B[i], sig = B[i + 1];
    if (b.matches('.sec')) { const h = alto(b) + 34 + minimo(sig) + 12, u = usado(); if (u && (u + h > H || u > H * .6)) nueva(); if (usado()) b.classList.add('medio'); c.append(b); continue; }
    if (b.matches('h3') && usado() + alto(b) + 12 + minimo(sig) > H) nueva();
    if (b.matches('.tx') && sig && sig.matches('table') && usado() + alto(b) + 24 + minimo(sig) > H) nueva();
    c.append(b); if (cabe()) continue;
    if (b.matches('table')) { // se parte por filas, con la cabecera repetida; si por poco no cabe, se aprieta un pelo
      b.classList.add('apretada'); if (cabe()) continue; b.classList.remove('apretada');
      let t = b; for (;;) { const f = [...t.tBodies[0].rows]; let k = f.length; const r = t.cloneNode(true); r.tBodies[0].innerHTML = ''; while (k > 0 && !cabe()) r.tBodies[0].prepend(t.tBodies[0].rows[--k]);
        if (r.tBodies[0].rows.length === 1 && k > 2) r.tBodies[0].prepend(t.tBodies[0].rows[--k]);
        if (k < 2 && usado() && c.children.length > 1) { while (r.tBodies[0].rows.length) t.tBodies[0].append(r.tBodies[0].rows[0]); t.remove(); salta(); c.append(t); if (cabe()) break; continue; }
        if (k === f.length) break; if (!k) { AV.push('fila enorme'); break; } nueva(); c.append(r); t = r; if (cabe()) break; } continue; }
    if (b.matches('.nota') && b.previousElementSibling && b.previousElementSibling.matches('table')) { const a = b.previousElementSibling, ya = a.classList.contains('apretada'); a.classList.add('apretada'); if (cabe()) continue; if (!ya) a.classList.remove('apretada'); }
    if (b.matches('.caja,.llevar')) { const hijos = [...b.children].filter(x => b.matches('.llevar') || x.matches('p')); b.remove(); const libre = H - usado() - 12;
      if (libre > 260 && hijos.length > 2) { c.append(b); const r = b.cloneNode(false); r.classList.add('sigue'); while (hijos.length > 1 && !cabe()) r.prepend(hijos.pop()); if (b.matches('.llevar') && hijos.length % 2) r.prepend(hijos.pop()); nueva(); c.append(r); if (!cabe()) AV.push('recuadro largo'); continue; }
      salta(); c.append(b); if (!cabe()) AV.push('recuadro no cabe: ' + b.textContent.slice(0, 50)); continue; }
    if (b.matches('.autor')) { b.classList.add('compacta'); if (cabe()) continue; c.classList.add('justa'); if (cabe()) continue; c.classList.remove('justa'); b.classList.remove('compacta'); }
    b.remove(); salta(); c.append(b); if (!cabe()) AV.push('bloque no cabe: ' + b.textContent.slice(0, 50)); }
  const N = P.length + 1; document.getElementById('tot').textContent = N; let tit = document.body.dataset.pie, libre = [];
  P.forEach((g, i) => { g.querySelector('.raya i').style.width = (i + 2) / N * 100 + '%'; g.querySelector('.pie b').textContent = i + 2 + '/' + N; g.querySelector('.pie .t').textContent = tit; c = g.querySelector('.cu'); libre.push(Math.round((H - usado()) / H * 100)); if (usado() > H + 1) AV.push('pág. ' + (i + 2) + ' se pasa ' + Math.round(usado() - H));
    g.querySelectorAll('.sec[data-n],.caja[data-c]').forEach(s => { s.dataset.n = s.dataset.n || s.dataset.c || ''; const l = s.dataset.n && document.querySelector('.indice li[data-ir="' + s.dataset.n + '"]'); if (l && !l.querySelector('i').textContent) { l.querySelector('i').textContent = 'pág. ' + (i + 2); } }); });
  const po = document.querySelector('.portada .abajo'), al = po.offsetHeight; if (al > 760) AV.push('portada alta ' + al); for (const x of document.querySelectorAll('.cu>*')) if (x.scrollHeight > x.clientHeight + 2 && !x.matches('table,.sec,.cita')) AV.push('cortado: ' + x.className + ' ' + x.textContent.slice(0, 40)); for (const x of document.querySelectorAll('.cu *')) if (x.scrollWidth > x.clientWidth + 2 && x.clientWidth && getComputedStyle(x).display !== 'inline') AV.push('se sale: ' + x.className + ' ' + x.textContent.slice(0, 40));
  document.querySelectorAll('.sec,.caja[data-c]').forEach(s => { if (s.dataset.n && !document.getElementById('s' + s.dataset.n)) s.id = 's' + s.dataset.n; }); document.querySelectorAll('.indice li').forEach(l => { const a = document.createElement('a'); a.href = '#s' + l.dataset.ir; a.style.cssText = 'color:inherit;flex:1'; const s = l.querySelector('span'); s.replaceWith(a); a.append(...s.childNodes); });
  return { N, libre, al, AV: [...new Set(AV)] }; });
await p.pdf({ path: sal, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
console.log(sal.split('/').pop(), r.N, 'págs · hueco %', r.libre.join(' '), '· portada', r.al, r.AV.length ? 'AVISO ' + r.AV.join(' | ') : ''); await nav.close();
