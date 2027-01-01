#!/usr/bin/env python3
"""Una sola fuente por semana (22/12/2026). De semanas/<fecha>.md salen el correo del domingo, el articulo de la web y la linea del archivo.
  python3 fuente/correos/semana.py 2026-12-27            escribe correos/boletines/<fecha>-semana.html (el correo, listo para MailerLite)
  python3 fuente/correos/semana.py 2026-12-27 --siempre  lo mismo con el diseno de siempre, aunque el .md lleve `diseno: 2` o 3: <fecha>-siempre.html (es lo que se envia en enero de 2027)
  python3 fuente/correos/semana.py 2026-12-27 --web      ademas, articulos/<nombre>.md y la linea de boletin.json (cuando el correo ya ha salido: hace falta `u:`)
El texto es el de los articulos (markdown sencillo). En la cabecera van tambien las piezas que solo lleva el correo (ver LEEME de semanas/).
  - primer parrafo: entrada grande · «**Etiqueta:** texto» a solas: recuadro negro · «- **cifra** texto» (tres): las tres cifras · «> »: cita
  - «## Lo que cambia» con «1. **titulo** texto» · «## La evidencia» con referencia, comentario y doi · «## Que hacer con esto»
  - una linea que empieza por «[correo] » sale solo en el correo; por «[web] », solo en la web; «[medico] », en su recuadro ambar.
El correo no lleva degradados con letra encima (Gmail en modo oscuro)."""
import html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); F = os.path.dirname(AQUI); WEB = 'https://fuerzabasadaenevidencia.com/'; N = '&nbsp;'; ML = 'https://storage.mlcdn.com/account_image/1626427/'
CANAL = 'https://www.youtube.com/@fuerzabasadaenevidencia'
T = '<table role="presentation" cellpadding="0" cellspacing="0" width="100%"{}>'
def lee(p):
    _, c, b = re.split(r'^---\s*$', open(p, encoding='utf-8').read(), maxsplit=2, flags=re.M); m = {}
    for l in c.strip().splitlines():
        if l.strip() and not l.startswith('#'): k, v = l.split(':', 1); m[k.strip()] = v.strip()
    return m, b.strip()
