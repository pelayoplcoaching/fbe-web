#!/usr/bin/env python3
"""Lee un PDF hecho con ReportLab y saca, página a página, lo que hay dibujado y dónde:
formas (con su color, su caja y en qué orden del dibujo van), imágenes, palabras y enlaces.
No cambia nada. Uso: python3 analiza.py src/mes.pdf [página]  -> resumen por pantalla
Como módulo: paginas(ruta) -> (pdf, lista de dicts {W, H, formas, imgs, textos, palabras, lineas, enlaces, n_ops, fin_fondo, ops, pag})."""
import sys
sys.dont_write_bytecode = True
import pikepdf, pdfplumber

PINTA = {'f': 'f', 'F': 'f', 'f*': 'f', 'S': 's', 's': 's', 'B': 'fs', 'B*': 'fs', 'b': 'fs', 'b*': 'fs', 'n': ''}


def mul(a, b):
    """a seguido de b (a se aplica primero)."""
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


def pt(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def color(ops, nombre):
    v = [round(float(x), 3) for x in ops]
    if nombre in ('g', 'G'):
        return (v[0], v[0], v[0])
    if nombre in ('rg', 'RG'):
        return tuple(v)
    if nombre in ('k', 'K'):
        c, m, y, k = v
        return (round((1 - c) * (1 - k), 3), round((1 - m) * (1 - k), 3), round((1 - y) * (1 - k), 3))
    return None


def hexa(c):
    return '-' if c is None else '#%02x%02x%02x' % tuple(int(round(x * 255)) for x in c)


def formas_de(pagina):
    """Recorre las órdenes de dibujo. Devuelve (ops, formas, imgs, fin_fondo, textos).
    De cada forma: i0..i1 (primera orden del camino y la que lo pinta), caja en coordenadas de la página, colores,
    ctm (la transformación en vigor), en_clip (si se pinta dentro de un recorte) e iq (la «q» que la encierra)."""
    ops = pikepdf.parse_content_stream(pagina)
    ctm = (1, 0, 0, 1, 0, 0)
    pila = []; pila_q = []
    rell = (0, 0, 0); traz = (0, 0, 0); lw = 1.0; raya = False; gs = None; enclip = False
    pts = []; i0 = None; ncur = 0; nre = 0; clip = False
    formas = []; imgs = []; textos = []; fin_fondo = None
    T = None
    for i, ins in enumerate(ops):
        o = str(ins.operator); a = ins.operands
        if o == 'q':
            pila.append((ctm, rell, traz, lw, raya, gs, enclip)); pila_q.append(i)
        elif o == 'Q':
            if pila:
                ctm, rell, traz, lw, raya, gs, enclip = pila.pop(); pila_q.pop()
        elif o == 'cm':
            ctm = mul(tuple(float(x) for x in a), ctm)
        elif o in ('rg', 'g', 'k'):
            rell = color(a, o)
            if T is not None:
                T['cols'].append(i)
        elif o in ('RG', 'G', 'K'):
            traz = color(a, o)
        elif o == 'w':
            lw = float(a[0])
        elif o == 'd':
            raya = len(a[0]) > 0
        elif o == 'gs':
            gs = str(a[0])
        elif o == 'BT':
            T = dict(i_bt=i, i_et=None, tm=(1, 0, 0, 1, 0, 0), x=None, y=None, tam=0, rell=None, cols=[], ntj=0, en_clip=enclip, iq=pila_q[-1] if pila_q else None, ctm=ctm, gs=gs)
        elif o == 'ET':
            if T is not None and T['ntj']:
                T['i_et'] = i; T.pop('tm'); textos.append(T)
            T = None
        elif T is not None and o == 'Tm':
            T['tm'] = tuple(float(x) for x in a)
        elif T is not None and o in ('Td', 'TD'):
            m = T['tm']; tx, ty = float(a[0]), float(a[1])
            T['tm'] = (m[0], m[1], m[2], m[3], m[0] * tx + m[2] * ty + m[4], m[1] * tx + m[3] * ty + m[5])
        elif T is not None and o == 'Tf':
            if not T['ntj']:
                T['tam'] = float(a[1])
        elif T is not None and o in ('Tj', 'TJ', "'", '"'):
            if not T['ntj']:
                p = pt(mul(T['tm'], ctm), 0, 0); T['x'] = round(p[0], 2); T['y'] = round(p[1], 2); T['rell'] = rell
            T['ntj'] += 1
        elif o == 're':
            x, y, w, h = (float(v) for v in a)
            if i0 is None:
                i0 = i
            pts += [pt(ctm, x, y), pt(ctm, x + w, y), pt(ctm, x + w, y + h), pt(ctm, x, y + h)]; nre += 1
        elif o in ('m', 'l'):
            if i0 is None:
                i0 = i
            pts.append(pt(ctm, float(a[0]), float(a[1])))
        elif o in ('c', 'v', 'y'):
            if i0 is None:
                i0 = i
            v = [float(x) for x in a]
            for k in range(0, len(v), 2):
                pts.append(pt(ctm, v[k], v[k + 1]))
            ncur += 1
        elif o in ('W', 'W*'):
            clip = True
        elif o in PINTA:
            if pts:
                xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                caja = (round(min(xs), 2), round(min(ys), 2), round(max(xs), 2), round(max(ys), 2))
                modo = PINTA[o]
                f = dict(i0=i0, i1=i, caja=caja, w=round(caja[2] - caja[0], 2), h=round(caja[3] - caja[1], 2), modo=modo,
                         rell=rell if 'f' in modo else None, traz=traz if 's' in modo else None, lw=lw if 's' in modo else 0,
                         raya=raya, ncur=ncur, nre=nre, npts=len(pts), clip=clip, gs=gs, ctm=ctm, en_clip=enclip, iq=pila_q[-1] if pila_q else None,
                         rell_act=rell, traz_act=traz, lw_act=lw)
                f['r'] = round(max(0.0, min(pts[0][0] - caja[0], f['w'] / 2, f['h'] / 2)), 2) if ncur >= 4 else 0.0
                formas.append(f)
                if fin_fondo is None and 'f' in modo and f['w'] > 590 and f['h'] > 835:
                    fin_fondo = i
            if clip:
                enclip = True
            pts = []; i0 = None; ncur = 0; nre = 0; clip = False
        elif o == 'Do':
            a0 = pt(ctm, 0, 0); a1 = pt(ctm, 1, 1)
            # la «q» que abre el bloque de la imagen (antes de su cm) y la transformación que había fuera
            iq = pila_q[-1] if pila_q else None; fuera = pila[-1][0] if pila else (1, 0, 0, 1, 0, 0)
            imgs.append(dict(i=i, iq=iq, ctm_fuera=fuera, en_clip=pila[-1][6] if pila else False, nombre=str(a[0]),
                             caja=(round(min(a0[0], a1[0]), 2), round(min(a0[1], a1[1]), 2), round(max(a0[0], a1[0]), 2), round(max(a0[1], a1[1]), 2))))
    return ops, formas, imgs, fin_fondo, textos


def tipo(f):
    """Nombre corto de la forma, para el resumen."""
    w, h = f['w'], f['h']
    if f['modo'] == 's':
        return 'linea' if min(w, h) < 1.5 else 'trazo'
    if f['nre'] and not f['ncur']:
        return 'rect'
    if f['ncur'] >= 4 and abs(w - h) < 0.6:
        return 'circulo'
    if f['ncur'] >= 4:
        return 'redondo'
    return 'forma'


def paginas(ruta):
    pdf = pikepdf.open(ruta); pl = pdfplumber.open(ruta); sal = []
    for n, (p, q) in enumerate(zip(pdf.pages, pl.pages), 1):
        W, H = float(p.mediabox[2]), float(p.mediabox[3])
        ops, formas, imgs, fin_fondo, textos = formas_de(p)
        for f in formas:
            f['tipo'] = tipo(f)
        pal = [dict(t=w['text'], x0=round(w['x0'], 2), x1=round(w['x1'], 2), y0=round(H - w['bottom'], 2), y1=round(H - w['top'], 2),
                    tam=round(w.get('size', 0), 1), fuente=w.get('fontname', ''), col=w.get('non_stroking_color'))
               for w in q.extract_words(extra_attrs=['size', 'fontname', 'non_stroking_color'], keep_blank_chars=False, use_text_flow=False)]
        lineas = []
        for w in sorted(pal, key=lambda w: (-round(w['y0']), w['x0'])):
            for L in lineas:
                if abs(L['y0'] - w['y0']) < 1.2 and abs(L['tam'] - w['tam']) < 0.2 and w['x0'] - L['x1'] < w['tam'] * 0.9 and w['x0'] >= L['x1'] - 1 and L['fuente'] == w['fuente']:
                    L['t'] += ' ' + w['t']; L['x1'] = w['x1']; L['y1'] = max(L['y1'], w['y1']); break
            else:
                lineas.append(dict(w))
        enl = []
        for a in (p.get('/Annots') or []):
            r = [float(v) for v in a['/Rect']]
            enl.append(dict(caja=tuple(round(v, 2) for v in r), uri=str(a.get('/A', {}).get('/URI', ''))))
        sal.append(dict(n=n, W=W, H=H, formas=formas, imgs=imgs, palabras=pal, lineas=lineas, enlaces=enl, n_ops=len(ops), fin_fondo=fin_fondo, textos=textos, ops=ops, pag=p))
    return pdf, sal


if __name__ == '__main__':
    ruta = sys.argv[1]; solo = int(sys.argv[2]) if len(sys.argv) > 2 else None
    for P in paginas(ruta)[1]:
        if solo and P['n'] != solo:
            continue
        print(f"===== página {P['n']} · {P['W']:.1f} x {P['H']:.1f} · {P['n_ops']} órdenes · fondo acaba en {P['fin_fondo']} · {len(P['formas'])} formas · {len(P['imgs'])} imágenes · {len(P['lineas'])} líneas de texto · {len(P['enlaces'])} enlaces")
        if solo:
            for f in P['formas']:
                print(f"  {f['i0']:5d}-{f['i1']:<5d} {f['tipo']:8s} {f['modo']:2s} x {f['caja'][0]:7.1f} y {f['caja'][1]:7.1f} w {f['w']:6.1f} h {f['h']:6.1f} rell {hexa(f['rell'])} traz {hexa(f['traz'])} lw {f['lw']:.2f}{' raya' if f['raya'] else ''}{' clip' if f['clip'] else ''}{' ' + f['gs'] if f['gs'] else ''}")
            for g in P['imgs']:
                print('  img', g['i'], g['nombre'][:22], g['caja'])
            for L in P['lineas']:
                print(f"  txt x {L['x0']:6.1f}-{L['x1']:6.1f} y {L['y0']:6.1f} tam {L['tam']:4.1f} {L['fuente'][-12:]:12s} {L['t'][:70]}")
        else:
            import collections
            c = collections.Counter((f['tipo'], hexa(f['rell']), hexa(f['traz'])) for f in P['formas'])
            print('  ', ', '.join(f"{k[0]} {k[1]}/{k[2]} ×{v}" for k, v in c.most_common(14)))
