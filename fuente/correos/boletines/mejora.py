"""Aplica al boletin del 20/12 las mismas mejoras que al del 13/12.
Entrada: base.html (normalizado). Salida: nueva.html."""
import re, sys

t = open('base.html').read()

def rep(old, new, n=1):
    global t
    c = t.count(old)
    if c != n:
        sys.exit(f'ERROR: esperaba {n} y hay {c}:\n{old[:160]}')
    t = t.replace(old, new)

PDF = 'https://fuerzabasadaenevidencia.com/guia-fuerza-padres/guia-la-fuerza-de-tus-padres.pdf'
TIT = 'Fíjate en cómo se levantan tus padres del sofá'
GRAD = 'background-image:linear-gradient(135deg,#7B2CC2 0%,#4F1583 100%);'

# --- Cabecera del documento -------------------------------------------------
rep('<!DOCTYPE html>\n<html>', '<!DOCTYPE html>\n<html lang="es">')
rep('<body>{$head_top}  <meta charset="utf-8">', '<body>{$head_top}\n<meta charset="utf-8">')
rep('<meta name="color-scheme" content="light">',
    '<meta name="color-scheme" content="light">\n<meta name="supported-color-schemes" content="light">')
css_old = re.search(r'<style>.*?</style>', t, re.S).group(0)
css_new = """<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
body{margin:0;padding:0;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;}
a{color:#6B21A8;}
@media only screen and (max-width:480px){
.px{padding-left:20px !important;padding-right:20px !important;}
.h1{font-size:27px !important;}
.stat{font-size:22px !important;}
.day{font-size:9px !important;}
.dayb{font-size:14px !important;}
.blk{font-size:10px !important;width:24% !important;}
.arr{display:none !important;width:0 !important;}
.lead{font-size:17px !important;}
.hi{width:96px !important;height:96px !important;}
.hand{font-size:10.5px !important;padding:4px 7px !important;white-space:nowrap !important;}
.sg1{width:60px !important;padding-left:14px !important;}
.sg2{padding-left:10px !important;padding-right:10px !important;}
.sgi{width:56px !important;height:56px !important;}
.evb{padding:18px 14px 20px 14px !important;}
.evc{padding:14px 14px 16px 14px !important;}
.doi{font-size:11px !important;padding:8px 12px !important;overflow-wrap:anywhere !important;}
.mz1{width:78px !important;padding:14px 4px !important;}
.rev{font-size:21px !important;}
.revl{font-size:10px !important;letter-spacing:0.8px !important;}
.rvp{padding:22px 18px 24px 18px !important;}
.gcv{display:block !important;width:auto !important;padding:20px 20px 0 20px !important;}
.gcvi{width:64px !important;}
.gtx{display:block !important;width:auto !important;padding:14px 20px 0 20px !important;font-size:14.5px !important;}
.gbt{display:block !important;width:auto !important;text-align:left !important;padding:14px 20px 20px 20px !important;}
.spec{font-size:11px !important;}
.evt{display:block !important;width:auto !important;}
.evp{display:block !important;width:auto !important;text-align:left !important;padding-top:8px !important;}
}
</style>"""
rep(css_old, css_new)

# 20. Vista previa en la bandeja (preheader) con relleno invisible
pre = 'Se puede medir en quince segundos, con una silla de la cocina.'
rep(f'<div style="display:none;max-height:0;overflow:hidden;color:#F3F2F6;">{pre}</div>',
    '<div style="display:none;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;'
    'font-size:1px;line-height:1px;color:#F3F2F6;">' + pre + '&#847;&zwnj;&nbsp;' * 40 + '</div>')

# Fondos de respaldo (Outlook) y etiqueta de articulo
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="background:#F3F2F6;',
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#F3F2F6" style="background:#F3F2F6;')
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="600" style="max-width:600px;',
    f'<table role="article" aria-label="{TIT}" lang="es" cellpadding="0" cellspacing="0" width="600" bgcolor="#FFFFFF" style="max-width:600px;')

