#!/usr/bin/env python3
"""Diseño 2 del correo del domingo (22/12/2026): las 50 mejoras visuales de los boletines de enero de 2027.
Lo llama semana.py cuando la cabecera del .md lleva `diseno: 2`. No cambia una palabra del correo: mismo texto y mismos enlaces
(lo comprueba `boletines/mismo_texto.py`). Los demás boletines siguen saliendo con el diseño de semana.py, byte a byte.
Piezas propias de cada boletín:
  - `motivo:` casillas | cinta | discos | gotas: el dibujo pequeño que va encima de cada sección.
  - `graficos:` uno por cifra, separados por `;`: `-` (raya) · `puntos N M` · `marcas N` · `rango A B MAX` · `barras P1 P2`.
  - imágenes opcionales en correo/boletin/ (las deja `boletines/imagenes2.py`): <fecha>-p1..p5 (los cinco puntos), -analogia
    (recuadro negro), -c1..c3 (las tres claves; el emoji queda de texto alternativo), -tarea, -cierre (frase final), -video
    (encima del botón) y fonendo.jpg (común). Si una falta, su hueco se cierra.
Como en semana.py: ningún degradado ni imagen de fondo detrás de un texto (la app de Gmail en modo oscuro)."""
import html, os, re
import semana as S
from semana import T, N, WEB, ML, CANAL, e, inl, fila, pil
RAIZ = os.path.dirname(S.F)
def hay(n): return os.path.exists(os.path.join(RAIZ, 'correo', 'boletin', n + '.jpg'))
def vacio(w, h, bg, r='0', x=''): return f'<td width="{w}" height="{h}" style="width:{w}px;height:{h}px;line-height:{h}px;font-size:0;background:{bg};border-radius:{r};{x}">{N}</td>'
def hueco(w): return f'<td width="{w}" style="width:{w}px;font-size:0;line-height:0;">{N}</td>'
def pista(pc, lleno, fondo, m='9px 6px 0 6px'): return f'<div style="height:4px;line-height:4px;font-size:0;background:{fondo};border-radius:4px;margin:{m};"><div style="width:{pc}%;height:4px;line-height:4px;font-size:0;background:{lleno};border-radius:4px;margin:0 auto 0 0;">{N}</div></div>'

def motivo(m, n):
    """El dibujo del tema, hecho con celdas (sin imagen ni texto). n = 1 en «Lo que cambia», 2 en «Qué hacer con esto», 3 en el pie."""
    k = m.get('motivo', '')
    if k == 'casillas':  # cinco casillas: vacías al empezar; al final, cuatro marcadas y la del aparato en oro
        c = [vacio(9, 9, '#6B21A8' if (n > 1 and i < 4) else '#FFFFFF', '4px', f'border:2px solid {"#FFB347" if (n > 1 and i == 4) else "#6B21A8"};') for i in range(5)]
        f = hueco(6).join(c)
    elif k == 'cinta':  # las marcas de una cinta métrica
        f = '<td style="font-size:0;line-height:0;">' + ''.join(f'<span style="display:inline-block;width:2px;height:{14 if i % 5 == 0 else 7}px;background:{"#6B21A8" if i % 5 == 0 else "#CDB5EE"};border-radius:2px;margin:0 3px;vertical-align:bottom;"></span>' for i in range(21)) + '</td>'
    elif k == 'discos':  # una barra con sus discos
        f = '<td style="font-size:0;line-height:0;">' + ''.join(f'<span style="display:inline-block;width:{w}px;height:{h}px;background:{c};border-radius:{r}px;margin:0 1.5px;vertical-align:middle;"></span>' for w, h, c, r in ((5, 12, '#A97BD9', 3), (7, 20, '#6B21A8', 4), (4, 9, '#FFB347', 2), (62, 4, '#CFCBD8', 4), (4, 9, '#FFB347', 2), (7, 20, '#6B21A8', 4), (5, 12, '#A97BD9', 3))) + '</td>'
    elif k == 'gotas':  # un goteo: cada gota, más pequeña
        f = '<td style="font-size:0;line-height:0;">' + ''.join(f'<span style="display:inline-block;width:{d}px;height:{d}px;background:{c};border-radius:50%;margin:0 4px;vertical-align:middle;"></span>' for d, c in ((12, '#6B21A8'), (10, '#8A4BC9'), (8, '#A97BD9'), (6, '#CDB5EE'), (5, '#FFB347'))) + '</td>'
    else: return ''
    return f'<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:0 auto {0 if n == 3 else 16}px auto;"><tr>\n{f}\n</tr></table>\n'

def seccion(n, t): return T.format('') + f'''<tr>
<td width="38" valign="middle" style="width:38px;min-width:38px;white-space:nowrap;"><table role="presentation" cellpadding="0" cellspacing="0" width="30" style="width:30px;margin:0 4px;"><tr><td width="30" height="30" align="center" valign="middle" style="width:30px;min-width:30px;height:30px;background:#6B21A8;border-radius:50%;color:#FFFFFF;font-size:12px;line-height:30px;font-weight:800;letter-spacing:.5px;box-shadow:0 0 0 4px #ECE2F9;">{n:02d}</td></tr></table></td>
<td valign="middle" style="white-space:nowrap;padding-left:8px;font-size:12px;line-height:16px;font-weight:800;letter-spacing:2px;text-transform:uppercase;color:#6B21A8;">{e(t)}</td>
<td valign="middle" width="100%" style="padding-left:12px;"><div style="height:3px;line-height:3px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#CDB5EE 0%,#F6F1FC 100%);border-radius:3px;">{N}</div></td>
<td valign="middle" style="padding-left:6px;"><div style="width:7px;height:7px;line-height:7px;font-size:0;background:#FFB347;border-radius:50%;">{N}</div></td>
</tr></table>'''

