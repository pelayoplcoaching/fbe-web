#!/usr/bin/env python3
"""Diseño 3 del correo del domingo (22/12/2026): 100 mejoras visuales, estilo futurista. Boletines del 27/12/2026 y del 3/1/2027.
Lo llama semana.py cuando la cabecera del .md lleva `diseno: 3`. Es el diseño 2 (semana2.py, las 34 mejoras comunes de enero)
con otra capa encima: esquineras de visor, nodos, códigos de barras, sombras duras, filos y trazos. No cambia una palabra ni un
enlace (lo comprueba `boletines/mismo_texto.py`) y no añade ninguna imagen: en las pruebas de enero, las imágenes y el peso eran lo
que mandaba el correo a spam en Hotmail y Outlook. Todo son tablas, bordes y colores lisos (nada de degradados detrás de un texto).
Además del diseño 2: vale con `cabecera: clara` y trae dos motivos más (`motivo: meses` y `motivo: semanas`).
HECHAS queda con las mejoras de esta capa que han entrado en el último correo pintado (las que no encuentran su pieza no cuentan)."""
import html, re
import semana as S, semana2 as D
from semana import T, N, e, inl
from semana2 import vacio, hueco, pista
ORO, MOR = '#FFB347', '#6B21A8'
HECHAS = []


def cambia(s, viejo, nuevo, nombre, veces=0, obligado=True):
    """Cambia un trozo de estilo por otro y apunta la mejora. veces=0: todas las apariciones."""
    c = s.count(viejo)
    if not c:
        assert not obligado, f'no encuentro la pieza de «{nombre}»: {viejo[:70]}'
        return s
    if nombre not in HECHAS:
        HECHAS.append(nombre)
    return s.replace(viejo, nuevo, veces) if veces else s.replace(viejo, nuevo)


def punto(w, h, c, extra=''):
    return f'<span style="display:inline-block;width:{w}px;height:{h}px;background:{c};{extra}"></span>'


