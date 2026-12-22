#!/usr/bin/env python3
"""Diseno 2 de las laminas de los carruseles de enero de 2027: 20 mejoras visuales por lamina, sin tocar el texto.
Lo usan los cuatro genera.py (una copia de este archivo en la carpeta de cada carrusel):
    import lam2; lam2.conf(LOBO_B, LOBO_M, IMG, FONDO, CIFRA, 'gotas')
    S['Main'] = (titulo, lam2.portada(...)); S['02-...'] = (titulo, lam2.clara(...)); S['10-...'] = (titulo, lam2.cierre(...))
El motivo de cada carrusel es el de su boletin: casillas (10/1), cinta (17/1), discos (24/1), gotas (31/1).
Nada de lo que se anade aqui lleva texto: son formas con aria-hidden. La lista numerada de mejoras, en el LEEME."""
V = '#6B21A8'; V2 = '#3F1070'; LILA = '#E9DDFB'; TINTA = '#131118'; ORO = '#FFB347'; ORO2 = '#D98A1F'
C = {'img': {}, 'fondo': {}, 'cifra': {}, 'motivo': 'gotas', 'lobo_b': '', 'lobo_m': ''}
AJ = {}   # ajustes por lamina: AJ['05'] = {'arriba': 4, 'abajo': -10, 'encaje': 'center bottom', 'marca': -1}

def conf(lobo_b, lobo_m, img, fondo, cifra, motivo, ajustes=None):
    C.update(lobo_b=lobo_b, lobo_m=lobo_m, img=img, fondo=fondo, cifra=cifra or {}, motivo=motivo); AJ.clear(); AJ.update(ajustes or {})

