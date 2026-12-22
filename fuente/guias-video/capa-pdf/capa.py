#!/usr/bin/env python3
"""Herramientas para pintar en un PDF ya hecho sin tocar su texto ni moverlo de sitio.
- Lienzo: junta órdenes de dibujo (formas, trazos, degradados) en coordenadas de la página (puntos, origen abajo a la izquierda).
- Edicion: mete esos dibujos justo antes o justo después de una forma que ya existe (así quedan debajo del texto, que se pinta
  más tarde), cambia el relleno o el trazo de una forma, el color de un texto o una imagen por otra teñida. Lo demás no se toca."""
import sys, zlib
sys.dont_write_bytecode = True
from collections import defaultdict
import pikepdf
from pikepdf import Dictionary, Name, Array

MM = 72 / 25.4
K = 0.5522847498
IDENT = (1, 0, 0, 1, 0, 0)


def hx(s):
    s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mez(c, fondo, a):
    return tuple(fondo[i] + (c[i] - fondo[i]) * a for i in range(3))


def nn(v, d=3):
    s = f'{v:.{d}f}'.rstrip('0').rstrip('.')
    return '0' if s in ('', '-0') else s


def col(c):
    return ' '.join(nn(v, 4) for v in c)


def inv(m):
    a, b, c, d, e, f = m; det = a * d - b * c
    return (d / det, -b / det, -c / det, a / det, (c * f - d * e) / det, (b * e - a * f) / det)


# ---- caminos (texto de órdenes PDF) ----
def c_rect(x, y, w, h, r=0, esq=(1, 1, 1, 1)):
    """Rectángulo con x, y abajo a la izquierda. r: radio. esq: esquinas que se redondean (arriba izq., arriba der., abajo der., abajo izq.)."""
    if r <= 0:
        return f'{nn(x)} {nn(y)} {nn(w)} {nn(h)} re'
    r = min(r, w / 2, h / 2); x0, y0, x1, y1 = x, y, x + w, y + h
    ti, td, bd, bi = (r if e else 0 for e in esq)
    p = [f'{nn(x0 + bi)} {nn(y0)} m', f'{nn(x1 - bd)} {nn(y0)} l']
    if bd:
        p.append(f'{nn(x1 - bd + bd * K)} {nn(y0)} {nn(x1)} {nn(y0 + bd - bd * K)} {nn(x1)} {nn(y0 + bd)} c')
    p.append(f'{nn(x1)} {nn(y1 - td)} l')
    if td:
        p.append(f'{nn(x1)} {nn(y1 - td + td * K)} {nn(x1 - td + td * K)} {nn(y1)} {nn(x1 - td)} {nn(y1)} c')
    p.append(f'{nn(x0 + ti)} {nn(y1)} l')
    if ti:
        p.append(f'{nn(x0 + ti - ti * K)} {nn(y1)} {nn(x0)} {nn(y1 - ti + ti * K)} {nn(x0)} {nn(y1 - ti)} c')
    p.append(f'{nn(x0)} {nn(y0 + bi)} l')
    if bi:
        p.append(f'{nn(x0)} {nn(y0 + bi - bi * K)} {nn(x0 + bi - bi * K)} {nn(y0)} {nn(x0 + bi)} {nn(y0)} c')
    return ' '.join(p) + ' h'


def c_circ(cx, cy, r):
    k = r * K
    return (f'{nn(cx + r)} {nn(cy)} m {nn(cx + r)} {nn(cy + k)} {nn(cx + k)} {nn(cy + r)} {nn(cx)} {nn(cy + r)} c '
            f'{nn(cx - k)} {nn(cy + r)} {nn(cx - r)} {nn(cy + k)} {nn(cx - r)} {nn(cy)} c '
            f'{nn(cx - r)} {nn(cy - k)} {nn(cx - k)} {nn(cy - r)} {nn(cx)} {nn(cy - r)} c '
            f'{nn(cx + k)} {nn(cy - r)} {nn(cx + r)} {nn(cy - k)} {nn(cx + r)} {nn(cy)} c h')