def cabecera(m):
    osc = m.get('cabecera') == 'oscura'
    bg, h1, tx, chip, bd, chtx, ln, off, offtx, offp, piec, anillo, dura, lec, vis = (
        ('#131118', '#FFFFFF', '#C4BFCF', '#25222D', '#3A3446', '#E3D3F7', '#2B2734', '#25222D', '#B9B4C4', '#3A3446', '#9C97A8', '#3D0F68', '#000000', '#B9B4C4', '#5B4F78') if osc else
        ('#F6F4FA', '#131118', '#4A4653', '#FFFFFF', '#DCCBF3', MOR, '#E3DCF0', '#FFFFFF', '#4A4653', '#E4E1EA', '#6E6A78', '#E3D5F5', '#D8C5F1', '#4A4653', '#B9A3DE'))
    a, b = [x.strip() for x in m['h1'].split('|')]; tj = [x.strip() for x in m['tarjetas'].split(';')]; n = len(tj); w = {3: 32, 4: 24}[n]
    for x in ('Esquineras de visor arriba de la cabecera', 'Esquineras de visor al pie de la cabecera', 'Tres cuadraditos de estado junto a la píldora', 'Píldora del tema con aro',
              'Nodo cuadrado al inicio de la línea de marca', 'Código de barras al final de la línea de marca', 'Resalte del titular con filo violeta', 'Entradilla con filete de oro',
              'Órbita fina alrededor de la foto de portada', 'Chip de lectura con punto de estado', 'Tarjetas del resumen con borde técnico', 'Tarjetas del resumen con sombra dura',
              'Pie del resumen entre dos nodos de oro', 'Arco de oro al entrar en el cuerpo'):
        if x not in HECHAS:
            HECHAS.append(x)

    def visor(arriba):
        bo = 'top' if arriba else 'bottom'; r = ('7px 0 0 0', '0 7px 0 0') if arriba else ('0 0 0 7px', '0 0 7px 0')
        c = lambda lado, rr: f'<td width="16" height="14" style="width:16px;height:14px;line-height:14px;font-size:0;border-{bo}:2px solid {ORO};border-{lado}:2px solid {ORO};border-radius:{rr};">{N}</td>'
        return T.format(f' style="margin:{"0 0 12px 0" if arriba else "16px 0 0 0"};"') + f'<tr>{c("left", r[0])}<td style="font-size:0;line-height:0;">{N}</td>{c("right", r[1])}</tr></table>'

    def t(i, x):
        on = x.endswith('*'); u, v = x.rstrip('*').split('='); f, c, p, bo, s = (MOR, '#FFFFFF', '#8A4BC9', '#A97BD9', ORO) if on else (off, offtx, offp, bd, dura)
        return f'<td class="day" width="{w}%" align="center" valign="top" style="background:{f};border:1px solid {bo};border-radius:18px;box-shadow:3px 3px 0 {s};font-size:10px;line-height:1.4;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:{c};padding:14px 6px 11px 6px;">{e(u.strip())}<br>\n<span class="dayb" style="font-size:20px;line-height:1.3;letter-spacing:0;text-transform:none;font-weight:800;">{e(v.strip())}</span>{pista(round(100 * (i + 1) / n), ORO, p)}</td>'
    foto = m['foto'].split(' | ') if m.get('foto') else None
    cuad = ''.join(punto(6, 6, c, 'margin-right:4px;vertical-align:middle;') for c in (ORO, '#8A4BC9', bd))
    barras = ''.join(punto(k, 9, vis, 'margin-left:2px;') for k in (3, 1, 2, 1, 4, 1, 2, 3))
    nodo = punto(5, 5, ORO, 'vertical-align:middle;margin:0 8px 2px 8px;')
    raya = lambda c, x='': f'<td valign="middle"{x}><div style="height:2px;line-height:2px;font-size:0;background:{c};">{N}</div></td>'
    return f'''<tr>
<td bgcolor="{bg}" class="px" style="background:{bg};padding:18px 36px 22px 36px;">
{visor(True)}{T.format('')}<tr>
<td width="76" valign="middle"><a href="{S.CANAL}"><img src="{S.ML}EfRLoKEfF7WUfIauub3llgbDjDSV13v1G66nO0ll.png" width="56" height="56" alt="Fuerza Basada en Evidencia" style="display:block;border-radius:50%;border:2px solid {ORO};background:#FFFFFF;box-shadow:0 0 0 4px {anillo};"></a></td>
<td valign="middle" align="right">{cuad}<span style="display:inline-block;background:{chip};border:1px solid {bd};color:{chtx};font-size:11px;line-height:14px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;padding:9px 16px 9px 14px;border-radius:999px;box-shadow:0 0 0 3px {ln};"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:{ORO};margin-right:8px;vertical-align:middle;box-shadow:0 0 0 3px rgba(255,179,71,.30);"></span>Newsletter · {e(m.get('corto_correo', m['corto']))}</span></td>
</tr></table>
{T.format(' style="margin:20px 0 0 0;"')}<tr><td width="7" valign="middle" style="width:7px;font-size:0;line-height:0;">{punto(7, 7, ORO, 'border-radius:2px;')}</td>{hueco(5)}{raya(ORO, ' width="56" style="width:56px;"')}{raya(ln)}<td valign="middle" align="right" style="white-space:nowrap;font-size:0;line-height:0;padding-left:8px;">{barras}</td></tr></table>
<h1 class="h1" style="margin:26px 0 0 0;font-size:38px;line-height:1.1;font-weight:800;letter-spacing:-1.2px;color:{h1};">{e(a).replace(' / ', '<br>')}</h1>
<div class="h1" style="margin:12px 0 0 0;font-size:38px;line-height:1.2;font-weight:800;letter-spacing:-1.2px;color:#FFFFFF;"><span style="display:inline-block;background:{MOR};color:#FFFFFF;border:1px solid #A97BD9;border-radius:16px;padding:4px 16px 6px 16px;box-shadow:4px 5px 0 {ORO};">{e(b)}</span></div>
{T.format(' style="margin:24px 0 16px 0;"')}<tr>
<td valign="middle" style="padding-right:14px;"><p style="margin:0;border-left:3px solid {ORO};padding-left:12px;font-size:16.5px;line-height:1.55;color:{tx};">{inl(m['entradilla'])}</p></td>
''' + (f'''<td class="hit" width="156" valign="middle" align="right" style="padding:10px 10px 12px 0;"><img class="hi" src="{foto[0]}" width="132" height="132" alt="{html.escape(foto[1])}" style="display:block;border-radius:50%;border:4px solid #FFFFFF;box-shadow:0 0 0 3px {ORO},0 0 0 7px {bg},0 0 0 8px {vis},6px 8px 0 {anillo};"></td>
''' if foto else '') + f'''</tr></table>
<p style="margin:0 0 22px 0;"><span style="display:inline-block;background:{chip};border:1px solid {bd};border-radius:999px;padding:6px 13px;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:{lec};white-space:nowrap;">{punto(6, 6, ORO, 'border-radius:50%;margin-right:7px;vertical-align:middle;')}⏱{N} Lectura de {m.get('minutos', '3')} minutos</span></p>
{T.format(' class="g2"')}<tr>
''' + f'\n<td class="sp" width="1%">{N}</td>\n'.join(t(i, x) for i, x in enumerate(tj)) + f'''
</tr></table>
{T.format(' style="margin:16px 0 0 0;"')}<tr><td class="sp" width="10%" valign="middle"><div style="height:1px;line-height:1px;font-size:0;background:{bd};">{N}</div></td>
<td valign="middle" align="center" style="padding:0 4px;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:{piec};text-align:center;">{nodo}{e(m['pie_tarjetas'])}{nodo}</td>
<td class="sp" width="10%" valign="middle"><div style="height:1px;line-height:1px;font-size:0;background:{bd};">{N}</div></td></tr></table>
{visor(False)}</td>
</tr>
<tr><td bgcolor="{bg}" style="background:{bg};font-size:0;line-height:0;"><div style="height:26px;line-height:26px;font-size:0;background:#FFFFFF;border-top:3px solid {ORO};border-radius:26px 26px 0 0;">{N}</div></td></tr>
'''


