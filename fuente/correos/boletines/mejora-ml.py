"""Pone a un boletin de MailerLite («BORRADOR v3») las mejoras de diseno del 13 y el 20/12, sin cambiar sus palabras (22/12/2026).
Uso: python3 mejora-ml.py 2026-12-27     lee <fecha>-antes.html (lo que hay en MailerLite) y escribe <fecha>-mejorado.html
Lo que cambia de un boletin a otro va en CASOS. Despues de esto se pasa gmail.py (lo hace solo) y se sube con &nbsp; en vez del caracter.
Para uno nuevo: anadir su fecha a CASOS y su portada en correo/boletin/<fecha>-guia.jpg (240 px de ancho)."""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('gmail_fbe', os.path.join(AQUI, 'gmail.py')); gmail = importlib.util.module_from_spec(_s); _s.loader.exec_module(gmail)
WEB = 'https://fuerzabasadaenevidencia.com/'
N = '\u00a0'

def tarjeta(eti, tit, parrafos, boton, enlace, pie):
    ps = ''.join(f'<p style="margin:0 0 12px 0;font-size:15px;line-height:1.6;color:#F4E9FB;">{p}</p>\n' for p in parrafos)
    return f'''<tr>
<td class="px" style="padding:30px 36px 0 36px;">
<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#6B21A8" style="background:#6B21A8;border-radius:22px;box-shadow:0 14px 30px rgba(78,21,128,.26);">
<tr>
<td class="rvp" style="padding:24px 26px 26px 26px;">
<p class="revl" style="margin:0 0 14px 0;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#E3CFF7;"><span style="display:inline-block;background:#FFB347;color:#17120F;padding:4px 10px;border-radius:999px;">{eti[0]}</span>{N}{N} {eti[1]}</p>
<p class="rev" style="margin:0 0 12px 0;font-size:24px;line-height:1.2;font-weight:800;letter-spacing:-0.4px;color:#FFFFFF;">{tit}</p>
{ps}<a href="{enlace}" style="display:inline-block;margin-top:8px;background:#FFB347;color:#17120F;text-decoration:none;font-weight:800;font-size:16px;line-height:20px;padding:15px 28px;border-radius:999px;">{boton}</a>
<p style="margin:14px 0 0 0;font-size:12.5px;line-height:1.5;color:#D9C2EE;">{pie}</p>
</td>
</tr>
</table>
</td>
</tr>
'''

CASOS = {
 '2026-12-27': {'pdf': WEB + 'guia-mes-a-mes/guia-un-ano-de-fuerza-mes-a-mes.pdf', 'alt': 'Portada de la guía Un año de fuerza, mes a mes', 'insignia': ('La cuenta', '='),
   'iconos': (('📝', 'El primer día'), ('📅', 'Desde el mes 4'), ('⚖️', 'Al año')),
   # Datos de la pagina /revision/ que sale el 24/12 (aprobada por Pelayo): suscripcion desde el 1/1, 0,99 €/mes, numero 2 el 29/1
   'bloque': tarjeta(('Nuevo', 'Revisión de evidencia FBE'), 'Seis estudios del mes, en fichas de un minuto',
     ['El número 1 salió el viernes 25 de diciembre. Cada mes leo seis estudios recientes y de cada uno te cuento qué hicieron, qué encontraron, cuánto fiarse y qué cambia en el gimnasio y en la consulta.',
      '<strong style="color:#FFFFFF;">La suscripción abre el 1 de enero</strong> y cuesta 0,99 € al mes, IVA incluido y sin permanencia. El número 2 sale el viernes 29 de enero.'],
     'Avísame cuando abra →', WEB + 'revision/', 'Sin compromiso · Sin tarjeta · Baja cuando quieras')},
 '2027-01-03': {'pdf': WEB + 'guia-primeras-semanas/guia-las-primeras-4-semanas.pdf', 'alt': 'Portada de la guía Las primeras 4 semanas', 'insignia': ('Con un matiz', '!'),
   'iconos': (('🟢', 'Te sobran 4-5'), ('🟡', 'Te sobran 3'), ('🟠', 'Te sobran 2')),
   'medico': 'La parte de médico: ',
   # Texto aprobado del bloque «¿Y en la semana 5?» de la pagina de la guia. SOLO si Pelayo da el visto bueno el 3/1 (FBE Esencial sigue oculta hasta entonces)
   'bloque_final': tarjeta(('Después de la semana 4', 'FBE Esencial'), '¿Y en la semana 5?',
     ['Estas cuatro semanas están también en la app con la que trabajo con mis atletas: te dice qué toca cada día, apuntas tus kilos y en la cuarta semana guarda tus marcas. Desde la quinta, te prepara cada semana la siguiente con mis reglas de progresión.'],
     'Ver FBE Esencial →', WEB + 'esencial?utm_source=boletin&amp;utm_medium=email&amp;utm_campaign=esencial-0301', 'Plazas de fundador hasta el domingo 10 de enero, o hasta que se llenen. Empezamos todos el lunes 11.')},
}

