# Aviso de que abre la suscripcion de la Revision de evidencia, al grupo «Revision · numero 1 gratis» (205039417754125370; 20 activos el 27/12/2026).
# Escribe html/aviso-revision-abre.html con la plantilla de la casa. Texto aprobado por Pelayo el 27/12/2026 a las 14:30 («3 si»), para el sabado 2/1/2027 a las 10:00.
import html, os, re
BASE = os.path.dirname(os.path.abspath(__file__))
P = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read()
ASUNTO, PRE = 'Ya puedes suscribirte a la Revisión de evidencia', 'Seis estudios al mes, por 0,99 €. El número 2 sale el viernes 29 de enero.'
CUERPO = ['Hola:', 'Te dije que te avisaría cuando abriera la suscripción a la Revisión de evidencia. Ya está abierta.',
  'Cada mes, seis estudios recientes de ejercicio, nutrición y fármacos. De cada uno, la cifra que importa, cuánto te puedes fiar y qué cambia en el gimnasio o en la consulta. El número 2 sale el viernes 29 de enero.',
  'Cuesta 0,99 € al mes, IVA incluido y sin permanencia.', 'Puedes suscribirte aquí:']
EXTRA = ['Si no te interesa, no tienes que hacer nada: no se te va a cobrar nada.', 'Gracias por leerla.']
IMG = ('<tr><td bgcolor="#140B3A" style="background:#140B3A; padding:0; font-size:0; line-height:0;"><img src="https://fuerzabasadaenevidencia.com/correo/cabeceras/revision-suscripcion.jpg" width="600" height="300" alt="" '
  'style="display:block; width:100%; max-width:600px; height:auto; border:0;"></td></tr>')
e = lambda t: html.escape(t, quote=False).replace('0,99 €', '0,99&nbsp;€').replace('29 de enero', '29&nbsp;de&nbsp;enero')
h = P
for k, v in {'TITULO': ASUNTO, 'PRE': e(PRE) + '&#847;&zwnj;&nbsp;' * 30, 'KICKER': 'Revisión de evidencia', 'H1': 'Ya puedes suscribirte', 'IMAGEN': IMG,
  'CUERPO': '\n'.join('<p style="margin:0 0 16px;">%s</p>' % e(t) for t in CUERPO),
  'BOTON_URL': 'https://fuerzabasadaenevidencia.com/revision/?utm_source=boletin&amp;utm_medium=email&amp;utm_campaign=revision-abre', 'BOTON_TXT': 'Suscribirme',
  'EXTRA': ''.join('<p style="margin:%dpx 0 0; font-family:Helvetica,Arial,sans-serif; font-size:16px; line-height:1.6; color:#151423;">%s</p>' % (22 if i == 0 else 14, e(t)) for i, t in enumerate(EXTRA)),
  'PIE': 'Recibes este correo porque te apuntaste a la Revisión de evidencia de Fuerza Basada en Evidencia. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'}.items(): h = h.replace('{{%s}}' % k, v)
h = '\n'.join(l.strip() for l in re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S).split('\n') if l.strip()); assert '{{' not in h
open(os.path.join(BASE, 'html', 'aviso-revision-abre.html'), 'w', encoding='utf-8').write(h); print(len(h.encode()), 'bytes |', ASUNTO)