_motivo = D.motivo


def motivo(m, n):
    k = m.get('motivo', '')
    if k == 'meses':    # las cuatro fechas del año (semana 1, mes 3, mes 6 y mes 12): la última, en oro
        f = ''.join(punto(5, 7 + 3 * i, c, f'border-radius:2px;margin:0 {3 + 2 * i}px 0 3px;vertical-align:bottom;') for i, c in enumerate(('#CDB5EE', '#A97BD9', MOR, ORO)))
    elif k == 'semanas':  # las cuatro semanas: cada bloque, un poco más alto; el cuarto, en oro
        f = ''.join(punto(14, 6 + 4 * i, c, 'border-radius:3px;margin:0 3px;vertical-align:bottom;') for i, c in enumerate(('#CDB5EE', '#A97BD9', MOR, ORO)))
    else:
        return _motivo(m, n)
    return f'<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:0 auto {0 if n == 3 else 16}px auto;"><tr>\n<td style="font-size:0;line-height:0;">{f}</td>\n</tr></table>\n'


def _seccion(o):
    o = cambia(o, 'box-shadow:0 0 0 4px #ECE2F9;', f'box-shadow:0 0 0 4px #ECE2F9,0 0 0 5px {ORO};', 'Número de sección con aro de oro')
    fin = '</tr></table>'; assert o.endswith(fin)
    if 'Remate de tres cuadraditos en la línea de sección' not in HECHAS:
        HECHAS.append('Remate de tres cuadraditos en la línea de sección')
    return o[:-len(fin)] + '<td valign="middle" style="padding-left:6px;white-space:nowrap;font-size:0;line-height:0;">' + ''.join(punto(5, 5, c, 'margin-left:3px;') for c in (MOR, '#A97BD9', '#E3D5F5')) + '</td>\n' + fin