MOVIL = ('.stat{font-size:22px !important;}.blk{font-size:10px !important;width:24% !important;}.arr{display:none !important;width:0 !important;}.mz1{width:78px !important;padding:14px 4px !important;}'
 '.rev{font-size:21px !important;}.revl{font-size:10px !important;letter-spacing:0.8px !important;}.rvp{padding:22px 18px 24px 18px !important;}'
 '.gcv{display:block !important;width:auto !important;padding:20px 20px 0 20px !important;}.gcvi{width:64px !important;}'
 '.gtx{display:block !important;width:auto !important;padding:14px 20px 0 20px !important;font-size:14.5px !important;}.gbt{display:block !important;width:auto !important;text-align:left !important;padding:14px 20px 20px 20px !important;}'
 '.spec{font-size:11px !important;}.evt{display:block !important;width:auto !important;}.evp{display:block !important;width:auto !important;text-align:left !important;padding-top:8px !important;}')

def mejora(t, c, final=True):
    def rep(a, b, n=1):
        nonlocal t
        k = t.count(a)
        if (n is None and not k) or (n is not None and k != n): sys.exit(f'ERROR: esperaba {n} y hay {k}: {a[:150]}')
        t = t.replace(a, b)
    G = 'background-image:linear-gradient(135deg,#7B2CC2 0%,#4F1583 100%);'
    # estilos del movil
    t = re.sub(r'\.stat\{font-size:19px !important;\}|\.blk\{font-size:10px !important;\}', '', t)
    i = t.index('}\n</style>'); t = t[:i] + MOVIL + t[i:]
    rep('<meta name="color-scheme" content="light">', '<meta name="color-scheme" content="light">\n<meta name="supported-color-schemes" content="light">')
    # vista previa de la bandeja, con relleno para que no se cuele el principio del correo
    m = re.search(r'<div style="display:none;max-height:0;overflow:hidden;color:#F3F2F6;">(.*?)</div>', t)
    rep(m.group(0), '<div style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#F3F2F6;">' + m.group(1) + ('&#847;&zwnj;' + N) * 25 + '</div>')
    # franja de arriba, punto dorado y reloj
    rep('background-image:linear-gradient(90deg,#8B4BC8,#4E1580);', 'background-image:linear-gradient(90deg,#131118 0%,#6B21A8 55%,#FFB347 100%);')
    rep('border-radius:50%;background:#6B21A8;margin-right:8px;vertical-align:middle;"></span>Newsletter', 'border-radius:50%;background:#FFB347;margin-right:8px;vertical-align:middle;box-shadow:0 0 0 3px rgba(255,179,71,.30);"></span>Newsletter')
    m = re.search(r'<h1 class="h1" style="margin:10px 0 0 0;(.*?)</h1>', t, re.S); rep(m.group(0), '<div class="h1" style="margin:10px 0 0 0;' + m.group(1) + '</div>')
    rep('>Lectura de 3 minutos</span>', f'>⏱{N} Lectura de 3 minutos</span>')
    # tarjetas de la cabecera, con borde dorado
    t, k = re.subn(r'(<td class="day" [^>]*?style="background:#[0-9A-F]{6};)border-radius:18px;', r'\1border-top:4px solid #FFB347;border-radius:18px;', t); assert k in (3, 4), k
    # subrayado de «Hola,»
    rep('<td style="width:34px;height:4px;line-height:4px;font-size:0;background:#6B21A8;border-radius:4px;">', '<td width="34" height="4" style="width:34px;height:4px;line-height:4px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#6B21A8 0%,#FFB347 100%);border-radius:4px;">')
    # insignia del recuadro negro
    e, s = c['insignia']
    t, k = re.subn(r'<td (width="108" align="center" valign="middle" style="background:#131118;[^>]*>)' + e + '</td>',
        r'<td class="mz1" \1<span style="display:inline-block;width:22px;height:22px;line-height:22px;border-radius:50%;background:#FFB347;color:#131118;font-size:13px;font-weight:800;letter-spacing:0;margin-bottom:6px;">' + s + '</span><br>' + e + '</td>', t); assert k == 1
    # barritas bajo las tres cifras
    col = iter(('#6B21A8', '#FFB347', '#131118'))
    t, k = re.subn(r'(<div class="stat"[^>]*>.*?</div>)', lambda m: m.group(1) + f'\n<div style="width:22px;height:3px;line-height:3px;font-size:0;background:{next(col)};border-radius:3px;margin:8px auto 0 auto;">{N}</div>', t); assert k == 3
    # triangulo en «Del vídeo de esta semana»
    rep('padding-top:12px;">Del vídeo de esta semana</div>', 'padding-top:12px;"><span style="display:inline-block;width:18px;height:18px;line-height:18px;border-radius:50%;background:#6B21A8;color:#FFFFFF;font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:7px;">▶</span><span style="vertical-align:middle;">Del vídeo de esta semana</span></div>')
    # lineas que se desvanecen, tarjetas numeradas con borde, DOI ligeros
    rep('<div style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;">', '<div style="height:2px;line-height:2px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#D8C5F1 0%,#FFFFFF 100%);border-radius:2px;">', 2)
    rep('<td style="background:#FFFFFF;border:1px solid #ECE7F3;border-radius:20px;', '<td style="background:#FFFFFF;border:1px solid #ECE7F3;border-left:4px solid #6B21A8;border-radius:20px;', 3)
    rep('style="display:inline-block;background:#6B21A8;color:#FFFFFF;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:9px 16px;border-radius:999px;">DOI', 'style="display:inline-block;background:#FFFFFF;border:1.5px solid #6B21A8;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:8px 15px;border-radius:999px;">DOI', None)
    rep('<td valign="middle" style="white-space:nowrap;font-size:12px;line-height:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6B21A8;">📄', '<td class="evt" valign="middle" style="white-space:nowrap;font-size:12px;line-height:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6B21A8;">📄')
    rep('<td valign="middle" align="right"><span style="display:inline-block;background:#ECE2F9;color:#6B21A8;font-size:10px;', '<td class="evp" valign="middle" align="right"><span style="display:inline-block;white-space:nowrap;background:#ECE2F9;color:#6B21A8;font-size:10px;')
    # imagen con borde y sombra, flechas que se ocultan en el movil, iconos
    rep('height:auto;border:0;border-radius:22px;margin:0 0 14px 0;">', 'height:auto;border:1px solid #ECE7F3;border-radius:22px;margin:0 0 14px 0;box-shadow:0 10px 24px rgba(30,12,56,.10);">')
    rep('<td width="3%" align="center" valign="middle" style="font-size:15px;line-height:1;color:#C9C6D1;">›</td>', '<td class="arr" width="3%" align="center" valign="middle" style="font-size:15px;line-height:1;color:#C9C6D1;">›</td>', 3)
    rep('<td width="32%" height="62" align="center"', '<td class="spec" width="32%" height="62" align="center"', 3)
    for ic, s in c['iconos']: rep(f'<strong style="font-size:15px;color:#131118;">{s}</strong>', f'<span style="font-size:16px;line-height:1.2;">{ic}</span><br>\n<strong style="font-size:15px;color:#131118;">{s}</strong>')
    # aviso medico en su recuadro, con las mismas palabras
    if c.get('medico'):
        m = re.search(r'<p style="margin:18px 0 0 0;">(.*?) (' + re.escape(c['medico']) + r'.*?)</p>', t, re.S)
        rep(m.group(0), f'<p style="margin:18px 0 0 0;">{m.group(1)}</p>\n<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin-top:14px;">\n<tr>\n<td width="44" valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-right:0;border-radius:16px 0 0 16px;padding:15px 0 15px 16px;font-size:20px;line-height:24px;">🩺</td>\n<td valign="top" style="background:#FFF6EA;border:1px solid #F6DDB8;border-left:0;border-radius:0 16px 16px 0;padding:14px 16px 14px 8px;font-size:15px;line-height:1.6;color:#3A2A14;">{m.group(2)}</td>\n</tr>\n</table>')
    # linea dorada en la frase final, casilla con sombra, bocadillo
    rep('<p style="margin:16px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#D8C5F1;">Pelayo', f'<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:16px auto 0 auto;">\n<tr>\n<td width="34" height="3" style="width:34px;height:3px;line-height:3px;font-size:0;background:#FFB347;border-radius:3px;">{N}</td>\n</tr>\n</table>\n<p style="margin:12px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#D8C5F1;">Pelayo')
    rep('border:2px solid #6B21A8;border-radius:8px;font-size:0;line-height:0;">', 'border:2px solid #6B21A8;border-radius:8px;font-size:0;line-height:0;box-shadow:3px 3px 0 #ECE2F9;">')
    rep('border-radius:999px;">Tu turno</span>', f'border-radius:999px;">💬{N} Tu turno</span>')
    # caja de la guia: portada en pequeno, etiqueta dorada y las dos cosas al PDF
    rep('<td valign="middle" style="padding:20px 8px 20px 22px;font-size:15px;line-height:1.5;color:#E7E3EE;">', f'<td class="gcv" width="96" valign="middle" style="padding:20px 0 20px 22px;"><a href="{c["pdf"]}"><img class="gcvi" src="{WEB}correo/boletin/{c["f"]}-guia.jpg" width="74" alt="{c["alt"]}" style="display:block;width:74px;height:auto;border:0;border-radius:8px;box-shadow:0 6px 14px rgba(0,0,0,.35);"></a></td>\n<td class="gtx" valign="middle" style="padding:20px 8px 20px 16px;font-size:15px;line-height:1.5;color:#E7E3EE;">')
    rep('<span style="display:inline-block;background:#FFFFFF;color:#6B21A8;font-size:10.5px;line-height:14px;font-weight:800;', '<span style="display:inline-block;background:#FFB347;color:#17120F;white-space:nowrap;font-size:10.5px;line-height:14px;font-weight:800;')
    rep('<td width="132" align="right" valign="middle" style="padding:20px 22px 20px 0;">', '<td class="gbt" width="132" align="right" valign="middle" style="padding:20px 22px 20px 0;">')
    assert t.count('href="' + c['pdf'] + '"') == 2
    # separador del pie
    rep('<td class="px" style="padding:28px 36px 34px 36px;">\n<p style="margin:0 0 8px 0;', f'<td class="px" style="padding:28px 36px 34px 36px;">\n<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin:0 0 18px 0;">\n<tr>\n<td height="1" style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#FFFFFF 0%,#D8C5F1 50%,#FFFFFF 100%);">{N}</td>\n</tr>\n</table>\n<p style="margin:0 0 8px 0;')
    # tarjeta entre «La evidencia» y «02», o al final (antes de la tarea)
    if c.get('bloque'): rep('<tr>\n<td class="px" style="padding:38px 36px 0 36px;font-size:17px;line-height:1.7;color:#2B2832;">', c['bloque'] + '<tr>\n<td class="px" style="padding:38px 36px 0 36px;font-size:17px;line-height:1.7;color:#2B2832;">')
    if final and c.get('bloque_final'): rep('<tr>\n<td class="px" style="padding:28px 36px 0 36px;">', c['bloque_final'] + '<tr>\n<td class="px" style="padding:28px 36px 0 36px;">')
    return gmail.arregla(t)[0]

def palabras(t):
    t = re.sub(r'<(style|title)>.*?</\1>', '', t, flags=re.S); t = re.sub(r'<!--.*?-->|&#847;|&zwnj;', '', t, flags=re.S)
    return re.sub(r'[\s\u00a0]+', ' ', re.sub(r'<[^>]+>', ' ', t)).split()

if __name__ == '__main__':
    f = sys.argv[1]; final = '--sin-final' not in sys.argv; c = dict(CASOS[f], f=f); a = open(os.path.join(AQUI, f + '-antes.html'), encoding='utf-8').read()
    n = mejora(a, c, final); sal = os.path.join(AQUI, f + ('' if final else '-sin-esencial') + '-mejorado.html'); open(sal, 'w', encoding='utf-8').write(n)
    # comprobacion: todas las palabras de antes siguen, y en el mismo orden
    import difflib
    d = [x for x in difflib.ndiff(palabras(a), palabras(n)) if x[0] == '-']; print(f, len(a), '->', len(n), 'letras · palabras perdidas:', d or 'ninguna')
