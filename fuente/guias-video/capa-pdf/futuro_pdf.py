#!/usr/bin/env python3
"""Capa «futuro» para guías en PDF que ya están hechas (las del 27/12/2026 y del 3/1/2027, que salieron de ReportLab y no
tienen generador en el repositorio). Misma familia de adornos que futuro.css de las guías de enero: rejilla, órbitas, reglas,
carril, indicador de página, filos de luz, esquineras, sombras duras y degradados. Solo pinta: el texto, su sitio, los enlaces
y las imágenes se quedan como estaban. Cada adorno se mete justo detrás de la forma a la que acompaña, así queda debajo del texto.

python3 futuro_pdf.py aplica <antes.pdf> <despues.pdf> [detalle]   -> pinta y dice cuántas mejoras lleva cada página
python3 futuro_pdf.py texto <antes.pdf> <despues.pdf>              -> comprueba que texto, enlaces y páginas son los mismos"""
import os, re, subprocess, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import pikepdf
import analiza as A
from capa import MM, hx, mez, nn, c_rect, c_circ, c_poli, c_rombo, c_esquinera, Edicion

W, H = 595.2756, 841.8898
X = lambda mm: mm * MM
Y = lambda mm: H - mm * MM            # mm contados desde arriba
IZQ, DER = 45.354, 549.921             # márgenes del contenido
RAIL = X(6.42)                         # eje del carril del margen izquierdo
ORO, MOR, VIO, LILA, NOCHE, BL, NEG = hx('#f2c84b'), hx('#593ede'), hx('#7c6afd'), hx('#c4bfff'), hx('#1e1548'), (1, 1, 1), (0, 0, 0)
PAL = dict(C=dict(fx=hx('#593ede'), bg=hx('#eeeef2'), lz=hx('#fcfcfd'), a1=hx('#d7d4f4'), a2=hx('#efe8d6'), r1=hx('#9584e6'), r2=hx('#c1b9ec')),
           P=dict(fx=hx('#c4bfff'), bg=hx('#1e1548'), lz=hx('#3e3286'), a1=hx('#3c2a93'), a2=hx('#423349'), r1=hx('#827bb6'), r2=hx('#50487f')),
           Z=dict(fx=(1, 1, 1), bg=hx('#593ede'), lz=hx('#745de3'), a1=hx('#4732b1'), a2=hx('#7356c5'), r1=hx('#bdb2f2'), r2=hx('#8b78e8')))
HX = A.hexa


# ------------------------------------------------------------------ ayudas
def tipo_pagina(P):
    return {'#1e1548': 'P', '#593ede': 'Z'}.get(HX(P['formas'][0]['rell']), 'C')


def dentro(a, b, tol=0.6):
    """La caja a está dentro de la caja b."""
    return a[0] >= b[0] - tol and a[1] >= b[1] - tol and a[2] <= b[2] + tol and a[3] <= b[3] + tol


def toca(a, b, m=0.0):
    return a[0] < b[2] + m and a[2] > b[0] - m and a[1] < b[3] + m and a[3] > b[1] - m


def libre(P, caja, cont=None, margen=1.0, salvo=()):
    """No hay palabras ni formas pequeñas en esa caja. cont: la tarjeta que la contiene (solo estorban las formas pintadas después)."""
    for w in P['palabras']:
        if toca((w['x0'], w['y0'], w['x1'], w['y1']), caja, margen):
            return False
    for f in P['formas'][1:]:
        if f is cont or any(f is s for s in salvo) or (cont is not None and f['i1'] <= cont['i1']):
            continue
        if cont is None and f['w'] > 300 and f['h'] > 60:
            continue
        if toca(f['caja'], caja, margen):
            return False
    for g in P['imgs']:
        if toca(g['caja'], caja, margen):
            return False
    return True


def es_etiqueta(L):
    letras = [c for c in L['t'] if c.isalpha()]
    return len(letras) >= 3 and all(c == c.upper() for c in letras) and 7 <= L['tam'] <= 10.6


def bloque_de(P, L):
    """El bloque de texto del PDF que corresponde a una línea leída."""
    for t in P['textos']:
        if abs(t['x'] - L['x0']) < 2.6 and -1.2 <= t['y'] - L['y0'] <= 0.42 * L['tam'] + 1.2 and abs(t['tam'] - L['tam']) < 0.35:
            return t
    return None


def bloques_en(P, caja, tol=0.5):
    return [t for t in P['textos'] if caja[0] - tol <= t['x'] <= caja[2] + tol and caja[1] - tol <= t['y'] <= caja[3] + tol]


def lineas_en(P, caja, tol=0.5):
    return [L for L in P['lineas'] if dentro((L['x0'], L['y0'], L['x1'], L['y1']), caja, tol)]