# 1. Franja de arriba: negro -> morado -> dorado
rep('<td style="height:6px;line-height:6px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#8B4BC8,#4E1580);">\n</td>',
    '<td height="6" bgcolor="#6B21A8" style="height:6px;line-height:6px;font-size:0;background:#6B21A8;background-image:linear-gradient(90deg,#131118 0%,#6B21A8 55%,#FFB347 100%);">&nbsp;</td>')

# 2. Etiqueta de la cabecera con sombra y punto dorado
rep('padding:9px 16px 9px 14px;border-radius:999px;">',
    'padding:9px 16px 9px 14px;border-radius:999px;box-shadow:0 6px 16px rgba(107,33,168,.16);">')
rep('<span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#6B21A8;margin-right:8px;vertical-align:middle;">\n</span>',
    '<span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#FFB347;margin-right:8px;vertical-align:middle;box-shadow:0 0 0 3px rgba(255,179,71,.30);"></span>')

# Segundo titular: un solo h1 por correo
m = re.search(r'<h1 class="h1" style="margin:10px 0 0 0;(.*?)</h1>', t, re.S)
rep(m.group(0), '<div class="h1" style="margin:10px 0 0 0;' + m.group(1) + '</div>')

# 3. Reloj en «Lectura de 3 minutos»
rep('>Lectura de 3 minutos</span>', '>⏱&nbsp; Lectura de 3 minutos</span>')

# 4. Tarjetas de la cabecera con borde dorado
rep('<td class="day" width="32%" height="78" align="center" valign="middle" style="background:#6B21A8;border-radius:18px;',
    '<td class="day" width="32%" height="78" align="center" valign="middle" bgcolor="#6B21A8" style="background:#6B21A8;'
    'background-image:linear-gradient(135deg,#7B2CC2 0%,#4F1583 100%);border-top:4px solid #FFB347;border-radius:18px;')
rep('<td class="day" width="32%" height="78" align="center" valign="middle" style="background:#FFFFFF;border-radius:18px;font-size:10px;',
    '<td class="day" width="32%" height="78" align="center" valign="middle" bgcolor="#FFFFFF" style="background:#FFFFFF;'
    'border-top:4px solid #FFB347;border-radius:18px;box-shadow:0 8px 18px rgba(107,33,168,.12);font-size:10px;', n=2)
for v in ('15 s', '4 ejercicios'):
    rep(f'text-transform:none;font-weight:800;">{v}</span>',
        f'text-transform:none;font-weight:800;color:#131118;">{v}</span>')
rep('<td width="1%">\n</td>', '<td width="1%">&nbsp;</td>', n=2)

# 5. Subrayado en degradado bajo «Hola,»
rep('<td style="width:34px;height:4px;line-height:4px;font-size:0;background:#6B21A8;border-radius:4px;">\n</td>',
    '<td width="34" height="4" bgcolor="#6B21A8" style="width:34px;height:4px;line-height:4px;font-size:0;background:#6B21A8;'
    'background-image:linear-gradient(90deg,#6B21A8 0%,#FFB347 100%);border-radius:4px;">&nbsp;</td>')

# 6. Insignia «!» en «Seguridad»
rep('<td width="108" align="center" valign="middle" style="background:#131118;background-image:linear-gradient(160deg,#2B2440 0%,#131118 100%);border-radius:18px 0 0 18px;padding:16px 8px;font-size:11px;line-height:1.3;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;color:#FFFFFF;">Seguridad</td>',
    '<td class="mz1" width="108" align="center" valign="middle" bgcolor="#131118" style="background:#131118;background-image:linear-gradient(160deg,#2B2440 0%,#131118 100%);border-radius:18px 0 0 18px;padding:16px 8px;font-size:11px;line-height:1.3;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;color:#FFFFFF;">'
    '<span style="display:inline-block;width:22px;height:22px;line-height:22px;border-radius:50%;background:#FFB347;color:#131118;font-size:13px;font-weight:800;letter-spacing:0;margin-bottom:6px;">!</span><br>Seguridad</td>')
rep('<td valign="middle" style="background:#F3F2F6;border-radius:0 18px 18px 0;',
    '<td valign="middle" bgcolor="#F3F2F6" style="background:#F3F2F6;border:1px solid #E9E6EF;border-left:0;border-radius:0 18px 18px 0;')