def cabecera(m):
    a, b = [x.strip() for x in m['h1'].split('|')]; tj = [x.strip() for x in m['tarjetas'].split(';')]; n = len(tj); w = {3: 32, 4: 24}[n]
    def t(i, x):
        on = x.endswith('*'); u, v = x.rstrip('*').split('='); f, c, p = ('#6B21A8', '#FFFFFF', '#8A4BC9') if on else ('#25222D', '#B9B4C4', '#3A3446')
        return f'<td class="day" width="{w}%" align="center" valign="top" style="background:{f};border-radius:18px;font-size:10px;line-height:1.4;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:{c};padding:14px 6px 11px 6px;">{e(u.strip())}<br>\n<span class="dayb" style="font-size:20px;line-height:1.3;letter-spacing:0;text-transform:none;font-weight:800;">{e(v.strip())}</span>{pista(round(100 * (i + 1) / n), "#FFB347", p)}</td>'
    foto = m['foto'].split(' | ') if m.get('foto') else None
    return f'''<tr>
<td bgcolor="#131118" class="px" style="background:#131118;padding:28px 36px 30px 36px;">
{T.format('')}<tr>
<td width="76" valign="middle"><a href="{CANAL}"><img src="{ML}EfRLoKEfF7WUfIauub3llgbDjDSV13v1G66nO0ll.png" width="56" height="56" alt="Fuerza Basada en Evidencia" style="display:block;border-radius:50%;border:2px solid #FFB347;background:#FFFFFF;box-shadow:0 0 0 4px #3D0F68;"></a></td>
<td valign="middle" align="right"><span style="display:inline-block;background:#25222D;border:1px solid #3A3446;color:#E3D3F7;font-size:11px;line-height:14px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;padding:9px 16px 9px 14px;border-radius:999px;"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#FFB347;margin-right:8px;vertical-align:middle;box-shadow:0 0 0 3px rgba(255,179,71,.30);"></span>Newsletter · {e(m.get('corto_correo', m['corto']))}</span></td>
</tr></table>
{T.format(' style="margin:20px 0 0 0;"')}<tr>{vacio(56, 2, '#FFB347')}<td height="2" style="height:2px;line-height:2px;font-size:0;background:#2B2734;">{N}</td></tr></table>
<h1 class="h1" style="margin:26px 0 0 0;font-size:38px;line-height:1.1;font-weight:800;letter-spacing:-1.2px;color:#FFFFFF;">{e(a).replace(' / ', '<br>')}</h1>
<div class="h1" style="margin:12px 0 0 0;font-size:38px;line-height:1.2;font-weight:800;letter-spacing:-1.2px;color:#FFFFFF;"><span style="display:inline-block;background:#6B21A8;color:#FFFFFF;border-radius:16px;padding:4px 16px 6px 16px;box-shadow:4px 5px 0 #FFB347;">{e(b)}</span></div>
{T.format(' style="margin:24px 0 16px 0;"')}<tr>
<td valign="middle" style="padding-right:14px;"><p style="margin:0;font-size:16.5px;line-height:1.55;color:#C4BFCF;">{inl(m['entradilla'])}</p></td>
''' + (f'''<td class="hit" width="150" valign="middle" align="right" style="padding:4px 8px 8px 0;"><img class="hi" src="{foto[0]}" width="132" height="132" alt="{html.escape(foto[1])}" style="display:block;border-radius:50%;border:4px solid #FFFFFF;box-shadow:0 0 0 3px #FFB347,6px 8px 0 #3D0F68;"></td>
''' if foto else '') + f'''</tr></table>
<p style="margin:0 0 22px 0;"><span style="display:inline-block;background:#25222D;border:1px solid #3A3446;border-radius:999px;padding:6px 13px;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#B9B4C4;white-space:nowrap;">⏱{N} Lectura de {m.get('minutos', '3')} minutos</span></p>
{T.format(' class="g2"')}<tr>
''' + f'\n<td class="sp" width="1%">{N}</td>\n'.join(t(i, x) for i, x in enumerate(tj)) + f'''
</tr></table>
{T.format(' style="margin:14px 0 0 0;"')}<tr><td class="sp" width="10%" valign="middle"><div style="height:1px;line-height:1px;font-size:0;background:#3A3446;">{N}</div></td>
<td valign="middle" align="center" style="padding:0 10px;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#9C97A8;text-align:center;">{e(m['pie_tarjetas'])}</td>
<td class="sp" width="10%" valign="middle"><div style="height:1px;line-height:1px;font-size:0;background:#3A3446;">{N}</div></td></tr></table>
</td>
</tr>
<tr><td bgcolor="#131118" style="background:#131118;font-size:0;line-height:0;"><div style="height:26px;line-height:26px;font-size:0;background:#FFFFFF;border-radius:26px 26px 0 0;">{N}</div></td></tr>
'''