def caja_de_imagen(e, g):
    """Si la imagen trae su propio recuadro (bordes opacos), devuelve el radio de sus esquinas en puntos; si no, None."""
    x = e.pag.Resources.XObject[g['nombre']]
    if '/SMask' not in x:
        return 0.0
    m = pikepdf.PdfImage(x.SMask).as_pil_image().convert('L'); w, h = m.size; px = m.load()
    if min(px[w // 2, 1], px[w // 2, h - 2], px[1, h // 2], px[w - 2, h // 2]) < 240:
        return None
    r = next((k for k in range(w // 2) if px[k, 1] > 128), 0)
    return r * (g['caja'][2] - g['caja'][0]) / w


# ------------------------------------------------------------------ el marco: lo que llevan todas las páginas
def marco(e, n, total, tipo):
    p = PAL[tipo]; fx, bg = p['fx'], p['bg']; L = e.lienzo(); h = e.hecho
    L.radial((X(-40), Y(70), X(130), X(110)), X(25), Y(15), X(65), X(55), p['lz'], bg)
    L.radial((X(100), Y(90), X(150), X(140)), X(175), Y(20), X(75), X(70), p['a1'], bg)
    L.radial((X(-50), Y(337), X(150), X(120)), X(25), Y(277), X(75), X(60), p['a2'], bg)
    for k, xm in enumerate(range(208, 59, -7)):
        L.linea(X(xm), Y(0), X(xm), Y(92), fx, .26 * MM, al=0.13 * (1 - k / 22) ** 1.3)
    for k, ym in enumerate(range(3, 92, 7)):
        L.linea(X(60), Y(ym), X(210), Y(ym), fx, .26 * MM, al=0.13 * (1 - k / 13) ** 1.3)
    h('Rejilla técnica que se desvanece'); h('Luz suave arriba a la izquierda'); h('Luz de color arriba a la derecha'); h('Luz dorada abajo a la izquierda')
    L.traz(c_circ(X(198), Y(14), X(46)), fx, .5 * MM, raya=(1.7 * MM, 1.3 * MM), al=.25); h('Órbita de trazos')
    L.traz(c_circ(X(198), Y(14), X(34)), fx, .3 * MM, al=.16); h('Órbita fina concéntrica')
    L.rell(c_circ(X(204), Y(59.6), X(1.75)), ORO, al=.36); L.rell(c_circ(X(204), Y(59.6), X(1.05)), ORO); h('Satélite de oro en la órbita')
    L.traz(c_circ(0, 0, X(30)), fx, .45 * MM, raya=(1.7 * MM, 1.3 * MM), al=.25); h('Arco de trazos abajo a la izquierda')
    L.traz(c_circ(0, 0, X(22)), fx, .3 * MM, al=.16); h('Arco fino concéntrico')
    if tipo == 'Z':
        L.traz(c_circ(X(185), Y(25), X(97)), fx, .5 * MM, raya=(2 * MM, 1.6 * MM), al=.25); h('Segundo aro, de trazos')
    L.rell(c_poli([(0, H), (X(7), H), (0, Y(7))]), fx, al=.38); L.rell(c_poli([(W, 0), (W - X(7), 0), (W, X(7))]), fx, al=.38); h('Esquinas marcadas en diagonal')
    for (cx, cy, dx, dy) in ((X(4), Y(4), -1, 1), (W - X(4), Y(4), 1, 1), (W - X(4), X(4), 1, -1), (X(4), X(4), -1, -1)):
        L.traz(c_esquinera(cx, cy, X(6), X(1.6), dx, dy), fx, .5 * MM, al=.55)
    h('Esquineras de visor en las cuatro esquinas')
    for xm in (10.3, 198.7):
        for ym in (8.6, 281.6):
            L.rell(c_rect(X(xm), Y(ym + 1), X(1), X(1)), fx, al=.6)
    h('Puntos de anclaje en las esquinas de la caja')
    L.grad(c_rect(0, Y(.5), W, X(.5)), [(0, bg), (.3, VIO), (.55, ORO), (1, bg)], 0, 0, W, 0); h('Filo de luz en el borde superior')
    L.grad(c_rect(0, 0, W, X(1.1)), [(0, NOCHE), (.35, MOR), (.7, ORO), (1, MOR)] if tipo == 'C' else [(0, bg), (.5, ORO), (1, bg)], 0, 0, W, 0); h('Filo de luz en el borde inferior')
    for xm in range(130, 183, 2):
        L.rell(c_rect(X(xm), Y(3), X(.3), X(1.6)), fx, al=.5)
    h('Marcas de regla en el borde superior')
    for xm in range(28, 81, 2):
        L.rell(c_rect(X(xm), Y(295), X(.3), X(1.6)), fx, al=.5)
    h('Marcas de regla en el borde inferior')
    for xm in (5.5, 6.7, 7.9):
        for k in range(5):
            L.rell(c_circ(X(xm), Y(13.2 + 1.2 * k), X(.31)), fx, al=.65)
    h('Matriz de puntos en el margen izquierdo')
    L.traz(c_circ(RAIL, Y(22.8), X(.975)), fx, .45 * MM, al=.9); h('Nodo en anillo al inicio del carril')
    L.grad(c_rect(X(6.2), Y(174), X(.45), X(150)), [(0, p['r2']), (.4, p['r2']), (1, p['r1'])] if False else [(0, bg), (.4, p['r2']), (1, p['r1'])], 0, Y(174), 0, Y(24)); h('Carril vertical en el margen izquierdo')
    L.rell(c_rombo(RAIL, Y(96.85), X(1.2)), VIO); h('Rombo a mitad del carril')
    for (cx, cy) in ((X(203.6), Y(147.6)), (RAIL, Y(201.6))):
        L.linea(cx - X(1.6), cy, cx + X(1.6), cy, fx, .4 * MM, cap=1, al=.65); L.linea(cx, cy - X(1.6), cx, cy + X(1.6), fx, .4 * MM, cap=1, al=.65)
    h('Cruces de registro en los márgenes')
    for ym, al in ((215, .26), (218, .49), (221, .75)):
        cy = Y(ym + .85); L.traz(c_poli([(RAIL - X(1.2), cy), (RAIL, cy - X(1.2)), (RAIL + X(1.2), cy)], False), fx, .4 * MM, al=al)
    h('Tres galones en el margen izquierdo')
    L.traz(c_circ(RAIL, Y(249.7), X(1.7)), fx, .3 * MM, al=.65); L.rell(c_circ(RAIL, Y(249.7), X(.5)), ORO); h('Mira con punto de oro')

    def rayas(Lz):
        Lz.rell(c_rect(X(201.8), Y(21.6), X(3.6), X(9)), NOCHE)
        for k in range(5):
            Lz.linea(X(200.6), Y(14.6 + 2.8 * k), X(206.6), Y(8.6 + 2.8 * k), ORO, X(1))
    L.recorte(c_rect(X(201.8), Y(21.6), X(3.6), X(9), X(.8)), rayas); h('Pestaña de rayas diagonales')
    L.rell(c_rect(X(202.9), Y(25.8), X(1.4), X(1.4)), ORO); L.rell(c_rect(X(202.9), Y(28.2), X(1.4), X(1.4)), fx, al=.7); L.rell(c_rect(X(202.9), Y(30.6), X(1.4), X(1.4)), fx, al=.38)
    h('Tres cuadraditos de estado')
    for k, ym in enumerate(range(74, 131, 2)):
        L.rell(c_rect(X(203.4), Y(ym + .35), X(2), X(.35)), fx, al=.5)
        if k % 5 == 0:
            L.rell(c_rect(X(201.8), Y(ym + .35), X(3.6), X(.35)), fx, al=.65)
    h('Regla de marcas en el margen derecho')
    L.traz(c_circ(X(203.6), Y(160), X(1.85)), fx, .3 * MM, al=.65)
    L.linea(X(201.75), Y(160), X(205.45), Y(160), fx, .25 * MM, al=.65); L.linea(X(203.6), Y(158.15), X(203.6), Y(161.85), fx, .25 * MM, al=.65); h('Retícula en el margen derecho')
    L.linea(X(203.1), Y(172), X(203.1), Y(260), fx, .2 * MM, al=.5); L.linea(X(204.1), Y(172), X(204.1), Y(260), fx, .2 * MM, al=.5); h('Doble línea vertical en el margen derecho')
    ym = 269.0
    while ym < 285:
        for an, hu in ((.3, .6), (.7, .5), (.2, .9)):
            if ym + an <= 285:
                L.rell(c_rect(X(201.8), Y(ym + an), X(3.6), X(an)), fx, al=.65)
            ym += an + hu
    h('Código de barras decorativo')
    x0 = 182 - total * 2.4 + .8
    for k in range(total):
        L.rell(c_rect(X(x0 + 2.4 * k), Y(294.9), X(1.6), X(1.2)), fx, al=.5)
    L.rell(c_rect(X(x0 + 2.4 * (n - 1)), Y(294.9), X(1.6), X(1.2)), ORO)
    h('Indicador de página de %s bloques, con el actual en oro' % {10: 'diez', 11: 'once', 12: 'doce'}.get(total, total))
    e.tras_fondo(L)


def pie(e, P, tipo):
    p = PAL[tipo]; bg = p['bg']; F = P['formas']; h = e.hecho
    linea = next((f for f in F if f['tipo'] == 'linea' and abs(f['caja'][1] - 39.51) < 1 and f['w'] > 400), None)
    pill = next((f for f in F if f['tipo'] == 'redondo' and abs(f['caja'][1] - 22.51) < 1 and abs(f['h'] - 15) < .6 and f['caja'][0] > 500), None)
    deg = [(0, p['r1']), (.6, p['r2']), (1, bg)]
    L = e.lienzo()
    if linea:
        e.trazo(linea, paradas=deg, coords=(IZQ, 0, DER, 0), lw=.8)
        L.rell(c_rect(IZQ, 39.51 - 1.13, X(9), 2.27, 1.13), ORO); e.sobre(linea, L)
    else:
        L.grad(c_rect(IZQ, 39.11, DER - IZQ, .8), deg, IZQ, 0, DER, 0); L.rell(c_rect(IZQ, 39.51 - 1.13, X(9), 2.27, 1.13), ORO); e.tras_fondo(L)
    h('Línea del pie en degradado'); h('Tramo de oro al inicio del pie')
    if pill:
        x0, y0, x1, y1 = pill['caja']; r = pill['r'] or 7.5; L = e.lienzo()
        if tipo == 'C':
            e.relleno(pill, paradas=[(0, MOR), (1, VIO)])
            for t in bloques_en(P, pill['caja']):
                e.texto_color(t, BL)
            L.traz(c_rect(x0 - .75, y0 - .75, x1 - x0 + 1.5, y1 - y0 + 1.5, r + .75), VIO, 1.5, al=.32)
        else:
            e.relleno(pill, color=mez(LILA if tipo == 'P' else BL, bg, .16))
            L.traz(c_rect(x0 - .75, y0 - .75, x1 - x0 + 1.5, y1 - y0 + 1.5, r + .75), ORO, 1.5, al=.6)
        e.bajo(pill, L); h('Número de página en píldora con aro')
    lobo = next((g for g in P['imgs'] if g['caja'][1] < 40 and g['caja'][3] < 45), None)
    if lobo:
        e.imagen_tenida(lobo, *(('#2a1a8a', '#b9adff') if tipo == 'C' else ('#7a5a00', '#ffe9a3'))); h('Lobo del pie en color')


def frase(e, P):
    F = P['formas']; fx = PAL['C']['fx']; h = e.hecho
    fr = next((f for f in F if f['tipo'] == 'redondo' and HX(f['rell']) == '#ffffff' and abs(f['caja'][1] - 49.35) < 1 and abs(f['h'] - 40) < 1 and f['w'] > 500), None)
    if not fr:
        return
    x0, y0, x1, y1 = fr['caja']; w, hh = fr['w'], fr['h']; r = fr['r'] or 12
    L = e.lienzo(); L.rell(c_rect(x0 + 4, y0 - 4, w, hh, r), fx, al=.14); e.bajo(fr, L); h('Sombra dura en la frase final')
    L = e.lienzo()
    L.grad(c_rect(x0, y0, w, hh, r) + ' ' + c_rect(x0 + 1, y0 + 1, w - 2, hh - 2, r - 1), [(0, MOR), (.45, VIO), (1, ORO)], x0, 0, x1, 0, par=True); h('Frase final con borde en degradado')
    if libre(P, (x1 - 16, y0 + 4.5, x1 - 5.5, y0 + 15), fr):
        L.traz(c_esquinera(x1 - 7, y0 + 6, 8, 3), MOR, 1.4); h('Esquinera en la frase final')
    bx, by = x1 - 15, y1 - 18
    if libre(P, (bx - 9, by - 6, bx + 3, by + 10), fr):
        L.rell(c_rect(bx, by, 2, 9), ORO); L.rell(c_rect(bx - 4, by - 3, 2, 9), VIO); L.rell(c_rect(bx - 8, by - 5, 2, 9), LILA); h('Barras de señal en la frase final')
    et = next((l for l in lineas_en(P, fr['caja']) if es_etiqueta(l)), None)
    if et:
        xa, xb, yy = et['x1'] + 6, x1 - 41, et['y0'] + et['tam'] * .42
        L.grad(c_rect(xa, yy - .38, xb - xa, .75), [(0, hx('#a99bee')), (1, BL)], xa, 0, xb, 0); h('Línea de luz tras «En una frase»')
    e.sobre(fr, L)


# ------------------------------------------------------------------ páginas de contenido y de referencias
def cabecera(e, P):
    F = P['formas']; p = PAL['C']; bg, fx = p['bg'], p['fx']; h = e.hecho; Ls = P['lineas']
    barras = [f for f in F if f['tipo'] == 'redondo' and abs(f['h'] - 3) < .3 and f['caja'][1] > 810]
    pista = next((f for f in barras if HX(f['rell']) == '#dfddea'), None); rel = next((f for f in barras if HX(f['rell']) == '#593ede'), None)
    if pista:
        e.relleno(pista, paradas=[(0, hx('#d0ccee')), (1, hx('#e4e3ee'))])
    if rel:
        e.relleno(rel, paradas=[(0, MOR), (.7, VIO), (1, ORO)]); h('Relleno de la barra de morado a oro')
        x0, y0, x1, y1 = rel['caja']; yc = (y0 + y1) / 2; L = e.lienzo(); x = IZQ + X(5)
        while x < DER - 2:
            if abs(x - x1) > 6:
                L.rell(c_rect(x - .42, yc - 3, .85, 6), BL if x < x1 else fx, al=.6 if x < x1 else .45)
            x += X(5)
        h('Barra de progreso con marcas de regla')
        L.rell(c_circ(x1, yc, X(1.5)), ORO, al=.42); L.rell(c_circ(x1, yc, X(.8)), ORO); h('Nodo de oro con halo en la punta de la barra')
        e.sobre(rel, L)
    M = e.lienzo()
    tit = next((l for l in Ls if abs(l['tam'] - 30) < .6 and l['y0'] > 700), None)
    sub = next((l for l in Ls if abs(l['tam'] - 13) < .35 and 712 < l['y0'] < 738 and l['x0'] < 50), None)
    etq = next((l for l in sorted(Ls, key=lambda l: -l['x0']) if l['y0'] > 776 and es_etiqueta(l)), None)
    if etq:
        xa = etq['x1'] + 6; xb = min(xa + X(60), DER); yy = etq['y0'] + etq['tam'] * .42
        M.grad(c_rect(xa, yy - .38, xb - xa, .75), [(0, hx('#9b8beb')), (1, bg)], xa, 0, xb, 0); h('Línea de luz tras la etiqueta de sección')
    pill = next((f for f in F if f['tipo'] == 'redondo' and HX(f['rell']) == '#593ede' and abs(f['h'] - 16) < .6 and f['caja'][1] > 776 and f['w'] < 40), None)
    if pill:
        x0, y0, x1, y1 = pill['caja']; e.relleno(pill, paradas=[(0, MOR), (1, VIO)])
        L = e.lienzo(); L.traz(c_rect(x0 - 1, y0 - 1, x1 - x0 + 2, y1 - y0 + 2, pill['r'] + 1), VIO, 2, al=.26); e.bajo(pill, L); h('Número de sección en píldora con degradado y aro')
    if tit:
        M.grad(c_rect(IZQ, tit['y0'] - 4.7, X(24), 2, 1), [(0, MOR), (.55, VIO), (1, ORO)], IZQ, 0, IZQ + X(24), 0); h('Trazo de luz bajo el titular')
        yy = tit['y0'] + tit['tam'] * .5
        M.rell(c_rombo(RAIL, yy, X(1.35) + 2), ORO, al=.3); M.rell(c_rombo(RAIL, yy, X(1.35)), ORO); h('Rombo de oro del titular sobre el carril')
    if sub:
        yy = sub['y0'] + sub['tam'] * .5
        M.rell(c_circ(RAIL, yy, X(.9)), bg); M.traz(c_circ(RAIL, yy, X(.9)), MOR, X(.4)); h('Nodo en anillo de la entradilla sobre el carril')
        ys = sub['y0'] - 7
        M.grad(c_rect(IZQ, ys - .42, DER - IZQ, .85), [(0, MOR), (.35, hx('#b5acf0')), (1, bg)], IZQ, 0, DER, 0); h('Línea de escáner bajo la cabecera')
        M.rell(c_rombo(IZQ, ys, X(1.06)), MOR); h('Rombo al inicio de la línea de escáner')
    if etq and not tit:
        yy = etq['y0'] + etq['tam'] * .42
        M.rell(c_rombo(RAIL, yy, X(1.35) + 2), ORO, al=.3); M.rell(c_rombo(RAIL, yy, X(1.35)), ORO); h('Rombo de oro de la etiqueta sobre el carril')
        techo = max((f['caja'][3] for f in F[1:] if 'f' in f['modo'] and f['w'] > 300 and f['h'] > 60 and f['caja'][3] < etq['y0']), default=None)
        if techo and etq['y0'] - techo > 7:
            ys = (etq['y0'] + techo) / 2 + .3
            M.grad(c_rect(IZQ, ys - .42, DER - IZQ, .85), [(0, MOR), (.35, hx('#b5acf0')), (1, bg)], IZQ, 0, DER, 0); h('Línea de escáner bajo la cabecera')
            M.rell(c_rombo(IZQ, ys, X(1.06)), MOR); h('Rombo al inicio de la línea de escáner')
    fant = next((t for t in P['textos'] if t['tam'] > 100), None)
    if fant:
        e.texto_hueco(fant, hx('#c6c0f2'), .85); h('Número gigante de fondo en trazo hueco')
    e.tras_fondo(M)


TINTES = {'#ec940d': '#fbf1dc', '#d3a329': '#fbf4e1', '#06a059': '#e7f6ef', '#593ede': '#eeebfc', '#7c6afd': '#eeebfc', '#e6424c': '#fdecee'}
SUAVES = {'#eeecff': ('#7c6afd', 'Cajas con filo lateral morado'), '#e3f5ec': ('#06a059', 'Cajas de sí y no con filo lateral'), '#fce4e6': ('#e6424c', 'Cajas de aviso con filo rojo y sombra dura'),
          '#fdf0dc': ('#ec940d', 'Cajas de color con filo lateral'), '#f8efd6': ('#d3a329', 'Cajas de color con filo lateral'), '#fbefd9': ('#ec940d', 'Cajas de color con filo lateral')}
PILDORAS = {'#593ede': ('#7c6afd', '#7c6afd'), '#7c6afd': ('#9c8fff', '#7c6afd'), '#9c8fff': ('#b6acff', '#7c6afd'), '#c4bfff': ('#dedaff', '#7c6afd'),
            '#06a059': ('#2bbf7c', '#06a059'), '#e6424c': ('#f0707a', '#e6424c'), '#d3a329': ('#f2c84b', '#d3a329'), '#ec940d': ('#f6b54a', '#ec940d')}


def cuerpo(e, P):
    F = P['formas']; p = PAL['C']; bg, fx = p['bg'], p['fx']; h = e.hecho; Ls = P['lineas']
    refs = any(l['t'].startswith('REFERENCIAS') and l['y0'] > 776 for l in Ls)
    # ---- qué es cada forma
    cajas = [f for f in F[1:] if 'f' in f['modo'] and f['tipo'] in ('redondo', 'rect') and f['w'] >= 36 and f['h'] >= 22 and f['w'] < 590 and not f['en_clip'] and f['caja'][1] > 92]
    for i, f in enumerate(cajas):
        g = cajas[i + 1] if i + 1 < len(cajas) else None
        if g and HX(f['rell']) == '#dedce8' and abs(g['w'] - f['w']) < .3 and abs(g['h'] - f['h']) < .3 and abs(g['caja'][0] - f['caja'][0]) < .3 and abs(g['caja'][1] - f['caja'][1] - 1.6) < .4:
            f['gemela_de'] = g; g['gemela'] = f
    tarj = [f for f in cajas if 'gemela_de' not in f]
    for f in tarj:
        f['padre'] = next((g for g in reversed(tarj) if g is not f and g['i1'] < f['i0'] and dentro(f['caja'], g['caja']) and (g['w'] > f['w'] + 2 or g['h'] > f['h'] + 2)), None)
    def cont_de(caja):
        c = [g for g in tarj if dentro(caja, g['caja'], 1.5)]
        return min(c, key=lambda g: g['w'] * g['h']) if c else None
    barritas = [f for f in F[1:] if f['tipo'] in ('redondo', 'rect') and 'f' in f['modo'] and f['w'] <= 4.4 and f['h'] >= 14 and f['caja'][1] > 92 and not f['en_clip']]
    for b in barritas:
        b['cont'] = cont_de(b['caja'])
    encabezados = [f for f in F[1:] if 'f' in f['modo'] and f['tipo'] in ('rect', 'redondo') and HX(f['rell']) == '#eeecff' and f['w'] > 200 and 14 <= f['h'] <= 34]

    # ---- tarjetas
    for c in tarj:
        if c in encabezados:
            continue
        x0, y0, x1, y1 = c['caja']; w, hh, r = c['w'], c['h'], c['r']; k = HX(c['rell']); tw = c.get('gemela'); arriba = c['padre'] is None
        mias = [b for b in barritas if b['cont'] is c]
        lin = [l for l in Ls if dentro((l['x0'], l['y0'], l['x1'], l['y1']), c['caja'], 1) and cont_de((l['x0'], l['y0'], l['x1'], l['y1'])) is c]
        oscura = k == '#1e1548'
        if k == '#ffffff' and arriba:
            L = e.lienzo(); L.rell(c_rect(x0 + 3, y0 - 3, w, hh, r), fx, al=.12); e.bajo(tw or c, L); h('Sombra dura desplazada en las tarjetas')
            if tw:
                e.relleno(tw, color=hx('#d3cff1'))
            L = e.lienzo()
            L.traz(c_rect(x0 + .38, y0 + .38, w - .75, hh - .75, max(r - .38, 0)), hx('#d6d2f4'), .75); h('Borde de las tarjetas en lila técnico')
            an = w * .24
            L.grad(c_rect(x0 + 14, y1 - 2.2, an, 2.2, 1.5, (0, 0, 1, 1)), [(0, MOR), (.6, VIO), (1, BL)], x0 + 14, 0, x0 + 14 + an, 0); h('Filo de luz en el borde superior de las tarjetas')
            if libre(P, (x1 - 14, y0 + 4, x1 - 4, y0 + 14), c):
                L.traz(c_esquinera(x1 - 5, y0 + 5, 8, 3), fx, 1.3, al=.5); h('Esquinera en las tarjetas')
            e.sobre(c, L)
            if mias:
                t = TINTES.get(HX(mias[0]['rell']))
                if t:
                    e.relleno(c, paradas=[(0, hx(t)), (.26, BL)], coords=(x0, 0, x1, 0)); h('Velo de color junto al filete de las tarjetas con borde')
        elif oscura:
            dentro_img = [g for g in P['imgs'] if dentro(g['caja'], c['caja'], 2)]
            if dentro_img:
                tmin = min(((g['caja'][0] - x0) + (y1 - g['caja'][3])) / (w + hh) for g in dentro_img) - .03
                paradas = [(0, hx('#3a2d8f')), (min(.55, tmin), NOCHE)] if tmin > .2 else None
            else:
                paradas = [(0, hx('#3a2d8f')), (.55, NOCHE), (1, hx('#171040'))]
            if paradas:
                e.relleno(c, paradas=paradas, coords=(x0, y1, x0 + (w + hh) / 2, y1 - (w + hh) / 2)); h('Tarjetas oscuras con degradado y luz en la esquina')
            for l in Ls:
                if l['col'] and max(l['col'][:3]) < .3 and dentro((l['x0'], l['y0'], l['x1'], l['y1']), c['caja'], 2.5) and cont_de((l['x0'] + 3, l['y0'], l['x1'] - 3, l['y1'])) is c:
                    t = bloque_de(P, l)
                    if t:
                        ancho = l['x1'] - l['x0']; esc = ((w - 13) / ancho, (x0 + x1) / 2, (l['y0'] + l['y1']) / 2) if ancho > w - 8 else None
                        e.texto_color(t, hx('#e8e5ff'), escala=esc); h('Letra clara en el pie de la caja oscura (antes no se leía)')
                        if esc:
                            print(f"   AVISO pág. {P['n']}: «{l['t']}» era más ancho que su caja ({ancho:.1f} frente a {w:.1f} pt); queda al {esc[0] * 100:.0f} % de su tamaño")
            if arriba:
                L = e.lienzo(); L.rell(c_rect(x0 + 3, y0 - 3, w, hh, r), fx, al=.38); e.bajo(c, L)
            L = e.lienzo(); L.traz(c_rect(x0 + .38, y0 + .38, w - .75, hh - .75, max(r - .38, 0)), hx('#3d3189'), .75); h('Sombra dura morada y borde índigo en las tarjetas oscuras')
            an = w * .24; L.grad(c_rect(x0 + 14, y1 - 2.2, an, 2.2, 1.5, (0, 0, 1, 1)), [(0, ORO), (1, hx('#33287f'))], x0 + 14, 0, x0 + 14 + an, 0)
            if libre(P, (x1 - 14, y0 + 4, x1 - 4, y0 + 14), c):
                L.traz(c_esquinera(x1 - 5, y0 + 5, 8, 3), ORO, 1.3, al=.8)
            h('Filo y esquinera de oro en las tarjetas oscuras')
            cif = max((l for l in lin if l['tam'] >= 28), key=lambda l: l['tam'], default=None)
            if cif:
                der = [l for l in lin if l['x0'] > cif['x1'] + 8]; izq = [l for l in lin if l not in der]
                if der and izq:
                    xa = max(l['x1'] for l in izq); xb = min(l['x0'] for l in der)
                    if xb - xa >= 10:
                        L.linea((xa + xb) / 2, y0 + hh * .1, (xa + xb) / 2, y1 - hh * .1, LILA, .75, al=.4); h('Línea de luz entre la cifra y el texto')
                base = cif['y0'] + .21 * cif['tam']
                bajo = [l for l in lin if l is not cif and l['y1'] <= base + 1 and l['x0'] < cif['x1'] and l['x1'] > cif['x0']]
                tope = max((l['y0'] + .93 * l['tam'] for l in bajo), default=y0 + 6)
                if base - tope >= 4.2:
                    yy = (base + tope) / 2 - .2
                    L.grad(c_rect(cif['x0'], yy - .9, X(14), 1.8, .9), [(0, ORO), (1, hx('#231a5a'))], cif['x0'], 0, cif['x0'] + X(14), 0); h('Trazo de oro bajo la cifra')
            e.sobre(c, L)
        elif k in SUAVES:
            cb, nombre = SUAVES[k]
            if arriba or k != '#eeecff':
                L = e.lienzo(); L.rell(c_rect(x0 + (3 if arriba else 2), y0 - (3 if arriba else 2), w, hh, r), hx(cb) if k != '#eeecff' else fx, al=.16 if k == '#fce4e6' else .09); e.bajo(c, L)
            L = e.lienzo()
            L.traz(c_rect(x0 + .5, y0 + .5, w - 1, hh - 1, max(r - .5, 0)), hx(cb) if k != '#eeecff' else fx, 1, al=.22)
            if arriba and k == '#eeecff':
                h('Aro fino en las tarjetas suaves')
            if (not arriba or k != '#eeecff') and not mias and libre(P, (x0, y0 + r * .6, x0 + 5.5, y1 - r * .6), c):
                L.recorte(c_rect(x0, y0, w, hh, r), lambda Lz, a=x0, b=y0, c2=hh, col=hx(cb): Lz.rell(c_rect(a, b, 2.5, c2), col)); h(nombre)
            elif not arriba or k != '#eeecff':
                h(nombre if mias else 'Aro fino en las cajas de color')
            e.sobre(c, L)
        # filetes de la tarjeta, en degradado
        for b in mias:
            bx0, by0, bx1, by1 = b['caja']; cb = hx(HX(b['rell']))
            e.relleno(b, paradas=[(0, cb), (1, ORO if HX(b['rell']) in ('#593ede', '#7c6afd') else mez(cb, BL, .55))], coords=(bx0, by1, bx0, by0)); h('Filetes de las tarjetas en degradado')
        # títulos y etiquetas dentro de la tarjeta
        if k in ('#ffffff', '#1e1548') or k in SUAVES:
            fondo_c = hx(k)
            for l in lin:
                if es_etiqueta(l) and (l['col'] and (abs(l['col'][0] - .349) < .03 or abs(l['col'][0] - .769) < .03)) and not l['t'].startswith('EN UNA FRASE'):
                    xa = l['x1'] + 6; xb = x1 - 14; yy = l['y0'] + l['tam'] * .42
                    if xb - xa > 24 and libre(P, (xa - 2, yy - 3, xb, yy + 3), c):
                        Lz = e.lienzo(); Lz.grad(c_rect(xa, yy - .38, xb - xa, .75), [(0, hx('#8f89c9') if oscura else hx('#b0a4ef')), (1, hx('#231a5a') if oscura else fondo_c)], xa, 0, xb, 0)
                        e.sobre(c, Lz); h('Línea de luz tras las etiquetas')
                elif 'Bold' in l['fuente'] and 13 <= l['tam'] <= 20 and not es_etiqueta(l):
                    arr = [m for m in lin if m is not l and abs(m['x0'] - l['x0']) < 1 and abs(m['tam'] - l['tam']) < .2 and 0 < m['y0'] - l['y0'] < l['tam'] * 1.6]
                    cx, cy = l['x0'] - 7.2, l['y0'] + l['tam'] * .5
                    if not arr and l['x0'] - x0 >= 11.5 and libre(P, (cx - 3.4, cy - 3.4, cx + 3.4, cy + 3.4), c):
                        Lz = e.lienzo(); Lz.rell(c_rombo(cx, cy, 2.7), ORO if oscura else VIO); e.sobre(c, Lz); h('Rombo delante de los títulos de tarjeta')
    # ---- etiquetas sueltas sobre el fondo de la página
    for l in Ls:
        caj = (l['x0'], l['y0'], l['x1'], l['y1'])
        if es_etiqueta(l) and 100 < l['y0'] < 770 and cont_de(caj) is None and l['col'] and abs(l['col'][0] - .349) < .03:
            xa = l['x1'] + 6; xb = DER; yy = l['y0'] + l['tam'] * .42
            if xb - xa > 24 and libre(P, (xa - 2, yy - 3, xb, yy + 3)):
                Lz = e.lienzo(); Lz.grad(c_rect(xa, yy - .38, xb - xa, .75), [(0, hx('#b0a4ef')), (1, bg)], xa, 0, xb, 0); e.tras_fondo(Lz); h('Línea de luz tras las etiquetas')
    # ---- píldoras, etiquetas y números
    insignias = []
    for f in F[1:]:
        if not ('f' in f['modo'] and f['tipo'] in ('redondo', 'circulo') and 9 <= f['h'] <= 26 and f['w'] < 190 and f['w'] > 6 and f['caja'][1] > 92 and not f['en_clip'] and 'gemela_de' not in f):
            continue
        if f in tarj and f['h'] >= 22 and f['w'] > 60:
            continue
        if not bloques_en(P, f['caja'], 1):
            continue
        x0, y0, x1, y1 = f['caja']; k = HX(f['rell']); r = f['r'] or f['h'] / 2; redonda = abs(f['w'] - f['h']) < 1
        if k == '#eeecff':
            L = e.lienzo(); L.traz(c_rect(x0 + .45, y0 + .45, f['w'] - .9, f['h'] - .9, max(r - .45, 0)), fx, .8, al=.27); e.sobre(f, L); h('Etiquetas con aro interior')
        elif k in PILDORAS:
            c1, ca = PILDORAS[k]
            e.relleno(f, paradas=[(0, hx(k)), (1, hx(c1))], coords=(x0, y1, x1, y0) if redonda else (x0, 0, x1, 0))
            L = e.lienzo()
            if redonda:
                L.rell(c_circ((x0 + x1) / 2, (y0 + y1) / 2, f['w'] / 2 + 1.8), BL); L.traz(c_circ((x0 + x1) / 2, (y0 + y1) / 2, f['w'] / 2 + 2.3), hx(ca), 1, al=.5)
                insignias.append(f); h('Números de aviso con aro' if k == '#e6424c' else 'Números con degradado y aro')
            else:
                L.traz(c_rect(x0 - .75, y0 - .75, f['w'] + 1.5, f['h'] + 1.5, r + .75), hx(ca), 1.5, al=.3)
                h('Píldoras con degradado y aro' if k in ('#593ede', '#7c6afd', '#9c8fff', '#c4bfff') else 'Píldoras de color con degradado y aro')
            e.bajo(f, L)
    for f in F:
        if not (f['clip'] and f['tipo'] == 'circulo' and 12 <= f['w'] <= 28 and f['caja'][1] > 92):
            continue
        dent = next((g for g in F if g['en_clip'] and g['i0'] > f['i1'] and g['i0'] - f['i1'] < 8 and 'f' in g['modo']), None)
        if not dent:
            continue
        x0, y0, x1, y1 = f['caja']; k = HX(dent['rell']); cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2, f['w'] / 2; L = e.lienzo()
        if k == '#eeecff':
            e.relleno(dent, paradas=[(0, hx('#ece9ff')), (1, hx('#d3cdff'))], coords=(x0, y1, x1, y0))
            L.traz(c_circ(cx, cy, rr + .75), VIO, 1.5, al=.38); h('Números de referencia con degradado y aro' if refs else 'Números de fila con degradado y aro')
        elif k in PILDORAS:
            c1, ca = PILDORAS[k]
            e.relleno(dent, paradas=[(0, hx(k)), (1, hx(c1))], coords=(x0, y1, x1, y0))
            L.rell(c_circ(cx, cy, rr + 1.8), BL); L.traz(c_circ(cx, cy, rr + 2.3), hx(ca), 1, al=.5)
            insignias.append(f); h('Números de aviso con aro' if k == '#e6424c' else 'Números con degradado y aro')
        e.bajo(f, L)
    insignias.sort(key=lambda f: (round(f['caja'][0]), -f['caja'][1]))
    for a, b in zip(insignias, insignias[1:]):
        if abs(a['caja'][0] - b['caja'][0]) < 1 and 8 < a['caja'][1] - b['caja'][3] < 90:
            c = cont_de(a['caja']); cx = (a['caja'][0] + a['caja'][2]) / 2
            if c is not None and cont_de(b['caja']) is c:
                Lz = e.lienzo(); Lz.linea(cx, a['caja'][1] - 4, cx, b['caja'][3] + 4, fx, 1, raya=(2, 2), al=.45); e.sobre(c, Lz); h('Línea de trazos que une los pasos')
    # ---- tablas
    for t in encabezados:
        x0, y0, x1, y1 = t['caja']
        e.relleno(t, paradas=[(0, hx('#e3dfff')), (1, hx('#f1efff'))]); h('Cabeceras de tabla con degradado')
        cuerpo_l = [f for f in F if f['tipo'] == 'linea' and HX(f['traz']) == '#e3e1ee' and f['caja'][3] < y0 + 1 and f['caja'][0] >= x0 - 2 and f['caja'][2] <= x1 + 2 and y0 - f['caja'][1] < 620]
        cont = cont_de(t['caja'])
        if cont is not None:
            cuerpo_l = [f for f in cuerpo_l if dentro(f['caja'], cont['caja'], 2)]
        hor = sorted({round(f['caja'][1], 1) for f in cuerpo_l if f['h'] < .6 and f['w'] > (x1 - x0) * .5}, reverse=True)
        marco_t = next((f for f in reversed(F) if f['clip'] and f['i1'] < t['i0'] and dentro(t['caja'], f['caja'], 1)), None) if t['en_clip'] else None
        if marco_t is not None and hor and hor[-1] - marco_t['caja'][1] > 6:
            hor.append(round(marco_t['caja'][1], 1))
        L = e.lienzo()
        L.linea(x0, y0 + .75, x1, y0 + .75, fx, 1.5, al=.5); h('Filo de neón bajo las cabeceras de tabla')
        cortes = [y0] + hor
        for i in range(1, len(cortes) - 1, 2):
            L.rell(c_rect(x0, cortes[i + 1], x1 - x0, cortes[i] - cortes[i + 1]), fx, al=.035); h('Filas alternas con velo')
        if hor:
            L.rell(c_rect(x0, hor[-1], 2, y0 - hor[-1]), fx, al=.32); h('Filo vertical en la primera columna')
        e.sobre(t, L)
        for f in cuerpo_l:
            e.trazo(f, color=hx('#d5d0f3')); h('Líneas de tabla en lila técnico')
    # ---- huecos para escribir
    for f in F:
        if f['tipo'] == 'linea' and HX(f['traz']) == '#c4bfff' and f['w'] > 40 and f['h'] < .6 and f['caja'][1] > 92:
            x0, y0, x1, y1 = f['caja']; e.trazo(f, color=VIO)
            L = e.lienzo(); L.linea(x0, y0 - .4, x0, y0 + 4.6, VIO, 1, al=.6); L.linea(x1, y0 - .4, x1, y0 + 4.6, VIO, 1, al=.6); e.sobre(f, L); h('Huecos para escribir con topes de medida en violeta')
    # ---- flechas
    flechas = [f for f in F if f['modo'] == 's' and HX(f['traz']) == '#7c6afd' and f['w'] < 40 and f['h'] < 20 and f['caja'][1] > 92 and not f['raya']]
    grupos = []
    for f in sorted(flechas, key=lambda f: f['caja'][0]):
        g = next((g for g in grupos if abs(g[-1]['caja'][1] + g[-1]['h'] / 2 - f['caja'][1] - f['h'] / 2) < 8 and f['caja'][0] - max(q['caja'][2] for q in g) < 5), None)
        (g.append(f) if g else grupos.append([f]))
    for g in grupos:
        xa = min(f['caja'][0] for f in g); xb = max(f['caja'][2] for f in g)
        if xb - xa > 6:
            for f in g:
                e.trazo(f, paradas=[(0, VIO), (1, ORO)], coords=(xa, 0, xb, 0))
            h('Flechas en degradado de violeta a oro')
    # ---- ilustraciones con recuadro propio
    for g in P['imgs']:
        if g['caja'][3] < 45 or g['en_clip'] or str(e.ops[g['i'] + 1].operator) != 'Q':
            continue
        r = caja_de_imagen(e, g)
        if r is None or r < 2:
            continue
        x0, y0, x1, y1 = g['caja']
        L = e.lienzo(); L.rell(c_rect(x0 + 3, y0 - 3, x1 - x0, y1 - y0, r), fx, al=.2); e.en(g['iq'], L, g['ctm_fuera'], True)
        L = e.lienzo(); L.traz(c_rect(x0, y0, x1 - x0, y1 - y0, r), LILA, 1); e.en(g['i'] + 1, L, g['ctm_fuera'], False); h('Ilustraciones con aro y sombra dura')
    # ---- referencias
    if refs:
        caja_r = next((c for c in tarj if HX(c['rell']) == '#ffffff' and c['padre'] is None and c['h'] > 200), None)
        sep = sorted((f for f in F if f['tipo'] == 'linea' and HX(f['traz']) == '#e3e1ee' and f['w'] > 300), key=lambda f: -f['caja'][1])
        for f in sep:
            e.trazo(f, color=hx('#cfcaf0'), raya=(2.2, 2.2)); h('Separadores de trazos entre referencias')
        nums = sorted((f for f in F if f['clip'] and f['tipo'] == 'circulo' and abs(f['w'] - 18) < 1), key=lambda f: -f['caja'][1])
        if caja_r is not None:
            x0, y0, x1, y1 = caja_r['caja']; L = e.lienzo()
            cortes = [y1 - 8] + [f['caja'][1] for f in sep] + [y0 + 8]
            for i in range(1, len(cortes) - 1, 2):
                L.rell(c_rect(x0 + 7, cortes[i + 1] + 1, x1 - x0 - 14, cortes[i] - cortes[i + 1] - 2, 5), fx, al=.03); h('Velo alterno en las referencias')
            for a, b in zip(nums, nums[1:]):
                cx = (a['caja'][0] + a['caja'][2]) / 2
                if a['caja'][1] - b['caja'][3] > 10:
                    L.linea(cx, a['caja'][1] - 4, cx, b['caja'][3] + 4, fx, .8, raya=(1.6, 2.4), al=.4); h('Línea de trazos que une los números de referencia')
            L.recorte(c_rect(x0, y0, x1 - x0, y1 - y0, caja_r['r']), lambda Lz: Lz.grad(c_rect(x0, y0 + 14, 2.2, y1 - y0 - 28), [(0, ORO), (1, MOR)], 0, y0 + 14, 0, y1 - 14)); h('Filo de morado a oro en el borde de la caja de referencias')
            for en in P['enlaces']:
                ex0, ey0, ex1, ey1 = en['caja']
                if en['uri'] and dentro(en['caja'], caja_r['caja'], 2):
                    L.linea(ex0, ey0 + .6, ex1, ey0 + .6, fx, .7, al=.42); h('Enlaces DOI con subrayado de luz')
            e.sobre(caja_r, L)


# ------------------------------------------------------------------ portada
def portada(e, P):
    F = P['formas']; p = PAL['P']; bg, fx = p['bg'], p['fx']; h = e.hecho; Ls = P['lineas']; M = e.lienzo()
    lobo = next((g for g in P['imgs'] if g['caja'][1] > 700), None)
    if lobo:
        e.imagen_tenida(lobo, '#7a5a00', '#ffe9a3'); h('Lobo de la portada en oro')
    sello = next((f for f in F if f['modo'] == 's' and f['caja'][1] > 780 and 12 < f['h'] < 22 and f['w'] > 50), None)
    if sello:
        x0, y0, x1, y1 = sello['caja']; e.trazo(sello, color=ORO)
        for t in bloques_en(P, sello['caja']):
            e.texto_color(t, ORO)
        L = e.lienzo(); L.traz(c_rect(x0 - 1.6, y0 - 1.6, x1 - x0 + 3.2, y1 - y0 + 3.2, sello['r'] + 1.6), ORO, 2, al=.18); e.bajo(sello, L); h('Sello «Guía gratuita» en oro con aro')
    fichas = sorted((f for f in F[1:] if f['tipo'] == 'redondo' and 'f' in f['modo'] and 90 < f['w'] < 160 and 80 < f['h'] < 160 and f['caja'][1] > 600), key=lambda f: f['caja'][0])
    tope = max([f['caja'][3] for f in fichas] + [l['y1'] for l in Ls if 690 < l['y0'] < 760], default=730)
    ys = (789.7 + tope) / 2 + 2
    M.grad(c_rect(IZQ, ys - .42, DER - IZQ, .85), [(0, ORO), (.3, hx('#6f69a3')), (1, bg)], IZQ, 0, DER, 0); h('Línea de escáner bajo la marca')
    M.rell(c_rombo(IZQ, ys, X(1.06)), ORO); h('Rombo de oro al inicio de la línea')
    # fichas de las semanas
    if fichas:
        yt = fichas[0]['caja'][3] + (ys - fichas[0]['caja'][3]) * .45
        M.linea(IZQ, yt, DER, yt, LILA, X(.3), raya=(3, 3), al=.45); h('Línea de trazos que une las fichas')
        for f in fichas:
            x0, y0, x1, y1 = f['caja']; w, hh, r = f['w'], f['h'], f['r']; clara = HX(f['rell']) == '#7c6afd'
            L = e.lienzo(); L.rell(c_rect(x0 + 3, y0 - 3, w, hh, r), NEG, al=.26); h('Sombra dura en las fichas')
            if clara:
                L.traz(c_rect(x0 - .75, y0 - .75, w + 1.5, hh + 1.5, r + .75), ORO, 1.5); h('Ficha destacada con aro de oro')
            e.bajo(f, L)
            e.relleno(f, paradas=[(0, hx('#8f7fff')), (1, hx('#6b57f0'))] if clara else [(0, hx('#3a2f7e')), (1, hx('#271e5a'))], coords=(x0, y1, x0 + w * .4, y0)); h('Fichas con degradado')
            L = e.lienzo()
            if not clara:
                L.traz(c_rect(x0 + .38, y0 + .38, w - .75, hh - .75, max(r - .38, 0)), LILA, .75, al=.34)
            L.grad(c_rect(x0 + 11, y1 - 2.2, w * .42, 2.2, 1.5, (0, 0, 1, 1)), [(0, ORO), (1, hx('#8f7fff') if clara else hx('#372c78'))], x0 + 11, 0, x0 + 11 + w * .42, 0); h('Filo de oro en las fichas')
            if libre(P, (x1 - 14, y0 + 4, x1 - 4, y0 + 14), f):
                L.traz(c_esquinera(x1 - 5, y0 + 5, 8, 3), LILA, 1.3, al=.7); h('Esquinera en las fichas')
            e.sobre(f, L)
        for f in F[1:]:
            if f['tipo'] == 'redondo' and HX(f['rell']) == '#d3a329' and f['h'] < 22 and f['caja'][1] > 600:
                x0, y0, x1, y1 = f['caja']; e.relleno(f, paradas=[(0, hx('#d3a329')), (1, ORO)])
                L = e.lienzo(); L.traz(c_rect(x0 - .75, y0 - .75, f['w'] + 1.5, f['h'] + 1.5, f['r'] + .75), ORO, 1.5, al=.35); e.bajo(f, L); h('Sello «Empieza aquí» con degradado y aro')
    # línea de tiempo
    lt = next((f for f in F if f['tipo'] == 'linea' and f['lw'] >= 3 and f['w'] > 300 and f['caja'][1] > 600), None)
    if lt:
        x0, y0, x1, y1 = lt['caja']; yc = (y0 + y1) / 2
        e.trazo(lt, paradas=[(0, hx('#4b3fae')), (.5, VIO), (1, ORO)], coords=(x0, 0, x1, 0)); h('Línea de tiempo en degradado de violeta a oro')
        nodos = [f for f in F if f['tipo'] == 'circulo' and 'f' in f['modo'] and f['w'] >= 12 and abs((f['caja'][1] + f['caja'][3]) / 2 - yc) < 2]
        for f in nodos:
            cx = (f['caja'][0] + f['caja'][2]) / 2; rr = f['w'] / 2; L = e.lienzo()
            if HX(f['rell']) == '#d3a329':
                L.rell(c_circ(cx, yc, rr + 4.5), ORO, al=.26); L.traz(c_circ(cx, yc, rr + 8), ORO, .6, raya=(1.5, 1.5), al=.5)
                e.relleno(f, paradas=[(0, ORO), (1, hx('#d3a329'))], coords=(cx - rr, yc + rr, cx + rr, yc - rr)); h('Nodo final en oro con doble halo')
            else:
                L.rell(c_circ(cx, yc, rr + 3.5), VIO, al=.24); h('Nodos de la línea de tiempo con halo')
            e.bajo(f, L)
        paso = (x1 - x0) / 12
        for m in range(1, 12):
            if m not in (3, 6):
                M.rell(c_rect(x0 + paso * m - .35, yc - 6.6, .7, 3.4), LILA, al=.55)
        h('Marcas de los doce meses bajo la línea de tiempo')
    # etiqueta, título y entradilla
    etq = next((l for l in Ls if es_etiqueta(l) and 500 < l['y0'] < 600 and l['x0'] < 50), None)
    if etq:
        t = bloque_de(P, etq)
        if t:
            e.texto_color(t, ORO)
        xa = etq['x1'] + 6; yy = etq['y0'] + etq['tam'] * .42
        if DER - xa > 30:
            M.grad(c_rect(xa, yy - .38, DER - xa, .75), [(0, hx('#c9a743')), (1, bg)], xa, 0, DER, 0)
        h('Etiqueta en oro con línea de luz')
    tits = sorted((l for l in Ls if l['tam'] > 40), key=lambda l: -l['y0'])
    if tits:
        ult = tits[-1]; M.grad(c_rect(IZQ, ult['y0'] - 5.2, X(34), 2.5, 1.25), [(0, ORO), (.6, VIO), (1, bg)], IZQ, 0, IZQ + X(34), 0); h('Trazo de luz bajo el título')
        yy = tits[0]['y0'] + tits[0]['tam'] * .5
        M.rell(c_rombo(RAIL, yy, X(1.35) + 2), ORO, al=.3); M.rell(c_rombo(RAIL, yy, X(1.35)), ORO); h('Rombo de oro del título sobre el carril')
        subs = [l for l in Ls if abs(l['tam'] - 13.5) < .3 and l['y0'] < ult['y0'] and l['y0'] > ult['y0'] - 120]
        if subs:
            ya = min(l['y0'] for l in subs) + 2; yb = max(l['y1'] for l in subs) - 2
            M.grad(c_rect(X(12.6) - .85, ya, 1.7, yb - ya, .85), [(0, hx('#3d3350')), (1, ORO)], 0, ya, 0, yb); h('Filete de oro junto a la entradilla')
    # índice
    ind = next((f for f in F[1:] if f['tipo'] == 'redondo' and 'f' in f['modo'] and f['w'] > 480 and f['h'] > 100), None)
    if ind:
        x0, y0, x1, y1 = ind['caja']; w, hh, r = ind['w'], ind['h'], ind['r']
        L = e.lienzo(); L.rell(c_rect(x0 + 4, y0 - 4, w, hh, r), NEG, al=.26); e.bajo(ind, L)
        e.relleno(ind, paradas=[(0, hx('#3b3083')), (.45, hx('#2a2060'))], coords=(x0, y1, x0 + w * .8, y1 - w * .37)); h('Luz en diagonal en el índice')
        L = e.lienzo(); L.traz(c_rect(x0 + .38, y0 + .38, w - .75, hh - .75, max(r - .38, 0)), LILA, .75, al=.36); h('Índice con borde claro y sombra dura')
        L.grad(c_rect(x0 + 16, y1 - 2.2, w * .3, 2.2, 1.5, (0, 0, 1, 1)), [(0, ORO), (1, hx('#3b3083'))], x0 + 16, 0, x0 + 16 + w * .3, 0)
        if libre(P, (x1 - 16, y0 + 5, x1 - 5, y0 + 16), ind):
            L.traz(c_esquinera(x1 - 6, y0 + 6, 9, 3), ORO, 1.3, al=.8)
        h('Filo y esquinera de oro en el índice'); e.sobre(ind, L)
        for f in F:
            if f['tipo'] == 'linea' and dentro(f['caja'], ind['caja']) and f['lw'] < 1:
                e.trazo(f, color=hx('#4f4496'), raya=(2, 2)); h('Separadores de trazos en el índice')
        for l in lineas_en(P, ind['caja']):
            t = bloque_de(P, l)
            if not t:
                continue
            if es_etiqueta(l) or l['t'].startswith('DENTRO'):
                e.texto_color(t, ORO); h('Rótulo del índice en oro')
            elif re.fullmatch(r'\d\d', l['t']):
                e.texto_color(t, ORO); h('Números del índice en oro')
            elif l['t'].startswith('pág.'):
                Lz = e.lienzo(); Lz.rell(c_rect(l['x0'] - 5.5, l['y0'] - 1.2, l['x1'] - l['x0'] + 11, l['y1'] - l['y0'] + 2.4, 7), LILA, al=.17)
                e.en(t['i_bt'], Lz, t['ctm'], True); e.texto_color(t, hx('#e8e5fb')); h('Páginas del índice en píldora')
    meta = next((l for l in Ls if l['t'].startswith('Pelayo') and l['y0'] < 400), None)
    if meta:
        M.rell(c_rect(X(12.6) - .85, meta['y0'], 1.7, meta['tam'] * 1.25, .85), LILA, al=.6); h('Filete junto a la firma')
    e.tras_fondo(M)


# ------------------------------------------------------------------ página final
def cierre(e, P):
    F = P['formas']; p = PAL['Z']; bg, fx = p['bg'], p['fx']; h = e.hecho; Ls = P['lineas']; M = e.lienzo()
    for f in F:
        if f['modo'] == 's' and f['lw'] > 20:
            e.trazo(f, color=ORO); h('Aro grande en oro')
    com = next((t for t in P['textos'] if t['tam'] > 100), None)
    if com:
        e.texto_color(com, ORO, al=.92); h('Comillas en oro')
        cl = next((l for l in Ls if l['tam'] > 100), None)
        xa = (cl['x1'] if cl else com['x'] + 60) + 10; yy = com['y'] + com['tam'] * .57
        M.grad(c_rect(xa, yy - .55, X(34), 1.1), [(0, ORO), (1, bg)], xa, 0, xa + X(34), 0); h('Línea de oro junto a las comillas')
    for g in P['imgs']:
        if g['caja'][3] < 45 or str(e.ops[g['i'] + 1].operator) != 'Q':
            continue
        r = caja_de_imagen(e, g)
        if r is None:
            continue
        x0, y0, x1, y1 = g['caja']
        L = e.lienzo(); L.rell(c_rect(x0 + 4, y0 - 4, x1 - x0, y1 - y0, r), NOCHE, al=.42); e.en(g['iq'], L, g['ctm_fuera'], True)
        L = e.lienzo(); L.traz(c_rect(x0, y0, x1 - x0, y1 - y0, r), BL, 1, al=.6); e.en(g['i'] + 1, L, g['ctm_fuera'], False); h('Ilustración con aro blanco y sombra dura')
    gordas = sorted((l for l in Ls if abs(l['tam'] - 24) < .6), key=lambda l: -l['y0'])
    blancas = [l for l in gordas if l['col'] and l['col'][2] > .9]; oro = [l for l in gordas if l not in blancas]
    if blancas:
        yy = blancas[0]['y0'] + 12; M.rell(c_circ(RAIL, yy, X(.9)), bg); M.traz(c_circ(RAIL, yy, X(.9)), BL, X(.4), al=.85); h('Nodos de las frases sobre el carril')
    if oro:
        yy = oro[0]['y0'] + 12; M.rell(c_rombo(RAIL, yy, X(1.35) + 2), ORO, al=.3); M.rell(c_rombo(RAIL, yy, X(1.35)), ORO); h('Rombo de oro en la frase clave')
        M.grad(c_rect(IZQ, oro[-1]['y0'] - 6.2, X(32), 2.5, 1.25), [(0, ORO), (1, bg)], IZQ, 0, IZQ + X(32), 0); h('Trazo de oro bajo la frase clave')
    lista = next((f for f in F[1:] if f['tipo'] == 'redondo' and 'f' in f['modo'] and f['w'] > 480 and f['h'] > 80), None)
    if lista:
        x0, y0, x1, y1 = lista['caja']; w, hh, r = lista['w'], lista['h'], lista['r']
        L = e.lienzo(); L.rell(c_rect(x0 + 4, y0 - 4, w, hh, r), NOCHE, al=.38); e.bajo(lista, L)
        e.relleno(lista, paradas=[(0, hx('#5b46c4')), (.45, hx('#4631ae'))], coords=(x0, y1, x0 + w * .8, y1 - w * .37)); h('Luz en diagonal en la lista')
        L = e.lienzo(); L.traz(c_rect(x0 + .5, y0 + .5, w - 1, hh - 1, max(r - .5, 0)), BL, 1, al=.3); h('Lista con aro claro y sombra dura')
        L.grad(c_rect(x0 + 16, y1 - 2.2, w * .3, 2.2, 1.5, (0, 0, 1, 1)), [(0, ORO), (1, hx('#5b46c4'))], x0 + 16, 0, x0 + 16 + w * .3, 0); h('Filo de oro en la lista')
        if libre(P, (x1 - 16, y0 + 5, x1 - 5, y0 + 16), lista):
            L.traz(c_esquinera(x1 - 6, y0 + 6, 9, 3), ORO, 1.3, al=.85); h('Esquinera de oro en la lista')
        e.sobre(lista, L)
        for f in F:
            if f['tipo'] == 'linea' and f['w'] > 300 and dentro(f['caja'], lista['caja']) and f['lw'] < 1:
                e.trazo(f, raya=(2, 2)); h('Separadores de trazos en la lista')
        for f in F:
            if f['clip'] and abs(f['w'] - 16) < 1 and abs(f['h'] - 16) < 1 and dentro(f['caja'], lista['caja']):
                a, b = f['caja'][0], f['caja'][1]
                L = e.lienzo(); L.traz(c_rect(a - 2.4, b - 2.4, 20.8, 20.8, 7.2), BL, 3, al=.16); e.bajo(f, L); h('Casillas con halo, vacías para marcar')
        et = next((l for l in Ls if es_etiqueta(l) and y1 < l['y0'] < y1 + 30), None)
        if et:
            t = bloque_de(P, et)
            if t:
                e.texto_color(t, ORO); h('Etiqueta de la lista en oro')
            xa = et['x1'] + 6; yy = et['y0'] + et['tam'] * .42
            M.grad(c_rect(xa, yy - .38, DER - xa, .75), [(0, hx('#b5a8f1')), (1, bg)], xa, 0, DER, 0); h('Línea de luz tras la etiqueta de la lista')
        firma = next((l for l in Ls if 60 < l['y0'] < y0 - 8 and l['x0'] < 50), None)
        if firma:
            fl = [l for l in Ls if 60 < l['y0'] < y0 - 8 and l['x0'] < 50]
            ya = min(l['y0'] for l in fl); yb = max(l['y1'] for l in fl)
            M.grad(c_rect(X(12.6) - .85, ya, 1.7, yb - ya, .85), [(0, hx('#6f55d2')), (1, ORO)], 0, ya, 0, yb); h('Filete de oro junto a la firma')
    e.tras_fondo(M)


# ------------------------------------------------------------------ todo junto
def aplica(antes, despues, detalle=False):
    pdf, Ps = A.paginas(antes); total = len(Ps); cuenta = []
    for P in Ps:
        tipo = tipo_pagina(P); e = Edicion(pdf, P)
        marco(e, P['n'], total, tipo); pie(e, P, tipo)
        if tipo == 'C':
            frase(e, P); cabecera(e, P); cuerpo(e, P)
        elif tipo == 'P':
            portada(e, P)
        else:
            cierre(e, P)
        e.aplica(); cuenta.append((tipo, list(e.hechas)))
    pdf.save(despues, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(os.path.basename(despues), ' '.join(f'p{i + 1}:{len(c)}' for i, (_, c) in enumerate(cuenta)), '· mínimo', min(len(c) for _, c in cuenta), '·', os.path.getsize(despues) // 1024, 'KB')
    if detalle:
        for i, (t, c) in enumerate(cuenta):
            print(f'  pág. {i + 1} ({t}), {len(c)}: ' + '; '.join(c[34:] if len(c) > 34 else c))
    return cuenta


def texto(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    return [re.sub(r'\s+', ' ', subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout).strip() for i in range(1, n + 1)]


def enlaces(ruta):
    with pikepdf.open(ruta) as pdf:
        return [[(str(a.get('/A', {}).get('/URI', '')), [round(float(v), 1) for v in a['/Rect']]) for a in (p.get('/Annots') or [])] for p in pdf.pages]


if __name__ == '__main__':
    if sys.argv[1] == 'aplica':
        aplica(sys.argv[2], sys.argv[3], len(sys.argv) > 4)
    else:
        a, d = texto(sys.argv[2]), texto(sys.argv[3]); dif = [i + 1 for i, (x, y) in enumerate(zip(a, d)) if x != y]
        ea, ed = enlaces(sys.argv[2]), enlaces(sys.argv[3])
        ok = len(a) == len(d) and not dif and ea == ed
        print(os.path.basename(sys.argv[3]), f'{len(a)} y {len(d)} páginas ·', 'MISMO TEXTO' if len(a) == len(d) and not dif else f'CAMBIA el texto en las páginas {dif}',
              f'· {sum(len(x.split()) for x in d)} palabras ·', f'{sum(len(x) for x in ed)} enlaces,', 'los mismos y en el mismo sitio' if ea == ed else 'DISTINTOS')
        sys.exit(0 if ok else 1)