def c_poli(pts, cerrar=True):
    return ' '.join(f'{nn(x)} {nn(y)} {"m" if i == 0 else "l"}' for i, (x, y) in enumerate(pts)) + (' h' if cerrar else '')


def c_rombo(cx, cy, d):
    return c_poli([(cx - d, cy), (cx, cy + d), (cx + d, cy), (cx, cy - d)])


def c_esquinera(x, y, t, r, dx=1, dy=-1):
    """Ángulo de visor con la esquina en (x, y): brazos de largo t hacia -dx y -dy... dx, dy dicen hacia dónde mira la esquina.
    Por defecto, esquina abajo a la derecha: brazo horizontal hacia la izquierda y vertical hacia arriba."""
    r = min(r, t)
    return (f'{nn(x - dx * t)} {nn(y)} m {nn(x - dx * r)} {nn(y)} l {nn(x - dx * r * (1 - K))} {nn(y)} {nn(x)} {nn(y - dy * r * (1 - K))} {nn(x)} {nn(y - dy * r)} c '
            f'{nn(x)} {nn(y - dy * t)} l')


class Lienzo:
    def __init__(s, e):
        s.e = e; s.b = []

    def vacio(s):
        return not s.b

    def txt(s):
        return '\n'.join(s.b)

    def rell(s, cam, c, al=1, par=False):
        s.b.append(f'{s.e.alfa(al)} gs {col(c)} rg n {cam} {"f*" if par else "f"}')

    def traz(s, cam, c, lw, raya=None, cap=0, junta=0, al=1):
        d = f'[{" ".join(nn(v) for v in raya)}] 0 d' if raya else '[] 0 d'
        s.b.append(f'{s.e.alfa(al)} gs {col(c)} RG {nn(lw)} w {cap} J {junta} j {d} n {cam} S')

    def linea(s, x0, y0, x1, y1, c, lw, raya=None, cap=0, al=1):
        s.traz(f'{nn(x0)} {nn(y0)} m {nn(x1)} {nn(y1)} l', c, lw, raya, cap, al=al)

    def grad(s, cam, paradas, x0, y0, x1, y1, par=False, al=1):
        nom = s.e.sombreado(2, [x0, y0, x1, y1], paradas)
        s.b.append(f'q {s.e.alfa(al)} gs n {cam} {"W*" if par else "W"} n {nom} sh Q')

    def radial(s, caja, cx, cy, rx, ry, c0, c1):
        nom = s.e.sombreado(3, [0, 0, 0, 0, 0, 1], [(0, c0), (1, c1)])
        x, y, w, h = caja
        s.b.append(f'q {s.e.alfa(1)} gs n {nn(x)} {nn(y)} {nn(w)} {nn(h)} re W n {nn(rx)} 0 0 {nn(ry)} {nn(cx)} {nn(cy)} cm {nom} sh Q')

    def recorte(s, cam, dentro):
        s.b.append(f'q n {cam} W n'); dentro(s); s.b.append('Q')