def grafico(g, col, tenue):
    p = g.split(); k = p[0] if p else '-'; v = [float(x) for x in p[1:]]
    if k == 'puntos': f = ''.join(f'<span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:{col if i < v[0] else tenue};margin:0 2px;"></span>' for i in range(int(v[1])))
    elif k == 'marcas': f = ''.join(f'<span style="display:inline-block;width:3px;height:11px;border-radius:2px;background:{col};margin:0 2px;"></span>' for i in range(int(v[0])))
    elif k == 'rango': return f'<div style="width:86px;height:6px;line-height:6px;font-size:0;background:{tenue};border-radius:6px;margin:10px auto 0 auto;"><div style="width:{round(100 * (v[1] - v[0]) / v[2])}%;height:6px;line-height:6px;font-size:0;background:{col};border-radius:6px;margin:0 auto 0 {round(100 * v[0] / v[2])}%;">{N}</div></div>'
    elif k == 'barras': return ''.join(f'<div style="width:86px;height:5px;line-height:5px;font-size:0;background:{tenue};border-radius:5px;margin:{9 if not i else 4}px auto 0 auto;"><div style="width:{round(x)}%;height:5px;line-height:5px;font-size:0;background:{col};border-radius:5px;margin:0 auto 0 0;">{N}</div></div>' for i, x in enumerate(v))
    else: return f'<div style="width:22px;height:3px;line-height:3px;font-size:0;background:{col};border-radius:3px;margin:9px auto 0 auto;">{N}</div>'
    return f'<div style="font-size:0;line-height:0;padding-top:10px;">{f}</div>'

def cifras(L, G):
    est = [('#F6F1FC', 'border:1px solid #DCCBF3;border-top:4px solid #6B21A8;', '#6B21A8', '#4A3A5A', '#6B21A8', '#D8C5F1'), ('#131118', 'border-top:4px solid #FFB347;box-shadow:0 10px 22px rgba(19,17,24,.22);', '#FFFFFF', '#B9B4C4', '#FFB347', '#3A3446'), ('#F3F2F6', 'border:1px solid #E4E1EA;border-top:4px solid #131118;', '#131118', '#4A4653', '#131118', '#CFCBD8')]
    return fila(T.format(' class="g1"') + '<tr>\n' + f'\n<td class="sp" width="2%">{N}</td>\n'.join(f'''<td class="st" width="32%" height="126" align="center" valign="middle" style="background:{b};border-radius:20px;{x}padding:14px 10px;">
<div class="stat" style="font-size:30px;line-height:1.15;font-weight:800;letter-spacing:-0.6px;white-space:nowrap;color:{c};">{inl(v)}</div>
{grafico(g, r, tn)}
<div style="font-size:12px;line-height:1.4;color:{d};padding-top:8px;">{inl(t)}</div></td>''' for (v, t), g, (b, x, c, d, r, tn) in zip(L, G, est)) + '\n</tr></table>')

def caja(t, x, sg, im):
    th = f'<td class="an" width="112" valign="middle" align="center" style="background:#F6F4FA;border-radius:0 20px 20px 0;padding:12px 16px 12px 0;"><img class="ani" src="{im}" width="92" height="92" alt="" style="display:block;width:92px;height:92px;border-radius:18px;border:3px solid #FFFFFF;box-shadow:0 6px 14px rgba(30,12,56,.14);"></td>' if im else ''
    return fila(T.format(' style="border-radius:20px;box-shadow:0 8px 22px rgba(30,12,56,.08);"') + f'''<tr>
<td class="mz1" width="108" align="center" valign="middle" style="background:#131118;border-radius:20px 0 0 20px;padding:16px 8px;font-size:11px;line-height:1.3;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;color:#FFFFFF;"><span style="display:inline-block;width:26px;height:26px;line-height:26px;border-radius:50%;background:#FFB347;color:#131118;font-size:14px;font-weight:800;letter-spacing:0;margin-bottom:7px;box-shadow:0 0 0 3px #3A3446;">{sg}</span><br class="nb">{e(t)}</td>
<td class="mz2" valign="middle" style="background:#F6F4FA;{'' if im else 'border-radius:0 20px 20px 0;'}padding:16px 16px 16px 18px;font-size:15.5px;line-height:1.5;font-weight:600;color:#131118;">{inl(x)}</td>{th}
</tr></table>''', '22px 36px 0 36px')

def cita(t): return fila(T.format('') + f'''<tr><td style="background:#FAF7FD;border:1px solid #EFE6FA;border-left:4px solid #6B21A8;border-radius:6px 22px 22px 6px;padding:14px 26px 22px 24px;">
<div style="font-family:Georgia,serif;font-size:66px;line-height:44px;color:#FFB347;padding-top:14px;">“</div>
<div style="font-family:Georgia,'Times New Roman',serif;font-style:italic;font-size:21px;line-height:1.45;color:#131118;">{inl(t)}</div>
<div style="font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6E6A78;padding-top:14px;"><span style="display:inline-block;width:20px;height:20px;line-height:20px;border-radius:50%;background:#FFB347;color:#17120F;font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:8px;">▶</span><span style="vertical-align:middle;">Del vídeo de esta semana</span></div>
</td></tr></table>''')

