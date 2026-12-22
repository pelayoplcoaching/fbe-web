#!/usr/bin/env python3
"""Lee una guía antigua (PDF de ReportLab, con la plantilla morada) y la pasa a datos: python3 lee.py <entrada.pdf> <salida.json>.
Reconoce portada, secciones, recuadros de color, tablas, el «para llevarte a casa», las referencias y el cierre. No cambia ni una palabra."""
import json, re, sys
import pymupdf
def hx(c): return None if c is None else '%02x%02x%02x' % tuple(round(x * 255) for x in c)
COL = {'5b2c91': 'morado', '7b3fb8': 'morado', '2e8b57': 'verde', 'c0392b': 'rojo', 'b8323c': 'rojo', 'd97a2b': 'naranja', 'd9822b': 'naranja'}
def limpia(t): return re.sub(r'[ \t\u00a0]+', ' ', t)
def une(spans):  # tramos -> texto con **negrita** y *cursiva*, línea a línea
    L = {}
    for s in spans: L.setdefault(round((s['origin'][1]) / 2.2), []).append(s)
    ys = sorted(L); out = []; y0 = None
    # tramos de la misma línea con la base algo movida
    g = []
    for y in ys:
        if g and y - g[-1][0] <= 1: g[-1][1].extend(L[y])
        else: g.append([y, list(L[y])])
    for _, ss in g:
        ss.sort(key=lambda s: s['bbox'][0]); out.append(ss)
    return out
def marca(lineas, neg=False):
    r = []
    for ss in lineas:
        for i, s in enumerate(ss):
            f = 'b' if 'Bold' in s['font'] and not neg else 'i' if 'Oblique' in s['font'] and neg is not None else ''
            if 'BoldOblique' in s['font']: f = 'b'
            t = s['text']
            if r and i == 0: t = ' ' + t.lstrip()
            if r and r[-1][0] == f: r[-1][1] += t
            elif r and not t.strip(): r[-1][1] += t
            else: r.append([f, t])
    o = ''
    for f, t in r:
        a, m, z = re.match(r'^(\s*)(.*?)(\s*)$', t, re.S).groups(); k = {'b': '**', 'i': '*', '': ''}[f]
        o += a + (k + m + k if m else '') + z
    o = limpia(o).strip().replace('****', '').replace('** **', ' ')
    return re.sub(r'\*\*(\s*[≥≤−→≈∼]\s*)\*\*', r'\1', o)
def parrafos(lineas):  # corta por hueco vertical, cambio de estilo o viñeta
    P = []; ant = None
    for ss in lineas:
        s = max(ss, key=lambda s: len(s['text'])); y = s['origin'][1]; tam = s['size']; x = ss[0]['bbox'][0]
        est = (round(s['size'], 1), all('Oblique' in q['font'] or 'Helvetica' not in q['font'] for q in ss if q['text'].strip()), hx_c(s)); pri = ss[0]['text'].lstrip()
        nuevo = ant is None or y - ant[0] > tam * 1.72 or est != ant[1] or re.match(r'^(•|·\s|–\s|\d{1,2}\.\s(?=\S)|[✓✗✔✘])', pri) and x <= ant[2] + 14
        if nuevo: P.append([est, [ss]])
        else: P[-1][1].append(ss)
        ant = (y, est, x)
    return P
def hx_c(s): return '%06x' % s['color']
def rejilla(lineas):  # líneas finas -> tablas (x de las columnas, y de las filas)
    V = [l for l in lineas if l[0] == l[2]]; H = [l for l in lineas if l[1] == l[3]]; T = []
    for v in sorted(V, key=lambda l: l[1]):
        for t in T:
            if v[1] <= t[3] + 1.5 and v[3] >= t[1] - 1.5 and t[0] - 1.5 <= v[0] <= t[2] + 400: t[1] = min(t[1], v[1]); t[3] = max(t[3], v[3]); t[0] = min(t[0], v[0]); t[2] = max(t[2], v[0]); t[4].add(round(v[0])); break
        else: T.append([v[0], v[1], v[0], v[3], {round(v[0])}])
    R = []
    for x0, y0, x1, y1, xs in T:
        ys = {round(l[1], 1) for l in H if y0 - 1.5 <= l[1] <= y1 + 1.5 and l[0] <= x1 and l[2] >= x0} | {round(y0, 1), round(y1, 1)}
        hs = [l for l in H if y0 - 1.5 <= l[1] <= y1 + 1.5]; xs = set(xs)
        if hs: a = round(min(l[0] for l in hs)); b = round(max(l[2] for l in hs)); xs |= {a, b}; x0, x1 = min(x0, a), max(x1, b)
        def dedup(z):
            o = []
            for q in sorted(z):
                if not o or q - o[-1] > 3: o.append(q)
            return o
        if len(xs) >= 2: R.append((x0, y0, x1, y1, dedup(xs), dedup(ys)))
    return R