# 7. Barritas de color bajo las tres cifras
def bar(c):
    return f'<div style="width:22px;height:3px;line-height:3px;font-size:0;background:{c};border-radius:3px;margin:8px auto 0 auto;">&nbsp;</div>'
rep('<td width="32%" height="126" align="center" valign="middle" style="background:#ECE2F9;',
    '<td width="32%" height="126" align="center" valign="middle" bgcolor="#ECE2F9" style="background:#ECE2F9;')
rep('<td width="32%" height="126" align="center" valign="middle" style="background:#131118;',
    '<td width="32%" height="126" align="center" valign="middle" bgcolor="#131118" style="background:#131118;background-image:linear-gradient(160deg,#2B2440 0%,#131118 100%);')
rep('<td width="32%" height="126" align="center" valign="middle" style="background:#F3F2F6;',
    '<td width="32%" height="126" align="center" valign="middle" bgcolor="#F3F2F6" style="background:#F3F2F6;')
rep('color:#6B21A8;">1 de 3</div>', 'color:#6B21A8;">1 de 3</div>\n' + bar('#6B21A8'))
rep('color:#FFFFFF;">108</div>', 'color:#FFFFFF;">108</div>\n' + bar('#FFB347'))
rep('color:#131118;">−23\u00a0%</div>', 'color:#131118;">−23\u00a0%</div>\n' + bar('#131118'))
rep('<td width="2%">\n</td>', '<td width="2%">&nbsp;</td>', n=4)

# 8. ▶ en «Del vídeo de esta semana»
rep('<td style="background:#FAF7FD;', '<td bgcolor="#FAF7FD" style="background:#FAF7FD;')
rep('padding-top:12px;">Del vídeo de esta semana</div>',
    'padding-top:12px;">\n<span style="display:inline-block;width:18px;height:18px;line-height:18px;border-radius:50%;background:#6B21A8;color:#FFFFFF;font-size:8px;text-align:center;letter-spacing:0;vertical-align:middle;margin-right:7px;">▶</span>'
    '<span style="vertical-align:middle;">Del vídeo de esta semana</span>\n</div>')

# 9. Números 01 y 02 en píldoras de color, líneas que se desvanecen
for n in ('01', '02'):
    rep(f'<span style="display:inline-block;background:#6B21A8;color:#FFFFFF;font-size:11px;line-height:14px;font-weight:800;letter-spacing:1px;padding:5px 10px;border-radius:999px;">{n}</span>',
        f'<span style="display:inline-block;background:#6B21A8;{GRAD}color:#FFFFFF;font-size:11px;line-height:14px;font-weight:800;letter-spacing:1px;padding:5px 10px;border-radius:999px;">{n}</span>')
rep('<div style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;">\n</div>',
    '<div style="height:2px;line-height:2px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#D8C5F1 0%,#FFFFFF 100%);border-radius:2px;">&nbsp;</div>', n=2)

# 10. Tarjetas numeradas: borde morado y círculos en degradado
rep('<td style="background:#FFFFFF;border:1px solid #ECE7F3;border-radius:20px;',
    '<td bgcolor="#FFFFFF" style="background:#FFFFFF;border:1px solid #ECE7F3;border-left:4px solid #6B21A8;border-radius:20px;', n=3)
rep('<td width="36" height="36" align="center" valign="middle" style="background:#6B21A8;border-radius:50%;',
    f'<td width="36" height="36" align="center" valign="middle" bgcolor="#6B21A8" style="background:#6B21A8;{GRAD}border-radius:50%;', n=3)
rep('<td style="height:14px;line-height:14px;font-size:0;">\n</td>',
    '<td style="height:14px;line-height:14px;font-size:0;">&nbsp;</td>', n=2)

# Fondos de respaldo en la evidencia
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="background:#FAFAFA;',
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#FAFAFA" style="background:#FAFAFA;')
for mt in ('14px', '10px'):
    rep(f'<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin-top:{mt};background:#FFFFFF;',
        f'<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#FFFFFF" style="margin-top:{mt};background:#FFFFFF;')