def tarjeta_n(i, t, x, im):
    th = f'<td class="mi" width="78" valign="middle" align="right"><img class="mii" src="{im}" width="66" height="66" alt="" style="display:block;width:66px;height:66px;border-radius:17px;border:1px solid #E3D5F5;"></td>' if im else ''
    return f'''<tr><td style="background:{'#FBF9FE' if i % 2 == 0 else '#FFFFFF'};border:1px solid #ECE7F3;border-left:4px solid #6B21A8;border-radius:20px;padding:16px 18px 18px 20px;box-shadow:0 8px 22px rgba(30,12,56,.07);">
{T.format('')}<tr><td width="52" valign="middle"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="32" height="32" align="center" valign="middle" style="background:#6B21A8;border:2px solid #FFB347;border-radius:50%;font-size:15px;line-height:32px;box-shadow:0 0 0 4px #ECE2F9;"><strong style="color:#ffffff">{i}</strong></td></tr></table></td>
<td valign="middle"><div style="font-size:18px;line-height:1.3;font-weight:800;color:#131118;">{inl(t)}</div><div style="width:28px;height:3px;line-height:3px;font-size:0;background:#FFB347;border-radius:3px;margin-top:7px;">{N}</div></td>{th}</tr>
<tr><td colspan="{3 if im else 2}" style="padding-top:12px;font-size:16px;line-height:1.6;color:#2B2832;">
{inl(x)}</td></tr></table>
</td></tr>'''

def tipo(s):
    s = s.lower()
    if 'metaan' in s: return '#6B21A8', '#FFFFFF'
    if 'ensayo' in s or 'experimento' in s: return '#FFB347', '#17120F'
    return '#131118', '#FFFFFF'

def estudio(i, ref, etq, txt, doi):
    m = re.match(r'(.+?\(\d{4}\)\.)\s*(.*)$', ref); bg, col = tipo(etq[0])
    et = ''.join(f'<span style="display:inline-block;background:{bg if j == 0 else "#F3F2F6"};color:{col if j == 0 else "#4A4653"};font-size:10px;line-height:12px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;padding:5px 9px;border-radius:999px;margin:0 6px 6px 0;">{e(x.strip())}</span>' for j, x in enumerate(etq))
    return T.format(f' style="margin-top:{14 if not i else 12}px;background:#FFFFFF;border:1px solid #EEE9F4;border-top:4px solid {bg};border-radius:16px;box-shadow:0 6px 16px rgba(30,12,56,.05);"') + f'''<tr><td class="evc" style="padding:16px 18px 18px 18px;">
<div style="padding-bottom:6px;">{et}</div>
<p style="margin:0 0 8px 0;"><strong>{e(m.group(1))}</strong> {re.sub(r'([.?]) ([^.?]+), (?=[0-9])', lambda k: k.group(1) + ' <em style="color:#6B21A8;">' + k.group(2) + '</em>, ', inl(m.group(2)), count=1)}</p>
<p style="margin:0 0 14px 0;">{inl(txt)}</p>
<a class="doi" href="https://doi.org/{doi}" style="display:inline-block;background:#F6F1FC;border:1.5px solid #6B21A8;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:9px 16px;border-radius:999px;">DOI {doi} →</a>
</td></tr></table>'''

def pasos(m, I):
    L = [x.strip().rstrip('*').split('=') for x in m['pasos'].split(';')]; n = len(L)
    def uno(i, a, b):
        fin = i == n - 1
        return f'<td class="blk" width="22%" align="center" valign="top" style="background:{"#6B21A8" if fin else "#F6F1FC"};{"box-shadow:0 8px 18px rgba(107,33,168,.28);" if fin else "border:1px solid #E3D5F5;"}border-radius:16px;font-size:11px;line-height:1.35;font-weight:700;color:{"#FFFFFF" if fin else "#131118"};padding:0 4px 11px 4px;">{pista(round(100 * (i + 1) / n), "#FFB347" if fin else "#6B21A8", "#8A4BC9" if fin else "#E3D5F5", "10px 8px 9px 8px")}<span style="font-size:15.5px;font-weight:800;color:{"#FFFFFF" if fin else "#6B21A8"};">{e(a.strip())}</span><br>\n{e(b.strip())}</td>'
    o = T.format(' class="g2"') + '<tr>\n' + '\n<td class="arr" width="3%" align="center" valign="middle" style="font-size:18px;line-height:1;font-weight:800;color:#FFB347;">›</td>\n'.join(uno(i, a, b) for i, (a, b) in enumerate(L)) + '\n</tr></table>'
    if m.get('claves'):
        def clave(j, x):
            ic = I(f'c{j}'); cab = f'<img class="cli" src="{ic}" width="46" height="46" alt="{x[0].strip()}" style="display:block;margin:0 auto 7px auto;width:46px;height:46px;border-radius:50%;border:2px solid #FFFFFF;box-shadow:0 0 0 2px #E3D5F5;">\n' if ic else f'<span style="font-size:16px;line-height:1.2;">{x[0].strip()}</span><br>\n'
            return f'<td class="spec" width="32%" align="center" valign="top" style="background:#FFFFFF;border:1px solid #E9DFF6;border-bottom:3px solid #CDB5EE;border-radius:16px;font-size:12px;line-height:1.35;color:#4A4653;padding:12px 4px 10px 4px;">{cab}<strong style="font-size:15px;color:#131118;">{e(x[1].strip())}</strong><br>\n{e(x[2].strip())}</td>'
        o += T.format(' style="margin-top:10px;"') + '<tr>\n' + f'\n<td width="2%">{N}</td>\n'.join(clave(j, y.split('=')) for j, y in enumerate(m['claves'].split(';'), 1)) + '\n</tr></table>'
    return o