SENAL = '<div style="font-size:0;line-height:0;padding-bottom:7px;">' + ''.join(punto(3, k, c, 'border-radius:1px;margin:0 1px;vertical-align:bottom;') for k, c in ((4, '#CDB5EE'), (7, '#A97BD9'), (10, ORO))) + '</div>\n'
REGLAS = dict(
    cifras=[('border:1px solid #DCCBF3;border-top:4px solid #6B21A8;', 'border:1px solid #DCCBF3;border-top:4px solid #6B21A8;box-shadow:4px 4px 0 #DCCBF3;', 'Sombra dura en las tres cifras'),
            ('box-shadow:0 10px 22px rgba(19,17,24,.22);', f'box-shadow:4px 4px 0 {ORO};', 'Sombra dura en las tres cifras'),
            ('border:1px solid #E4E1EA;border-top:4px solid #131118;', 'border:1px solid #E4E1EA;border-top:4px solid #131118;box-shadow:4px 4px 0 #CFCBD8;', 'Sombra dura en las tres cifras'),
            ('<div class="stat"', SENAL + '<div class="stat"', 'Barras de señal sobre cada cifra'),
            ('padding-top:8px;">', 'margin-top:9px;padding-top:7px;border-top:1px dashed #CDB5EE;">', 'Pie de cada cifra sobre línea de trazos')],
    caja=[('box-shadow:0 8px 22px rgba(30,12,56,.08);', 'box-shadow:5px 5px 0 #D8C5F1;', 'Recuadro negro con sombra dura lila'),
          ('box-shadow:0 0 0 3px #3A3446;', f'box-shadow:0 0 0 3px #3A3446,0 0 0 4px {ORO};', 'Signo del recuadro con doble aro'),
          ('background:#F6F4FA;border-radius:0 20px 20px 0;padding:16px 16px 16px 18px;', 'background:#F6F4FA;border:1px solid #E3D5F5;border-left:0;border-radius:0 20px 20px 0;padding:16px 16px 16px 18px;', 'Texto del recuadro con filo técnico')],
    cita=[('border:1px solid #EFE6FA;border-left:4px solid #6B21A8;', 'border:1px dashed #CDB5EE;border-left:4px solid #6B21A8;box-shadow:5px 5px 0 #ECE2F9;', 'Cita con borde de trazos y sombra dura'),
          ('font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:8px;', 'font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:8px;box-shadow:0 0 0 3px #FFE7C2;', 'Play de la cita con aro'),
          ('Del vídeo de esta semana</span>', 'Del vídeo de esta semana</span>' + punto(46, 2, '#CDB5EE', 'border-radius:2px;vertical-align:middle;margin-left:10px;'), 'Línea de luz tras «Del vídeo de esta semana»')],
    tarjeta_n=[('box-shadow:0 8px 22px rgba(30,12,56,.07);', 'box-shadow:5px 5px 0 #E3D5F5;', 'Sombra dura lila en los puntos'),
               ('border:1px solid #ECE7F3;', 'border:1px solid #D8C5F1;', 'Borde técnico en los puntos'),
               ('box-shadow:0 0 0 4px #ECE2F9;', 'box-shadow:0 0 0 4px #ECE2F9,3px 3px 0 #CDB5EE;', 'Número de cada punto con sombra dura')],
    estudio=[('box-shadow:0 6px 16px rgba(30,12,56,.05);', 'box-shadow:4px 4px 0 #ECE7F3;', 'Estudios con sombra dura'),
             ('padding:5px 9px;border-radius:999px;margin:0 6px 6px 0;', 'padding:5px 9px;border-radius:999px;margin:0 6px 6px 0;box-shadow:0 0 0 2px #F0EAF8;', 'Etiquetas de los estudios con aro'),
             ('padding:9px 16px;border-radius:999px;">DOI', 'padding:9px 16px;border-radius:999px;box-shadow:3px 3px 0 #CDB5EE;">DOI', 'Botón del DOI con sombra dura'),
             ('<p style="margin:0 0 14px 0;">', '<p style="margin:0 0 14px 0;padding-top:8px;border-top:1px dashed #E3D5F5;">', 'Comentario de cada estudio sobre línea de trazos')],
    pasos=[('border:1px solid #E3D5F5;border-radius:16px;', 'border:1px solid #E3D5F5;box-shadow:3px 3px 0 #E3D5F5;border-radius:16px;', 'Pasos con sombra dura'),
           ('box-shadow:0 8px 18px rgba(107,33,168,.28);', f'box-shadow:3px 3px 0 {ORO};', 'Pasos con sombra dura'),
           ('">›</td>', '"><span style="display:inline-block;width:18px;height:18px;line-height:16px;border-radius:50%;background:#FFF1DC;color:#D98A1F;font-size:15px;">›</span></td>', 'Flechas de los pasos en círculo'),
           ('border:1px solid #E9DFF6;border-bottom:3px solid #CDB5EE;', 'border:1px solid #E9DFF6;border-top:3px solid #6B21A8;border-bottom:3px solid #CDB5EE;box-shadow:3px 3px 0 #F0EAF8;', 'Claves con filo superior morado y sombra dura', False)],
    medico=[(' style="margin-top:16px;">', ' style="margin-top:16px;border-radius:18px;box-shadow:4px 4px 0 #F6DDB8;">', 'Recuadro del médico con sombra dura'),  # en la tabla, para que corra bajo las dos celdas
            ('<td width="58" valign="top"', '<td width="40" valign="top"', 'Recuadro del médico con sombra dura'), ('padding:15px 0 15px 12px;', 'padding:15px 0 15px 14px;', 'Recuadro del médico con sombra dura')],  # columna a la medida del emoji (la de 58 era para la foto)
    promo=[('box-shadow:0 14px 30px rgba(78,21,128,.26);', f'box-shadow:6px 6px 0 {ORO};', 'Tarjeta morada con sombra dura de oro'),
           ('style="padding:24px 26px 26px 26px;"', 'style="border:1px solid #8A4BC9;border-radius:24px;padding:24px 26px 26px 26px;"', 'Tarjeta morada con filo violeta'),
           ('color:#17120F;padding:4px 10px;border-radius:999px;">', 'color:#17120F;padding:4px 10px;border-radius:999px;box-shadow:0 0 0 3px #8A4BC9;">', 'Etiqueta de la tarjeta con aro'),
           ('border-bottom:3px solid #D98A1F;border-radius:999px;">', 'border-bottom:3px solid #D98A1F;border-radius:999px;box-shadow:4px 4px 0 #3D0F68;">', 'Botón de la tarjeta con sombra dura')])