def lee(ruta):
    d = pymupdf.open(ruta); G = {'bloques': []}; B = G['bloques']
    for n, p in enumerate(d):
        S = [s for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip() or s['text'] == ' ']
        S = [s for s in S if s['bbox'][1] < 795]; G.setdefault('_todo', []).append(' '.join(s['text'] for s in S))
        dr = [(g['rect'], hx(g.get('fill')), hx(g.get('color')), g.get('width') or 0) for g in p.get_drawings()]
        if n == 0:
            t = [s for s in S if s['size'] > 20]; resto = [s for s in S if s['size'] <= 20 and s['text'].strip()]
            G['titulo'] = marca(une(t), True); caja = next((r for r, f, _, _ in dr if f == 'e8def5'), None)
            dentro = [s for s in resto if caja and caja.contains(pymupdf.Point((s['bbox'][0] + s['bbox'][2]) / 2, (s['bbox'][1] + s['bbox'][3]) / 2))]
            G['cita'] = marca(une(dentro), None); arr = [s for s in resto if s not in dentro and (not caja or s['bbox'][1] < caja.y0)]; ab = [s for s in resto if s not in dentro and s not in arr]
            pp = [(e, marca(l, None)) for e, l in parrafos(une(arr))]; G['sub'] = ' '.join(x for e, x in pp if e[1]); G['meta'] = ' '.join(x for e, x in pp if not e[1]); G['pie'] = [marca(l, None) for e, l in parrafos(une(ab))]; continue
        us = set(); E = []
        def coge(r, m=1.5):
            o = []
            for i, s in enumerate(S):
                cx, cy = (s['bbox'][0] + s['bbox'][2]) / 2, (s['bbox'][1] + s['bbox'][3]) / 2
                if i not in us and r[0] - m <= cx <= r[2] + m and r[1] - m <= cy <= r[3] + m: o.append(s); us.add(i)
            return o
        fin = [(r.x0, r.y0, r.x1, r.y1) for r, f, c, w in dr if c in ('d8d8d8', 'e8def5') and w < .75 and (r.width < .5 or r.height < .5)]
        fin = [(a, b, a, e) if abs(c - a) < .5 else (a, b, c, b) for a, b, c, e in fin]
        for x0, y0, x1, y1, xs, ys in rejilla(fin):
            filas = []
            for a, b in zip(ys, ys[1:]):
                filas.append([marca(une(coge((c, a, e, b), 0))) for c, e in zip(xs, xs[1:])])
            cab = any(f == '5b2c91' and abs(r.y0 - y0) < 2 for r, f, _, _ in dr); filas = [f for f in filas if any(f)]
            if cab and filas: filas[0] = [re.sub(r'\*\*', '', c) for c in filas[0]]
            anch = [round((b - a) / (xs[-1] - xs[0]) * 100) for a, b in zip(xs, xs[1:])]
            if filas: E.append((y0, {'t': 'tabla', 'cab': cab, 'filas': filas, 'an': anch}))
        # «para llevarte a casa»: fondo lavanda partido por líneas blancas
        bl = [r for r, f, c, w in dr if c == 'ffffff' and w > 1]
        for r, f, c, w in dr:
            if f != 'f5f0fa' or r.width < 380: continue
            vx = sorted({round(q.x0) for q in bl if q.width < 1 and r.x0 + 20 < q.x0 < r.x1 - 20 and q.y0 < r.y1 - 2 and q.y1 > r.y0 + 2})
            if not vx: continue
            hy = sorted({round(q.y0) for q in bl if q.height < 1 and r.y0 + 8 < q.y0 < r.y1 - 8}); cel = []
            for ya, yb in zip([r.y0] + hy, hy + [r.y1]):
                for xa, xb in zip([r.x0] + vx, vx + [r.x1]):
                    P = parrafos(une(coge((xa, ya, xb, yb), 0)))
                    if P: cel.append([marca(P[0][1], True), ' '.join(marca(l) for _, l in P[1:])])
            if cel:
                if E and E[-1][1]['t'] == 'llevar': E[-1][1]['cel'] += cel
                else: E.append((r.y0, {'t': 'llevar', 'cel': cel}))
        for r, f, c, w in dr:
            if f in ('f5f0fa', 'e8def5') and r.width > 380 and r.height > 18:  # (los títulos de dos líneas se juntan en junta())
                bar = next((hx2 for q, _, hx2, w2 in dr if w2 > 2 and abs(q.x0 - r.x0) < 2 and q.width < 1 and abs(q.y0 - r.y0) < 3), None)
                if not bar: continue
                P = parrafos(une(coge(r)))
                if P: E.append((r.y0, {'t': 'cita' if f == 'e8def5' else 'caja', 'col': COL.get(bar, 'morado'), 'p': [[('tit' if 'Bold' in l[0][0]['font'] and (e[0] >= 10 or l is P[0][1]) and all('Bold' in s['font'] for s in l[0] if s['text'].strip()) else 'p'), marca(l, True if 'Bold' in l[0][0]['font'] and all('Bold' in s['font'] for ss in l for s in ss if s['text'].strip()) else None if e[1] else False)] for e, l in P]}))
            elif f == '5b2c91' and r.width > 380 and r.height > 60:
                P = parrafos(une(coge(r)))
                if P: E.append((r.y0, {'t': 'cierre', 'p': [marca(l, True if 'Bold' in l[0][0]['font'] else False) for _, l in P]}))
        # lo demás: texto suelto por estilo
        libres = [s for i, s in enumerate(S) if i not in us]
        for e, l in parrafos(une(libres)):
            tx = marca(l, True if 'Bold' in l[0][0]['font'] and all('Bold' in s['font'] for ss in l for s in ss if s['text'].strip()) else None if e[1] else False)
            if not tx: continue
            y = l[0][0]['bbox'][1]; tam, cur, col = e; neg = 'Bold' in l[0][0]['font'] and all('Bold' in s['font'] for ss in l for s in ss if s['text'].strip())
            k = 'sec' if re.match(r'^SECCI[ÓO]N', tx) else 'h2' if tam >= 16 else 'sub' if cur and tam >= 10 else 'nota' if cur else 'h3' if neg and tam >= 10 else 'ref' if tam < 9.6 else 'p'
            E.append((y, {'t': k, 'x': tx, 'tam': tam, 'col': col}))
        E.sort(key=lambda z: z[0]); E = [e for _, e in E]
        if any(e['t'] == 'h2' and e['x'].startswith('Índice') for e in E): G['indice'] = [e.get('x') for e in E if e['t'] != 'caja']; E = [e for e in E if e['t'] in ('caja', 'cita')]
        for a, z in zip(E, E[1:]):
            if a['t'] == 'h2' and z['t'] == 'nota': z['t'] = 'sub'
        # lo que continúa de la página anterior
        if E and B:
            a, z = E[0], B[-1]
            if a['t'] == 'tabla' and z['t'] == 'tabla' and a['cab'] and a['filas'][0] == z['filas'][0]: G.setdefault('_rep', []).extend(a['filas'][0]); z['filas'] += a['filas'][1:]; E = E[1:]
            elif a['t'] == z['t'] == 'caja' and a['col'] == z['col'] and a['p'][0][0] == 'p' and re.match(r'^[a-záéíóúñ(«]', a['p'][0][1]): z['p'][-1][1] += ' ' + a['p'][0][1]; z['p'] += a['p'][1:]; E = E[1:]
            elif a['t'] == z['t'] and a['t'] in ('p', 'ref', 'nota') and not re.search(r'[.!?:»)”"]$', z['x'].rstrip('*')): z['x'] += ' ' + a['x']; E = E[1:]
        B += E
    return G