# 11. Botones DOI con borde, más ligeros
rep('style="display:inline-block;background:#6B21A8;color:#FFFFFF;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:9px 16px;border-radius:999px;">DOI',
    'style="display:inline-block;background:#FFFFFF;border:1.5px solid #6B21A8;color:#6B21A8;font-size:12px;line-height:16px;font-weight:700;text-decoration:none;padding:8px 15px;border-radius:999px;">DOI', n=2)

# Cabecera de «La evidencia»: en el móvil, la etiqueta de PubMed baja de línea en vez de partirse
rep('<td valign="middle" style="white-space:nowrap;font-size:12px;line-height:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6B21A8;">📄 La evidencia</td>\n<td valign="middle" align="right">',
    '<td class="evt" valign="middle" style="white-space:nowrap;font-size:12px;line-height:16px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#6B21A8;">📄 La evidencia</td>\n<td class="evp" valign="middle" align="right">')
rep('padding:6px 10px;border-radius:999px;">✓ Comprobada en PubMed</span>',
    'padding:6px 10px;border-radius:999px;white-space:nowrap;">✓ Comprobada en PubMed</span>')

# --- Bloque nuevo: Revisión de evidencia, entre «La evidencia» y «02» --------
REV = """<tr>
<td class="px" style="padding:30px 36px 0 36px;">
<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#6B21A8" style="background:#6B21A8;background-image:linear-gradient(135deg,#7C2FC0 0%,#3F1070 100%);border-radius:22px;box-shadow:0 14px 30px rgba(78,21,128,.26);">
<tr>
<td style="padding:0;">
<a href="https://fuerzabasadaenevidencia.com/revision/">
<img src="https://fuerzabasadaenevidencia.com/correo/boletin/2026-12-20-revision.jpg" width="526" alt="Las seis ilustraciones de las fichas del número 0" style="display:block;width:100%;max-width:526px;height:auto;border:0;border-radius:22px 22px 0 0;">
</a>
</td>
</tr>
<tr>
<td class="rvp" style="padding:24px 26px 28px 26px;">
<p class="revl" style="margin:0 0 14px 0;font-size:11px;line-height:1.4;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#E3CFF7;">
<span style="display:inline-block;background:#FFB347;color:#17120F;padding:4px 10px;border-radius:999px;">Nuevo</span>&nbsp;&nbsp; Revisión de evidencia FBE</p>
<p class="rev" style="margin:0 0 12px 0;font-size:24px;line-height:1.2;font-weight:800;letter-spacing:-0.4px;color:#FFFFFF;">Seis estudios del mes, en fichas de un minuto</p>
<p style="margin:0 0 12px 0;font-size:15px;line-height:1.6;color:#F4E9FB;">El número 0 salió el viernes 27 de noviembre. Cada mes leo seis estudios recientes y de cada uno te cuento qué hicieron, qué encontraron, cuánto fiarse y qué cambia en el gimnasio y en la consulta.</p>
<p style="margin:0 0 20px 0;font-size:15px;line-height:1.6;color:#F4E9FB;">
<strong style="color:#FFFFFF;">El número 1 sale el viernes 25 de diciembre</strong> y solo lo recibe quien se apunta, aunque ya recibas esta newsletter. Apúntate con este mismo correo.</p>
<a href="https://fuerzabasadaenevidencia.com/revision/" style="display:inline-block;background:#FFB347;color:#17120F;text-decoration:none;font-weight:800;font-size:16px;line-height:20px;padding:15px 28px;border-radius:999px;box-shadow:0 8px 18px rgba(19,17,24,.25);">Quiero el número 1 gratis →</a>
<p style="margin:14px 0 0 0;font-size:12.5px;line-height:1.5;color:#D9C2EE;">Gratis · Sin tarjeta · Apuntarte no te suscribe a nada de pago</p>
</td>
</tr>
</table>
</td>
</tr>
"""
ancla = '<tr>\n<td class="px" style="padding:38px 36px 0 36px;font-size:17px;line-height:1.7;color:#2B2832;">'
rep(ancla, REV + ancla)

# 12. Imagen de la nevera con borde y sombra
rep('alt="Una nevera con una hoja sujeta por un imán" style="display:block;width:100%;max-width:528px;height:auto;border:0;border-radius:22px;margin:0 0 14px 0;">',
    'alt="Una nevera con una hoja sujeta por un imán" style="display:block;width:100%;max-width:528px;height:auto;border:1px solid #ECE7F3;border-radius:22px;margin:0 0 14px 0;box-shadow:0 10px 24px rgba(30,12,56,.10);">')