def medico(t):
    ic = f'<img src="{WEB}correo/boletin/fonendo.jpg" width="40" height="40" alt="🩺" style="display:block;width:40px;height:40px;border-radius:50%;border:2px solid #FFFFFF;box-shadow:0 0 0 2px #F6DDB8;">' if hay('fonendo') else '🩺'
    return T.format(' style="margin-top:16px;"') + f'''<tr><td width="58" valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-left:4px solid #F0A63A;border-right:0;border-radius:18px 0 0 18px;padding:15px 0 15px 12px;font-size:20px;line-height:24px;">{ic}</td>
<td valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-left:0;border-radius:0 18px 18px 0;padding:14px 16px 14px 10px;font-size:15px;line-height:1.6;color:#3A2A14;">{inl(t)}</td></tr></table>'''

def promo(t):  # etiqueta | sobretítulo | título | párrafo // párrafo | botón | enlace | pie [| imagen de correo/]
    p = [x.strip() for x in t.split(' | ')]; a, b, c, ps, bt, u, pie = p[:7]; im = p[7] if len(p) > 7 else ''
    tapa = f'<tr><td style="font-size:0;line-height:0;"><a href="{html.escape(u)}" aria-hidden="true" tabindex="-1"><img src="{WEB}{im}" width="528" alt="" style="display:block;width:100%;max-width:528px;height:auto;border:0;border-radius:24px 24px 0 0;"></a></td></tr>\n' if im else ''
    return fila(T.format(' bgcolor="#6B21A8" style="background:#6B21A8;border-radius:24px;box-shadow:0 14px 30px rgba(78,21,128,.26);"') + tapa + f'''<tr><td class="rvp" style="padding:24px 26px 26px 26px;">
<p class="revl" style="margin:0 0 14px 0;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#E3CFF7;"><span style="display:inline-block;background:#FFB347;color:#17120F;padding:4px 10px;border-radius:999px;">{e(a)}</span>{N}{N} {e(b)}</p>
<p class="rev" style="margin:0 0 12px 0;font-size:25px;line-height:1.2;font-weight:800;letter-spacing:-0.4px;color:#FFFFFF;">{e(c)}</p>
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 14px 0;"><tr>{vacio(34, 3, '#FFB347', '3px')}</tr></table>
''' + '\n'.join(f'<p style="margin:0 0 12px 0;font-size:15.5px;line-height:1.6;color:#F4E9FB;">{inl(x, " style=" + chr(34) + "color:#FFFFFF;" + chr(34))}</p>' for x in ps.split(' // ')) + f'''
<a class="pb" href="{html.escape(u)}" style="display:inline-block;margin-top:8px;background:#FFB347;color:#17120F;text-decoration:none;font-weight:800;font-size:16px;line-height:20px;padding:15px 28px 13px 28px;border-bottom:3px solid #D98A1F;border-radius:999px;">{e(bt)} →</a>
''' + (f'<p style="margin:14px 0 0 0;font-size:12.5px;line-height:1.5;color:#D9C2EE;">{e(pie)}</p>\n' if pie else '') + '</td></tr></table>', '30px 36px 0 36px')

MOVIL = S.MOVIL + '.h1{font-size:29px !important;}.g1,.g1 tbody,.g1 tr,.g2,.g2 tbody,.g2 tr{display:block !important;width:100% !important;}.g2 tr{font-size:0 !important;}.sp{display:none !important;}.day{display:inline-block !important;width:47.5% !important;margin:0 1% 8px 1% !important;box-sizing:border-box !important;font-size:10px !important;vertical-align:top !important;}.dayb{font-size:19px !important;}.blk{display:inline-block !important;width:47.5% !important;margin:0 1% 8px 1% !important;box-sizing:border-box !important;font-size:11.5px !important;vertical-align:top !important;}.st{display:block !important;width:auto !important;height:auto !important;margin:0 0 8px 0 !important;padding:16px 10px !important;}.stat{font-size:27px !important;}.mi{width:62px !important;}.mii{width:54px !important;height:54px !important;border-radius:14px !important;}.an{width:72px !important;padding:10px 10px 10px 0 !important;}.ani{width:60px !important;height:60px !important;border-radius:14px !important;}.ta{width:60px !important;padding-right:12px !important;}.tai{width:50px !important;height:50px !important;border-radius:13px !important;}.cli{width:40px !important;height:40px !important;}.doi{display:block !important;text-align:center !important;}.gbt a{display:block !important;text-align:center !important;}.cie{width:78px !important;height:78px !important;}.pb{display:block !important;text-align:center !important;font-size:15px !important;padding:14px 10px 12px 10px !important;}.hit{width:106px !important;padding:0 6px 6px 0 !important;}.mz1{display:block !important;width:auto !important;border-radius:20px 20px 0 0 !important;padding:11px 14px !important;text-align:left !important;}.mz1 span{margin:0 9px 0 0 !important;vertical-align:middle !important;text-align:center !important;}.nb{display:none !important;}.mz2{display:block !important;width:auto !important;border-radius:0 !important;padding:16px 18px 12px 18px !important;}.an{display:block !important;width:auto !important;border-radius:0 0 20px 20px !important;padding:0 0 16px 0 !important;}.ani{margin:0 auto !important;width:76px !important;height:76px !important;}'