def junta(G):
    for e in G['bloques']:
        if e['t'] == 'caja' and len(e['p']) > 1 and e['p'][0][0] == 'tit' and len(e['p'][1][1]) < 44 and re.match(r'^[a-záéíóú]', e['p'][1][1].strip('*')): e['p'][0][1] += ' ' + e['p'].pop(1)[1].strip('*')
    B = []; ref = False
    for e in G['bloques']:
        if e['t'] == 'h2': ref = e['x'].lower().startswith('referencia')
        if ref and e['t'] == 'ref': B += [dict(e, x=x) for x in re.split(r' (?=\*\*[A-ZÁÉÍÓÚÑ][^*]+\.\*\* )', e['x'])]
        else: B.append(e)
    G['bloques'] = B
    return G
def palabras(t): return re.findall(r'[^\W_]+', t)
if __name__ == '__main__':
    import collections
    g = junta(lee(sys.argv[1])); todo = ' '.join(g.pop('_todo')); rep = ' '.join(g.pop('_rep', [])); json.dump(g, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    a = collections.Counter(re.sub(r'[\W_]+', '', todo)); b = collections.Counter(re.sub(r'[\W_]+', '', ''.join(re.findall(r'.', json.dumps({k: v for k, v in g.items()}, ensure_ascii=False)))))
    wa = collections.Counter(palabras(todo)); wb = collections.Counter(palabras(json.dumps(g, ensure_ascii=False).replace('\\n', ' ') + ' ' + rep))
    falta = {k: v - wb[k] for k, v in wa.items() if v > wb[k]}
    print(sys.argv[1].split('/')[-1], sum(wa.values()), 'palabras · faltan', sum(falta.values()), dict(list(falta.items())[:25]))