class Edicion:
    TENIDAS = {}

    def __init__(s, pdf, P):
        s.pdf = pdf; s.P = P; s.pag = P['pag']; s.ops = P['ops']
        s.pre = defaultdict(list); s.post = defaultdict(list); s.cambio = {}
        s.k = 0; s.sh = {}; s.pat = {}; s.xo = {}; s.gs = {}
        s.hechas = []

    def hecho(s, nombre):
        if nombre not in s.hechas:
            s.hechas.append(nombre)

    # ---- recursos ----
    def _funcion(s, paradas):
        ps = sorted(paradas, key=lambda p: p[0])
        if ps[0][0] > 0:
            ps.insert(0, (0, ps[0][1]))
        if ps[-1][0] < 1:
            ps.append((1, ps[-1][1]))
        f2 = lambda c0, c1: Dictionary(FunctionType=2, Domain=[0, 1], C0=[round(float(v), 4) for v in c0], C1=[round(float(v), 4) for v in c1], N=1)
        if len(ps) == 2:
            return f2(ps[0][1], ps[1][1])
        return Dictionary(FunctionType=3, Domain=[0, 1], Functions=[f2(ps[i][1], ps[i + 1][1]) for i in range(len(ps) - 1)],
                          Bounds=[round(float(ps[i][0]), 4) for i in range(1, len(ps) - 1)], Encode=[0, 1] * (len(ps) - 1))

    def _sh(s, tipo, coords, paradas):
        return Dictionary(ShadingType=tipo, ColorSpace=Name.DeviceRGB, Coords=[round(float(v), 3) for v in coords], Function=s._funcion(paradas), Extend=[True, True])

    def sombreado(s, tipo, coords, paradas):
        s.k += 1; nom = f'/FtS{s.k}'; s.sh[nom] = s.pdf.make_indirect(s._sh(tipo, coords, paradas)); return nom

    def patron(s, paradas, x0, y0, x1, y1):
        s.k += 1; nom = f'/FtP{s.k}'
        s.pat[nom] = s.pdf.make_indirect(Dictionary(Type=Name.Pattern, PatternType=2, Shading=s._sh(2, [x0, y0, x1, y1], paradas))); return nom

    def alfa(s, a):
        a = round(float(a), 3); nom = f'/FtG{int(round(a * 1000))}'
        if nom not in s.gs:
            s.gs[nom] = Dictionary(Type=Name.ExtGState, ca=a, CA=a)
        return nom

    def lienzo(s):
        return Lienzo(s)

    # ---- dónde se mete cada dibujo ----
    def _env(s, L, ctm):
        t = L.txt() if isinstance(L, Lienzo) else L
        if not t:
            return None
        if all(abs(a - b) < 1e-9 for a, b in zip(ctm, IDENT)):
            return 'q ' + t + ' Q'
        return 'q ' + ' '.join(nn(v, 6) for v in inv(ctm)) + ' cm ' + t + ' Q'

    def en(s, i, L, ctm=IDENT, antes=True):
        t = s._env(L, ctm)
        if t:
            (s.pre if antes else s.post)[i].append(t)

    def bajo(s, f, L):
        """Se pinta justo antes de la forma f (queda debajo de ella)."""
        s.en(f['i0'], L, f['ctm'], True)

    def sobre(s, f, L):
        """Se pinta justo después de la forma f: encima de ella y debajo de lo que venga después (su texto)."""
        s.en(f['i1'], L, f['ctm'], False)

    def tras_fondo(s, L):
        s.en(s.P['fin_fondo'], L, IDENT, False)

    # ---- cambios en lo que ya existe ----
    def relleno(s, f, paradas=None, coords=None, color=None):
        if paradas:
            x0, y0, x1, y1 = f['caja']; c = coords or (x0, y0, x1, y0)
            s.pre[f['i0']].append(f'/Pattern cs {s.patron(paradas, *c)} scn')
        else:
            s.pre[f['i0']].append(f'{col(color)} rg')
        s.post[f['i1']].insert(0, f'{col(f["rell_act"])} rg')

    def trazo(s, f, color=None, paradas=None, coords=None, raya=None, lw=None):
        a = []; d = []
        if paradas:
            x0, y0, x1, y1 = f['caja']; c = coords or (x0, y0, x1, y0)
            a.append(f'/Pattern CS {s.patron(paradas, *c)} SCN'); d.append(f'{col(f["traz_act"])} RG')
        elif color:
            a.append(f'{col(color)} RG'); d.append(f'{col(f["traz_act"])} RG')
        if raya and not f['raya']:
            a.append(f'[{" ".join(nn(v) for v in raya)}] 0 d'); d.append('[] 0 d')
        if lw:
            a.append(f'{nn(lw)} w'); d.append(f'{nn(f["lw_act"])} w')
        s.pre[f['i0']].append(' '.join(a)); s.post[f['i1']].insert(0, ' '.join(d))

    def texto_color(s, t, c, al=None, escala=None):
        """Cambia el color de un bloque de texto. escala=(factor, cx, cy): además lo encoge alrededor de ese punto de la página."""
        m = ''
        if escala:
            k, cx, cy = escala; i = inv(t['ctm']); lx = i[0] * cx + i[2] * cy + i[4]; ly = i[1] * cx + i[3] * cy + i[5]
            m = f'{nn(k, 4)} 0 0 {nn(k, 4)} {nn(lx * (1 - k), 4)} {nn(ly * (1 - k), 4)} cm '
        s.pre[t['i_bt']].append(f'q {m}{s.alfa(al) + " gs " if al else ""}{col(c)} rg')
        for i in t['cols']:
            s.post[i].append(f'{col(c)} rg')
        s.post[t['i_et']].insert(0, 'Q')

    def texto_hueco(s, t, c, lw):
        s.pre[t['i_bt']].append(f'q 1 Tr {nn(lw)} w {col(c)} RG 1 j')
        s.post[t['i_et']].insert(0, 'Q')

    def imagen_tenida(s, img, oscuro, claro):
        """Cambia una imagen gris por la misma teñida entre dos colores. La transparencia se conserva."""
        from PIL import ImageOps
        clave = (id(s.pdf), img['nombre'], oscuro, claro)
        if clave not in Edicion.TENIDAS:
            x = s.pag.Resources.XObject[img['nombre']]
            gris = pikepdf.PdfImage(x).as_pil_image().convert('L')
            rgb = ImageOps.colorize(gris, oscuro, claro).convert('RGB')
            nuevo = pikepdf.Stream(s.pdf, rgb.tobytes())
            nuevo['/Type'] = Name.XObject; nuevo['/Subtype'] = Name.Image; nuevo['/Width'] = rgb.width; nuevo['/Height'] = rgb.height
            nuevo['/ColorSpace'] = Name.DeviceRGB; nuevo['/BitsPerComponent'] = 8
            if '/SMask' in x:
                nuevo['/SMask'] = x['/SMask']
            Edicion.TENIDAS[clave] = (f'/FtI{len(Edicion.TENIDAS) + 1}', s.pdf.make_indirect(nuevo))
        nom, obj = Edicion.TENIDAS[clave]
        s.xo[nom] = obj; s.cambio[img['i']] = f'{nom} Do'

    # ---- escribe la página ----
    def aplica(s):
        trozos = []; run = []

        def vuelca():
            if run:
                trozos.append(pikepdf.unparse_content_stream(run)); run.clear()
        for i, ins in enumerate(s.ops):
            if i in s.pre:
                vuelca(); trozos.append('\n'.join(s.pre[i]).encode('latin-1'))
            if i in s.cambio:
                vuelca(); trozos.append(s.cambio[i].encode('latin-1'))
            else:
                run.append(ins)
            if i in s.post:
                vuelca(); trozos.append('\n'.join(s.post[i]).encode('latin-1'))
        vuelca()
        res = s.pag.obj.get('/Resources')
        nuevo = Dictionary({k: v for k, v in res.items()})
        for clave, d in (('/Shading', s.sh), ('/Pattern', s.pat), ('/XObject', s.xo), ('/ExtGState', s.gs)):
            if d:
                base = Dictionary({k: v for k, v in nuevo.get(clave, Dictionary()).items()})
                for k, v in d.items():
                    base[k] = v
                nuevo[clave] = base
        s.pag.obj['/Resources'] = nuevo
        s.pag.obj['/Contents'] = s.pdf.make_stream(b'\n'.join(trozos))