def e(t): return html.escape(t, quote=False)
def inl(t, col=''):
    t = e(t).replace('\u00a0', N); t = re.sub(r'(\d) (%|€|kg|g|cm|mm|s)\b', r'\1' + N + r'\2', t); t = re.sub(r'(\d) %', r'\1' + N + '%', t)
    t = re.sub(r'\*\*(.+?)\*\*', f'<strong{col}>' + r'\1</strong>', t); t = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', t)
    return re.sub(r'\s*\{\d+:\d\d\}', '', re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2" style="color:#6B21A8;">\1</a>', t))
def fila(c, pad='26px 36px 0 36px', extra=''): return f'<tr>\n<td class="px" style="padding:{pad};{extra}">\n{c}\n</td>\n</tr>\n'
def pil(t, bg='#ECE2F9', col='#6B21A8', w='700'): return f'<span style="display:inline-block;background:{bg};color:{col};white-space:nowrap;font-size:10.5px;line-height:14px;font-weight:{w};letter-spacing:1.5px;text-transform:uppercase;padding:4px 10px;border-radius:999px;">{t}</span>'
def boton(u, t, bg='#FFB347', col='#17120F'): return f'<a href="{html.escape(u)}" style="display:inline-block;margin-top:8px;background:{bg};color:{col};text-decoration:none;font-weight:800;font-size:16px;line-height:20px;padding:15px 28px;border-radius:999px;">{t}</a>'
def seccion(n, t): return T.format('') + f'''<tr>
<td valign="middle" style="white-space:nowrap;"><span style="display:inline-block;background:#6B21A8;color:#FFFFFF;font-size:11px;line-height:14px;font-weight:800;letter-spacing:1px;padding:5px 10px;border-radius:999px;">{n:02d}</span></td>
<td valign="middle" style="white-space:nowrap;padding-left:10px;font-size:11px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#6B21A8;">{e(t)}</td>
<td valign="middle" width="100%" style="padding-left:12px;"><div style="height:2px;line-height:2px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#D8C5F1 0%,#FFFFFF 100%);border-radius:2px;">{N}</div></td>
</tr></table>'''
def video_arriba(m, osc):  # 1/1/2027: el boton del video tambien en la primera pantalla (`boton_arriba: si`); dorado sobre la cabecera oscura
    if m.get('boton_arriba') != 'si': return ''
    v = 'https://youtu.be/' + m['video'] if m.get('video') else CANAL; f, t, s = ('#FFB347', '#17120F', 'rgba(0,0,0,.35)') if osc else ('#6B21A8', '#FFFFFF', 'rgba(107,33,168,.30)')
    g = guia_arriba(m, osc)
    return f'<p style="margin:6px 0 {12 if g else 18}px 0;"><a href="{v}" style="display:block;background:{f};color:{t};text-decoration:none;font-size:17px;line-height:26px;font-weight:800;letter-spacing:0.6px;padding:16px 20px;border-radius:999px;text-align:center;box-shadow:0 12px 24px {s};"><span style="display:inline-block;width:26px;height:26px;line-height:26px;border-radius:50%;background:{t};color:{f};font-size:11px;text-align:center;vertical-align:middle;margin-right:10px;">►</span><span style="vertical-align:middle;">VER EL VÍDEO{N}{N}→</span></a></p>\n' + g
def guia_arriba(m, osc):  # 1/1/2027: la guia gratis justo debajo del boton del video de arriba (`guia_arriba: si`), directa al PDF; en hueco, para que mande el video
    if m.get('guia_arriba') != 'si': return ''
    pdf = m['guia'].split(' | ')[0].strip(); assert pdf.endswith('.pdf'), 'el boton de la guia va siempre directo al PDF'
    f, c, l = ('#131118', '#FFFFFF', '#FFB347') if osc else ('#FFFFFF', '#6B21A8', '#6B21A8')
    return f'<p style="margin:0 0 20px 0;"><a href="{WEB}{pdf}" style="display:block;background:{f};border:2px solid {l};color:{c};text-decoration:none;font-size:15.5px;line-height:24px;font-weight:800;padding:12px 18px;border-radius:999px;text-align:center;">Descargar la guía gratis (PDF){N}{N}↓</a></p>\n'
def cabecera(m):
    osc = m.get('cabecera', 'clara') == 'oscura'; bg, h, p, s = ('#131118', '#FFFFFF', '#B9B4C4', '#3D0F68') if osc else ('#FFFFFF', '#131118', '#4A4653', '#131118'); g = '#9C97A8' if osc else '#6E6A78'
    a, b = [x.strip() for x in m['h1'].split('|')]; tj = [x.strip() for x in m['tarjetas'].split(';')]; w = {3: 32, 4: 24}[len(tj)]
    def t(x):
        on = x.endswith('*'); u, v = x.rstrip('*').split('='); f, c = ('#6B21A8', '#FFFFFF') if on else (('#25222D', '#B9B4C4') if osc else ('#F3F2F6', '#8C8896'))
        return f'<td class="day" width="{w}%" height="78" align="center" valign="middle" style="background:{f};border-top:4px solid #FFB347;border-radius:18px;font-size:10px;line-height:1.4;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:{c};padding:8px 4px;">{e(u.strip())}<br>\n<span class="dayb" style="font-size:19px;line-height:1.25;letter-spacing:0;text-transform:none;font-weight:800;">{e(v.strip())}</span></td>'
    return f'''<tr>
<td bgcolor="{bg}" class="px" style="background:{bg};padding:30px 36px 36px 36px;">
{T.format('')}<tr>
<td width="76" valign="middle"><a href="{CANAL}"><img src="{ML}EfRLoKEfF7WUfIauub3llgbDjDSV13v1G66nO0ll.png" width="60" height="60" alt="Fuerza Basada en Evidencia" style="display:block;border-radius:50%;border:2px solid #6B21A8;background:#FFFFFF;box-shadow:0 0 0 5px rgba({'255,255,255' if osc else '107,33,168'},.16);"></a></td>
<td valign="middle" align="right"><span style="display:inline-block;background:#ECE7F5;color:#6B21A8;font-size:11px;line-height:14px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;padding:9px 16px 9px 14px;border-radius:999px;"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#FFB347;margin-right:8px;vertical-align:middle;box-shadow:0 0 0 3px rgba(255,179,71,.30);"></span>Newsletter · {e(m.get('corto_correo', m['corto']))}</span></td>
</tr></table>
<h1 class="h1" style="margin:32px 0 0 0;font-size:36px;line-height:1.12;font-weight:800;letter-spacing:-1px;color:{h};">{e(a).replace(' / ', '<br>')}</h1>
<div class="h1" style="margin:10px 0 0 0;font-size:36px;line-height:1.2;font-weight:800;letter-spacing:-1px;color:#FFFFFF;"><span style="display:inline-block;background:#6B21A8;color:#FFFFFF;border-radius:14px;padding:3px 15px 5px 15px;box-shadow:5px 6px 0 {s};">{e(b)}</span></div>
{T.format(' style="margin:22px 0 14px 0;"')}<tr>
<td valign="middle" style="padding-right:14px;"><p style="margin:0;font-size:16px;line-height:1.55;color:{p};">{inl(m['entradilla'])}</p></td>
''' + (f'''<td width="132" valign="middle" align="right"><img class="hi" src="{m['foto'].split(' | ')[0]}" width="124" height="124" alt="{html.escape(m['foto'].split(' | ')[1])}" style="display:block;border-radius:50%;border:4px solid #FFFFFF;box-shadow:5px 6px 0 {s};"></td>
''' if m.get('foto') else '') + f'''</tr></table>
{video_arriba(m, osc)}<p style="margin:0 0 22px 0;"><span style="display:inline-block;border:1px solid {g};border-radius:999px;padding:5px 12px;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:{g};white-space:nowrap;">⏱{N} Lectura de {m.get('minutos', '3')} minutos</span></p>
{T.format('')}<tr>
''' + f'\n<td width="1%">{N}</td>\n'.join(map(t, tj)) + f'''
</tr></table>
<p style="margin:12px 0 0 0;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:{g};text-align:center;">{e(m['pie_tarjetas'])}</p>
</td>
</tr>
''' + ('' if osc else fila(T.format('') + f'<tr><td style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;">{N}</td></tr></table>', '0 36px'))
def cifras(L):
    est = [('#ECE2F9', 'border:1px solid #DCCBF3;', '#6B21A8', '#4A3A5A', '#6B21A8'), ('#131118', 'box-shadow:0 10px 22px rgba(19,17,24,.22);', '#FFFFFF', '#B9B4C4', '#FFB347'), ('#F3F2F6', 'border:1px solid #E4E1EA;', '#131118', '#4A4653', '#131118')]
    return fila(T.format('') + '<tr>\n' + f'\n<td width="2%">{N}</td>\n'.join(f'''<td width="32%" height="126" align="center" valign="middle" style="background:{b};border-radius:20px;{x}padding:14px 10px;">
<div class="stat{" st2" if len(v) > 9 else ""}" style="font-size:29px;line-height:1.15;font-weight:800;letter-spacing:-0.6px;white-space:nowrap;color:{c};">{inl(v)}</div>
<div style="width:22px;height:3px;line-height:3px;font-size:0;background:{r};border-radius:3px;margin:8px auto 0 auto;">{N}</div>
<div style="font-size:12px;line-height:1.4;color:{d};padding-top:7px;">{inl(t)}</div></td>''' for (v, t), (b, x, c, d, r) in zip(L, est)) + '\n</tr></table>')
def caja(t, x, sg='!'): return fila(T.format('') + f'''<tr>
<td class="mz1" width="108" align="center" valign="middle" style="background:#131118;border-radius:18px 0 0 18px;padding:16px 8px;font-size:11px;line-height:1.3;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;color:#FFFFFF;"><span style="display:inline-block;width:22px;height:22px;line-height:22px;border-radius:50%;background:#FFB347;color:#131118;font-size:13px;font-weight:800;letter-spacing:0;margin-bottom:6px;">{sg}</span><br>{e(t)}</td>
<td valign="middle" style="background:#F3F2F6;border-radius:0 18px 18px 0;padding:16px 18px;font-size:15.5px;line-height:1.5;font-weight:600;color:#131118;">{inl(x)}</td>
</tr></table>''', '22px 36px 0 36px')
def cita(t): return fila(T.format('') + f'''<tr><td style="background:#FAF7FD;border-left:4px solid #6B21A8;border-radius:0 20px 20px 0;padding:14px 26px 22px 26px;">
<div style="font-family:Georgia,serif;font-size:64px;line-height:44px;color:#D8C5F1;padding-top:14px;">“</div>
<div style="font-family:Georgia,'Times New Roman',serif;font-style:italic;font-size:20.5px;line-height:1.45;color:#131118;">{inl(t)}</div>
<div style="font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#8C8896;padding-top:12px;"><span style="display:inline-block;width:18px;height:18px;line-height:18px;border-radius:50%;background:#6B21A8;color:#FFFFFF;font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:7px;">▶</span><span style="vertical-align:middle;">Del vídeo de esta semana</span></div>
</td></tr></table>''')
def tarjeta_n(i, t, x): return f'''<tr><td style="background:#FFFFFF;border:1px solid #ECE7F3;border-left:4px solid #6B21A8;border-radius:20px;padding:18px 20px;box-shadow:0 8px 22px rgba(30,12,56,.07);">
{T.format('')}<tr><td width="54" valign="top"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="36" height="36" align="center" valign="middle" style="background:#6B21A8;border-radius:50%;font-size:15px;line-height:36px;box-shadow:0 0 0 5px #ECE2F9;"><strong style="color:#ffffff">{i}</strong></td></tr></table></td>
<td valign="top" style="font-size:16px;line-height:1.6;color:#2B2832;"><div style="font-size:17.5px;line-height:1.35;font-weight:800;color:#131118;padding:5px 0 6px 0;">{inl(t)}</div>
{inl(x)}</td></tr></table>
</td></tr>'''
def estudio(i, ref, etq, txt, doi):
    m = re.match(r'(.+?\(\d{4}\)\.)\s*(.*)$', ref); et = ''.join(f'<span style="display:inline-block;background:#F3F2F6;color:#4A4653;font-size:10px;line-height:12px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;padding:5px 9px;border-radius:999px;margin:0 6px 6px 0;">{e(x.strip())}</span>' for x in etq)
    return T.format(f' style="margin-top:{14 if not i else 10}px;background:#FFFFFF;border:1px solid #EEE9F4;border-radius:16px;"') + f'''<tr><td class="evc" style="padding:16px 18px 18px 18px;">
<div style="padding-bottom:6px;">{et}</div>
<p style="margin:0 0 8px 0;"><strong>{e(m.group(1))}</strong> {re.sub(r'([.?]) ([^.?]+), (?=\d)', r'\1 <em>\2</em>, ', inl(m.group(2)), count=1)}</p>
<p style="margin:0 0 14px 0;">{inl(txt)}</p>
<a class="doi" href="https://doi.org/{doi}" style="display:inline-block;background:#FFFFFF;border:1.5px solid #6B21A8;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:8px 15px;border-radius:999px;">DOI {doi} →</a>
</td></tr></table>'''
def pasos(m):
    L = [x.strip().rstrip('*').split('=') for x in m['pasos'].split(';')]; n = len(L)
    o = T.format('') + '<tr>\n' + '\n<td class="arr" width="3%" align="center" valign="middle" style="font-size:15px;line-height:1;color:#C9C6D1;">›</td>\n'.join(
        f'<td class="blk" width="22%" height="72" align="center" valign="middle" style="background:{"#6B21A8;box-shadow:0 8px 18px rgba(107,33,168,.28)" if i == n - 1 else "#ECE2F9"};border-radius:16px;font-size:11px;line-height:1.35;font-weight:700;color:{"#FFFFFF" if i == n - 1 else "#131118"};padding:7px 3px;"><span style="font-size:15px;font-weight:800;color:{"#FFFFFF" if i == n - 1 else "#6B21A8"};">{e(a.strip())}</span><br>\n{e(b.strip())}</td>' for i, (a, b) in enumerate(L)) + '\n</tr></table>'
    if m.get('claves'):
        o += T.format(' style="margin-top:10px;"') + '<tr>\n' + f'\n<td width="2%">{N}</td>\n'.join(f'<td class="spec" width="32%" height="62" align="center" valign="middle" style="background:#FBF9FE;border:1px solid #E9DFF6;border-radius:16px;font-size:12px;line-height:1.35;color:#4A4653;padding:7px 4px;"><span style="font-size:16px;line-height:1.2;">{x[0].strip()}</span><br>\n<strong style="font-size:15px;color:#131118;">{e(x[1].strip())}</strong><br>\n{e(x[2].strip())}</td>' for x in (y.split('=') for y in m['claves'].split(';'))) + '\n</tr></table>'
    return o
def medico(t): return T.format(' style="margin-top:14px;"') + f'''<tr><td width="44" valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-right:0;border-radius:16px 0 0 16px;padding:15px 0 15px 16px;font-size:20px;line-height:24px;">🩺</td>
<td valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-left:0;border-radius:0 16px 16px 0;padding:14px 16px 14px 8px;font-size:15px;line-height:1.6;color:#3A2A14;">{inl(t)}</td></tr></table>'''
def promo(t):  # etiqueta | sobretitulo | titulo | parrafo // parrafo | boton | enlace | pie
    a, b, c, ps, bt, u, pie = [x.strip() for x in t.split(' | ')][:7]  # el octavo (imagen) solo lo pinta el diseno 2
    return fila(T.format(' bgcolor="#6B21A8" style="background:#6B21A8;border-radius:22px;box-shadow:0 14px 30px rgba(78,21,128,.26);"') + f'''<tr><td class="rvp" style="padding:24px 26px 26px 26px;">
<p class="revl" style="margin:0 0 14px 0;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#E3CFF7;"><span style="display:inline-block;background:#FFB347;color:#17120F;padding:4px 10px;border-radius:999px;">{e(a)}</span>{N}{N} {e(b)}</p>
<p class="rev" style="margin:0 0 12px 0;font-size:24px;line-height:1.2;font-weight:800;letter-spacing:-0.4px;color:#FFFFFF;">{e(c)}</p>
''' + '\n'.join(f'<p style="margin:0 0 12px 0;font-size:15px;line-height:1.6;color:#F4E9FB;">{inl(x, " style=" + chr(34) + "color:#FFFFFF;" + chr(34))}</p>' for x in ps.split(' // ')) + f'\n{boton(u, e(bt) + " →")}\n' + (f'<p style="margin:14px 0 0 0;font-size:12.5px;line-height:1.5;color:#D9C2EE;">{e(pie)}</p>\n' if pie else '') + '</td></tr></table>', '30px 36px 0 36px')
MOVIL = '.px{padding-left:20px !important;padding-right:20px !important;}.h1{font-size:27px !important;}.day{font-size:9px !important;letter-spacing:.2px !important;padding:8px 2px !important;}.dayb{font-size:14px !important;}.lead{font-size:17px !important;}.hi{width:96px !important;height:96px !important;}.hand{font-size:10.5px !important;padding:4px 7px !important;white-space:nowrap !important;}.sg1{width:60px !important;padding-left:14px !important;}.sg2{padding-left:10px !important;padding-right:10px !important;}.sgi{width:56px !important;height:56px !important;}.evb{padding:18px 14px 20px 14px !important;}.evc{padding:14px 14px 16px 14px !important;}.doi{font-size:11px !important;padding:8px 12px !important;overflow-wrap:anywhere !important;}.stat{font-size:22px !important;}.st2{white-space:normal !important;}.blk{font-size:10px !important;width:24% !important;}.arr{display:none !important;width:0 !important;}.mz1{width:78px !important;padding:14px 4px !important;}.rev{font-size:21px !important;}.revl{font-size:10px !important;letter-spacing:0.8px !important;}.rvp{padding:22px 18px 24px 18px !important;}.gcv{display:block !important;width:auto !important;padding:20px 20px 0 20px !important;}.gcvi{width:64px !important;}.gtx{display:block !important;width:auto !important;padding:14px 20px 0 20px !important;font-size:14.5px !important;}.gbt{display:block !important;width:auto !important;text-align:left !important;padding:14px 20px 20px 20px !important;}.spec{font-size:11px !important;}.evt{display:block !important;width:auto !important;}.evp{display:block !important;width:auto !important;text-align:left !important;padding-top:8px !important;}'
def correo(m, b, fecha):
    o, L = '', [x.strip() for x in re.split(r'\n\s*\n', b)]; L = [x for x in L if not x.startswith('[web] ')]; sec, k = '', 0; intro = True; lead = False; ps = []; ev = []; hacer = []
    def suelta():
        nonlocal o, ps
        if ps: o += fila('\n'.join(ps), '34px 36px 0 36px' if intro_f[0] else '16px 36px 0 36px', 'font-size:17px;line-height:1.7;color:#2B2832;'); intro_f[0] = False; ps = []
    intro_f = [True]
    ps.append(f'<p style="margin:0;font-size:21px;line-height:1.3;font-weight:800;color:#131118;">Hola,</p>\n<table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 16px 0;"><tr><td width="34" height="4" style="width:34px;height:4px;line-height:4px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#6B21A8 0%,#FFB347 100%);border-radius:4px;">{N}</td></tr></table>')
    for x in L:
        x = re.sub(r'^\[correo\] ', '', x)
        if x.startswith('## '):
            suelta(); sec = x[3:].strip().lower(); k += sec != 'la evidencia'; continue
        if not sec:
            c = [re.match(r'- \*\*(.+?):?\*\*\s*(.*)$', y) for y in x.split('\n')]
            q = re.match(r'\*\*([^*]+?):\*\*\s*(.*)$', x, re.S)
            if all(c) and len(c) == 3: suelta(); o += cifras([(y.group(1), y.group(2)) for y in c])
            elif x.startswith('> '): suelta(); o += cita(x[2:])
            elif q: suelta(); o += caja(q.group(1), q.group(2), m.get('signo', '!'))
            elif not lead: lead = True; ps.append(f'<p class="lead" style="margin:0 0 16px 0;font-size:18.5px;line-height:1.6;font-weight:500;color:#131118;">{inl(x)}</p>')
            else: ps.append(f'<p style="margin:0 0 16px 0;">{inl(x)}</p>')
        elif sec == 'lo que cambia':
            it = [re.match(r'\d+\. \*\*(.+?)\*\*\s*(.*)$', y) for y in x.split('\n')]
            if all(it):
                o += fila(T.format('') + (f'\n<tr><td style="height:14px;line-height:14px;font-size:0;">{N}</td></tr>\n').join(tarjeta_n(i, y.group(1), y.group(2)) for i, y in enumerate(it, 1)) + '</table>', '0 36px 0 36px')
            else: o += fila(seccion(k, 'Lo que cambia') + f'\n<p style="margin:12px 0 18px 0;font-size:17px;line-height:1.6;color:#2B2832;">{inl(x)}</p>', '38px 36px 0 36px')
        elif sec == 'la evidencia': ev.append(x)
        else: hacer.append(x)
    suelta()
    est = []; et = [x.split(',') for x in m['etiquetas'].split(';')]
    for i in range(0, len(ev), 3):
        r, t, d = ev[i:i + 3]; doi = re.search(r'doi\.org/([^)\s]+)', d).group(1); est.append(estudio(i // 3, r.strip('*'), et[i // 3], t, doi))
    o += fila(T.format(' style="background:#FAFAFA;border:1px solid #E8E2F0;border-radius:22px;"') + f'''<tr><td class="evb" style="padding:22px 22px 24px 22px;font-size:14px;line-height:1.6;color:#2B2832;">
{T.format('')}<tr><td class="evt" valign="middle" style="white-space:nowrap;font-size:12px;line-height:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6B21A8;">📄 La evidencia</td>
<td class="evp" valign="middle" align="right"><span style="display:inline-block;white-space:nowrap;background:#ECE2F9;color:#6B21A8;font-size:10px;line-height:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:6px 10px;border-radius:999px;">✓ Comprobada en PubMed</span></td></tr></table>
''' + '\n'.join(est) + '\n</td></tr></table>', '30px 36px 0 36px')
    if m.get('promo'): o += promo(m['promo'])
    im = m.get('imagen', '').split(' | ')
    o += fila(seccion(k, 'Qué hacer con esto') + f'\n<p style="margin:12px 0 16px 0;">{inl(hacer[0])}</p>\n' + (f'<img src="{im[0]}" width="528" alt="{html.escape(im[1])}" style="display:block;width:100%;max-width:528px;height:auto;border:1px solid #ECE7F3;border-radius:22px;margin:0 0 14px 0;box-shadow:0 10px 24px rgba(30,12,56,.10);">\n' if len(im) > 1 else '') + (pasos(m) if m.get('pasos') else '') + ''.join(
        medico(x[9:]) if x.startswith('[medico] ') else f'\n<p style="margin:18px 0 0 0;">{inl(x)}</p>' for x in hacer[1:]), '38px 36px 0 36px', 'font-size:17px;line-height:1.7;color:#2B2832;')
    o += fila(T.format('') + f'''<tr><td align="center" valign="middle" bgcolor="#6B21A8" style="background:#6B21A8;border-radius:24px;padding:30px;box-shadow:0 14px 30px rgba(78,21,128,.28);">
<div style="font-family:Georgia,serif;font-size:64px;line-height:42px;color:#D8C5F1;padding-top:12px;">“</div>
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-style:italic;font-size:23px;line-height:1.4;color:#FFFFFF;">{e(m['frase']).replace(' / ', '<br>' + chr(10))}</p>
<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:16px auto 0 auto;"><tr><td width="34" height="3" style="width:34px;height:3px;line-height:3px;font-size:0;background:#FFB347;border-radius:3px;">{N}</td></tr></table>
<p style="margin:12px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#D8C5F1;">Pelayo · médico internista</p></td></tr></table>''', '32px 36px 0 36px')
    o += fila(T.format(' style="background:#FCFAFF;border:2px dashed #D8C5F1;border-radius:22px;"') + f'''<tr><td width="54" valign="top" style="padding:24px 0 20px 22px;"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="26" height="26" style="background:#FFFFFF;border:2px solid #6B21A8;border-radius:8px;font-size:0;line-height:0;box-shadow:3px 3px 0 #ECE2F9;">{N}</td></tr></table></td>
<td valign="top" style="padding:20px 22px 22px 4px;font-size:16px;line-height:1.6;color:#2B2832;"><div style="padding-bottom:8px;">{pil('Tarea de la semana')}</div>
<strong>Esta semana te propongo una sola cosa:</strong> {inl(m['tarea'])}</td></tr></table>''')
    if m.get('guia'):
        pdf, alt, tx = [x.strip() for x in m['guia'].split(' | ')]; assert pdf.endswith('.pdf'), 'el boton de la guia va siempre directo al PDF'
        o += fila(T.format(' style="background:#131118;border-radius:22px;"') + f'''<tr><td class="gcv" width="96" valign="middle" style="padding:20px 0 20px 22px;"><a href="{WEB}{pdf}"><img class="gcvi" src="{WEB}correo/boletin/{fecha}-guia.jpg" width="74" alt="Portada de la guía {html.escape(alt)}" style="display:block;width:74px;height:auto;border:0;border-radius:8px;box-shadow:0 6px 14px rgba(0,0,0,.35);"></a></td>
<td class="gtx" valign="middle" style="padding:20px 8px 20px 16px;font-size:15px;line-height:1.5;color:#E7E3EE;"><div style="padding-bottom:8px;">{pil('Guía gratis · PDF', '#FFB347', '#17120F', '800')}</div>
{inl(tx)}</td>
<td class="gbt" width="132" align="right" valign="middle" style="padding:20px 22px 20px 0;"><a href="{WEB}{pdf}" style="display:inline-block;background:#FFFFFF;color:#6B21A8;font-size:13px;line-height:16px;font-weight:800;text-decoration:none;padding:12px 16px;border-radius:999px;white-space:nowrap;">Descargar ↓</a></td></tr></table>''', '14px 36px 0 36px')
    v = 'https://youtu.be/' + m['video'] if m.get('video') else CANAL
    o += f'''<tr>
<td align="center" class="px" style="padding:28px 36px 0 36px;"><a href="{v}" style="display:block;background:#6B21A8;color:#FFFFFF;text-decoration:none;font-size:17px;line-height:26px;font-weight:800;letter-spacing:0.6px;padding:18px 20px;border-radius:999px;text-align:center;box-shadow:0 12px 24px rgba(107,33,168,.30);"><span style="display:inline-block;width:26px;height:26px;line-height:26px;border-radius:50%;background:#FFFFFF;color:#6B21A8;font-size:11px;text-align:center;vertical-align:middle;margin-right:10px;">►</span><span style="vertical-align:middle;">VER EL VÍDEO{N}{N}→</span></a>
<p style="margin:12px 0 0 0;font-size:12px;line-height:1.4;color:#8C8896;text-align:center;">{e(m['pie_video'])}</p></td>
</tr>
'''
    if m.get('promo_final'): o += promo(m['promo_final'])
    o += fila(T.format('') + f'''<tr><td style="border-top:1px solid #E9E6EF;padding-top:24px;font-size:17px;line-height:1.65;color:#2B2832;"><div style="padding-bottom:10px;">{pil('💬' + N + ' Tu turno')}</div>
{inl(m['turno'])} <strong>Responde a este correo</strong> y me lo cuentas. Leo todas las respuestas.</td></tr></table>''', '28px 36px 0 36px')
    o += fila(T.format(' style="background:#F7F6F9;border:1px solid #ECE9F1;border-radius:22px;"') + f'''<tr><td class="sg1" width="96" valign="middle" style="padding:18px 0 18px 22px;"><img src="{ML}rhVy3t4ec9KzYNn6wp7dj5YV6Bm1MxpFkIiOkBGb.png" class="sgi" width="64" height="64" alt="Pelayo" style="display:block;border-radius:50%;border:2px solid #6B21A8;box-shadow:0 0 0 5px #ECE2F9;"></td>
<td class="sg2" valign="middle" style="padding:18px 18px 18px 10px;font-size:15px;line-height:1.5;color:#131118;"><strong style="font-size:17px;">Pelayo</strong><br>
<span style="color:#8C8896;">Médico internista · Fuerza Basada en Evidencia</span><br>
<a class="hand" href="{CANAL}" style="display:inline-block;margin-top:6px;background:#FFFFFF;border:1px solid #E0D0F5;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:4px 11px;border-radius:999px;">@fuerzabasadaenevidencia</a></td></tr></table>''')
    o += fila(T.format(' style="margin:0 0 18px 0;"') + f'''<tr><td height="1" style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#FFFFFF 0%,#D8C5F1 50%,#FFFFFF 100%);">{N}</td></tr></table>
<p style="margin:0 0 8px 0;font-size:11px;line-height:14px;font-weight:800;letter-spacing:2px;text-transform:uppercase;color:#6B21A8;text-align:center;">Fuerza Basada en Evidencia</p>
<p style="margin:0;font-size:12px;line-height:1.7;color:#8C8896;text-align:center;">Recibes este correo porque te suscribiste a la newsletter.<br>
<a href="{{$unsubscribe}}" style="color:#6B21A8;">Darme de baja</a> · <a href="{{$forward}}" style="color:#6B21A8;">Reenviar a alguien</a><br>
Fernández de los Ríos 63, 28015 Madrid, España</p>''', '28px 36px 34px 36px')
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
<div style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#F3F2F6;">{e(m['pre'])}{('&#847;&zwnj;' + N) * 25}</div>
{T.format(' style="background:#F3F2F6;"')}<tr><td align="center" style="padding:30px 12px 34px 12px;">
<table role="presentation" cellpadding="0" cellspacing="0" width="600" style="max-width:600px;width:100%;background:#FFFFFF;border:1px solid #E4DEEE;border-radius:30px;overflow:hidden;box-shadow:0 22px 54px rgba(30,12,56,.12);font-family:'Poppins',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;color:#131118;">
<tr><td style="height:6px;line-height:6px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#131118 0%,#6B21A8 55%,#FFB347 100%);">{N}</td></tr>
{cabecera(m)}{o}</table>
</td></tr></table>
</body>
</html>'''
ART = ('slug', 'fecha', 'u', 'titulo', 'corto', 'desc', 'video', 'img', 'rel')
def articulo(m, b):
    ls = [x for x in re.split(r'\n\s*\n', b) if not x.startswith('[correo] ')]; ls = [re.sub(r'^\[(web|medico)\] ', '', x) for x in ls]
    if m.get('claves'):  # en la web, las tres pautas van como puntos detras de la primera frase de «Que hacer con esto»
        i = next(i for i, x in enumerate(ls) if x.startswith('## Qué hacer')) + 1; ls.insert(i + 1, '\n'.join(f'- **{y.split("=")[1].strip()}:** {y.split("=")[2].strip()}.' for y in m['claves'].split(';')))
        if m.get('pasos'): ls.insert(i + 1, '\n'.join(f'- **{y.split("=")[0].strip()}:** {y.split("=")[1].strip().rstrip("*").lower()}.' for y in m['pasos'].split(';')))
    return '---\n' + ''.join(f'{k}: {m[k]}\n' for k in ART if m.get(k)) + '---\n' + '\n\n'.join(ls) + '\n'
if __name__ == '__main__':
    f = sys.argv[1]; m, b = lee(os.path.join(F, 'semanas', f + '.md')); m.setdefault('fecha', f); m.setdefault('titulo', m['asunto'])
    h = (__import__('semana' + m['diseno']).correo if m.get('diseno') in ('2', '3') and '--siempre' not in sys.argv else correo)(m, b, f); sal = os.path.join(AQUI, 'boletines', f + ('-siempre.html' if '--siempre' in sys.argv else '-semana.html')); open(sal, 'w', encoding='utf-8').write(h); print('correo:', os.path.relpath(sal, F), len(h.encode()), 'bytes', '· OJO, Gmail corta a partir de 102 KB' if len(h.encode()) > 95000 else '')
    if not os.path.exists(os.path.join(os.path.dirname(F), 'correo', 'boletin', f + '-guia.jpg')) and m.get('guia'): print(f'AVISO: falta la portada de la guía, correo/boletin/{f}-guia.jpg (240 px de ancho)')
    if not m.get('video'): print('AVISO: sin `video:`, el botón lleva al canal')
    if '--web' in sys.argv:
        assert m.get('u'), 'falta `u:` (la versión web del envío, de MailerLite)'
        p = os.path.join(F, 'articulos', m['archivo'] + '.md'); open(p, 'w', encoding='utf-8').write(articulo(m, b)); print('artículo:', os.path.relpath(p, F))
        j = os.path.join(F, 'boletin.json'); L = json.load(open(j, encoding='utf-8'))
        if not any(x['f'] == m['fecha'] for x in L): L.insert(0, {'f': m['fecha'], 'tema': m['tema'], 'asunto': m['asunto'], 'u': m['u']}); L.sort(key=lambda x: x['f'], reverse=True); open(j, 'w', encoding='utf-8').write(json.dumps(L, ensure_ascii=False, indent=1) + '\n'); print('archivo: línea añadida')