def _envuelve(nombre):
    orig = getattr(D, nombre)

    def f(*a, **k):
        o = orig(*a, **k)
        for r in REGLAS[nombre]:
            o = cambia(o, r[0], r[1], r[2], obligado=(len(r) < 4))
        return o
    return orig, f


def _promo(t):
    p = [x.strip() for x in re.split(r' \|(?: |$)', t)]
    return ' | '.join((p + [''] * 7)[:max(7, len(p))])


def correo(m, b, fecha):
    del HECHAS[:]
    guardado = {k: getattr(D, k) for k in ('cabecera', 'motivo', 'seccion', 'hay', *REGLAS)}
    try:
        for k in REGLAS:
            setattr(D, k, _envuelve(k)[1])
        pr = D.promo; D.promo = lambda t: pr(_promo(t))
        sec = guardado['seccion']; D.seccion = lambda n, t: _seccion(sec(n, t))
        D.cabecera = lambda _m: cabecera(m); D.motivo = motivo
        hay0 = guardado['hay']; D.hay = lambda n: n != 'fonendo' and hay0(n)  # ninguna imagen nueva: el fonendo vuelve a ser el emoji (con la foto, el del 3/1 caía en spam en Hotmail y Outlook)
        o = D.correo(dict(m, cabecera='oscura'), b, fecha)
    finally:
        for k, v in guardado.items():
            setattr(D, k, v)
    c = lambda viejo, nuevo, nombre, veces=0, obligado=True: cambia(o, viejo, nuevo, nombre, veces, obligado)
    sq = lambda col: punto(5, 5, col, 'vertical-align:middle;margin:0 8px 2px 8px;')
    barra = f'<tr><td style="height:8px;line-height:8px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#131118 0%,#6B21A8 55%,#FFB347 100%);">{N}</td></tr>'
    filete = f'<tr><td style="height:2px;line-height:2px;font-size:0;background:{ORO};">{N}</td></tr>'
    assert o.count(barra) == 2
    i, j = o.index(barra), o.rindex(barra); o = o[:i] + barra + '\n' + filete + o[i + len(barra):j] + filete + '\n' + barra + o[j + len(barra):]
    HECHAS.extend(['Filete de oro bajo la barra de marca', 'Filete de oro sobre la barra de cierre'])
    o = c('box-shadow:0 2px 6px rgba(30,12,56,.06),0 28px 60px rgba(30,12,56,.16);', 'box-shadow:0 0 0 4px #E3D5F5,0 28px 60px rgba(30,12,56,.16);', 'Aro lila alrededor de la tarjeta del correo')
    o = c('>Hola,</p>', '><span style="display:inline-block;width:8px;height:8px;border:2px solid #6B21A8;border-radius:50%;margin-right:8px;vertical-align:middle;"></span>Hola,</p>', '«Hola» con nodo en anillo')
    o = c('<p class="lead" style="margin:0 0 16px 0;', '<p class="lead" style="margin:0 0 16px 0;border-left:3px solid #CDB5EE;padding-left:14px;', 'Primer párrafo con filete lateral')
    o = c(f'<div style="width:2px;height:16px;line-height:16px;font-size:0;background:#D8C5F1;margin-left:41px;">{N}</div>', f'<div style="width:0;height:16px;line-height:16px;font-size:0;border-left:2px dashed #A97BD9;margin-left:41px;">{N}</div>', 'Conector de trazos entre los puntos')
    o = c('background:#FAF9FC;border:1px solid #E8E2F0;border-radius:24px;', 'background:#FAF9FC;border:1px solid #E8E2F0;border-radius:24px;box-shadow:6px 6px 0 #ECE2F9;', 'Caja de la evidencia con sombra dura')
    o = c('padding:6px 11px;border-radius:999px;">✓ Comprobada', 'padding:6px 11px;border-radius:999px;box-shadow:0 0 0 3px #E3D5F5;">✓ Comprobada', 'Píldora de PubMed con aro')
    o = c('background:#FFFFFF;border:1px solid #E3D5F5;border-radius:26px;padding:6px;box-shadow:0 12px 26px rgba(30,12,56,.12);', 'background:#FFFFFF;border:1px dashed #A97BD9;border-radius:26px;padding:6px;box-shadow:6px 6px 0 #E3D5F5;', 'Imagen central con marco de trazos y sombra dura', obligado=False)
    o = c('box-shadow:0 14px 30px rgba(78,21,128,.28);', f'box-shadow:6px 6px 0 {ORO};', 'Frase final con sombra dura de oro')
    o = c('border:1px solid #8A4BC9;border-radius:19px;', 'border:1px dashed #C9A5EE;border-radius:19px;', 'Marco interior de trazos en la frase final')
    o = c('border-radius:9px;font-size:0;line-height:0;box-shadow:3px 3px 0 #FFB347;', 'border-radius:9px;font-size:0;line-height:0;box-shadow:3px 3px 0 #FFB347,6px 6px 0 #E3D5F5;', 'Casilla de la tarea con doble sombra')
    o = c('background:#FCFAFF;border:2px dashed #CDB5EE;border-radius:22px;', 'background:#FCFAFF;border:2px dashed #CDB5EE;border-radius:22px;box-shadow:5px 5px 0 #ECE2F9;', 'Tarea con sombra dura')
    o = c('box-shadow:0 12px 26px rgba(19,17,24,.22);', f'box-shadow:6px 6px 0 {ORO};', 'Caja de la guía con sombra dura de oro', obligado=False)
    o = c('padding:13px 18px;border-bottom:3px solid #D98A1F;border-radius:999px;white-space:nowrap;', 'padding:13px 18px;border-bottom:3px solid #D98A1F;border-radius:999px;white-space:nowrap;box-shadow:3px 3px 0 #3A3446;', 'Botón de la guía con sombra dura', obligado=False)
    o = c('border:0;border-radius:8px;box-shadow:5px 5px 0 #3A3446,10px 10px 0 #25222D;', f'border:1px solid {ORO};border-radius:8px;box-shadow:5px 5px 0 #3A3446,10px 10px 0 #25222D;', 'Portada de la guía con filo de oro', obligado=False)
    o = c('box-shadow:0 12px 24px rgba(107,33,168,.30);', f'box-shadow:5px 5px 0 {ORO};', 'Botón del vídeo con sombra dura de oro')
    o = c('font-size:11px;text-align:center;vertical-align:middle;margin-right:10px;', 'font-size:11px;text-align:center;vertical-align:middle;margin-right:10px;box-shadow:0 0 0 3px #8A4BC9;', 'Play del vídeo con doble aro')
    ry = lambda lado: punto(18, 2, '#D8C5F1', f'border-radius:2px;vertical-align:middle;margin-{lado}:8px;')
    o, k = re.subn(r'(color:#8C8896;text-align:center;">)([^<]+)(</p></td>)', lambda x: x.group(1) + ry('right') + x.group(2) + ry('left') + x.group(3), o, count=1); assert k == 1; HECHAS.append('Pie del vídeo entre dos rayas')
    o = c('background:#F6F1FC;border:1px solid #E0D0F5;border-radius:22px 22px 22px 6px;', 'background:#F6F1FC;border:1px solid #E0D0F5;border-radius:22px 22px 22px 6px;box-shadow:5px 5px 0 #E0D0F5;', 'Bocadillo de «Tu turno» con sombra dura')
    o = c('border-radius:22px;box-shadow:0 8px 22px rgba(30,12,56,.07);', 'border-radius:22px;box-shadow:5px 5px 0 #ECE2F9;', 'Firma con sombra dura')
    o = c('box-shadow:0 0 0 2px #6B21A8,0 0 0 5px #ECE2F9;', f'box-shadow:0 0 0 2px #6B21A8,0 0 0 5px #ECE2F9,0 0 0 6px {ORO};', 'Foto de la firma con aro de oro')
    o = c('padding:5px 12px;border-radius:999px;">@', 'padding:5px 12px;border-radius:999px;box-shadow:2px 2px 0 #CDB5EE;">@', 'Usuario del canal con sombra dura')
    o = c('text-align:center;">Fuerza Basada en Evidencia</p>', 'text-align:center;">' + sq(ORO) + 'Fuerza Basada en Evidencia' + sq(ORO) + '</p>', 'Rótulo del pie entre dos nodos')
    o = c('style="color:#6B21A8;font-weight:600;"', 'style="color:#6B21A8;font-weight:600;text-decoration:none;border-bottom:1px dashed #A97BD9;"', 'Enlaces del pie con subrayado de trazos')
    v = T.format(' style="margin:16px 0 18px 0;"')
    bl = '<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:14px auto 0 auto;"><tr><td style="font-size:0;line-height:0;">' + ''.join(punto(14, 4, ORO if i == 4 else '#D8C5F1', 'border-radius:2px;margin:0 2px;') for i in range(5)) + '</td></tr></table>\n'
    o = c(v, bl + v, 'Indicador de cinco bloques sobre el pie', 1)
    return o