# Bloques de ejercicios: flechas que se ocultan en el móvil, último en degradado
rep('<td width="3%" align="center" valign="middle" style="font-size:15px;line-height:1;color:#C9C6D1;">›</td>',
    '<td class="arr" width="3%" align="center" valign="middle" style="font-size:15px;line-height:1;color:#C9C6D1;">›</td>', n=3)
rep('<td class="blk" width="22%" height="72" align="center" valign="middle" style="background:#ECE2F9;',
    '<td class="blk" width="22%" height="72" align="center" valign="middle" bgcolor="#ECE2F9" style="background:#ECE2F9;', n=3)
rep('<td class="blk" width="22%" height="72" align="center" valign="middle" style="background:#6B21A8;',
    f'<td class="blk" width="22%" height="72" align="center" valign="middle" bgcolor="#6B21A8" style="background:#6B21A8;{GRAD}')

# 13. Iconos en las tres pautas
rep('<td width="32%" height="62" align="center" valign="middle" style="background:#FBF9FE;',
    '<td class="spec" width="32%" height="62" align="center" valign="middle" bgcolor="#FBF9FE" style="background:#FBF9FE;', n=3)
for ic, s in (('🔁', '2 series'), ('📅', '3 días'), ('⏱\ufe0f', '15 minutos')):
    rep(f'<strong style="font-size:15px;color:#131118;">{s}</strong>',
        f'<span style="font-size:16px;line-height:1.2;">{ic}</span><br>\n<strong style="font-size:15px;color:#131118;">{s}</strong>')

# 14. Aviso de médico en recuadro ámbar (mismas palabras)
p1 = 'Las dos últimas repeticiones tienen que costar; si hace quince con facilidad, toca la variante siguiente.'
p2 = ('Y antes de empezar, que hable con su médico si en los últimos meses ha tenido caídas, mareos o desmayos, '
      'si nota dolor en el pecho o le falta el aire con esfuerzos pequeños, si sale de una operación o de un ingreso '
      'reciente, o si tiene un dolor en una articulación que empeora al moverse.')
rep(f'<p style="margin:18px 0 0 0;">{p1} {p2}</p>',
    f'<p style="margin:18px 0 0 0;">{p1}</p>\n'
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin-top:14px;">\n<tr>\n'
    '<td width="44" valign="top" bgcolor="#FFF6EA" style="background:#FFF6EA;border:1px solid #F6DDB8;border-right:0;border-radius:16px 0 0 16px;padding:15px 0 15px 16px;font-size:20px;line-height:24px;">🩺</td>\n'
    f'<td valign="top" bgcolor="#FFF6EA" style="background:#FFF6EA;border:1px solid #F6DDB8;border-left:0;border-radius:0 16px 16px 0;padding:14px 16px 14px 8px;font-size:15px;line-height:1.6;color:#3A2A14;">{p2}</td>\n'
    '</tr>\n</table>')

# 15. Línea dorada en la frase final
rep('<p style="margin:16px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#D8C5F1;">Pelayo · médico internista</p>',
    '<table role="presentation" cellpadding="0" cellspacing="0" align="center" style="margin:16px auto 0 auto;">\n<tr>\n'
    '<td width="34" height="3" bgcolor="#FFB347" style="width:34px;height:3px;line-height:3px;font-size:0;background:#FFB347;border-radius:3px;">&nbsp;</td>\n'
    '</tr>\n</table>\n'
    '<p style="margin:12px 0 0 0;font-size:10.5px;line-height:14px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#D8C5F1;">Pelayo · médico internista</p>')

# 16. Casilla de la tarea con sombra
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="background:#FCFAFF;',
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#FCFAFF" style="background:#FCFAFF;')
rep('<td width="26" height="26" style="background:#FFFFFF;border:2px solid #6B21A8;border-radius:8px;font-size:0;line-height:0;">\n</td>',
    '<td width="26" height="26" bgcolor="#FFFFFF" style="background:#FFFFFF;border:2px solid #6B21A8;border-radius:8px;font-size:0;line-height:0;box-shadow:3px 3px 0 #ECE2F9;">&nbsp;</td>')

