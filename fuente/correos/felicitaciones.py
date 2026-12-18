# Felicitaciones de Navidad y Año Nuevo (11/12/2026), con la misma plantilla que los correos automáticos (plantilla.html)
# y las cabeceras de la tanda 1 de imágenes (correo/cabeceras/navidad-saludo.jpg y ano-nuevo.jpg).
# Escribe html/felicitacion-navidad.html y html/felicitacion-ano-nuevo.html. En MailerLite van como campañas en borrador
# (remitente pelayofbe@fuerzabasadaenevidencia.com desde el 18/12/2026, respuesta a pelayofbe@fuerzabasadaenevidencia.com, a todos los activos).
# Sin cifras ni estudios nuevos: lo que dicen de la fuerza ya está en la web (desentrenamiento y dosis mínima, OMS).
import html, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
PLANTILLA = open(os.path.join(BASE, 'plantilla.html'), encoding='utf-8').read()
RELLENO = '&#847;&zwnj;&nbsp;' * 40
WEB = 'https://fuerzabasadaenevidencia.com/'
PIE = 'Recibes este correo porque estás suscrito al boletín de Fuerza Basada en Evidencia. Te puedes dar de baja cuando quieras desde el enlace de aquí abajo.'

CORREOS = [
    {'archivo': 'felicitacion-navidad', 'cabecera': 'navidad-saludo', 'kicker': 'Feliz Navidad',
     'asunto': 'Feliz Navidad. Y un plan mínimo, por si te apetece',
     'h1': 'Feliz Navidad',
     'pre': 'Hoy no hay estudio: solo unas líneas para darte las gracias.',
     'cuerpo': [
         'Hoy no te escribo para contarte un estudio.',
         'Te escribo para darte las gracias. Cada domingo abres el correo de un médico que te habla de series, de proteína o de analíticas, y eso no es poco.',
         'Estos días habrá comidas largas, horarios raros y poco gimnasio. No pasa nada: unas semanas de menos no borran lo que has construido, y para no perder músculo basta con muy poco.',
         'Si quieres el plan mínimo para estas fiestas, lo tienes aquí abajo, gratis. Y si no, disfruta, descansa y nos vemos el domingo.',
         '**Feliz Navidad a ti y a los tuyos.**'],
     'boton': ('Ver el plan mínimo de Navidad', WEB + 'guia-plan-navidad/')},
    {'archivo': 'felicitacion-ano-nuevo', 'cabecera': 'ano-nuevo', 'kicker': 'Feliz 2027',
     'asunto': 'Feliz 2027',
     'h1': 'Feliz 2027',
     'pre': 'Gracias por leerme este año. Y un propósito pequeño para el que empieza.',
     'cuerpo': [
         'Feliz año nuevo.',
         'Gracias por estar al otro lado este 2026. Ha sido el año de la web nueva, de las herramientas gratuitas y de la Revisión de evidencia, y todo eso existe porque hay alguien que lo lee.',
         'Para 2027 no te voy a pedir grandes propósitos. Te pido uno pequeño: entrenar fuerza dos días a la semana y apuntar lo que haces.',
         'Si quieres saber qué cambia en cada tramo del primer año, tienes la guía aquí abajo, gratis.',
         'El domingo te escribo con el plan para empezar.'],
     'boton': ('Ver qué cambia mes a mes', WEB + 'guia-mes-a-mes/')},
]

def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)

def mini(h):
    h = re.sub(r'<!--(?!\[if).*?-->', '', h, flags=re.S)
    return '\n'.join(l.strip() for l in h.split('\n') if l.strip())

def imagen(nombre):
    return ('<tr><td bgcolor="#140B3A" style="background:#140B3A; padding:0; font-size:0; line-height:0;">'
            '<img src="https://fuerzabasadaenevidencia.com/correo/cabeceras/%s.jpg" width="600" height="300" alt="" '
            'style="display:block; width:100%%; max-width:600px; height:auto; border:0;"></td></tr>' % nombre)

os.makedirs(os.path.join(BASE, 'html'), exist_ok=True)
for c in CORREOS:
    if not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(BASE)), 'correo', 'cabeceras', c['cabecera'] + '.jpg')):
        raise SystemExit('falta la cabecera ' + c['cabecera'])
    h = (PLANTILLA
         .replace('{{TITULO}}', html.escape(c['asunto'], quote=False))
         .replace('{{PRE}}', html.escape(c['pre'], quote=False) + RELLENO)
         .replace('{{KICKER}}', html.escape(c['kicker'], quote=False))
         .replace('{{H1}}', html.escape(c['h1'], quote=False))
         .replace('{{IMAGEN}}', imagen(c['cabecera']))
         .replace('{{CUERPO}}', '\n'.join('<p style="margin:0 0 16px;">%s</p>' % inline(p) for p in c['cuerpo']))
         .replace('{{BOTON_URL}}', html.escape(c['boton'][1]))
         .replace('{{BOTON_TXT}}', html.escape(c['boton'][0], quote=False))
         .replace('{{EXTRA}}', '')
         .replace('{{PIE}}', PIE))
    h = mini(h)
    if '{{' in h:
        raise SystemExit('hueco sin rellenar en ' + c['archivo'])
    open(os.path.join(BASE, 'html', c['archivo'] + '.html'), 'w', encoding='utf-8').write(h)
    print(c['archivo'], len(h.encode('utf-8')), 'bytes |', c['asunto'], '|', c['pre'])