RAIZ = lambda fondo, color: f'width: 1080px; height: 1350px; box-sizing: border-box; padding: 56px 64px 46px; display: flex; flex-direction: column; background: {fondo}; color: {color}; font-family: Archivo, Arial, sans-serif; white-space: nowrap; position: relative; overflow: hidden'
SVG = lambda px, dentro, vb='0 0 24 24': f'<svg aria-hidden="true" width="{px}" height="{px}" viewBox="{vb}" fill="none" style="flex: none; display: block">{dentro}</svg>'
CHECK = lambda px, col: SVG(px, f'<path d="M4.5 12.5l5 5 10-11" stroke="{col}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
FLECHA = lambda px, col: SVG(px, f'<path d="M4 12h15M13 6l6 6-6 6" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
PLAY = lambda px, col: SVG(px, f'<path d="M8 5.5v13a1 1 0 0 0 1.53.85l10.4-6.5a1 1 0 0 0 0-1.7L9.53 4.65A1 1 0 0 0 8 5.5z" fill="{col}"/>')
HOJA = lambda px, col: SVG(px, f'<path d="M6.5 3h7.2L18.5 7.8V19a2 2 0 0 1-2 2h-10a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" stroke="{col}" stroke-width="2"/><path d="M13.5 3.2V8h4.8M8.3 12.6h7.2M8.3 16.4h5" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
ESTRELLA = lambda px, col: SVG(px, f'<path d="M12 0C12.9 7.2 16.8 11.1 24 12 16.8 12.9 12.9 16.8 12 24 11.1 16.8 7.2 12.9 0 12 7.2 11.1 11.1 7.2 12 0Z" fill="{col}"/>')

def glifo(px, col, tinta):
    """El dibujo pequeno del tema del carrusel, para la etiqueta."""
    m = C['motivo']
    if m == 'casillas': d = f'<rect x="2.5" y="2.5" width="19" height="19" rx="5.5" fill="{col}"/><path d="M7.2 12.6l3.3 3.3 6.4-7.3" stroke="{tinta}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
    elif m == 'cinta': d = f'<rect x="1.5" y="6.5" width="21" height="11" rx="3" fill="{col}"/><path d="M6 6.8v4.4M9.9 6.8v6.4M13.8 6.8v4.4M17.7 6.8v6.4" stroke="{tinta}" stroke-width="1.9" stroke-linecap="round"/>'
    elif m == 'discos': d = f'<rect x="1.5" y="6" width="5" height="12" rx="2.3" fill="{col}"/><rect x="17.5" y="6" width="5" height="12" rx="2.3" fill="{col}"/><rect x="6" y="10.4" width="12" height="3.2" rx="1.6" fill="{col}"/>'
    else: d = f'<path d="M12 2.2c3.7 4.7 6.3 8 6.3 11.4a6.3 6.3 0 1 1-12.6 0c0-3.4 2.6-6.7 6.3-11.4z" fill="{col}"/>'
    return SVG(px, d)

def forma(oscuro):
    """La forma grande y tenue del tema, en la esquina de arriba a la derecha (en las oscuras, dentro del aro)."""
    c = (lambda a: f'rgba(255,255,255,{a})') if oscuro else (lambda a: f'rgba(107,33,168,{a})'); m = C['motivo']; a1, a2 = ('0.06', '0.09') if oscuro else ('0.055', '0.08')
    caja = lambda x, y, w, h, extra: f'<div aria-hidden="true" style="position: absolute; right: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; {extra}"></div>'
    if m == 'casillas': return caja(-70, -96, 250, 250, f'border-radius: 62px; border: 30px solid {c(a1)}; transform: rotate(-12deg)') + caja(150, 64, 96, 96, f'border-radius: 26px; background: {c(a1)}; transform: rotate(-12deg)')
    if m == 'cinta': return caja(-150, -150, 420, 420, f'border-radius: 50%; border: 30px solid {c(a1)}') + caja(-70, -70, 260, 260, f'border-radius: 50%; border: 22px solid {c(a2)}') + caja(-6, -6, 132, 132, f'border-radius: 50%; border: 16px solid {c(a1)}')
    if m == 'discos': return caja(-170, -170, 470, 470, f'border-radius: 50%; border: 64px solid {c(a1)}') + caja(-36, -36, 202, 202, f'border-radius: 50%; border: 8px solid {c(a2)}') + caja(34, 34, 62, 62, f'border-radius: 50%; background: {c(a2)}')
    return caja(-120, -130, 330, 330, f'border-radius: 50%; background: {c(a1)}') + caja(196, 150, 96, 96, f'border-radius: 50%; background: {c(a1)}') + caja(306, 262, 44, 44, f'border-radius: 50%; background: {c(a2)}')

def esquina(oscuro):
    return forma(oscuro) + orbita(oscuro)

RGB = lambda h: ','.join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))
TINTA2 = lambda oscuro, a: f'rgba(255,255,255,{a})' if oscuro else f'rgba(107,33,168,{a})'

def rejilla(fondo, oscuro):
    """Rejilla tecnica fina tras el titular: se desvanece hacia abajo y hacia la izquierda, y no llega al objeto."""
    c = TINTA2(oscuro, '0.085' if oscuro else '0.075'); f = RGB(fondo)
    caja = 'position: absolute; left: 0; top: 0; width: 1080px; height: 540px'
    return (f'<div aria-hidden="true" style="{caja}; background-image: linear-gradient({c} 2px, transparent 2px), linear-gradient(90deg, {c} 2px, transparent 2px); background-size: 60px 60px; background-position: 4px 8px"></div>'
            f'<div aria-hidden="true" style="{caja}; background: linear-gradient(to bottom, rgba({f},0) 0%, rgba({f},0.55) 55%, rgb({f}) 100%)"></div>'
            f'<div aria-hidden="true" style="{caja}; background: linear-gradient(to right, rgb({f}) 0%, rgba({f},0.75) 30%, rgba({f},0) 78%)"></div>')

def orbita(oscuro):
    """Anillo de trazos alrededor de la esquina, con un satelite de oro en el margen derecho."""
    r, cx, cy, sx, sy = (470, 950, 130, 1032, 593) if oscuro else (330, 950, 130, 1035, 449)
    return (f'<div aria-hidden="true" style="position: absolute; left: {cx - r}px; top: {cy - r}px; width: {2 * r}px; height: {2 * r}px; box-sizing: border-box; border-radius: 50%; border: 3px dashed {TINTA2(oscuro, "0.24" if oscuro else "0.20")}"></div>'
            f'<div aria-hidden="true" style="position: absolute; left: {sx - 9}px; top: {sy - 9}px; width: 18px; height: 18px; border-radius: 50%; background: {ORO}; box-shadow: 0 0 0 5px rgba(255,179,71,0.28), 0 0 22px 4px rgba(255,179,71,0.75)"></div>')

AURORA = lambda a: f'<div aria-hidden="true" style="position: absolute; right: -240px; top: -300px; width: 760px; height: 660px; background: radial-gradient(closest-side, rgba(255,179,71,{a}) 0%, rgba(255,179,71,0) 100%)"></div>'

def margenes(oscuro):
    """Carril vertical en el margen izquierdo y regla de marcas en el derecho (solo en la zona de los textos)."""
    a, b = TINTA2(oscuro, '0.42'), TINTA2(oscuro, '0')
    return (f'<div aria-hidden="true" style="position: absolute; left: 31px; top: 158px; width: 3px; height: 372px; border-radius: 3px; background: linear-gradient(to bottom, {a} 0%, {a} 62%, {b} 100%)"></div>'
            f'<div aria-hidden="true" style="position: absolute; right: 22px; top: 190px; width: 12px; height: 220px; background: repeating-linear-gradient(to bottom, {TINTA2(oscuro, "0.34")} 0 3px, transparent 3px 14px)"></div>'
            f'<div aria-hidden="true" style="position: absolute; right: 22px; top: 190px; width: 24px; height: 220px; background: repeating-linear-gradient(to bottom, {TINTA2(oscuro, "0.50")} 0 3px, transparent 3px 70px)"></div>')

BASE = lambda oscuro: f'<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 8px; background: {"linear-gradient(90deg, rgba(255,179,71,0) 0%, " + ORO + " 50%, rgba(255,179,71,0) 100%)" if oscuro else "linear-gradient(90deg, " + V2 + " 0%, " + V + " 38%, " + ORO + " 72%, " + V + " 100%)"}"></div>'
CRUZ = lambda col, lado: f'<span style="position: absolute; {lado}: -41px; top: -5px">{SVG(18, f"<path d=\"M12 2v20M2 12h20\" stroke=\"{col}\" stroke-width=\"3.4\" stroke-linecap=\"round\"/>")}</span>'
ROMBO = f'<span aria-hidden="true" style="position: absolute; left: -39px; top: 0.4em; width: 14px; height: 14px; background: {ORO}; transform: rotate(45deg); box-shadow: 0 0 0 4px rgba(255,179,71,0.26), 0 0 18px 3px rgba(255,179,71,0.8)"></span>'
NODO = lambda fondo, col: f'<span aria-hidden="true" style="position: absolute; left: -39px; top: 15px; width: 8px; height: 8px; border-radius: 50%; border: 3px solid {col}; background: {fondo}"></span>'
VISOR = lambda oscuro: (f'<span style="position: absolute; left: 40px; top: 18px; width: 46px; height: 46px; box-sizing: border-box; border-left: 4px solid {TINTA2(oscuro, "0.46")}; border-top: 4px solid {TINTA2(oscuro, "0.46")}; border-radius: 12px 0 0 0"></span><span style="position: absolute; left: 34px; top: 12px; width: 10px; height: 10px; border-radius: 3px; background: {ORO}; box-shadow: 0 0 12px 2px rgba(255,179,71,0.7)"></span>'
                         f'<span style="position: absolute; right: 40px; top: 18px; width: 46px; height: 46px; box-sizing: border-box; border-right: 4px solid {TINTA2(oscuro, "0.46")}; border-top: 4px solid {TINTA2(oscuro, "0.46")}; border-radius: 0 12px 0 0"></span>')
GALONES = lambda col: '<span aria-hidden="true" style="display: flex; margin: 0 -4px 0 -2px">' + ''.join(SVG(15, f'<path d="M8 5l8 7-8 7" stroke="{col}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>') for o in ('0.3', '0.6', '0.95')) + '</span>'
ESQUINAS = f'<span aria-hidden="true" style="position: absolute; right: -13px; top: -13px; width: 42px; height: 42px; box-sizing: border-box; border-top: 4px solid {ORO}; border-right: 4px solid {ORO}; border-radius: 0 18px 0 0"></span><span aria-hidden="true" style="position: absolute; left: -13px; bottom: -13px; width: 42px; height: 42px; box-sizing: border-box; border-bottom: 4px solid {V}; border-left: 4px solid {V}; border-radius: 0 0 0 18px"></span>'
FILO = f'<span aria-hidden="true" style="position: absolute; left: 58px; top: 0; width: 44%; height: 5px; border-radius: 0 0 5px 5px; background: linear-gradient(90deg, {V} 0%, {ORO} 62%, rgba(255,179,71,0) 100%)"></span>'
RAYAS = f'<span aria-hidden="true" style="position: absolute; right: 74px; top: -8px; width: 92px; height: 15px; border-radius: 5px; background: repeating-linear-gradient(135deg, {ORO} 0 8px, {V2} 8px 16px); box-shadow: 0 0 0 3px #FFFFFF"></span>'

LUZ = lambda a: f'<div aria-hidden="true" style="position: absolute; left: -260px; top: -300px; width: 900px; height: 820px; background: radial-gradient(closest-side, rgba(255,255,255,{a}) 0%, rgba(255,255,255,0) 100%)"></div>'
PIE_LILA = '<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 300px; background: linear-gradient(to top, rgba(107,33,168,0.11) 0%, rgba(107,33,168,0) 100%)"></div>'
ANILLO = '<div aria-hidden="true" style="position: absolute; right: -230px; top: -230px; width: 720px; height: 720px; border-radius: 50%; border: 90px solid rgba(255,255,255,0.06)"></div><div aria-hidden="true" style="position: absolute; right: -278px; top: -278px; width: 816px; height: 816px; box-sizing: border-box; border-radius: 50%; border: 3px solid rgba(255,179,71,0.55); box-shadow: 0 0 26px rgba(255,179,71,0.45), inset 0 0 26px rgba(255,179,71,0.22)"></div>'

def pista(n, oscuro):
    """Diez tramos: los pasados, llenos; el de esta lamina, en oro."""
    s = ''
    for i in range(1, 11):
        col = ORO if i == n else ('rgba(255,255,255,0.62)' if oscuro else V) if i < n else ('rgba(255,255,255,0.17)' if oscuro else 'rgba(107,33,168,0.15)')
        s += f'<div style="flex: 1 1 0; height: 8px; border-radius: 8px; background: {col}{"; box-shadow: 0 0 0 4px rgba(255,179,71,0.26), 0 0 20px 3px rgba(255,179,71,0.8)" if i == n else ""}"></div>'
    return f'<div aria-hidden="true" style="display: flex; gap: 10px; margin-top: 18px; position: relative">{s}{CRUZ(TINTA2(oscuro, "0.55"), "left")}{CRUZ(TINTA2(oscuro, "0.55"), "right")}</div>'

def cabecera(n, oscuro=False):
    lobo, col, ficha, cont = (C['lobo_b'], '#FFFFFF', 'background: rgba(255,255,255,0.13); box-shadow: 0 0 0 2px rgba(255,255,255,0.26)', 'color: #FFFFFF; background: rgba(255,255,255,0.13); box-shadow: 0 0 0 2px rgba(255,255,255,0.24)') if oscuro else (C['lobo_m'], V2, 'background: #FFFFFF; box-shadow: 0 0 0 2px rgba(107,33,168,0.16), 0 8px 14px -8px rgba(63,16,112,0.45)', f'color: {V2}; background: #FFFFFF; box-shadow: 0 0 0 2px rgba(107,33,168,0.14)')
    return f"""<div style="display: flex; align-items: center; justify-content: space-between; position: relative">
<div style="display: flex; align-items: center; gap: 16px; font-size: 26px; font-weight: 800; letter-spacing: -0.005em; color: {col}"><span aria-hidden="true" style="flex: none; width: 54px; height: 54px; border-radius: 50%; {ficha}; display: flex; align-items: center; justify-content: center"><img src="{lobo}" alt="" style="width: 30px; height: 35px"></span>Fuerza Basada en Evidencia</div>
<div style="font-size: 24px; font-weight: 800; font-variant-numeric: tabular-nums; {cont}; border-radius: 999px; padding: 9px 22px">{n} / 10</div>
</div>
{pista(n, oscuro)}"""

def objeto(k, arriba=10, abajo=-16, encaje='center bottom', oscuro=False):
    """El objeto de arcilla ocupa todo el hueco que dejan los textos, a sangre por los lados. Sin imagen todavia, la cifra de la lamina."""
    a = AJ.get(k, {}); arriba, abajo, encaje = a.get('arriba', arriba), a.get('abajo', abajo), a.get('encaje', encaje)
    if k in C['img']: return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; margin: {arriba}px -64px {abajo}px; position: relative"><img src="{C["img"][k]}" alt="" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: contain; object-position: {encaje}">{VISOR(oscuro)}</div>'
    t = C['cifra'][k]; px = 300 if len(t) <= 3 else 230 if len(t) <= 6 else 168
    return f'<div aria-hidden="true" style="flex: 1 1 0; min-height: 0; display: flex; align-items: center; justify-content: center; font-size: {px}px; line-height: 1; font-weight: 900; letter-spacing: -0.04em; color: {"rgba(255,255,255,0.14)" if oscuro else "rgba(107,33,168,0.16)"}">{t}</div>'

def marca(h1, cual, oscuro=False):
    """Rotulador de oro bajo una linea del titular (en las oscuras, un subrayado). El texto no cambia: solo se envuelve la linea."""
    if cual is None: return h1
    ls = h1.split('<br>'); i = cual % len(ls)
    g, alto, y = (f'linear-gradient(90deg, {ORO} 0%, rgba(255,179,71,0.30) 100%)', '11%', '93%') if oscuro else ('linear-gradient(90deg, rgba(255,179,71,0.88) 0%, rgba(255,205,130,0.42) 100%)', '34%', '86%')
    ls[i] = f'<span style="background-image: {g}; background-repeat: no-repeat; background-size: 100% {alto}; background-position: 0 {y}; padding: 0 10px 0 6px; margin: 0 -10px 0 -6px; border-radius: 8px">{ls[i]}</span>'
    return '<br>'.join(ls)

def etiqueta(t, oscuro, arriba):
    col, fondo, gl, somb = (V2, 'linear-gradient(120deg, #F5EDFF 0%, #DCCBFA 100%)', glifo(28, V, LILA), 'inset 0 0 0 2px rgba(107,33,168,0.18), 5px 6px 0 rgba(30,6,60,0.45)') if oscuro else ('#FFFFFF', f'linear-gradient(120deg, {V} 0%, #8E42D8 100%)', glifo(28, ORO, V2), 'inset 0 0 0 2px rgba(255,255,255,0.24), 5px 6px 0 rgba(63,16,112,0.24)')
    return f'<div style="margin-top: {arriba}px; align-self: flex-start; display: flex; align-items: center; gap: 12px; font-size: 24px; font-weight: 800; letter-spacing: 0.14em; color: {col}; background: {fondo}; border-radius: 999px; padding: 10px 24px 10px 16px; box-shadow: {somb}; position: relative">{gl}{t}<span aria-hidden="true" style="position: absolute; right: -26px; top: -20px">{ESTRELLA(34, ORO)}</span></div>'

def desliza(oscuro):
    fondo, col = ('#FFFFFF', V2) if oscuro else (V, '#FFFFFF')
    return f'<span style="display: flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 800; color: {col}; background: {fondo}; border-radius: 999px; padding: 7px 7px 7px 24px; box-shadow: inset 0 0 0 2px {"rgba(107,33,168,0.16)" if oscuro else "rgba(255,255,255,0.26)"}, 0 12px 20px -12px rgba(30,6,60,0.7), 0 0 26px {"rgba(255,255,255,0.30)" if oscuro else "rgba(107,33,168,0.38)"}">Desliza{GALONES(col)}<span aria-hidden="true" style="flex: none; width: 40px; height: 40px; border-radius: 50%; background: {ORO}; display: flex; align-items: center; justify-content: center">{FLECHA(24, V2)}</span></span>'

def ficha(icono):
    """El cuadrado del icono de la tarjeta: degradado, aro y sombra. El de aviso (!), en oro."""
    oro = icono == '!'
    aro = f'<span style="position: absolute; left: -11px; top: -11px; right: -11px; bottom: -11px; border: 2px dashed {"rgba(245,160,36,0.75)" if oro else "rgba(107,33,168,0.38)"}; border-radius: 27px"></span>'
    est = f'position: relative; flex: none; width: 68px; height: 68px; border-radius: 20px; background: {"linear-gradient(145deg, #FFCB78 0%, #F5A024 100%)" if oro else "linear-gradient(145deg, #8E42D8 0%, #58179A 100%)"}; box-shadow: 0 0 0 5px {"#FFF0D9" if oro else "#F1E6FD"}, 0 14px 18px -10px rgba(63,16,112,0.7); display: flex; align-items: center; justify-content: center'
    if icono == 'check': return f'<div aria-hidden="true" style="{est}">{CHECK(42, "#FFFFFF")}{aro}</div>'
    if icono == 'play': return f'<div aria-hidden="true" style="{est}">{PLAY(40, "#FFFFFF")}{aro}</div>'
    return f'<div aria-hidden="true" style="{est}; color: {"#2A1803" if oro else "#FFFFFF"}; font-size: 40px; font-weight: 900">{icono}{aro}</div>'

BANDA = f'<div aria-hidden="true" style="position: absolute; left: 0; top: 30px; bottom: 30px; width: 9px; border-radius: 0 9px 9px 0; background: linear-gradient(180deg, {V} 0%, {V} 50%, {ORO} 100%)"></div>'
PUNTOS = '<div aria-hidden="true" style="height: 0; border-top: 4px dotted rgba(107,33,168,0.24); margin: 14px 0 0"></div>'
ROTULO = lambda t: f'<div style="display: flex; align-items: center; gap: 10px; font-size: 21px; font-weight: 800; letter-spacing: 0.14em; color: {V}"><span aria-hidden="true" style="flex: none; width: 22px; height: 6px; border-radius: 6px; background: {ORO}"></span>{t}</div>'

def clara(n, etiq, h1, cuerpo, rotulo, regla, estudio, cita, icono='check', nota='', h1px=96):
    k = f'{n:02d}'; a = AJ.get(k, {})
    nt = f'<div style="margin-top: 12px; font-size: 24px; line-height: 1.3; font-weight: 700; color: {V2}; background: #F5EDFE; border-left: 6px solid {V}; border-radius: 4px 16px 16px 4px; padding: 8px 14px">{nota}</div>' if nota else ''
    fondo = C['fondo'].get(k, LILA)
    return f"""<div style="{RAIZ(fondo, TINTA)}">
{rejilla(fondo, False)}{AURORA('0.20')}{LUZ('0.50')}{PIE_LILA}{esquina(False)}{margenes(False)}{BASE(False)}
{cabecera(n)}
{etiqueta(etiq, False, 30)}
<h1 style="margin: 22px 0 0; font-size: {h1px}px; line-height: 1.0; font-weight: 900; letter-spacing: -0.034em; position: relative">{ROMBO}{marca(h1, a.get('marca', -1))}</h1>
<p style="margin: 24px 0 0; font-size: 36px; line-height: 1.3; font-weight: 500; color: #2B2540; position: relative">{NODO(fondo, V)}{cuerpo}</p>
{objeto(k)}
<div style="background: #FFFFFF; border-radius: 36px; padding: 24px 34px 22px; display: flex; flex-direction: column; box-shadow: 0 0 0 2px rgba(107,33,168,0.09), 0 30px 60px -30px rgba(63,16,112,0.62), 0 12px 22px -14px rgba(63,16,112,0.30), 0 46px 60px -42px rgba(255,179,71,0.85); position: relative">{BANDA}{FILO}{RAYAS}{ESQUINAS}
<div style="display: flex; align-items: center; gap: 24px">{ficha(icono)}
<div style="display: flex; flex-direction: column; gap: 6px">{ROTULO(rotulo)}<div style="font-size: 42px; line-height: 1.1; font-weight: 800; letter-spacing: -0.015em">{regla}</div></div>
</div>{PUNTOS}
<p style="margin: 12px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">{estudio}</p>{nt}
</div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-top: 16px; position: relative"><span style="display: flex; align-items: center; gap: 10px; font-size: 22px; font-weight: 700; color: #5B4B6E"><span aria-hidden="true" style="flex: none; width: 42px; height: 42px; border-radius: 13px; background: rgba(107,33,168,0.10); box-shadow: inset 0 0 0 2px rgba(107,33,168,0.20); display: flex; align-items: center; justify-content: center">{HOJA(26, V)}</span>{cita}</span>{desliza(False)}</div>
</div>"""

def portada(etiq, h1, h1px, pegatina, pegpx, parrafo, temas):
    if h1.endswith('.'): h1 = h1[:-1] + f'<span style="color: {ORO}">.</span>'
    fondo = C['fondo'].get('01', V)
    return f"""<div style="{RAIZ(fondo, '#FFFFFF')}">
{rejilla(fondo, True)}{ANILLO}{esquina(True)}{AURORA('0.16')}{LUZ('0.10')}{margenes(True)}{BASE(True)}
{cabecera(1, True)}
{etiqueta(etiq, True, 44)}
<h1 style="margin: 28px 0 0; font-size: {h1px}px; line-height: 1.0; font-weight: 900; letter-spacing: -0.034em; text-shadow: 0 0 46px rgba(255,255,255,0.30); position: relative">{ROMBO}{h1}</h1>
<div style="margin-top: 28px; align-self: flex-start; font-size: {pegpx}px; line-height: 1.0; font-weight: 900; letter-spacing: -0.03em; color: {V2}; background: linear-gradient(115deg, #F6EEFF 0%, #E2D1FB 46%, #FFE2BA 100%); border-radius: 28px; padding: 14px 30px 20px; box-shadow: inset 0 3px 0 rgba(255,255,255,0.8), inset 0 0 0 2px rgba(255,255,255,0.55), 10px 12px 0 {ORO}, 0 0 44px rgba(255,179,71,0.30); transform: rotate(-1.2deg); transform-origin: 0 50%; position: relative">{pegatina}</div>
<div style="margin-top: 46px; display: flex; align-items: center; justify-content: space-between; position: relative"><p style="margin: 0; font-size: 38px; line-height: 1.3; font-weight: 500; color: #F1E8FC; border-left: 7px solid {ORO}; padding-left: 24px; position: relative"><span aria-hidden="true" style="position: absolute; left: -15px; top: -9px; width: 23px; height: 23px; border-radius: 50%; background: {ORO}; box-shadow: 0 0 0 5px rgba(255,179,71,0.26), 0 0 22px 4px rgba(255,179,71,0.75)"></span>{parrafo}</p><span aria-hidden="true" style="flex: none; position: relative; width: 150px; height: 96px; margin-right: 6px"><span style="position: absolute; left: 3px; top: -15px; width: 104px; height: 104px; box-sizing: border-box; border-radius: 50%; border: 2px dashed rgba(255,255,255,0.36)"></span><span style="position: absolute; left: 24px; top: 6px">{ESTRELLA(62, ORO)}</span><span style="position: absolute; left: 100px; top: 0">{ESTRELLA(26, '#FFFFFF')}</span><span style="position: absolute; left: 96px; top: 62px">{ESTRELLA(34, LILA)}</span><span style="position: absolute; left: 0; top: 70px">{ESTRELLA(18, '#FFFFFF')}</span></span></div>
{objeto('01', 0, -8, oscuro=True)}
<div style="display: flex; align-items: center; justify-content: space-between; position: relative"><span style="font-size: 26px; font-weight: 700; color: {LILA}; background: rgba(255,255,255,0.11); box-shadow: 0 0 0 2px rgba(255,255,255,0.20), 0 0 28px rgba(255,255,255,0.16); border-radius: 999px; padding: 11px 22px">{temas}</span>{desliza(True)}</div>
</div>"""

def cierre(parrafo, etiq='NUEVO VÍDEO · YOUTUBE', h1='El domingo<br>a las 17:00,<br>el vídeo completo', rotulo='PARA VERLO', regla='El enlace está en mi perfil.', pie='La guía gratuita está en la descripción del vídeo.', izq='#FuerzaBasadaEnEvidencia', der='YouTube · @FuerzaBasadaEnEvidencia'):
    fondo = C['fondo'].get('10', V)
    return f"""<div style="{RAIZ(fondo, '#FFFFFF')}">
{rejilla(fondo, True)}{ANILLO}{esquina(True)}{AURORA('0.16')}{LUZ('0.10')}{margenes(True)}{BASE(True)}
{cabecera(10, True)}
{etiqueta(etiq, True, 32)}
<h1 style="margin: 24px 0 0; font-size: 88px; line-height: 1.0; font-weight: 900; letter-spacing: -0.034em; text-shadow: 0 0 46px rgba(255,255,255,0.30); position: relative">{ROMBO}{marca(h1, AJ.get('10', {}).get('marca', 1), True)}</h1>
<p style="margin: 28px 0 0; align-self: flex-start; font-size: 34px; line-height: 1.3; font-weight: 500; color: #F1E8FC; border-left: 7px solid {ORO}; padding-left: 24px; position: relative"><span aria-hidden="true" style="position: absolute; left: -15px; top: -9px; width: 23px; height: 23px; border-radius: 50%; background: {ORO}; box-shadow: 0 0 0 5px rgba(255,179,71,0.26), 0 0 22px 4px rgba(255,179,71,0.75)"></span>{parrafo}</p>
{objeto('10', 6, -10, oscuro=True)}
<div style="background: #FFFFFF; color: {TINTA}; border-radius: 36px; padding: 28px 34px 26px; display: flex; flex-direction: column; box-shadow: 10px 12px 0 {ORO}, 0 0 0 3px rgba(255,255,255,0.55), 0 0 60px rgba(255,179,71,0.42); position: relative">{BANDA}{FILO}{RAYAS}{ESQUINAS.replace(V, '#FFFFFF')}
<div style="display: flex; align-items: center; gap: 24px">{ficha('play')}
<div style="display: flex; flex-direction: column; gap: 6px">{ROTULO(rotulo)}<div style="font-size: 50px; line-height: 1.08; font-weight: 800; letter-spacing: -0.015em">{regla}</div></div>
</div>{PUNTOS}
<p style="margin: 14px 0 0; font-size: 28px; line-height: 1.32; font-weight: 500; color: #3A3550">{pie}</p>
</div>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 30px; font-size: 26px; font-weight: 700; color: {LILA}; position: relative"><span style="display: flex; align-items: center; gap: 12px"><span aria-hidden="true" style="flex: none; width: 12px; height: 12px; border-radius: 50%; background: {ORO}; box-shadow: 0 0 0 5px rgba(255,179,71,0.25), 0 0 0 10px rgba(255,179,71,0.12), 0 0 18px 4px rgba(255,179,71,0.7)"></span>{izq}</span><span style="display: flex; align-items: center; gap: 10px"><span aria-hidden="true" style="flex: none; width: 40px; height: 40px; border-radius: 50%; box-shadow: inset 0 0 0 2px rgba(255,179,71,0.7), 0 0 16px rgba(255,179,71,0.4); display: flex; align-items: center; justify-content: center">{PLAY(22, ORO)}</span>{der}</span></div>
</div>"""