def correo(m, b, fecha):
    assert m.get('cabecera') == 'oscura', 'el diseño 2 solo tiene cabecera oscura'
    I = lambda n: f'{WEB}correo/boletin/{fecha}-{n}.jpg' if hay(f'{fecha}-{n}') else ''
    G = [x.strip() for x in m.get('graficos', '-;-;-').split(';')]
    o, L = '', [x.strip() for x in re.split(r'\n\s*\n', b)]; L = [x for x in L if not x.startswith('[web] ')]; sec, k = '', 0; lead = False; ps = []; ev = []; hacer = []; primero = [True]
    def suelta():
        nonlocal o, ps
        if ps: o += fila('\n'.join(ps), '8px 36px 0 36px' if primero[0] else '16px 36px 0 36px', 'font-size:17px;line-height:1.7;color:#2B2832;'); primero[0] = False; ps = []
    ps.append(f'<p style="margin:0;font-size:22px;line-height:1.3;font-weight:800;color:#131118;">Hola,</p>\n<table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 16px 0;"><tr><td width="44" height="4" style="width:44px;height:4px;line-height:4px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#6B21A8 0%,#FFB347 100%);border-radius:4px;">{N}</td>{hueco(6)}{vacio(6, 6, "#FFB347", "50%")}</tr></table>')
    for x in L:
        x = re.sub(r'^\[correo\] ', '', x)
        if x.startswith('## '):
            suelta(); sec = x[3:].strip().lower(); k += sec != 'la evidencia'; continue
        if not sec:
            c = [re.match(r'- \*\*(.+?):?\*\*\s*(.*)$', y) for y in x.split('\n')]
            q = re.match(r'\*\*([^*]+?):\*\*\s*(.*)$', x, re.S)
            if all(c) and len(c) == 3: suelta(); o += cifras([(y.group(1), y.group(2)) for y in c], G)
            elif x.startswith('> '): suelta(); o += cita(x[2:])
            elif q: suelta(); o += caja(q.group(1), q.group(2), m.get('signo', '!'), I('analogia'))
            elif not lead: lead = True; ps.append(f'<p class="lead" style="margin:0 0 16px 0;font-size:19px;line-height:1.58;font-weight:500;color:#131118;">{inl(x)}</p>')
            else: ps.append(f'<p style="margin:0 0 16px 0;">{inl(x)}</p>')
        elif sec == 'lo que cambia':
            it = [re.match(r'\d+\. \*\*(.+?)\*\*\s*(.*)$', y) for y in x.split('\n')]
            if all(it):
                o += fila(T.format('') + (f'\n<tr><td style="height:16px;line-height:16px;font-size:0;"><div style="width:2px;height:16px;line-height:16px;font-size:0;background:#D8C5F1;margin-left:41px;">{N}</div></td></tr>\n').join(tarjeta_n(i, y.group(1), y.group(2), I(f'p{i}')) for i, y in enumerate(it, 1)) + '</table>', '0 36px 0 36px')
            else: o += fila(motivo(m, 1) + seccion(k, 'Lo que cambia') + f'\n<p style="margin:14px 0 18px 0;font-size:17px;line-height:1.6;color:#2B2832;">{inl(x)}</p>', '36px 36px 0 36px')
        elif sec == 'la evidencia': ev.append(x)
        else: hacer.append(x)
    suelta()
    est = []; et = [x.split(',') for x in m['etiquetas'].split(';')]
    for i in range(0, len(ev), 3):
        r, t, d = ev[i:i + 3]; doi = re.search(r'doi\.org/([^)\s]+)', d).group(1); est.append(estudio(i // 3, r.strip('*'), et[i // 3], t, doi))
    o += fila(T.format(' style="background:#FAF9FC;border:1px solid #E8E2F0;border-radius:24px;"') + f'''<tr><td class="evb" style="padding:22px 22px 24px 22px;font-size:14px;line-height:1.6;color:#2B2832;">
{T.format('')}<tr><td class="evt" valign="middle" style="white-space:nowrap;font-size:12.5px;line-height:16px;font-weight:800;letter-spacing:1.8px;text-transform:uppercase;color:#6B21A8;">📄 La evidencia</td>
<td class="evp" valign="middle" align="right"><span style="display:inline-block;white-space:nowrap;background:#6B21A8;color:#FFFFFF;font-size:10px;line-height:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:6px 11px;border-radius:999px;">✓ Comprobada en PubMed</span></td></tr></table>
{T.format(' style="margin-top:14px;"')}<tr>{vacio(40, 2, '#6B21A8')}<td height="2" style="height:2px;line-height:2px;font-size:0;background:#E8E2F0;">{N}</td></tr></table>
''' + '\n'.join(est) + '\n</td></tr></table>', '30px 36px 0 36px')
    if m.get('promo'): o += promo(m['promo'])
    im = m.get('imagen', '').split(' | ')
    marco = (T.format(' style="margin:0 0 16px 0;"') + f'<tr><td style="background:#FFFFFF;border:1px solid #E3D5F5;border-radius:26px;padding:6px;box-shadow:0 12px 26px rgba(30,12,56,.12);"><img src="{im[0]}" width="514" alt="{html.escape(im[1])}" style="display:block;width:100%;max-width:514px;height:auto;border-radius:20px;"></td></tr></table>\n') if len(im) > 1 else ''
    o += fila(motivo(m, 2) + seccion(k, 'Qué hacer con esto') + f'\n<p style="margin:14px 0 16px 0;">{inl(hacer[0])}</p>\n' + marco + (pasos(m, I) if m.get('pasos') else '') + ''.join(
        medico(x[9:]) if x.startswith('[medico] ') else f'\n<p style="margin:18px 0 0 0;">{inl(x)}</p>' for x in hacer[1:]), '36px 36px 0 36px', 'font-size:17px;line-height:1.7;color:#2B2832;')
    ci = I('cierre')
    o += fila(T.format('') + f'''<tr><td bgcolor="#6B21A8" style="background:#6B21A8;border-radius:26px;padding:8px;box-shadow:0 14px 30px rgba(78,21,128,.28);">
{T.format('')}<tr><td align="center" valign="middle" style="border:1px solid #8A4BC9;border-radius:19px;padding:{'22px' if ci else '14px'} 20px 24px 20px;">
''' + (f'<img class="cie" src="{ci}" width="92" height="92" alt="" style="display:block;margin:0 auto;width:92px;height:92px;border-radius:50%;border:3px solid #FFB347;">\n' if ci else '') + f'''<div style="font-family:Georgia,serif;font-size:64px;line-height:42px;color:#FFB347;padding-top:16px;">“</div>
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-style:italic;font-size:23.5px;line-height:1.4;color:#FFFFFF;">{e(m['frase']).replace(' / ', '<br>' + chr(10))}</p>
<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:18px auto 0 auto;"><tr>{vacio(5, 5, '#FFB347', '50%')}{hueco(6)}{vacio(34, 3, '#FFB347', '3px')}{hueco(6)}{vacio(5, 5, '#FFB347', '50%')}</tr></table>
<p style="margin:12px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#E3CFF7;">Pelayo · médico internista</p></td></tr></table>
</td></tr></table>''', '32px 36px 0 36px')
    ti = I('tarea')
    o += fila(T.format(' style="background:#FCFAFF;border:2px dashed #CDB5EE;border-radius:22px;"') + f'''<tr><td width="58" valign="top" style="padding:24px 0 20px 22px;"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="28" height="28" style="background:#FFFFFF;border:2px solid #6B21A8;border-radius:9px;font-size:0;line-height:0;box-shadow:3px 3px 0 #FFB347;">{N}</td></tr></table></td>
<td valign="top" style="padding:20px 18px 22px 4px;font-size:16px;line-height:1.6;color:#2B2832;"><div style="padding-bottom:8px;">{pil('Tarea de la semana')}</div>
<strong>Esta semana te propongo una sola cosa:</strong> {inl(m['tarea'])}</td>''' + (f'<td class="ta" width="94" valign="middle" align="right" style="padding-right:20px;"><img class="tai" src="{ti}" width="72" height="72" alt="" style="display:block;width:72px;height:72px;border-radius:18px;border:1px solid #E3D5F5;"></td>' if ti else '') + '</tr></table>')
    if m.get('guia'):
        pdf, alt, tx = [x.strip() for x in m['guia'].split(' | ')]; assert pdf.endswith('.pdf'), 'el boton de la guia va siempre directo al PDF'
        o += fila(T.format(' style="background:#131118;border-top:4px solid #FFB347;border-radius:22px;box-shadow:0 12px 26px rgba(19,17,24,.22);"') + f'''<tr><td class="gcv" width="114" valign="middle" style="padding:22px 0 26px 22px;"><a href="{WEB}{pdf}"><img class="gcvi" src="{WEB}correo/boletin/{fecha}-guia.jpg" width="84" alt="Portada de la guía {html.escape(alt)}" style="display:block;width:84px;height:auto;border:0;border-radius:8px;box-shadow:5px 5px 0 #3A3446,10px 10px 0 #25222D;"></a></td>
<td class="gtx" valign="middle" style="padding:20px 8px 20px 18px;font-size:15px;line-height:1.5;color:#E7E3EE;"><div style="padding-bottom:8px;">{pil('Guía gratis · PDF', '#FFB347', '#17120F', '800')}</div>
{inl(tx)}</td>
<td class="gbt" width="140" align="right" valign="middle" style="padding:20px 22px 20px 0;"><a href="{WEB}{pdf}" style="display:inline-block;background:#FFB347;color:#17120F;font-size:13.5px;line-height:16px;font-weight:800;text-decoration:none;padding:13px 18px;border-bottom:3px solid #D98A1F;border-radius:999px;white-space:nowrap;">Descargar ↓</a></td></tr></table>''', '14px 36px 0 36px')
    v = 'https://youtu.be/' + m['video'] if m.get('video') else CANAL; vi = I('video')
    o += f'''<tr>
<td align="center" class="px" style="padding:28px 36px 0 36px;">''' + (f'<a href="{v}" aria-hidden="true" tabindex="-1"><img src="{vi}" width="528" alt="" style="display:block;width:100%;max-width:528px;height:auto;border:0;border-radius:24px 24px 0 0;"></a>' if vi else '') + f'''<a href="{v}" style="display:block;background:#6B21A8;color:#FFFFFF;text-decoration:none;font-size:17px;line-height:26px;font-weight:800;letter-spacing:0.6px;padding:18px 20px 16px 20px;border-bottom:4px solid #4E1580;border-radius:{'0 0 24px 24px' if vi else '999px'};text-align:center;box-shadow:0 12px 24px rgba(107,33,168,.30);"><span style="display:inline-block;width:28px;height:28px;line-height:28px;border-radius:50%;background:#FFB347;color:#17120F;font-size:11px;text-align:center;vertical-align:middle;margin-right:10px;">►</span><span style="vertical-align:middle;">VER EL VÍDEO{N}{N}→</span></a>
<p style="margin:12px 0 0 0;font-size:12px;line-height:1.4;color:#8C8896;text-align:center;">{e(m['pie_video'])}</p></td>
</tr>
'''
    if m.get('promo_final'): o += promo(m['promo_final'])
    o += fila(T.format('') + f'''<tr><td style="background:#F6F1FC;border:1px solid #E0D0F5;border-radius:22px 22px 22px 6px;padding:20px 22px 22px 22px;font-size:17px;line-height:1.65;color:#2B2832;"><div style="padding-bottom:10px;">{pil('💬' + N + ' Tu turno', '#FFB347', '#17120F', '800')}</div>
{inl(m['turno'])} <strong>Responde a este correo</strong> y me lo cuentas. Leo todas las respuestas.</td></tr></table>''', '28px 36px 0 36px')
    o += fila(T.format(' style="background:#FFFFFF;border:1px solid #E3D5F5;border-radius:22px;box-shadow:0 8px 22px rgba(30,12,56,.07);"') + f'''<tr><td class="sg1" width="100" valign="middle" style="padding:18px 0 18px 24px;"><img src="{ML}rhVy3t4ec9KzYNn6wp7dj5YV6Bm1MxpFkIiOkBGb.png" class="sgi" width="64" height="64" alt="Pelayo" style="display:block;border-radius:50%;border:2px solid #FFFFFF;box-shadow:0 0 0 2px #6B21A8,0 0 0 5px #ECE2F9;"></td>
<td class="sg2" valign="middle" style="padding:18px 18px 18px 10px;font-size:15px;line-height:1.5;color:#131118;"><strong style="font-size:18px;">Pelayo</strong><br>
<span style="color:#6E6A78;">Médico internista · Fuerza Basada en Evidencia</span><br>
<a class="hand" href="{CANAL}" style="display:inline-block;margin-top:7px;background:#F6F1FC;border:1px solid #E0D0F5;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:5px 12px;border-radius:999px;">@fuerzabasadaenevidencia</a></td></tr></table>''')
    o += fila(motivo(m, 3) + T.format(' style="margin:16px 0 18px 0;"') + f'''<tr><td height="1" style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#FFFFFF 0%,#D8C5F1 50%,#FFFFFF 100%);">{N}</td></tr></table>
<p style="margin:0 0 8px 0;font-size:11px;line-height:14px;font-weight:800;letter-spacing:2.4px;text-transform:uppercase;color:#6B21A8;text-align:center;">Fuerza Basada en Evidencia</p>
<p style="margin:0;font-size:12px;line-height:1.75;color:#8C8896;text-align:center;">Recibes este correo porque te suscribiste a la newsletter.<br>
<a href="{{$unsubscribe}}" style="color:#6B21A8;font-weight:600;">Darme de baja</a> · <a href="{{$forward}}" style="color:#6B21A8;font-weight:600;">Reenviar a alguien</a><br>
Fernández de los Ríos 63, 28015 Madrid, España</p>''', '30px 36px 30px 36px')
    barra = f'<tr><td style="height:8px;line-height:8px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#131118 0%,#6B21A8 55%,#FFB347 100%);">{N}</td></tr>'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{e(m['asunto'])}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');@media only screen and (max-width:480px){{{MOVIL}}}
</style>
</head>
<body style="margin:0;padding:0;">
<div style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#EFEAF7;">{e(m['pre'])}{('&#847;&zwnj;' + N) * 25}</div>
{T.format(' style="background:#EFEAF7;"')}<tr><td align="center" style="padding:30px 12px 36px 12px;">
<table role="presentation" cellpadding="0" cellspacing="0" width="600" style="max-width:600px;width:100%;background:#FFFFFF;border:1px solid #E0D6EF;border-radius:32px;overflow:hidden;box-shadow:0 2px 6px rgba(30,12,56,.06),0 28px 60px rgba(30,12,56,.16);font-family:'Poppins',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;color:#131118;">
{barra}
{cabecera(m)}{o}{barra}
</table>
</td></tr></table>
</body>
</html>'''