# 19. Caja de la guía: portada en pequeño, etiqueta dorada y enlace al PDF
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="background:#131118;background-image:linear-gradient(135deg,#2B2440 0%,#131118 100%);border-radius:22px;">',
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#131118" style="background:#131118;background-image:linear-gradient(135deg,#2B2440 0%,#131118 100%);border-radius:22px;box-shadow:0 12px 26px rgba(19,17,24,.20);">')
rep('<td valign="middle" style="padding:20px 8px 20px 22px;font-size:15px;line-height:1.5;color:#E7E3EE;">',
    f'<td class="gcv" width="96" valign="middle" style="padding:20px 0 20px 22px;">\n<a href="{PDF}">\n'
    '<img class="gcvi" src="https://fuerzabasadaenevidencia.com/correo/boletin/2026-12-20-guia.jpg" width="74" '
    'alt="Portada de la guía La fuerza de tus padres: una prueba y cuatro ejercicios" '
    'style="display:block;width:74px;height:auto;border:0;border-radius:8px;box-shadow:0 6px 14px rgba(0,0,0,.35);">\n</a>\n</td>\n'
    '<td class="gtx" valign="middle" style="padding:20px 8px 20px 16px;font-size:15px;line-height:1.5;color:#E7E3EE;">')
rep('<span style="display:inline-block;background:#FFFFFF;color:#6B21A8;font-size:10.5px;line-height:14px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;padding:4px 10px;border-radius:999px;">Guía gratis · PDF</span>',
    '<span style="display:inline-block;background:#FFB347;color:#17120F;font-size:10.5px;line-height:14px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;padding:4px 10px;border-radius:999px;white-space:nowrap;">Guía gratis · PDF</span>')
rep('<td width="132" align="right" valign="middle" style="padding:20px 22px 20px 0;">\n<a builder-link-id="452" href="https://www.youtube.com/@fuerzabasadaenevidencia" style=',
    f'<td class="gbt" width="132" align="right" valign="middle" style="padding:20px 22px 20px 0;">\n<a builder-link-id="452" class="gbtn" href="{PDF}" style=')

# Botón del vídeo (sigue al canal hasta tener el enlace del vídeo)
rep('box-shadow:0 12px 24px rgba(107,33,168,.30);">', 'box-shadow:0 12px 24px rgba(107,33,168,.30),inset 0 1px 0 rgba(255,255,255,.22);">')
rep('vertical-align:middle;margin-right:10px;">►</span><span style="vertical-align:middle;">VER EL VÍDEO \u00a0→</span>',
    'vertical-align:middle;margin-right:10px;box-shadow:0 0 0 4px rgba(255,255,255,.22);">►</span>\n<span style="vertical-align:middle;">VER EL VÍDEO&nbsp;&nbsp;→</span>')

# 16b. 💬 en «Tu turno»
rep('border-radius:999px;">Tu turno</span>', 'border-radius:999px;">💬&nbsp; Tu turno</span>')

# 17. Firma con fondo en degradado
rep('<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="background:#F7F6F9;border:1px solid #ECE9F1;border-radius:22px;">',
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" bgcolor="#F7F6F9" style="background:#F7F6F9;background-image:linear-gradient(135deg,#F7F6F9 0%,#F3ECFC 100%);border:1px solid #ECE9F1;border-radius:22px;">')

# 18. Separador en degradado en el pie
rep('<td class="px" style="padding:28px 36px 34px 36px;">\n<p style="margin:0 0 8px 0;',
    '<td class="px" style="padding:28px 36px 34px 36px;">\n'
    '<table role="presentation" cellpadding="0" cellspacing="0" width="100%" style="margin:0 0 18px 0;">\n<tr>\n'
    '<td height="1" style="height:1px;line-height:1px;font-size:0;background:#E9E6EF;background-image:linear-gradient(90deg,#FFFFFF 0%,#D8C5F1 50%,#FFFFFF 100%);">&nbsp;</td>\n'
    '</tr>\n</table>\n<p style="margin:0 0 8px 0;')

open('nueva.html', 'w').write(t)
print('ok', len(t))
