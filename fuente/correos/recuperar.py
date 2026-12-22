# Correo para quien lleva mas de tres meses sin abrir (segmento «Sin abrir en 90 dias», 207535521541391434; 74 personas el 22/12/2026).
# Escribe html/recuperar-1.html con la plantilla de la casa. BORRADOR: ni creado en MailerLite ni aprobado; quitar de la lista a quien no pulse es decision de Pelayo.
import importlib.util, os, html, re, sys, io, contextlib
BASE = os.path.dirname(os.path.abspath(__file__))
P = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read()
WEB = 'https://fuerzabasadaenevidencia.com/'
ASUNTO, PRE = '¿Sigo escribiéndote?', 'Hace más de tres meses que no abres un correo mío. Un clic y listo.'
CUERPO = ['Hola:', 'Hace más de tres meses que no abres un correo mío. Puede que ya no te interesen, o que no te estén llegando bien.',
  'Si quieres seguir recibiéndolos, pulsa el botón. No tienes que rellenar nada: con eso ya sé que sigues ahí. Te lleva a la prueba de la silla con la cámara del móvil, que es lo último que he hecho y se tarda un minuto.']
EXTRA = ['Si no pulsas nada, dentro de dos semanas dejo de escribirte. Puedes volver cuando quieras desde la web.']
st = lambda t: '<p style="margin:0 0 16px;">%s</p>' % html.escape(t, quote=False)
h = (P.replace('{{TITULO}}', ASUNTO).replace('{{PRE}}', PRE + '&#847;&zwnj;&nbsp;' * 30).replace('{{KICKER}}', 'Un momento').replace('{{H1}}', ASUNTO).replace('{{IMAGEN}}', '')
  .replace('{{CUERPO}}', '\n'.join(map(st, CUERPO))).replace('{{BOTON_URL}}', WEB + 'silla-camara.html?utm_source=boletin&amp;utm_medium=email&amp;utm_campaign=recuperar-1').replace('{{BOTON_TXT}}', 'Sí, sigue escribiéndome')
  .replace('{{EXTRA}}', '<p style="margin:22px 0 0; font-family:Helvetica,Arial,sans-serif; font-size:15px; line-height:1.6; color:#55546A;">%s</p>' % EXTRA[0])
  .replace('{{PIE}}', 'Recibes este correo porque estás suscrito al boletín de Fuerza Basada en Evidencia. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'))
h = '\n'.join(l.strip() for l in re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S).split('\n') if l.strip()); assert '{{' not in h
open(os.path.join(BASE, 'html', 'recuperar-1.html'), 'w', encoding='utf-8').write(h); print(len(h.encode()), 'bytes')
